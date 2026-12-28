# Native species get names: results

Pre-registration: [`PREREGISTRATION.md`](PREREGISTRATION.md), committed (fa0fe76) before any model
was fitted. All numbers below come from `results/`; the code is in `src/`.

> **Follow-up:** Indian languages at state level, and 14 further tests on these panels
> (meta-analysis by language, placebo homelands, Rosenbaum bounds, E-values, specification
> curve, Bayes factors, equivalence tests and others) are in
> [`REPORT_ADDENDUM.md`](REPORT_ADDENDUM.md), pre-registered in
> [`PREREGISTRATION_ADDENDUM.md`](PREREGISTRATION_ADDENDUM.md).

## Answer in brief

**Yes. When the same species is compared with itself across languages, it is far more likely to
have a name in languages whose homeland it is native to.**

* **Fishes and other aquatic animals** (164 languages): a species is **+24 percentage points**
  more likely to be named in the language of a homeland where it is native than in one where it
  was introduced. Odds ratio **15.0** (95% CI 12.0–18.7).
* **Vascular plants** (114 languages): **+10 pp**, OR **3.9** (3.7–4.2).
* Under 2,000 within-species permutations of the native/introduced labels, no permuted value came
  close to either observed effect.

The effect is invisible in raw numbers and even reversed. Introduced species are named *more* often
(18% vs 8%) because humans introduce useful species, while native biotas include thousands of
obscure deep-sea fishes and minor herbs. The within-species design removes that selection.

* **Danger:** dangerous species (venomous, poisonous, ciguatoxic, traumatogenic) are named more
  often (OR 1.4), and so are pests (OR 1.9). Among introduced species, those with documented
  harmful or invasive impact are more often named (OR 1.9). Danger does **not** shrink the native
  advantage (interaction OR 0.93, not significant).
* **Commercial and food value:** commercially fished species are named more often (OR 2.1), and so
  are aquaculture species (1.9), aquarium species (1.6) and game fish (1.3). Against my
  prediction, utility does **not** override nativity. It *amplifies* it: the native advantage is
  about twice as large for commercial species (interaction OR 2.0). A commercially valuable
  introduced fish is no more likely to be named than a worthless one.
* **Residence time:** an introduced fish gets a name more often the longer it has been present
  (OR 7.6 per ten-fold increase in years since introduction; 43% of pre-1900 introductions are
  named vs 13% of post-1975 ones). The result holds within species.
* **Loanwords:** names of introduced species are about twice as often borrowings of the
  scientific or English name (fishes 27% vs 8%; plants 8.5% vs 4.1%). Introduced species tend to
  receive a borrowed word; native species tend to have a native-coined one.
* **Salience:** large, freshwater and shallow-water fishes are named more often (OR 3.9 per
  ten-fold length; 2.0 for freshwater; 0.43 for deep water). Trees are named more often than
  herbs (OR 3.6), and widespread species more than range-restricted ones.
* **Language type:** in fishes, the native advantage is much smaller for the colonial languages
  (English, Spanish, Portuguese, French, Dutch) than for regional and national languages (about
  +10 vs +25 pp). This did **not** replicate in plants.

---

## 1. What geographic level do legitimate native/introduced data exist at?

The full survey is in the pre-registration (§2). In summary:

* **Country/territory** (about 300 units, including sub-national and insular units such as
  Hawaii, Alaska, Taiwan, Canary Is., Azores, Galápagos and the four UK nations). Covered by
  **FishBase/SeaLifeBase**, IUCN range "origin" codes and GRIIS. Each FishBase record carries a
  literature reference and a status (native, endemic, introduced, extirpated, questionable,
  misidentification).
* **WGSRPD Level 3 "botanical countries"** (368 units). **WCVP / Plants of the World Online**
  (Kew) covers ~350k vascular plants. US states, Canadian provinces, Australian states, Chinese
  and Brazilian regions and Indian sub-regions (peninsular India, Assam, East and West Himalaya)
  are separate units.
