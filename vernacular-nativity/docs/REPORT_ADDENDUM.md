# Indian languages at state level, and additional tests: results

Pre-registration: [`PREREGISTRATION_ADDENDUM.md`](PREREGISTRATION_ADDENDUM.md), committed
(3a5c06b) before any association between nativity and naming had been computed for the India
design, and before any of the Part B tests were run. Code: `src/11`–`18`. Every number below
comes from `results/` (file names in brackets).

## Answer in brief

**Yes, a dataset could be built, and the effect is there in Indian languages too.** For fishes
the effect is large and robust. For plants it holds on the relative (odds) scale in 15 of 16
languages, but it is small in absolute terms and fragile under the strictest multiplicity
correction.

* **The dataset did not exist, so it was assembled:**
  * 2.34 million Indian plant records and 80,000 fish records from the GBIF 2026-12-01
    snapshot, assigned to the 36 states and union territories;
  * nativity from WCVP (plants; India's seven WGSRPD units) and FishBase (fishes; national
    status, refined by river basin and state);
  * names from FishBase (fishes) and Wikidata labels (plants) in 16 Indian languages, each
    tied to its post-1956 linguistic state(s).
  * Panels: **fishes** 2,743 species × 16 languages (43,888 rows); **plants** 20,516
    species × 16 languages (328,256 rows).
* **I1, the primary test.** A species is more often named in a language when it is native to
  that language's state and recorded there (NS) than otherwise, comparing the same species
  across languages:

  | | FE LPM, two-way clustered | Wild cluster bootstrap (16 languages) | Conditional logit OR | Languages positive (odds scale) |
  |---|---|---|---|---|
  | Fishes | **+19.1 points** [13.3, 24.9], p = 4 × 10⁻⁶ | p = 0.0005 | **7.8** [6.8, 9.0] | 16/16 (all p < .05) |
  | Plants | **+3.4 points** [0.1, 6.8], p = 0.046 | p = 0.0075 | **5.5** [4.6, 6.6] | 15/16 (13 p < .05, none significantly negative) |

* **Distance gradient.** Among species native to India, the naming rate falls steadily with
  the distance from the language's state to the nearest record of the species (Fig. 6):
  * fishes: 31% when recorded in the state, under 1% beyond 1,000 km;
  * plants: 9.4% when recorded in the state, 0.06% beyond 2,000 km or with no record.

  The within-species slope is −0.7 points per log-km for fishes (p = 2 × 10⁻⁴); for plants it
  is not significant (I5b).
* **Placebo states (I6).** Replace each language's state with the k-th nearest other state, and
  the effect shrinks with distance (fishes −10.6 points per log-km, plants −3.7; both
  p < 0.02). For plants the CI includes zero from the 1st neighbour onwards; for fishes the
  estimate is near zero by the 7th–10th (Fig. 7). The effect is
  tied to the language's own state, not to India in general.
* **Exposure alone creates names (I4).** Introduced species recorded in a language's state are
  more often named than introduced species recorded only elsewhere in India (fishes +9.7
  points, plants +3.9). Presence matters even without nativity.
* **Native vs introduced within the state (I2).** This could not be tested for fishes: no
  species is native to one Indian state and introduced in another in FishBase's national
  data. For plants it was not significant (+5.7 points, 45 species with both classes).
* **Commercial value (I7).** Commercial fishes show a *larger* local effect (+15.3 points on
  top of the base effect, p = 0.001), not the smaller one I had predicted. This mirrors the
  global result (H4b in REPORT.md).
