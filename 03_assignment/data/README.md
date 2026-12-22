# Dati · QSAR aquatic toxicity

Ballabio, D., Cassotti, M., Consonni, V. e Todeschini, R. (2014). *QSAR aquatic toxicity*. UCI Machine Learning Repository. [DOI 10.24432/C5SG7H](https://doi.org/10.24432/C5SG7H) · [Scheda UCI 505](https://archive.ics.uci.edu/dataset/505/qsar+aquatic+toxicity) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Il file `raw/qsar_aquatic_toxicity.csv` è la copia integrale e inalterata estratta dallo [ZIP ufficiale](https://archive.ics.uci.edu/static/public/505/qsar+aquatic+toxicity.zip) il 22 dicembre 2026. La scheda non indica un numero di versione. La versione usata è identificata dalla data di acquisizione e dall'impronta SHA-256 del CSV originale, inclusi i fine riga CRLF.

```text
cee55fadc4b021d3ff1567612a7ac32d7e212845a4ca9eb3ef983b78e0c17856
```

## Schema

Ogni riga rappresenta un composto. Nove colonne numeriche separate da punto e virgola, decimale con punto, senza intestazione. Le etichette vengono applicate in memoria nell'ordine indicato da UCI.

| Posizione | Nome nel codice | Significato |
|---|---|---|
| 1 | TPSA(Tot) | Proprietà molecolare, superficie polare topologica |
| 2 | SAacc | Proprietà molecolare |
| 3 | H-050 | Frammenti centrati sugli atomi |
| 4 | MLOGP | Proprietà molecolare legata alla lipofilia |
| 5 | RDCHI | Indice di connettività |
| 6 | GATS1p | Autocorrelazione 2D |
| 7 | nN | Numero di atomi di azoto |
| 8 | C-040 | Frammenti centrati sugli atomi |
| 9 | pLC50 | −log₁₀ della LC₅₀ in mol/L, *Daphnia magna*, 48 h |

Una pLC₅₀ maggiore corrisponde a una concentrazione letale mediana minore. Evitare una seconda trasformazione logaritmica. Nella descrizione UCI compare anche un riferimento incongruo a un pesce e a 908 composti. La traccia, il file e Cassotti et al. (2014) concordano sui 546 composti e su *Daphnia magna*.

## Verifiche iniziali

546 righe, 9 colonne, nessun mancante o valore non finito, nessuna riga interamente duplicata. Sono presenti 537 profili distinti sulle otto variabili esplicative. Cinque profili compaiono due volte e due compaiono tre volte, per 16 righe complessive. A parità di descrittori il target può differire. Il CSV non contiene identificatori chimici con cui verificare l'identità delle molecole.

Si conservano tutte le righe. Nessuna imputazione né rimozione automatica di estremi. In caso di modifica dell'impronta o dello schema, verificare la provenienza e documentare ogni decisione prima di aggiornare la configurazione.
