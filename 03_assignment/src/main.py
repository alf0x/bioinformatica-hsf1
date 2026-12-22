"""Rigenera le tabelle e le figure dell'assignment A21."""

from . import descriptive, correlations, sensitivity, bootstrap, posthoc
from . import heatmaps, scatterplots, top_pairs, confidence_plots


def main():
    """Esegue tutti i moduli nell'ordine delle loro dipendenze."""

    steps = (
        descriptive,
        correlations,
        sensitivity,
        bootstrap,
        posthoc,
        heatmaps,
        scatterplots,
        top_pairs,
        confidence_plots,
    )

    for i, module in enumerate(steps, start=1):
        print(f"\n[{i}/{len(steps)}] {module.__name__}")

        module.main()

    print("\nA21 | Analisi completata")


if __name__ == "__main__":
    main()
