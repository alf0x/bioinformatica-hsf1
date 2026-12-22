"""Test dell'analisi di sensibilità."""

import unittest

import pandas as pd

from src.config import FEATURES, TARGET
from src.dataset import load_data
from src.sensitivity import aggregate_profiles, sensitivity


class SensitivityTests(unittest.TestCase):
    def test_profile_mean(self):
        """Verifica la media del target per profili identici."""

        df = pd.DataFrame({x: [0, 0, 1] for x in FEATURES})

        df[TARGET] = [3.0, 5.0, 7.0]

        profiles = aggregate_profiles(df)

        self.assertEqual(
            profiles[TARGET].tolist(),
            [4.0, 7.0],
        )

    def test_real_profiles(self):
        """Verifica numero e unicità dei profili del dataset UCI."""

        df = load_data()

        profiles = aggregate_profiles(df)

        self.assertEqual(len(profiles), 537)

        self.assertFalse(profiles.duplicated(subset=list(FEATURES)).any())

    def test_unique_profiles_unchanged(self):
        """Verifica l'invarianza su un dataset già aggregato."""

        profiles = aggregate_profiles(load_data())

        result = sensitivity(profiles)

        for method in ("pearson", "spearman"):
            self.assertTrue(result[f"abs_change_{method}"].lt(1e-12).all())

        self.assertTrue(result["rank_full"].equals(result["rank_profiles"]))


if __name__ == "__main__":
    unittest.main()
