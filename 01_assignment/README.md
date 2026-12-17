# Compiti a casa · Prima parte

Strumenti Formali per la Bioinformatica, A.A. 2026/2027  
Gruppo 16 – Gruppo Coal System

## Compilazione

Servono Make, latexmk e pdfLaTeX con Latin Modern, AMS, geometry, xcolor e fancyhdr.
Se è disponibile il modulo italiano di Babel, il documento usa la sillabazione italiana.

Dalla radice della repository esegui

```sh
make -C 01_assignment
```

Il PDF si trova in `01_assignment/build/compiti-prima-parte-gruppo-16.pdf`.
Per eliminare il PDF e i file di compilazione esegui `make -C 01_assignment clean`.

## Sorgenti

- `main.tex` raccoglie il preambolo e l'intestazione.
- `traccia.tex` contiene i quattro quesiti e include ciascuno svolgimento subito dopo il testo corrispondente.
- In `svolgimenti/` c'è un file per esercizio. Per iniziare, togli il segno di commento davanti a `\svolgimento` e scrivi la soluzione sotto il comando.
- L'eventuale file locale `autori.tex` viene incluso sotto il nome del gruppo. Git lo ignora insieme alla cartella di compilazione.

## Riferimenti alle slide del corso

| File | Argomento | Appunti |
| --- | --- | --- |
| `01.tex` | Il linguaggio di una CFG | `grammatiche-context-free.md` |
| `02.tex` | Fattorizzazione di Lyndon | `combinatoria-delle-parole.md` |
| `03.tex` | Trasformata di Burrows-Wheeler | `burrows.md` |
| `04.tex` | Ricostruzione dalla trasformata | `burrows.md` |

I nomi degli appunti rimandano al materiale del corso. La compilazione richiede solo i sorgenti LaTeX.
