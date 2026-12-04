# Relazione Assignment HSF1

- Modificare nel file `relazione.tex` i campi `\nomegruppo` e `\componenti`.
- Compilare dalla directory `docs/`. Le figure sono incluse direttamente dai risultati sperimentali nelle cartelle adiacenti.
- Il PDF di riscontro deve essere controllato prima di rinominarlo in `nomegruppo.pdf` per la consegna.

```fish
mkdir -p build
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build relazione.tex
```

Alternativa senza latexmk:

```fish
mkdir -p build
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build relazione.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build relazione.tex
```

Lo screenshot MUSCLE è opzionale nel sorgente: aggiungendolo come `../05_muscle/alignment_conserved.png` sarà incluso automaticamente al posto dell'estratto testuale. La traccia richiede screenshot degli allineamenti; prima della consegna è consigliato aggiungerlo. I PDF generati e i file temporanei restano ignorati da Git.
