# Textual results: occupation/pollution vs birth/endogamy in Sanskrit mixed-caste lists

Run on 2026-12-30. The analysis follows `textual_analysis_plan.md`, which was written before any status coding.
- Code: `build_textual_datasets.py` builds the datasets (all coding is inline, row by row); `textual_analysis.py` runs the analysis.
- Full output: `textual_results_raw.txt`.
- Random seed: 20261230.
- Reproduce with `python3 build_textual_datasets.py <folder> && python3 textual_analysis.py <folder>`.

## 1. Data

**Text-level dataset:** `textual_mixed_castes.csv`, 120 rows.

| Text | Rows | Passage | Verification |
|---|---|---|---|
| Gautama | 12 | 4.16–17 | VERIFIED |
| Gautama, "view of some" | 12 | 4.18–21 | VERIFIED |
| Baudhāyana | 19 | 1.16.6–1.17.15, incl. "some" | VERIFIED |
| Vasiṣṭha | 10 | 18.1–10 | VERIFIED |
| Manu | 28 | 10.5–56 | VERIFIED |
| Yājñavalkya | 13 | 1.90–95 | VERIFIED |
| Viṣṇu | 6 | 16.1–17 | VERIFIED |
| Nārada | 11 | strīpuṃsa 12.103–116 | VERIFIED |
| Arthaśāstra | 9 | 3.7 | QUOTED via Kane; plus 2.4.23, VERIFIED in Sanskrit |

**Caste-level dataset:** `textual_mixed_castes_by_caste.csv`, 39 normalized castes.
- Status: 29 castes at level 1, 7 at level 2, 3 at level 3.
- The three level-3 (lowest) castes are Caṇḍāla, Śvapāka and Antyāvasāyin.
- 24 castes have an assigned occupation:
  - 8 have pathogen contact 0, 10 have contact 1, and 6 have contact 2.
  - 23 of the 24 occupations come only from Manu 10.47–56 and Viṣṇu 16.8–14. Ambaṣṭha's is from Manu only.
- 20 castes have a primary (varṇa × varṇa) modal parentage.

**Chronology dataset:** `candala_chronology.csv`, 42 attestations. Verification counts:

| Status | Rows |
|---|---|
| VERIFIED, primary text read this session (Sanskrit, Pali, or Olivelle/Bühler/Jolly translations) | 29 |
| QUOTED via Kane | 8 |
| VERIFIED with a partly UNVERIFIED detail | 2 |
| UNVERIFIED (Faxian, Xuanzang, Mātaṅga Jātaka) | 3 |

## 2. Primary pre-registered tests (caste level)

| Test | Statistic | n | p (permutation / exact) | Holm p | 95% bootstrap CI | MDE (80% power) |
|---|---|---|---|---|---|---|
| P1 H_occ: Kendall τ_b(status, pathogen contact) | τ = 0.466 (ρ = 0.494) | 24 | 0.013 | **0.040** | [0.10, 0.74] | τ ≈ 0.41 |
| P2 H_end: τ_b(status, end_index = 0 for anuloma, gap for pratiloma) | τ = 0.159 (ρ = 0.175) | 20 | 0.46 | 0.46 | [−0.32, 0.61] | τ ≈ 0.45 |
| P3 Fisher: lowest vs contact = 2 | 3/6 vs 0/18; OR (Haldane) 37 | 24 | 0.0099 | **0.040** | — | power at OR 10 ≈ 0.06 |
| P4 Fisher: lowest vs pratiloma (modal) | 2/9 vs 1/28; OR 6.1 | 37 | 0.14 | 0.28 | — | power at OR 10 ≈ 0.40 |

How to read these:
- **H_occ passes** the Holm-corrected primary family, both as a rank correlation and as the lowest-vs-contact contrast.
- **H_end does not.** Its point estimate is small and its CI is wide. The design could only have detected τ ≳ 0.45, so a moderate endogamy effect is not excluded.
- **P3's low nominal power** comes from the near-zero baseline. The observed table is the extreme configuration: every lowest caste has contact = 2, and no caste with contact < 2 is lowest.

## 3. Model comparison (common subset, n = 9)

The 9 castes are those with occupation and primary parentage both known: Ambaṣṭha, Ugra, Niṣāda, Sūta, Māgadha, Āyogava, Kṣattṛ, Vaidehaka, Caṇḍāla.

| Model | Ordinal logit AIC | AIC weight | BIC weight | Linear fallback AIC weight |
|---|---|---|---|---|
| M_occ (contact) | 18.80 | 0.65 | 0.68 | 0.64 |
| M_end (pratiloma + gap) | 22.50 | 0.10 | 0.10 | 0.10 |
| M_joint | 20.69 | 0.25 | 0.22 | 0.27 |

