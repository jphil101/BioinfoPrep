# Do languages have words for the organisms that are native to their homeland?

Pre-registration, written and committed **before** any model was fitted
(see the git timestamp of this file versus `results/`). Changes made after data
contact are listed at the end under *Deviations*.

---

## 1. Question

Is the existence of a vernacular (folk or common) name for a species in a
language associated with the species being **native** to the territory where that
language is historically spoken? Is the association changed by the species'
**danger** (venomous, poisonous, pest, invasive), its **commercial and food value**,
its **salience** (size, habitat) and its **residence time** (how long ago an
introduced species arrived)?

## 2. What geographic level do native/introduced data exist at?

Only sources that are curated from the literature, version-stamped and citable
were considered "legit".

| Level | Source (taxa) | Native/introduced flag | Notes |
|---|---|---|---|
| Continent / biogeographic realm | IUCN Red List, WWF ecoregions | yes | Too coarse for languages |
| **Country / territory (~300 units)** | **FishBase & SeaLifeBase** (fishes, ~35k spp; aquatic invertebrates, mammals, reptiles) | native, endemic, introduced, extirpated, questionable, stray, misidentification, with reference per record | FishBase "countries" include sub-national/insular units: Hawaii, Alaska, Taiwan, Ryukyu, Canary Is., Azores, Madeira, Galápagos, Easter I., the four UK nations |
| Country | IUCN Red List range "origin" codes (all assessed vertebrates) | native, introduced, reintroduced, vagrant | Needs a registered download; not reachable from this sandbox |
| Country | GRIIS – Global Register of Introduced & Invasive Species (196 countries) | introduced / invasive only | No native baseline |
| **"Botanical country" = WGSRPD Level 3 (368 units)** | **WCVP / Plants of the World Online** (Govaerts et al. 2021, *Sci. Data* 8:215), ~350k vascular plant spp | native, introduced, extinct, doubtful | US states, Canadian provinces, Australian states, Chinese and Brazilian regions, Indian sub-regions (India, Assam, E & W Himalaya) are separate units |
| WGSRPD L3/L4 + sub-national | GloNAF (naturalised aliens, 1,029 regions) | alien only | Not reachable here |
| State / province | FishBase `countrysub` (USA, Canada, Australia, Brazil, China, Japan, India, Indonesia) | native / introduced | Indian states: only 853 records, too sparse to test |
| State | USDA PLANTS (US), VASCAN (Canada), APC (Australia), Flora of China | native / introduced | Single-country only |
| County / grid cell | BONAP (US counties), BSBI hectads (UK), national atlases | native / archaeophyte / neophyte | Single-country only |

**Historical accuracy.** In every source above, "native" means present without
human-mediated introduction. European floras further split aliens into
*archaeophytes* (introduced before 1500 CE) and *neophytes* (after 1500).
FishBase's introductions table (`intrcase`) records the **year** of 2,656
introductions, which allows a residence-time test. Language homelands are
defined **as of c. 1500 CE** (before European colonial expansion), so that a
language is compared with the biota its speakers lived with for centuries
(`config/*_language_homelands.csv`).

**Conclusion.** Large, multi-language tests are possible at two levels: the
**FishBase country/territory** level (animals) and the **WGSRPD Level-3
botanical country** level (plants). State-level data exist only one country at
a time. For India, states were drawn along language lines in 1956, so India
would be the ideal natural experiment, but the state-level species data are too
sparse.

## 3. Data

* **Study 1 (primary): FishBase v25.04 + SeaLifeBase v25.04** (rOpenSci parquet
  mirror). Tables: `species`, `country`, `comnames` (332k FishBase + 60k SLB
  names, each tagged with **language and country**), `language`,
  `languagecountry`, `intrcase`, `alieninvasive`.
* **Study 2 (replication): WCVP** (rWCVPdata) native/introduced status at
  WGSRPD L3 × **Wikidata labels** in ~150 languages (a Wikidata entity-label
  dump). A label counts as a vernacular name when it differs from the scientific
  name, so labels a bot copied from the binomial are excluded.

## 4. Units, exposure, outcome

**Unit of analysis:** species *s* × language *L*.

**Homeland H(L):** the set of territories where L was spoken c. 1500 CE.
* Fish: FishBase `languagecountry` rank 1–2 countries. If L has none, rank-3
  countries where names in L were actually recorded. Historical overrides for
  colonial languages (English → UK + Ireland; Spanish → Spain; Portuguese →
  Portugal + Azores + Madeira; French → France, Belgium, Switzerland,
  Luxembourg, Monaco; Dutch → Netherlands, Belgium; Danish → Denmark; Italian →
  Italy etc.).
* Plants: hand-curated WGSRPD L3 codes (`config/plant_language_homelands.csv`).

**Exposure: status(s, L)**
* `native`: native or endemic (also extirpated, i.e. historically native) in
  ≥1 homeland territory.
* `introduced`: present as introduced in ≥1 homeland territory and native in
  none.
* `absent`: no record in the homeland.
* Records flagged questionable, misidentification, error or stray are
  dropped.

**Outcome Y(s, L) = 1** if ≥1 vernacular name of *s* exists in L.
* Fish: `NameType` = vernacular. FAO, AFS and market names are excluded
  because they are coined trade standards.
* Plants: a Wikidata label in L that differs from the binomial after
  normalisation.

