# A21 — Struttura delle relazioni tra descrittori molecolari

**Strumenti Formali per la Bioinformatica**

Università degli Studi di Salerno  
Anno accademico 2026/2027  
Assignment — Parte 3

## 1. Obiettivo

Il progetto analizza le associazioni tra otto descrittori molecolari
e la tossicità acuta a 48 ore nei confronti di *Daphnia magna*,
utilizzando il dataset QSAR Aquatic Toxicity.

La domanda di ricerca assegnata è la seguente.

> La relazione tra descrittori e target di tossicità è prevalentemente lineare?

L'esperimento confronta i coefficienti di correlazione di Pearson
e Spearman, integrando l'analisi quantitativa con rappresentazioni
grafiche, controlli di sensibilità e stime dell'incertezza.

## 2. Dataset

Il dataset è distribuito attraverso UCI Machine Learning Repository.

| Proprietà | Valore |
|---|---|
| Nome | QSAR Aquatic Toxicity |
| UCI ID | 505 |
| Osservazioni | 546 |
| Descrittori molecolari | 8 |
| Variabile risposta | pLC50 |
| Valori mancanti | 0 |
| Profili molecolari distinti | 537 |
| Licenza | CC BY 4.0 |

La variabile risposta rappresenta il logaritmo decimale negativo
della concentrazione letale mediana espressa in mol/L.

$$
pLC_{50}=-\log_{10}(LC_{50})
$$

Valori maggiori di pLC50 corrispondono a una maggiore tossicità.

### Descrittori molecolari

| Descrittore | Descrizione |
|---|---|
| TPSA(Tot) | Superficie polare topologica |
| SAacc | Superficie degli atomi accettori di legami a idrogeno |
| H-050 | Numero di idrogeni legati a eteroatomi |
| MLOGP | Stima della lipofilia molecolare |
| RDCHI | Indice topologico di connettività molecolare |
| GATS1p | Autocorrelazione di Geary pesata per la polarizzabilità |
| nN | Numero di atomi di azoto |
| C-040 | Numero di atomi di carbonio appartenenti a specifici frammenti strutturali |

### Provenienza e attribuzione

Ballabio, D., Cassotti, M., Consonni, V. e Todeschini, R. (2014).
*QSAR aquatic toxicity*. UCI Machine Learning Repository.

