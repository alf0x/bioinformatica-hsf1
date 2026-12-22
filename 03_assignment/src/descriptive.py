"""Calcolo delle statistiche descrittive del dataset QSAR."""

import pandas as pd

from .config import ROOT
from .dataset import load_data


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    """Restituisce le statistiche descrittive delle variabili."""

    table = df.describe().T.rename(
        columns={
            "count": "n",
            "25%": "q1",
            "50%": "median",
            "75%": "q3",
        }
    )

    table.index.name = "variable"

    table["n"] = table["n"].astype(int)

    table.insert(1, "n_unique", df.nunique())

    table["iqr"] = table["q3"] - table["q1"]

    return table


def main() -> None:
    """Esegue l'analisi descrittiva ed esporta i risultati."""

    df = load_data()

    table = summarize(df)

    output = ROOT / "results" / "tables" / "descriptive_statistics.csv"

    output.parent.mkdir(parents=True, exist_ok=True)

    table.to_csv(output)

    print(table.round(3).to_string())

    print(f"\nRisultati salvati in {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
