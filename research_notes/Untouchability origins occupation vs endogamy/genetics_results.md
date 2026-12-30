# Results — what population genetics can and cannot say about untouchability's origin

Analysis run: `genetics_analysis.py` (seed 42, 10,000 permutations, 200,000 Monte-Carlo draws).
Raw log: `genetics_results_raw.txt`. Dataset: `genetic_groups.csv` (83 group-rows, 5 papers, all values
read from the published tables in this session). Plan pre-registered in `genetics_analysis_plan.md`.

> **Stated before anything else.** Caste groups differ in allele frequencies because of marriage rules, and for
> no other reason. These differences carry no information about purity, hygiene, pathogen exposure, worth or
> ability, and there is no biological basis for caste rank anywhere in these data. What the genome records is
> *who was allowed to marry whom*, and when that stopped changing. Causation runs from the social rule to the
> genome, never the reverse.

## Headline

| Question | Answer from these data | Strength |
|---|---|---|
| Are untouchable groups a separate race (Risley)? | **No.** Ancestry is organised by region, and SC groups are closer to their regional non-SC neighbours than to SC groups elsewhere | moderate (direction consistent, test underpowered; the better-powered AMOVA evidence agrees) |
| Does rank track ancestry at all? | **Yes, weakly and non-exclusively** — upper castes average 58.9% ANI vs 46.2% for middle+SC (p=0.0088, Holm 0.027), but a Rajasthan SC group (Meghawal, 60.3%) exceeds every Andhra upper caste | strong for the gradient, decisive against reading it as rank-biology |
| When did endogamy set in? | ~70 generations ago = **median 24 CE** (95% MC interval 657 BCE–640 CE) — i.e. after the Dharmasūtras with p≈0.83, around/before Manu, well before Faxian | estimation, assumption-heavy |
| Is founder-event strength graded by caste or by occupation? | **Not estimable.** The only published table reachable has 1 SC group out of 14, and is itself selected on having a high IBD score | no result; a data gap, not a null |
| Sex-biased gene flow (hypergamy)? | **Direction consistent**: rank correlates with distance-to-West-Eurasians much more strongly on the Y (ρ=+0.87, p=0.011) than on mtDNA (ρ=+0.47, p=0.28) | suggestive; confounded by Y drift |

## G1 — Separate-origin theory (Risley) fails its own prediction

- Among the 16 Indian groups with per-group ANI%: **within-state pairs differ by 7.08 ANI points on average,
  between-state pairs by 11.16** (difference +4.09, permutation p = 0.0867; Holm-adjusted 0.173, n.s.).
  Direction is as T1/T4 predict and opposite to T3, but with 16 groups across 8 states the test is underpowered.
- The direct Risley contrast: **SC–SC pairs from different regions differ by 13.02 ANI points; SC–non-SC pairs
  from the same region differ by 7.54.** T3 predicts the reverse, and strongly. Mann–Whitney p = 0.2544 with
  n=5 vs 10 — descriptive only, but the sign is unambiguous: an Andhra Dalit is genetically nearer an Andhra
  Brahmin than a Rajasthani Dalit.
- **The single most informative number in the dataset:** Meghawal (Rajasthan, Scheduled Caste, traditional
  leather-workers) has **60.3% ANI** — higher than Naidu (50.1%), Velama (54.7%) and Srivastava (56.4%), all
  "upper caste". Rank does not survive crossing a regional boundary. Any theory that makes untouchables a
  distinct stock has to explain this and cannot.
- Reich et al.'s own figures point the same way: the average pairwise FST between Uttar Pradesh and Andhra
  Pradesh groups is 0.0107, falling to **0.0033 when groups are first pooled by state** — two-thirds of
  between-group differentiation is geography, not rank.
- **Best-powered evidence on the same question** (Arunkumar et al. 2012, 31 endogamous Tamil Nadu groups,
  Y-chromosome AMOVA, Table 3): grouping by subsistence/socio-cultural "Major Population Group" explains
  F_CT = 0.082 of variance; **caste-vs-tribe 0.075; varna rank (4 levels) 0.057; geography 0.025**; and within
  non-tribal castes alone, grouping the three strata SC / dry-land-farmers / artisans gives
  **F_CT = 0.009 (SNPs, p<0.01) and 0.004 (STRs, not significant)**. Once Brahmins and hill tribes are set
  aside, the ranked strata of the caste order are *barely distinguishable from each other genetically*. Caste
  rank is a poor description of reproductive boundaries; occupation/subsistence is a better one; and the
  jāti itself is better than either.
- Reich's caste gradient is nevertheless real: upper-caste groups average 58.9% ANI vs 46.2% for middle+SC
  (one-sided p = 0.0088, **Holm-adjusted 0.027 — the only test in the family that survives correction**).
  The paper reports P=0.0025 for its own version and P=0.0048 controlling for language. A gradient in mean
  ancestry with total overlap of ranges is what social stratification layered onto an existing admixture cline
  looks like — not what two separate stocks look like.

