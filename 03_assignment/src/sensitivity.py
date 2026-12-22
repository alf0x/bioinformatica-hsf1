"""Analisi di sensibilità delle correlazioni ai profili ripetuti."""

import pandas as pd

from .config import FEATURES, ROOT, TARGET
from .correlations import check_matrix, compare_pairs, compute_matrices
from .dataset import load_data


def aggregate_profiles(df: pd.DataFrame) -> pd.DataFrame:
    """Assegna a ogni profilo la media dei suoi valori di pLC50."""

    return df.groupby(
        list(FEATURES),
        as_index=False,
        sort=False,
    )[TARGET].mean()


def target_ranking(df: pd.DataFrame) -> pd.DataFrame:
    """Calcola la graduatoria per delta usando il descrittore come indice."""

    pearson, spearman = compute_matrices(df)

    check_matrix(pearson)
    check_matrix(spearman)

    pairs, _ = compare_pairs(
        pearson,
        spearman,
        len(df),
    )

    pairs["rank"] = range(1, len(pairs) + 1)

    return pairs.drop(columns="y").set_index("x")


def sensitivity(df: pd.DataFrame) -> pd.DataFrame:
    """Confronta le graduatorie abbinando i descrittori per nome."""

    full = target_ranking(df)

    profiles = target_ranking(aggregate_profiles(df))

    table = full.join(
        profiles,
        lsuffix="_full",
        rsuffix="_profiles",
        validate="one_to_one",
    )

    for method in ("pearson", "spearman"):
        table[f"abs_change_{method}"] = (
            table[f"{method}_profiles"] - table[f"{method}_full"]
        ).abs()

    return table


def main() -> None:
    """Esegue l'analisi di sensibilità ed esporta i risultati."""

    table = sensitivity(load_data())

    output = ROOT / "results" / "tables" / "sensitivity.csv"

    output.parent.mkdir(parents=True, exist_ok=True)

    table.to_csv(output, index_label="descriptor")

    columns = [
        "rank_full",
        "rank_profiles",
        "delta_full",
        "delta_profiles",
        "abs_change_pearson",
        "abs_change_spearman",
    ]

    print("\nANALISI DI SENSIBILITÀ\n")

    print(table[columns].round(6).to_string())

    print(f"\nRisultati salvati in {output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