* **Danger (I8).** No difference (+3.0 points, p = 0.62).
* **Foreignness markers (I9).** Plant names of introduced species carry *vilayati* /
  *seemai* / *parangi* / *videshi* / country-name markers more often: 1.4% vs 0.3% (+1.2
  points, p = 0.003, 32 marked names). Examples:
  * Prosopis (Neltuma) juliflora is சீமை கருவேலமரம் (*seemai karuvelam*, Tamil) and
    बिलायती बबूल (*vilayati babul*, Hindi);
  * the chilli is சீமை மிளகாய் (*seemai milagai*, Tamil);
  * the groundnut is চীনাবাদাম (*china badam*, Bengali);
  * Eryngium foetidum is ആഫ്രിക്കൻ മല്ലി (*African malli*, Malayalam) and বিলাতী ধনিয়া
    (*vilati dhaniya*, Bengali).

  Some species native to India also get a marker, because the marker means *foreign to the
  region*:
  * Pinus roxburghii (a Himalayan pine) is சீமைத்தேவதாரு, "foreign deodar", in Tamil;
  * Ficus elastica (native to the north-east) is *seemai aal*, "foreign banyan", in Tamil
    and Malayalam.

  For fishes there are only 6 marked names, too few to test.
* **American-origin plants (I10)** are less often named than other introductions: −2.4 points
  (p = 0.002). Globally (G12) the figure is −2.9 points (p = 0.0009). Post-1492 arrivals have
  had less time to acquire names, the same residence-time effect as in fishes (H8).
* **Transliteration (I11).** Labels of introduced plants are more often the Latin binomial
  written in the Indian script: OR 1.39 [1.03, 1.88] with nativity judged for India, and OR
  2.47 [1.85, 3.28] with nativity judged for the language's own region.
* **I12.** In the original country-level design, the native-vs-introduced effect for every
  Indian language is positive. Pooled: fishes +39 points (13 languages), plants +8.7 points
  (15 languages) (Fig. 8).

**The additional tests (G1–G14) all point the same way for the global panels:**
* the specification curve is 100% positive and significant (36/36 for each taxon);
* the effect decays to zero when homelands are swapped for distant ones;
* Rosenbaum Γ = 2.6 (fishes) and 1.3 (plants);
* E-values 4.0 and 2.6;
* the effect is positive in 92% (fishes) and 94% (plants) of languages.

The rest of this document gives the details, the caveats, and every departure from the
pre-registration.

---

## A. How the India dataset was built

### A.1 What exists and what does not

No open, historically grounded native/introduced checklist exists per Indian state. The state
floras and faunas of the Botanical and Zoological Surveys of India are not open data. So
"native to the state" is split into two parts, each from a legitimate source:

| Component | Source | Level |
|---|---|---|
| Native vs introduced | **Plants:** WCVP (Kew), status in IND, ASS, EHM, WHM, AND, NCB, LDV. **Fishes:** FishBase status for India (C_Code 356), overridden where FishBase's river-basin (`ecosystemcountry`) or state (`countrysub`) tables say *introduced* | Plants: 7 sub-national units. Fishes: national, partly sub-national |
| Present in the state | GBIF occurrence snapshot 2026-12-01 (AWS open data). Points are assigned to Natural Earth admin-1 polygons (36 states/UTs); records without coordinates are placed by `stateProvince` text. FishBase `countrysub` and river-basin records are mapped to states | State |
| Name exists | **Fishes:** FishBase common names in the language. **Plants:** Wikidata labels, with Latin binomials and transliterated binomials removed by `src/translit.py` | Language |

Language-to-state assignment ([`config/india_language_states.csv`](../config/india_language_states.csv)):
* **state languages:** ml → KL, LD; ta → TN, PY; kn → KA; te → AP, TG; mr → MH; gom → GA;
  gu → GJ, DH; or → OR; bn → WB; as → AS; mni → MN; kha → ML; lus → MZ; pa → PB, CH;
  ks → JK;
* **regional languages:** tcy → KA; bpy → AS, TR, MN; mai → BR; awa → UP; sat → JH, WB, OR;
  ho → JH;
* **link languages:** hi → the Hindi belt; ur → UP, DL;
* **excluded from the primary analysis:** ne (Sikkim; sensitivity A4.3), sd (no state),
  sa (no state).

