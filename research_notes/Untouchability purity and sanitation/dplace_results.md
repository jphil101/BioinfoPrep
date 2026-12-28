# Results: pathogen stress vs caste stratification (D-PLACE SCCS + EA)

This file reports the analysis pre-registered in `dplace_analysis_plan.md`. The plan was written before any pathogen–caste model was run. Code: `dplace_analysis.py`. Data: D-PLACE `dplace-data` commit 9bfed2c (2022-02-07). Every model fitted is in `dplace_model_results.csv` (83 rows), and the full log is in `dplace_results_raw.txt`. Analysis datasets: `dplace_analysis_dataset_sccs.csv` (186 societies) and `dplace_analysis_dataset_ea.csv` (1,291 societies). Figures: `fig1_forest.png` (every model), `fig2_map.png`, `fig3_power.png`, `fig4_components.png`, `fig5_raw_rates.png`.

All numbers below are VERIFIED in the sense that they were computed here from the downloaded data. ORs are per 1 SD of the predictor. CIs and p-values are family-clustered unless stated otherwise.

## 1. Headline (pre-registered confirmatory tests, SCCS, Low pathogen index SCCS1260)

| Hypothesis | n (events) | OR per SD [95% CI] | p (family-cluster) | Holm p | p, region-cluster | LRT p (model-based) | AME (pp per SD) | BIC BF01 | TOST (±OR 1.5) |
|---|---|---|---|---|---|---|---|---|---|
| H1a: Y1 any caste, M1 | 179 (28) | **1.56 [1.01, 2.41]** | 0.044 | **0.087** | 0.047 | 0.078 | +5.0 [0.5, 9.5] | 2.83 | not equivalent (90% CI 1.09–2.25) |
| H1b: Y2 despised occupational groups, M1 | 169 (18) | **1.55 [0.92, 2.61]** | 0.103 | **0.103** | 0.145 | 0.136 | +3.8 [−0.2, 7.8] | 4.27 | not equivalent (90% CI 1.00–2.40) |

M1 adjusts for jurisdictional hierarchy (EA033) and agricultural intensity (EA028). There are 79 and 77 language-family clusters and 43 TDWG-region clusters.

**Applying the decision rules fixed in advance:**
- **H1a: inconclusive.** The Holm-adjusted p is 0.087, so there is no support, not even "fragile" support. The CI is not inside the equivalence band, and BF01 = 2.8 (below 3).
- **H1b: no support, with weak evidence for the null on the BIC criterion only.** BF01 = 4.3 meets the pre-set ">3" rule. But the 95% CI runs up to 2.6, so a moderate positive effect cannot be excluded.
- **Power was low** (simulated with the realised covariates). At the SESOI of OR = 1.5, power is 0.43 for Y1 and 0.32 for Y2. At OR = 2, it is 0.87 and 0.73. So the SCCS can rule out large effects (OR ≥ ~2.5) but not small-to-moderate ones (`dplace_power.csv`, `fig3_power.png`).
- The point estimates are positive in almost every SCCS specification (OR ≈ 1.2–2.1). The measured-pathogen association is small, imprecise and fragile to Galton controls.

## 2. All SCCS models (measured pathogen index)

