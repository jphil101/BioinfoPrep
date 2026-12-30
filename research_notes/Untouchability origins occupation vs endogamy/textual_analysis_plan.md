# Textual analysis plan: occupation/pollution vs birth/endogamy as predictors of textual status

Written 2026-12-30, **before** any status variable was coded into the CSVs and before any statistic was computed.

Honesty note: the coder (me) had already read the primary passages while extracting them (Gautama 4, Baudhāyana 1.16–17, Vasiṣṭha 18, Manu 10.4–73, Yājñavalkya 1.90–96, Viṣṇu 16, Nārada strīpuṃsa 12.104–115). So this is a *rules-first* plan, not a *blind* one. To limit coder discretion, every coding rule below is mechanical, and the main judgement calls get pre-registered sensitivity analyses.

## 1. Hypotheses

- **H_occ (occupation/pollution):** within a text, a caste's status rank rises with `occupation_pathogen_contact`, coded 0/1/2 from the occupation text alone.
- **H_end (birth/endogamy, Ambedkar 1916):** a caste's status rank is predicted by pratiloma birth (mother's varṇa above father's) and by the varṇa gap between the parents.
- **H0 for each:** no monotone association. Kendall τ_b = 0, and the ordinal-logit slope = 0.
- Both hypotheses can hold at once, so the joint model is reported as well.

## 2. Units and inclusion

- **Text-level row (`textual_mixed_castes.csv`):** one (text, named group) pair where the text gives a named group's parentage, occupation or caste-specific status.
- **Included:**
  - groups born of mixed unions (anuloma, pratiloma, or secondary mixtures of mixed castes);
  - Antyāvasāyin, Śvapāka and similar groups when the text defines them by parentage.
- **Excluded:**
  - same-varṇa offspring (Brahmin from Brahmin, etc.);
  - Vrātya-born tribes (Manu 10.20–23) and "degraded Kṣatriya" peoples (Manu 10.43–44). Their status is defined by lapsed rites, not by mixed union. They are listed in the notes only.
- **Alternative views:** where a text reports a second opinion ("according to some", e.g. Gautama 4.18–21, Baudhāyana 1.17.4), it becomes a separate row with `text` suffixed "(view of some)".
- **Caste-level row (`textual_mixed_castes_by_caste.csv`):** one row per `caste_name_normalized`. Collapse rules:
  - **parentage:** modal (father, mother) pair across texts. Ties are broken in favour of Manu; if Manu does not give it, the earliest text wins. `n_parentage_variants` = number of distinct pairs.
  - **pratiloma_share:** share of texts that code the group pratiloma. `pratiloma_major` = 1 if the share is ≥ 0.5.
  - **varna_gap:** taken from the modal parentage; NA if that parentage is a secondary mixture.
  - **occupation_pathogen_contact:** the maximum across texts (rule 3c). Sensitivity: Manu's own coding only.
  - **status_rank:** the maximum degradation score across texts (rule 4). Silence in one text does not cancel an explicit marker in another. Sensitivity: Manu-only status.

## 3. Coding rules for predictors (written before status coding)

### 3a. union_type
- `anuloma`: the father's varṇa is above the mother's.
- `pratiloma`: the mother's varṇa is above the father's.
- `secondary mixture`: at least one parent is itself a mixed caste, or a non-varṇa group (Dasyu, Niṣāda as a caste, etc.).
- `unspecified`: no parentage given.

### 3b. varna_gap
- Rank B = 1, K = 2, V = 3, Ś = 4. `varna_gap = |rank(father) − rank(mother)|`, which takes values 1–3.
- **NA rule:** if either parent is a mixed caste or a non-varṇa group, `varna_gap` = NA. The text gives no varṇa gap, and imputing one would need the coder's own theory of where mixed castes sit.
- **Secondary-mixture sensitivity variable `pratiloma_lineage`:** 1 if any of these holds, else 0:
  - the text itself calls the secondary union "inverse/reverse" (pratiloma);
  - either parent belongs to a caste that the *same* text defines as pratiloma;
  - the mother's group is ranked above the father's group by the same text's explicit statements.
