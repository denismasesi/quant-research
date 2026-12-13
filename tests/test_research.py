"""Run from the root with python -m unittest discover -s tests -v."""
import csv
import math
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "replications" / "2002-lo-sharpe-ratios"
STUDY = ROOT / "studies" / "return-persistence"
ar_multiplier = runpy.run_path(str(PAPER / "run.py"))["ar_multiplier"]
factors = runpy.run_path(str(STUDY / "run.py"))["factors"]


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class PaperChecks(unittest.TestCase):
    def test_published_precision(self):
        targets = rows(PAPER / "targets.csv")
        self.assertEqual([float(r["rho"]) for r in targets], [i / 10 for i in range(-9, 10)])
        for row in targets:
            self.assertEqual(f'{ar_multiplier(12, float(row["rho"])):.2f}', row["reported"])

    def test_closed_form_equation_22(self):
        for q in (1, 2, 12, 250):
            for r in (-0.9, -0.2, 0.0, 0.4, 0.9):
                scale = 1 + (2 * r / (1 - r)) * (1 - (1 - r**q) / (q * (1 - r)))
                self.assertAlmostEqual(ar_multiplier(q, r), math.sqrt(q / scale), places=10)

    def test_uncorrelated_and_one_period(self):
        self.assertAlmostEqual(ar_multiplier(12, 0), math.sqrt(12))
        self.assertEqual(ar_multiplier(1, 0.9), 1.0)

    def test_invalid_inputs(self):
        for q, rho in ((0, 0), (12, -1), (12, 1)):
            with self.assertRaises(ValueError):
                ar_multiplier(q, rho)

    def test_comparison_csv(self):
        results = rows(PAPER / "results" / "comparison.csv")
        targets = rows(PAPER / "targets.csv")
        self.assertEqual(len(results), len(targets))
        for row, src in zip(results, targets):
            self.assertEqual((row["rho"], row["reported"]), (src["rho"], src["reported"]))
            calc = ar_multiplier(12, float(src["rho"]))
            self.assertEqual(row["computed"], f"{calc:.8f}")
            self.assertEqual(row["computed_minus_reported"], f'{calc - float(src["reported"]):.8f}')
            self.assertEqual(row["match_2dp"], "yes")


class StudyChecks(unittest.TestCase):
    def test_first_divergence(self):
        self.assertEqual(factors(1), (1, 1, 1))
        _, ma, ar = factors(2)
        self.assertEqual(ma, ar)
        self.assertAlmostEqual(ma, 2 / math.sqrt(2.8))
        _, ma, ar = factors(3)
        self.assertAlmostEqual(ma, 3 / math.sqrt(4.60))
        self.assertAlmostEqual(ar, 3 / math.sqrt(4.92))

    def test_against_finite_sums(self):
        for q in range(1, 13):
            base, ma, ar = factors(q)
            self.assertAlmostEqual(base, math.sqrt(q))
            self.assertAlmostEqual(ma, q / math.sqrt(q + 2 * (q - 1) * 0.4))
            self.assertAlmostEqual(ar, ar_multiplier(q, 0.4))
            if q > 2:
                self.assertLess(ar, ma)
                self.assertLess(ma, base)

    def test_horizons_csv(self):
        table = rows(STUDY / "results" / "horizons.csv")
        self.assertEqual([int(row["months"]) for row in table], list(range(1, 13)))
        for q, row in enumerate(table, 1):
            base, ma, ar = factors(q)
            for key, value in zip(("uncorrelated", "ma1", "ar1", "ma1_minus_ar1"),
                                  (base, ma, ar, ma - ar)):
                self.assertEqual(row[key], f"{value:.8f}")