| Model | Y1 OR [95% CI], p | Y2 OR [95% CI], p |
|---|---|---|
| M0 unadjusted | 1.81 [1.22, 2.69], p = .003 | 1.78 [1.11, 2.87], p = .018 |
| M1 primary | 1.56 [1.01, 2.41], p = .044 | 1.55 [0.92, 2.61], p = .103 |
| M1 Firth (check) | 1.53 [0.94, 2.53], PLR p = .086 | 1.51 [0.86, 2.69], p = .148 |
| M2 + 6 Murdock regions, ML (no separation for Y1) | 2.06 [1.18, 3.60], p = .011 | (separation → Firth) |
| M2 + regions, Firth (as planned) | 1.92 [0.995, 3.97], PLR p = .052 | 1.83 [0.87, 4.14], p = .112 |
| M3 + settlement + class (possible over-adjustment) | 1.67 [1.05, 2.66], p = .031 | 1.83 [1.01, 3.30], p = .046 |
| M4 complexity index (9 Murdock–Provost scales) | 1.67 [1.06, 2.63], p = .027 | 1.65 [0.97, 2.80], p = .067 |
| M5 + abs. latitude + spatial lag (10-NN EA) | 1.18 [0.72, 1.95], p = .51, BF01 = 12.2 | 1.27 [0.61, 2.63], p = .53, BF01 = 11.6 |
| M6 + language-family lag | 1.50 [0.99, 2.29], p = .059 | 1.48 [0.86, 2.54], p = .15 |
| S1 excl. South Asia | 1.65 [1.05, 2.60], p = .030 | 1.70 [0.95, 3.06], p = .076 |
| S2 excl. sub-Saharan Africa | 1.57 [0.91, 2.70], p = .11 (15 events) | 0.98 [0.57, 1.69], p = .94 (6 events) |
| S3 excl. both | 1.56 [0.91, 2.68], p = .11 (11 events) | 1.23 [0.66, 2.30], p = .51 (5 events) |
| S4 count secondary caste (EA069) | identical to M1 (no SCCS society gains a code) | — |
| S5 occupational caste (codes 2 + 4), "Y4" | 1.45 [0.91, 2.31], p = .12 | — |
| Ordinal (0 absent / 1 outcaste minority / 2 complex) | 1.50, model-based p = .11, cluster p = .042 | — |
| Proportional-odds check | ≥1 vs 0: 1.56 [0.95, 2.58]; 2 vs ≤1: 1.09 [0.40, 2.98] (7 events) | — |
| Multinomial (model-based SE) | code 2: 1.56 (p = .13); code 3: 2.67 (p = .18, 3 events); code 4: 1.21 (p = .72, 7 events) | — |
| POST HOC: M2 + abs. latitude | 1.28 [0.68, 2.41], p = .44 | 1.13 [0.44, 2.99], p = .80 |

Absolute latitude is collinear with Low's index (Spearman ρ = −0.655, from the proxy calibration in §4). Adding it makes the pathogen effect disappear (M5, post hoc M2 + latitude). The SCCS data therefore cannot separate "pathogens" from "being in the low-latitude Old World".

## 3. Pathogen components (M1; Holm across 14 tests)

| Component | Y1 OR, p (Holm) | Y2 OR, p (Holm) |
|---|---|---|
| Leishmanias | 1.21, .40 (1) | 1.09, .71 (1) |
| Trypanosomes | 1.00, .99 (1) | 0.69, .32 (1) |
| Malaria | 1.18, .50 (1) | 1.12, .63 (1) |
| **Schistosomes** | **1.67 [1.20, 2.31], .0022 (.028)** | **2.07 [1.43, 3.02], .00014 (.002)** |
| Filariae | 1.24, .40 (1) | 1.58, .074 (.89) |
| Spirochetes | 1.39, .12 (1) | 1.42, .15 (1) |
| **Leprosy** | **1.20, .43 (1)** | **1.01, .97 (1)** |

- Leprosy is the disease most often invoked historically for hereditary outcastes (Cagots, "white lepers"). Leprosy prevalence does not predict caste (Y2 OR = 1.01).
- Schistosomes is the one component that survives Holm. It survives region fixed effects (post hoc: Y1 1.90 [1.08, 3.35]; Y2 Firth 2.39 [1.26, 4.88]). It does not survive dropping sub-Saharan Africa (post hoc: Y1 1.29, p = .33; Y2 1.48, p = .10, 6 events).
- The most parsimonious reading is geographic. Schistosomiasis is endemic in the irrigated and river-basin zones of Africa and the Nile valley, which overlap with the West African and Horn artisan-caste zones. This is an exploratory finding needing out-of-sample replication, not evidence of a mechanism.

## 4. Full Ethnographic Atlas (climate proxy) — robustness

