"""Legge lo snapshot UCI o lo recupera se manca. Non sovrascrive i file."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
import pandas as pd

from .config import COLUMNS, CSV, FEATURES, N_ROWS, SHA256, URL


def parse_csv(raw: bytes) -> pd.DataFrame:
    df = pd.read_csv(BytesIO(raw), sep=";", header=None, skip_blank_lines=False)
    if df.shape != (N_ROWS, len(COLUMNS)):
        raise ValueError(f"Dimensioni inattese: {df.shape}")
    df.columns = COLUMNS
    df = df.apply(pd.to_numeric, errors="raise")
    if not np.isfinite(df.to_numpy()).all():
        raise ValueError("Valori mancanti o non finiti")
    if (df.nunique() < 2).any():
        raise ValueError("Colonna costante, correlazione non definita")
    return df


def verify(raw: bytes) -> pd.DataFrame:
    digest = sha256(raw).hexdigest()
    if digest != SHA256:
        raise ValueError(f"SHA-256 diverso dallo snapshot UCI: {digest}. Verificare la fonte.")
    return parse_csv(raw)


def load_data(path: Path = CSV) -> pd.DataFrame:
    return verify(path.read_bytes())


def fetch(path: Path = CSV) -> None:
    if path.exists():
        load_data(path)
        print("Copia locale già verificata. Nessun download necessario.")
        return
    with urlopen(URL, timeout=30) as response:
        with ZipFile(BytesIO(response.read())) as archive:
            raw = archive.read(CSV.name)
    verify(raw)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as file:
        file.write(raw)
    print("CSV recuperato da UCI e verificato.")


def audit(df: pd.DataFrame) -> dict[str, int]:
    counts = df.groupby(list(FEATURES), dropna=False).size()
    return {
        "righe": len(df),
        "colonne": df.shape[1],
        "mancanti": int(df.isna().sum().sum()),
        "duplicati_integrali_oltre_il_primo": int(df.duplicated().sum()),
        "profili_distinti": len(counts),
        "profili_ripetuti": int((counts > 1).sum()),
        "righe_con_profilo_ripetuto": int(counts[counts > 1].sum()),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="scarica da UCI se assente")
    if parser.parse_args().fetch:
        fetch()
    for name, value in audit(load_data()).items():
        print(f"{name} = {value}")
    print("A21 | dati verificati")
