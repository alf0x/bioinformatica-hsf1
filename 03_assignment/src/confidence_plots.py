"""Intervalli bootstrap al 95% per le associazioni con pLC50."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import MultipleLocator

from .config import FEATURES, ROOT


def draw_series(ax, table, name, y, color, marker, label):
    """Disegna gli intervalli percentili e le stime originali."""

    low = table[f"{name}_low"]
    high = table[f"{name}_high"]

    # Segmenti degli intervalli di confidenza.
    ax.hlines(
        y,
        low,
        high,
        color=color,
        linewidth=1.8,
    )

    # Estremi degli intervalli.
    ax.plot(
        low,
        y,
        "|",
        color=color,
        markersize=7,
    )

    ax.plot(
        high,
        y,
        "|",
        color=color,
        markersize=7,
    )

    # Stime puntuali sul campione originale.
    ax.scatter(
        table[name],
        y,
        color=color,
        marker=marker,
        s=48,
        edgecolor="white",
        linewidth=0.7,
        zorder=3,
        label=label,
    )


def main():
    """Genera i grafici degli intervalli bootstrap."""

    plt.rcParams["pdf.fonttype"] = 42

    path = ROOT / "results" / "tables" / "bootstrap.csv"

    table = pd.read_csv(
        path,
        index_col="descriptor",
    ).loc[list(FEATURES)]

    y = np.arange(len(table))

    # Creazione dei due pannelli.
    fig, (left, right) = plt.subplots(
        1,
        2,
        figsize=(10, 5.8),
        sharey=True,
        gridspec_kw={
            "width_ratios": [1.55, 1],
        },
    )

    # Stile comune dei pannelli.
    for ax in (left, right):
        # Bande alternate per facilitare la lettura.
        for i in y[::2]:
            ax.axhspan(
                i - 0.5,
                i + 0.5,
                color="#f0f4f8",
                zorder=0,
            )

        # Linea di riferimento in corrispondenza dello zero.
        ax.axvline(
            0,
            color="#475569",
            linestyle="--",
            linewidth=1,
        )

        ax.spines[["top", "right", "left"]].set_visible(False)

        ax.tick_params(
            axis="y",
            length=0,
            pad=8,
        )

        ax.margins(x=0.07)

    # Etichette dei descrittori.
    left.set_yticks(y, table.index)

    left.set_ylim(
        len(y) - 0.5,
        -0.5,
    )

    # Titoli.
    left.set_title(
        "A   Correlazioni con pLC50",
        loc="left",
        weight="bold",
        pad=10,
    )

    right.set_title(
        "B   Differenza con segno",
        loc="left",
        weight="bold",
        pad=10,
    )

    # Etichette degli assi.
    left.set_xlabel("Coefficiente di correlazione")
    right.set_xlabel("D = r − ρ")

    left.xaxis.set_major_locator(MultipleLocator(0.2))

    right.xaxis.set_major_locator(MultipleLocator(0.05))

    # Pearson.
    draw_series(
        left,
        table,
        "pearson",
        y - 0.15,
        "#205f99",
        "o",
        "Pearson (r)",
    )

    # Spearman.
    draw_series(
        left,
        table,
        "spearman",
        y + 0.15,
        "#b34218",
        "s",
        "Spearman (ρ)",
    )

    # Differenza con segno.
    draw_series(
        right,
        table,
        "diff",
        y,
        "#12675e",
        "D",
        "Differenza (r − ρ)",
    )

    # Legenda condivisa.
    fig.legend(
        loc="upper center",
        ncol=3,
        frameon=False,
    )

    fig.tight_layout(
        rect=(0, 0, 1, 0.92),
        w_pad=2,
    )

    # Esportazione nei formati PDF e PNG.
    output = ROOT / "results" / "figures"

    output.mkdir(parents=True, exist_ok=True)

    for ext in ("pdf", "png"):
        path = output / f"confidence_intervals.{ext}"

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