* **State/province and finer:** these exist only one country at a time (USDA PLANTS, VASCAN,
  Australian Plant Census, Flora of China, county atlases). The one multi-country state-level
  source, FishBase `countrysub`, has only 853 records for all Indian states, which is too sparse.
  India's states were drawn along language lines in 1956, which would make them an ideal natural
  experiment. That would need a state-level Indian checklist (Botanical Survey of India, India
  Biodiversity Portal) that is not openly downloadable.

"Native" in all of these sources means present without human-mediated introduction. Language
homelands were set to **c. 1500 CE**, so English = Britain and Ireland, Spanish = Spain, and so on
(`config/plant_language_homelands.csv`, plus the overrides in `src/01_fish_panel.py`). This
compares each language with the biota it lived alongside for centuries.

## 2. Data actually used

| | Study 1: fishes and aquatic animals | Study 2: vascular plants |
|---|---|---|
| Status source | FishBase + SeaLifeBase v25.04 `country` tables (415k species×country records) | WCVP distributions (2.0M species×L3 records) |
| Name source | FishBase/SeaLifeBase `comnames` (392k names, each tagged with language + country); vernacular type only, FAO/AFS/trade names excluded | Wikidata entity labels in 159 languages (593k items mapped to 340k WCVP species); a label counts only if it is not the scientific name |
| Languages analysed (≥50 named species) | **164** (150 regional/national, 9 creole/settler, 5 colonial) | **114** (58 national, 40 regional, 8 indigenous, 6 colonial, 2 other) |
| Species × language rows where the species is present in the homeland | **662,291** (656,887 native; 5,404 introduced; 68,535 species) | **866,166** (788,596 native; 77,570 introduced; 231,256 species) |
| Rows including absent species (H2) | 7.8 M | 6.1 M |
| Species native in one homeland and introduced in another (they identify H1) | 788 | 8,023 |

## 3. Why the raw numbers mislead

![raw vs within](../results/figures/fig1_raw_vs_within_species.png)

| Raw naming rate, species present in homeland | Native | Introduced |
|---|---|---|
| Fishes and aquatic animals | 7.9% | 17.6% |
| Plants | 8.3% | 17.9% |

Introduced species are a **selected** set: carp, tilapia, trout, potatoes and eucalyptus are moved
around the world *because* people value them, and valued organisms get names everywhere. Native
biotas include every obscure goby, amphipod and sedge. Comparing the two sets compares usefulness,
not nativity.

The pre-registered design therefore compares **each species with itself** (species fixed effects,
or conditional logit stratified by species), holding the language's overall naming propensity
fixed (language fixed effects). That removes every species-level confound: usefulness, size,
beauty, taxonomic attention and global fame. The identifying contrast is, for example, *Cyprinus
carpio* in Czech (native) against *Cyprinus carpio* in Malayalam (introduced).

![example species](../results/figures/fig2_example_species.png)

The exceptions fit the danger result. Two pufferfish, *Lagocephalus sceleratus* (a toxic invader
of the Mediterranean) and *Sphoeroides pachygaster*, are named more often where they were
introduced.

## 4. Pre-registered hypotheses: verdicts

The decision rule was two-sided α = 0.05. H1 is primary. H2–H10 carry Benjamini–Hochberg FDR
correction within each study.