- **Endogamy index for one-variable tests (`end_index`):** 0 for anuloma; for pratiloma it equals `varna_gap` (1–3).
  - Secondary mixtures: `end_index` = NA in the primary analysis. In sensitivity S2 it is set to `pratiloma_lineage` × 2, which places them mid-scale.

### 3c. occupation_pathogen_contact
Coded **from the occupation phrase alone**, never from status markers or parentage.
- **2** = direct handling of human corpses, faeces, or animal carcasses/hides/blood. Includes:
  - carrying corpses;
  - working on cremation/burial grounds;
  - executing criminals (handling the dead body and blood);
  - leather/hide work;
  - removing village dirt/night-soil;
  - butchery.
- **1** = indirect contact, or killing animals without processing carcasses. Includes hunting, fishing, trapping or killing burrow animals, snaring, and slaughter of wild animals.
  - **Pre-registered judgement:** medicine/healing ("the art of healing", Ambaṣṭha) is coded 1, as contact with sick bodies and fluids. Sensitivity S3 recodes it to 0 and to 2.
- **0** = none. Includes chariot-driving and horse-management, trade, carpentry, attending or guarding women, praising/bard work, boat work, cane dealing, drum-playing, stage performance, and keeping women.
- **Multiple occupations for one caste in one text:** take the maximum. Sensitivity S4 takes the minimum.
- **Occupation stated only by reference** ("lives by his father's occupation", Manu 10.38 Sopāka): code via the father's occupation as stated in the same text, and set `occ_inferred` = 1. Sensitivity S5 sets these to NA.
- **No occupation stated:** NA.

## 4. Coding rule for status (the outcome): `status_rank_ordinal`, 0–3, where higher means more degraded

Only **caste-specific** markers count: the marker must attach to the named group. A marker that attaches to a whole class defined by union type is recorded in `generic_class_markers` but excluded from the primary score. Examples of such class markers:
- "pratiloma-born are outside the Law", Gautama 4.25;
- "pratilomas are like Śūdras", Manu 10.41;
- "pratiloma sons are despised by Āryas", Viṣṇu 16.3;
- "pratiloma-born are bad", Yāj 1.95;
- "all the six are apasada", Manu 10.10/10.16–17;
- "a child of a Śūdra man from a woman of a different class shall be treated like an outcaste", Gautama 4.27.

Counting them would make H_end true by definition, which is the circularity problem. Sensitivity S1 adds them.

Levels:
- **3 (lowest / untouchable):** any one of:
  - (a) explicit "lowest/vilest of men" (adhamo nṛṇām, narādhama, "the one listed last being the vilest");
  - (b) "excluded from all dharma" (sarvadharmabahiṣkṛta), or explicit exclusion from the Śūdra-dharma that other mixed castes share (Kauṭilya 3.7);
  - (c) a touch/sight/speech pollution rule, or a mandated bath after contact, naming the group;
  - (d) residence outside the village *plus* at least one of: clothes of the dead, broken dishes, dogs/donkeys as wealth, ban on night movement, marks of identification;
  - (e) "despised even by those excluded".
- **2 (despised / excluded, short of 3):** a caste-specific marker of exclusion or contempt. Examples: dwelling outside the village alone; "sinful"; "despised by good men"; wearing the clothes of the dead or eating reprehensible food (without the level-3 bundle); "wicked"; "neither fully alive nor a corpse".
- **1 (low/neutral):** named with parentage and/or occupation only, with no caste-specific positive or negative marker. Includes "resembles both parents" and similar neutral descriptions.
- **0 (elevated):** a caste-specific positive marker. Examples:
  - entitled to initiation or sacrifice by name;
  - "superior";
  - rising to a higher status after n generations, stated for that named group (e.g. Niṣāda, Baudhāyana 1.16.13–14);
  - the śāstra granting a named group dvija rites.
- If a row has both a positive and a negative caste-specific marker, the higher (worse) level wins.
- Status is coded from `status_markers_verbatim` only, after the predictors have been coded.

## 5. Analyses (all pre-specified)

