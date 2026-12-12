"""Test run-local config handling without importing or running GX stages."""

import importlib.util
import copy
import runpy
import os
import sys
import tempfile
import types
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import Mock, patch

import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ConfigSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.temp = Path(self.stack.enter_context(tempfile.TemporaryDirectory()))
        self.path = self.temp / "config.yaml"
        self.common = load_module("snapshot_common", ROOT / "common.py")
        self.stages = []
        replacements = {"common": self.common}
        for name in ("gx_generator", "gx_consumer", "gx_validations_extractor", "clear_old_gx_validations"):
            stage = types.ModuleType(name)
            stage.CONFIG = {}

            def load(path=None, *, parsed_data=None, stage=stage, name=name):
                return self.common.load_config(stage.CONFIG, name, {}, ROOT, self.path,
                                               path, parsed_data=parsed_data)

            stage.load_config = load
            self.stages.append(stage)
            replacements[name] = stage
        self.stages[0].generate_all = Mock()
        self.stages[1].run_validation_multiple = Mock()
        self.stages[2].process_validations = Mock()
        self.stages[3].run = Mock()
        self.stack.enter_context(patch.dict(sys.modules, replacements))
        self.stack.enter_context(patch.object(sys, "path", list(sys.path)))
        self.pipeline = load_module("snapshot_pipeline", ROOT / "end_to_end.py")
        self.stack.enter_context(patch.object(self.common, "configure"))
        self.write_config("one")

    def write_config(self, value):
        self.path.write_text(
            "common:\n  environment_name: " + value +
            "\n  join_keys:\n    T: [A]\ngx_consumer:\n  csv_data_dir: data\n",
            encoding="utf-8",
        )

    def test_one_parse_and_independent_nested_stage_configs(self):
        configs = [self.pipeline.CONFIG] + [stage.CONFIG for stage in self.stages]
        identities = [id(config) for config in configs]
        with patch.object(yaml, "safe_load", wraps=yaml.safe_load) as parse:
            self.pipeline.run_pipeline(config_file=self.path)
        self.assertEqual(parse.call_count, 1)
        self.assertEqual(identities, [id(self.pipeline.CONFIG)] +
                         [id(stage.CONFIG) for stage in self.stages])
        self.assertTrue(all(config["environment_name"] == "one" for config in configs))
        self.stages[0].CONFIG["join_keys"]["T"].append("B")
        self.assertEqual(self.stages[1].CONFIG["join_keys"]["T"], ["A"])
        self.stages[1].run_validation_multiple.assert_called_once_with("data", "*")

    def test_same_path_same_mtime_refresh_and_no_config_state(self):
        self.pipeline.run_pipeline(config_file=self.path)
        self.stages[0].CONFIG["join_keys"]["T"].append("B")
        with patch.object(yaml, "safe_load", wraps=yaml.safe_load) as parse:
            self.pipeline.run_pipeline()
        self.assertEqual(parse.call_count, 0)
        self.assertEqual(self.stages[0].CONFIG["join_keys"]["T"], ["A", "B"])
        stat = self.path.stat()
        self.write_config("two")
        os.utime(self.path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
        self.assertEqual(self.path.stat().st_size, stat.st_size)
        self.assertEqual(self.path.stat().st_mtime_ns, stat.st_mtime_ns)
        with patch.object(yaml, "safe_load", wraps=yaml.safe_load) as parse:
            self.pipeline.run_pipeline(config_file=self.path)
        self.assertEqual(parse.call_count, 1)
        self.assertEqual(self.stages[0].CONFIG["environment_name"], "two")
        self.assertEqual(self.stages[0].CONFIG["join_keys"]["T"], ["A"])

    def test_direct_loader_precedence_derivation_and_empty_snapshot(self):
        self.path.write_text(
            "common:\n  gx_root_dir: common-root\n  choice: common\n"
            "sample:\n  choice: stage\n  output_root_dir: result\n",
            encoding="utf-8",
        )
        config = {}
        layout = {"gx_root_dir": "default", "output_root_dir": "out"}
        options = dict(derived_from_gx_root={"store": "store"},
                       derived_from_output_root={"log_dir": "logs"})
        self.common.load_config(config, "sample", layout, self.temp, self.path, **options)
        self.assertEqual(config["choice"], "stage")
        self.assertEqual(config["store"], str(self.temp / "common-root" / "store"))
        self.assertEqual(config["log_dir"], str(self.temp / "result" / "logs"))
        snapshot = self.common.read_config(self.path)
        direct = dict(config)
        self.common.load_config(config, "sample", layout, self.temp, self.path,
                                parsed_data=snapshot, **options)
        self.assertEqual(config, direct)
        with patch.object(yaml, "safe_load", wraps=yaml.safe_load) as parse:
            self.common.load_config(config, "sample", layout, self.temp, self.path,
                                    parsed_data={}, **options)
        self.assertEqual(parse.call_count, 0)
        self.assertNotIn("choice", config)

    def test_invalid_yaml_raises(self):
        self.path.write_text("common: [unterminated", encoding="utf-8")
        with self.assertRaises(yaml.YAMLError):
            self.pipeline.run_pipeline(config_file=self.path)


def run_demo_and_check_config(config_path):
    """Run the real demo once and check the real stage configuration loaders."""
    sys.path.insert(0, str(ROOT))
    import common

    original_read = common.read_config
    reads = []

    def tracked_read(path):
        with patch.object(yaml, "safe_load", wraps=yaml.safe_load) as parse:
            data = original_read(path)
        reads.append((Path(path).resolve(), parse.call_count))
        return data

    sys.argv = [str(ROOT / "end_to_end.py"), "--config-file", config_path]
    with patch.object(common, "read_config", side_effect=tracked_read):
        namespace = runpy.run_path(str(ROOT / "end_to_end.py"), run_name="__main__")
        default_path = (ROOT / "configs" / "TEMPLATE.yaml").resolve()
        explicit_path = Path(config_path).resolve()
        default_reads = [item for item in reads if item == (default_path, 1)]
        explicit_reads = [item for item in reads if item == (explicit_path, 1)]
        if not (1 <= len(default_reads) <= 5 and len(explicit_reads) == 1
                and len(reads) == len(default_reads) + len(explicit_reads)):
            raise AssertionError(f"Config reads and parses differ: {reads!r}")
        for stage in (namespace, namespace["gen"], namespace["con"],
                      namespace["ext"], namespace["cogv"]):
            config = stage["CONFIG"] if isinstance(stage, dict) else stage.CONFIG
            loader = stage["load_config"] if isinstance(stage, dict) else stage.load_config
            expected_config = copy.deepcopy(config)
            before = len(reads)
            result = loader(explicit_path)
            if reads[before:] != [(explicit_path, 1)] or result != expected_config:
                raise AssertionError("Direct stage config load differs from snapshot")
            before = len(reads)
            default = copy.deepcopy(loader())
            explicit_default = loader(default_path)
            if (reads[before:] != [(default_path, 1)] * 2
                    or default != explicit_default):
                raise AssertionError("Default stage config load differs from direct load")
    print("Real stage config reads and direct loads match.", flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "--config-file":
        raise SystemExit("Usage: test_config_snapshot.py --config-file PATH")
    run_demo_and_check_config(sys.argv[2])
