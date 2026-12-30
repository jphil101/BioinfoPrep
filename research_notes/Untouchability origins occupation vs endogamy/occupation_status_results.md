# Results: does traditional occupation predict untouchable status? (pre-registered; see occupation_status_plan.md)

Data: `caste_occupation_status.csv`, 199 caste × region rows. CP 129, MADRAS 24, KERALA 23, NWP 15, BENGAL 7, BOMBAY 1.
Confirmatory sample: VERIFIED rows with a coded binary status and a coded occupation, **n = 141**. By region: CP 109, KERALA 10, MADRAS 10, NWP 7, BENGAL 4, BOMBAY 1. 36 of the 141 rows are untouchable.
Code: `occupation_status_analysis.py` (seed 20261230). Raw output: `occupation_status_results.json`, `occupation_status_results_raw.txt`. Figures: `figures/fig1_untouchable_by_contact.png`, `figures/fig2_occupation_by_region.png`.

## H_occ1: direct pathogen contact (faeces/corpse/carcass/hide) → untouchable

| | untouchable | not untouchable |
|---|---|---|
| contact = 2 | 7 | 0 |
| contact < 2 | 29 | 105 |

- Conditional-MLE OR = ∞ (quasi-separation). Exact 95% CI is 4.8 to ∞. Fisher p (two-sided) = 4.4 × 10⁻⁵.
- **Sensitivity = 7/36 = 0.19**: 81% of untouchable caste-region rows have NO occupation involving faeces, corpses, carcasses or hides.
- **Specificity = 105/105 = 1.00**: every contact-2 row is untouchable. PPV = 1.00, NPV = 0.78.
- The seven contact-2 rows are Chamar (CP), Madgi (CP), Mehtar (CP), Chakkiliyan, Madiga, Chamar (NWP) and Bhangi (NWP).
- Dose-response is not graded. The untouchable rate is 27/126 = 0.21 at contact 0, 2/8 = 0.25 at contact 1 (laundering, barbering, fishing, midwifery, butchery), and 7/7 = 1.00 at contact 2. Within-region permutation of the contact level gives r = 0.35, one-sided p = 0.0012.
- Region-adjusted results:
  - Within-region permutation of the contact-2 label: T = 7 vs 2.5 expected, two-sided p = 0.0003.
  - Firth logistic with region fixed effects: OR = 54 (Wald 2.5–1193), penalised LR p = 7 × 10⁻⁵. With the 3-level contact: OR = 51, p = 1.3 × 10⁻⁴.
  - Mantel–Haenszel over 3 informative strata: OR = ∞, p = 0.0003.
  - GEE clustered by region (6 clusters) is not estimable (NaN) because of separation.
- BIC Bayes factor BF₁₀ ≈ 900. It is unreliable: ordinary MLE did not converge (separation), so a Firth penalised log-likelihood was substituted.
- Ordinal logit on the −1…3 status with region FE: contact 2 coefficient = −3.10 (p = 0.0012); contact 1 = +0.29 (p = 0.74).
- Leave-one-region-out: OR stays at ∞ with lower exact limits of 0.47 (without CP) to 6.3 (without Kerala). Without CP the lower limit falls below 1, because only 4 contact-2 rows remain.
- Sensitivity codings (all OR = ∞; exact lower limits and sensitivity):

