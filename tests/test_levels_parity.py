#!/usr/bin/env python3
"""Check that test-levels.toml matches the hosted workflow.

Run me when: I change test-levels.toml, the workflow that it names, or the
files that its escalate rules name.

Known differences between the workflow and the full level:
1. A workflow command that starts with a `ci_only` prefix runs only in hosted
   CI. The full level lists it in `ci_only`, not in `commands`.
2. Two jobs of the workflow can run the same command. The full level lists it
   once, at its first place.
"""
import re
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN_LINE = re.compile(r"^\s*(?:-\s+)?run:\s*(.+?)\s*$")


def workflow_commands(text):
    """Return the one-line `run:` commands of a workflow, in order, without repeats."""
    found = []
    for line in text.splitlines():
        match = RUN_LINE.match(line)
        if match and match.group(1) not in found:
            found.append(match.group(1))
    return found


def compare(workflow, full):
    """Return a list of differences between workflow commands and the full level."""
    ci_only = full.get("ci_only", [])
    hosted = [c for c in workflow if not any(c.startswith(p) for p in ci_only)]
    declared = full["commands"]
    problems = []
    for command in hosted:
        if command not in declared:
            problems.append(f"workflow command not in the full level: {command}")
    for command in declared:
        if command not in hosted:
            problems.append(f"full level command not in the workflow: {command}")
    for prefix in ci_only:
        if not any(c.startswith(prefix) for c in workflow):
            problems.append(f"ci_only prefix not in the workflow: {prefix}")
    return problems


def missing_escalate_paths(root, rules):
    """Return the escalate paths that match no file or folder."""
    missing = []
    for rule in rules:
        for pattern in rule["paths"]:
            if not any(root.glob(pattern)):
                missing.append(pattern)
    return missing


def load():
    data = tomllib.loads((ROOT / "test-levels.toml").read_text(encoding="utf-8"))
    full = data["levels"]["full"]
    workflow = (ROOT / full["ci_workflow"]).read_text(encoding="utf-8")
    return data, full, workflow_commands(workflow)


class ParityTest(unittest.TestCase):
    def test_workflow_matches_full_level(self):
        _, full, workflow = load()
        self.assertEqual(compare(workflow, full), [])

    def test_full_level_is_exclusive(self):
        _, full, _ = load()
        self.assertIs(full["exclusive"], True)

    def test_escalate_paths_exist(self):
        data, _, _ = load()
        self.assertEqual(missing_escalate_paths(ROOT, data["escalate"]), [])

    def test_escalate_rules_have_reasons(self):
        data, _, _ = load()
        for rule in data["escalate"]:
            self.assertTrue(rule["reason"].strip())

    def test_changed_workflow_command_is_found(self):
        _, full, workflow = load()
        changed = [c.replace("--tracked", "--all") for c in workflow]
        problems = compare(changed, full)
        self.assertTrue(any("not in the full level" in p for p in problems))
        self.assertTrue(any("not in the workflow" in p for p in problems))

    def test_new_workflow_command_is_found(self):
        _, full, workflow = load()
        problems = compare([*workflow, "python3 scripts/new_check.py"], full)
        self.assertEqual(problems, ["workflow command not in the full level: python3 scripts/new_check.py"])

    def test_removed_workflow_command_is_found(self):
        _, full, workflow = load()
        removed = [c for c in workflow if "plan_preflight" not in c]
        problems = compare(removed, full)
        self.assertEqual(len(problems), 1)
        self.assertIn("not in the workflow", problems[0])

    def test_missing_escalate_path_is_found(self):
        rules = [{"paths": ["no/such/file.txt"]}]
        self.assertEqual(missing_escalate_paths(ROOT, rules), ["no/such/file.txt"])


if __name__ == "__main__":
    sys.exit(0 if unittest.main(exit=False).result.wasSuccessful() else 1)
