import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CohortTables(unittest.TestCase):
    def test_export(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "check"
            subprocess.run([sys.executable, "-B", "run.py", "statistics", "--out", str(out)],
                           cwd=root, check=True, stdout=subprocess.PIPE)
            def read(name):
                with (out / "a002" / (name + ".csv")).open() as stream:
                    return list(csv.DictReader(stream))
            for name, count in [("dimension", 14), ("rank", 9), ("overlap", 60),
                                ("components", 18), ("recovery", 3)]:
                self.assertEqual(len(read(name)), count)
            self.assertEqual([int(r["successes"]) for r in read("recovery")], [3, 0, 0])
            for r in read("components"):
                self.assertEqual(r["study"], "A002 confirmatory")
                self.assertLessEqual(float(r["ci_low"]), float(r["estimate"]))
                self.assertGreaterEqual(float(r["ci_high"]), float(r["estimate"]))