| coding | lower limit | sensitivity |
|---|---|---|
| (a) CP Dhobi/Kumhar = untouchable, Basor = not | 4.6 | 0.19 |
| (b) hunting = contact 1 | 4.8 | 0.19 |
| (c) tribal-origin rows dropped | 4.8 | 0.21 |
| (d) SECONDARY rows added | 4.6 | 0.19 |
| (e) inferred statuses dropped | 4.3 | 0.19 |
| (f) CP only (Russell's table) | 2.4 | 0.18 (3/17) |
| (g) cross-regional reports dropped | 4.9 | 0.21 |
| (h) secondary occupation counts | 7.0 | 0.25 |

- **Reading:** direct contact with faeces, corpses or hides is close to *sufficient* for untouchability in these sources: no such caste is anywhere recorded as clean. It is far from *necessary*. Most untouchable jātis are weavers (Kori, Mahar, Mala, Ganda, Katia, Balahi), basket- and broom-makers (Basor, Mang, Kaikari), labourers (Audhelia, Pallan, Paraiyan, Holeya, Pulayan/Cheruman), gipsies (Kanjar, Beria, Sansia), and Kerala artisans and astrologers (Kammalan, Kaniyan). Contact level 1, the "moderately polluting" trades the sanitation story would predict to be intermediate, is no more untouchable than contact 0.

## H_occ2: sufficiency, i.e. the same occupation has the same status everywhere

- **Strict sufficiency is falsified.** 12 occupation categories appear in ≥ 2 regions. In **6 of 12** the untouchable share differs across regions (artisan, entertainment, laundering, other, priesthood, weaving). In 5 of 12 it is mixed within a single region. Examples (exact phrases in the CSV):
  - **Washermen:** CP Dhobi is group 3 ("not regarded as impure… permitted to enter Hindu temples", though "considered to some extent impure" because they wash the clothes of women in childbirth). In NWP, Baghel Rajputs "will not touch a Bhangi, Dom, Dhobi". The Malabar Mannan's clothes "cause pollution" to higher castes.
  - **Weavers:** Bengal Tanti are water-acceptable ("In Bengal Brahmans will take water from Tantis"; Russell attributes this to the "lucrative and important nature of their occupation"). CP Panka (weaver/watchman) are group 3. But Kori, Mahar, Mala, Ganda, Katia and Balahi are impure, as are Madras Mala and Bombay Mahar.
  - **Potters/smiths:** "In Bengal the Kumhars have a much higher status and Brahmans will take water from their hands". Likewise "In Bengal … the Lohar ranks as the equal of Koiris and Kurmis". In CP both are group 3. The Kerala Kammalan (artisans) pollute Nayars at 12 ft.
  - **Astrologer-priests:** CP Joshi is group 3. The Travancore Kaniyan pollutes Nayars at 12 ft, despite "punctilious cleanness of person".
  - **Hunters/fowlers:** Russell's §40 names "hunters and fowlers" among impure callings, yet his own group lists put Bahelia and Pardhi in group 3 (not impure).
- **Occupation is nevertheless informative.** Permuting occupation labels within region, the occupation groups are more homogeneous in ordinal status than chance: within-occupation SS = 83.4 vs a null mean of 117.7, p < 0.0002 (0 of 5,000 permutations). The permutation is reported as p < 1/5001.
- **Variance decomposition** (crossed random intercepts, LMM on ordinal status, n = 136): ICC_occupation = 0.26 (stratified bootstrap 95% CI 0.15–0.53, 1,000 reps); ICC_region = 0.30 (0.03–0.57); residual (within occupation × region) about 0.44. On the latent binary scale (variational-Bayes GLMM): ICC_occ = 0.64, ICC_region = 0.17.
- **Reading:** occupation and region each explain roughly a quarter to a third of the ordinal status variance. Occupation explains more of the binary untouchable/clean split. Neither is close to deterministic.

## H_beef: beef or carrion eating, conditional on occupation

- Complete-case n = **29** (beef coded Y/N and occupation coded). Among these, beef-eating castes are untouchable 13/13 vs 3/16 non-beef.
  - Firth with contact + region FE: OR = 64 (Wald 2.0–2068), penalised LR p = 0.0015.
  - Within-region permutation: p = 0.0002.
  - BIC BF₁₀ ≈ 160 (unreliable: separation).
- **Not robust to missingness.**
  - NA → N: OR = 87, p = 7 × 10⁻⁶.
  - NA → Y: **OR = 1.10, p = 0.42**.
- Beef is recorded overwhelmingly for low castes and tribes. The ethnographers wrote about diet mainly when it was stigmatising, so missingness is informative.
- **Counter-cases in the sources:**
  - Beef-eating forest tribes are NOT impure: Gond, Korku, Nahal and Gadba are in group 4. Russell, Vol I §40: "the tribes which have continued to live apart from the Hindus are not usually regarded as impure, though they may eat beef and even skin animals."
  - Some non-beef castes ARE untouchable: Pallan ("superior to Paraiyans and Chakkiliyans, as they do not eat beef", yet "personal contact with them is avoided"); the Nayadi, who "abstain from … beef" yet pollute at 300 ft; and the Kaikari.
  - With tribes included and no occupation control (n = 36), beef predicts untouchability with OR = 14. All 4 beef-eating non-untouchables are tribes.
- **Reading:** beef or carrion eating co-occurs with untouchability among castes *embedded in Hindu village society*. It is neither necessary nor sufficient. The Ambedkar-style beef hypothesis is consistent with the data only conditional on incorporation into the village order.

## H_tribe (exploratory)

- Tribal-origin claim vs untouchable: OR = 0.61 (0.18–2.1), p = 0.18. Russell's group-4 tribes are by construction above the impure group. The tribal-origin rows that are untouchable (Mahar, Bengal Musahar and Rajwar, Agariya, Ernadan) are the ones Russell describes as tribes "degraded" into village servitude.

## Multiplicity (Holm, 3 confirmatory tests)

| test | raw p | Holm-adjusted p |
|---|---|---|
| H_occ1 within-region permutation | 0.0003 | 0.0006 |
| H_occ2 permutation | < 0.0002 | < 0.0006 |
| H_beef Firth LR | 0.0015 | 0.0015 |

All three reject at α = 0.05. H_beef does not survive the NA → Y bound.

## Power (realised margins: n = 141, only 7 contact-2 rows, base rate 0.22)

Simulated power of Fisher's test at α = 0.05:

| true OR | power |
|---|---|
| 2 | 0.14 |
| 4 | 0.40 |
| 7 | 0.69 |
| 15 | 0.91 |

The pre-registration expected 10–15% contact-2 rows; the realised share is 5%. The *sensitivity* estimate (0.19; Clopper–Pearson 95% CI for 7/36 is about 0.08–0.36) is the better-determined quantity.

## Circularity and validity

1. **Built-in association.** Russell defines group 5 partly by occupation: "The castes usually regarded as impure are the tanners, bamboo-workers, sweepers, hunters and fowlers, gipsies and vagrants, village musicians and village weavers." The perfect specificity for contact 2 is therefore partly tautological: tanners and sweepers are impure because that is how the list was drawn. The test is an upper bound on the occupational effect. The low *sensitivity* is the robust finding, because the classification was built to accommodate occupation, and even so most impure castes lack a pathogen-contact trade.
2. **Occupation labels are caste labels, not individual work.** Only 12% of CP Chamars lived by tanning (Russell, Vol I §4, 1911 census). For Punjab Chuhras, UP Bhangis and Bengal Doms, "only a small proportion are employed on scavengers' work and the rest are labourers" (Russell, Vol IV, Mehtar). Untouchability attached to all members by birth. See `traditional_occupation_share.csv`.
3. **Colonial reification** (Dirks 2001, *Castes of Mind*; Bayly 1999). The census-ethnographic project standardised fluid, locally contested ranks into all-province lists, and Russell's own text shows the seams: Barhai appears in group 2 and group 3; Basor in group 3 and group 5; Mali in group 2 and group 3. Statuses here are the ethnographers' c. 1880–1916 rendering, not a pre-colonial constant.
4. **Non-random sampling outside CP.** CP rows are close to a census of Russell's precedence lists. Kerala and Madras rows were selected through the identification sets and through distance-pollution records, so they over-represent low castes. That is why the Kerala and Madras region effects in the ordinal model are large (Kerala −6.3, Madras −2.6 logits). Region variance is therefore partly a sampling artefact, and ICC_region should not be read as a population quantity.
5. **Few regions.** Six regions, two of them with ≤ 4 rows, so region random-effect variances are poorly identified (wide bootstrap CIs).

## Deviations from plan (logged)

- Binary status coded where only touch rules were stated (4 rows); `status_inferred` flag added and its sensitivity analysis (e) added.
- Tribes without a stated occupation are occupation = NA, so they are excluded from H_occ1, H_occ2 and conditional H_beef.
- GEE is not estimable. The Mantel–Haenszel CI is undefined (∞). BIC Bayes factors use the Firth penalised likelihood because MLE separated.
- An implementation bug in the first run pooled BENGAL with CP as the reference in the region fixed effects. It was fixed and re-run; results above are from the corrected run, and the conclusions did not change.
- Permutation p-values reported as 0 are given as < 1/(B+1).
- No SC 1936/1950 lists or Hutton 1931 Appendix I were obtained, so `sc_1936` and `sc_1950` are NA.
