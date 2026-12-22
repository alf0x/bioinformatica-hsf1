import os
import unittest
from io import BytesIO, StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

os.environ["MPLBACKEND"] = "Agg"
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

from src.config import COLUMNS, CSV, SEED, TARGET
from src.dataset import audit, fetch, load_data, parse_csv, verify


class SetupTests(unittest.TestCase):
    def test_snapshot(self):
        df = load_data()
        self.assertEqual(tuple(df.columns), COLUMNS)
        self.assertEqual(df[TARGET].iloc[0], 3.740)
        self.assertEqual(df[TARGET].iloc[-1], 2.480)
        self.assertEqual(audit(df), {
            "righe": 546, "colonne": 9, "mancanti": 0,
            "duplicati_integrali_oltre_il_primo": 0, "profili_distinti": 537,
            "profili_ripetuti": 7, "righe_con_profilo_ripetuto": 16,
        })

    def test_modified_bytes(self):
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            verify(CSV.read_bytes() + b"\n")

    def test_malformed_data(self):
        raw = CSV.read_bytes()
        for bad in (raw.split(b"\n", 1)[1], raw.replace(b"3.740", b"NaN", 1)):
            with self.subTest(length=len(bad)), self.assertRaises(ValueError):
                parse_csv(bad)

    @patch("sys.stdout", new_callable=StringIO)
    def test_fetch_offline(self, _output):
        buffer = BytesIO()
        with ZipFile(buffer, "w") as archive:
            archive.writestr(CSV.name, CSV.read_bytes())
        buffer.seek(0)
        with TemporaryDirectory() as tmp, patch("src.dataset.urlopen", return_value=buffer) as url:
            out = Path(tmp) / "raw" / CSV.name
            fetch(out)
            self.assertEqual(out.read_bytes(), CSV.read_bytes())
            fetch(out)
            url.assert_called_once()
            out.write_bytes(b"modificato")
            with self.assertRaises(ValueError):
                fetch(out)
            self.assertEqual(out.read_bytes(), b"modificato")

    def test_scientific_stack(self):
        x = np.random.default_rng(SEED).normal(size=20)
        y = 1 - 2*x
        self.assertAlmostEqual(stats.pearsonr(x, y).statistic, -1.0)
        self.assertAlmostEqual(stats.spearmanr(x, y).statistic, -1.0)
        fig, ax = plt.subplots()
        ax.scatter(x, y)
        png = BytesIO()
        fig.savefig(png, format="png")
        plt.close(fig)
        self.assertTrue(png.getvalue().startswith(b"\x89PNG"))
