# Hereditary 'pollution'-based outcaste groups outside the Hindu caste system, and a pre-registered cross-cultural test of pathogen stress vs caste

Companion files (same folder):
- `crosscultural_cases.csv` — 20 cases × 13 columns.
- `dplace_analysis_plan.md` — pre-registration, written before any outcome model was run.
- `dplace_analysis.py` — the analysis script.
- `dplace_analysis_dataset_sccs.csv` and `dplace_analysis_dataset_ea.csv` — extracted analysis data.
- `dplace_model_results.csv` — all 83 models.
- `dplace_results.md` — full results.
- `fig1_forest.png` to `fig5_raw_rates.png` — figures.
- `dplace_power.csv`, `dplace_moran.csv`, `dplace_family_resampling.csv` — power, spatial and resampling outputs.

**Access note (affects verification status).** In this session WebFetch reached only allowlisted hosts (pmc.ncbi.nlm.nih.gov, github, nature.com, arxiv). Wikipedia, Cambridge, JSTOR, encyclopedia.com and www.ncbi.nlm.nih.gov failed to resolve. Most qualitative facts below therefore rest on WebSearch result summaries of secondary sources, not on full-text reading. They are tagged accordingly. Only Bromham et al. 2018 and Hammond 2011 were read in full text on PMC.

## Q1. Was hereditary outcaste stigma elsewhere tied to disease or hygiene, and what happened when the disease rationale was refuted or removed?

### Takeaway
- Only one well-documented non-Indian hereditary outcaste group was explicitly rationalised as diseased: the Cagots of the Pyrenees, framed as "white lepers".
- That rationale was medically refuted repeatedly from at least 1600. Discrimination nevertheless persisted for roughly two more centuries, and socially into the 19th–20th c.
- Every other case was framed as ritual pollution or (dis)honour, not contagion. Legal abolition (Japan 1871, Korea 1894, German Empire 1731/1772) was in each case followed by persistent social discrimination.
- The contrast case of medieval lepers shows what a genuinely disease-based exclusion looks like. It was assigned by individual diagnosis and could be reversed by examination. Hereditary outcaste systems lacked exactly this exit.

### Cited Findings

