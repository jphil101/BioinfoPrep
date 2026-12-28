# Analysis plan (pre-registration) — regional untouchability vs historical epidemic exposure

Written 2026-12-28, before any statistical test was run on outcome data.

**Disclosure (honest pre-registration status):** while collecting data I had already *seen* the raw state values of the main outcome (IHDS-II % households practising untouchability) and of the 1918 influenza exposure. I had also read one published state-level result for H4 (Spears & Thorat 2019, Table 7: state rural open defecation on untouchability, n = 32, R² = 0.48). No correlation, regression or test had been computed by me when this plan was written. The plan is fixed below. Any deviation will be listed in `results.md` under "Deviations from plan".

## 1. Units, variables and data rules

- **Unit of analysis:** Indian state at 2011 boundaries, with Andhra Pradesh undivided because IHDS-II was fielded in 2011–12. Union territories are excluded, except Delhi, which was a separate province in 1918.
- **Main outcome (Y):** IHDS-II 2011–12, % of households answering yes to "Does anyone in your family practise untouchability?" (NCAER headline state figures). Use the values flagged VERIFIED or SECONDARY.
- **Exploratory outcome (Y2):** % of mostly-SC households reporting that they *experienced* untouchability (IHDS-II item TR4C). This is unweighted and comes from a third-party aggregation, so it is flagged UNVERIFIED. It is exploratory only and is never used for confirmatory inference. It is useful because it is victim-reported, so admission bias by the people practising untouchability does not affect it.
- **Exposures (H1 family, province level):** each is mapped to states through `province_state_crosswalk.csv` (dominant 1918 British province):
  - E1: 1918 influenza deaths per 1,000 to 30 Nov 1918.
  - E2: plague deaths 1896–1918 per 1,000, if obtainable.
  - E3: cholera death rate per 1,000, if obtainable.
  - E4: census lepers per 100,000, if obtainable.
  - An exposure enters the family only if at least 6 distinct provinces and at least 8 states with outcome data are available. Otherwise it is reported descriptively.
