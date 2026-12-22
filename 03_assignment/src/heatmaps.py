"""Heatmap comparative delle correlazioni del dataset A21."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

from .config import COLUMNS, ROOT, TARGET
from .correlations import check_matrix, compute_matrices
from .dataset import load_data


def draw_matrix(ax, matrix, title):
    """Disegna una matrice con valori annotati e scala comune."""

    check_matrix(matrix)

    values = matrix.to_numpy()
    n = len(COLUMNS)

    # Disegno della matrice.
    mesh = ax.pcolormesh(
        values,
        cmap="RdBu",
        vmin=-1,
        vmax=1,
        edgecolors="white",
        linewidth=0.6,
    )

    ax.invert_yaxis()
    ax.set_aspect("equal")

    ax.set_title(
        title,
        fontsize=14,
        weight="bold",
        pad=10,
    )

    # Posizionamento delle etichette al centro delle celle.
    centers = np.arange(n) + 0.5

    ax.set_xticks(
        centers,
        COLUMNS,
        rotation=45,
        ha="right",
    )

    ax.set_yticks(centers, COLUMNS)

    ax.tick_params(
        length=0,
        labelsize=10,
    )

    ax.spines[:].set_visible(False)

    # Individuazione della riga del target.
    target = COLUMNS.index(TARGET)

    # Annotazione dei coefficienti.
    for i, j in np.ndindex(values.shape):
        value = values[i, j]

        ax.text(
            j + 0.5,
            i + 0.5,
            f"{value:.2f}",
            ha="center",
            va="center",
            fontsize=9.5,
            color="white" if abs(value) >= 0.62 else "#142333",
            weight="bold" if i == target else "normal",
        )

    # Evidenziazione della riga pLC50.
    ax.add_patch(
        Rectangle(
            (0, target),
            n,
            1,
            fill=False,
            edgecolor="#142333",
            linewidth=1.5,
            clip_on=False,
        )
    )

    return mesh


def main():
    """Genera ed esporta le heatmap comparative."""

    # Incorporazione dei font TrueType nel PDF.
    plt.rcParams["pdf.fonttype"] = 42

    df = load_data()

    pearson, spearman = compute_matrices(df)

    fig, axes = plt.subplots(
        1,
        2,
        figsize=(11, 6.2),
        layout="constrained",
    )

    draw_matrix(
        axes[0],
        pearson,
        "A   Pearson (r)",
    )

    mesh = draw_matrix(
        axes[1],
        spearman,
        "B   Spearman (ρ)",
    )

    # Barra cromatica condivisa.
    fig.colorbar(
        mesh,
        ax=axes,
        orientation="horizontal",
        ticks=[-1, -0.5, 0, 0.5, 1],
        shrink=0.65,
        aspect=40,
        pad=0.04,
        label="Coefficiente di correlazione",
    )

    output = ROOT / "results" / "figures"

    output.mkdir(parents=True, exist_ok=True)

    # Esportazione nei formati PDF e PNG.
    for ext in ("pdf", "png"):
        path = output / f"correlation_heatmaps.{ext}"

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
