"""Confronto tra valori originali e ranghi per le tre coppie selezionate."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .config import ROOT, TOP_FEATURES, TOP_TARGET
from .dataset import load_data


def draw_panel(ax, x, y, ranked):
    """Disegna una coppia nei valori originali o nei ranghi medi."""

    if ranked:
        x = x.rank(method="average")
        y = y.rank(method="average")

    # Diagramma di dispersione.
    ax.scatter(
        x,
        y,
        s=14,
        alpha=0.28,
        color="#246699",
        edgecolors="none",
    )

    # Retta ai minimi quadrati.
    slope, intercept = np.polyfit(x, y, 1)

    limits = np.array(
        [
            x.min(),
            x.max(),
        ]
    )

    ax.plot(
        limits,
        slope * limits + intercept,
        color="#b34218",
        lw=1.8,
    )

    # Etichette degli assi.
    prefix = "Rango di " if ranked else ""

    ax.set_xlabel(prefix + x.name)
    ax.set_ylabel(prefix + y.name)

    # Gestione delle scale e delle variabili discrete.
    if ranked:
        ax.set_xlim(0, len(x) + 5)
        ax.set_ylim(0, len(y) + 5)

    else:
        if x.nunique() <= 12:
            ax.set_xticks(sorted(x.unique()))

        if y.nunique() <= 12:
            ax.set_yticks(sorted(y.unique()))

    # Stile grafico.
    ax.set_axisbelow(True)

    ax.grid(
        axis="y",
        color="#dde4ea",
        lw=0.6,
    )

    ax.spines[["top", "right"]].set_visible(False)

    ax.tick_params(labelsize=9)


def main():
    """Seleziona le coppie e genera i grafici comparativi."""

    plt.rcParams["pdf.fonttype"] = 42

    df = load_data()

    tables = ROOT / "results" / "tables"

    # Selezione automatica delle coppie dal ranking.
    pairs = pd.concat(
        [
            pd.read_csv(tables / "target_pairs.csv").head(TOP_TARGET),
            pd.read_csv(tables / "feature_pairs.csv").head(TOP_FEATURES),
        ],
        ignore_index=True,
    )

    fig, axes = plt.subplots(
        len(pairs),
        2,
        figsize=(9.4, 3.1 * len(pairs)),
        squeeze=False,
    )

    for i, pair in enumerate(pairs.itertuples(index=False)):
        left, right = axes[i]

        x = df[pair.x]
        y = df[pair.y]

        # Colonna sinistra: valori originali.
        draw_panel(
            left,
            x,
            y,
            ranked=False,
        )

        # Colonna destra: ranghi medi.
        draw_panel(
            right,
            x,
            y,
            ranked=True,
        )

        left.set_title(
            f"{pair.x} / {pair.y}",
            loc="left",
            weight="bold",
        )

        left.set_title(
            f"r = {pair.pearson:.3f}",
            loc="right",
            fontsize=10,
        )

        right.set_title(
            f"ρ = {pair.spearman:.3f}",
            loc="left",
            fontsize=10,
        )

        right.set_title(
            f"Δ = {pair.delta:.3f}",
            loc="right",
            fontsize=10,
        )

    # Intestazioni delle colonne.
    fig.text(
        0.27,
        0.975,
        "Valori originali",
        ha="center",
        weight="bold",
        fontsize=14,
    )

    fig.text(
        0.76,
        0.975,
        "Ranghi medi",
        ha="center",
        weight="bold",
        fontsize=14,
    )

    fig.tight_layout(
        rect=(0, 0, 1, 0.96),
        h_pad=2,
        w_pad=1.5,
    )

    # Esportazione delle figure.
    output = ROOT / "results" / "figures"

    output.mkdir(parents=True, exist_ok=True)

    for ext in ("pdf", "png"):
        path = output / f"top_pairs.{ext}"

        metadata = {"CreationDate": None} if ext == "pdf" else {}

        fig.savefig(
            path,
            dpi=300,
            bbox_inches="tight",
            metadata=metadata,
        )

        print(f"Salvato {path.relative_to(ROOT)}")

    plt.close(fig)


if __name__ == "__main__":
    main()
