NOME = compiti-prima-parte-gruppo-16
OPZIONI = -pdf -outdir=build -jobname=$(NOME) -interaction=nonstopmode -halt-on-error -file-line-error

.PHONY: pdf clean

pdf:
	latexmk $(OPZIONI) main.tex

clean:
	latexmk $(OPZIONI) -C main.tex
