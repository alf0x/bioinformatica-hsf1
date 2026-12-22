"""Intervalli bootstrap percentili per le correlazioni con pLC50."""

import numpy as np
import pandas as pd

from .config import FEATURES, N_BOOTSTRAP, ROOT, SEED, TARGET
from .correlations import compute_matrices
from .dataset import load_data


def coefficients(df: pd.DataFrame) -> np.ndarray:
    """Una riga per descrittore, tre colonne per r, rho e r - rho."""

    pearson, spearman = compute_matrices(df)

    r = pearson.loc[list(FEATURES), TARGET].to_numpy()
    rho = spearman.loc[list(FEATURES), TARGET].to_numpy()

    return np.column_stack((r, rho, r - rho))


def bootstrap(
    df: pd.DataFrame,
    n_boot: int = N_BOOTSTRAP,
    seed: int = SEED,
) -> pd.DataFrame:
    """Ricampiona righe intere e calcola gli intervalli al 95%."""

    if n_boot < 1:
        raise ValueError("Il numero di repliche deve essere positivo")

    rng = np.random.default_rng(seed)

    observed = coefficients(df)

    samples = np.empty((n_boot, len(FEATURES), 3))

    # Generazione dei campioni bootstrap.
    for b in range(n_boot):
        indices = rng.integers(
            0,
            len(df),
            size=len(df),
        )

        samples[b] = coefficients(df.iloc[indices])

    rows = []

    # Calcolo degli intervalli per ciascun descrittore.
    for j, feature in enumerate(FEATURES):
        values = samples[:, j, :]

        # Esclude le repliche con correlazioni non definite.
        valid = np.isfinite(values).all(axis=1)

        n_valid = int(valid.sum())

        if n_valid == 0:
            raise ValueError(f"Nessuna replica valida per {feature}")

        low, high = np.percentile(
            values[valid],
            [2.5, 97.5],
            axis=0,
        )

        row = {
            "descriptor": feature,
            "n_valid": n_valid,
            "n_invalid": n_boot - n_valid,
        }

        for k, name in enumerate(("pearson", "spearman", "diff")):
            row[name] = observed[j, k]
            row[f"{name}_low"] = low[k]
            row[f"{name}_high"] = high[k]

        rows.append(row)

    return pd.DataFrame(rows).set_index("descriptor")


def main() -> None:
    """Esegue il bootstrap ed esporta i risultati."""

    table = bootstrap(load_data())

    output = ROOT / "results" / "tables" / "bootstrap.csv"

    output.parent.mkdir(parents=True, exist_ok=True)

    table.to_csv(output)

    print(f"\nBootstrap: {N_BOOTSTRAP} repliche, seed {SEED}\n")

    print(table.round(5).to_string())

    print(f"\nRisultati salvati in {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