| Study | ID | H0 | Predicted H1 | Estimate (95% CI) | Adj. p | Verdict |
|---|---|---|---|---|---|---|
| Fish | **H1** | P(name \| native) = P(name \| introduced) | native > introduced | **OR 15.0** (12.0–18.7); RD +23.9 pp (19.4–28.4) | <1e-100 | **Supported** |
| Fish | H2 | introduced = absent | introduced > absent | OR 10.4 (9.0–12.0) | <1e-100 | Supported |
| Fish | H3 | years since introduction irrelevant | older → more named | OR 7.6 per 10× years (4.0–14.2) | 6e-10 | Supported |
| Fish | H4a | commercial value irrelevant | commercial → more named | OR 2.13 (1.95–2.31) | <1e-15 | Supported |
| Fish | H4b | native–introduced gap independent of value | gap **smaller** for commercial | OR 1.97 (1.17–3.34) | 0.012 | **H0 rejected, opposite direction**: gap is *larger* |
| Fish | H5a | danger irrelevant | dangerous → more named | OR 1.38 (1.22–1.57) | 5e-7 | Supported |
| Fish | H5b | gap independent of danger | gap smaller for dangerous | OR 0.93 (0.51–1.70) | 0.82 | H0 not rejected |
| Fish | H6 | harm irrelevant among introduced | harmful/invasive → more named | OR 1.86 (1.46–2.37) | 8e-7 | Supported |
| Fish | H7 | gap equal across language types | gap smaller in colonial languages | RD −15.0 pp (−24.7 to −5.2) | 0.003 | Supported |
| Fish | H8 | loanword share equal | introduced → more loanwords | OR 2.40 (1.75–3.29) | 1e-7 | Supported |
| Fish | H9a | size irrelevant | larger → more named | OR 3.91 per 10× length (3.60–4.24) | <1e-15 | Supported |
| Fish | H9b | habitat irrelevant | freshwater → more named | OR 1.96 (1.77–2.18) | <1e-15 | Supported |
| Fish | H9c | depth irrelevant | deep-water → less named | OR 0.43 (0.38–0.48) | <1e-15 | Supported |
| Plant | **H1** | P(name \| native) = P(name \| introduced) | native > introduced | **OR 3.93** (3.70–4.16); RD +10.3 pp (8.2–12.4) | <1e-100 | **Supported** |
| Plant | H2 | introduced = absent | introduced > absent | OR 6.19 (4.67–8.21) | <1e-30 | Supported |
| Plant | H7 | gap equal across language types | gap smaller in colonial languages | RD +0.6 pp (−3.5 to 4.8) | 0.76 | H0 not rejected |
| Plant | H8 | loanword share equal | introduced → more loanwords | OR 1.69 (1.38–2.07) | 4e-7 | Supported |
| Plant | H10a | life form irrelevant | trees > herbs | OR 3.55 (3.06–4.12) | <1e-15 | Supported |
| Plant | H10b | life form irrelevant | shrubs > herbs | OR 1.42 (1.27–1.59) | 2e-9 | Supported |

H3–H6 and H9 had no plant counterpart: there is no open, global plant dataset of introduction
dates, toxicity or use reachable here (see §8).

![forest](../results/figures/fig3_hypotheses_forest.png)

**Model per row.**
* H1 and H2 (fish): exact conditional logit stratified by species, with language fixed effects.
* H2 (plants): fixed-effects logit with species and language FE. Each species has 114 rows, so
  the incidental-parameter bias is negligible.
* H3, H6 and H8: logit with language FE and use covariates, SEs clustered by language.
* H4, H5, H9 and H10: mixed logistic regression (lme4) with random intercepts for species, family
  and language. Species traits cannot sit beside species FE.
* H7: two-way FE linear probability model.

## 5. How robust is H1?

