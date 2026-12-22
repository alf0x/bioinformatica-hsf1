.DEFAULT_GOAL := check
.PHONY: setup data test check
setup:
	uv sync --locked

data: setup
	uv run --locked python -m src.dataset --fetch

test: data
	uv run --locked python -m unittest discover -s tests -v

check: test
	@echo "A21 | setup OK"
