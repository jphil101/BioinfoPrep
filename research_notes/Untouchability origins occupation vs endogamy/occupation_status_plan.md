# Pre-registered analysis plan: does traditional occupation predict untouchable status?
Written 2026-12-30 after the rubric (occupation_rubric.md) and BEFORE any status variable was coded or any test was run.
Deviations will be logged at the end of occupation_status_results.md, never silently.

## Data
caste_occupation_status.csv: one row per caste × region (rubric §1). Confirmatory analyses use rows with verification = VERIFIED and status ≠ NA. Rows coded from SECONDARY sources enter only the sensitivity analysis.

## Outcomes
- Y_bin = untouchable (status ∈ {0, −1}) vs not (status ∈ {1, 2, 3}).
- Y_ord = status as an ordinal variable (−1 < 0 < 1 < 2 < 3).

## Hypotheses and nulls
H_occ1 (occupational/pollution theory, Nesfield 1885; Ibbetson 1883): P(untouchable | pathogen_contact = 2) > P(untouchable | pathogen_contact < 2).
  H0: OR = 1. Test: Fisher's exact test (two-sided; the one-sided p is also reported) on the 2×2 table, with the conditional-MLE OR and exact (Cornfield) 95% CI. Report sensitivity = P(contact = 2 | untouchable), specificity = P(contact < 2 | not untouchable), PPV and NPV. A dose-response check uses the 3-level contact: exact Cochran–Armitage trend test via permutation.
  Region-adjusted version: Mantel–Haenszel OR stratified by region (exact conditional test), and Firth logistic regression with region fixed effects; permutation p-value with contact labels permuted WITHIN region (10,000 permutations).

H_occ2 (sufficiency / same occupation, same status): if occupation determined status, the status of an occupation would not vary across regions.
  Estimand: share of variance in Y_ord (and in Y_bin on the latent scale) attributable to occupation vs region. Model: crossed random intercepts for occupation_category and region (linear mixed model on Y_ord via statsmodels MixedLM variance components; logistic on the latent scale via a Bayesian/variational GLMM if it converges). ICC_occ = σ²_occ / (σ²_occ + σ²_reg + σ²_e); ICC_reg is defined likewise. Bootstrap 95% CIs by resampling castes within region (1,000 reps).
  Direct identification-set test: for each occupation set observed in ≥ 2 regions (washermen, barbers, leather, scavengers, fishermen, potters, weavers, toddy-tappers, agricultural labourers, drummers, basket-makers), tabulate status by region. Count the sets with cross-regional status discordance (any two regions differ by ≥ 1 ordinal step; and separately whether Y_bin differs). H0 for sufficiency: discordance = 0 for every set. Any discordance falsifies strict sufficiency. To ask whether discordance is LESS than chance, a permutation test permutes occupation labels within region and compares the mean within-occupation status variance with its permutation distribution.

H_beef (Ambedkar 1948, "Broken Men"/beef-eating): conditional on pathogen_contact (and on region), beef_carrion = Y predicts untouchability.
  Test: Firth logistic Y_bin ~ beef + contact (3-level as dummies) + region FE; exact conditional logistic (Mantel–Haenszel stratified by contact level) as a check; within-region permutation of the beef label.
  NA handling: complete-case analysis is primary. Sensitivity: NA → N, and NA → Y (bounds).

H_tribe (exploratory): tribal_origin_claim predicts untouchability conditional on contact (Firth). Russell's Group 4 tribes are, by his own construction, NOT impure, so this is exploratory and partly circular.

## Multiplicity
Holm–Bonferroni across the three confirmatory tests (H_occ1 region-adjusted permutation p, H_occ2 permutation p, H_beef Firth p). α = 0.05 family-wise.

## Model diagnostics and robustness
- Separation: if any cell is 0, use Firth (penalised likelihood) regression; report profile-penalised CIs where available, otherwise Wald CIs from the Firth fit.
- Clustering: GEE logistic with exchangeable working correlation, clustered by region (few clusters, so the GEE SEs are reported only as a check; the within-region permutation is primary).
- Bayes factors via the BIC approximation: BF10 ≈ exp((BIC0 − BIC1)/2) for nested logistic models (with/without the term of interest).
- Leave-one-region-out re-estimation of the H_occ1 OR.
- Sensitivity codings: (a) Dhobi/Kumhar "sometimes impure" in CP coded 0; (b) hunting coded as contact 1; (c) tribes excluded; (d) SECONDARY rows included.

## Power statement (computed before data entry, for the expected n)
Expected: n ≈ 150–250 caste-region rows, about 20–30% untouchable, about 10–15% with contact = 2. With n = 150, 15 contact = 2 rows and a 25% base rate, Fisher's test at α = 0.05 has about 80% power to detect P(untouchable | contact = 2) ≈ 0.65 vs 0.21 (OR ≈ 7). A modest OR ≈ 2 (≈ 0.40 vs 0.25) has power < 25%, so a null result for weak effects is uninformative. Power will be recomputed by simulation on the realised margins and reported.

## Circularity and measurement caveats (to be discussed, not tested)
1. Colonial ethnographers (Nesfield, Risley, Russell) partly ranked castes BY occupation and diet. Russell's group-5 list is introduced with "the castes usually regarded as impure are the tanners, bamboo-workers, sweepers, hunters…". The occupation→status association is therefore partly built into the classification; the test is an upper bound on any causal effect.
2. "Traditional occupation" is a caste-level label. Most members of most castes were cultivators or labourers (see traditional_occupation_share.csv), so the label describes the caste's stigma more than its members' work.
3. Census/colonial categories reified and standardised fluid local ranks (Dirks 2001, Castes of Mind; Bayly 1999). Status is measured as the colonial ethnographer recorded it c.1880–1916, not as a pre-colonial constant.
4. Regions are few (k ≈ 3–5), so random-effect variances for region are poorly identified; ICCs will have very wide CIs.