| Check | Fish RD (pp) | Plant RD (pp) |
|---|---|---|
| Two-way FE LPM, SE clustered by language | +23.9 (19.4–28.4) | +10.3 (8.2–12.4) |
| Same, SE two-way clustered by species and language | +23.9 (18.7–29.1) | +10.3 (8.3–12.3) |
| Within-species permutation test, 2,000 perms (status-varying species) | +25.8, null 95% range −1.6 to +1.5, **p = 0.0005** (smallest attainable) | +10.8, null −0.4 to +0.4, **p = 0.0005** |
| Language-cluster bootstrap, 500 reps | 22.4–30.5 | 8.8–12.9 |
| Leave one language out (range over all drops) | 25.4 to 26.4 | 9.9 to 11.2 |
| Circularity: count only names from a reference other than the one that gives the status | +21.7 (17.4–26.0) | n/a |
| Count only names recorded inside the homeland | +23.0 (18.4–27.6) | n/a |
| Only languages with ≥200 named species | +23.4 (17.7–29.0) | +11.6 (9.0–14.1) |
| Drop "coined-list" languages (>50% of named species absent from homeland, e.g. Estonian, Danish, Mandarin, Czech) | +27.9 (23.0–32.9) | +11.1 (8.6–13.6) |
| Freshwater species only | +33.6 (28.7–38.5) | — |
| Fishes only / other aquatic animals only | +35.6 / +5.2 | — |
| Single-unit homelands only | — | +10.3 (8.0–12.5) |
| Indigenous + regional languages only | — | +7.1 (5.2–9.0) |
| Trees and shrubs / herbs only | — | +11.1 / +10.1 |
| *Exploratory:* current (post-colonial) homelands | +23.8 (19.1–28.6) | — |

Under every specification the effect stays positive, large and clear of zero. The ordering
**native > introduced > absent** also holds within species. Among fish that are native somewhere
and introduced elsewhere, the gain over "absent" is +25.5 pp in native homelands and +11.3 pp in
introduced ones.

![permutations](../results/figures/fig5_permutation_null.png)

## 6. What the secondary results mean

**Danger.** Dangerous and pest species are named more often, and so are introductions with
documented harmful effects (OR 1.9) or a listing in an invasive-species database (OR 1.5). That
fits "you name what can hurt you". But danger does not interact with nativity (H5b null, wide CI,
only ~900 dangerous species). A venomous native fish keeps roughly the same native advantage as a
harmless one.

**Commercial and food value.** Utility raises naming (commercial OR 2.1, aquaculture 1.9,
aquarium 1.6, game 1.3), but in the opposite way to H4b's prediction. In the interaction model,
commercial importance has **no** effect for introduced species (OR 1.09, CI 0.64–1.84). Its whole
effect sits on native species. The within-species check gives the same answer. Using "commercial
*in that homeland*" (FishBase's country-level importance field), the native advantage is +10.9 pp
larger where the species is locally commercial (3.7–18.0). The likely reading: native food fishes
have centuries of fishers naming them, while an introduced commercial species is usually sold
under an imported trade name. That matches H8, the loanword result. *Caveat:* FishBase fills the
country-level importance field mostly for native fisheries, so part of this asymmetry may be
measurement.

**Residence time.** Naming rises with time since introduction: OR 7.6 per ten-fold more years.
Within species, it is +14 pp per ten-fold (3.8–24.7). The era pattern is not strictly monotonic
(1900–49: 16%; 1950–74: 21%), so "older is more named" holds overall rather than decade by decade.

![residence time](../results/figures/fig4_residence_time.png)

**Loanwords.** A name counts as a loanword when, after transliteration, a token is at least 75%
similar to the genus, the binomial or an English name. Introduced species' names are loanwords
about 2–3× as often (fishes 27% vs 8%, within-species +7 pp; plants 8.5% vs 4.1%, within-species
+2.5 pp). So even when a language *does* have a word for an introduced species, that word is more
often borrowed than coined.

**Colonial languages (H7).** For fishes, English, Spanish, Portuguese, French and Dutch show a
much weaker native advantage. This is consistent with these languages naming the world's fishes
through science and trade rather than local use. It did not replicate in plants. A likely reason
is that Wikidata's convention puts the *scientific* name as the English/Spanish/Portuguese/French
label, so those languages carry almost no vernacular labels and the test has little power there.

**Salience covariates.** Large, freshwater, shallow-water fishes and trees are named more often,
as are widespread plants (OR 3.7 per ten-fold more native regions). These are the classic
ethnobiological salience predictors (Berlin 1992; Hunn 1999), and they replicate here at scale.

## 7. Threats to validity that remain

