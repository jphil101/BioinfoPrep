# vernacular-nativity

Does a language have a word for an organism more often when that organism is **native** to the
language's homeland? And do danger, commercial value, size, habitat or time since introduction
change that?

* **Pre-registration** (hypotheses, nulls, models, committed before any model was fitted):
  [`docs/PREREGISTRATION.md`](docs/PREREGISTRATION.md)
* **Results and interpretation:** [`docs/REPORT.md`](docs/REPORT.md)
* **Hypothesis table:** [`results/hypothesis_summary.csv`](results/hypothesis_summary.csv)
* **Follow-up: Indian languages at state level + 14 additional tests.** Pre-registration
  [`docs/PREREGISTRATION_ADDENDUM.md`](docs/PREREGISTRATION_ADDENDUM.md); results
  [`docs/REPORT_ADDENDUM.md`](docs/REPORT_ADDENDUM.md); tables
  [`results/india_hypothesis_summary.csv`](results/india_hypothesis_summary.csv),
  [`results/hypothesis_summary_extended.csv`](results/hypothesis_summary_extended.csv)

## Data

| Study | Organisms | Native / introduced status | Names |
|---|---|---|---|
| 1 | ~66k fishes and other aquatic animals | FishBase + SeaLifeBase v25.04, country/territory level | FishBase/SeaLifeBase common-names tables (392k names, tagged by language and country) |
| 2 | ~231k vascular plants | WCVP (Kew), WGSRPD level-3 "botanical countries" | Wikidata entity labels in 114 languages |
| India | 2,743 fishes, 20,516 plants × 16 Indian languages each | FishBase (national + river basin + state) and WCVP (India's 7 L3 units), crossed with presence in each linguistic state from 2.4M GBIF records | FishBase names; Wikidata labels with transliterated binomials removed |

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
# follow-up (India + additional tests): see docs/REPORT_ADDENDUM.md, "Reproduce"
python src/12_india_panel.py && python src/13_india_models.py && python src/14_extra_tests.py
Rscript src/15_random_slopes.R work/fish_present_glmm.csv results/G3_random_slopes_fish.csv fish
Rscript src/15_random_slopes.R work/plant_present_glmm.csv results/G3_random_slopes_plant.csv plant
python src/18_india_robustness.py && python src/16_summarise_extra.py && python src/17_figures_extra.py
```

`src/stats_utils.py` holds the estimators: two-way fixed-effects demeaning, the within-species
permutation test, the language-cluster bootstrap, and an exact conditional logit (forward–backward
elementary-symmetric-polynomial recursion), checked against `statsmodels.ConditionalLogit`, a wild
cluster restricted bootstrap-t (Webb weights) for few-cluster inference, and REML random-effects
meta-analysis. `src/translit.py` detects Latin binomials written in other scripts.
