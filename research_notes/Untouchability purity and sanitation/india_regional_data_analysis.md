# Regional untouchability practice vs historical epidemic exposure in India: a sourced dataset and pre-registered statistical tests

## What data exist, and how trustworthy are they?

### Takeaway
I built a sourced state-level dataset and ran the tests on it. Every value carries a source, a locator and a verification flag.

Main outcome:
- IHDS-II 2011–12 untouchability figures are available for 14 states.
- All of them are SECONDARY: they were read through search excerpts of the NCAER release and newspaper reports, because the NCAER and EPW sites were blocked in this session.
- As a result, the pre-registered "VERIFIED-only" sensitivity analysis was impossible for the outcome.

Two exposure series by province are VERIFIED:
- 1918 influenza, from Guha 2020, Table 1.
- Plague 1898–1918, from the transcribed monthly Sanitary Commissioner series in Tennant et al. 2020.

The covariates were recomputed from district-level Census 2011 data and checked against official totals.

### Cited Findings

**IHDS-II (2011–12) untouchability practice**
- Measure: % of households saying someone in the household practises untouchability.
- State figures:

  | State | % | State | % |
  |---|---|---|---|
  | Madhya Pradesh | 53 | Uttarakhand | 40 |
  | Himachal Pradesh | 50 | Andhra Pradesh (undivided) | 10 |
  | Chhattisgarh | 48 | Maharashtra | 4 |
  | Rajasthan | 47 | Kerala | 2 |
  | Bihar | 47 | West Bengal | 1 |
  | Uttar Pradesh | 43 | | |

