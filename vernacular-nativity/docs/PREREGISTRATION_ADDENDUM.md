# Pre-registration addendum: Indian languages at state level, and additional tests

Written 2026-12-28, after the main study (PREREGISTRATION.md, REPORT.md) was finished and
**before** any association between nativity and naming was computed for the India design,
and before any of the additional tests in Part B were run. What had been done when this was
written: the GBIF extraction for India (`src/11_gbif_india.py`) was running; the
transliteration detector (`src/translit.py`) had been checked on 45 hand-labelled labels;
the language-state table (`config/india_language_states.csv`) was fixed. None of these steps
looks at the outcome by exposure.

## Part A. India: does a state's language have a name for the species native to that state?

### A1. Why a separate design

India's states were redrawn along language lines in 1956, so a state is close to a language
homeland. But no openly available, historically grounded native/introduced checklist exists
per Indian state (the state floras and faunas of the Botanical and Zoological Surveys of India
are not open data). The finest legitimate nativity data are:

* **Plants:** WCVP (Kew) status in the seven WGSRPD Level-3 units that make up India:
  IND (peninsula and plains), ASS (Assam region: the north-eastern states), EHM (East
  Himalaya: Sikkim, Arunachal, Darjeeling), WHM (West Himalaya: Jammu-Kashmir, Ladakh,
  Himachal, Uttarakhand), AND, NIC (Andaman, Nicobar), LDV (Lakshadweep).
* **Fishes:** FishBase status for India as a whole (C_Code 356), refined by FishBase's river-
  basin (`ecosystemcountry`) and state (`countrysub`) records where those say *introduced*.

The design therefore combines **nativity from the checklist** with **occurrence in the state
from georeferenced records**: GBIF snapshot 2026-12-01, all Indian plant and fish records.

### A2. Units, exposure and outcome

* **Languages.** Rows of `config/india_language_states.csv` with role `state`, `regional`
  or `link`, and at least 20 named species in the India universe of the taxon. Each
  language's homeland is the list of states in that table. These are the post-1956
  linguistic states, using the same c. 1500 rule as the main study. Nepali (homeland in
  Nepal), Sindhi (Sindh) and Sanskrit (no state) are excluded from the primary analysis.
* **Species universe.**
  * Fishes: FishBase species with status native, endemic or introduced in India.
  * Plants: WCVP accepted species native or introduced in any Indian L3 unit.
* **State record** `rec(s, ℓ)` = 1 if species *s* has at least one record in any of ℓ's
  homeland states. A record is one of:
  * a GBIF record that is not a fossil or a living (cultivated or captive) specimen, has an
    establishmentMeans other than managed, has a coordinate uncertainty of at most 50 km,
    and has a point inside the state polygon (Natural Earth admin-1);
  * for points at sea, a point within 100 km of the state's coast;
  * for records with no coordinates, a stateProvince text that matches the state's name;
  * for fishes, a FishBase `countrysub` or river-basin record mapped to the state.
