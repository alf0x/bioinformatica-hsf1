# A21 · Roadmap condivisa

**Strumenti Formali per la Bioinformatica · Parte 3 · 2026/27**
**Aggiornamento del 22 dicembre 2026** · Il pacchetto di avvio è stato testato. Prossimo passo M1, poi M2 e M3 in parallelo.

> La relazione tra descrittori e target di tossicità è prevalentemente lineare?

## Come lavoriamo

La copia di riferimento è `03_assignment/ROADMAP_A21.md` nel repository comune. A e B sono ruoli proposti, da sostituire con i vostri nomi. A segue dati, metodo e calcoli. B segue letteratura, grafici e stesura. Ciascuno verifica il lavoro dell'altro.

Quando si prende in carico una fase, indicare il referente e aggiornare lo stato. Alla chiusura aggiungere al registro la data, l'esito e un file o commit verificabile. Usare le date reali. La scadenza del corso non è indicata nel materiale disponibile.

## Attività e criteri di completamento

| ID | Stato | Chi | Dipende da | Criterio di completamento |
|---|---|---|---|---|
| M0 · Preparazione | **Fatto nel pacchetto** | A + B | — | Traccia A21 verificata, ambiente bloccato, CSV UCI integro e test superati |
| M1 · Integrazione | **Prossima** | A + B | M0 | A estrae nella radice di bioinformatica, esegue make check e condivide il commit. B ripete il controllo dal proprio clone. Entrambi leggono A21 e scelgono i ruoli |
| M2 · Protocollo | Proposta pronta | A + B | M1 | Confermare ipotesi, metrica, selezione dei grafici, controllo e seed in docs/protocollo.md prima dei calcoli, con un commit dedicato |
| M3 · Letteratura | Fonti individuate | B | M1 | Consultare articolo originale ed erratum, più almeno un secondo lavoro. Integrare docs/fonti.md e scrivere introduzione e contesto |
| M4 · Correlazioni | Da fare | A | M2 | Due matrici 9 × 9 e due tabelle ordinate con 8 e 28 coppie distinte, testate per segno, simmetria, ranghi e pari merito |
| M5 · Controllo | Da fare | A | M4 | Confrontare campione intero e profili aggregati. Produrre intervalli bootstrap e verificare che il seed riproduca i risultati |
| M6 · Figure | Da fare | B | M4 | Heatmap confrontabili, panoramica delle otto relazioni e grafici delle maggiori differenze. Commentare forma, livelli ripetuti, estremi e incertezza |
| M7 · Relazione | Da fare | A + B | M3, M5, M6 | PDF di 5–12 pagine con almeno una tabella quantitativa e due grafici commentati. Risposta motivata anche se inconclusiva, limiti, confondenti e generalizzabilità |
| M8 · Replica | Da fare | B + A | M7 | Da un clone pulito seguire il README, rigenerare tabelle e grafici, confrontarli col PDF e verificare accessibilità del repository |
| M9 · Consegna | Da fare | A + B | M8 | Inviare PDF e repository ai quattro destinatari indicati dal docente. Annotare data e commit consegnato |

## Primo giro di lavoro

- [ ] A · Da 03_assignment eseguire `make check`. Verificare che Git includa il CSV e il lockfile e ignori .venv.
- [ ] B · Dopo la condivisione del commit, eseguire lo stesso controllo sul secondo computer e iniziare la lettura delle fonti.
- [ ] Insieme · Concordare il protocollo. Le proposte sui due grafici principali, sul controllo e sul bootstrap sono modificabili prima dell'analisi.

## Registro

| Data | Fase | Esito e riferimento |
|---|---|---|
| 22/12/2026 | M0 | Controllati immagine A21 e vincoli comuni. Dati UCI, 546 × 9, zero mancanti, 537 profili distinti. Vedi data/README.md |
| 22/12/2026 | M0 | Python 3.12, uv.lock e cinque test superati. Verificato anche il recupero del CSV da UCI in una directory vuota |
| 22/12/2026 | M2–M3 | Prima proposta in docs/protocollo.md e due articoli in docs/fonti.md. Analisi ancora da avviare |
| 22/12/2026 | M0 | Verifica del pacchetto in un repository di prova e replica in un clone pulito, con dipendenze in cache. M1 resta da confermare sui due PC |