### Primary family (caste level), Holm-corrected together (4 tests)
- **P1:** Kendall τ_b(status_rank, occupation_pathogen_contact). Exact permutation p-value: full enumeration if n ≤ 9, else 200,000 Monte-Carlo permutations; two-sided.
- **P2:** Kendall τ_b(status_rank, end_index), on primary mixtures only.
- **P3:** Fisher exact test, lowest (status = 3) vs pathogen contact = 2.
- **P4:** Fisher exact test, lowest (status = 3) vs pratiloma (`pratiloma_major`).
- For each τ: 10,000-replicate percentile bootstrap 95% CI (case resampling). Spearman ρ is also reported, descriptively.

### Model comparison (caste level)
- Run on the common subset where status, occupation and union-type are all non-missing, so that likelihoods are comparable.
- Models:
  - M_occ: status ~ occupation_pathogen_contact (linear term);
  - M_end: status ~ pratiloma + varna_gap;
  - M_joint: both sets of terms.
- Ordinal logit (statsmodels OrderedModel, logit link). Report AIC, BIC, Akaike weights and BIC weights.
- Vuong test for non-nested M_occ vs M_end, with the Schwarz-corrected version. Per-observation log-likelihoods come from the fitted ordinal models.
- **If the ordinal logit fails** (complete separation, non-convergence, or N too small for at least 1 event per parameter per category), fall back to proportional-odds-free comparisons:
  - Spearman/Kendall tests with permutation p-values;
  - linear models of status on each predictor set, with Gaussian log-likelihood AIC/BIC, labelled as a fallback.
  - Separation is reported, not hidden.

### Text-level sensitivity
- OLS of status on the predictors with cluster-robust SEs by caste.
- Logit for lowest = 3 with cluster-robust SEs by caste, if estimable. Text fixed effects are added in a second spec, to absorb how much each text says.

### Pre-registered sensitivity analyses
- **S1:** add generic class markers to status. Expectation stated in advance: this mechanically favours H_end.
- **S2:** include secondary mixtures, with `end_index` from `pratiloma_lineage`.
- **S3:** medicine coded 0, and medicine coded 2.
- **S4:** minimum rather than maximum occupation code.
- **S5:** inferred occupations set to NA.
- **S6:** Manu-only status and occupation (single-text analysis; no cross-text max).
- **S7:** drop QUOTED and UNVERIFIED rows.

### Descriptive stability check (not a hypothesis test)
- For castes attested in ≥ 3 texts with parentage, compute the share of texts agreeing with the modal parentage.
- For castes with ≥ 2 texts giving occupation, compute the share agreeing with the modal occupation category.
- If parentage is far less stable across texts than occupation or status, that suggests the authors fitted parentage to a group whose occupation and status were already fixed. This is the "post-hoc genealogy" reading, which is in the spirit of Manu 10.40 and Viṣṇu 16.17, where mixed castes are "known by their acts".

### Power / minimum detectable effect
- For n castes, MDE for Kendall τ at two-sided α = 0.05 and 80% power, using the asymptotic null variance Var(τ) = 2(2n+5) / (9n(n−1)).
- For each Fisher test: Monte-Carlo power for an odds ratio of 10 at the observed margins.
- Any non-significant result is to be read against these MDEs. It is not evidence of no effect.

## 6. Interpretation constraints, stated in advance

- **Circularity:** the same authors assigned parentage, occupation and status. The data therefore measure the *authors' theory of status*, not the historical origin of untouchability. A positive association for either hypothesis shows only that the authors' scheme is internally consistent along that axis.
- **Causal direction:**
  - The texts make parentage the defining fact and present occupations as consequences (Manu 10.46: those born of violation "shall subsist by occupations reprehended by the twice-born").
  - The texts also say mixed castes "may be known by their occupations" (Manu 10.40; Viṣṇu 16.17; cf. Vasiṣṭha 18.7). That points the other way: occupation is the *observable*, and parentage is *imputed* to it.
  - Both are recorded verbatim.
- **Chronology (Dataset B)** is the only part that can speak to historical order. Even there, the order is "order of attestation in surviving texts", not order of social practice. Vedic and Dharmasūtra dates are uncertain by centuries.
- **Expected confound:** the Caṇḍāla is simultaneously the extreme pratiloma (gap 3), the corpse/execution caste (contact 2), and the lowest (status 3). With so few castes, one influential case can drive every test. A **leave-Caṇḍāla-out** (and leave-Śvapāka-out) influence analysis is pre-specified.
