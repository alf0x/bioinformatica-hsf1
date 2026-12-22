# Relazione scientifica — Assignment A21

**Strumenti Formali per la Bioinformatica**

A.A. 2026/2027 · Gruppo 16 · Gruppo Coal System

## Titolo

Descrittori molecolari e tossicità acuta in Daphnia magna

Confronto tra le correlazioni di Pearson e Spearman.

## Struttura

| File | Contenuto |
|---|---|
| `main.tex` | Documento principale e configurazione grafica |
| `references.bib` | Riferimenti bibliografici |
| `sections/00_abstract.tex` | Abstract |
| `sections/01_introduzione.tex` | Introduzione e ipotesi |
| `sections/02_materiali_metodi.tex` | Materiali e metodi |
| `sections/03_risultati.tex` | Risultati sperimentali |
| `sections/04_discussione.tex` | Discussione e limiti |
| `sections/05_conclusioni.tex` | Conclusioni |
| `Makefile` | Automazione della compilazione |

## Requisiti

La compilazione richiede i seguenti strumenti.

- GNU Make
- Una distribuzione LaTeX con PDFLaTeX
- Latexmk
- BibTeX
- PGFPlots e pgfplotstable
- Booktabs
- Latin Modern
- Fancyhdr
- Hyperref
- Babel con supporto italiano, consigliato

Per la rigenerazione delle analisi Python consultare il
[README principale](../README.md).

## Compilazione

I comandi seguenti devono essere eseguiti dalla directory
`03_assignment`.

### Compilazione della relazione

Utilizza le tabelle e le figure già disponibili.

```bash
make -C report
```

Il documento compilato viene generato in
`report/build/main.pdf`.

### Rigenerazione completa

Esegue i controlli, i test automatici, le analisi statistiche,
la generazione delle figure e la compilazione della relazione.

```bash
make -C report full
```

### Generazione del documento di consegna

```bash
make -C report consegna
```

Il documento viene salvato in
`report/relazione-a21-gruppo-16.pdf`.

## Integrazione dei risultati

Le tabelle quantitative vengono importate direttamente dai CSV
prodotti dagli script Python tramite pgfplotstable.

| Tabella | File sorgente |
|---|---|
| Correlazioni con il target | `target_pairs.csv` |
| Controllo sulle osservazioni estreme | `posthoc_extremes.csv` |
| Analisi di sensibilità | `sensitivity.csv` |

Le figure vengono importate in formato PDF vettoriale.

| Figura | File sorgente |
|---|---|
| Matrici di correlazione | `correlation_heatmaps.pdf` |
| Relazioni marginali | `scatterplots.pdf` |
| Coppie con maggiore scarto | `top_pairs.pdf` |
| Intervalli bootstrap | `confidence_intervals.pdf` |

I file sono disponibili nelle directory
[`results/tables`](../results/tables/) e
[`results/figures`](../results/figures/).

In caso di modifica dei dati o dei parametri sperimentali,
verificare anche la coerenza dei valori numerici e delle
interpretazioni riportati nel testo.

## Documentazione metodologica

- [Protocollo sperimentale](../docs/protocollo.md)
- [Fonti scientifiche](../docs/fonti.md)
- [Provenienza e integrità del dataset](../data/README.md)