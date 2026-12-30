# Population genetics and competing theories of untouchability's origin

**Framing that governs every finding below.** Allele-frequency differences between caste groups record marriage
rules and nothing else. They carry no information about ritual purity, hygiene, pathogen load, moral worth or
ability, and nothing in this file provides any biological basis for caste rank. Causation runs from the social
rule to the genome: endogamy was imposed, and the genome recorded it. Genetics can say **when** gene flow between
groups stopped and **how** groups are related. It cannot say **why** the rule was made.

**Deliverables produced** (all in
`/home/user/BioinfoPrep/research_notes/Untouchability origins occupation vs endogamy/`):
`genetic_groups.csv` (83 group-rows, 5 papers, every value read from a published table this session),
`genetics_analysis_plan.md` (pre-registered before any test was run), `genetics_analysis.py`,
`genetics_results.md`, `genetics_results_raw.txt`, three figures (`fig_g1_ani_by_caste.png`,
`fig_g2_timing.png`, `fig_g4_sexbias.png`), and `genetics_raw/` holding verbatim table dumps used as provenance.

## Q1 — Compiling per-group genetic statistics with caste and occupation annotations

### Takeaway
A usable group-level dataset exists (83 rows: 25 Reich groups with ANI%/FST/drift, 14 Nakatsuka groups with IBD
founder scores, 31 Tamil Nadu jātis with occupations, 7 rank-aggregates with Y/mtDNA distances, 4 resequenced
groups), but the fields that would most directly test the project's sanitation hypothesis are structurally absent:
no reachable genome-wide dataset samples a washerman, barber, Dom, Valmiki/Bhangi or Chamar-proper group.

### Cited Findings
- Reich et al. 2009 Table 1 gives, for 25 groups from 13 states, language family, "traditional caste or social
  designation", state, census size and minimum FST (raw and inbreeding-corrected); Table 2 gives ANI% ± SE,
  group-specific drift D and Wright's F for 18 "Indian Cline" groups — e.g. Mala 38.8% ANI, Madiga 40.6%,
  Satnami 43.0%, Kamsali 44.5%, Vysya 46.2%, Lodi 49.9%, Naidu 50.1%, Velama 54.7%, Srivastava 56.4%,
  Meghawal 60.3%, Vaish 62.6%, Kashmiri Pandit 70.6%, Sindhi 73.7%, Pathan 76.9% — [Reich et al. 2009, PMC2842210](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)
- Nakatsuka et al. 2017 Table 1 gives IBD score (as a multiple of the Finnish score), IBD/FST/drift ranks and
  census size for the 14 groups with census > 1M and founder events stronger than both Finns and Ashkenazi Jews:
  Gujjar 11.6, Baniyas 9.6, Pattapu_Kapu 9.5, Vadde 9.2, Yadav 4.4, Kshatriya_Aqnikula 2.4, Naga 2.3, Kumhar 2.3,
  Reddy 2.0, Brahmin_Nepal 1.9, Kallar 1.7, Brahmin_Manipuri 1.6, Arunthathiyar 1.3, Vysya 1.2 — [Nakatsuka et al. 2017, PMC5675555](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675555/)
- Arunkumar et al. 2012 Table 1 lists 31 endogamous Tamil Nadu groups with native language, self-assigned social
  rank, **mode of subsistence** (foragers, honey gatherers, agricultural labourers, coastal fishermen, dry-land
  farmers, toddy tappers, weavers, priests), district, coordinates, sample size and census — the only
  occupation-annotated genetic sample found — [Arunkumar et al. 2012, PMC3508930](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508930/)
