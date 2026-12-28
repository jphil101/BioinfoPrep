# Pre-registered analysis plan: does pathogen stress predict caste stratification? (D-PLACE: SCCS + Ethnographic Atlas)

Written 2026-12-28 **before** any model relating pathogen variables to the caste outcome was run.
The analysis script (`dplace_analysis.py`) implements this plan verbatim; any deviation is logged in `dplace_results.md` under "Deviations from plan".

## 0. Disclosure of what had already been seen when this plan was written

To be honest about the "pre" in pre-registration, the following had already been inspected (marginal descriptives only, used for power planning and variable selection):

- Marginal frequencies of EA068 in the EA (1 = 940, 2 = 103, 3 = 33, 4 = 27, missing = 188) and of SCCS272 in the SCCS (1 = 153, 2 = 18, 3 = 3, 4 = 7, missing = 5).
- A cross-tab of EA068 by Murdock (1967) EA region letter and sub-region (caste concentrated in Africa, Circum-Mediterranean and East Eurasia; almost absent in the Insular Pacific and the Americas). This is common knowledge in the literature anyway (e.g. Tamari 1991 on West Africa).
- Marginal frequencies of the Low pathogen variables SCCS1253, SCCS1259, SCCS1260, of SCCS149 and SCCS158, and of EA028/EA030/EA033/EA066.
- No cross-tab, correlation, or model of pathogen variables against caste variables had been computed.

## 1. Data