**Proxy validity.** The calibrated proxy is an OLS of SCCS1260 on z-scored temperature, precipitation, NPP and |latitude|. In-sample R² is 0.576 and 10-fold CV R² is 0.561. Almost all the weight is on |latitude| (b = −3.30 per SD) and precipitation (b = −1.03; *negative* given latitude). Temperature (b = 0.007) and NPP add nothing once latitude is included. The proxy therefore mostly encodes "low latitude, relatively dry" — i.e. the Sahel/Sudan/Horn belt. Spearman correlations of the index: temperature 0.574, |latitude| −0.655, precipitation 0.222, NPP 0.233.

| EA model | Y1 OR [95% CI], p | Y2 OR [95% CI], p |
|---|---|---|
| M0 unadjusted | 2.77 [1.49, 5.16], .0013 | 3.65 [1.75, 7.63], .0006 |
| M1 (+ EA033, EA028) | 3.47 [1.89, 6.34], 5.6e-5 (n = 1,042, 153 events) | 4.60 [2.11, 10.0], 1.2e-4 (n = 985, 96 events) |
| M2 + 6 Murdock regions | 4.78 [3.30, 6.91] | 4.76 [3.03, 7.91] (Firth) |
| Temperature only (M1) | 1.94 [1.03, 3.68], .042 | 1.80 [0.82, 3.95], .14 |
| −abs. latitude only (M1) | 2.15 [1.40, 3.32], .0005 | 2.13 [1.16, 3.90], .014 |
| M5 + spatial lag | 2.26 [1.46, 3.50] | 2.13 [1.21, 3.74] |
| M6 + family lag | 2.51 [2.02, 3.12] | 2.66 [1.53, 4.63] |
| S1 excl. South Asia | 4.44 [2.41, 8.19] | 4.91 [2.30, 10.5] |
| **S2 excl. sub-Saharan Africa** | **1.79 [0.94, 3.41], .077** | **1.17 [0.44, 3.13], .75; BF01 = 21.9** |
| **S3 excl. both** | **1.63 [0.88, 3.02], .12** | **1.18 [0.41, 3.34], .76; BF01 = 21.8** |
| S5 occupational caste (2 + 4) | 3.26 [1.65, 6.46] | — |
| Ordinal Y3 | 3.10, cluster p = 3.7e-5 | — |
| One society per language family (1,000 draws, ~160 societies each) | median 4.22 (2.5–97.5%: 2.50–7.24); 98.6% of draws p < .05 | median 7.42 (3.55–14.6); 99.6% p < .05 |
| POST HOC + Murdock sub-region FE (~60 sub-regions, Firth) | 2.84 [1.02, 8.31], PLR p = .047, BF01 = 4.5 | **1.02 [0.22, 4.60], p = .98, BF01 = 31** |
| POST HOC excl. Murdock "Africa" only | 5.37 [2.52, 11.4] | 7.30 [2.67, 19.9] |
| POST HOC excl. Murdock Africa + Circum-Mediterranean | **0.64 [0.30, 1.36], .25** | **0.17 [0.03, 1.04], .054** |

**Interpretation.**
- The large EA association is a between-zone contrast. It comes almost entirely from the African and Saharan–Sahelian part of the Old World. 68 of the 103 EA societies with despised occupational groups are in TDWG "West Tropical Africa" (31) or "Northeast Tropical Africa" (37).
- Murdock's "Circum-Mediterranean" region includes the Saharan and Moslem-Sudan sub-regions, which hold many caste-coded societies. This is why excluding Murdock-Africa alone leaves the association intact.
- The association vanishes:
  - for despised occupational groups within Murdock sub-regions (OR 1.02);
  - when sub-Saharan Africa is excluded (OR 1.17, BF01 ≈ 22);
  - when Africa and the Circum-Mediterranean are excluded (ORs below 1).
- One-per-family resampling does not remove it, because the confound is geographic, not phylogenetic. Afro-Asiatic, Niger-Congo, Nilo-Saharan and Mande families all sit in the same belt.
- This pattern is what a diffusion account predicts, such as Tamari's (1991) derivation of West African castes from at most three Manding/Soninke/Wolof centres. It is not what a pathogen-avoidance account predicts: a pathogen account would expect high-pathogen South America and the Insular Pacific to show caste too, yet in the EA they have 97/98 and 147/149 societies coded 'absent' (see fig2_map.png). Note the Congo-basin exception: Murdock sub-region 'Ae' has 18 societies coded 'ethnic stratification' (forager–farmer relations), not occupational caste.