- Watkins et al. 2008 Table 6 gives Slatkin linearized FST to Europeans for Y and mtDNA plus DSW distance over 45
  autosomal STRs for 7 caste-rank aggregates in Tamil Nadu and Andhra Pradesh — [Watkins et al. 2008, PMC2621241](https://pmc.ncbi.nlm.nih.gov/articles/PMC2621241/)
- Xing et al. 2010 Table 1 gives nucleotide diversity (θ, π, Tajima's D) for Brahmin, Irula, pooled Mala/Madiga
  and Yadava samples — [Xing et al. 2010, PMC3156952](https://pmc.ncbi.nlm.nih.gov/articles/PMC3156952/)
- Nakatsuka et al. state South Asia contains "over 4,600 anthropologically well-defined groups many of which are
  endogamous communities with significant barriers to gene flow due to cultural practices that restrict marriage
  between groups" — [Nakatsuka et al. 2017, PMC5675555](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675555/)
- Reich et al.: "We designate groups by their anthropological name as well as their geographic location, since it
  has been shown that both are required to specify an effectively endogamous group in India" — [Reich et al. 2009, PMC2842210](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)

### Inferences
- Occupational pathogen-contact class (2 = faeces/corpses/carcasses/hides; 1 = laundering/barbering/butchery/
  fishing; 0 = none) could be coded for only a handful of rows (Madiga, Meghawal, Satnami, Arunthathiyar, Parayar
  = 2; Mala, Paravar, Mukkuvar, Valayar, Kota = 1), and the class-2 cell is dominated by *leather-working*
  jātis, not sanitation jātis. The dataset can speak to leather/carcass contact, barely, and to faecal contact,
  not at all.
- Papers that label groups only "Upper/Middle/Lower caste" (Reich) or "Upper/Middle/Lower" aggregates (Watkins,
  Bamshad) cannot distinguish occupational from ritual rank, which is the distinction the project needs.

### Gaps
- Moorjani et al. 2013 per-group admixture dates (Table 1), Nakatsuka's full 263-group IBD table (Supp. Table 5),
  Narasimhan et al. 2019 per-group steppe Z-scores (Table S5) and Basu et al. 2016 per-group five-component
  ancestry fractions could not be downloaded: PMC serves metadata only for the embargoed author manuscripts, and
  nature.com redirects to `idp.nature.com`, cell.com, core.ac.uk and europepmc.org are outside this session's
  network allowlist. Those cells are **empty, not estimated**. A web-search summary offering specific Moorjani
  per-group generation counts was rejected because it was internally inconsistent with the paper's own published
  range.
- Indian Genome Variation Consortium 2008, Metspalu 2011 and Sengupta 2006 are cited here from abstracts only; no
  per-group table from them was retrievable, so none of their values entered the CSV.
- No genome-wide data found for Dhobi, Nai, Dom, Valmiki/Bhangi or Chamar-proper. Dalit groups in the retrievable
  datasets are Mala, Madiga, Satnami, Meghawal, Arunthathiyar, Parayar, Pallar, Paravar, Mukkuvar, Valayar.

## Q2 — Separate racial origin (Risley) vs occupational subdivision vs tribal absorption

### Takeaway
The separate-origin theory fails its own prediction: Dalit groups are genetically closer to non-Dalit groups of
their own region than to Dalit groups elsewhere, and the best-powered variance partition shows that once Brahmins
and hill tribes are set aside, the ranked caste strata are barely distinguishable from each other.

### Cited Findings
- My permutation test on published ANI% (16 Indian groups, 8 states): within-state pairs differ by 7.08 ANI
  points, between-state pairs by 11.16 (difference +4.09, permutation p = 0.0867, Holm-adjusted 0.173);
  SC–SC pairs across regions differ by 13.02 points vs 7.54 for SC–non-SC pairs within a region (Mann–Whitney
  p = 0.2544, n = 5 vs 10) — `genetics_results_raw.txt`, values from [Reich et al. 2009 Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)
- Meghawal — a Rajasthani Scheduled Caste of traditional leather-workers — has **60.3% ANI ancestry, higher than
  Naidu (50.1%), Velama (54.7%) and Srivastava (56.4%)**, all classified upper caste — [Reich et al. 2009 Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)
- "Similarly, pairs of Uttar Pradesh and Andhra Pradesh groups in our data (excluding the outlying Chenchu) have
  an average FST of 0.0107, but their differentiation decreases to 0.0033 when we first pool by state" — [Reich et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)
- Arunkumar et al. 2012 AMOVA on 31 Tamil Nadu groups (Table 3): among-group variance F_CT = 0.082 for
  subsistence-based "Major Population Groups", 0.075 caste-vs-tribe, 0.057 for 4-level varna rank, 0.025 for
  geography; within non-tribal castes only, grouping SC / dry-land-farmers / artisans gives **F_CT = 0.009
  (SNPs, p<0.01) and 0.004 (STRs, not significant)** — [Arunkumar et al. 2012, PMC3508930](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508930/)
- Their conclusion: "the genetic structure of Tamil Nadu populations is best correlated with subsistence
  practices"; and "all of them are just subtle variations around the same theme: economic or mode of
  subsistence" — [Arunkumar et al. 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508930/)
- Autochthonous Y lineages are 87.7 ± 1.37% among tribal and 78.1 ± 1.24% among non-tribal Tamil Nadu populations
  (Fisher p<0.0001) — a difference of degree, not of stock — [Arunkumar et al. 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508930/)
- A real but overlapping rank gradient does exist: "We also find significantly more ANI ancestry in traditionally
  upper than lower or middle caste groups (P=0.0025)… and find that traditional caste level is significantly
  correlated to ANI ancestry even after controlling for language (P=0.0048)" — [Reich et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/).
  My recomputation on their Table 2: upper 58.9% vs middle+SC 46.2%, one-sided p = 0.0088, **Holm-adjusted
  0.0265 — the only test in my pre-registered family that survives correction**.
- Metspalu et al. found two major Indian ancestry components, the South Asian one accounting for "more than 50% of
  the ancestry in Indian populations", with both components "older than the purported Indo-Aryan invasion
  3,500 YBP" — [Metspalu et al. 2011, PMID 22152676](https://pubmed.ncbi.nlm.nih.gov/22152676/)
- Sengupta et al. found "the influence of Central Asia on the pre-existing gene pool was minor" and that
  "pre-Holocene and Holocene-era — not Indo-European — expansions have shaped the distinctive South Asian
  Y-chromosome landscape" — [Sengupta et al. 2006, PMID 16400607](https://pubmed.ncbi.nlm.nih.gov/16400607/)
- Reich et al. explicitly reject the colonial-race reading while acknowledging the invention-of-caste debate:
  "Some historians have argued that 'caste' in modern India is an 'invention' of colonialism… However, our results
  suggest that many current distinctions among groups are ancient and that strong endogamy must have shaped
  marriage patterns in India for thousands of years" — [Reich et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)

### Inferences
- Risley's racial theory of caste (nasal index, conquered aboriginals) is incompatible with a dataset in which a
  Rajasthani Dalit group carries more ANI ancestry than three southern upper castes. The ancestry gradient that
  does correlate with rank is a *cline* — all 18 Cline groups fall between 39% and 77% ANI with complete overlap
  between categories — not a boundary.
- Untouchability as *occupational subdivision of a shared regional population* (T1) and as *absorption of
  marginal/tribal groups at the base* (T4) both fit these data and cannot be separated by group-level summary
  statistics. The AMOVA result (subsistence beats rank; SC/farmer/artisan strata nearly indistinguishable) tilts
  toward T1 for the south specifically.
- The gradient's most economical reading: a pre-existing ANI–ASI admixture cline was later stratified socially,
  with groups holding more ANI ancestry disproportionately ending up ranked higher — ranking imposed on an
  existing genetic landscape, not a landscape created by ranking.

### Gaps
- Without the pairwise FST matrices and PCA coordinates (supplementary tables, unreachable), the strongest version
  of the within- vs between-region test cannot be run; the ANI-difference proxy has 16 groups and no power.
- No study found that samples several untouchable jātis **and** their immediate non-untouchable neighbours in the
  same villages — the design that would settle T1 vs T4.

## Q3 — Timing: when did endogamy set in, relative to textual codification?

### Takeaway
Genetic endogamy onset dates to roughly the turn of the Common Era (median 24 CE on my uncertainty propagation),
which is after the Dharmasūtras with probability ≈0.83 and before Faxian's eyewitness report with probability
≈0.88 — bracketing, not preceding, the textual codification of untouchability.

### Cited Findings
- "This practice was rapidly replaced by endogamy about 70 generations ago, among upper castes and Indo-European
  speakers predominantly. This estimated time coincides with the historical period of formulation and adoption of
  sociocultural norms restricting intermarriage in large social strata. A similar replacement observed among
  tribal populations was temporally less uniform" — [Basu, Sarkar-Roy & Majumder 2016, PMID 26811443](https://pubmed.ncbi.nlm.nih.gov/26811443/)
- My Monte-Carlo propagation of that figure (generation time ~ U[25,32] years; ±15% **assumed** uncertainty on 70
  generations since the paper publishes no SE): median **24 CE**, 50% interval 204 BCE–245 CE, 95% interval
  657 BCE–640 CE; P(before Dharmasūtras c. 300 BCE) = 0.17, P(before Manu c. 150 CE) = 0.65, P(before Faxian
  c. 400 CE) = 0.88 — `genetics_results_raw.txt`, `fig_g2_timing.png`
- "We report genome-wide data from 73 groups from the Indian subcontinent and analyze linkage disequilibrium to
  estimate ANI-ASI mixture dates ranging from about 1,900 to 4,200 years ago. In a subset of groups, 100% of the
  mixture is consistent with having occurred during this period. These results show that India experienced a
  demographic transformation several thousand years ago, from a region in which major population mixture was
  common to one in which mixture even between closely related groups became rare because of a shift to endogamy"
  — [Moorjani et al. 2013, PMID 23932107](https://pubmed.ncbi.nlm.nih.gov/23932107/)
- "Strong endogamy must have applied since then (average gene flow less than 1 in 30 per generation) to prevent
  the genetic signatures of founder events from being erased by gene flow" — [Reich et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)
- "Using BATWING analysis, we estimate that social stratification for both tribal and non-tribal MPGs began
  between 6 Kya and 4 Kya, and detectable admixture between them has not occurred over the past 3 Kya"; and "it is
  therefore most likely that the Varna system was superimposed on the pre-existing and historically attested
  social system without significant population transfer or input, implementing a new social hierarchy and order
  during the Pallava/Chola period from the 6th through 12th centuries CE" — [Arunkumar et al. 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508930/)
- Sangam-period literature (300 BCE–300 CE) "describes a heterogeneous society that predates incorporation of
  already established populations into the Hindu Varna system" in Tamil Nadu — [Arunkumar et al. 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508930/)
- "The DATES-based estimate of admixture in the Kalash is 110 ± 12 generations, suggesting a post-IVC date of
  formation of the ANI paralleling the post-IVC date of formation of the ASI… neither of the two primary source
  populations of the Modern Indian Cline, the ANI and ASI, was fully formed before the turn of the 2nd millennium
  BCE" — [Narasimhan et al. 2019, PMC6822619](https://pmc.ncbi.nlm.nih.gov/articles/PMC6822619/)
- A 2025 whole-genome study dates East Asian–related gene flow into India to "50 generations ago or around 520 CE"
  using ALDER — [Kerdoncuff et al. 2025, Cell 188:3389, PMC12376946](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376946/)

### Inferences
- Three clocks must not be conflated: **mixture** (1,900–4,200 ya, Moorjani), **cessation of mixture / endogamy
  onset** (~70 generations, Basu), and **regional stratification by subsistence** (6–4 kya in Tamil Nadu,
  Arunkumar). The second is the one that dates caste-as-closure, and it lands around 200 BCE–250 CE.
- That window straddles the Dharmasūtra–Manusmṛti period. The data are therefore consistent with codification
  *driving* closure and inconsistent with the texts merely describing a population already sealed for millennia.
  The interval is far too wide to establish direction, and the generation-time assumption alone moves the median
  by ~500 years.
- Arunkumar's southern result is the strongest check on a single pan-Indian story: endogamous stratification in
  Tamil Nadu is older than varna and organised by subsistence, with varna superimposed centuries later. Regional
  trajectories differ; the Basu estimate is explicitly "predominantly" upper-caste and Indo-European, with tribal
  groups "temporally less uniform".

### Gaps
- No published SE for the 70-generation estimate was retrievable, so the interval above rests on a declared
  assumption, not on the paper's own uncertainty.
- Moorjani's per-group dates — which would show whether southern/Dravidian/lower-caste groups stopped mixing
  earlier or later than northern/Indo-European/upper-caste ones — were unreachable, so the caste-by-language
  timing comparison the project asked for **could not be made**.
- Nothing in any of these papers dates *untouchability* as distinct from *endogamy*. Genetics cannot see
  untouchability at all; it sees reproductive closure, which Brahmins and Dalits share.

## Q4 — Founder events, enclosure, and whether they track caste or occupation

### Takeaway
Strong founder events are pervasive across the whole hierarchy — upper castes are as genetically enclosed as
Dalits, which is the central genetic support for the endogamy/gender-control theory — but whether founder-event
strength is *graded* by caste or by occupational pathogen contact cannot be tested with the data reachable here.

### Cited Findings
- "We infer that 81 out of 263 unique groups (96 out of 327 groups if not considering the overlap of groups among
  datasets) have an IBD score greater than those of both Finns and Ashkenazi Jews… A total of 14 of these groups
  have estimated census sizes of over a million" — [Nakatsuka et al. 2017, PMC5675555](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675555/)
- The 14 high-IBD, large-census groups include Brahmin_Nepal (1.9), Brahmin_Manipuri (1.6), Reddy (2.0),
  Baniyas (9.6), Gujjar (11.6), Vysya (1.2) and Kshatriya_Aqnikula (2.4) alongside the one Dalit group,
  Arunthathiyar (1.3) — [Nakatsuka et al. 2017 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675555/)
- "Restricting to the 9 pairs of groups that were from the same state and traditional caste level, the average
  inbreeding-corrected FST was 0.0069; much higher than the analogous 0.0018 in Europe when comparing within
  regions… We propose that the high FST among Indian groups could be explained if many groups were founded by a
  few individuals, followed by limited gene flow" — [Reich et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)
- My tests: SC vs non-SC IBD comparison **not performed** (n = 1 vs 13; smallest attainable two-sided rank-test
  p = 0.143); pathogen-contact comparison **not performed** (n = 1 vs 13); better-powered proxy on Reich's
  group-specific drift D gives SC (n=4) vs rest (n=14) **p = 0.71** — `genetics_results_raw.txt`
- "A majority (>90%) of the homozygosity stems from short HBD segments (rather than long HBD segments),
  suggesting a primary role of historical founder events rather than recent consanguinity as the source of
  homozygosity" — [Kerdoncuff et al. 2025, PMC12376946](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376946/)
- That study used "a grid-based or population density-based sampling approach", "unlike previous studies that
  mainly sampled isolated endogamous communities in India", and still found extensive IBD sharing — [Kerdoncuff et al. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376946/)
- Cross-group IBD sharing "typically follow[s] geography, religious affiliation, or linguistic grouping
  (particularly Austroasiatic speakers)" — not caste rank — [Nakatsuka et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675555/)
- "Due to strong endogamy, which kept groups generally isolated from neighbors for thousands of years, some of
  this population substructure persists in South Asia" — [Narasimhan et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6822619/)

### Inferences
- The decisive point for the project's argument: **enclosure is symmetric**. If untouchability were primarily a
  sanitation quarantine, one would expect the enclosure signature to be concentrated on the groups doing
  polluting work. It is not; Baniya merchants and Kashmiri Pandits are as sealed as Arunthathiyars. Caste is
  mutual closure of all groups against each other, which is Ambedkar's 1916 reading ("caste is an enclosed
  class", enclosure maintained by control of marriage) rather than a hygiene cordon.
- Founder-event strength is a property of jāti size and founding history, and the published data give no reason
  to think it is organised by rank. The only honest statement is that the question is untested.
- Because Nakatsuka's Table 1 is conditioned on a high IBD score, any caste comparison drawn from it would be
  selection-biased; reporting it as a test would be a methodological error, which is why the pre-registered rule
  was to refuse the test.

### Gaps
- The full 263-group IBD table (Supplementary Table 5) is the single most valuable missing file; with it, G3
  becomes a properly powered test of founder-event strength by caste category and by occupation. It needs
  nature.com or a PMC supplement binary, both blocked here.
- Occupational pathogen-contact class could be assigned to only ~10 of 83 rows, and the exposed arm contains no
  sanitation-labour jāti at all.

## Q5 — Sex-biased gene flow and the endogamy/gender-control theory

### Takeaway
Caste rank correlates with genetic distance to West Eurasians far more strongly on the Y chromosome than on mtDNA,
across four independent studies — the asymmetry predicted if women moved up the hierarchy (*anuloma*) while the
reverse was forbidden, which is the mechanism Ambedkar and Chakravarti identify as caste's engine.

### Cited Findings
- "For maternally inherited mtDNA, each caste is most similar to Asians. However, 20%–30% of Indian mtDNA
  haplotypes belong to West Eurasian haplogroups, and the frequency of these haplotypes is proportional to caste
  rank… In contrast, for paternally inherited Y-chromosome variation each caste is more similar to Europeans than
  to Asians. Moreover, the affinity to Europeans is proportionate to caste rank… These findings are consistent
  with greater West Eurasian male admixture with castes of higher rank" — [Bamshad et al. 2001, PMID 11381027](https://pubmed.ncbi.nlm.nih.gov/11381027/)
- Watkins et al. Table 9, Spearman correlation of genetic distance with caste rank (Tamil-speaking castes):
  **Y = 0.26, mtDNA = 0.10, 45 autosomal STRs = 0.06** (all p<0.01); Table 7 AMOVA among-caste variance:
  **Y 5.06%, mtDNA 2.41%, autosomal STRs 0.85%** — [Watkins et al. 2008, PMC2621241](https://pmc.ncbi.nlm.nih.gov/articles/PMC2621241/)
- My recomputation on their Table 6 (7 rank aggregates): Spearman(rank, distance to Europeans) = **+0.869
  (p = 0.011) on the Y**, +0.756 (p = 0.049) autosomal, **+0.472 (p = 0.284) on mtDNA**; Wilcoxon of Y vs mtDNA
  distance across the 7 units p = 0.219 (n.s.) — `genetics_results_raw.txt`, `fig_g4_sexbias.png`
- "The strongest two signals were in Brahmin_Tiwari (Z = −7.9) and Bhumihar_Bihar (Z = −7.0)… 5 of the 6 groups
  with Z < −4.5 were Brahmins or Bhumihars even though they comprise only 7–11% of the 140 groups analyzed
  (p<10⁻¹² by a χ² test assuming all the groups evolved independently)", with the authors' caveat "we caution
  that this is not a formal test as there is an unknown degree of shared ancestry among groups… and because our
  decisions about which groups to include in the analysis was not made in a blinded way" — [Narasimhan et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6822619/)
- "Steppe ancestry enrichment in groups that view themselves as being of traditionally priestly status is striking
  as some of these groups including Brahmins are traditional custodians of literature composed in early Sanskrit"
  — [Narasimhan et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6822619/)
- Bamshad et al.'s own caution: "the mitochondrial genome and the Y chromosome each represents only a single
  haploid locus and is more susceptible to large stochastic variation, bottlenecks, and selective sweeps" —
  [Bamshad et al. 2001](https://pubmed.ncbi.nlm.nih.gov/11381027/)

### Inferences
- The Y/mtDNA asymmetry is the genetic fingerprint of a rule that policed women's marriages more tightly than
  men's: upward female movement (hypergamy) plus male gene flow downward leaves exactly this signature.
  This supports the gender-control theory as the *mechanism* of caste closure — independent of, and stronger
  than, anything the data say about pathogen contact.
- Note the direction carefully: it is evidence that caste was maintained by controlling women, not evidence about
  why untouchability specifically was attached to particular occupations.
- The magnitude of the Y-vs-mtDNA difference is confounded: the Y's effective population size is ~¼ of the
  autosomes', inflating Y FST by drift alone, and Watkins's units are pooled rank aggregates rather than jātis.
  Only the direction of the rank correlation should be read.

### Gaps
- No study found that measures sex-biased gene flow *within* an untouchable jāti and its immediate patron castes
  — the village-level design that would test whether hypergamy operated across the untouchability line or only
  above it. Textually, *pratiloma* unions involving caṇḍālas are the ones the Dharmaśāstras treat as producing
  untouchable offspring; no genetic study addresses this directly.
- Y-chromosome studies with Dalit sampling (Arunkumar's Parayar, Pallar, Paravar) report haplogroup frequencies
  but no rank-stratified sex-bias statistic, so they cannot corroborate or refute Watkins at jāti level.