Languages with fewer than 20 named species drop out. 16 languages remain for each taxon, but
not the same 16:
* fishes keep kha, ks and mni but lose mai, sat and tcy;
* plants keep mai, sat and tcy.

### A.2 GBIF extraction

The GBIF snapshot is 10,139 parquet files (275 GB). `src/11_gbif_india.py` first reads only
the footer and three dictionary-encoded columns (country, kingdom, class) of each file through
HTTP range requests. It then fetches species, place and record-type columns only from files
that contain Indian plants or fishes. The whole run took about 10 minutes, and the aggregated
output is 1.16 million rows.

Records are dropped if they are:
* fossils or living (cultivated or captive) specimens;
* `NOT_DETECTED`;
* `establishmentMeans` managed, cultivated or captive;
* points with uncertainty above 50 km, or at (0, 0).

Two GBIF datasets that republish FishBase's own occurrence points were identified by
coordinate match. They are kept in the primary analysis and dropped in sensitivity A4.6.

### A.3 Transliteration detector

A Wikidata label in Malayalam for *Tectona grandis* may be ടെക്റ്റോണ ഗ്രാൻഡിസ്, which is
the Latin name written in Malayalam script, not a vernacular name. `src/translit.py` handles
this in four steps:
1. romanise the label (IAST via `indic_transliteration`, Unidecode for other scripts);
2. map the result to coarse consonant classes;
3. drop vowels;
4. compare with the genus and epithet by edit-distance similarity.

Of the plant labels in the global panel, 3.9% are transliterated binomials. Among the Indian
languages the share runs from 0% (Marathi) through 7–8% (Tamil, Hindi) to **27%
(Malayalam)** ([`G11_translit_share_by_language.csv`](../results/G11_translit_share_by_language.csv)).
Without the detector, Malayalam's plant coverage would be badly overstated.

On 45 hand-labelled labels, the final detector gets 43 right, including every transliterated
binomial. Both misses are loanword calls, which affect only `y_strict`:
* a Malayalam *Melaleuca* label it does not flag as a loan;
* Hindi धोत्रा (*dhotra*), flagged as a loan of *Datura*. In fact the borrowing ran the other
  way: *Datura* comes from Sanskrit *dhattūra*.

## B. India results

### B.1 Raw naming rates

| Class | Fish rows | Fish named | Plant rows | Plant named |
|---|---:|---:|---:|---:|
| NS: native, recorded in the language's state | 6,575 | **30.9%** | 26,632 | **9.4%** |
| NE: native, not recorded in the state | 36,897 | 1.8% | 276,652 | 0.20% |
| IS: introduced, recorded in the state | 128 | 13.3% | 5,842 | 21.7% |
| IE: introduced, not recorded in the state | 288 | 0.7% | 19,130 | 2.2% |

For plants, introduced species recorded in the state (IS: crops, ornamentals, weeds) are named
more often than natives *in raw numbers*: 21.7% vs 9.4%. This is the same selection effect as
in the global data: people introduce useful species. The within-species tests below remove it.

### B.2 Hypotheses and verdicts ([`india_hypothesis_summary.csv`](../results/india_hypothesis_summary.csv))

How to read the table:
* Estimates are within-species risk differences (points) unless marked OR.
* *p (BH)* is Benjamini–Hochberg within each India study, I1 excluded (pre-registered).
* *p (Holm)* is Holm over all India tests, I1 included (G14).
* *log₁₀ BF* is the BIC approximation (G5).

