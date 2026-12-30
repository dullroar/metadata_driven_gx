"""Check the extractor's CSV output across writes to the same path."""

import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from gx_validations_extractor import write_csv


class EmptyCsvTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "suite" / "details.csv"

    def test_empty_paths(self):
        write_csv(self.path, [])
        self.assertEqual(self.path.read_bytes(), b"")

    def test_reused_path(self):
        write_csv(self.path, [{"a": 1}])
        self.assertTrue(self.path.read_bytes())
        neighbor = self.path.with_name("summary.csv")
        neighbor.write_bytes(b"count\n1\n")

        write_csv(self.path, [])

        self.assertEqual(self.path.read_bytes(), b"")
        self.assertEqual(neighbor.read_bytes(), b"count\n1\n")

    def test_repopulate(self):
        write_csv(self.path, [])
        write_csv(self.path, [{"a": 1}, {"b": 2}])

        with self.path.open(encoding="utf-8", newline="") as handle:
            self.assertEqual(list(csv.reader(handle)), [["a", "b"], ["1", ""], ["", "2"]])