**Eligible languages:** ≥50 species with a vernacular name in the source. This
threshold ensures the language was actually surveyed. Sensitivity runs use ≥200.

## 5. Hypotheses

Every test is two-sided at α = 0.05, with the predicted direction stated in
advance. H1 is the single **primary** hypothesis. H2–H9 are **secondary** and
corrected with Benjamini–Hochberg FDR (q = 0.05) within each study.
"Within-species" means the estimate uses species fixed effects, so each species
is compared with itself across languages.

| ID | Null hypothesis H0 | Alternative H1 (predicted direction) | Test |
|---|---|---|---|
| **H1 (primary)** | Among species present in a language's homeland, P(name \| native) = P(name \| introduced) | P(name \| native) **>** P(name \| introduced) | Two-way FE (species + language) logit and LPM on present rows; SEs clustered by language; within-species permutation test |
| H2 | P(name \| introduced) = P(name \| absent) | introduced **>** absent: exposure alone creates names | Same models, all rows |
| H3 | Among introduced species, P(name) is unrelated to year of introduction | Earlier introductions are **more** often named (residence time) | Logit of Y on log(years since introduction), language FE |
| H4a | Commercial importance is unrelated to P(name) | Commercial species are **more** often named | GLMM main effect |
| H4b | The native − introduced gap does not depend on commercial importance | The gap is **smaller** for commercial species: utility overrides nativity | status × importance interaction |
| H5a | Danger is unrelated to P(name) | Dangerous species (venomous, traumatogenic, poisonous, ciguatoxic) are **more** often named | GLMM main effect |
| H5b | The native − introduced gap does not depend on danger | Gap **smaller** for dangerous species | Interaction |
| H6 | Among introduced species, documented harmful impact (invasive or adverse ecological effect) is unrelated to P(name) | Harmful introductions are **more** often named | Logit within introduced rows |
| H7 | The native − introduced gap is equal for regional/indigenous and colonial/global languages | Gap is **larger** for regional/indigenous languages | status × language-type interaction |
| H8 | Names of introduced and native species are equally often loanwords (transliterations of the scientific or English name) | Introduced species' names are **more** often loanwords | Logit on named rows, loanword = normalised similarity ≥ 0.75 to genus, binomial or English name |
| H9 | Body size and shallow/freshwater habitat are unrelated to P(name) | Larger and shallow/freshwater species are **more** often named (encounter rate) | GLMM covariates |
| H10 (plants) | Life form (tree, shrub, herb, etc.) is unrelated to P(name) | Trees and shrubs are **more** often named than herbs and epiphytes | GLMM covariate |

## 6. Statistical models

1. **Two-way fixed-effects logit and linear probability model (LPM)**:
   `Y ~ native + introduced | species + language`. The species FE absorbs every
   species-level confound (usefulness, size, charisma, taxonomic attention).
   The language FE absorbs survey effort and lexicon size. LPM coefficients are
   risk differences. SEs are clustered by language (≥100 clusters) and also
   two-way by species and language.
2. **Conditional logit** stratified by species, restricted to present rows
   (native vs introduced), with language dummies, giving the odds ratio for H1.
3. **Mixed-effects logistic regression (lme4::glmer)** on present rows:
   `Y ~ status * (commercial + dangerous) + log(length) + habitat + aquaculture
   + game + aquarium + (1|language) + (1|family/genus)`. Species traits cannot
   be estimated with species FE, so this model covers H4, H5 and H9.
4. **Permutation test for H1**: shuffle the status labels *within species
   across languages* 2,000 times and compare the observed within-species
   native − introduced difference with that null.
5. **Robustness:** leave-one-language-out, a language-cluster bootstrap,
   ≥200-species language threshold, "current" homelands (colonial ranges
   included), dropping name records that share a reference with the status
   record (circularity check), and freshwater-only species.
6. Effect sizes are reported as odds ratios and risk differences with 95% CIs.
   p-values never appear without an effect size.

## 7. Known threats to validity, and the design response

| Threat | Why it matters | Response |
|---|---|---|
| Absence of a recorded name ≠ absence of a word (detection bias) | Name lists cover some taxa or regions only | Language FE; ≥50 and ≥200 thresholds; the native vs introduced comparison is made within the same surveyed language |
| Introductions are biased toward useful species | Would inflate names for introduced species and work *against* H1 | Species FE (the same species native in one place, introduced in another) |
| Circularity: a country checklist supplies both presence and names | Inflates native naming | Drop names whose reference = status reference |
| Coined nomenclature lists (e.g. Estonian, Danish, Mandarin names for all world fishes) | Names exist regardless of nativity, so effects shrink toward 0 | Report heterogeneity; sensitivity excluding languages where >50% of named species are absent from the homeland |
| Non-independence (phylogeny, neighbouring languages, shared loanwords) | Understated SEs | Species and genus FE or RE; clustering by language; permutation inference |
| Homeland coarseness (e.g. Malayalam ↔ all of peninsular India) | Misclassifies non-native species as native (non-differential) | Biases toward the null, so estimates are conservative |
| Colonial languages: "native" vs "introduced" both new to the speakers | Different mechanism | H7 tests this explicitly |
| Wikidata labels track Wikipedia editing, not folk lexicon | Measurement error | Plants are a replication with a different name source; the loanword filter is reported separately |

## 8. Deviations

Recorded in `docs/REPORT.md` if any occur.
