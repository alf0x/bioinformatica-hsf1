# A21 — Roadmap condivisa

**Strumenti Formali per la Bioinformatica — Parte 3**

Ultimo aggiornamento 22 dicembre 2026.

## Obiettivo

Studiare la natura delle associazioni tra gli otto descrittori
molecolari del dataset QSAR Aquatic Toxicity e la tossicità
acuta a 48 ore nei confronti di Daphnia magna.

## Stato di avanzamento

| Fase | Attività | Stato |
|---|---|---|
| M0 | Acquisizione traccia e preparazione ambiente | Completata |
| M1 | Integrazione nel repository | Replica secondo PC da confermare |
| M2 | Protocollo sperimentale | Definito |
| M3 | Studio della letteratura | Due lavori esaminati |
| M4 | Analisi statistica | Completata |
| M5 | Sensibilità e bootstrap | Completata |
| M6 | Visualizzazioni | Completata |
| M7 | Relazione scientifica | Da svolgere |
| M8 | Riproducibilità e revisione finale | In corso |
| M9 | Consegna | Da svolgere |

## Attività completate

### M0 — Preparazione

- [x] Acquisizione della traccia A21.
- [x] Configurazione di Python 3.12 e uv.
- [x] Definizione delle dipendenze e del lockfile.
- [x] Acquisizione del dataset ufficiale.
- [x] Verifica dell'integrità mediante SHA-256.

### M1 — Integrazione

- [x] Organizzazione delle directory.
- [x] Configurazione del repository.
- [x] Verifica locale dell'ambiente.
- [ ] Conferma della replica sul secondo computer.

### M2 — Protocollo sperimentale

- [x] Definizione della domanda di ricerca.
- [x] Definizione dell'ipotesi di lavoro.
- [x] Definizione della differenza assoluta tra coefficienti.
- [x] Definizione del controllo di sensibilità.
- [x] Definizione dei parametri bootstrap.
- [x] Definizione dei criteri di classificazione grafica.

### M3 — Letteratura scientifica

- [x] Studio di Cassotti et al. (2014).
- [x] Studio di Schober et al. (2018).
- [x] Identificazione dei limiti del dataset.
- [x] Identificazione delle motivazioni metodologiche.
- [ ] Eventuale verifica del testo integrale dell'erratum.

### M4 — Analisi statistica

- [x] Statistiche descrittive.
- [x] Matrice di Pearson.
- [x] Matrice di Spearman.
- [x] Confronto delle 36 associazioni.
- [x] Ordinamento delle differenze.
- [x] Verifica dei coefficienti mediante SciPy.

### M5 — Controlli statistici

- [x] Analisi di sensibilità sui 537 profili distinti.
- [x] Bootstrap appaiato con 2000 repliche.
- [x] Intervalli di confidenza al 95%.
- [x] Verifica della riproducibilità.
- [x] Controllo esplorativo post hoc delle osservazioni estreme.

### M6 — Visualizzazioni

- [x] Heatmap comparative.
- [x] Scatter plot degli otto descrittori.
- [x] Confronto tra valori originali e ranghi medi.
- [x] Grafici degli intervalli bootstrap.
- [x] Esportazione PDF e PNG.
- [ ] Classificazione indipendente delle otto associazioni.
- [ ] Confronto delle classificazioni dei due autori.

## Attività rimanenti

### M7 — Relazione scientifica

- [ ] Definizione della struttura LaTeX.
- [ ] Abstract.
- [ ] Introduzione e contesto scientifico.
- [ ] Descrizione del dataset.
- [ ] Materiali e metodi.
- [ ] Risultati quantitativi.
- [ ] Inserimento e commento delle figure.
- [ ] Discussione.
- [ ] Limiti e generalizzabilità.
- [ ] Conclusioni.
- [ ] Bibliografia.
- [ ] Verifica del vincolo di 5–12 pagine.

### M8 — Riproducibilità

- [x] Automazione mediante Makefile.
- [x] Implementazione di src/main.py.
- [x] Esecuzione completa della pipeline locale.
- [x] Superamento dei 15 test automatici.
- [x] Generazione degli 8 CSV.
- [x] Generazione delle 4 figure PDF e delle 4 figure PNG.
- [ ] Verifica finale del README.
- [ ] Esecuzione da un clone pulito.
- [ ] Confronto dei risultati con la relazione.
- [ ] Verifica dell'accessibilità del repository.

### M9 — Consegna

- [ ] Revisione congiunta della relazione.
- [ ] Verifica della versione finale del repository.
- [ ] Generazione del PDF definitivo.
- [ ] Preparazione della comunicazione ai docenti.
- [ ] Invio della relazione e del repository.
- [ ] Registrazione del commit consegnato.

## Registro delle attività

| Data | Attività | Esito |
|---|---|---|
| 22/12/2026 | Configurazione ambiente e acquisizione dati | Completata |
| 22/12/2026 | Studio del dataset e definizione del protocollo | Completata |
| 22/12/2026 | Analisi della letteratura | Due articoli esaminati |
| 22/12/2026 | Calcolo delle correlazioni | 36 coppie analizzate |
| 22/12/2026 | Analisi di sensibilità | 537 profili distinti |
| 22/12/2026 | Bootstrap | 2000 repliche valide per descrittore |
| 22/12/2026 | Generazione delle visualizzazioni | Quattro figure |
| 22/12/2026 | Analisi esplorativa post hoc | Completata |
| 22/12/2026 | Esecuzione di make all | 15 test superati e 16 file di risultato |
| 22/12/2026 | Classificazione concordata dai due autori. A = MLOGP, GATS1p. B = RDCHI. C = TPSA(Tot), SAacc, H-050, nN, C-040. | Valutazione congiunta delle associazioni. Due casi favorevoli su otto, inferiori alla soglia di cinque. |