- Source: D-PLACE `dplace-data` GitHub repository (https://github.com/D-PLACE/dplace-data), commit `9bfed2c8c206be00f55f71516f262bbca2234e5a` (2022-02-07), cloned to `dplace_raw/` (untouched).
- Datasets: `datasets/SCCS` (Standard Cross-Cultural Sample, 186 societies; Murdock & White 1969), `datasets/EA` (Ethnographic Atlas, 1,291 societies; Murdock 1962–71, as corrected by Gray 1999), `datasets/ecoClimate` (CCSM baseline 1900–1949), `datasets/MODIS` (net primary production), `geo/societies_tdwg.json` (TDWG level-2 regions), `csv/glottolog.csv` (language family).
- Pathogen stress: SCCS1253–SCCS1259 = Low's seven pathogen classes (leishmanias, trypanosomes, malaria, schistosomes, filariae, spirochetes, leprosy), each coded 1 = absent or not recorded, 2 = present (no indication of severity), 3 = present and serious/widespread/endemic; SCCS1260 = their sum (range 7–21). D-PLACE attributes these to Low, B. S. (1994) "Pathogen intensity cross-culturally", *World Cultures* 8(1):24–34 — the published codes underlying Low (1990) *American Zoologist* 30:325–339.
  - Known measurement problem (pre-stated): code 1 conflates "absent" with "not recorded", so the index partly measures ethnographic/medical documentation intensity, which plausibly correlates with colonial contact and with political complexity.

## 2. Outcomes (from EA068 / SCCS272 "Caste differentiation: primary", identical codings)

| Code | Murdock/Gray label |
|---|---|
| 1 | Caste distinctions absent or insignificant |
| 2 | One or more despised occupational groups (e.g. smiths, leather workers), regarded as outcastes, strictly endogamous |
| 3 | Ethnic stratification (superordinate caste refuses intermarriage with a subordinate caste stigmatised as ethnically alien) |
| 4 | Complex caste stratification (hereditary occupational ascription and endogamy) |

- **Y1 (confirmatory) "any caste"**: 1 if code ∈ {2,3,4}; 0 if code = 1.
- **Y2 (confirmatory) "despised occupational groups"**: 1 if code = 2; 0 if code = 1; societies coded 3 or 4 excluded.
- **Y3 (secondary, ordinal)**: 0 = absent (1); 1 = a stigmatised outcaste minority, occupational or ethnic (2 or 3); 2 = complex caste (4). Proportional-odds logit. Because Murdock's codes are not strictly ordered, this ordering is a substantive assumption; a multinomial logit (1 vs 2, 1 vs 3, 1 vs 4) is reported alongside as a check.
- **Y4 (exploratory) "occupational caste"**: 1 if code ∈ {2,4}; 0 if code = 1; code 3 excluded.
- **Y1s (sensitivity)**: Y1 but also counting EA069/SCCS273 (secondary caste feature) codes 2–4 as caste present.

## 3. Hypotheses

- **H1a**: Higher pathogen stress (SCCS1260, standardised) → higher odds of Y1, controlling for political complexity and agricultural intensity. **H0a**: OR = 1.
- **H1b**: Same for Y2. **H0b**: OR = 1.
- Tests are **two-sided**, α = 0.05, Holm correction across the two confirmatory tests {H1a, H1b}.
- **Smallest effect size of interest (SESOI)**: OR = 1.5 per 1 SD of pathogen stress (ln OR = ±0.405). Rationale: by the Chinn (2000) conversion d = ln(OR)·√3/π, OR = 1.5 ≈ d = 0.22, i.e. a "small" effect; anything smaller would not be a plausible driver of a society-level institution.
- **Equivalence test**: two one-sided tests (TOST) at α = 0.05, i.e. the 90% CI of the OR lies entirely within [1/1.5, 1.5] = [0.667, 1.5].
- **Bayes factor**: BIC approximation, BF01 = exp((BIC_with − BIC_without)/2) comparing M1 with vs without the pathogen term (unit-information prior; Wagenmakers 2007; Kass & Raftery 1995). BF01 > 3 = moderate evidence for H0; BF01 < 1/3 = moderate evidence for H1.

### Decision rules (fixed in advance)

- **Robust support for H1**: Holm-adjusted p < 0.05 with OR > 1 in M1 (primary inference: cluster-robust by language family) **and** OR > 1 with p < 0.05 in M2 (region fixed effects, Firth-penalised).
- **Fragile support**: significant in M1 only.
- **Evidence against a meaningful positive effect**: TOST equivalence significant, or the upper 95% bound < 1.5, and/or BF01 > 3.
- **Inconclusive**: everything else (stated as such, not as "no effect").

## 4. Models (SCCS, complete-case)

All continuous/ordinal predictors entered linearly and z-scored within the analysis sample (OR per 1 SD).

| Model | Predictors |
|---|---|
| M0 | pathogen only |
| **M1 (primary)** | pathogen + jurisdictional hierarchy (SCCS237 = EA033, 1–5) + agricultural intensity (SCCS232 = EA028, 1–6) |
| M2 | M1 + Murdock (1967) world-region fixed effects (6 regions: Africa, Circum-Mediterranean, East Eurasia, Insular Pacific, North America, South America; region from the EA identifier's first letter via the SCCS→EA mapping) — fitted by Firth penalised likelihood because zero-event regions create separation |
| M3 | M1 + settlement pattern (SCCS234 = EA030, 1–8) + class stratification (SCCS270 = EA066, 1–5). Flagged in advance as a possible **over-adjustment**: class and caste were coded by Murdock from the same descriptions and EA066 code 5 overlaps conceptually with occupational caste |
| M4 | pathogen + cultural complexity index = sum of Murdock & Provost (1973) scales SCCS149–SCCS157 (9 scales). **SCCS158 (social stratification) is excluded because its codes 4–5 explicitly code castes, i.e. the outcome** |
| M5 | M1 + absolute latitude + spatial lag of the outcome (mean of Y among the 10 nearest EA societies by great-circle distance, excluding the society itself / its EA duplicate) — autologistic-style Galton control; endogeneity acknowledged, so treated as a conditional estimate |
| M6 | M1 + language-family lag (proportion of the *other* EA societies in the same Glottolog top-level family that have caste; societies whose family has no other coded EA member get the global mean plus an indicator) |

Standard errors: (i) model-based; (ii) **cluster-robust (CR1) by Glottolog top-level family (primary inference)**; (iii) cluster-robust by TDWG level-2 region. Likelihood-ratio tests (model-based) for the pathogen term are reported for every model.

Effect sizes: OR with 95% CI; average marginal effect (AME, percentage-point change in P(caste) per +1 SD) with delta-method CI.

**Separation**: diagnosed by non-convergence, |β| > 10, or an empty outcome cell in a categorical predictor. When present, Firth (1993) penalised logistic regression (own implementation, validated against unpenalised fits on non-separated data), p-values from the penalised likelihood-ratio test and 95% CIs from the profile penalised likelihood (Heinze & Schemper 2002).

**Ordinal (Y3)**: proportional-odds logit with M1 covariates (statsmodels `OrderedModel`); proportional-odds check by comparing the pathogen coefficient across the two cumulative splits (≥1 vs 0; 2 vs ≤1) fitted as binary logits.

## 5. Pathogen components (SCCS)

Each of SCCS1253–1259 entered separately (z-scored) in M1, for Y1 and Y2: 14 tests, Holm correction across the 14.

## 6. Galton's problem / non-independence

- Moran's I of M1 Pearson residuals with (a) row-standardised inverse great-circle-distance weights over all pairs and (b) row-standardised k = 10 nearest-neighbour weights; permutation p-value (9,999 permutations). Also Moran's I of raw Y1 and of the pathogen index (descriptive).
- Region fixed effects (M2), spatial lag (M5), language-family lag (M6), clustering by family and by region (all models).
- EA only: repeated random sub-sampling of one society per Glottolog family (1,000 draws), report the distribution of the pathogen-proxy OR.

## 7. Sensitivity analyses (SCCS and EA)

- S1: exclude South Asia (TDWG level-2 region "Indian Subcontinent", the "type case" of caste).
- S2: exclude sub-Saharan Africa (TDWG level-2 regions 22–27 and 29).
- S3: exclude both.
- S4: Y1s (count secondary caste features).
- S5: Y4 (occupational caste, codes 2 and 4).

## 8. Power analysis (simulation, done before outcome models)

Using the realised SCCS M1 covariate matrix (so collinearity between pathogen stress and complexity is reflected), simulate Y from a logistic model with the intercept calibrated to the observed prevalence and true OR per SD = 1.5, 2, 3 (other slopes 0); fit M1; 1,000 replicates per scenario; power = share with Wald p < 0.05 (model-based SE). Done for Y1 and Y2.

## 9. Full-EA robustness (climate proxy for pathogen stress)

- Calibrated proxy: in the SCCS, OLS of SCCS1260 on z-scored annual mean temperature, mean monthly precipitation, mean monthly NPP and absolute latitude. Report in-sample R² and 10-fold cross-validated R² (proxy validity; cf. Cashdan 2014 on the patchy climate–pathogen relationship). Predict for every EA society → `path_proxy` (z-scored).
- Secondary proxies: temperature alone; absolute latitude alone (sign reversed).
- Models: M1-EA = proxy + EA033 + EA028; M2-EA = M1-EA + region FE (Firth if separated); clustered by family and region; S1–S3 exclusions; one-per-family resampling.
- Caveat stated in advance: SCCS societies are a subset of the EA, so this is not an independent replication, and the proxy is only as good as its CV R².

## 10. Reporting

Every model above is reported in `dplace_results.md` with n, events, OR, 95% CI, p (and Holm-adjusted p where applicable), AME, BIC-BF and TOST result, whether or not it is favourable. Exploratory analyses added after seeing results are labelled "post hoc".
