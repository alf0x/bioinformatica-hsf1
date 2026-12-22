# A21 · Struttura delle relazioni tra descrittori molecolari

Strumenti Formali per la Bioinformatica · Parte 3 · a.a. 2026/27

> La relazione tra descrittori e target di tossicità è prevalentemente lineare?

Analisi descrittiva delle associazioni fra otto descrittori molecolari e la tossicità a 48 ore per *Daphnia magna*. Lavoriamo su tutti i 546 record. La risposta è già in scala −log₁₀(LC₅₀ espressa in mol/L). Nel codice si chiama `pLC50`.

**Stato iniziale** · Ambiente, copia dei dati e controlli pronti. Le analisi e la relazione sono da svolgere. Seguire la [roadmap condivisa](ROADMAP_A21.md) e concordare il [protocollo](docs/protocollo.md) prima di calcolare le associazioni.

## Avvio dal repository

Prerequisiti su CachyOS o Arch Linux, se assenti, installabili con `sudo pacman -S --needed uv make`. Per altre piattaforme consultare la [guida di uv](https://docs.astral.sh/uv/getting-started/installation/).

```sh
cd ~/Documenti/dev-projects/bioinformatica/03_assignment
make check
```

Al primo avvio serve Internet per le dipendenze e, se necessario, per Python 3.12. Il comando crea `.venv` nella cartella corrente, usa le versioni di `uv.lock`, verifica il CSV, esegue cinque test e termina con `A21 | setup OK`. Funziona anche in fish senza attivazione manuale. In un IDE selezionare `03_assignment/.venv/bin/python` su Linux.

Gli stessi passaggi senza Make, dalla cartella di questo assignment, sono

```sh
uv sync --locked
uv run --locked python -m src.dataset --fetch
uv run --locked python -m unittest discover -s tests -v
```

## Dati e sviluppo

- [Dati e attribuzione](data/README.md) · Il CSV originale è incluso per poter ripetere il lavoro anche se cambia il sito. Se manca, `make data` lo recupera da UCI. Un file difforme interrompe la verifica senza essere sovrascritto.
- `src/config.py` · nomi, percorsi, seed e parametri proposti. `src/dataset.py` · il punto di ingresso per il codice futuro è `from src.dataset import load_data`, poi `df = load_data()`.
- `tests/` · controlli dell'ambiente e dei dati. Il grafico di prova usa numeri sintetici e resta in memoria.
- `results/tables/` e `results/figures/` · destinazioni dei futuri risultati da versionare. [Piano della relazione](report/README.md) e [riferimenti](docs/fonti.md).
- Al cambio delle dipendenze aggiornare insieme `pyproject.toml` e `uv.lock`. Versionare il lockfile e tenere locale `.venv/`. Usare il repository Git esistente nella cartella superiore.

## Fonte

Ballabio, D., Cassotti, M., Consonni, V. e Todeschini, R. (2014). [QSAR aquatic toxicity](https://doi.org/10.24432/C5SG7H). UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). CSV redistribuito senza modifiche.