1. **Recorded name ≠ existing word.** FishBase lists only names someone has published, and
   Wikidata labels follow Wikipedia editing. Language FE absorb how thoroughly a language was
   surveyed, and the ≥200-species and coined-list sensitivities change little. Residual bias
   would arise only if surveyors recorded native species' names *selectively within the same
   language*. That is plausible for regional fish checklists. The circularity check (dropping
   names that share a reference with the status record) reduces the fish effect only from 23.9 to
   21.7 pp.
2. **Homeland coarseness.** Malayalam, Tamil, Telugu and others are all mapped to "India" (fish)
   or "peninsular India" (plants). This misclassifies many species that are absent from Kerala as
   native for Malayalam. The error biases toward the null, so the true effect is probably
   *larger*.
3. **Association, not experiment.** Species FE remove fixed species traits, not traits that vary
   by place (e.g. a species being abundant in one homeland and rare in another). Abundance is a
   plausible mechanism, not a confound to remove.
4. **Non-independence.** Neighbouring languages share loanwords and source references. SEs are
   clustered by language, and the permutation and bootstrap inference does not rely on model SEs.
   Phylogenetic structure enters through species/family random effects in the GLMMs. No explicit
   phylogeny was fitted.
5. **Wikidata label conventions** (plants) differ by language. This is handled by language FE and
   sensitivities. A cleaner plant name source would be Wikidata property P1843 (taxon common
   name) from a full dump, which was not reachable here.

## 8. Deviations from the pre-registration

* **Conditional logit.** `statsmodels` and R `survival::clogit` were too slow with ~160 language
  dummies. I implemented the exact conditional likelihood with a forward–backward
  elementary-symmetric-polynomial recursion (`src/stats_utils.py`), checked to match
  `statsmodels.ConditionalLogit` to 6 decimals. Languages whose outcome is constant within the
  sample are dropped, because their dummies diverge.
* **Plant H2** uses an unconditional FE logit (T = 114 rows per species) rather than a conditional
  logit, for speed.
* The **plant GLMM** (H10) was fitted on a seeded random 30% sample of species (69k species, 258k
  rows). Both GLMMs use `nAGQ = 0`.
* **"Current homelands"** sensitivity was run as an exploratory check (E2), not inside the main
  robustness table.
* **Plant robustness** R1/R2 (references, country of record) do not exist for Wikidata. I added R8–R11
  instead (single-unit homelands, indigenous/regional languages, trees and shrubs, herbs).
* **Data clean-up decided before modelling:** FishBase's duplicate language "Farsi" was merged
  into "Persian". Tamil's homeland excludes Singapore (19th-century migration). Cantonese's
  homeland includes the "China" unit (Guangdong). English is excluded from the loanword test,
  because English names are the comparison set.
* 2,121 SpecCodes in the FishBase/SeaLifeBase country tables have no species-table entry. They
  enter the FE models but drop out of the GLMMs (missing traits).
* **Found after data contact:** English, Spanish, Portuguese, French and Italian Wikidata labels
  are mostly scientific names by convention (§6, H7). Nothing was re-specified because of it.

## 9. What would make this stronger

* **State level, as originally asked.** Indian state checklists (BSI floras, ZSI/NBFGR fish lists)
  against state-language dictionaries. India's linguistic states (1956) give a clean
  language↔territory map.
* **Wikidata P1843** (taxon common name with language) from a full dump, replacing labels.
* **Plant uses and toxicity** (Kew's World Checklist of Useful Plant Species; poisonous-plant
  databases) to test H4/H5 in plants, and **plant introduction dates** (archaeophyte/neophyte
  status; Seebens et al. first-records database) to test H3 in plants.
* **Ethnobiological dictionaries** for a few well-documented languages, which would separate
  "never had a word" from "word not recorded".

## Reproduce

See `README.md`. Every input is public: FishBase/SeaLifeBase via the rOpenSci Hugging Face
mirror, WCVP via `rWCVPdata`, and Wikidata labels via the `rayliuca/WikidataLabels` dump.