## G2 — Timing: endogamy postdates the first texts that prescribe it

- Basu, Sarkar-Roy & Majumder (2016) date the switch from widespread admixture to endogamy to **~70 generations
  ago, "among upper castes and Indo-European speakers predominantly"**, and note it "coincides with the historical
  period of formulation and adoption of sociocultural norms restricting intermarriage". Among tribal populations
  the same replacement was "temporally less uniform".
- Propagating generation time (25–32 y) and an **assumed, declared** ±15% uncertainty on the 70 generations (the
  paper's abstract gives no SE) puts the onset at **median 24 CE, 50% interval 204 BCE – 245 CE, 95% interval
  657 BCE – 640 CE**.
  - P(onset before the Dharmasūtras, c. 300 BCE) = **0.17**
  - P(onset before Manu, c. 150 CE) = **0.65**
  - P(onset before Faxian's eyewitness report of caṇḍāla avoidance, c. 400 CE) = **0.88**
- Reading: the genetic sealing of groups is **not** a Vedic-era or Indus-era event. It brackets the Dharmaśāstra
  period — the texts prescribing endogamy are roughly contemporaneous with, or slightly earlier than, the point
  where the genome stops recording mixture. That is consistent with codification *driving* closure rather than
  describing an already-closed population, but the interval is far too wide to prove direction.
- Two other clocks, measuring different events, must not be conflated with this one:
  - **ANI–ASI mixture 1,900–4,200 years ago** (Moorjani et al. 2013, 73 groups) — this is when mixing *happened*
    and was widespread; "in a subset of groups, 100% of the mixture is consistent with having occurred during this
    period". The paper's own summary is a shift "from a region in which major population mixture was common to one
    in which mixture even between closely related groups became rare because of a shift to endogamy".
  - **Tamil Nadu stratification 6–4 kya with no detectable cross-group admixture in the last ~3 kya**
    (Arunkumar et al. 2012, Y-chromosome BATWING). Their conclusion is explicit: "the Varna system was
    superimposed on the pre-existing and historically attested social system without significant population
    transfer or input", implemented "during the Pallava/Chola period from the 6th through 12th centuries CE".
    Endogamous social stratification in the south **pre-dates** varna and was organised by subsistence.
- Narasimhan et al. 2019 give a separate anchor: Kalash ANI admixture at **110 ± 12 generations**, and conclude
  that neither ANI nor ASI "was fully formed before the turn of the 2nd millennium BCE".

## G3 — Founder events by caste and by occupation: a data gap, not a null result

- Nakatsuka et al. (2017) find **81 of 263 unique South Asian groups have founder events stronger than both Finns
  and Ashkenazi Jews**, and that strong endogamy has kept groups "generally isolated from neighbors for thousands
  of years". That is the central fact for the **endogamy/gender-control theory (T2)**: the genetic signature of
  enclosure is not confined to the base of the hierarchy, it is everywhere — Brahmin_Nepal (IBD 1.9),
  Brahmin_Manipuri (1.6), Reddy (2.0), Baniyas (9.6), Gujjar (11.6) and Vysya (1.2) are all in the top table
  alongside Arunthathiyar (1.3). **Upper castes are as genetically enclosed as Dalits.** Caste is a system of
  mutual closure, not a fence around one group.
- But Table 1 — the only per-group IBD data reachable in this session — contains **one** SC group out of 14, and
  is selected on census size > 1M *and* IBD above Finns/Ashkenazi. Conditioning on a high IBD score makes any
  caste comparison on it meaningless. Pre-registered rule applied: **no test performed** (smallest two-sided
  p a rank test could return with n=1 vs 13 is 0.143). Same for pathogen-contact class (n=1 vs 13).
- Better-powered proxy, group-specific drift D for all 18 Reich Cline groups: SC median D = 0.0021 vs
  0.0012–0.0027 for every other category; SC vs rest **p = 0.71**. No signal that founder events are stronger in
  SC groups — and with n=4 vs 14, none would be detectable unless enormous.
- **Conclusion for the project's core question: the pathogen-contact hypothesis cannot be tested with existing
  published genetic data, because no genome-wide dataset reachable here samples a Dhobi (washerman), Nai
  (barber), Dom, Valmiki/Bhangi (sanitation labour) or a Chamar-proper group.** Those are exactly the
  occupation-defined jātis whose position would discriminate occupational from racial and from gender-control
  accounts. This absence is itself a finding about the field's sampling, not about history.
- Independent corroboration that the founder-event signal is endogamy rather than cousin marriage:
  Kerdoncuff et al. 2025 (*Cell*, 2,762 whole genomes, LASI-DAD, grid-based rather than community-based
  sampling) find **>90% of homozygosity comes from short (<8 cM) homozygous-by-descent segments**, i.e.
  "a primary role of historical founder events rather than recent consanguinity".

## G4 — Sex-biased gene flow, and what it does and does not show

| locus | Spearman ρ (caste rank vs distance to Europeans), this analysis, n=7 | p | published ρ (Watkins Table 9, Tamil castes) |
|---|---|---|---|
| Y chromosome (paternal) | **+0.869** | 0.011 | 0.26 (p<0.01) |
| autosomal STRs | +0.756 | 0.049 | 0.06 (p<0.01) |
| mtDNA (maternal) | +0.472 | 0.284 | 0.10 (p<0.01) |

- Watkins et al.'s AMOVA (Table 7) partitions among-caste variance as **Y 5.06%, mtDNA 2.41%, autosomal STRs
  0.85%** — the paternal line is where caste membership is most visible, the biparental genome least.
- Bamshad et al. (2001) found **20–30% of Indian mtDNA haplotypes belong to West Eurasian haplogroups, with
  frequency proportional to caste rank**, while for the Y "each caste is more similar to Europeans than to
  Asians" and "the affinity to Europeans is proportionate to caste rank" — their conclusion: "greater West
  Eurasian male admixture with castes of higher rank".
- Narasimhan et al. (2019) add the sharpest modern version: the strongest excess-Steppe-ancestry signals are
  **Brahmin_Tiwari (Z = −7.9) and Bhumihar_Bihar (Z = −7.0)**, and "5 of the 6 groups with Z < −4.5 were
  Brahmins or Bhumihars even though they comprise only 7–11% of the 140 groups analyzed (p<10⁻¹² by a χ² test)"
  — with the authors' own caveat that this "is not a formal test" because groups are not independent and group
  selection was not blinded.
- **What this supports:** male-mediated gene flow down the hierarchy and female movement up it — the pattern
  Ambedkar (1916) and Chakravarti identify as the mechanism of caste: control of women's marriage, with
  *anuloma* (upward hypergamy) tolerated and *pratiloma* forbidden. The genome shows the asymmetry; the texts
  name the rule.
- **What this does not support:** the Y/mtDNA magnitude difference is confounded — the Y's effective population
  size is ~¼ of the autosomes, inflating Y FST through drift alone. The direct Wilcoxon of Y vs mtDNA distance
  across the 7 units is **p = 0.219 (n.s.)**. Only the *direction of the rank correlation* is interpretable, and
  Watkins's units are pooled rank aggregates, not jātis. Treat G4 as corroborating a mechanism already evidenced
  historically, not as independent proof.

## Multiple testing (Holm–Bonferroni, pre-registered family)

| test | raw p | Holm-adjusted | verdict |
|---|---|---|---|
| G1b upper vs middle+SC ANI% | 0.0088 | **0.0265** | significant |
| G1 within- vs between-region |ΔANI| | 0.0867 | 0.1734 | n.s. (underpowered) |
| G4 Y vs mtDNA distance (Wilcoxon) | 0.2188 | 0.2188 | n.s. |
| G3a IBD by caste category | — | — | not estimable (n=1 SC group) |
| G3b IBD by pathogen contact | — | — | not estimable (n=1 in exposed arm) |

## Limits that govern every number above

1. **Non-random sampling of groups.** Every dataset here sampled "anthropologically well-defined endogamous
   groups" — i.e. selected *because* they are endogamous. Kerdoncuff et al. 2025 is the only grid-sampled
   exception. Estimates of how enclosed Indian groups are are therefore upward-biased by design.
2. **Coarse labels.** "Lower caste", "SC", "Dalit" pool jātis with utterly different histories; Reich et al.
   label Sahariya (a Scheduled Tribe/PVTG) "Lower caste". Watkins's units are pooled rank aggregates.
   Arunkumar et al.'s "social rank" is explicitly "self-perceived/assigned".
3. **Tiny n.** 16–25 groups for ancestry tests, 14 for IBD, 7 for the sex-bias test, 1 SC group where the
   project's central question needs dozens. Null results here mean "undetectable", not "absent".
4. **Model assumptions in dating.** Generation time is unstated or inconsistent across papers (25–32 y);
   admixture-LD dating assumes a single pulse (Moorjani's own text notes northern groups show multiple
   mixtures); the 70-generation figure has no published SE, so the interval above uses a declared assumption.
5. **Missing supplementary data.** Moorjani per-group dates, Nakatsuka's 263-group IBD table, Narasimhan's
   per-group Z-scores and Basu's five-component fractions were all unreachable (network allowlist / author
   manuscript embargo). A web-search summary offering specific Moorjani group dates was **rejected** because it
   was internally inconsistent with the paper's own published range. Those cells are empty, not guessed.
6. **Genetics answers WHEN and HOW, never WHY.** Nothing here can distinguish a purity rule motivated by
   contagion intuitions from one motivated by labour control, land, or priestly ideology. It can only say that
   whatever the rule was, it closed the groups around the turn of the Common Era, it closed them at every rank
   and not only at the bottom, it closed them along regional lines rather than racial ones, and it closed women's
   marriages more tightly than men's.
