"""Controllo esplorativo post hoc sulla coppia TPSA(Tot) e H-050."""

import pandas as pd

from .config import ROOT
from .dataset import load_data


def compare_extremes(df):
    """Confronta le correlazioni con e senza i due valori estremi."""

    # Esclusione temporanea delle osservazioni con H-050 pari a 16 e 18.
    reduced = df.loc[df["H-050"] < 16]

    rows = []

    for label, sample in [
        ("full", df),
        ("H-050 < 16", reduced),
    ]:
        x = sample["TPSA(Tot)"]
        y = sample["H-050"]

        r = x.corr(y)
        rho = x.corr(y, method="spearman")

        rows.append(
            {
                "sample": label,
                "n": len(sample),
                "pearson": r,
                "spearman": rho,
                "delta": abs(r - rho),
            }
        )

    return pd.DataFrame(rows)


def main():
    """Esegue ed esporta il controllo esplorativo."""

    table = compare_extremes(load_data())

    output = ROOT / "results" / "tables" / "posthoc_extremes.csv"

    output.parent.mkdir(parents=True, exist_ok=True)

    table.to_csv(output, index=False)

    print(table.round(6).to_string(index=False))

    print(f"Salvato {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