- **M_joint is flagged for separation:** β_occ = 17, β_gap = −15.
- **Vuong test, M_occ vs M_end:** z = 0.74, p = 0.46. With the Schwarz correction, z = 1.69, p = 0.09. The data favour M_occ by information criteria, but the two models are **not statistically distinguishable**.
- **n = 9 is far too small** for an ordinal logit. These numbers are illustrative only.

## 4. Text-level sensitivity (cluster-robust SEs by caste)

| Model | n rows (clusters) | Coefficients |
|---|---|---|
| status ~ contact | 30 (24) | contact 0.57 (SE 0.19, p = 0.002) |
| status ~ pratiloma + gap | 89 (23) | pratiloma 0.42 (SE 0.28, p = 0.14); gap 0.40 (SE 0.27, p = 0.14) |
| same + text fixed effects | 89 (23) | pratiloma 0.42 (p = 0.16); gap 0.41 (p = 0.16) |
| status ~ contact + pratiloma + gap | 15 (10) | contact 0.71 (p = 0.016); pratiloma 0.51 (p = 0.22); gap 0.11 (p = 0.71) |
| logit lowest ~ pratiloma + gap | 89 | **complete separation.** The only lowest primary-parentage caste is the Caṇḍāla (pratiloma, gap 3). The coefficients (≈ 41) are meaningless. |

## 5. Pre-registered sensitivity analyses (Holm p in brackets)

| Spec | P1 τ (H_occ) | P2 τ (H_end) | Note |
|---|---|---|---|
| S1 add generic class markers ("pratilomas outside the Law / despised") | 0.13 (0.51) | **0.49 (0.048)** | H_end "wins" **only** when status is partly *defined by* union type. This is the circularity predicted in the plan. |
| S2 secondary mixtures via pratiloma_lineage | 0.47 (0.042) | 0.21 (0.28) | |
| S3a medicine = 0 | 0.49 (0.028) | 0.16 (0.46) | |
| S3b medicine = 2 | 0.42 (0.081) | 0.16 (0.47) | |
| S4 minimum occupation code | 0.49 (0.032) | 0.16 (0.47) | |
| S5 inferred occupation (Sopāka) = NA | 0.44 (0.082) | 0.16 (0.47) | P3 still p = 0.023 Holm |
| S6 Manu only | 0.47 (0.041) | 0.17 (1.0; n = 9) | |
| S7 VERIFIED rows only | 0.47 (0.040) | 0.16 (0.46) | |
| S8 status from mixed-caste chapters only *(added after the plan, because the search for status markers outside these chapters was more thorough for the 5 Dataset-B groups)* | 0.45 (0.060) | 0.16 (0.47) | |
| Drop Caṇḍāla | 0.41 (0.15) | −0.07 (0.80) | |
| Drop Caṇḍāla + Śvapāka | 0.33 (0.47) | −0.07 (0.80) | |
| Drop Caṇḍāla + Śvapāka + Antyāvasāyin | 0.23 (1.0) | −0.07 (0.80) | Nothing is left: there are no lowest castes. |

**Influence:**
- The H_occ association is carried by the cluster of Caṇḍāla, Śvapāka and Antyāvasāyin. The first two share one rule-set (Manu 10.51–56).
- Leaving out the Caṇḍāla alone keeps τ ≈ 0.41, unadjusted p = 0.038.
- Leaving out Caṇḍāla and Śvapāka removes significance.
- H_end has no signal at all once the Caṇḍāla is dropped (τ = −0.07).

## 6. Stability of parentage vs occupation across texts (descriptive)

**Parentage is unstable across texts.**
- 14 castes appear in ≥ 3 text-rows. 11 of the 14 have more than one parentage. On average only 70% of rows agree with the modal parentage.
- Examples:
  - Pulkasa has 5 different parentages: Niṣāda × Śūdra, Niṣāda × Vaiśya, Vaiśya × Kṣatriya, Śūdra × Kṣatriya, and Niṣāda × Ugra.
  - Ambaṣṭha has 4.
  - Māgadha has 4.

**Occupation is stable at the contact level.** Six castes have occupations in two texts (Manu and Viṣṇu):

| Caste | Manu occupation | Viṣṇu occupation | Category match | Contact level match | Parentage, Manu vs Viṣṇu |
|---|---|---|---|---|---|
| Caṇḍāla | corpses + executions | executions | yes | yes (2) | same (Ś × B) |
| Pulkasa | burrow-animal killing | hunting | yes | yes (1) | **differs** (Niṣāda × Ś vs V × K) |
| Sūta | horses/chariots | horses | yes | yes (0) | same |
| Āyogava | carpentry | stage | no | yes (0) | same |
| Māgadha | trade | praise | no | yes (0) | **differs** (V × K vs Ś × K) |
| Vaidehaka | attending women | keeping women | no | yes (0) | same |