**Cagots (SW France / N Spain)**
- **Labelling and descent myths**
  - Ambroise Paré (1561) described Cagots as "white lepers" with no visible signs of leprosy. Later dermatologists believe he was describing leucoderma. — [Wikipedia 'Cagot', via search summary](https://en.wikipedia.org/wiki/Cagot) (VERIFIED-secondary)
  - In Bordeaux they were called "Ladres" (a word for lepers). The Parlement of Bordeaux recorded "descendants de la race de Giezy" (Gehazi, the leprous servant of Elisha) as an insult used against them. — [Wikipedia 'Cagot'](https://en.wikipedia.org/wiki/Cagot) (VERIFIED-secondary)
- **Restrictions**
  - Separate church door, a wooden partition in church, a holy-water stoup reserved for them, and communion given on a long wooden spoon. — [JSTOR Daily](https://daily.jstor.org/the-forgotten-untouchables-of-france/); [Wikipedia](https://en.wikipedia.org/wiki/Cagot) (VERIFIED-secondary)
  - Accounts of a Cagot's hand being cut off for using the general font exist in several conflicting versions (Landes, Brittany, Quimperlé). — same sources (UNVERIFIED: specifics inconsistent)
  - Bans on marrying non-Cagots, entering taverns, using public fountains, selling food or wine, touching food in the market, working with livestock, or entering mills. — [search summary of Wikipedia/JSTOR Daily](https://en.wikipedia.org/wiki/Cagot) (VERIFIED-secondary)
  - A ban on walking barefoot appears only in a blog without a primary source. (UNVERIFIED)
  - Cagots were confined largely to woodworking and carpentry ("hewers of wood and drawers of water"). — [JSTOR Daily](https://daily.jstor.org/the-forgotten-untouchables-of-france/) (VERIFIED-secondary)
- **Medical refutation**
  - In 1600 the surgeons of the king of Navarre bled 22 young, healthy Cagots of both sexes and found their blood "just like that of other people". This is Elizabeth Gaskell's 1855 account. — [Gaskell, "An Accursed Race" (1855)](http://victorian-studies.net/EG-Accursed.html) (VERIFIED as Gaskell's account; primary record not seen)
  - A 1683 medical examination reportedly found Cagots "no different from normal citizens" and not suffering from leprosy or any other disease. — [Wikipedia mirror via search](https://en.wikipedia.org/wiki/Cagot) (UNVERIFIED: single tertiary source)
  - Even Cagots with no signs of leprosy were still considered lepers, and the leprosy link functioned as a structural justification. — [Arthinkal/Chronodigest via search](https://arthinkal.substack.com/p/the-cagots-of-france) (VERIFIED-tertiary, interpretive)
- **Papal and legal remedies**
  - An appeal to Pope Leo X in 1514 produced a bull ordering that Cagots be treated kindly. One encyclopedia entry gives 1517. Local authorities largely ignored it. — [Wikipedia via search](https://en.wikipedia.org/wiki/Cagot) (VERIFIED-secondary; date conflict 1514 vs 1517 noted; 1515 not supported)
  - The parlements of Bordeaux, Pau and Toulouse later called for tolerance. — [Arthinkal](https://arthinkal.substack.com/p/the-cagots-of-france) (VERIFIED-tertiary; exact rulings and dates not retrieved)
- **Persistence after exoneration**
  - Discrimination "persisted into the 20th century" despite laws and edicts. Other sources say intermarriage dissolved the group by the end of the 19th c. — [JSTOR Daily / Wikipedia via search](https://daily.jstor.org/the-forgotten-untouchables-of-france/) (VERIFIED-secondary; endpoint contested)

**Burakumin (Japan)**
- The Meiji Emancipation ("Liberation") Edict of 28 August 1871 abolished the eta and hinin titles and made them commoners. — [EBSCO Research Starters](https://www.ebsco.com/research-starters/political-science/burakumin/) (VERIFIED-secondary)
- New labels such as "former eta" and shin-heimin preserved the distinction, and the 1873 riots included attacks on the newly freed. — [Wikipedia 'Burakumin' via search](https://en.wikipedia.org/wiki/Burakumin) (VERIFIED-secondary)
- Background checks by prospective in-laws remained common. Osaka and four other prefectures had banned investigations into Buraku origin by 2006. — [Minority Rights Group](https://minorityrights.org/communities/burakumin-buraku-people/) (VERIFIED-secondary)
- The Dowa special measures ended in 2002. The Act on the Promotion of the Elimination of Buraku Discrimination (Act No. 109 of 2016) mandates education and a national survey; it is not a ban. — [Japanese Law Translation](https://www.japaneselawtranslation.go.jp/en/laws/view/4080/en); [MRG](https://minorityrights.org/communities/burakumin-buraku-people/) (VERIFIED)
- No disease or contagion rationale was found. The stigma is framed as kegare (pollution from death and blood). (Gap: the 1975 Buraku chimei sōkan lists were not retrieved.)

**Baekjeong (Korea)**
- Butchers, tanners and willow-workers came to be "seen as polluted and impure people who were to be avoided".
- The 1894 Gabo Reform legally abolished caste, but "legal equality did not equate to social equality". After 1896, non-baekjeong could become licensed butchers.
- Sources: [Wikipedia via search](https://en.wikipedia.org/wiki/Paekch%C5%8Fng); [Rhim 1974, Asian Studies 12(1)](https://asj.upd.edu.ph/mediabox/archive/ASJ-12-1-1974/rhim-paekchong%20untouchables%20of%20korea.pdf) (VERIFIED-secondary). The Hyongpyongsa (Equity Society) was active under Japanese rule; its 1923 founding date is UNVERIFIED here.

**German 'unehrliche Leute' (Stuart 1999)**
- Dishonourable trades included executioners, skinners, grave-diggers, shepherds, barber-surgeons, millers, linen-weavers, sow-gelders, latrine-cleaners and bailiffs. — [review of Stuart 1999, Project MUSE](https://muse.jhu.edu/article/16320/pdf) (VERIFIED-secondary)
- Honourable people could acquire dishonour by contact with executioners or their instruments; medical treatment was an exception.
- By the early 17th c. Augsburg's executioners and skinners formed a hereditary professional caste with high endogamy. — same review (VERIFIED-secondary)
- **Legal rehabilitation**
  - The 1731 Reichshandwerksordnung made the children of "dishonourable" trades guild-eligible if they left the trade. It was extended in 1732, so that grandchildren were "ehrlich".
  - Knackers (Abdecker) were either excluded or admitted only in the second generation after 30 years of "honest" work. Sources disagree on this point.
  - The 1772 Reichsschluss abolished the dishonour of executioners and knackers. After 1772 dishonour could be lifted by the ruler (Ehrhaftmachung).
  - Sources: [Brandenburgikon](https://www.brandenburgikon.net/index.php/de/sachlexikon/scharfrichter); [Margreiter, Innsbruck thesis](https://diglib.uibk.ac.at/ulbtirolhs/download/pdf/1491484); [Meyers Konversationslexikon](http://woerterbuchnetz.de/Meyers/); [Supplicium Malum](https://www.henker-folter.de/zur-information-von-a-z-der-inquisition/der-henker/soziale-stellung/) (VERIFIED-secondary; details conflict)
- **Real exposure.** In an early-20th-c. table, knackers, renderers and skinners made up about 12% of occupational anthrax cases in Germany (1910–1923) and about 1.6% in England (1910–1922); tanners and wool workers were the largest groups. — [PMC7391381, via search summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC7391381) (UNVERIFIED-in-full)
- The framing was honour, not disease, even though the knacker's exposure was real.

**Medieval lepers (diagnosis-based contrast case)**
- Parish panels of clergy and laity could return three verdicts: healthy, leper, or suspected leper. — [Christian History Institute via search](https://christianhistoryinstitute.org/magazine/article/leprosy-healthcare) (VERIFIED-tertiary)
- Demaitre's chapter "Iudicium leprosorum" argues that judicious diagnosis could spare healthy people from ostracism, and that learned physicians replaced lay examiners by the 17th c. — [MUSE review of Demaitre 2007](https://muse.jhu.edu/article/238815/pdf) (VERIFIED-secondary)
- A project collated about 600 examination certificates from 1250–1807. — [Cambridge chapter on visitatio leprosorum](https://www.cambridge.org/core/product/identifier/9789048536221%23C9/type/BOOK_PART) (VERIFIED-secondary)
- In Nördlingen (1571–1593), physicians and surgeons examined suspected lepers individually and deferred verdicts while treatment was tried; only a confirmed diagnosis led to separation. — [Hammond 2011, Soc Hist Med 24:244–259, PMC3149685](https://pmc.ncbi.nlm.nih.gov/articles/PMC3149685) (VERIFIED, full text)

### Inferences
- The Cagots are the closest natural experiment to the user's question. Medical exoneration (1600, possibly 1683) did not end the exclusion, which went on for at least another 150–200 years.
- The German case gives a second natural experiment, on law rather than medicine. Imperial rehabilitation in 1731 and 1772 did not end the stigma at once.
- Together these suggest the hygiene and disease language was a post hoc rationale attached to a hereditary status. It was not the operative rule. If it had been, a clean bill of health, like a leper's acquittal, would have restored status.
- Hereditary outcaste statuses everywhere lacked the "exit by examination" that disease-based leper exclusion had.

### Gaps
- Primary records of the 1600 Navarre examination and of any 1683 examination (examiners' names, archive) were not retrieved. Navarre Cortes legislation of 1817/1818 is also unverified.
- Stuart's own discussion of honour-restoration rituals (e.g. touching with a guild flag) could not be read.
- Not covered this run: Tibetan ragyabpa; Roma marimé (the inverted case, in which non-Roma are impure); Osu (Igbo); Yemen beyond NGO summaries; Watta.

## Q2. Pattern test: does outcaste stigma attach to occupations with real pathogen exposure more than to those without?

### Takeaway
- Stigma attaches about as often to non-pathogenic occupations (smiths, griots/bards, ritual specialists, carpenters, potters, weavers, millers) as to pathogen-exposed ones (carcass, hide, corpse, latrine and street-cleaning work).
- This weakens a pure disease-avoidance origin. It fits better a "death/blood/carcass" pollution core that was extended to whatever endogamous specialist groups a society's history produced.

### Cited Findings
- **Pathogen-exposed stigmatised occupations:**
  - Japanese eta/kawata (leather, carcasses) — [EBSCO](https://www.ebsco.com/research-starters/political-science/burakumin/)
  - Korean baekjeong butchers and tanners — [Rhim 1974](https://asj.upd.edu.ph/mediabox/archive/ASJ-12-1-1974/rhim-paekchong%20untouchables%20of%20korea.pdf)
  - German knackers and latrine-cleaners — [Stuart review](https://muse.jhu.edu/article/16320/pdf)
  - Somali Madhiban (tanners, shoemakers, hunters) — [EUAA 2023](https://euaa.europa.eu/country-guidance-somalia-2023/3112-low-status-occupational-minorities)
  - Yemeni Akhdam (street sweepers, latrine cleaners) — [openDemocracy](https://www.opendemocracy.net/en/on-colour-and-origin-case-of-akhdam-in-yemen-2/)
  - Ethiopian tanners and potters "segregated for eating carcasses" (Dawro) — [Freeman, LSE](https://researchonline.lse.ac.uk/id/eprint/67847/1/Freeman_Marginalisation%20in%20Ethiopia.pdf) (VERIFIED-secondary)
- **Non-pathogenic stigmatised occupations:**
  - Somali Tumal blacksmiths and carpenters; Yibir ritual specialists — [EUAA 2025](https://www.euaa.europa.eu/sites/default/files/publications/2025-10/2025_CG_Somalia.pdf)
  - Mande numu smiths and jeli griots (stigma linked to nyama, occult power) — [Tamari 1991 record](https://www.researchgate.net/publication/231873479)
  - Ethiopian Fuga woodworkers and potters — [Freeman](https://researchonline.lse.ac.uk/id/eprint/67847/1/Freeman_Marginalisation%20in%20Ethiopia.pdf)
  - Cagot carpenters — [JSTOR Daily](https://daily.jstor.org/the-forgotten-untouchables-of-france/)
  - German millers, linen-weavers and bailiffs — [Stuart review](https://muse.jhu.edu/article/16320/pdf)
  - (VERIFIED-secondary)
- **Ethiopia.** Freeman lists Southwest-Ethiopian marginalised minorities as "potters, tanners, smiths, weavers, woodworkers and hunters". The Manjo are disdained "mainly for their eating habits". — [Freeman](https://researchonline.lse.ac.uk/id/eprint/67847/1/Freeman_Marginalisation%20in%20Ethiopia.pdf); [Ethiopian J. Humanities](https://ejol.aau.edu.et/index.php/ejhr/article/view/7195) (VERIFIED-secondary)
- **Case-file tally.** Of the 20 rows in `crosscultural_cases.csv`, the leading pathogen-plausibility code is: High 9, Low 4, None/Low 1, None 3, Mixed 3.
- Among the hereditary groups, only the Cagots carry an explicit disease rationale; the other disease-framed row is the non-hereditary medieval-leper contrast case. The Cagots were Low-exposure woodworkers. (Computed from the case file.)
- **D-PLACE test.** Leprosy prevalence (Low's SCCS1259) does not predict despised occupational groups (OR 1.01, p = .97). — `dplace_results.md` (VERIFIED, computed)

### Inferences
- If disease avoidance were the driver, stigma should concentrate on carcass, hide, corpse and faeces work. Those occupations are over-represented, consistent with the death/blood pollution core seen in kegare and the Somali/Ethiopian "eating carcasses" accusations. But smiths and bards are equally stigmatised across West Africa and the Horn.
- The only group explicitly accused of a disease (Cagots) did woodwork, which carries no special pathogen exposure. Disease accusations therefore did not track real exposure.
- The tally is a convenience sample of famous cases, not a random sample, so it cannot be tested statistically.

### Gaps
- No systematic, coded database of stigmatised occupations with exposure ratings exists in what I could access. A proper test would need it: for example, coding every EA068 = 2 society's despised trades from Murdock's notes, which D-PLACE does not include.

## Q3. Pre-registered quantitative test: does pathogen stress predict caste stratification (D-PLACE)?

### Takeaway
- **With measured pathogen stress (SCCS, Low's 7-pathogen index), H1 is not supported.**
  - Y1 any caste: OR 1.56 per SD [1.01, 2.41]; Holm p = .087; BF01 = 2.8.
  - Y2 despised occupational groups: OR 1.55 [0.92, 2.61]; Holm p = .10; BF01 = 4.3.
  - Effects shrink to about 1.2 with a spatial lag or absolute latitude.
  - Power at the SESOI (OR 1.5) was only 0.43 and 0.32, so the result is "no robust evidence", not "proof of no effect".
- **With the climate proxy (full EA, n ≈ 1,000), there is a large raw association** (OR 3.5–4.6). It is entirely a Sahel/Sudan/Horn geography effect:
  - excluding sub-Saharan Africa: Y2 OR 1.17, BF01 ≈ 22;
  - within Murdock sub-regions: Y2 OR 1.02, BF01 = 31;
  - excluding Africa + Circum-Mediterranean: ORs 0.64 and 0.17.

### Cited Findings (all VERIFIED: computed in this project from D-PLACE dplace-data commit 9bfed2c; see `dplace_results.md`)
- **Data**
  - EA068 / SCCS272 (caste) codes: EA 940 absent / 103 despised occupational groups / 33 ethnic / 27 complex caste; SCCS 153 / 18 / 3 / 7.
  - D-PLACE attributes SCCS1253–1260 to Low (1994), *World Cultures* 8(1):24–34. These are the published codes behind Low (1990), *Am. Zool.*
  - Low's coding conflates "absent" with "not recorded".
- **Pathogen index and complexity.** The index correlates with jurisdictional hierarchy (Spearman ρ = 0.25) and with agricultural intensity (ρ = 0.32), hence the M1 adjustment.
- **Primary model M1** (+ jurisdictional hierarchy + agricultural intensity; family-clustered SEs, 79 clusters):
  - Y1: OR 1.56 [1.01, 2.41], p = .044, Holm p = .087. AME +5.0 pp per SD [0.5, 9.5]. 90% CI 1.09–2.25 (not equivalent).
  - Y2: OR 1.55 [0.92, 2.61], p = .10, Holm p = .10, BF01 = 4.27.
- **Galton controls**
  - M2 Firth with 6 regions: Y1 1.92 [0.995, 3.97], p = .052; Y2 1.83 [0.87, 4.14], p = .11.
  - M5 spatial lag + latitude: Y1 1.18 [0.72, 1.95]; Y2 1.27 [0.61, 2.63] (BF01 ≈ 12).
  - Residual Moran's I is significant in all models (e.g. SCCS Y2 k-NN I = 0.126, p = .0008), so naive p-values are anti-conservative.
- **Components (Holm across 14 tests)**
  - Only schistosomes survives: Y1 1.67, Holm p = .028; Y2 2.07, Holm p = .002. Post hoc, it does not survive dropping sub-Saharan Africa.
  - Leprosy: 1.20 and 1.01, not significant.
- **EA climate proxy**
  - The proxy is calibrated on the SCCS; 10-fold CV R² = 0.56. It is driven by |latitude| (b = −3.3) and precipitation (b = −1.0).
  - EA M1: Y1 3.47 [1.89, 6.34]; Y2 4.60 [2.11, 10.0].
  - Excluding SSA: Y1 1.79 [0.94, 3.41]; Y2 1.17 [0.44, 3.13].
  - Post hoc Murdock sub-region FE: Y2 1.02 [0.22, 4.60].
  - 68 of the 103 EA "despised occupational group" societies are in TDWG West Tropical Africa (31) or Northeast Tropical Africa (37).
  - Insular Pacific: 147 of 149 coded societies have caste absent. South America: 97 of 98.

### Inferences
- The global pathogen–caste correlation is a textbook Galton's-problem artefact. Castes of the "despised artisan" type are concentrated in one historically connected belt: Mande/Soninke/Wolof, Saharan, Ethiopian and Somali societies. That belt happens to be low-latitude and arid-to-semi-arid. Once comparisons are made within regions or the belt is removed, the association disappears.
- The weak positive SCCS estimates cannot be distinguished from latitude. A real but small pathogen effect (OR ≤ 1.5) cannot be excluded with 28 events.
- Low's codes and the caste codes share an ethnographic and colonial-era documentation bias, which could inflate even the residual association.

### Gaps
- No phylogenetically explicit model was run (e.g. a Glottolog-tree GLMM / phylogenetic logistic regression, as in Bromham et al. 2018). Clustering by family, a family lag and one-per-family resampling were used instead.
- The newer D-PLACE CLDF release (dplace-dataset-ea v3) was not compared with the 2022 snapshot.
- The Murray & Schaller (2010) historical pathogen index is country-level and was not used.

## Q4. Prior work: has parasite-stress theory analysed caste, and what do the critiques say?

### Takeaway
- I found no study by Fincher, Thornhill or colleagues that tests caste stratification. Their outcomes are collectivism, religiosity, family ties, language diversity, democracy and xenophobia.
- The strongest methodological critique (Bromham et al. 2018) reanalysed their country-level data with phylogenetic and spatial covariance. It found "no evidence to support a significant role for parasite stress as a driver of cultural difference".

### Cited Findings
- **Bromham et al. 2018 (data and methods).** Bromham, Hua, Cardillo, Schneemann & Greenhill (2018), "Parasites and politics: why cross-cultural studies must control for relatedness, proximity and covariation", *R. Soc. Open Sci.* 5:181100.
  - They reanalysed 50 nation-states.
  - Parasite measures: a WHO-based combined parasite-stress index and Fincher et al.'s historical pathogen prevalence index.
  - Eight outcomes: attractiveness, sociosexuality, traditionalism, authoritarianism, language diversity, religiosity, collectivism, democracy.
  - Methods: GLS with a Glottolog-based relatedness matrix and a Gaussian spatial covariance.
  - — [PMC6124128](https://pmc.ncbi.nlm.nih.gov/articles/PMC6124128/) (VERIFIED, full text)
- **Bromham et al. 2018 (results).**
  - Nearly all traits correlated with parasite load before correction.
  - After correcting for relatedness and proximity, then covariation, only traditionalism, religiosity and collectivism remained.
  - Bird + mammal richness predicted traditionalism better than parasite load (ΔAIC 14.5 / 12.1). Religiosity was best explained by latitude.
  - Conclusion: "We find no evidence to support a significant role for parasite stress as a driver of cultural difference." They recommend testing relatedness rather than assuming it away, and comparing competing predictors simultaneously.
  - The paper does not mention caste. — [PMC6124128](https://pmc.ncbi.nlm.nih.gov/articles/PMC6124128/) (VERIFIED)
- **Fincher & Thornhill 2012.** They argued that in-group assortative sociality (strong family ties, religiosity) is positively associated with parasite stress across nations and US states. — [PubMed 22289223](https://pubmed.ncbi.nlm.nih.gov/22289223/) (VERIFIED-bibliographic)
- **Not found.** A search for "Fincher Thornhill caste" returned no caste-specific analysis. — [search results](https://www.semanticscholar.org/paper/The-Parasite-Stress-Theory-of-Values-and-Sociality-Thornhill-Fincher/24270616b91ac4e755e4f376e4c862012457e896) (absence of evidence, not proof)
- **A later null study.** Shapouri & Rafiee (2024), "Ecological Threats and Cultural Systems: Epidemics and Natural Disasters Do Not Predict Collectivism", *Hum. Nat.* — [PMC11835910](https://pmc.ncbi.nlm.nih.gov/articles/PMC11835910) (VERIFIED-bibliographic; content not read)
- **Tamari (1991) on the origin of West African castes.**
  - Published in *J. African History* 32(2):221–250.
  - Endogamous artisan and musician groups occur among more than 15 West African peoples.
  - All West African castes derived from at most three centres (Manding, Soninke, and/or Wolof). Castes changed occupations and rank over time, and were not demographic isolates.
  - — [ResearchGate record / search summary](https://www.researchgate.net/publication/231873479_The_Development_of_Caste_Systems_in_West_Africa) (VERIFIED-secondary)
  - A 13th-c. Malinke origin is attributed to Tamari via a secondary citation (UNVERIFIED); McIntosh disputes the dating.

### Inferences
- The D-PLACE result above appears to be the first explicit, pre-registered test of pathogen stress against caste. It reproduces Bromham et al.'s general pattern: raw correlations that collapse under spatial and relatedness controls.
- Tamari's diffusion model offers a specific historical alternative that explains the geographic clustering driving the raw association.

### Gaps
- Not retrieved this run:
  - Hruschka & Henrich 2013 (PLoS One);
  - Currie & Mace 2012 (BBS commentary);
  - Cashdan 2014 (biogeography of infectious disease);
  - Murray & Schaller 2010;
  - Low 1990's own text.
- These are cited in the plan from the task brief and remain UNVERIFIED here.
