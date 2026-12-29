"""Regression checks on archived aggregates and small, synthetic software fixtures."""

import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import build_browser as browser
from temporal_jacobians.cli import run_compare
from temporal_jacobians.encoding import compare_encoding


class AggregateChecks(unittest.TestCase):
    def setUp(self):
        self.data = browser.validated_data()
        self.summary = json.loads((browser.SOURCE / "analysis_summary.json").read_text(encoding="utf-8"))

    def test_published_counts(self):
        exact = [r for r in self.data["exact"] if r["condition"] == browser.EXACT]
        self.assertEqual(sum(int(r["successes"]) for r in exact), 60)
        self.assertEqual(sum(int(r["total"]) for r in exact), 60)
        self.assertEqual(len(self.data["cohorts"]), 60)
        self.assertEqual(sum(r["complete_recovery"] == "TRUE" for r in self.data["cohorts"]), 3)
        self.assertEqual(len(self.data["human"]), 24)
        self.assertFalse(any(-.005 <= float(r["ci_low"]) and float(r["ci_high"]) <= .005
                             for r in self.data["human"]))

    def test_distinct_denominators(self):
        # A toy exact-system comparison with one fewer success and observation.
        first = self.data["exact"][0]
        first.update(total="19", successes="19", ci_low="0.8318207759473837")
        self.summary["synthetic"].update(exact_total=59, exact_recovered=59)
        browser.check_recovery(self.data, self.summary["synthetic"])
        self.assertEqual(len(self.data["cohorts"]), 60)
        self.summary["synthetic"]["exact_total"] = 60
        with self.assertRaises(ValueError):
            browser.check_recovery(self.data, self.summary["synthetic"])

    def test_missing_dimension_and_duplicate_replicate(self):
        row = self.data["exact"].pop()
        with self.assertRaises(ValueError):
            browser.check_recovery(self.data, self.summary["synthetic"])
        self.data["exact"].append(row)
        self.data["cohorts"][1]["replicate"] = self.data["cohorts"][0]["replicate"]
        with self.assertRaises(ValueError):
            browser.check_recovery(self.data, self.summary["synthetic"])

    def test_invalid_specification_and_interval(self):
        rows = self.data["human"]
        for bad in [rows[0], dict(rows[-1], ci_high="nan"), dict(rows[-1], equivalence_margin=".05")]:
            with self.assertRaises(ValueError):
                browser.check_human(rows[:-1] + [bad], self.summary["human_prediction"])

    def test_rebuild_and_failure_under_optimization(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ("build_browser.py", "template.html"):
                shutil.copyfile(browser.ROOT / name, root / name)
            shutil.copytree(browser.SOURCE, root / "source-data")
            cmd = [sys.executable, "-O", "build_browser.py"]
            (root / "README.md").write_text("unrelated", encoding="utf-8")
            subprocess.run(cmd, cwd=root, check=True)
            page = root / "index.html"
            self.assertEqual(page.read_text(encoding="utf-8"),
                             (browser.ROOT / "index.html").read_text(encoding="utf-8"))
            prior = page.read_bytes()
            f = root / "source-data" / browser.TABLES["exact"]
            f.write_text(f.read_text(encoding="utf-8").replace("1,20,20,", "2,20,20,", 1), encoding="utf-8")
            result = subprocess.run(cmd, cwd=root, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Duplicate condition", result.stderr)
            self.assertEqual(page.read_bytes(), prior)

    def test_replace_error_preserves_previous_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copyfile(browser.ROOT / "template.html", root / "template.html")
            (root / "index.html").write_bytes(b"previous")
            with patch.object(browser, "ROOT", root), patch.object(os, "replace", side_effect=PermissionError):
                with self.assertRaises(PermissionError):
                    browser.build()
            self.assertEqual((root / "index.html").read_bytes(), b"previous")
            self.assertFalse(list(root.glob(".index-*.tmp")))


class SplitChecks(unittest.TestCase):
    def setUp(self):
        self.ids = ["01", "02", "03", "04"]
        self.people = [p for p in self.ids for _ in range(4)]
        self.base = np.tile([[0.], [1.], [2.], [3.]], (4, 1))
        self.extra = self.base**2
        self.y = self.base + self.extra

    def test_exact_ids(self):
        result = compare_encoding(self.base, self.extra, self.y, self.people, ["03", "04"])
        self.assertEqual([p["participant"] for p in result["participant_scores"]], ["03", "04"])
        self.assertEqual(result["n_development"], 2)

    def test_ambiguous_ids(self):
        for bad in ["", " ", " 01", "01 ", "０３", "0\u200b1", None, 1]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                compare_encoding(self.base, self.extra, self.y, [bad] + self.people[1:], ["03", "04"])
        for group in [["03", "03", "04"], ["03", "4"], "0304", ["03 ", "04"]]:
            with self.subTest(group=group), self.assertRaises(ValueError):
                compare_encoding(self.base, self.extra, self.y, self.people, group)

    def test_cli_exact_matching_and_malformed_holdouts(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            args = SimpleNamespace(predictors=root/"x.csv", betas=[root/"y.npz"], baseline=["base"],
                                   features=["extra"], holdout=root/"people.txt", alpha=1, output=root/"out.json")
            ids = np.array([str(i) for i in range(len(self.people))])
            np.savez(args.betas[0], beta=self.y[::-1], event_id=ids[::-1], parcel_id=[1])
            with args.predictors.open("w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["event_id", "participant_id", "base", "extra"])
                writer.writerows(zip(ids, self.people, self.base[:, 0], self.extra[:, 0]))
            args.holdout.write_text("03\n04\n", encoding="utf-8-sig")
            with redirect_stdout(StringIO()):
                run_compare(args)
            expected = compare_encoding(self.base, self.extra, self.y, self.people, ["03", "04"], alpha=1)
            self.assertEqual(json.loads(args.output.read_text()), expected)
            for bad in ["03\n\n04\n", " 03\n04\n", "03\n04 \n", "03\n03\n04\n"]:
                args.holdout.write_text(bad, encoding="utf-8")
                with self.assertRaises(ValueError):
                    run_compare(args)
                self.assertEqual(json.loads(args.output.read_text()), expected)
