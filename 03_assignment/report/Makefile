SHELL := /bin/sh
.DEFAULT_GOAL := pdf
.RECIPEPREFIX := >

PDF := relazione-a21-gruppo-16.pdf

FLAGS := -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build

.PHONY: pdf full consegna

pdf:
>latexmk $(FLAGS) main.tex

full:
>$(MAKE) -C .. all
>$(MAKE) pdf

consegna: full
>cp build/main.pdf $(PDF)