# Untouchability began with birth, not waste

**Untouchability began as a birth status. The waste and corpse work came afterwards and was assigned to people who were already excluded. Endogamy is what made the status heritable and impossible to wash off.** In the surviving Sanskrit record the Caṇḍāla is a karmic low birth (Chāndogya Upaniṣad 5.10.7) and a person whom it is a sin to touch, speak to or look at (Āpastamba 2.2.8–9). Both come centuries before any text gives him corpses and executions (Manu 10.55–56). If each text's date is drawn at random from its scholarly range, the corpse assignment comes first in about 1 draw in 10,000. Waste work is still the system's sharpest marker. In 141 colonial caste–region records, every caste whose hereditary trade handled faeces, corpses, carcasses or hides was untouchable (7 of 7; exact odds-ratio CI 4.8 to ∞; region-stratified permutation p = 0.0003, Holm 0.0006). Inside the law-books, a caste's rank tracks the contact level of its assigned work (Kendall τ = 0.47, Holm p = 0.040), not whether it was born of a "reverse" union (τ = 0.16, p = 0.46). But the marker is not the cause:

- 81% of the untouchable caste–region records had no such trade.
- Laundering and barbering were no more untouchable than clean trades (25% vs 21%).
- The same trade changed status between regions in 6 of 12 categories.
- Only 12% of Central Provinces Chamars actually tanned.
- The textual result disappears when two groups governed by a single passage of Manu are dropped.

The genetic data show marriage closure at every rank, organised by region rather than by race. It sets in around the turn of the Common Era (median 24 CE, 95% interval 657 BCE–640 CE). For your view that "waste is the main thing", the verdict is this: waste is the main symptom and the main harm you can measure today, but it is not the root. The aversion to pit latrines is real and costs infant lives. It expresses a birth rank that existed before anyone was assigned the dirty work. Ambedkar's endogamy theory wins on timing, on persistence and on the job-switch test. The narrower claim I made in chat, that the forbidden union itself makes someone untouchable, fails: the genealogies look as if they were fitted to groups whose rank and work were already fixed.

> **Evidence grades, carried over from the earlier report.**
> - **[P]**: the primary text, or a full paper or table, was read in the research session. This covers the notes' VERIFIED tag.
> - **[Q]**: seen only as quoted by a scholar, mostly P. V. Kane, who prints the Sanskrit. This covers the notes' QUOTED tag.
> - **[A]**: abstract only.
> - **[S]**: search snippet or press summary only, so the wording is approximate.
> - **[U]**: not verified; a lead only.
> - **[C]**: computed in this project, with code in the notes folder. Every [C] pipeline was re-run in a scratch copy while this report was written (see the files section).
>
> All notes-folder links below are relative to `reports/`.

## Four datasets test Nesfield's trades against Ambedkar's marriages

