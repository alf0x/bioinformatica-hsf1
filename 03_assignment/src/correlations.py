"""Calcolo, verifica e confronto delle correlazioni di Pearson e Spearman."""

from itertools import combinations

import numpy as np
import pandas as pd

from .config import COLUMNS, ROOT, TARGET, TOP_FEATURES, TOP_TARGET
from .dataset import load_data


def compute_matrices(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Calcola le due matrici nell'ordine delle colonne UCI."""

    data = df.loc[:, list(COLUMNS)]

    pearson = data.corr(method="pearson")
    spearman = data.corr(method="spearman")

    return pearson, spearman


def check_matrix(matrix: pd.DataFrame) -> None:
    """Verifica etichette, valori e proprietà della matrice."""

    values = matrix.to_numpy()

    if tuple(matrix.index) != COLUMNS or tuple(matrix.columns) != COLUMNS:
        raise ValueError("Dimensioni o etichette inattese")

    if not np.isfinite(values).all():
        raise ValueError("Coefficienti mancanti o non finiti")

    if not np.allclose(values, values.T, atol=1e-12, rtol=0):
        raise ValueError("Matrice non simmetrica")

    if not np.allclose(np.diag(values), 1.0, atol=1e-12, rtol=0):
        raise ValueError("Diagonale diversa da 1")

    if (np.abs(values) > 1 + 1e-12).any():
        raise ValueError("Coefficiente fuori da [-1, 1]")


def compare_pairs(
    pearson: pd.DataFrame,
    spearman: pd.DataFrame,
    n: int,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Ordina le coppie per scarto assoluto, separando quelle con il target."""

    rows = []

    for x, y in combinations(COLUMNS, 2):
        r = pearson.at[x, y]
        rho = spearman.at[x, y]

        rows.append(
            {
                "x": x,
                "y": y,
                "n": n,
                "pearson": r,
                "spearman": rho,
                "delta": abs(r - rho),
            }
        )

    table = pd.DataFrame(rows).sort_values(
        "delta",
        ascending=False,
        kind="stable",
    )

    # Il target è l'ultima colonna in COLUMNS.
    is_target = table["y"] == TARGET

    target_pairs = table[is_target].reset_index(drop=True)
    feature_pairs = table[~is_target].reset_index(drop=True)

    return target_pairs, feature_pairs


def main() -> None:
    """Esegue l'analisi ed esporta matrici e graduatorie."""

    df = load_data()

    pearson, spearman = compute_matrices(df)

    check_matrix(pearson)
    check_matrix(spearman)

    target_pairs, feature_pairs = compare_pairs(
        pearson,
        spearman,
        len(df),
    )

    output = ROOT / "results" / "tables"
    output.mkdir(parents=True, exist_ok=True)

    pearson.to_csv(
        output / "pearson_matrix.csv",
        index_label="variable",
    )

    spearman.to_csv(
        output / "spearman_matrix.csv",
        index_label="variable",
    )

    target_pairs.to_csv(
        output / "target_pairs.csv",
        index=False,
    )

    feature_pairs.to_csv(
        output / "feature_pairs.csv",
        index=False,
    )

    print("\nDESCRITTORI E TARGET")
    print(target_pairs.round(6).to_string(index=False))

    print("\nCOPPIE DA APPROFONDIRE")

    selected = pd.concat(
        [
            target_pairs.head(TOP_TARGET),
            feature_pairs.head(TOP_FEATURES),
        ]
    )

    print(selected.round(6).to_string(index=False))

    print(f"\nCoppie con target: {len(target_pairs)}")
    print(f"Coppie fra descrittori: {len(feature_pairs)}")

    print(f"Risultati salvati in {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
