# Protocollo A21 · proposta del 22 dicembre 2026

**Stato** · Da concordare e versionare prima del calcolo dei coefficienti. Sono stati eseguiti solo controlli strutturali sul CSV. Annotare in fondo le modifiche successive, con data e motivazione.

## Domanda e ipotesi

La relazione tra descrittori e target di tossicità è prevalentemente lineare? Valutiamo separatamente le otto relazioni marginali con pLC₅₀ sul campione completo. L'ipotesi di lavoro è che, nella maggioranza di queste otto relazioni, una retta descriva adeguatamente l'andamento medio osservabile. Un andamento debole o incerto va dichiarato tale. Il disegno non valuta un modello multivariato e non prevede addestramento o selezione di feature.

## Analisi richiesta

1. Calcolare su tutte le righe le matrici 9 × 9 di Pearson (r) e Spearman (ρ, ranghi medi per i pari merito). Controllare simmetria, diagonale e intervallo [−1, 1].
2. Considerare una sola volta ogni coppia senza diagonale. Mantenere separati i gruppi di 8 coppie descrittore–target e 28 coppie fra descrittori. Riportare nomi, numerosità, r, ρ e Δ = |r − ρ|. Ordinare ogni gruppo per Δ decrescente a precisione piena, a parità usare l'ordine delle colonne UCI.
3. Affiancare le due heatmap con la stessa scala cromatica centrata su zero. Disegnare una panoramica degli otto grafici contro il target. Approfondire i primi due scarti rispetto al target e il primo tra descrittori. Questi numeri sono una scelta del gruppo modificabile prima dell'analisi.
4. Per ciascuna delle otto relazioni osservare la nuvola, la retta ai minimi quadrati e le medie di pLC₅₀ per intervallo, indicando la numerosità. Per oltre 12 valori distinti usare dieci gruppi quantili, unendo i bordi coincidenti e tenendo insieme i pari merito. Per variabili con al massimo 12 valori usare i singoli livelli. Mostrare con trasparenza i punti sovrapposti. Segnalare code poco popolate, outlier e possibili gruppi.
5. Confrontare le letture dei due autori per ciascun grafico. Annotare evidenze favorevoli a un andamento approssimativamente rettilineo, scostamenti sistematici o evidenza insufficiente. Per parlare di prevalenza richiedere almeno 5 su 8 casi favorevoli, con motivazione grafica per ciascuno. Se il quadro è ambiguo riferire l'incertezza. È una sintesi descrittiva, senza valore di test formale.

## Controllo e incertezza proposti

- **Controllo di sensibilità** · Ripetere le otto correlazioni aggregando le righe con identici otto descrittori e usando la media di pLC₅₀ per profilo. Confrontare coefficienti e graduatoria ottenuti sui 537 profili con quelli sulle 546 righe. Cambiano i pesi e la dispersione entro profilo. L'analisi principale resta sul campione completo.
- **Incertezza** · Per le otto coppie con il target usare 2.000 campioni bootstrap con reinserimento, ricampionando intere righe con gli stessi indici per r e ρ. Usare NumPy `default_rng(42)`. Riportare intervalli percentili al 95% per r, ρ e la differenza con segno r − ρ. Documentare repliche non definite per variabili costanti. Discutere il limite dell'ipotesi di indipendenza delle righe.
- **Interpretazione** · Δ è un criterio per scegliere i grafici. Uno scarto grande può riflettere estremi o valori ripetuti. Uno scarto piccolo può comparire anche con una relazione a U o con segnale trascurabile. Non dedurre linearità o causalità dai soli coefficienti. Non estendere i risultati ad altre specie, tempi di esposizione o scale di risposta senza ulteriori dati.

## Registro delle decisioni

| Data | Decisione | Motivo |
|---|---|---|
| 22/12/2026 | Campione integrale, nessuna nuova trasformazione del target | Traccia A21 e scala documentata da UCI |
| 22/12/2026 | Proposto confronto per profilo come controllo | 16 righe condividono un profilo con almeno un'altra riga |