- [Dataset ufficiale](https://archive.ics.uci.edu/dataset/505/qsar+aquatic+toxicity)
- [DOI del dataset](https://doi.org/10.24432/C5SG7H)
- [Licenza CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Documentazione dei dati](data/README.md)

Il CSV originale è incluso nel repository senza modifiche.
La sua integrità viene verificata mediante SHA-256.

## 3. Metodologia

L'analisi principale utilizza tutte le 546 osservazioni disponibili,
senza imputazione dei dati o esclusione preventiva degli outlier.

Sono state considerate 36 coppie distinte di variabili.

- 8 associazioni tra descrittori e target.
- 28 associazioni tra descrittori molecolari.

Per ciascuna coppia sono stati calcolati il coefficiente di Pearson,
il coefficiente di Spearman e la loro differenza assoluta.

$$
\Delta_{ij}=|r_{ij}-\rho_{ij}|
$$

La differenza assoluta viene utilizzata come criterio esplorativo
per selezionare le associazioni da approfondire graficamente.

### Analisi di sensibilità

Le correlazioni con il target vengono ricalcolate dopo avere
aggregato i profili molecolari identici, utilizzando la media
della pLC50 per ciascun profilo.

Il confronto riguarda il campione originale di 546 osservazioni
e il campione aggregato di 537 profili distinti.

### Bootstrap

L'incertezza delle stime viene valutata mediante bootstrap
percentile appaiato.

| Parametro | Valore |
|---|---|
| Repliche | 2000 |
| Seed | 42 |
| Livello di confidenza | 95% |
| Ricampionamento | Righe intere con reinserimento |

Per ciascun descrittore vengono stimati gli intervalli di confidenza
di Pearson, Spearman e della loro differenza con segno.

$$
D=r-\rho
$$

Gli intervalli sono individuali e non corretti per confronti multipli.

### Analisi esplorativa post hoc

Dopo l'ispezione dei diagrammi di dispersione è stato effettuato
un controllo aggiuntivo sulla coppia TPSA(Tot) e H-050.

Sono stati confrontati i coefficienti originali con quelli ottenuti
escludendo temporaneamente le due osservazioni con H-050 pari a
16 e 18.

Il campione principale conserva tutte le osservazioni.

Il protocollo metodologico è disponibile in
[docs/protocollo.md](docs/protocollo.md).

## 4. Ambiente di esecuzione

Il progetto utilizza Python 3.12 e il gestore di dipendenze uv.

| Dipendenza | Versione |
|---|---|
| NumPy | 2.3.5 |
| Pandas | 2.2.3 |
| SciPy | 1.17.0 |
| Matplotlib | 3.10.8 |

Le dipendenze sono definite nei file `pyproject.toml` e `uv.lock`.

### Prerequisiti

- Python 3.12, installabile automaticamente tramite uv.
- [uv](https://docs.astral.sh/uv/)
- GNU Make.

Su Arch Linux e distribuzioni derivate:

```bash
sudo pacman -S --needed uv make
```

## 5. Riproduzione dell'esperimento

Dalla radice del repository:

```bash
cd 03_assignment
make all
```

Il comando configura l'ambiente virtuale, verifica il dataset,
esegue i test automatici e rigenera tutte le tabelle e le figure.

Al primo avvio è necessaria una connessione Internet per scaricare
le dipendenze eventualmente mancanti.

Se il CSV originale è assente, viene recuperato automaticamente
dalla fonte ufficiale UCI.

Un CSV con impronta SHA-256 differente interrompe l'esecuzione
senza essere sovrascritto.

### Comandi disponibili

| Comando | Descrizione |
|---|---|
| `make setup` | Configurazione ambiente Python |
| `make data` | Recupero e verifica dataset |
| `make test` | Esecuzione dei test automatici |
| `make check` | Verifica ambiente, dati e test |
| `make all` | Esecuzione completa dell'esperimento |

### Esecuzione senza GNU Make

```bash
uv sync --locked
uv run --locked python -m src.dataset --fetch
uv run --locked python -m unittest discover -s tests -v
uv run --locked python -m src.main
```

### Esecuzione dei singoli moduli

```bash
uv run --locked python -m src.descriptive
uv run --locked python -m src.correlations
uv run --locked python -m src.sensitivity
uv run --locked python -m src.bootstrap
uv run --locked python -m src.posthoc
uv run --locked python -m src.heatmaps
uv run --locked python -m src.scatterplots
uv run --locked python -m src.top_pairs
uv run --locked python -m src.confidence_plots
```

I moduli devono essere eseguiti rispettando le dipendenze tra
le tabelle prodotte e le visualizzazioni che le utilizzano.

## 6. Organizzazione del repository

| Directory | Contenuto |
|---|---|
| `data/raw/` | Dataset originale UCI |
| `docs/` | Protocollo sperimentale e letteratura |
| `src/` | Codice sorgente Python |
| `tests/` | Test automatici |
| `results/tables/` | Risultati quantitativi in formato CSV |
| `results/figures/` | Figure scientifiche in formato PDF e PNG |
| `report/` | Materiale della relazione scientifica |

### Moduli Python

| File | Funzionalità |
|---|---|
| `config.py` | Parametri e configurazione condivisa |
| `dataset.py` | Acquisizione e validazione del dataset |
| `descriptive.py` | Statistiche descrittive |
| `correlations.py` | Correlazioni e graduatorie |
| `sensitivity.py` | Analisi di sensibilità |
| `bootstrap.py` | Intervalli di confidenza bootstrap |
| `posthoc.py` | Controllo esplorativo delle osservazioni estreme |
| `heatmaps.py` | Matrici di correlazione |
| `scatterplots.py` | Diagrammi di dispersione |
| `top_pairs.py` | Confronto tra valori originali e ranghi |
| `confidence_plots.py` | Visualizzazione degli intervalli bootstrap |
| `main.py` | Esecuzione completa della pipeline |

## 7. Risultati quantitativi

### Correlazioni con la tossicità

| Descrittore | Pearson | Spearman | Δ |
|---|---:|---:|---:|
| C-040 | 0.0243 | -0.0591 | 0.0834 |
| H-050 | -0.1891 | -0.2373 | 0.0482 |
| MLOGP | 0.5355 | 0.5689 | 0.0334 |
| RDCHI | 0.3906 | 0.4237 | 0.0331 |
| GATS1p | -0.3118 | -0.2803 | 0.0315 |
| TPSA(Tot) | 0.0380 | 0.0169 | 0.0211 |
| SAacc | -0.0980 | -0.1159 | 0.0179 |
| nN | -0.0702 | -0.0547 | 0.0155 |

MLOGP presenta la maggiore associazione con la tossicità secondo
entrambi i coefficienti.

La maggiore differenza assoluta tra Pearson e Spearman rispetto
al target riguarda C-040.

Tra i descrittori molecolari, la maggiore differenza riguarda
la coppia TPSA(Tot) e H-050, con Δ pari a 0.1938.

### Tabelle complete

| File | Contenuto |
|---|---|
| [descriptive_statistics.csv](results/tables/descriptive_statistics.csv) | Statistiche descrittive |
| [pearson_matrix.csv](results/tables/pearson_matrix.csv) | Matrice di Pearson |
| [spearman_matrix.csv](results/tables/spearman_matrix.csv) | Matrice di Spearman |
| [target_pairs.csv](results/tables/target_pairs.csv) | Associazioni con il target |
| [feature_pairs.csv](results/tables/feature_pairs.csv) | Associazioni tra descrittori |
| [sensitivity.csv](results/tables/sensitivity.csv) | Analisi di sensibilità |
| [bootstrap.csv](results/tables/bootstrap.csv) | Intervalli di confidenza |
| [posthoc_extremes.csv](results/tables/posthoc_extremes.csv) | Analisi delle osservazioni estreme |

## 8. Visualizzazioni

### Figura 1 — Matrici di correlazione

![Heatmap comparative](results/figures/correlation_heatmaps.png)

Confronto tra Pearson e Spearman mediante una scala cromatica
comune. La riga evidenziata rappresenta le associazioni con pLC50.

[Versione PDF](results/figures/correlation_heatmaps.pdf)

### Figura 2 — Relazioni tra descrittori e tossicità

![Diagrammi di dispersione](results/figures/scatterplots.png)

Diagrammi di dispersione delle otto relazioni marginali,
con rette ai minimi quadrati e medie per gruppo.

[Versione PDF](results/figures/scatterplots.pdf)

### Figura 3 — Associazioni con maggiore differenza

![Valori originali e ranghi](results/figures/top_pairs.png)

Confronto tra valori originali e ranghi medi per le tre
associazioni selezionate sulla base della differenza assoluta.

[Versione PDF](results/figures/top_pairs.pdf)

### Figura 4 — Intervalli di confidenza

![Intervalli bootstrap](results/figures/confidence_intervals.png)

Stime puntuali e intervalli bootstrap al 95% per Pearson,
Spearman e la differenza con segno tra i coefficienti.

[Versione PDF](results/figures/confidence_intervals.pdf)

## 9. Verifica della correttezza

Il progetto include 15 test automatici organizzati in quattro suite.

| Suite | Test |
|---|---:|
| `test_setup.py` | 5 |
| `test_correlations.py` | 4 |
| `test_sensitivity.py` | 3 |
| `test_bootstrap.py` | 3 |
| Totale | 15 |

I controlli comprendono la verifica dell'integrità dei dati,
il confronto dei coefficienti con SciPy, la correttezza delle
graduatorie, l'aggregazione dei profili e la riproducibilità
del bootstrap.

## 10. Limiti dell'analisi

- Le associazioni osservate non implicano causalità.
- La vicinanza tra Pearson e Spearman non dimostra la linearità.
- Alcuni descrittori presentano numerosi valori ripetuti.
- Le condizioni sperimentali originali sono eterogenee.
- Gli otto descrittori sono stati precedentemente selezionati
  per finalità predittive.
- Il bootstrap per righe assume l'indipendenza delle osservazioni.
- La generalizzabilità è limitata al contesto e ai dati esaminati.

## 11. Riferimenti scientifici

1. Cassotti, M., Ballabio, D., Consonni, V., Mauri, A.,
   Tetko, I. V., Todeschini, R. (2014).
   *Prediction of acute aquatic toxicity toward Daphnia magna
   by using the GA-kNN method*.
   Alternatives to Laboratory Animals, 42(1), 31–41.
   [DOI](https://doi.org/10.1177/026119291404200106)

2. Schober, P., Boer, C., Schwarte, L. A. (2018).
   *Correlation Coefficients: Appropriate Use and Interpretation*.
   Anesthesia & Analgesia, 126(5), 1763–1768.
   [DOI](https://doi.org/10.1213/ANE.0000000000002864)

Ulteriori informazioni sono disponibili in
[docs/fonti.md](docs/fonti.md).