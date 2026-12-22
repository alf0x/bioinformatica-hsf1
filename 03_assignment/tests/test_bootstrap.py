"""Test del bootstrap appaiato."""

import unittest

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

from src.bootstrap import bootstrap
from src.config import FEATURES, TARGET
from src.dataset import load_data


class BootstrapTests(unittest.TestCase):
    def test_reproducibility(self):
        """Verifica la riproducibilità a parità di seed."""

        df = load_data()

        a = bootstrap(df, n_boot=20, seed=42)
        b = bootstrap(df, n_boot=20, seed=42)

        pd.testing.assert_frame_equal(
            a,
            b,
            check_exact=True,
        )

    def test_paired_difference(self):
        """Confronta l'intervallo della differenza con SciPy."""

        df = load_data()

        result = bootstrap(df, n_boot=30, seed=7)

        rng = np.random.default_rng(7)

        diffs = []

        for _ in range(30):
            indices = rng.integers(
                0,
                len(df),
                size=len(df),
            )

            sample = df.iloc[indices]

            x = sample["C-040"]
            y = sample[TARGET]

            r = pearsonr(x, y).statistic
            rho = spearmanr(x, y).statistic

            diffs.append(r - rho)

        np.testing.assert_allclose(
            result.loc[
                "C-040",
                ["diff_low", "diff_high"],
            ],
            np.percentile(diffs, [2.5, 97.5]),
            atol=1e-12,
            rtol=0,
        )

    def test_constant_replicates(self):
        """Verifica la gestione delle repliche non definite."""

        df = pd.DataFrame({x: range(6) for x in FEATURES})

        df["C-040"] = [0, 0, 0, 0, 0, 1]

        df[TARGET] = range(6)

        result = bootstrap(
            df,
            n_boot=50,
            seed=42,
        )

        self.assertGreater(
            result.loc["C-040", "n_invalid"],
            0,
        )

        self.assertEqual(
            result.loc["MLOGP", "n_valid"],
            50,
        )

        self.assertTrue((result["n_valid"] + result["n_invalid"] == 50).all())


if __name__ == "__main__":
    unittest.main()