* **Exposure classes**, with nativity judged at the homeland's L3 unit for plants and at
  India level for fishes:
  * `NS`: native and recorded in the homeland state ("native to the state");
  * `IS`: introduced and recorded in the homeland state;
  * `NE`: native in India but not recorded in the homeland state (for plants, including
    species native to another Indian L3 unit and absent from the homeland's);
  * `IE`: introduced in India but not recorded in the homeland state.
* **Outcome** `y` = 1 if the language has at least one vernacular name:
  * Fishes: any FishBase common name tagged with that language, from any country.
  * Plants: a Wikidata label in the language that is neither a Latin binomial nor a
    binomial written in another script (`translit.classify` returns `translit_binomial`).
  * Variant `y_strict`: the name is also not a loan. A loan is `genus_loan`, or similarity
    ≥ 0.75 to the binomial or to the English name.

### A3. Hypotheses (two-sided, α = 0.05; predicted direction in bold)

| ID | H0 | H1 | Test |
|---|---|---|---|
| **I1 (primary, India)** | P(name \| NS) = P(name \| not NS) | NS species are **more** often named in the state's language | Two-way FE LPM (species + language) on all India rows, exposure NS vs the rest; SEs two-way clustered (species, language); within-species permutation of the NS indicator (2,000); exact conditional logit |
| I2 | P(name \| NS) = P(name \| IS) | NS **>** IS (the original H1 at state level) | Same FE LPM restricted to NS ∪ IS |
| I3 | P(name \| NS) = P(name \| NE) | NS **>** NE (local occurrence among natives) | Same, NS ∪ NE |
| I4 | P(name \| IS) = P(name \| IE) | IS **>** IE (exposure alone creates names) | Same, IS ∪ IE |
| I5a | Among NS rows, P(name) unrelated to the number of records in the state | **Increases** with log(1 + records) (abundance or salience) | FE LPM within NS |
| I5b | Among NE rows, P(name) unrelated to the distance from the homeland to the nearest record | **Decreases** with log distance | FE LPM within NE |
| I6 | The local-occurrence effect is the same when the homeland is replaced by a wrong state | The effect **declines** with the distance between the true and the placebo state | I3 refitted with each language's homeland swapped for its k-th nearest other state (k = 1…10); weighted regression of the estimates on log distance |
| I7 | The I3 effect is equal for commercial and non-commercial fishes | Two-sided: **smaller** for commercial (traded fish carry names across states) | NS × commercial interaction |
| I8 | The I3 effect is equal for dangerous and harmless fishes | Two-sided | NS × danger interaction |
| I9 | Names of introduced and native species equally often carry a foreignness marker | Introduced **more** often | Logit with language FE on named rows. Markers: विलायती/বিলাতি/ਵਲੈਤੀ (*vilayati*), विदेशी (*videshi*), சீமை/ശീമ/సీమ/ಸೀಮೆ (*seemai*), பறங்கி/പറങ്കി/फिरंगी (*parangi*/*firangi*), अंग्रेज़ी (*angrezi*), plus words for China, Japan, Africa, America and Europe, in each script |
| I10 | Among plants introduced to India, P(name) is unrelated to American origin | Species native only to the Americas (arrived after 1492) are **less** often named | LPM with language FE, life form and log range size; SEs clustered by family |
| I11 | Labels of introduced and native species are equally often transliterated binomials | Introduced **more** often (no native word, so the article is titled with the Latin name) | Logit with language FE on labelled rows |
| I12 | In the global design, the native − introduced gap for Indian languages = 0 | **> 0** | Per-language within-species estimates (national or L3 homelands) pooled by random-effects meta-analysis |

I1 is primary for the India study. I2–I12 are corrected with Benjamini–Hochberg within the
India study, as in the main study.

### A4. Sensitivity analyses (pre-specified)

1. Languages with role `state` only.
2. Hindi and Urdu dropped (diffuse link-language homelands).
3. Nepali added with homeland Sikkim.
4. GBIF restricted to preserved specimens (herbarium and museum), removing citizen-science
   records.
5. Outcome `y_strict`.
6. For fishes, GBIF datasets that copy FishBase occurrences dropped.
7. Coordinates only: records placed by stateProvince text dropped.
8. The minimum of 20 named species raised to 100.

## Part B. Additional statistical tests on the global panels (fishes and plants)

| ID | What | Prediction / decision rule |
|---|---|---|
| G1 | Cochran–Mantel–Haenszel common OR over species strata (native vs introduced) and the Breslow–Day (Tarone) homogeneity test | MH OR > 1; heterogeneity reported |
| G2 | One within-species estimate per language (species FE + nat × language). Pooled by REML random-effects meta-analysis (τ², I², Q, 95% prediction interval), with a sign test. Meta-regression on colonial-language flag, log(named-species count), Latin script and homeland size | Pooled > 0; the share of languages with an effect > 0 exceeds ½ |
| G3 | Random slope of nativity by language in the GLMM, tested by likelihood ratio (50:50 mixture of χ²₁ and χ²₂) | Reported |
| G4 | Equivalence tests (TOST) for every secondary hypothesis whose H0 was not rejected. Smallest effect of interest: OR in [0.80, 1.25], or ±2 points for LPM effects | Equivalence declared if both one-sided p < 0.05 |
| G5 | Bayes factors for every hypothesis, from the BIC approximation BF₁₀ = exp((z² − ln n) / 2) | BF > 10 counts as strong evidence for H1; BF < 1/10 as strong evidence for H0 |
| G6 | E-values for H1 (point estimate and the CI limit nearer 1). The risk ratio comes from the FE LPM, with p₀ = mean of the introduced rows | Reported |
| G7 | Rosenbaum sensitivity bound Γ for H1. Native and introduced rows are paired 1:1 at random within species, and McNemar-type upper-bound p-values are computed on the discordant pairs. Median over 200 random pairings | The Γ at which the upper bound p reaches 0.05 is reported |
| G8 | Geographic falsification: each language's homeland is replaced by its k-th nearest other unit (k = 1, 2, 3, 5, 10, 20, 50, 100) and H1 is refitted | The estimate falls toward 0 as k (distance) grows |
| G9 | Lexical elaboration (fishes): number of distinct names per named species × language | Native **>** introduced; Poisson FE (species + language) |
| G10 | Zipf's law of abbreviation: log name length in characters, and multi-word names, among named rows | Native names **shorter**; FE LPM (species + language) |
| G11 | Plant H1 refitted after removing labels that are transliterated binomials | Estimate stays > 0 |
| G12 | Residence time for plants via origin. Among introduced rows: species native only to the Americas vs introduced species from elsewhere, in Old-World homelands, with the interaction for New-World homelands | Old-World homelands: American-origin species **less** often named. Interaction: the gap is reversed or smaller in New-World homelands |
| G13 | Specification curve over outcome variant × status mapping × homeland definition × language threshold × estimator | Share of specifications with p < 0.05 in the predicted direction; median estimate |
| G14 | Holm–Bonferroni over all primary and secondary tests, reported next to BH | — |

## Deviations

Any departure from this addendum will be listed in REPORT.md under "Deviations".

---

**Erratum (added after the analysis, 2026-12-28).** §A1 lists the Nicobar Islands as WGSRPD
code "NIC". The correct code is **NCB**; NIC is Nicaragua. The analysis code initially used NIC,
which made Central American plants count as native to India. This was found and corrected
before the final run; see REPORT_ADDENDUM.md, Deviations, item 1. The text above is left as
originally committed.
