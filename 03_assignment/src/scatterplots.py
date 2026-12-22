"""Otto relazioni marginali tra descrittori e pLC50."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .config import FEATURES, ROOT, TARGET
from .dataset import load_data


def group_means(x, y):
    """Medie e numerosità per livello o per intervallo quantile."""

    if x.nunique() <= 12:
        groups = x
    else:
        groups = pd.qcut(
            x,
            10,
            duplicates="drop",
        )

    data = pd.DataFrame(
        {
            "x": x,
            "y": y,
        }
    )

    return data.groupby(
        groups,
        observed=True,
        sort=True,
    ).agg(
        mean_x=("x", "mean"),
        mean_y=("y", "mean"),
        n=("y", "size"),
    )


def draw_panel(ax, x, y):
    """Disegna il diagramma di dispersione di un descrittore."""

    means = group_means(x, y)

    r = x.corr(y)
    rho = x.corr(y, method="spearman")

    # Osservazioni originali.
    ax.scatter(
        x,
        y,
        s=12,
        color="#246699",
        alpha=0.28,
        edgecolors="none",
        label="Composti",
    )

    # Retta di regressione ai minimi quadrati.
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
        linewidth=1.7,
        label="Retta ai minimi quadrati",
    )

    # Medie osservate per gruppo.
    ax.scatter(
        means["mean_x"],
        means["mean_y"],
        marker="D",
        s=32,
        color="#15283a",
        edgecolors="white",
        linewidths=0.8,
        zorder=3,
        label="Medie per gruppo",
    )

    # Titolo e coefficienti di correlazione.
    ax.set_title(
        x.name,
        loc="left",
        weight="bold",
        fontsize=12,
    )

    ax.set_title(
        f"r = {r:.3f}    ρ = {rho:.3f}    Δ = {abs(r - rho):.3f}",
        loc="right",
        fontsize=9.5,
    )

    # Numerosità dei gruppi da sinistra verso destra.
    counts = " · ".join(map(str, means["n"]))

    ax.set_xlabel(
        f"n per gruppo →  {counts}",
        fontsize=9,
    )

    # Per i descrittori discreti mostra tutti i livelli.
    if x.nunique() <= 12:
        ax.set_xticks(sorted(x.unique()))

    # Stile grafico.
    ax.set_axisbelow(True)

    ax.grid(
        axis="y",
        color="#dde4ea",
        linewidth=0.6,
    )

    ax.spines[["top", "right"]].set_visible(False)

    ax.tick_params(labelsize=9)


def main():
    """Genera ed esporta gli otto diagrammi di dispersione."""

    plt.rcParams["pdf.fonttype"] = 42

    df = load_data()

    y = df[TARGET]

    fig, axes = plt.subplots(
        4,
        2,
        figsize=(9.4, 11.6),
        sharey=True,
    )

    # Generazione degli otto pannelli.
    for ax, feature in zip(axes.flat, FEATURES):
        draw_panel(ax, df[feature], y)

    # Etichetta dell'asse verticale.
    for ax in axes[:, 0]:
        ax.set_ylabel("pLC50")

    # Scala verticale comune.
    axes[0, 0].set_ylim(
        y.min() - 0.4,
        y.max() + 0.4,
    )

    # Legenda condivisa.
    handles, labels = axes[0, 0].get_legend_handles_labels()

    fig.legend(
        handles,
        labels,
        loc="upper center",
        ncol=3,
        frameon=False,
    )

    fig.tight_layout(
        rect=(0, 0, 1, 0.965),
        h_pad=1.8,
        w_pad=1.8,
    )

    # Esportazione della figura.
    output = ROOT / "results" / "figures"

    output.mkdir(parents=True, exist_ok=True)

    for ext in ("pdf", "png"):
        path = output / f"scatterplots.{ext}"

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