- **Missing data:** NA is never imputed. Complete-case analysis is used per test, and N is reported for every test.
- **Princely states:** Rajputana (Rajasthan), Hyderabad, Mysore, Travancore-Cochin, Jammu & Kashmir and the Central India Agency had no British-province sanitary statistics. A state takes a province exposure only if the crosswalk marks that province as `dominant` (judged to cover the majority of the 2011 state's population). Rajasthan, Jammu & Kashmir, Karnataka and Goa get NA. Sensitivity analysis S2 also drops the states flagged `mixed`.

## 2. Hypotheses (one-sided unless stated)

| ID | Hypothesis | H0 | Test direction |
|---|---|---|---|
| H1 (pathogen-avoidance / behavioural-immune) | States whose dominant 1918 province had a heavier historical epidemic burden have higher untouchability prevalence | ρ ≤ 0 | ρ > 0 |
| H2 (persistence) | The historical severity index (coded from Hutton 1931 / Ghurye / Thurston, coding rules in the dataset) predicts contemporary prevalence | ρ ≤ 0 | ρ > 0 |
| H3 (orthodoxy) | (a) Vegetarian share and (b) cow-slaughter-law strictness (ordinal) predict prevalence | ρ ≤ 0 | ρ > 0 |
| H4 (Coffey–Spears) | Untouchability prevalence predicts open defecation, both without and with a control for literacy | ρ ≤ 0 | ρ > 0 |

**Smallest effect size of interest (SESOI):** |ρ| = 0.30, a moderate association. Anything smaller is treated as practically negligible at the ecological level.

**α:** 0.05, one-sided, per family after correction.

## 3. Statistical methods

1. **Primary statistic:** Spearman ρ, with Kendall τ-b as a robustness check.
2. **P-values:**
   - State-level predictors (H2–H4): permutation test that permutes Y across states, with 100,000 permutations. For n ≤ 9 the test enumerates all permutations exactly.
   - Province-level exposures (H1): the exposure varies only between provinces, so states in the same province are not independent draws. The correctly specified null **permutes exposure values across provinces**, and every state inherits its province's permuted value. With k ≤ 9 provinces this is exact enumeration of all k! assignments. A naive state-level permutation p-value is reported alongside for comparison only.
3. **Uncertainty:**
   - State-level tests: 95% BCa bootstrap CI, with 10,000 resamples of states.
   - Province-level exposures: cluster (province) percentile bootstrap, with 10,000 resamples.
   - Fisher-z CI using the Spearman variance correction 1.06/(n−3) (Fieller, Hartley & Pearson 1957) as a reference.
4. **Multiple testing:**
   - Holm–Bonferroni within the H1 exposure family (primary correction), with Benjamini–Hochberg FDR as a secondary correction.
   - In addition, Holm across all confirmatory tests: H1 family, H2, H3a, H3b and H4-unadjusted.
5. **Evidence for the null:**
   - For every test that is not significant, run a TOST equivalence test against ±0.30 using the Fisher-z approximation above. "Equivalent" means both one-sided p < 0.05.
   - Bayes factor for a correlation, computed on Spearman ρ as an approximation: Ly, Verhagen & Wagenmakers 2016, via `pingouin.bayesfactor_pearson`, with a stretched-beta prior of width 1, both two-sided and one-sided ("greater"). Reported as BF10 and BF01. BF01 > 3 counts as moderate evidence for H0, and 1/3 < BF < 3 as inconclusive.
6. **Power:** the minimum detectable ρ at α = 0.05 one-sided and power 0.80 for each N, via the Fisher-z approximation with the Spearman correction. For H1 it is also reported at the province-level effective N, the number of distinct provinces.
7. **Confounding:**
   - Partial Spearman (rank both, residualise on rank(covariate), correlate residuals), controlling for (i) literacy and (ii) Hindu population share, one covariate at a time. At most one covariate per model when N < 20.
   - Region (Galton's problem): permutation p-value with permutations restricted *within* regions: North, Central, East, West, South, Northeast, as defined in `province_state_crosswalk.csv`.
8. **Regression (H4 only, where N supports it):** OLS of open defecation (%) on untouchability (%) and on untouchability + literacy, with HC3 robust SEs and t-reference with n−k df. Influence is checked with Cook's distance (flag > 4/n) and DFBETA (flag |DFBETA| > 2/√n). A fractional logit is run as a robustness check.
9. **Leave-one-out:** for every confirmatory test, report the range of ρ over leave-one-state-out fits and which state's removal changes ρ the most.
10. **Spatial autocorrelation:**
    - Global Moran's I on Y and on the H4 OLS residuals, using the hand-built rook/queen-style land-contiguity matrix in `contiguity_matrix.csv` (shared land border = 1), row-standardised.
    - Permutation inference with 9,999 permutations, one-sided I > E[I] = −1/(n−1).
11. **Sensitivity:**
    - S1: VERIFIED-only values.
    - S2: drop states whose crosswalk is `mixed`.
    - S3: the alternative Bombay influenza figure (54.9 instead of 45.9).
    - S4: leave-one-out (item 9).
    - S5: exploratory outcome Y2 (victim-reported experience).

## 4. Decision rules

- **Reject H0** if the Holm-adjusted one-sided p < 0.05.
- **Do not reject:**
  - Claim "evidence of absence of an effect ≥ SESOI" only if TOST p < 0.05.
  - Otherwise call the result **inconclusive** and state the minimum detectable ρ.
- A significant ecological association will not be described as causal, or as evidence about individuals (ecological fallacy).

## 5. Pre-stated threats to validity (to be discussed in results)

- **Ecological fallacy:** these are state-level associations, not facts about individuals.
- **Temporal mismatch:** untouchability is attested more than 1,500 years before 1896–1918. Modern epidemics can at most have *maintained or intensified* it, never caused its origin.
- **Measurement error:** self-reported untouchability is open to social-desirability bias, and the size of that bias may itself vary by state (stronger anti-caste norms in Kerala, Tamil Nadu and West Bengal).
- **MAUP and boundary changes:** province-to-state mapping is lossy, and the princely states are missing.
- **Exposure reliability:** colonial registration differed by province. "Fever" deaths were mis-recorded, and registration was poor in Bengal and the princely states.
- **NCRB reporting bias**, if NCRB data are used.
- **Multiple testing.**
- **Small N:** effective N for H1 is the number of provinces, about 7–9.

## 6. "Super-spreader" proposition (descriptive, not a hypothesis test)

- Report community-specific 1918 (and plague) mortality rates and rate ratios where they exist. Bombay city 1918: low-caste Hindus versus caste Hindus.
- State explicitly that higher *mortality* in a group measures that group's *vulnerability* (crowding, nutrition, occupational exposure, access to care). It is not a measure of onward *transmission* to others. Testing a super-spreader claim would need incidence, contact or serial-interval data by group, and no such historical data exist.