| ID | H0 | H1 (predicted) | Fishes | Plants |
|---|---|---|---|---|
| **I1** | P(name \| NS) = P(name \| not NS) | NS **more** often named | **+19.1** [13.3, 24.9]; p 4e-6; Holm 3e-5; log BF 6.7. **H1** | **+3.4** [0.1, 6.8]; p 0.046; Holm 0.17; log BF −1.9. **H1 at the pre-registered test; does not survive Holm** |
| I2 | NS = IS | NS **>** IS | not estimable: no species both native and introduced in Indian states | +5.7 [−4.2, 15.6]; BH 0.24. H0 kept; TOST not equivalent |
| I3 | NS = NE | NS **>** NE | +19.1 [13.3, 24.9]; BH 1e-5. **H1** | +3.6 [0.1, 7.0]; BH 0.054. H0 kept (wild bootstrap p 0.008) |
| I4 | IS = IE | IS **>** IE | +9.7 [0.6, 18.8]; BH 0.050. **H1** (Holm 0.12) | +3.9 [1.2, 6.5]; BH 0.016. **H1** (Holm 0.054) |
| I5a | no dose-response within NS | **increases** with log records | +12.9 per log record; BH 1e-5. **H1** | +3.7; BH 0.006. **H1** |
| I5b | no distance-response within NE | **decreases** with log distance | −0.73 per log km; BH 5e-4. **H1** | −0.07; BH 0.16. H0 kept |
| I6 | placebo states give the same effect | effect **declines** with placebo distance | −10.6 per log km; BH 0.020. **H1** (Holm 0.054) | −3.7; BH 0.026. **H1** (Holm 0.095) |
| I7 | NS effect equal for commercial fishes | two-sided (predicted **smaller**) | **+15.3** [7.1, 23.4]; BH 0.002. **H0 rejected, opposite to prediction** | — |
| I8 | NS effect equal for dangerous fishes | two-sided | +3.0 [−9.5, 15.5]; BH 0.62. H0 kept; TOST not equivalent (p 0.56) | — |
| I9 | foreignness markers equally common | introduced **more** | +10.5 [−4.6, 25.6] (6 marked names); BH 0.19. H0 kept | **+1.2** [0.4, 1.9]; BH 0.007. **H1** |
| I10 | American origin unrelated to naming | American **less** | — | **−2.4** [−3.9, −0.8]; BH 0.007. **H1** |
| I11 | transliterated binomials equally common | introduced **more** | — | OR **1.39** [1.03, 1.88]; BH 0.043. **H1** (Holm 0.15) |
| I12 | Indian languages' global-design effect = 0 | **> 0** | **+39.4** [37.4, 41.4], 13 languages; **H1** | **+8.7** [6.7, 10.7], 15 languages; **H1** |

### B.3 How robust is I1?

**Fishes: very robust.**
* Every pre-registered sensitivity keeps the effect between +17.6 and +21.9 points, all
  p < 0.004:
  * state languages only;
  * Hindi and Urdu dropped;
  * Nepali added;
  * specimens only;
  * `y_strict`;
  * FishBase-copy GBIF datasets dropped;
  * coordinates only;
  * ≥ 100 named species.
* Leaving out any one language leaves +17.2 to +20.6 points ([`india_I1_leave_one_language_out.csv`](../results/india_I1_leave_one_language_out.csv)).
* Within-species permutation: p = 0.0005.
* All 16 per-language conditional-logit ORs are positive and significant; pooled OR 10.3
  [5.7, 18.4] ([`india_I1_per_language_clogit.csv`](../results/india_I1_per_language_clogit.csv)).

**Plants: real, but read it on the right scale.**
* Every sensitivity has a point estimate of +3.2 to +4.6 points. The p-values hover around the
  threshold, 0.019 to 0.053: two of seven are just above 0.05 (Hindi/Urdu dropped, 0.0505;
  ≥ 100 named species, 0.053). Clustering by language alone gives 0.052.
* With 16 clusters, cluster-robust SEs are unreliable. The **wild cluster restricted
  bootstrap-t** (Webb weights, 1,999 draws, `stats_utils.wild_cluster_boot`) is the
  recommended remedy. It gives **p = 0.0075** (I1) and **p = 0.008** (I3). I checked that it
  holds its nominal size under a simulated null, and that its t-statistic equals pyfixest's
  CRV1 t (`tests/test_stats_utils.py`).
