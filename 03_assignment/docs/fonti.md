# Letteratura scientifica e riferimenti metodologici

## Dataset

Ballabio, D., Cassotti, M., Consonni, V. e Todeschini, R. (2014). *QSAR aquatic toxicity*. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C5SG7H). Per la versione usata e la licenza vedere [data/README.md](../data/README.md).

## Due lavori scientifici pertinenti

1. Cassotti, M., Ballabio, D., Consonni, V., Mauri, A., Tetko, I. V. e Todeschini, R. (2014). *Prediction of acute aquatic toxicity toward Daphnia magna by using the GA-kNN method*. Alternatives to Laboratory Animals, 42(1), 31–41. [DOI](https://doi.org/10.1177/026119291404200106) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/24773486/). Lo studio di origine descrive le 546 molecole e gli otto descrittori. Serve a contestualizzare l'endpoint e la selezione delle variabili. La prestazione del modello pubblicato non risponde alla domanda sulle singole associazioni. PubMed segnala un erratum, da verificare prima di citare dettagli del modello.
2. Schober, P., Boer, C. e Schwarte, L. A. (2018). *Correlation Coefficients: Appropriate Use and Interpretation*. Anesthesia & Analgesia, 126(5), 1763–1768. [DOI](https://doi.org/10.1213/ANE.0000000000002864) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/29481436/). Utile per distinguere relazione lineare e monotona e motivare l'esame di valori estremi e intervalli di confidenza.

Per ogni fonte spiegare nel testo quale scelta o interpretazione sostiene. Citare separatamente il dataset e i due articoli.

## Analisi della letteratura

### Cassotti et al. (2014)

#### Obiettivo dello studio

Sviluppare un modello QSAR per la predizione della tossicità
acuta a 48 ore nei confronti di Daphnia magna mediante algoritmi
genetici e una variante dell'algoritmo k-Nearest Neighbors.

#### Costruzione del dataset

I dati sperimentali provengono dai database ECOTOX, EAT5 e
OASIS, integrati con informazioni disponibili nella letteratura
scientifica.

Le concentrazioni letali sono state convertite in mol/L e
successivamente trasformate in scala logaritmica negativa.

Il dataset finale comprende 546 composti organici.

#### Selezione dei descrittori

A partire da 2187 descrittori molecolari disponibili dopo
la pulizia preliminare, gli autori hanno effettuato una selezione
mediante algoritmi genetici e una successiva valutazione
di sottoinsiemi di variabili.

Il modello finale comprende otto descrittori molecolari,
corrispondenti alle variabili esplicative del dataset UCI.

#### Rilevanza per il presente studio

Il lavoro fornisce il contesto scientifico necessario per
interpretare i descrittori molecolari e la variabile risposta.

Nel presente assignment l'obiettivo è caratterizzare le
associazioni marginali tra descrittori e tossicità utilizzando
l'intero campione disponibile.

#### Limiti da considerare

- Eterogeneità delle condizioni sperimentali originarie.
- Assenza di informazioni sulle condizioni sperimentali nel CSV.
- Selezione preventiva dei descrittori per finalità predittive.
- Generalizzabilità limitata ai composti e ai descrittori considerati.

#### Sezioni di riferimento

- Materials and Methods, pp. 33–34.
- Results and Discussion, pp. 35–39.

La versione dell'articolo disponibile presso l'editore
riporta una correzione della Figura 2a.

### Schober et al. (2018)

#### Obiettivo dello studio

Illustrare il corretto utilizzo e l'interpretazione dei
coefficienti di correlazione, evidenziandone le proprietà
e i principali limiti metodologici.

#### Aspetti metodologici rilevanti

- Pearson quantifica l'associazione lineare tra due variabili.
- Spearman quantifica l'associazione monotona mediante i ranghi.
- I valori estremi possono influenzare sensibilmente Pearson.
- Coefficienti prossimi allo zero non escludono relazioni
  non lineari e non monotone.
- Relazioni differenti possono produrre coefficienti simili.
- L'ispezione grafica è fondamentale per interpretare
  correttamente le associazioni.
- La correlazione non implica causalità.

#### Rilevanza per il presente studio

Il lavoro costituisce il riferimento metodologico per il
confronto tra Pearson e Spearman e per l'integrazione
dell'analisi quantitativa con i diagrammi di dispersione.

La differenza assoluta tra i coefficienti viene impiegata
come criterio esplorativo per individuare le associazioni
da approfondire graficamente.

Gli intervalli di confidenza vengono utilizzati per
rappresentare l'incertezza delle stime.

#### Sezioni di riferimento

- Pearson correlation.
- Spearman rank correlation.
- Figure 2 e 3.
- Conclusions.
