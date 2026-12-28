# vernacular-nativity

Does a language have a word for an organism more often when that organism is **native** to the
language's homeland? And do danger, commercial value, size, habitat or time since introduction
change that?

* **Pre-registration** (hypotheses, nulls, models, committed before any model was fitted):
  [`docs/PREREGISTRATION.md`](docs/PREREGISTRATION.md)
* **Results and interpretation:** [`docs/REPORT.md`](docs/REPORT.md)
* **Hypothesis table:** [`results/hypothesis_summary.csv`](results/hypothesis_summary.csv)

## Data

| Study | Organisms | Native / introduced status | Names |
|---|---|---|---|
| 1 | ~66k fishes and other aquatic animals | FishBase + SeaLifeBase v25.04, country/territory level | FishBase/SeaLifeBase common-names tables (392k names, tagged by language and country) |
| 2 | ~231k vascular plants | WCVP (Kew), WGSRPD level-3 "botanical countries" | Wikidata entity labels in 114 languages |

## Pipeline

```bash
pip install -r requirements.txt          # Python 3.11+
apt-get install r-base-core r-cran-lme4 r-cran-data.table   # for the GLMMs
export DATA_DIR=data OUT_DIR=work RES_DIR=results
bash src/00_download.sh                  # ~18 GB, mostly Wikidata labels
python src/01_fish_panel.py              # species x language panel, fishes
HOMELAND=current OUT_DIR=work_current python src/01_fish_panel.py   # sensitivity panel
python src/02_fish_models.py             # H1-H9 + robustness (FE LPM, FE logit, permutations, bootstrap)
python src/06_clogit_runs.py work/fish_clogit_H1.csv results/fish_clogit_H1.csv "H1 fish" nat
python src/06_clogit_runs.py work/fish_clogit_H2.csv results/fish_clogit_H2.csv "H2 fish" intro,nat
Rscript src/03_glmm.R work/fish_present_glmm.csv results/fish fish
python src/04_plant_panel.py             # species x language panel, plants
python src/07_plant_models.py
python src/06_clogit_runs.py work/plant_clogit_H1.parquet results/plant_clogit_H1.csv "H1 plant" nat
Rscript src/03_glmm.R work/plant_present_glmm.csv results/plant plant
OUT_CURRENT=work_current python src/08_extra.py
python src/09_summarise.py               # one estimate per hypothesis, BH-FDR, verdicts
python src/10_figures.py
```

`src/stats_utils.py` holds the estimators: two-way fixed-effects demeaning, the within-species
permutation test, the language-cluster bootstrap, and an exact conditional logit (forward–backward
elementary-symmetric-polynomial recursion), checked against `statsmodels.ConditionalLogit`.