* **Malayalam carries much of the absolute effect.** Dropping it halves the estimate to +1.8
  points, though the result stays significant (p = 0.0007, with a narrower CI). Malayalam
  Wikidata has by far the most plant labels among Indian languages: 1,259 named species, more
  than twice the next language.
* **The absolute and relative scales disagree, and the reason matters.** Per-language effects
  from the additive linear model (one species intercept for all languages) are positive in
  only 8 of 16 languages. Konkani (−11 points), Maithili (−15) and Santali (−5) are strongly
  negative. But these are languages that name very few plants: Konkani 41 species, Maithili
  53, Santali 64. Their state's native species are the salient ones that Malayalam, Tamil or
  Bengali *do* name, so they fall below the species mean whatever their own native/non-native
  contrast. A **per-language exact conditional logit** puts each language's overall naming
  propensity on the odds scale. In it, **15 of 16 languages are positive, 13 significantly,
  and none is significantly negative**: pooled OR 4.2 [3.1, 5.6], τ = 0.48 on the log-odds
  scale. The one negative estimate is Maithili, at −0.59 ± 0.70.
* So the plant effect is **consistent in relative terms and small and uneven in absolute
  terms**. Absolute plant naming rates in Wikidata differ more than 20-fold between Indian
  languages, so an absolute effect cannot be uniform.
* The BIC Bayes factor (log₁₀ BF₁₀ = −1.9, favouring H0) is computed from the two-way
  clustered risk difference with n = 328,256 rows. At that n, the BIC penalty (ln n / 2) needs
  z > 3.5 to favour H1; this is Lindley's paradox. It is reported as pre-registered, but it
  answers "is the *absolute* pooled effect large given 328k rows", not "is there an effect".

### B.4 Mechanism checks

* **Presence alone creates names (I4).** Introduced species recorded in the state are named
  more often than introduced species recorded only elsewhere in India. The effect is positive
  and significant in both taxa under BH; plants are borderline under Holm (0.054).
* **Abundance (I5a).** Within NS rows, more records in the state means more often named: +12.9
  points per log-record for fishes and +3.7 for plants. Record counts mix abundance, salience
  and observer effort, so this is consistent with salience, but it is not proof of it.
* **Distance (I5b, I6, Fig. 6–7).** For fishes the naming probability decays smoothly with
  distance from the language's state. For plants, the descriptive gradient is steep (Fig. 6),
  but the within-species slope among non-recorded natives is flat (I5b, n.s.). The plant
  distance effect sits almost entirely at the state boundary: recorded vs not.

## C. Additional tests on the global panels (Part B)

Full numbers are in [`extra_tests_raw.csv`](../results/extra_tests_raw.csv) and
[`hypothesis_summary_extended.csv`](../results/hypothesis_summary_extended.csv).