## 5. Non-independence (Galton's problem)

Moran's I of M1 Pearson residuals (9,999 permutations) is significant throughout:

| Sample | Outcome | Inverse-distance weights | k = 10 NN weights |
|---|---|---|---|
| SCCS | Y1 | I = 0.024, p = .010 | I = 0.064, p = .024 |
| SCCS | Y2 | I = 0.047, p = .001 | I = 0.126, p = .0008 |
| EA | Y1 | I = 0.084, p = .0001 | I = 0.289, p = .0001 |
| EA | Y2 | I = 0.072, p = .002 | I = 0.245, p = .0001 |

The pathogen index itself is very strongly clustered (SCCS k-NN I = 0.65; EA proxy I = 0.94). So naive p-values overstate the evidence, and the models that absorb space (M5, sub-region FE, S2/S3) are the informative ones. All of them push the pathogen OR toward 1.

## 6. Overall conclusion

- With measured pathogen stress (SCCS), the pre-registered tests do not support H1. Point estimates are modestly positive (OR ≈ 1.5 per SD), not significant after Holm correction, and fragile to spatial controls. The study is underpowered for small effects.
- With a climate proxy (EA), there is a strong raw association. It is produced by the concentration of artisan/outcaste castes in the Sahel–Sudan–Horn belt, and it disappears within sub-regions and outside Africa.
- The disease most associated with hereditary outcaste myths, leprosy, shows no association.
- The cross-cultural data are therefore consistent with caste being a historically diffused institution whose geography overlaps with, but is not explained by, pathogen ecology.

## 7. Deviations from plan (all disclosed)

1. **Region coding.** The first run assigned SCCS regions from SCCS number ranges, which were wrong for 34 societies. The plan specified the EA identifier's first letter, and run 2 corrected this. Only M2 changed: Y1 Firth went from 1.87 (p = .069) to 1.92 (p = .052); Y2 went from 1.48 (p = .33) to 1.83 (p = .11). Both runs' logs are kept in the scratchpad; the final files reflect the corrected run.
2. **M2 for Y1.** With the corrected regions there was no separation, so the script's automatic rule fitted ML logit (OR 2.06, p = .011). The plan specified Firth for M2, so the Firth fit was added (OR 1.92, PLR p = .052). Both are reported, and the Firth fit is the pre-registered one.
3. **Firth CIs and BF.** For Firth models, the BF01 is computed from the penalised LR statistic, BF01 = exp((ln n − PLR)/2). This approximates the BIC-based BF and is not the exact BIC difference.
4. **Implementation.** `firthlogist` could not be installed (no PyPI distribution reachable), so Firth regression with a penalised LRT and profile CIs was implemented directly (`firth()` in the script). On non-separated data it gives estimates close to ML (M1 Y1: Firth 1.53 vs ML 1.56).
5. **S4 in the SCCS** is identical to M1, because no SCCS society with EA068 = 1 has an EA069 caste code.
6. **Post hoc analyses** (labelled POSTHOC in the CSV) were added after seeing the results:
   - schistosomes with region FE and excluding SSA;
   - leprosy with region FE;
   - EA with Murdock sub-region FE;
   - EA excluding Africa, and excluding Africa + Circum-Mediterranean;
   - SCCS M2 + latitude.

## 8. Limitations

- **Outcome and predictors are coded from the same ethnographies.** "Absent or not recorded" in Low's codes conflates absence with non-documentation.
- **Focal dates are mostly 1850–1950 and colonial-era.** Pathogen loads then do not equal loads when castes originated (e.g. 13th-c. Mali per Tamari 1991).
- **EA068 is coarse.** It does not record whether the stigma is framed as pollution or contagion, so this test cannot address the rationale question directly. The comparative case file does that (`crosscultural_cases.csv`, `crosscultural_comparison.md`).
- **Low events** (SCCS: 28 any caste, 18 despised groups).
- **The EA proxy is mostly latitude**, so it cannot distinguish pathogens from any other low-latitude Old-World factor.
