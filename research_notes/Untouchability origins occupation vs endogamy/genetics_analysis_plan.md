# Pre-registered analysis plan — population genetics and the origin of untouchability

Written **before** any test was run (file created prior to `genetics_analysis.py`). Dataset: `genetic_groups.csv`
(83 group-rows compiled from published tables; provenance and verification flag on every row).

## 0. What genetics can and cannot decide

**Framing, stated up front and repeated in the results.** Allele-frequency differences between caste groups are a
record of *who married whom*, nothing else. They carry no information about ritual purity, pollution, hygiene,
pathogen load, moral worth or cognitive traits, and nothing in this analysis can be read as a biological basis for
caste rank. The direction of causation runs from the social rule to the genome: endogamy was imposed, and the genome
recorded it. Genetics can date **when** gene flow between groups stopped and describe **how** groups are related.
It cannot say **why** the rule was made, which is the question the project is actually asking. Every result below
is therefore a constraint on candidate histories, not a test of them.

## 1. Competing theories and what each predicts genetically

| Theory | Core claim | Genetic prediction | Discriminating? |
|---|---|---|---|
| **T1 Occupational subdivision** (shared population split by craft/service role) | untouchable jātis are occupational slices of the same local population | SC groups cluster with *local* non-SC groups; little or no systematic ancestry difference beyond drift; group differentiation tracks subsistence/occupation better than rank | partially |
| **T2 Endogamy / gender control** (Ambedkar 1916; Chakravarti) | caste is enclosed by control of women's marriage; "caste is an enclosed class" | strong per-group founder events and high FST **at the jāti level in every rank stratum**, including upper castes; sex-biased gene flow (hypergamy) leaving Y/mtDNA asymmetry; onset datable to a social horizon | yes, for mechanism |
| **T3 Separate racial origin** (Risley's "racial" theory of caste) | untouchables are a distinct aboriginal race conquered and ranked | SC groups across regions resemble each other more than they resemble their regional non-SC neighbours; a rank-aligned, region-crossing ancestry axis | yes, falsifiable |
| **T4 Tribal absorption** (Ambedkar's "Broken Men"; Ghurye) | untouchables are formerly tribal/outsider groups absorbed at the base | SC groups intermediate between tribal and caste groups on the ancestry cline; shared drift with local tribes | weakly |

T1 and T4 are **not** mutually exclusive and are hard to separate with group-level summary statistics; T3 is the one
theory that makes a sharp, falsifiable prediction, so it gets the most careful test.

## 2. Hypotheses, metrics, tests

### G1 — Separate-origin test (T3 vs T1/T4)
- **H0:** ancestry distance between an SC group and a non-SC group of the *same* region equals the ancestry distance
  between two SC groups of *different* regions.
- **H1 (T3 predicts):** SC–SC between-region < SC–nonSC within-region (SC groups form a region-crossing cluster).
- **Metric:** |Δ ANI%| from Reich et al. 2009 Table 2 (the only per-group, directly differenceable ancestry
  coordinate retrievable this session). Pairwise FST matrices and PCA coordinates are in supplementary tables that
  could not be downloaded (see §5), so the FST-based version of this test is **not** run; the published summary FST
  values are reported descriptively only.
- **Test:** build all group pairs; classify each as within-region (same state) or between-region, and by caste pair
  type. Compare mean |ΔANI| by **permutation** (10,000 shuffles of the region/category labels across groups,
  recomputing the pair statistic each time; pairs are not independent, so the unit of permutation is the *group*, not
  the pair). Two-sided. Report observed difference, permutation p, and bootstrap 95% CI over groups.
- **Secondary, descriptive:** published within-state vs cross-state FST contrasts (Reich 2009 text) and the AMOVA
  variance partition of Arunkumar et al. 2012 Table 3, which compares grouping Tamil Nadu jātis by geography vs
  caste-vs-tribe vs varna rank vs subsistence. Highest F_CT = the classification that best describes real
  reproductive boundaries.
- **Power:** with ~5 regions and 2–3 SC groups having ANI values, power to detect anything but a very large effect is
  near-nil. A null result here is **not** evidence for T3's rejection on its own; it is reported with the
  AMOVA/FST evidence, which is better powered.

### G2 — Timing of endogamy onset vs textual codification
- **Quantities:** Basu et al. 2016 endogamy onset ≈ **70 generations ago**; Moorjani et al. 2013 ANI–ASI admixture
  **1,900–4,200 years ago**; Arunkumar et al. 2012 BATWING social stratification 6–4 kya with no detectable
  admixture across the last 3 kya; Narasimhan et al. 2019 Kalash ANI admixture 110 ± 12 generations.
- **Uncertainty propagation:** generation time is the dominant unstated parameter. Monte-Carlo over
  g ~ Uniform(25, 32) years (the range used across these papers: 25–30 in older work, 29 in Moorjani/Reich-lab
  papers), × a ±15% relative SE on the generation count (no SE is published for the Basu 70-generation figure, so
  this is an **assumed, declared** uncertainty, not a published one), × calendar anchor 1950 CE for "present".
- **Comparison anchors (fixed, from the textual record):** Dharmasūtras c. 300 BCE; Manusmṛti c. 100–200 CE;
  Faxian's eyewitness report of *caṇḍāla* avoidance c. 400 CE.
- **Output:** posterior-style distribution of the endogamy-onset calendar date; probability mass before / within /
  after each anchor. **Pre-declared interpretation rule:** a median onset *after* the Dharmasūtra horizon means
  genetics dates the *hardening of jāti endogamy* later than the first texts prescribing it — i.e. the texts are not
  a record of an already-genetically-sealed population, and the social rule and its genetic signature are separable
  events. This does not adjudicate whether untouchability existed earlier as practice.

### G3 — Founder-event strength by caste category and by occupational pathogen contact
- **H0:** IBD founder-event score (Nakatsuka 2017, as a multiple of the Finnish score) is independent of (a) caste
  category and (b) occupational pathogen-contact class.
- **Test:** Mann–Whitney U (SC-Dalit vs non-SC; contact class ≥1 vs 0) plus a permutation test on the difference in
  medians. Region adjustment by permuting labels *within* region where N permits; with N=14 it does not, so the
  region-adjusted version is reported as not estimable rather than silently skipped.
- **Pre-declared caveat that governs interpretation:** Nakatsuka Table 1 is a **selected** subset — it lists only
  groups with census size > 1M *and* IBD score above both Finns and Ashkenazi Jews. Any test on it is conditioned on
  a high IBD score and is therefore **not** a valid test of whether founder-event strength differs by caste. It can
  only answer the much weaker question "among already-strong-founder-event groups, is the score graded by caste?"
  The unconditional test needs Supplementary Table 5 (all 263 groups), which could not be downloaded. **This
  limitation is reported as the primary result of G3, not as a footnote.**

### G4 — Sex-biased gene flow (anuloma hypergamy) — bears on T2
- **H0:** the association between caste rank and genetic distance to West Eurasians is the same for paternal
  (Y), maternal (mtDNA) and biparental (autosomal) loci.
- **H1 (hypergamy predicts):** rank–distance association strongest on the Y and weakest/absent on mtDNA, because
  women moved up the hierarchy while men did not move down it; upper castes then hold West-Eurasian-like Y lineages
  with locally-derived mtDNA.
- **Metrics:** Watkins et al. 2008 Table 6 (Slatkin linearized FST to Europeans for Y and mtDNA; DSW for 45
  autosomal STRs, 7 rank-aggregated units), Table 7 (AMOVA: among-caste variance component by locus type), Table 9
  (Spearman rank correlation of genetic distance with caste rank by locus type); Bamshad et al. 2001 (mtDNA West
  Eurasian haplogroup frequency ∝ caste rank; Y affinity to Europeans ∝ rank); Reich 2009 (ANI% higher in upper
  castes, P=0.0025, and still significant controlling for language, P=0.0048).
- **Test:** paired comparison across the 7 rank-aggregated units of Y vs mtDNA distance-to-Europeans
  (Wilcoxon signed-rank; exact sign test given N=7), and the ratio of lower-to-upper distance increase on Y vs mtDNA
  within each state. Published Spearman ρ by locus type is reported directly — note that Watkins's units are
  **pooled rank aggregates, not jātis**, and the "caste rank" variable is ordinal with 3–4 levels, so this is a weak
  design that can only corroborate, not establish, sex bias.
- **Independent check:** the Y-vs-autosome contrast is confounded by the 4× smaller effective population size of the
  Y, which inflates drift and hence FST on the Y regardless of any social process. Direction of the rank
  *correlation* is informative; the magnitude of the Y/mtDNA distance ratio is not. Stated in the results.

## 3. Multiple testing and estimation
- Family of primary tests = {G1 permutation, G3a MWU, G3b MWU, G4 signed-rank} → **Holm–Bonferroni** across these 4.
- G2 is estimation, not a test; no correction applied, uncertainty reported as an interval.
- 95% CIs by bootstrap over groups (10,000 resamples), reported alongside every point estimate.
- Random seed fixed (42) and printed.
- **Power:** every test here has N between 7 and 25 groups. Minimum detectable effect sizes are computed and
  printed, so that null results are reported as "underpowered" rather than "no effect".

## 4. Coding rules (fixed before analysis)
- `caste_category` ∈ {brahmin, other_upper, middle_obc, sc_dalit, st_tribal, other}. Where a source's own label
  conflicts with the modern administrative category, the source label is kept in `notes` and the administrative
  category used in the variable (e.g. Reich 2009 calls Sahariya "Lower caste"; it is a Scheduled Tribe/PVTG and is
  coded `st_tribal`, with the discrepancy recorded).
- `pathogen_contact_class`: 2 = routine contact with faeces, corpses, carcasses or raw hides; 1 = laundering,
  barbering, butchery, fishing, hunting, leather-adjacent craft; 0 = none of these. Coded from the *traditional*
  occupation attributed in the source or in standard ethnography, **not** from present-day employment. This is the
  weakest variable in the dataset: jāti-level occupational attributions are themselves colonial-ethnographic
  constructs, often normative rather than descriptive, and many members of every group farmed.
- Pooled or rank-aggregated units (Watkins) are flagged and excluded from jāti-level tests.

## 5. Known data gaps, declared in advance
- **Moorjani et al. 2013 per-group dates (Table 1)** — the PMC record returns metadata only (author-manuscript
  embargo); cell.com and core.ac.uk are outside this session's network allowlist. Only the published **range**
  (1,900–4,200 years ago) is used, flagged VERIFIED from the abstract; per-group values are **not** entered, and a
  web-search summary giving specific group generation counts was **rejected as unverifiable** (it was internally
  inconsistent with the paper's own abstract range).
- **Nakatsuka Supplementary Table 5 (263 groups)** — nature.com redirects to an auth endpoint (idp.nature.com,
  not allowlisted); PMC and EuropePMC supplement binaries are not reachable. Only the 14-group Table 1 is available.
- **Narasimhan et al. 2019 Table S1–S5** — .xlsx not retrievable; per-group steppe Z-scores other than
  Brahmin_Tiwari (−7.9) and Bhumihar_Bihar (−7.0) are not entered.
- **Basu et al. 2016 per-group ancestry fractions** — PMC returns metadata only; the five-component values per
  population are not entered. The 70-generation figure is from the abstract.
- **No Dhobi (washermen), Nai (barbers), Dom, Valmiki/Bhangi (sanitation labour) or Chamar-proper group** appears in
  any genome-wide dataset reachable here. These are precisely the pathogen-contact-class-1 and -2 occupations whose
  genetic position the project's core question is about. **The pathogen-contact analysis is therefore structurally
  underpowered and its null results mean almost nothing.** Said plainly in the results.

## 6. Falsification conditions
- T3 (separate racial origin) is **supported** if G1 shows SC groups closer to distant SC groups than to local
  non-SC groups; **undermined** if within-region pairs are closer regardless of caste, or if occupation/subsistence
  beats rank in the AMOVA.
- T2 is **supported** if founder events and jāti-level FST are strong across *all* strata (not just the base) and if
  G4 shows a Y-specific rank gradient; **undermined** if differentiation is confined to SC groups.
- T1/T4 are **supported** if ancestry is organised by region and subsistence rather than by rank; neither can be
  separated from the other with these data, and that will be stated rather than resolved.
