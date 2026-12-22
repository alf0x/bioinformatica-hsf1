"""Parametri condivisi. Annotare in docs/protocollo.md eventuali modifiche."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "raw" / "qsar_aquatic_toxicity.csv"
URL = "https://archive.ics.uci.edu/static/public/505/qsar+aquatic+toxicity.zip"
SHA256 = "cee55fadc4b021d3ff1567612a7ac32d7e212845a4ca9eb3ef983b78e0c17856"
FEATURES = ("TPSA(Tot)", "SAacc", "H-050", "MLOGP", "RDCHI", "GATS1p", "nN", "C-040")
TARGET = "pLC50"
COLUMNS = (*FEATURES, TARGET)
N_ROWS = 546

SEED = 42
N_BOOTSTRAP = 2000
TOP_TARGET = 2
TOP_FEATURES = 1
