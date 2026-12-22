"""Verifica delle correlazioni e delle graduatorie di A21."""

import unittest
from itertools import combinations

import numpy as np
from scipy.stats import pearsonr, spearmanr

from src.config import COLUMNS, FEATURES, TARGET
from src.correlations import check_matrix, compare_pairs, compute_matrices
from src.dataset import load_data


class CorrelationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Carica il dataset e calcola le matrici una sola volta."""

        cls.df = load_data()

        cls.r, cls.rho = compute_matrices(cls.df)

    def test_against_scipy(self):
        """Confronta tutti i coefficienti con quelli di SciPy."""

        for x, y in combinations(COLUMNS, 2):
            with self.subTest(x=x, y=y):
                a, b = self.df[x], self.df[y]

                self.assertAlmostEqual(
                    self.r.at[x, y],
                    pearsonr(a, b).statistic,
                    places=12,
                )

                self.assertAlmostEqual(
                    self.rho.at[x, y],
                    spearmanr(a, b).statistic,
                    places=12,
                )

    def test_rankings(self):
        """Verifica completezza, ordinamento e differenze."""

        target, features = compare_pairs(
            self.r,
            self.rho,
            len(self.df),
        )

        expected = (
            [(x, TARGET) for x in FEATURES],
            list(combinations(FEATURES, 2)),
        )

        for table, pairs in zip((target, features), expected):
            self.assertCountEqual(
                zip(table["x"], table["y"]),
                pairs,
            )

            self.assertTrue(table["n"].eq(len(self.df)).all())

            self.assertTrue(table["delta"].is_monotonic_decreasing)

            np.testing.assert_allclose(
                table["delta"],
                (table["pearson"] - table["spearman"]).abs(),
            )

    def test_tie_order(self):
        """Verifica l'ordine UCI in caso di differenze identiche."""

        target, features = compare_pairs(
            self.r,
            self.r,
            len(self.df),
        )

        self.assertEqual(
            list(target["x"]),
            list(FEATURES),
        )

        self.assertEqual(
            list(zip(features["x"], features["y"])),
            list(combinations(FEATURES, 2)),
        )

    def test_asymmetry(self):
        """Verifica che una matrice non simmetrica venga rifiutata."""

        bad = self.r.copy()

        bad.iloc[0, 1] = 0.0

        with self.assertRaisesRegex(ValueError, "simmetrica"):
            check_matrix(bad)


if __name__ == "__main__":
    unittest.main()