**Reading:**
- Occupation and status are fixed across these two texts. Parentage, the supposed *cause*, moves.
- This fits the texts' own statement that mixed castes "may be known by their occupations" (Manu 10.40; Viṣṇu 16.17; cf. Vasiṣṭha 18.7). On that reading, genealogy was **imputed to** groups whose identity was already fixed.
- It is weak evidence: 6 castes, 2 texts.

## 7. Chronology (Dataset B)

The earliest attestation of each kind of definition, for any group. Two dates are given for each: one using every text's lower (earliest) date bound and one using its upper (latest) bound. Rows tagged UNVERIFIED are excluded; the results are identical with them included and with VERIFIED rows only.

| Feature | Earliest attestation (lower bounds) | Earliest attestation (upper bounds) |
|---|---|---|
| Birth status, karmic/hereditary ("caṇḍāla-yoni") | ChU 5.10.7 (−700) | ChU 5.10.7 (−400) |
| Pratiloma parentage (Śūdra × Brahmin woman) | Gautama 4.17 (−600) | Gautama 4.17 (−150) |
| Impurity / avoidance rule (touch, speech, sight) | Gautama 14.30 (−600) | Āpastamba 2.2.8–9 (−150) |
| Residence segregation | Arthaśāstra 2.4.23, edge of the cremation ground (−300) | Arthaśāstra 2.4.23 (+300) |
| Any assigned occupation | Manu 10.55–56 (−200) | Manu 10.55–56 (+300) |
| Corpse/execution occupation | Manu 10.55–56 (−200) | Manu 10.55–56 (+300) |

Order of first attestation, under both date bounds:

**birth (karmic) → [pratiloma parentage ≈ impurity rules] → residence segregation → occupation assignment.**

Notes:
- A Caṇḍāla's corpse-handling and execution work is first *assigned* in Manu, centuries after the touch, speech and sight rules of Āpastamba and Gautama.
- Āpastamba has the impurity rules and the karmic-birth explanation (2.2.6–8) but **no pratiloma theory**. Kane: Āpastamba "is entirely silent about anuloma and pratiloma castes".
- Earlier texts do mention the group:
  - The Vedic texts only name the Caṇḍāla and Paulkasa (BĀU 4.3.22; VS 30 per Kane).
  - The Pali AN 4.85 treats the caṇḍāla-kula as a hereditary poor "low family". It gives no occupation; "corpse-workers" is the translator's gloss.
- The sole non-Brahmanical occupational descriptions are not in the corpse register:
  - Faxian, c. 400 CE (UNVERIFIED): hunting and selling meat.
  - Xuanzang (UNVERIFIED): an occupational list of butchers, fishers, dancers, executioners and scavengers.

## 8. Bottom line

1. **Within the normative texts, H_occ is better supported than H_end.**
   - Status rank tracks pathogen-contact occupation (Holm p ≈ 0.04), and occupation beats parentage on information criteria.
   - Pratiloma birth and varṇa gap do not predict *caste-specific* degradation (τ ≈ 0.16).
   - H_end succeeds only when the texts' blanket statements about pratilomas are counted as status. That is circular.
2. **The result is fragile.** It rests on three groups (Caṇḍāla, Śvapāka, Antyāvasāyin), whose occupations are assigned almost entirely by one text, Manu. Removing two of them kills it.
3. **Chronology reverses the naive reading of (1).** The untouchability rules (touch, speech, sight, food, sex) and the birth definition are attested *before* any text assigns corpse or execution work. Within the textual record, the corpse/execution assignment looks like a *consequence* of an already-untouchable status: Manu 10.46 says those born of violation "shall subsist by occupations reprehended by the twice-born". It does not look like the cause. Other texts also cut against a contagion logic:
   - Manu 5.131 declares meat from animals killed by Caṇḍālas *pure*.
   - Baudhāyana 1.9.7 says objects a Caṇḍāla touched are purified "by just the wind".
4. **Neither hypothesis is tested historically by these data.** The same authors wrote the parentage, the occupations and the status. What the data show is the authors' theory of status:
   - The theory is genealogical in form: every list starts from parentage, and Manu 10.12 names the Caṇḍāla "lowest of men" in the verse that gives his parentage.
   - It is occupational in its observable content: occupations are stable across texts, while parentages are not.