**The occupational theory.** Nesfield (1885), as Ambedkar quotes him, held that "function and function only… was the foundation upon which the whole system of Castes in India was built up". Ibbetson and, with qualifications, Risley gave occupation a similar founding role ([BAWS vol. 1 p. 17](https://raw.githubusercontent.com/Rationalcodes/ambedkar-archive/main/data/derived_sources/baws_volume_01/pages/page_0032.txt)) [P]. Your version, that the waste mechanism is the root and everything else follows, is the strongest form of that theory.

**Ambedkar's reply (1916).** "Endogamy is the only characteristic that is peculiar to caste", and "the superposition of endogamy on exogamy means the creation of caste" ([BAWS vol. 1 p. 9](https://raw.githubusercontent.com/Rationalcodes/ambedkar-archive/main/data/derived_sources/baws_volume_01/pages/page_0024.txt)) [P]. He said Nesfield "has mistaken the effect for the cause" ([p. 7–8](https://raw.githubusercontent.com/Rationalcodes/ambedkar-archive/main/data/derived_sources/baws_volume_01/pages/page_0023.txt)) [P]. He then asked the question Nesfield never answered: "why is it that an occupational group turned into an occupational caste?" ([p. 17](https://raw.githubusercontent.com/Rationalcodes/ambedkar-archive/main/data/derived_sources/baws_volume_01/pages/page_0032.txt)) [P].

**Why a simple correlation cannot settle it.** The same authorities ranked the groups and assigned their work. So rank and work will correlate whichever came first. Manu says outright that those "produced in consequence of a violation" shall "subsist by occupations reprehended by the twice-born" (10.46) ([Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)) [P]. Only three kinds of evidence can show the direction:

- the **order of first attestation**;
- cases where **work and birth come apart**: the same trade with a different status, members who never did the work, and people who switched jobs;
- **where marriage closure sits**: only around the "polluting" groups, or everywhere.

The predictions matrix ([theory_predictions_matrix.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/theory_predictions_matrix.csv), 71 rows: 9 theories × 7–8 dimensions, each with a verdict and a provenance tag) sets these out. The table below condenses the rows that discriminate.

| Discriminating prediction | Occupational (Nesfield, Ibbetson) | Birth / endogamy (Ambedkar 1916) | Hygiene baseline | What the data show | Dataset |
|---|---|---|---|---|---|
| Who is lowest | Hereditary handlers of faeces, corpses, hides | Closed birth groups; in texts, offspring of forbidden unions | Anyone currently exposed | Faeces/corpse/hide trades are always untouchable, but they are only 19% of untouchables. In the texts, rank tracks assigned work, not reverse parentage | Colonial; textual |
| Order of attestation | Work before status | Status before work | Epidemic before rules | Birth → contact rules → residence → work | Chronology |
| Same work, different region | Same status | Can differ | Same | 6 of 12 trades change status | Colonial |
| Graded exposure | Graded status | No gradient needed | Graded | Contact level 1 ≈ level 0 (25% vs 21%) | Colonial |
| Leaving the work | Stigma lifts | Stigma persists | Lifts on washing | 11 of 18 persisted; both "lifted" cases are non-SC | Switchers |
| Entering the work | Stigma acquired | Not acquired | Acquired while exposed | 0 of 8 acquired it | Switchers |
| Genetic closure | At occupational boundaries | At every rank | None expected | Founder events at every rank; region explains more than rank | Genetics |

## Inside the law-books, rank follows assigned work, not reverse parentage

**The dataset.** The textual dataset ([textual_mixed_castes.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_mixed_castes.csv)) codes **120 text-rows from nine law-books** into **39 normalised castes**. The texts are Gautama, Baudhāyana, Vasiṣṭha, Manu, Yājñavalkya, Viṣṇu, Nārada and the Arthaśāstra, plus Gautama's "view of some". All rows are [P], except Arthaśāstra 3.7, which is [Q] via Kane.

**Coding rules.** The plan ([textual_analysis_plan.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_analysis_plan.md)) was written before any status was coded. It fixed three mechanical rules:

- **Pathogen contact (0, 1 or 2)** is coded from the occupation phrase alone.
- **Endogamy index**: 0 for anuloma; for pratiloma, the varṇa gap between the parents.
- **Status** is coded only from markers that name the caste. Blanket statements such as "pratilomas are outside the Law" are excluded, because counting them would make the endogamy hypothesis true by definition.

The coder had already read the passages, so the plan is "rules-first, not blind", and the plan says so. The status distribution is 29 castes at level 1, 7 at level 2 and 3 at level 3 (Caṇḍāla, Śvapāka, Antyāvasāyin). 24 castes have an occupation, and 23 of those occupations come only from Manu 10.47–56 and Viṣṇu 16.8–14.

| Pre-registered test | Statistic | n | p | Holm p | 95% bootstrap CI | Power / MDE |
|---|---|---|---|---|---|---|
| P1 H_occ: Kendall τ_b(status, contact) | **τ = 0.466** (ρ = 0.494) | 24 | 0.013 (200k permutations) | **0.040** | [0.10, 0.74] | MDE τ ≈ 0.41 |
| P2 H_end: τ_b(status, endogamy index) | **τ = 0.159** (ρ = 0.175) | 20 | 0.46 | 0.46 | [−0.32, 0.61] | MDE τ ≈ 0.45 |
| P3 Fisher: lowest vs contact = 2 | 3/6 vs 0/18; Haldane OR 37 | 24 | 0.0099 | **0.040** | — | power at OR 10 ≈ 0.06 |
| P4 Fisher: lowest vs pratiloma | 2/9 vs 1/28; OR 6.1 | 37 | 0.14 | 0.28 | — | power at OR 10 ≈ 0.40 |

([textual_results.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_results.md)) [C]

**Occupation passes the Holm-corrected family; parentage does not.** But the non-significant endogamy test could only have detected τ ≳ 0.45, so a moderate endogamy effect is not excluded.

**Model comparison.** On the 9 castes where both occupation and primary parentage are known, the ordinal logit gives these Akaike weights:

| Model | Akaike weight |
|---|---|
| occupation | 0.65 |
| parentage | 0.10 |
| joint | 0.25 (separated: β_occ = 17, β_gap = −15) |

The BIC weights are similar. The Vuong test cannot tell occupation and parentage apart (z = 0.74, p = 0.46; Schwarz-corrected z = 1.69, p = 0.09). With 9 observations these numbers are illustration, not inference.

**Text-level models.** With cluster-robust standard errors by caste:

- contact β = 0.57 (SE 0.19, p = 0.002; 30 rows, 24 clusters);
- pratiloma β = 0.42 and gap β = 0.40 (both p ≈ 0.14; 89 rows);
- adding text fixed effects leaves the parentage coefficients unchanged.

A logit for "lowest" on parentage separates completely: the only lowest caste with primary parentage is the Caṇḍāla.

**The result is fragile, and the fragility is informative.** It rests on three groups, and two of them share one rule-set (Manu 10.51–56). Dropping the Caṇḍāla keeps occupation at τ = 0.41 (raw p = 0.038, Holm 0.15). Dropping Śvapāka as well gives τ = 0.33 (p = 0.12). Dropping all three leaves no lowest castes at all. Parentage has no signal once the Caṇḍāla is removed (τ = −0.07).

**Sensitivity analyses.** The pre-registered checks give these results:

| Sensitivity check | Occupation τ (Holm p) | Parentage τ (Holm p) |
|---|---|---|
| S2: secondary mixtures included | 0.47 (0.042) | — |
| S3a: medicine coded 0 | 0.49 (0.028) | — |
| S3b: medicine coded 2 | 0.42 (0.081) | — |
| S4: minimum occupation code | 0.49 (0.032) | — |
| S5: inferred occupation dropped | 0.44 (0.082) | — |
| S6: Manu only | 0.47 (0.041) | 0.17 (1.0; n = 9) |
| S7: VERIFIED rows only | 0.47 (0.040) | — |
| S8: status from the mixed-caste chapters only (added after the plan) | 0.45 (0.060) | — |
| S1: generic class markers counted as status | 0.13 (0.51) | **0.49 (0.048)** |

S8 was added after the plan because status markers outside the mixed-caste chapters had been searched more thoroughly for five groups. S1 flips the result: parentage "wins" and occupation vanishes. That is exactly the circularity the plan predicted. **Each hypothesis wins only under its own definition of status.**

**The texts' "waste" is death, not hides or excrement.** Manu has two leather castes, the Dhigvaṇa (10.49) and the Kārāvara (10.36). Both have contact level 2, and neither carries any caste-specific degradation: both sit at status 1, the neutral level. The three lowest groups are all tied to death: unclaimed corpses, executions and burial grounds ([textual_mixed_castes_by_caste.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_mixed_castes_by_caste.csv); [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)) [C/P]. Leather work, the trade most often cited for modern Chamars, did not put a group at the bottom of Manu's scheme.

**Parentage is unstable across texts; occupation is stable.** Of 14 castes attested in at least three text-rows, **11 have more than one parentage**, and on average only **70%** of rows agree with the modal one. The Pulkasa has five parentages and the Ambaṣṭha and Māgadha four each. Six castes have occupations in both Manu and Viṣṇu. **All six keep the same contact level**, and two of those six have *different* parentages in the two texts ([textual_results.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_results.md)) [C]. The texts themselves say how this happens: mixed castes "may be known by their occupations, whether they conceal or openly show themselves" (Manu 10.40), and they "may be found out by their acts" (Viṣṇu 16.17; cf. Vasiṣṭha 18.7) ([Viṣṇu 16](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/viShNuH/016.md); [Vasiṣṭha](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/04_vasistha.md)) [P]. Occupation is what was observed; the parentage was imputed to it.

**Commentators drew the birth category narrowly.** Medhātithi on Manu 10.13 says the Caṇḍāla is the *only* pratiloma whose touch requires a bath ([Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)) [Q]. Later authors used "Caṇḍāla" as a label for any forbidden birth. Veda-Vyāsa counts three kinds: the son of a Śūdra by a Brahmin woman, the son of an unmarried woman, and the child of a same-gotra union ([Kane ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)) [Q].

**What this section shows, and what it cannot show.** The law-books' theory of status is genealogical in form: every list opens with parentage, and Manu 10.12 calls the Caṇḍāla "the lowest of men" (*caṇḍālaś cādhamo nṛṇām*) in the very verse that gives his parentage. Its observable content is occupational. Because one set of authors wrote the parentage, the occupation and the status, this dataset measures the authors' theory, not history.

## Birth and touch rules precede the corpse work by centuries

![Figure 3: Caṇḍāla attestations by kind of definition, with each text's scholarly date range](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/figures/fig3_candala_chronology.png)

*Figure 3. Each bar spans a text's date range in the chronology CSV (lower bound from Kane or convention, upper bound from Olivelle or convention). The three UNVERIFIED rows are omitted. This figure was made at report-writing time by [chronology_figure.py](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/chronology_figure.py) [C].*

The chronology dataset ([candala_chronology.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/candala_chronology.csv)) holds **42 attestations**:

| Grade | Rows |
|---|---|
| [P] | 29 |
| [Q] via Kane | 8 |
| [P] with an unverified detail | 2 |
| [U]: Faxian, Xuanzang, Mātaṅga Jātaka | 3 |

**The order of first attestation is the same under every text's earliest dates and under every text's latest dates:**

1. **Karmic birth.** In Chāndogya Upaniṣad 5.10.7, those of "stinking conduct" enter "a dog's, a pig's or a Caṇḍāla's womb", with no contact rule and no occupation ([DCS corpus](https://github.com/OliverHellwig/sanskrit/tree/master/dcs/data/conllu/files)) [P].
2. **Contact rules and the pratiloma genealogy, together.** Āpastamba: "As it is a sin to touch a Cāṇḍāla, so is it to speak to or to look at one" (2.2.8–9). Gautama: touching a Caṇḍāla requires a bath in one's clothes, and his sight spoils an ancestral offering (14.30; 15.24) ([Āpastamba](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/01_apastamba.md); [Gautama](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md)) [P].
3. **Residence.** "Heretics and Caṇḍālas live at the edge of the cremation ground" (Arthaśāstra 2.4.23) [P].
4. **Assigned work, last.** Manu 10.55–56 says Caṇḍālas "shall carry out the corpses (of persons) who have no relatives" and "by the king's order… always execute the criminals" [P]. Viṣṇu 16.11 repeats the execution duty about 600–900 CE [P].

**Āpastamba also shows that the genealogy came late.** It already has both the touch, speech and sight rules and a karmic explanation: a Brahmin thief is reborn "a Cāṇḍāla" (2.2.6–7). But it "is entirely silent about anuloma and pratiloma castes" ([Kane ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)) [Q]. So the forbidden-union genealogy does not come before untouchability. In at least one early text, untouchability comes with a karmic theory of birth and no theory of mixed unions at all.

**Robustness check, computed for this report.** The dataset's published check compares all-lower-bound dates with all-upper-bound dates. That misses one adversarial case: Manu at its earliest (200 BCE) against the Dharmasūtras at their latest (150–100 BCE). So I drew every text's date independently and uniformly from its CSV range, with 2 million draws (seed 20261230).

| Result | Value |
|---|---|
| P(Manu's corpse/execution assignment predates the earliest of the four Dharmasūtra impurity rules) | **0.0001** |
| Median gap | **482 years** (5th–95th percentile 206–755) |
| P(the assignment predates the Chāndogya birth statement) | 0 |
| P(Manu predates at least one of the four impurity texts, mostly Vasiṣṭha, whose range runs to 100 CE) | 0.24 |

The ordering claim is about the *earliest* rules, and on that it is robust ([chronology_figure.py](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/chronology_figure.py)) [C].

**Several early rules have no contagion logic.** Sight and sound pollute: Vasiṣṭha 23.34 requires a three-day fast on merely hearing a Caṇḍāla. Seats, beds, boats and roads a Caṇḍāla has touched "are purified by just the wind" (Baudhāyana 1.9.7) ([Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)) [P]. Meat from an animal killed "by Caṇḍālas and other Dasyus" is declared *pure* (Manu 5.131) ([GRETIL via Hellwig](https://github.com/OliverHellwig/sanskrit/tree/master/corpus/GRETIL)) [P]. A rule against germs would be strictest about food from Caṇḍāla hands and laxest about a passing sound; these rules are the reverse.

**Five cautions keep this from being proof.**

- **Silence in the texts is not absence in practice.** Corpse or execution work could have existed before Manu wrote it down.
- **Early Vedic texts already name occupational types.** Kane says they name "the carmamṇa [tanner], Caṇḍāla, Paulkasa, barber and washerwoman", with "no indication… whether these… were at all untouchables" ([Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)) [Q]. Tanners were named long before anyone was declared untouchable for tanning.
- **The Arthaśāstra places Caṇḍālas at the cremation ground.** Its date range is 300 BCE to 300 CE, so that tie to the dead may be as old as Manu or older.
- **Patañjali pairs the Caṇḍāla with the *Mṛtapa*.** The row is [Q] via Kane and coded "no occupation". On its face the name means "corpse-guardian" [U, my reading]. If the pairing reflects real work, an association between Caṇḍālas and corpse work dates to about the 2nd century BCE.
- **The only outside eyewitnesses are [U].** Faxian (c. 400 CE) and Xuanzang (c. 640 CE) describe avoidance of hunters, meat-sellers, butchers, fishers, dancers, executioners and scavengers. Neither has been checked against the text.

**Ambedkar's 1948 date fails.** His "Broken Men" theory dates untouchability to "some time about 400 A.D." ([3QuarksDaily](https://3quarksdaily.com/?p=30240)) [S]. Āpastamba's and Gautama's rules are centuries older. This is the core of Vivekanand Jha's critique that Ambedkar "tried to push back the date… by denying the very being of the Chandalas" ([Primus](https://primusbooks.com/?p=10294)) [S].

**Later, both routes widened the category.** The Mitākṣarā's list of seven *antyāvasāyins* (c. 12th century) adds four pratilomas with no polluting work: Kṣattṛ, Sūta, Vaidehika and Māgadha. That widening is purely by birth. Atri 199's seven *antyajas* (washerman, leather-worker, dancer, bamboo-worker, fisherman, Meda, Bhilla) widen it by occupation ([Kane ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)) [Q]. Kane's own verdict is that "fresh castes were then added to the list of untouchables by custom and usage… though there is no warrant of the śāstras" ([Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)) [Q].

**The same sequence repeated in modern times.** Delhi's Balmiki sweepers were "largely agricultural laborers before the twentieth century", until municipal sanitation recruited them ([Vatuk on Prashad](https://muse.jhu.edu/journals/journal_of_interdisciplinary_history/v033/33.2vatuk.pdf)) [S]. Each time, the worst work went to a group that already held a low birth status.

## Colonial ethnography: waste trades guarantee untouchability but explain one case in five

**The dataset.** The colonial dataset ([caste_occupation_status.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/caste_occupation_status.csv)) has **199 caste × region rows and 21 columns**. 197 rows are [P] and 2 are secondary. Each status is tied to a quoted phrase. The backbone is Russell and Hira Lal's (1916) five-group precedence scheme for the Central Provinces (CP), which supplies 129 rows ([Russell vol. I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)) [P]. Thurston (1909) adds Madras and Kerala, and Crooke (1896, vol. I only) adds the North-Western Provinces (NWP). Bengal and Bombay rows come only from Russell's cross-regional remarks.

**Plan and sample.** The rubric ([occupation_rubric.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/occupation_rubric.md)) and the plan ([occupation_status_plan.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/occupation_status_plan.md)) were written before any status was coded. The confirmatory sample is **n = 141**: VERIFIED rows with both status and occupation coded. 109 are from CP, and **36 are untouchable**.

![Figure 1: share of caste-region rows coded untouchable at each pathogen-contact level](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/figures/fig1_untouchable_by_contact.png)

*Figure 1. Share of VERIFIED caste-region rows coded untouchable at each pathogen-contact level of the traditional occupation, with 95% Clopper–Pearson intervals [C].*

**The first prediction, H_occ1: direct contact causes untouchability. It is close to sufficient.** All seven contact-2 rows are untouchable: Chamar, Madgi and Mehtar in CP; Chakkiliyan and Madiga in Madras; Chamar and Bhangi in NWP.

| Test | Result |
|---|---|
| 2×2 table | 7/0 vs 29/105 |
| Conditional-MLE odds ratio | ∞ (exact 95% CI 4.8–∞) |
| Fisher, two-sided | p = 4.4 × 10⁻⁵ |
| Within-region permutation | T = 7 vs 2.5 expected, p = 0.0003; **Holm 0.0006** |
| Firth logit with region fixed effects | OR = 54 (Wald 2.5–1,193), penalised LR p = 7 × 10⁻⁵ |
| Mantel–Haenszel | OR = ∞, p = 0.0003 |
| Ordinal logit | contact-2 coefficient −3.10, p = 0.0012 |

([occupation_status_results.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/occupation_status_results.md)) [C]

Eight alternative codings all keep OR = ∞. Their exact lower limits run from 2.4 (CP only) to 7.0 (secondary occupations counted). Dropping regions one at a time keeps OR = ∞, but without CP the lower limit falls to 0.47.

**But contact is nowhere near necessary.** **Sensitivity is 7/36 = 0.19** (Clopper–Pearson 95% CI about 0.08–0.36). Across the alternative codings it stays between 0.18 and 0.25. **81% of untouchable rows have no trade touching faeces, corpses, carcasses or hides.** They are:

- weavers: Kori, Mahar, Mala, Ganda, Katia, Balahi;
- basket- and broom-makers: Basor, Mang, Kaikari;
- labourers and serfs: Pallan, Paraiyan, Holeya, Pulayan;
- gipsies: Kanjar, Beria, Sansia;
- Kerala artisans and astrologers.

**There is no dose-response.** The untouchable rate is **21% at contact 0, 25% at contact 1** (laundering, barbering, midwifery, butchery, fishing) and 100% at contact 2. Contact 1 has only 8 rows (CI 0.03–0.65), so a moderate gradient cannot be excluded. Still, the "moderately polluting" trades that a contagion story would place in the middle look like clean trades.

**Power.** The pre-registration expected 10–15% of rows at contact 2; the realised share is 5%. With 7 such rows, Fisher's test has power **0.14 at OR 2, 0.40 at OR 4, 0.69 at OR 7 and 0.91 at OR 15**. The sensitivity estimate is the better-determined quantity.

**One telling exception.** Thurston records that the Telugu barber caste, the Mangala, "carries no pollution with him, when he is not actually engaged in his professional duties" ([Thurston vol. 4](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-4-of-7_42994)) [P]. The system knew how to make pollution follow the act and lapse when the act stopped. It did that for a clean caste of barbers, and not for untouchables.

![Figure 2: untouchable share by occupation and region](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/figures/fig2_occupation_by_region.png)

*Figure 2. Untouchable rows over coded rows, by occupation category and region. Blank cells have no coded row [C].*

**The second prediction, H_occ2: the same occupation has the same status everywhere. It is falsified.** Twelve occupation categories appear in two or more regions. In **6 of 12** the untouchable share differs across regions, and in 5 of 12 it is mixed within a single region.

- **Washermen.** The CP Dhobi is "not regarded as impure… permitted to enter Hindu temples" ([Russell vol. I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)) [P]. In the NWP, Baghel Rajputs "will not touch a Bhangi, Dom, Dhobi" ([Crooke vol. I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-North-Western-Provinces-and-Oudh-Volume-I-of-4_74620)) [P]. In Malabar, clothes washed by the Mannan "cause pollution" ([Thurston vol. 7](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-7-of-7_42997)) [P].
- **Weavers.** "In Bengal Brahmans will take water from Tantis", which Russell attributes to "the lucrative and important nature of their occupation". Yet CP village weavers are impure, although "in the case of weaving and basket-making the calling itself entails no defilement" ([Russell vol. I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)) [P].
- **Potters and smiths.** Both rank higher in Bengal than in CP ([Russell vol. IV](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-4_20668)) [P].
- **Astrologer-priests.** The Travancore Kaniyan pollutes Nayars at 12 feet despite "punctilious cleanness of person" ([coded rows](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/caste_occupation_status.csv)) [P].

**Occupation still carries information.** Permuting occupation labels within region makes the groups less homogeneous than they really are: the observed within-occupation sum of squares is 83.4 against a null mean of 117.7, with **p < 0.0002** (Holm < 0.0006). Crossed random intercepts on the ordinal status (n = 136) split the variance as follows:

| Component | Ordinal LMM | Latent binary scale (variational-Bayes GLMM) |
|---|---|---|
| Occupation | **0.26** (bootstrap CI 0.15–0.53) | 0.64 |
| Region | **0.30** (0.03–0.57) | 0.17 |
| Residual | about 0.44 | — |

Region variance is partly a sampling artefact: Kerala and Madras rows were selected through distance-pollution records, so they over-represent low castes.

**The sources explain the exceptions by economics and politics, not hygiene:**

- Household-serving castes are deemed pure "as a matter of convenience, as, if they were not so held pure, they would be quite useless in the household".
- Dhimars keep pigs yet rank above the impure castes "because they are employed as water-bearers and household servants".
- Forest "tribes which have continued to live apart from the Hindus are not usually regarded as impure, though they may eat beef and even skin animals".

([Russell vol. I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)) [P]

**Most members did not do the work** ([traditional_occupation_share.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/traditional_occupation_share.csv)):

| Caste | Share following the traditional occupation | Status in source | Grade |
|---|---|---|---|
| Chamar (CP, 1911) | **12%** ("supported by the tanning industry") | impure, group 5 | [P] |
| Chhattisgarhi Chamar | "majority… cultivators with tenant right" | impure, group 5 | [P] |
| Chuhra (Punjab), Bhangi (UP), Dom (Bengal) | "only a small proportion… on scavengers' work" | untouchable | [P] |
| Teli (oil-pressers) | 9% (vol. I) or 7% (vol. IV) | group 3, not impure | [P] |
| Brahman (CP) | under 20% in priestly functions | group 1 | [P] |

([Russell vols. I, II, IV](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-4_20668)) [P]

Crooke, criticising Nesfield's scheme, wrote that "there are few of the present occupational groups which invariably adhere to the original trade" ([Crooke vol. I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-North-Western-Provinces-and-Oudh-Volume-I-of-4_74620)) [P]. **About 88% of CP Chamars did not tan, and the whole caste was impure.** That is direct evidence that status attached to birth into the group, not to anyone's current exposure.

**Ambedkar's beef hypothesis is significant but not robust.** In complete cases (n = 29), all 13 beef-eating castes are untouchable, against 3 of 16 that avoid beef:

| Analysis | Result |
|---|---|
| Firth with contact and region fixed effects | OR = 64 (Wald 2.0–2,068), p = 0.0015, Holm 0.0015 |
| Within-region permutation | p = 0.0002 |
| Missing diet coded "No" | OR = 87, p = 7 × 10⁻⁶ |
| Missing diet coded "Yes" | **OR = 1.10, p = 0.42** |

Missing diet records are not random, because ethnographers mostly recorded diet when it was stigmatising. There are counter-cases in both directions:

- Beef-eating forest tribes (Gond, Korku) are not impure.
- The Pallan avoid beef, yet "personal contact with them is avoided by all respectable men" ([Thurston vol. 5](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-5-of-7_42995)) [P].
- The Nayadi "abstain from… beef" yet pollute at 300 feet.

The 1911 census criteria themselves included "Eat beef and do no reverence for the cow" ([Deccan Herald](https://deccanherald.com/opinion/are-dalits-homogenous-or-heterogenous-2901338)) [S], so beef is partly built into colonial status. The exploratory tribal-origin test is null: OR 0.61 (0.18–2.1), p = 0.18.

**Circularity sets an upper bound on all of this.** Russell drew group 5 partly *from* occupations: "The castes usually regarded as impure are the tanners, bamboo-workers, sweepers, hunters and fowlers, gipsies and vagrants, village musicians and village weavers" ([Russell vol. I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)) [P]. So the perfect specificity for contact-2 trades is partly true by construction. The low sensitivity is the robust finding: a list built to accommodate occupation still shows that most impure castes lacked a pathogen-contact trade. Russell's own theory was that impurity "was originally the mark of a subjugated and inferior race" and only later "came to attach to certain despised occupations" [P].

## Genomes record mutual closure at every rank, not a quarantine at the bottom

**What the genetics can mean.** Allele-frequency differences between caste groups record *who was allowed to marry whom*, and nothing about purity, hygiene, pathogen load or worth. Nothing in these data gives caste rank a biological basis ([genetics_results.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/genetics_results.md)).

**The dataset.** [genetic_groups.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/genetic_groups.csv) holds **83 group-rows from 5 papers**, every value read from a published table [P]: Reich 2009, Nakatsuka 2017, Arunkumar 2012, Watkins 2008 and Xing 2010. Verbatim table dumps are in `genetics_raw/`. The plan was pre-registered ([genetics_analysis_plan.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/genetics_analysis_plan.md)), with seed 42 and 10,000 permutations.

![Figure G1: ANI ancestry by caste category and within-state gradient](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/fig_g1_ani_by_caste.png)

*Figure G1. ANI ancestry by caste category (Reich 2009 Table 2, 16 groups) and the within-state gradient for Andhra Pradesh and Uttar Pradesh [C].*

**Racial-origin theory fails its own prediction.** Risley's theory implies that Dalit groups from different regions should resemble each other more than they resemble their regional neighbours. The data run the other way:

- **SC–SC pairs from different regions differ by 13.02 ANI points**, against **7.54** for SC–non-SC pairs in the same region. The sign is the reverse of Risley's prediction. The Mann–Whitney test (p = 0.25, n = 5 vs 10) is descriptive only.
- Within-state pairs differ by 7.08 points and between-state pairs by 11.16 (permutation p = 0.087, Holm 0.17). The direction is right, but 16 groups across 8 states give little power.
- The Meghawal, a Rajasthani Scheduled Caste of traditional leather-workers, have **60.3% ANI**. That is above three groups classed upper caste: Naidu (50.1%), Velama (54.7%) and Srivastava (56.4%) ([Reich et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2842210/)) [P].
- Reich's average F_ST between Uttar Pradesh and Andhra Pradesh groups falls from 0.0107 to **0.0033** once groups are pooled by state [P].
- In Tamil Nadu (Arunkumar et al. 2012, 31 groups, Y-chromosome AMOVA), F_CT is **0.082** for subsistence groups, **0.075** for caste vs tribe, **0.057** for four-level varṇa rank and 0.025 for geography. Among non-tribal castes, grouping SC / dry-land farmers / artisans gives only **F_CT = 0.009** (SNPs, p < 0.01) and 0.004 (STRs, n.s.) ([Arunkumar et al. 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508930/)) [P].

**A weak rank gradient does exist.** Upper-caste groups average 58.9% ANI against 46.2% for middle castes and SCs combined (one-sided p = 0.0088, Holm 0.027) [C]. It is the only test in the genetics family that survives correction. But its ranges overlap completely, which is what a social ranking laid over an existing admixture cline looks like.

![Figure G2: Monte-Carlo distribution of endogamy-onset dates](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/fig_g2_timing.png)

*Figure G2. Basu et al.'s 70-generation onset of endogamy, with generation time drawn from 25–32 years and an assumed ±15% error on the generation count [C].*

**Endogamy set in around the turn of the Common Era.** Basu, Sarkar-Roy and Majumder date the switch from widespread admixture to endogamy to "about 70 generations ago, among upper castes and Indo-European speakers predominantly" ([PMID 26811443](https://pubmed.ncbi.nlm.nih.gov/26811443/)) [A]. The paper gives no standard error, so the uncertainty below rests on an assumption, declared in the plan. Propagating it gives:

| Quantity | Value |
|---|---|
| Median onset | **24 CE** |
| 50% interval | 204 BCE – 245 CE |
| 95% interval | 657 BCE – 640 CE |
| P(onset before the Dharmasūtras, c. 300 BCE) | **0.17** |
| P(onset before Manu, c. 150 CE) | **0.65** |
| P(onset before Faxian, c. 400 CE) | **0.88** |

**That clock dates the sealing of groups, which is a different event from the mixing itself.** Mixing ran from 1,900 to 4,200 years ago across 73 groups, before "a shift to endogamy" ([Moorjani et al. 2013](https://pubmed.ncbi.nlm.nih.gov/23932107/)) [A]. In Tamil Nadu, stratification by subsistence dates to 6–4 thousand years ago, with no detectable cross-group admixture in the last 3,000 years, and varṇa was "superimposed" later ([Arunkumar et al. 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508930/)) [P]. On the Basu date, the genetic sealing happened around the time the law-books were written and later than the first untouchability rules. That fits codification *driving* closure. The interval is far too wide to prove the direction.

**Closure is symmetric.** 81 of 263 South Asian groups have founder events stronger than both Finns and Ashkenazi Jews ([Nakatsuka et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5675555/)) [P]. In the published table, merchants and herders are among the most enclosed groups (Baniyas 9.6, Gujjar 11.6), as are Brahmin_Nepal (1.9) and Reddy (2.0), next to the one Dalit group, Arunthathiyar (1.3). A sanitation quarantine would concentrate enclosure on the groups doing polluting work. It is not concentrated there.

**But the formal test could not be run.** The table lists only 14 groups, selected on census size over one million *and* a high IBD score, and it contains a single SC group. The smallest attainable two-sided p would be 0.143, so the pre-registered rule refused the test. That is a data gap, not a null result. A proxy, Reich's group-specific drift, shows no SC excess (n = 4 vs 14, p = 0.71). A grid-sampled whole-genome study finds **over 90% of homozygosity in short segments**, "suggesting a primary role of historical founder events rather than recent consanguinity" ([Kerdoncuff et al. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376946/)) [P].

![Figure G4: distance to Europeans on Y, mtDNA and autosomal markers by caste rank](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/fig_g4_sexbias.png)

*Figure G4. Genetic distance to Europeans on Y, mtDNA and autosomal markers for Watkins et al.'s seven pooled rank units [C].*

**The sex-bias evidence is suggestive and weaker than the notes imply.** Across the seven pooled units, caste rank correlates with distance to Europeans:

| Marker | Spearman ρ | p |
|---|---|---|
| Y chromosome | **+0.869** | 0.011 |
| mtDNA | **+0.472** | 0.284 |
| Autosomal | +0.756 | 0.049 |

Watkins's own Table 9 gives ρ = 0.26 for Y, 0.10 for mtDNA and 0.06 for autosomal markers ([Watkins et al. 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2621241/)) [P]. That direction fits marriage rules that tolerated women marrying up (anuloma) and forbade the reverse (pratiloma). Three things weaken it:

- **The direct test is not significant:** a Wilcoxon of Y against mtDNA distance gives p = 0.22.
- **The Y chromosome's smaller effective size inflates its differentiation by drift alone.**
- **The two states disagree.** In Tamil Nadu the lower-to-upper distance ratio is *larger* on mtDNA (2.89×) than on Y (2.11×), the opposite of the hypergamy prediction. Only Andhra fits (Y 1.35×, mtDNA 1.04×) ([genetics_results_raw.txt](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/genetics_results_raw.txt)) [C].

The predictions matrix also records that Bamshad et al. read their own asymmetry as "greater West Eurasian male admixture with castes of higher rank" ([Bamshad et al. 2001](https://pubmed.ncbi.nlm.nih.gov/11381027/)) [A], which needs no hypergamy at all. **G4 is consistent with gender control, but it does not discriminate between that and sex-biased admixture.**

**What genetics cannot do here.** No genome-wide dataset that could be reached samples a Dhobi, Nai, Dom, Valmiki/Bhangi or Chamar-proper group. So the occupational hypothesis cannot be tested genetically at all, and genetics cannot see untouchability as distinct from endogamy, which Brahmins share with Dalits.

## Changing jobs did not change caste, in either direction

**The dataset.** The switcher dataset ([occupation_switch_cases.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/occupation_switch_cases.csv)) has **27 purposively selected cases**: 22 [S] and 5 [U]. Because selection was purposive, there are no significance tests. The occupational theory makes a near-universal claim, so a few well-documented counter-cases are enough to falsify it.

| Direction | Persisted | Partial | Lifted | Not acquired | NA |
|---|---|---|---|---|---|
| Dalit → clean occupation (n = 18) | **11** | 3 | 2 | 0 | 2 |
| Upper caste → "polluting" occupation (n = 8) | 0 | 1 | 0 | **4** | 3 |
| Control: same work plus wealth, the Doms of Varanasi (n = 1) | 1 | 0 | 0 | 0 | 0 |

**The strongest Dalit cases hold hygiene constant by design.**

- **Ambedkar in Baroda, 1917.** He had a Columbia PhD and was in state service. Hindu hotels refused him, and he was evicted from a Parsi inn on the 11th day ([Round Table India](https://roundtableindia.co.in/back-from-the-west-and-unable-to-find-lodging-in-baroda)) [S].
- **Government mid-day-meal cooks.** In 68% of cases, respondents said Dalit cooks were not allowed ([Pulitzer Center](https://pulitzercenter.org/reporting/asia-india-school-lunch-program-caste-discrimination)) [S].
- **A correspondence experiment.** Equally qualified Dalit-named applicants had about two-thirds the odds of an interview call ([GSDRC on Thorat & Attewell](https://gsdrc.org/document-library/urban-labour-market-discrimination/)) [S].
- **Bombay textile mills.** Dalits were excluded from the best-paid weaving departments on "pollution" grounds ([JGU](https://research.jgu.edu.in/?p=5339)) [S].

**Both "lifted" cases are non-SC castes.** The Nadars rose "from a position barely above the so-called untouchables" in under a century ([Hardgrave via Heidelberg](https://hasp.ub.uni-heidelberg.de/catalog/view/539/834/86184)) [S]. The Ezhavas tied abolition of untouchability to leaving toddy work ([JSTOR](https://www.jstor.org/stable/j.ctt18dzsr9)) [S]. Both rose as groups, through commerce, diet reform and political mobilisation. No individual Dalit rose by changing jobs.

**In the other direction, upper castes keep the job and shed the task.**

- Dominant-caste holders of Haryana sanitation posts "do not pick up the broom" and subcontract the work to Valmikis ([ThePrint](https://theprint.in/ground-reports/the-great-indian-sanitation-scam-general-castes-bag-govt-jobs-valmikis-do-the-work/2349211)) [S].
- In Rajasthan, upper castes are "largely restricted… to supervisory tasks" ([The Wire](https://thewire.in/caste/republic-of-grit-who-gets-coveted-government-sanitation-jobs-in-rajasthan)) [S].
- Brahmin funeral priests (Mahabrahmans) are "debased" but not untouchable ([Lochtefeld](https://vishvasa.github.io/AgamaH/AryaH/hinduism/sAmya-vaiShamye/articles/lochtefeld_hinduism-encyclopedia/entries/M/Mahabrahman)) [S].
- The wealthy Doms who own Varanasi's cremation ghats are still "treated as untouchable, and shunned" ([Outlook](https://www.outlookindia.com/mental-health/dignity-under-fire-the-dom-workers-of-varanasi)) [S].
- Two Brahmin men in Puri district had emptied their own latrine pits, with no reported change in status ([Routray et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4566293)) [P].

**Selection bias runs both ways.** Activist and press sources over-report persistence, and upper castes rarely take up the work in the first place. These cases cannot estimate *how often* switching lifts stigma. What they do show is the mechanism: the task, not the job, is assigned by birth.

## What the new evidence does to my earlier claims, and to "waste is the main thing"

| Earlier chat claim | Verdict | Why |
|---|---|---|
| The latrine aversion is downstream of caste, not its root | **Supported** | Birth status and contact rules predate the first assigned waste or corpse work (P(reverse) ≈ 0.0001). Brahmins who empty their own pits are not degraded. Upper-caste post-holders subcontract the task |
| The waste-distance rule began as real sanitation | **Not tested** by these datasets | The earlier report documents a caste-neutral hygiene track (Manu 5.134–137), but no defecation-distance rule was coded in either notes folder. Treat this claim as unverified |
| Impurity attaches to the category and place, not the germ load | **Supported, with one twist** | No dose-response; wind purification; Caṇḍāla-killed meat declared pure; sight and sound pollution; residence at the cremation-ground edge. The twist: for barbers the system *did* make pollution follow the act (the Mangala), which shows the birth rule was a choice |
| Emptying pits is caste-assigned work | **Supported** | Valmiki subcontracting; only 12% of Chamars tanned; Balmikis recruited by municipalities in the 20th century |
| Untouchability predates latrines | **Supported and strengthened** | It predates even the textual assignment of corpse work, by a median of about 480 years |
| The archetypal Caṇḍāla is defined by a forbidden union (Manu 10.12), not by dirt | **Half right** | "Not by dirt" holds. Manu 10.12 is now verified in Sanskrit, upgrading a previously unverified citation. But the first definitions are karmic birth (Chāndogya; Āpastamba, which has no pratiloma theory at all). Pratiloma birth does not predict rank among other castes (τ = 0.16), and parentages shift between texts while occupations do not. The forbidden union is a later genealogical gloss on a birth status already in place |
| Ambedkar's endogamy theory beats the occupational theory | **Supported on mechanism and timing; contradicted on the textual cross-section** | Endogamy wins on chronology, persistence, switching and symmetric genetic closure. Occupation is the better cross-sectional predictor of textual rank (Holm p = 0.040 vs 0.46) and is close to sufficient in colonial data. Neither theory explains which groups ended up at the bottom |

**How occupation can win the cross-section and lose the chronology.** Both "work causes rank" and "rank assigns work" predict that the lowest-ranked groups hold the worst work. Manu 10.46 states the second model in so many words. Only the order of events separates them, and the order is birth first, work second. The cross-sectional result is real but cannot show direction. What the textual dataset adds is that the *forbidden-union* version of the birth theory, which I offered in chat, is not the mechanism. The texts attach the most extreme union to the group that is already lowest. They do not degrade pratilomas in general.

**What this means for "waste is the main thing".** The view is wrong as an account of origin, and right about something else.

**Why it fails as an origin.** If waste were the root, then:

- any caste that took up the work would become untouchable, but upper-caste post-holders, funeral priests and Brahmins emptying their own pits did not;
- leaving the work would lift the stigma, but for Scheduled Castes it did not;
- laundering and barbering would sit between clean and untouchable, and they do not;
- the same trade would carry the same status everywhere, and in half the categories it does not;
- the first texts would describe the work before the status, and they describe the status first.

**What it gets right.** Death and waste work is the system's most reliable *visible* marker. It is the stable thing the law-books use to "know" the base-born, and in colonial data no such caste was ever recorded as clean. It is also where the system now does its most measurable damage. Villagers see latrines as polluting "no matter how physically clean they are kept" and reject affordable pits because "rural people equate manual pit emptying with scavenging" ([Coffey et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC10798809/)) [P]. Children in villages with more untouchability are shorter, largely through open defecation ([LoPalo, Coffey & Spears 2019](https://doi.org/10.1007/s11211-019-00323-x)) [P].

**The better picture is a loop, not a root.** A birth rank, first karmic and then genealogical, is sealed by endogamy. The worst work is then assigned to it. That work becomes the visible proof ("they are unclean because of their work"), and the proof feeds back into how everyone handles waste. Waste is the loudest node in the loop; birth is where it starts.

## Every dataset, script and rerun command

Every file is in `/home/user/BioinfoPrep/research_notes/Untouchability origins occupation vs endogamy/`.

| File | What it holds | Rows | Grade | Built / used by |
|---|---|---|---|---|
| [textual_mixed_castes.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_mixed_castes.csv) | Text × group: parentage, union type, varṇa gap, occupation, contact, verbatim status markers | 120 | [P], except Arthaśāstra 3.7 [Q] | `build_textual_datasets.py` (all coding inline) |
| [textual_mixed_castes_by_caste.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_mixed_castes_by_caste.csv) | Caste-level collapse: modal parentage, parentage agreement, max contact, status variants for S1–S8 | 39 | [C] | same |
| [candala_chronology.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/candala_chronology.csv) | Dated attestations coded for birth, occupation, impurity channel, residence | 42 | 29 [P], 8 [Q], 2 partly [U], 3 [U] | same |
| [caste_occupation_status.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/caste_occupation_status.csv) | Caste × region: occupation, contact, ordinal and binary status with quoted basis, beef, tribe, line locators into the GITenberg texts | 199 × 21 | 197 [P], 2 secondary | `build_caste_dataset.py` (rows hand-coded inline) |
| [traditional_occupation_share.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/traditional_occupation_share.csv) | Share of each caste following its "traditional" trade | 12 | [P] | descriptive |
| [genetic_groups.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/genetic_groups.csv) | ANI%, F_ST, drift, IBD, Y/mtDNA/autosomal distances, caste and contact annotations | 83 | [P] (published tables) | `genetics_analysis.py` |
| `genetics_raw/` | Verbatim table dumps (Reich, Nakatsuka, Arunkumar, Watkins, Xing, Narasimhan) plus abstracts | 8 files | provenance | — |
| [theory_predictions_matrix.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/theory_predictions_matrix.csv) | 9 theories × dimensions: prediction, discriminating contrast, evidence, verdict | 71 | mixed, tagged per row | descriptive |
| [occupation_switch_cases.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/occupation_switch_cases.csv) | Occupation switchers by direction and outcome | 27 | 22 [S], 5 [U] | descriptive tally |
| [risley_anthropometry.csv](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/risley_anthropometry.csv) | Partial nasal and cephalic indices | 10 | [S] | no test possible |
| Plans: [textual_analysis_plan.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_analysis_plan.md), [occupation_rubric.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/occupation_rubric.md), [occupation_status_plan.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/occupation_status_plan.md), [genetics_analysis_plan.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/genetics_analysis_plan.md) | Pre-registrations and coding rules | — | — | — |
| Results: [textual_results.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/textual_results.md) (+ `_raw.txt`), [occupation_status_results.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/occupation_status_results.md) (+ `.json`, `_raw.txt`), [genetics_results.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/genetics_results.md) (+ `_raw.txt`) | Full statistics and logs | — | [C] | — |
| Narrative notes: `textual_evidence.md`, `ethnographic_caste_dataset.md`, `genetic_evidence.md`, `origin_theories.md` | Sourced findings behind each dataset | — | tagged | — |
| Figures: `figures/fig1_untouchable_by_contact.png`, `figures/fig2_occupation_by_region.png`, `figures/fig3_candala_chronology.png`, `fig_g1_ani_by_caste.png`, `fig_g2_timing.png`, `fig_g4_sexbias.png` | As embedded above | 6 | [C] | the analysis scripts; fig3 by `chronology_figure.py` (added for this report) |

The scripts write into the folder, so copy it before comparing against the archived outputs. Run them from the folder, with `-I`:

```bash
cd "/home/user/BioinfoPrep/research_notes/Untouchability origins occupation vs endogamy"
python3 -I build_textual_datasets.py "$PWD"    # rebuilds the 3 textual CSVs
python3 -I textual_analysis.py "$PWD"          # textual_results_raw.txt; 200k + 20k permutations, ~11 s
python3 -I build_caste_dataset.py              # rebuilds caste_occupation_status.csv
python3 -I occupation_status_analysis.py       # results JSON + raw log + figures/fig1-2; ~34 s
python3 -I genetics_analysis.py                # genetics_results_raw.txt + fig_g1/g2/g4; ~3 s
python3 -I chronology_figure.py                # figures/fig3 + Monte-Carlo ordering check; ~2 s
```

**All five original pipelines were re-run in a scratch copy while this report was written.**

- The three textual CSVs, the caste CSV, `textual_results_raw.txt` and `genetics_results_raw.txt` came out **byte-identical**.
- The occupation-status results were identical except one value: the variational-Bayes GLMM's latent-scale ICC moved in the sixth significant digit (0.638190 vs 0.638189). The reported 0.64 and 0.17 are unchanged.
- Environment: Python 3.13.18, numpy 2.5.3, pandas 3.0.5, scipy 1.18.1, statsmodels 0.15.0, matplotlib 3.11.2.
- Seeds: 20261230 for the textual, occupation and chronology scripts; 42 for genetics.

## Circularity, verification and blocked sources limit every number

**Nine circularity problems run through the evidence:**

1. In the textual data, one set of authors wrote parentage, occupation and status, so the data measure their theory, not history.
2. Counting generic pratiloma condemnations as status makes the endogamy hypothesis true by definition (S1).
3. Russell defined his impure group partly by occupation, so the colonial specificity is an upper bound.
4. The 1911 census criteria included beef-eating, which makes the beef test partly circular.
5. Hutton's 1931 "test 7" asked whether an educated member would be treated as an equal. It presupposes that stigma persists after education ([origin_theories.md](../research_notes/Untouchability%20origins%20occupation%20vs%20endogamy/origin_theories.md)) [S].
6. Every genetic sample except Kerdoncuff's was chosen *because* the group is endogamous, which biases estimates of enclosure upwards.
7. "Traditional occupation" is a caste label, not individual work.
8. The textual coder had already read the passages, and no dataset has inter-rater coding.
9. The switcher cases come from sources that over-report persistence.

A further caution applies to the colonial ranks: they are the ethnographers' rendering of c. 1880–1916. The colonial-reification critique associated with Dirks's *Castes of Mind* (not read in this project) [U] warns that they are more rigid than local practice was.

**Every deviation from the pre-registrations, logged or found:**

| Pipeline | Deviation | Consequence |
|---|---|---|
| Textual | S8 (status from mixed-caste chapters only) added after the plan, because search effort was asymmetric | Occupation weakens to Holm 0.060 |
| Textual | Ordinal logit run on n = 9, joint model separated; "lowest" logit separated | Model comparison is illustrative only |
| Colonial | Binary status coded where only touch rules were stated (4 rows); `status_inferred` flag plus sensitivity (e) added | Lower limit 4.3; conclusions unchanged |
| Colonial | Tribes without a stated occupation set to NA | They enter only the beef and tribe tests |
| Colonial | GEE not estimable; Mantel–Haenszel CI undefined; BIC Bayes factors (≈900 for contact, ≈160 for beef) computed from a Firth penalised likelihood | Treat the Bayes factors as unreliable |
| Colonial | A first-run bug pooled Bengal with CP in the region fixed effects; fixed and re-run | Conclusions unchanged |
| Colonial | Realised contact-2 share 5%, against the 10–15% planned | Power 0.40 at OR 4 |
| Genetics | **Not logged in the notes:** the Holm family in the results ({G1b, G1, G4}) differs from the plan ({G1, G3a, G3b, G4}). G1b, upper vs middle+SC ANI, was added | The only "significant" genetic test was not pre-registered as primary. It also re-tests Reich's published P = 0.0025 on Reich's own data, so it is a recomputation, not independent evidence |
| Genetics | G3a and G3b refused under the pre-registered n ≥ 3 rule | Data gap, not a null |
| Genetics | ±15% uncertainty on 70 generations is assumed; no published SE | The G2 interval is assumption-driven |
| Notes consistency | `origin_theories.md` and the matrix still tag Manu 10.12 UNVERIFIED; `textual_evidence.md` verified it in Sanskrit. The genetics notes read G4 as hypergamy, while the matrix records Bamshad's admixture reading. The colonial CSV has 21 columns, not the 22 stated | This report follows the more recent and better-verified file in each case |

**Blocked sites.** Many sources were unreachable from the research sandbox:

- archive.org and gutenberg.org (the GITenberg mirrors on GitHub worked);
- digi.ub.uni-heidelberg.de, which holds Risley 1915's anthropometric tables;
- surajyengde.com and the ambedkar-archive mirror's volumes 7 and 12, which returned 404. As a result, *The Untouchables* and *Waiting for a Visa* were seen only through snippets;
- ccnmtl.columbia.edu, macmillanusa.com and depts.washington.edu, which hold Faxian and Xuanzang;
- PubMed E-utilities, which returned non-JSON; the GitHub API was not enabled;
- nature.com (redirect to idp.nature.com), cell.com, core.ac.uk and europepmc.org.

**Sources never obtained:**

- Nesfield 1885 and Ibbetson 1883, seen only through Ambedkar's verified quotations;
- Crooke vols. II–IV, which hold the NWP Chamar, Dhobi, Dom and Kori articles;
- Risley 1891/1908, Ibbetson/Rose and Enthoven;
- the 1901 precedence tables, Hutton's 1931 Appendix I, and the 1936 and 1950 Scheduled Caste Orders, so `sc_1936` and `sc_1950` are NA everywhere;
- the 1911 and 1931 caste-by-occupation subsidiary tables;
- Moorjani's per-group dates, Nakatsuka's Supplementary Table 5, Narasimhan's Table S5 and Basu's per-group fractions;
- Vājasaneyi Saṃhitā 30, Arthaśāstra book 3 and the Jātakas;
- the scholarship of Jha, R. S. Sharma, Olivelle (1998), Dumont, Kolenda, Kosambi, Omvedt, Ilaiah, Dirks and D. N. Jha.

A web-search summary offering Moorjani per-group dates was rejected because it contradicted the paper's own published range. **None of these sources is described from memory in this report.**

## Three designs would settle what these data cannot

| Design | Estimand and null | What each theory predicts | Power and feasibility |
|---|---|---|---|
| **Conjoint / vignette survey** of non-SC Hindu adults in 4–6 states. Randomised attributes: target caste (Brahmin, Yadav, Jatav/Chamar, Valmiki, Muslim); occupation (sanitation, tannery, cremation ghat, teacher, doctor, software engineer); hygiene ("just bathed and freshly dressed", "straight from work unwashed", "has a cold"); contact domain (handshake, **sealed bottle**, washed glass, kitchen entry, eating their cooking, a relative's marriage) | Conditional AMCEs. H0₁: caste effect = 0 given "just bathed"; H0₂: = 0 given "doctor"; H0₃: caste × domain = 0; H0₄: caste × occupation status = 0. Cluster-robust SEs by respondent; Holm within families; TOST to *confirm* the hygiene or occupational theory; list experiments for the kitchen and marriage items | Hygiene: caste effect vanishes when "just bathed"; the sealed bottle is accepted. Occupational: caste effect vanishes among doctors. Birth/endogamy: caste effect survives both, steepest for marriage and kitchen, and a sealed bottle is refused. Political economy: the caste penalty grows with the target's occupational status | My check of the notes' plan of 2,000 respondents × 8 profiles (binary outcome, design effect 1.5): pooled caste MDE ≈ 0.043; within one hygiene cell ≈ **0.074**; within one occupation × hygiene cell ≈ 0.18. **TOST at ±3 percentage points has power ≈ 0.25 pooled and ≈ 0 within a cell.** Confirming the hygiene null in the just-bathed cell needs about **13,400 respondents** with five caste levels, or about **5,400** with two (SC vs Brahmin). Simulate before fielding |
| **Census occupation shares, using variation within the same caste.** Caste × province cells from the 1911/1931 "caste and occupation" subsidiary tables, joined to 1931 depressed-class listings, the 1936 Order (429 castes) and Hutton's test-7 answers | Within-caste slope of "listed as depressed" on the share following the traditional trade, with caste and province fixed effects (Firth logit; permutation within caste). H0: slope = 0 | Occupational: castes or provinces where most members have left the trade are not listed (negative slope). Birth: no slope once caste is fixed. The CP Chamar figure (12% tanning, still impure) is one data point favouring the birth prediction | Several hundred cells; power must be simulated. Main threats: reverse causation (stigma blocks exit) and provincial list-making. Lag the exposure (1911 share → 1931 listing) and control for 1901 precedence |
| **Full founder-event and dating tables.** Nakatsuka Supplementary Table 5 (263 groups), Moorjani per-group dates, Narasimhan Table S5 | IBD score ~ caste category + occupational contact + log census size + region/language fixed effects, with permutation within region. Contact codes assigned *blind to IBD* by a second coder using the same 0/1/2 rubric. H0: no difference by category or contact. Separately: does the admixture date differ by caste category? | Quarantine/occupational: stronger founder events in contact-2 groups. Endogamy as mutual closure: no gradient by rank or contact. Staggered state formation (T7): later closure in the east and south | If about 40 of the 263 groups are SC (an assumption), a rank test detects a shift of about 0.49 SD at 80% power; with 20 groups, about 0.67 SD. Needs nature.com supplements, and ideally new sampling of Dhobi, Nai, Dom, Valmiki and Chamar communities with community consent. Results must be framed, as here, as records of marriage rules, never as biology of rank |

**The cheapest decisive item is the sealed bottle.** Refusing a sealed bottle from a freshly bathed Dalit doctor cannot be hygiene and cannot be occupation. A survey arm built around that single item, measured by list experiment to defeat social-desirability bias, would separate the three theories more cleanly than anything in the historical record.

## Conclusion

The question "occupation or endogamy?" turns out to be badly posed in a useful way. The two operate at different points in the history. Birth defines who is excluded, and that comes first in every dated record. Assigned work makes the exclusion visible and supplies its everyday justification; in the texts it is death work rather than hides or excrement, and in colonial records it is a reliable sign but a rare cause. Endogamy closes every group against every other, upper castes as much as Dalits, and that closure is what turns a low rank into an inherited one that soap cannot reach.

Your instinct that waste is central is right about where the system bites today. It is wrong about where the system came from. The practical consequence is that sanitation programmes treating latrine aversion as a hygiene-education problem aim at the symptom. Pits stay unemptied because the task is still assigned by birth, so decoupling the task from birth (mechanised emptying, upper-caste and municipal ownership of the work, the Brahmins of Puri emptying their own pits) attacks the loop at the point where it is most open to change. The historical question that remains open is not *whether* birth came first but *which* group was the first to be excluded, and why. None of the four datasets reaches that far back, and only new data could: the Vedic lists read directly, the Chinese pilgrims' texts verified, and properly sampled genomes from the communities the field has so far left out.
