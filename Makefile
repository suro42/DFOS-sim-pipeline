PY=python
UV?=uv
PKG=dfos-pipeline


.PHONY: help setup install dev test lint run demo clean


help:
	@echo "Targets: setup install dev test lint run demo clean"


setup:
	$(UV) venv -p 3.10 || python -m venv .venv
	. .venv/bin/activate || .venv\Scripts\activate && $(UV) pip install -e .[dev]


install:
	pip install -e .


dev:
	pip install -e .[dev]
	pre-commit install


lint:
	ruff check src tests --fix


test:
	pytest -q


run:
	dfos simulate --config configs/demo_rayleigh.yaml --out data/processed/demo.csv


demo:
	dfos demo --out data/processed/demo.csv


clean:
	rm -rf build dist *.egg-info .pytest_cache __pycache__