- National: 27% (rural 30%, urban 20%). Sources: [NCAER release](https://ncaer.org/publication/biggest-caste-survey-one-in-four-indians-admit-to-practising-untouchability/) and the [Indian Express clipping](http://castemumbai.tiss.edu/wp-content/uploads/2015/04/Caste-survey-Delhi.pdf), both via search excerpts.
- Haryana 24% — [Tribune 2020, quoting Amit Thorat](https://www.tribuneindia.com/news/haryana/untouchability-prevalent-in-24-households-survey-49611).
- Odisha 43% (the 75th-percentile state) and Nagaland 7% (25th percentile). The base may differ from the NCAER figures. Source: [Deshpande & Ramachandran, Ashoka WP 87](https://dp.ashoka.edu.in/ash/wpaper/paper87_0.pdf).

**IHDS-II question wording**
- Two items:
  - "Does anyone in your family practise untouchability?"
  - If no: "Would it be okay for a Scheduled Caste person to enter your kitchen or use your utensils?"
- Rural shares: item A alone 24%; A-or-B 31%. Source: [Spears & Thorat 2019, EDCC 67(4):725, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10923561/) (VERIFIED).

**IHDS-II breakdowns by group** (national, from the [NCAER release](https://ncaer.org/publication/biggest-caste-survey-one-in-four-indians-admit-to-practising-untouchability/) and ["Mapping exclusion"](https://ncaer.org/publication/mapping-exclusion/), SECONDARY)
- By caste: Brahmin 52, OBC 33, other forward castes 24, Scheduled Tribes 22, Scheduled Castes 15.
- By religion: Hindu 30, Jain 35 (flagged "not conclusive" because the sample is small), Sikh 23, Muslim 18, Christian 5.

**SARI 2016** (non-SC/ST, non-Muslim respondents; SECONDARY; [CASTE journal summary](https://journals.library.brandeis.edu/index.php/caste/article/download/172/25/697))
- Delhi about 39–40%, Uttar Pradesh 48% (rural UP above 60%), Rajasthan "about half".
- No figure for Mumbai was found.

**1918 influenza**
- Deaths per 1,000 up to 30 Nov 1918 (from the official 1921 report): CP & Berar 56.8, Delhi 55.6, Bombay 45.9, Punjab 42.2, NWFP 40.0, UP 22.9, Madras 12.7, Assam 11.4, Bihar & Orissa 10.3, Burma 6.0, Bengal 4.7. Source: [Guha 2020, Indian Economic Review, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7427269/).
- The Bombay Presidency figure for the whole epidemic was 54.9 per 1,000 — [Chandra & Kassens-Noor 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4262128/).

**Plague 1898–1918** — computed by me from the [monthly series in Tennant et al. 2020](https://github.com/wtennant/plague_india) ([paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7341932/)). The series totals 10.59 million deaths up to 1918.
- Cumulative deaths per 1,000 (1911 population):

  | Unit | Deaths per 1,000 |
  |---|---|
  | Punjab | 134.7 (2.64 M deaths) |
  | Bombay, including the city | 117.4 |
  | UP | 51.0 (2.39 M) |
  | Mysore | 35.1 |
  | CP & Berar | 27.6 |
  | Central India Agency | 23.3 |
  | Rajputana | 23.2 |
  | Hyderabad | 19.3 |
  | Bengal + Bihar & Orissa (pooled) | 13.6 |
  | J&K | 10.5 |
  | Madras | 4.0 |
  | Assam | about 0 |

- These match Klein's provincial totals as quoted by [Mahammadh 2020](https://journals.sagepub.com/doi/10.1177/0262728020944293): Punjab 2.64 M, UP 2.35 M, Bombay 1.87 M.
- The 1912–18 annual series shows that pre-1912 "Bengal" plague was overwhelmingly in Bihar & Orissa. In 1912–18, Bengal had 0.02 deaths per 1,000 person-years against 1.30 for Bihar & Orissa. This is why the two are pooled in the cumulative measure.

**Bombay city 1918, deaths per 1,000 by community**
- Europeans 8.3, Parsees 9.0, Eurasians 11.9, Jews 14.8, Indian Christians 18.4, caste Hindus 18.9, Muslims 19.2, low-caste Hindus 61.6.
- Source: Phipson 1923, p. 517, as quoted by [Singh 2021, South Asia Research](https://journals.sagepub.com/doi/10.1177/0262728020966096) (SECONDARY).

**Census 2011 covariates** (GitHub mirror of the district census data)
- Covered: SC share, ST share, Hindu share, crude literacy, and open defecation.
- The national totals reproduce official figures: SC 16.63%, Hindu 79.8%, open defecation 49.84% (official 49.8%).
- For open defecation, I used the sum of the household-size columns (246,692,667) as the denominator. The mirror's "Households" column (330.8 M) is inflated.
- The resulting open-defecation values match independently reported figures for Kerala (3.8), Bihar (75.8), Jharkhand (77.0) and Odisha (76.6).

**Vegetarian share, SRS 2014** (secondary reproductions; [BWC India](https://bwc-india.org/Web/Awareness/LearnAbout/Vegetarianism.html), [HuffPost](https://www.huffpost.com/archive/in/entry/how-india-eats_n_10434374))
- Rajasthan 74.9, Haryana 69.25, Punjab 66.75, Gujarat 60.95, MP 50.6, UP 47.1, Maharashtra 40.2, Delhi 39.5, J&K 31.45, Uttarakhand 27.35, Karnataka 21.1, Chhattisgarh 17.95, Bihar 7.55, Kerala 3.0, Odisha 2.65, West Bengal about 1.45.
- Himachal Pradesh is NA because the sources conflict (26.25 vs above 40 vs 70).

**Exploratory outcome (UNVERIFIED)**
- Victim-reported experience of untouchability (IHDS item TR4C), aggregated unweighted from a [third-party district file](https://github.com/ravindarkmahto/IHDS-Spatial-Visualization).
- It correlates with admitted practice across states at Spearman ρ = 0.75 (N = 13).
- It is higher than admitted practice in Maharashtra (+15.9 points) and West Bengal (+11.6). That pattern is consistent with under-admission where anti-caste norms are strong, but the data are unweighted and unverified.

**Prior result for H4**
- At state level, rural open defecation regressed on untouchability (A or B) across n = 32 states gives a coefficient of 1.123 (SE 0.192), R² = 0.48.
- Adding literacy gives a coefficient of 0.628 (SE 0.182), R² = 0.71.
- Source: [Spears & Thorat 2019, Table 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC10923561/).

### Inferences
- The dataset is fit for a small-N ecological test, but it is fragile:
  - The outcome is secondary-sourced for all states.
  - Only 8 distinct 1918 provinces map onto the 12–13 states that have outcome data.
  - So the effective N for the pathogen hypothesis is about 8, not 12–14.

### Gaps
Not obtained or not verified in this session:
- IHDS figures for Gujarat, Punjab, Jharkhand, Karnataka, Tamil Nadu, Delhi, Assam, J&K and Goa. The full Thorat & Joshi 2020 EPW table and the IZA paper were on blocked hosts.
- Cholera and leprosy series by province.
- Census 1931 depressed-class shares by province. The Hutton report is on archive.org, which was blocked.
- NCRB atrocity rates.
- Shah et al. 2006 village data by state.
- Rice/wheat shares, Banerjee–Iyer landlord shares, and coding of cow-slaughter laws.
- A historical severity index:
  - Distance pollution was documented only for Kerala: Cochin Census 1901 recorded 64 ft for Pulayans, and the Nayadi figure is often cited as 72 ft.
  - A sibling file in this folder, `distance_pollution.csv`, may allow coding H2 later.
- Paleopathology and aDNA (Balathal, Harappa) were not reached.

## Does historical epidemic burden predict untouchability (H1, pathogen-avoidance)?

### Takeaway
No detectable association.
- Both exposures give positive but non-significant rank correlations:
  - 1918 influenza: ρ = 0.45, exact province-block p = 0.10.
  - Plague: ρ = 0.26, p = 0.22.
- Neither survives Holm correction.
- The data are **inconclusive, not evidence of absence**:
  - Bayes factors are close to 1.
  - TOST equivalence fails.
  - The minimum detectable ρ at an effective N of 8 is 0.82.
- The plague association turns negative when only cleanly mapped states are used, or when comparing within regions.

### Cited Findings
All numbers are from `results.md`, produced by `analysis.py`, with the plan pre-registered in `analysis_plan.md`.

**E1 — 1918 influenza** (N = 12 states, k = 8 provinces)
- Spearman ρ = 0.452; Kendall τ-b = 0.331.
- One-sided exact province-block permutation p = 0.102. The null permutes the exposure across provinces, enumerating all 40,320 assignments. For comparison only, the anti-conservative naive state-level p is 0.072.
- 95% CIs: cluster bootstrap [−0.55, 0.94]; Fisher-z [−0.18, 0.82].
- Bayes factors: BF10 = 0.75 (BF01 = 1.34); one-sided BF+0 = 1.26.
- TOST against ±0.3: p = 0.65.
- Leave-one-out ρ ranges from 0.29 to 0.63; Maharashtra is the most influential state.
- Holm-adjusted p = 0.20.
- Robustness checks:
  - Partial on literacy: ρ = 0.53 (p = 0.058).
  - Partial on Hindu share: ρ = 0.26 (p = 0.21).
  - Within-region: ρ = 0.64 (restricted p = 0.057).
  - States with dominant mapping only: ρ = 0.31, p = 0.27 (N = 7).
  - Using Bombay = 54.9: unchanged.

**E2 — cumulative plague 1898–1918** (N = 13, k = 8)
- ρ = 0.255; τ-b = 0.189; exact block p = 0.219.
- CI [−0.45, 0.76]; BF10 = 0.51 (BF01 = 1.98); TOST p = 0.46; Holm p = 0.22.
- Robustness checks:
  - Partial on literacy: 0.46 (p = 0.079).
  - Partial on Hindu share: 0.10 (p = 0.37).
  - Within-region: −0.27 (p = 0.72).
  - Dominant-mapping only: ρ = −0.29 (p = 0.80).
  - 1912–18 rate with exact 1918 boundaries (k = 9): ρ = 0.21 (p = 0.27).

**Exploratory victim-reported outcome**
- Against influenza: ρ = 0.14 (p = 0.35).
- Against plague: ρ = 0.23 (p = 0.20).

**Spatial autocorrelation of the outcome**
- Moran's I = −0.14 (E[I] = −0.09), p = 0.56, n = 12, after dropping the islands Kerala and Nagaland.

**Power**
- Minimum detectable ρ (one-sided α = 0.05, power 0.8): 0.82 at n = 8; 0.69 at n = 12; 0.63 at n = 15; 0.36 at n = 50.

### Inferences
- The 1918 influenza signal is the strongest, and it is driven by the Central Provinces: MP and Chhattisgarh are both highest on influenza deaths and highest on untouchability. It falls once the comparison is made against Hindu population share.
- 1918 death rates were also shaped by the 1918 monsoon failure and famine, which hit the Central Provinces, Bombay and Punjab hardest ([Guha 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7427269/)). The exposure therefore partly measures famine and drought vulnerability, not pathogen ecology alone.
- Maharashtra is a strong counterexample: high exposure to both epidemics, but only 4% reported practice. So is the pattern in which Bihar and Odisha have high practice with low exposure.
- Even a positive association could not explain the *origin* of untouchability, which predates 1896 by more than 1,500 years. At most it could bear on maintenance or intensification.

### Gaps
- Effective N is about 8, which is underpowered for anything short of a very large effect.
- The princely states have no 1918 influenza figure, so Rajasthan, Karnataka, Kerala and J&K are NA.
- No cholera or leprosy family members were available.

## Does orthodoxy predict untouchability (H3), and does untouchability predict open defecation (H4)?

### Takeaway
- **H3a (vegetarian share):** positive but not significant.
- **H4:** untouchability is associated with open defecation in raw terms. This replicates the direction of Spears & Thorat. However:
  - The association is not robust to a literacy control at this N.
  - It does not survive Holm correction across all confirmatory tests.
  - The residuals are strongly spatially autocorrelated.

### Cited Findings
**H3a — vegetarian share** (N = 11)
- ρ = 0.397; permutation p = 0.112; BCa CI [−0.32, 0.86]; BF10 = 0.71; TOST p = 0.62.
- Leave-one-out minimum ρ = 0.195, when West Bengal is dropped.
- H3b (cow-slaughter law) and H2 (historical severity) were not tested because the inputs could not be sourced.

**H4 — open defecation** (N = 14)
- ρ = 0.531; τ-b = 0.389; one-sided permutation p = 0.026; within-region restricted p = 0.034.
- 95% CIs: BCa [−0.19, 0.84]; Fisher [−0.02, 0.83].
- Bayes factors: BF10 = 1.87; one-sided BF+0 = 3.62.
- Holm across all confirmatory tests: p = 0.10.
- Partial on literacy: ρ = 0.27 (p = 0.17). Partial on Hindu share: ρ = 0.29 (p = 0.16).
- OLS with HC3 SEs:
  - Open defecation on untouchability alone: b = 0.81 (SE 0.26, p = 0.010), R² = 0.49. Himachal Pradesh is influential (Cook's D = 0.36).
  - Adding literacy: untouchability b = 0.38 (SE 0.22, p = 0.11) and literacy b = −1.82 (p = 0.0008), R² = 0.79.
  - The fractional logit stays positive: b = 0.017, p = 0.013.
  - Moran's I of the residuals = 0.46, p = 0.003, which means the states are not independent observations.

### Inferences
- The H4 pattern is in the direction Coffey and Spears predict and is close to their published estimate (b = 0.63 with literacy, n = 32; [Spears & Thorat 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC10923561/)).
- At N = 14, with spatially clustered residuals, literacy and region cannot be separated from purity norms.

### Gaps
- An all-state IHDS table (n ≈ 32) would roughly halve the minimum detectable ρ, and is the single most valuable missing input.

## Could lower castes have been epidemic "super-spreaders"?

### Takeaway
- The only community-disaggregated data found show low-caste Hindus in Bombay in 1918 dying at 3.3 times the rate of caste Hindus and 7.4 times the rate of Europeans.
- This measures vulnerability, not transmission. It cannot support a super-spreader claim.

### Cited Findings
- Bombay city 1918 rate ratios against caste Hindus (18.9 per 1,000): low-caste Hindus 3.26, Muslims 1.02, Parsees 0.48, Europeans 0.44. Source: [Singh 2021](https://journals.sagepub.com/doi/10.1177/0262728020966096), quoting Phipson 1923. No denominators are available, so no CIs.
- Commentators attribute the gap to crowding, poverty and sweeper/scavenger occupations — [History & Policy](https://historyandpolicy.org/opinion-articles/articles/indias-worst-affected-the-socio-economic-parallels-between-influenza-1918-19-and-covid-19-in-mumbai/).
- Recorded plague deaths in Bombay city undercounted true excess mortality by about half: 9,142 recorded against 19,843 excess deaths. Coercive "sanitation" measures caused flight and concealment — [Guha 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7427269/).

### Inferences
- Testing onward transmission would need incidence, contact or serial-interval data by group, and no such historical data exist.
- Higher mortality is the expected result of crowding, malnutrition, famine migration and occupational exposure that was imposed by the caste order itself.

### Gaps
- No caste-disaggregated plague data (for example, Bombay 1896–97 by community) were located.

## Limitations

- **Ecological fallacy:** these are state-level associations, not facts about individuals.
- **Social-desirability bias:** this could explain the very low admitted practice in West Bengal and Kerala. The unverified victim-reported data hint at under-admission in Maharashtra and West Bengal.
- **Lossy mapping:** provinces map imperfectly onto states. The `mixed` states are MP, HP, Gujarat, Odisha, AP and Nagaland, and the princely states are excluded.
- **Colonial registration quality:** under-registration varied by province, and influenza was recorded under "fevers".
- **Multiple testing.**
- **Spatial dependence.**
- **Temporal mismatch.**

## Files

All in `/home/user/BioinfoPrep/research_notes/Untouchability purity and sanitation/`:
- `india_regional_dataset.csv` — long format, with source, locator and verification flag for every value.
- `india_regional_dataset_wide.csv`
- `province_state_crosswalk.csv`
- `contiguity_matrix.csv`
- `analysis_plan.md`
- `build_dataset.py`
- `analysis.py`
- `results.md`
- Figures: `fig_scatter_H1_H4.png`, `fig_bombay1918_by_community.png`, `fig_practice_vs_experience.png`
- `raw_inputs/` — the census mirror, the plague series, and the third-party IHDS file.