| ID | Test | Fishes | Plants | Reading |
|---|---|---|---|---|
| G1 | Mantel–Haenszel common OR over species strata | 2.71 [2.38, 3.08]; 532 strata; CMH χ² 298 | 1.38 [1.33, 1.43]; 4,754 strata; χ² 294 | Positive. Smaller than the conditional logit because the MH strata do not adjust for language (deviation 6). Breslow–Day p ≈ 0: the OR varies across species |
| G2 | Per-language effects, REML random-effects meta-analysis | pooled +28.6 [25.7, 31.5]; τ 0.16; I² 91%; 123/134 positive (107 significant, 2 significantly negative); 95% prediction interval −3 to +60 | pooled +10.1 [8.7, 11.5]; τ 0.07; I² 96%; 107/114 positive (96 significant, 4 significantly negative) | The effect is general across languages but its size varies a lot. Meta-regression: smaller in languages that name many species (fishes −3.5, plants −1.9 points per log named species, both p < 0.005). Colonial status, script and homeland size not significant |
| G3 | Random slope for nat by language, LR test (mixture χ²) | LR 536, p ≈ 10⁻¹¹⁷; slope SD 2.14 log-odds; 94% of languages' predicted slopes > 0 | LR 437, p ≈ 10⁻⁹⁵; slope SD 0.88; 78% > 0 | The effect varies by language (§C.1) |
| G4 | TOST equivalence (non-rejected secondaries; OR 0.8–1.25 or ±2 points) | H5b (danger × native): not shown equivalent, p_TOST 0.31 | H7: not shown equivalent, p_TOST 0.26 | None of the null secondary results can be called "no effect". They are inconclusive, not negative |
| G5 | BIC Bayes factors | H1 log₁₀ BF 122 | H1 log₁₀ BF 446 | Decisive for H1. Lindley's paradox at large n: H4b (fishes, commercial × native, p 0.012, n = 662k GLMM rows) gets log₁₀ BF −1.5, "strong for H0" |
| G6 | E-value, H1 | 3.98 (CI limit 3.51) from LPM RR 2.27; 7.2 from the clogit OR | 2.56 (2.29) from RR 1.59; 3.4 from the clogit OR | An unmeasured confounder would need RR ≥ 3.5 (fishes) or ≥ 2.3 (plants) with both nativity and naming, *within species and language*, to explain the effect away |
| G7 | Rosenbaum Γ (1:1 within-species pairs, 200 draws) | Γ = 2.64 [2.44, 2.87] (770 discordant pairs, 75% native-named) | Γ = 1.34 [1.31, 1.37] (7,638 pairs, 58%) | Fishes: a hidden bias would have to change the odds of exposure 2.6-fold. Plants: more sensitive (Γ 1.3) |
| G8 | Placebo homelands (k-th nearest unit) | true +23.9 → k = 1 +22.3 → k = 10 +10.0 → k = 100 −0.9; slope −8.4 per log-km, p 7e-5 | true +10.3 → k = 1 +10.7 → k = 100 −1.0; slope −4.5, p 2e-6 | The effect is geographic: it stays positive for neighbouring units (shared flora and fauna) and vanishes far away (Fig. 7) |
| G9 | Lexical elaboration (fishes): number of names | IRR 1.77 [1.44, 2.17]; P(more than one name) +16.7 points | — | Native fishes get more synonyms in the same language |
| G10 | Zipf's law of abbreviation (shortest name) | log length −0.23 (≈ 21% shorter), p 1e-5; multi-word −10.8 points | log length −0.086 (≈ 8% shorter), p 8e-12; multi-word −3.7 points | **Native names are shorter and more often single words.** Familiar things get short words; introduced ones get compounds ("foreign X", "sea X") |
| G11 | Plant H1 without transliterated binomials | — | +10.28 [8.2, 12.3] (vs +10.30 with them); clogit OR 3.93 [3.71, 4.17] | Transliterated binomials (3.9% of labels) do not drive the result: removing them leaves the estimate unchanged |
| G12 | American-origin plants in Old-World homelands | — | −2.9 points (p 0.0009); −3.2 without species also native elsewhere | Post-1492 arrivals are less often named. The interaction with New-World homelands (+1.6) is n.s., with only 4 New-World languages |
| G13 | Specification curve (2 homeland codings or subsets × 3 thresholds × 3 outcomes × 2 estimators) | LPM median +23.3 (range 20.2–25.5); logit OR median 2.77 (2.19–3.37); **36/36 positive, p < .05** | LPM median +13.9 (10.5–15.9); OR 1.61 (1.54–1.68); **36/36** | No defensible analytic choice removes the effect (Fig. 9) |
| G14 | Holm over all main-study tests | all BH-significant results stay significant (largest Holm p: H4b, 0.023) | all stay significant | No main-study verdict changes |

### C.1 Random slopes (G3)

