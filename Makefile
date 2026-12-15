# One-command targets for the paper. Windows without make: run the commands after each target in PowerShell.
PY ?= python
OUT ?= results/finance_v4
SEEDS ?= 0 1 2 3 4

.PHONY: data train grid evaluate summarize figures paper test smoke all

data:        ## verify (or download) the price file used in the paper
	$(PY) -m qnegan.cli verify-data || $(PY) -m qnegan.cli fetch-data
train:       ## one run with configs/finance.yaml
	$(PY) -m qnegan.cli train
grid:        ## every v4 experiment, priority order, resumable (about 5.3 h on 8 CPU cores)
	$(PY) -m qnegan.cli grid --plan v4 --seeds $(SEEDS) --out $(OUT) --threads 2 --workers 4
toy:         ## controlled sanity checks on synthetic problems (10 seeds)
	$(PY) run_experiments.py --exp ring --seeds 0 1 2 3 4 5 6 7 8 9 --skip-existing
	$(PY) run_experiments.py --exp digits --gens quantum --seeds 0 1 2 3 4 5 6 7 8 9 --skip-existing
evaluate:    ## rebuild comparison tables, registry and champion from stored runs (no training)
	$(PY) -m qnegan.cli collect --out $(OUT)
summarize:   ## CSV summaries and LaTeX table fragments used by the paper
	$(PY) -m qnegan.cli summarize --out $(OUT)
figures:     ## every figure in paper/figures from stored results
	$(PY) paper/make_figures.py
paper: summarize figures   ## compile paper/main.tex (needs a LaTeX distribution with latexmk)
	cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
	$(PY) scripts/check_consistency.py
test:
	$(PY) -m pytest -q
smoke:       ## tiny end-to-end run on the CI fixture (never used for reported results)
	$(PY) -m qnegan.cli grid --plan v4_smoke --seeds 0 --smoke --out results/_smoke --set data.prices_path=tests/fixtures/prices_fixture.csv data.sha256=null
all: data grid toy evaluate summarize figures paper