The binomial GLMM is: `y ~ nat (+ deep-water for fishes) + (1 + nat | Language) + (1 | family)
+ (1 | species)`, fitted with Laplace nAGQ = 0. It is compared with the random-intercept model
by likelihood ratio, with the p-value from a 50:50 mixture of χ²(1) and χ²(2) because the null
puts a variance on the boundary.

| | LR | p (mixture) | Fixed OR (nat) | SD of the language slope (log-odds) | corr(intercept, slope) | Languages with predicted slope > 0 | ΔAIC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fishes (662,291 rows, 164 languages) | 535.7 | 2 × 10⁻¹¹⁷ | 15.1 | 2.14 | −0.82 | 94% | −532 |
| Plants (257,513 rows, 114 languages) | 436.5 | 8 × 10⁻⁹⁶ | 1.71 | 0.88 | −0.03 | 78% | −432 |

([`G3_random_slopes_fish.csv`](../results/G3_random_slopes_fish.csv),
[`G3_random_slopes_plant.csv`](../results/G3_random_slopes_plant.csv))

* **H0 of a common effect is rejected decisively in both taxa.** The native effect is general
  in sign but not in size.
* For fishes, the strong **negative intercept–slope correlation (−0.82)** means that languages
  that name many fishes overall have a smaller native advantage. A language with a big fish
  vocabulary (Japanese, English, Portuguese) names introduced species too. The G2
  meta-regression on log named-species count gives the same result independently: −3.5
  points per log-unit, p = 0.004.
* For plants the correlation is about 0, and 22% of languages have a predicted slope ≤ 0.
  The plant effect is less uniform than the fish effect. This matches the smaller Rosenbaum Γ
  (1.3) and the wider prediction interval in G2 (−4.6 to +24.9 points).

## D. Threats to validity specific to the India design

1. **Observer effort is confounded with language.** GBIF records are densest in Kerala,
   Karnataka, Maharashtra and West Bengal. Wikidata plant labels are densest in Malayalam,
   Bengali and Tamil. The language fixed effect absorbs each language's overall coverage, but
   not a species × state interaction in coverage: a botanist in Kerala who both records a
   plant on iNaturalist and adds its Malayalam label. That would inflate I1 for plants.
   Sensitivity A4.4 (preserved specimens only, no citizen science) keeps the effect (+3.5,
   p = 0.019), which argues against this as the main driver.
2. **Names are not state-tagged.** A FishBase Bengali name may come from Bangladesh and an
   Urdu name from Pakistan. The design treats a language name as belonging to the language's
   Indian state. This blurs I1 toward zero if anything: it adds names for species that are
   absent from the Indian homeland.
3. **Plant nativity is coarser than the state.** IND covers the whole peninsula and the
   plains. Within IND, "native to the state" means "native to the peninsula and recorded in
   the state". A species native to the peninsula but historically absent from a state and
   recently spread there would count as NS.
4. **Wikidata labels measure documentation, not speech.** A missing label does not mean
   speakers lack a word. This works against the hypothesis if documentation lags for small
   languages, which is why the per-language odds-scale analysis matters (§B.3).
5. **Sixteen clusters.** Handled with the wild cluster bootstrap and cluster-level tests (sign
   test, meta-analysis), not with asymptotic cluster SEs alone.
6. **Fishes: national nativity.** FishBase sub-national introduction records are sparse. A
   fish native to the north-east and introduced in Kerala is "native" in both states unless
   FishBase's river-basin table says otherwise. This is also why I2 is not estimable.

## E. Deviations from the addendum

1. **Wrong WGSRPD code (found and fixed before the final run).** The addendum (§A1) and the
   first version of the code used **NIC** for the Nicobar Islands. In WGSRPD, NIC is
   *Nicaragua*; Nicobar is **NCB**. The bug made Central American species "native to India"
   (*Prosopis juliflora*, *Capsicum annuum*, *Gliricidia sepium*) and inflated the plant
   universe to 25,764 species. I found it when a detector check flagged *Prosopis juliflora* as
   native. I corrected the code, rebuilt the plant panel (20,516 species) and reran every
   plant analysis. All numbers here are from the corrected run. The first, wrong run had I1 =
   +3.7 points (p = 0.032), so the correction did not change the conclusion. The fish
   analyses do not use WGSRPD and were unaffected. The addendum text is left as committed,
   with an erratum appended.
2. **I2 for fishes is not estimable.** There are no species with both NS and IS rows, so no
   within-species contrast exists.
3. **I9 was fitted as a linear probability model, not a logit.** With 6 (fishes) and 32
   (plants) marked names, the logit with language fixed effects separates. SEs are clustered
   by species.
4. **I9 and I11 exposure.** As pre-registered, "introduced" means introduced in India. Because
   markers like *seemai* mean "foreign to the region", I added a sensitivity in which the
   exposure is "not native to the language's own region". I9: +1.0 points, p = 0.003. I11: OR
   2.47 [1.85, 3.28].
5. **Added after the addendum, not pre-registered:**
   * the wild cluster restricted bootstrap for I1 and I3;
   * leave-one-language-out;
   * per-language LPM and conditional-logit effects for the Indian languages, with sign test,
     Wilcoxon and REML pooling (`src/18_india_robustness.py`).

   All were added because 16 clusters is too few for asymptotic cluster-robust inference.
   They are reported as robustness, not as replacements for the pre-registered test.
6. **G1 and G7 adjust for species only.** The Mantel–Haenszel strata and the Rosenbaum pairs
   are within species, but not within language. Their ORs are therefore attenuated relative to
   the conditional logit with language FE.
7. **G2 uses the additive LPM interaction**, as pre-registered. §B.3 shows that this scale
   penalises languages that name few species. The global sign test is still 92–94% positive.
8. **G3 computational change.** `ranef()` was called without conditional variances. With
   about 3,000 crossed species effects, computing them stalled the run after the model had
   fitted, and the test does not use them.
9. **G10 fix.** A few FishBase name records are empty strings (log length −∞). They were
   dropped.
10. **G4 scope.** TOST was computed only for secondary hypotheses whose H0 was not rejected, as
    pre-registered. Slopes (I5a, I5b, I6) have no pre-registered margin and got none.
11. **Descriptive distance bins (Fig. 6).** In the first run, NE rows whose nearest record was
    in an adjacent state, placed by stateProvince text (edge distance 0), were binned with the
    "in state" rows. They are now in "< 100 km". The tested I5b slope was unaffected: it uses
    log(max(d, 1 km)) on NE rows only.

## F. Figures

* `fig6_india_distance_gradient.png`: naming rate by distance from the language's state to the
  nearest record.
* `fig7_placebo_homelands.png`: India (I6) and global (G8) placebo homelands.
* `fig8_per_language_effects.png`: the Indian languages in the global design (I12), against
  the 10th–90th percentile band of all other languages.
* `fig9_specification_curve.png`: G13.
* `fig10_india_hypotheses.png`: I1–I4.

## Reproduce

```bash
export DATA_DIR=data OUT_DIR=work RES_DIR=results
bash src/00_download.sh                       # now also fetches the India inputs and runs 11
python src/12_india_panel.py                  # India panels (fishes, plants)
python src/13_india_models.py                 # I1-I11 + sensitivities
python src/14_extra_tests.py                  # G1, G2 (+ I12), G6-G13
Rscript src/15_random_slopes.R work/fish_present_glmm.csv results/G3_random_slopes_fish.csv fish
Rscript src/15_random_slopes.R work/plant_present_glmm.csv results/G3_random_slopes_plant.csv plant
python src/18_india_robustness.py             # few-cluster robustness (added, see E.5)
python src/16_summarise_extra.py              # India table, BH/Holm, TOST, Bayes factors
python src/17_figures_extra.py
```
