# Jāti-level dataset from colonial ethnographies: does traditional occupation predict untouchability?

Files in this folder:
- `caste_occupation_status.csv`: 199 rows, 22 columns, built by `build_caste_dataset.py`.
- `occupation_rubric.md`: written before coding; deviations appended.
- `occupation_status_plan.md`: written before any test.
- `occupation_status_analysis.py`, `occupation_status_results.md`, `occupation_status_results.json`.
- `traditional_occupation_share.csv`.
- `figures/fig1_untouchable_by_contact.png`, `figures/fig2_occupation_by_region.png`.

Book texts were cloned to `/tmp/claude-0/s/827239489195/scratchpad/books/`. That is scratch space and may be wiped; re-clone from the URLs below.

Line references in the CSV (`loc`) point to the Gutenberg plain-text files: R1–R4 = Russell Vols I–IV (`20583-8.txt`, `22010-8.txt`, `41424-8.txt`, `20668-8.txt`); T1–T7 = Thurston Vols 1–7 (`42991-8.txt` … `42997-8.txt`); C1 = Crooke Vol I (`74620-0.txt`). Caste names are given as printed in the sources; several colonial names (e.g. "Chuhra", "Bhangi", "Pariah", "Chuckli") are now considered derogatory and are used here only as source labels.

## Which sources could be obtained, and what do they classify?

### Takeaway
Russell & Hira Lal (1916) Vol I contains an explicit five-group social-precedence scheme for the Central Provinces. It was used as the backbone: 129 CP rows, coded by group membership. Thurston (1909, 7 vols) and Crooke (1896, Vol I only, A–Bh) supplied Madras, Kerala and NWP rows from caste-entry statements. Risley, Ibbetson/Rose, Enthoven, Hutton 1931 Appendix I and the 1936/1950 SC Orders were **not** obtainable this session.

### Cited Findings
- Russell, §18 "Social gradation of castes": the CP castes "fall into five principal groups":
  1. castes claiming descent from Brahmans, Kshatriyas or Vaishyas;
  2. "pure or good castes" whose "principal mark… is that a Brahman will take water to drink from them";
  3. "castes from whose hands a Brahman will not take water; but their touch does not convey impurity and they are permitted to enter Hindu temples";
  4. "the non-Aryan or indigenous tribes… considered to rank below all castes except those who cannot be touched";
  5. "the impure castes whose touch is considered to defile the higher castes".
  
  — [Russell Vol I, 20583-8.txt l.1976–2005](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)
- Russell says the water rule is regional: it "obtains… only in northern India. Maratha Brahmans will not take water from any but other Brahmans, and in Chhattisgarh Brahmans… will take water only from the hands of a Rawat." — [Russell Vol I l.2005–2015](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)
- Group 5 operational definition: "If a high-caste Hindu touches one of them he should bathe and have his clothes washed… The village barber will not shave them, nor the washerman wash their clothes." List: Audhelia, Balahi, Basor, Chamar, Ganda, Ghasia, Kaikari, Kanjar/Beria/Sansia, Katia, Kori, Madgi, Mahar, Mala, Mang, Mehtar. — [Russell Vol I §40, l.3648–3740](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)
- Thurston, 7 vols, and Crooke Vol I (A–Bh only; Vols II–IV are not on GITenberg) were cloned. Thurston has no province-wide precedence table, so Madras and Kerala statuses come from entry-level statements. — [Thurston Vol 1](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-1-of-7_42991), [Crooke Vol I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-North-Western-Provinces-and-Oudh-Volume-I-of-4_74620)

### Inferences
- Only CP has a source-defined, exhaustive status variable. All other regions are partial and selected, so cross-regional comparisons rest on a handful of identification sets.

### Gaps
- Risley 1891/1908 (Bengal precedence), Ibbetson 1883/Rose (Punjab), Crooke Vols II–IV (which hold the NWP Chamar, Dhobi, Dom and Kori articles), Enthoven 1920–22, the 1901 provincial precedence tables, Hutton 1931 Appendix I, and the 1936/1950 SC Orders were all unavailable: not on GitHub mirrors, and the GitHub API search found nothing. `sc_1936` and `sc_1950` are NA for every row. BENGAL (7 rows) and BOMBAY (1 row) come only from Russell's own cross-regional remarks (flagged `cross_regional_report`).

## How was status coded, and how many rows?

### Takeaway
199 caste-region rows across 6 regions: CP 129, MADRAS 24, KERALA 23, NWP 15, BENGAL 7, BOMBAY 1. 172 have a binary untouchable code and 141 enter the confirmatory tests. Each status is tied to a quoted phrase in `status_basis`. Inferred codes are flagged.

### Cited Findings
- Kerala distance codes were reused from the prior session's `distance_pollution.csv`. Examples:
  - Kammalan "pollute Nayars by approaching within twelve feet, and Brahmans by coming within thirty-six feet" — [Thurston Vol 1, Asari](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-1-of-7_42991)
  - Ulladan "approach to within a radius of sixty-four feet pollutes Brahmans, and all higher castes, including the Sudras (Nayars)" — [Thurston Vol 7](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-7-of-7_42997)
- Madras touch statements:
  - Pallan: "Personal contact with them is avoided by all respectable men" — [Thurston Vol 5](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-5-of-7_42995)
  - Mala: "debarred entrance to the temples and the use of the ordinary village wells, and have to serve as their own barbers and washermen" — [Thurston Vol 4](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-4-of-7_42994)
  - Telugu barber Mangala "carries no pollution with him, when he is not actually engaged in his professional duties" — [Thurston Vol 4](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-4-of-7_42994)
  - Oriya barber: "the touch of a Bhondari at other times is not regarded as polluting" — [Thurston Vol 1](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-1-of-7_42991)
- NWP touch statements from cross-references in Crooke Vol I, since Crooke's own Chamar and Dhobi articles are in Vols II–IV:
  - Baghel Rajputs "will not touch a Bhangi, Dom, Dhobi"
  - Audhiya "object to touch none but a sweeper or Chamâr"
  - Balahar: "No other caste will touch anything from their hands"
  - Bari: "In Mirzapur all Hindus drink water touched by them"
  
  — [Crooke Vol I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-North-Western-Provinces-and-Oudh-Volume-I-of-4_74620)

### Inferences
- Many Madras rows (Tamil, Telugu and Kannada washermen, potters, weavers, fishermen, toddy-tappers) are status = NA because Thurston's entries are silent on touch and water. NA was used rather than guessing.

### Gaps
- Internal contradictions in Russell are kept as notes, with sensitivity codings: Barhai (groups 2 and 3), Basor (3 and 5), Mali (2 and 3; §31 resolves to 2), Bhat (1 and 3). Several Kerala and Madras occupations were not re-read this session; see the `note` field.

## Same occupation, different region (identification sets)

### Takeaway
The same occupation carries different statuses in different regions. Washermen, weavers, potters, smiths and astrologers all switch between clean and polluting across regions. Leather and scavenging castes are untouchable wherever they are coded.

### Cited Findings
- Washermen: CP Dhobi is group 3 (not impure), though "considered to some extent impure… [because of] the washing of the clothes of women in childbirth" — [Russell Vol I §31](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583). In NWP, by contrast, Baghel Rajputs "will not touch… Dhobi" — [Crooke Vol I](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-North-Western-Provinces-and-Oudh-Volume-I-of-4_74620). In Malabar, Mannan-washed clothes "at other times… cause pollution" to higher castes — [Thurston Vol 7, Vannan](https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-7-of-7_42997).
- Weavers: "In Bengal Brahmans will take water from Tantis… their higher status is a consequence of the lucrative and important nature of their occupation", while CP village weavers (Kori, Mahar, Ganda, Katia, Balahi, Mala) are impure — [Russell Vol I §40](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583). Russell: "in the case of weaving and basket-making the calling itself entails no defilement".
- Potters and smiths: "In Bengal the Kumhars have a much higher status and Brahmans will take water from their hands"; "In Bengal… the Lohar ranks as the equal of Koiris and Kurmis, and Brahmans will take water from his hands" (CP: group 3) — [Russell Vol IV](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-4_20668)
- Russell's own exception list: Dhimars "keep pigs" yet "still have a higher status than the impure castes because they are employed as water-bearers and household servants"; "tribes which have continued to live apart from the Hindus are not usually regarded as impure, though they may eat beef and even skin animals" — [Russell Vol I §40](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)
- Convenience overrides purity: the household castes are deemed pure "as a matter of convenience, as, if they were not so held pure, they would be quite useless in the household". The Bhuiyas "have in parts of Chota Nagpur been recognised as Jal-Acharani" (Risley, quoted) — [Russell Vol I §31](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)

### Inferences
- 6 of 12 multi-region occupation categories are discordant across regions (see `occupation_status_results.md`), so strict occupational sufficiency is falsified. In the sources' own explanations, status follows the occupation's economic value and household usefulness, and the group's political incorporation (forest tribe vs village serf), not its hygienic hazard.

### Gaps
- No usable cross-regional coded data for toddy-tappers, funeral priests (Mahabrahmin, Acharaj), butchers (Khatik/Qassab) or Kerala barbers. Their Thurston/Crooke entries were silent or unavailable.

## Did members actually do the "polluting" work? (individual-level persistence)

### Takeaway
No. Among the coded untouchable castes, mostly not. Untouchability attached to all members by birth, whatever their work.

### Cited Findings
- "Only 12 per cent of the Chamars are supported by the tanning industry"; "Of the Telis… only 9 per cent are engaged in their traditional occupation"; "Of the Ahirs… only 20 per cent tend and breed cattle"; "Less than a fifth of the Brahmans… are performing any priestly or religious functions" (1911 CP census, as summarised by Russell) — [Russell Vol I §4](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)
- Sweepers: in CP "they generally confine themselves to their hereditary occupation of scavenging" (only about 30,000 people in 1911). But "the Chuhra in the Punjab, the Bhangi in the United Provinces and the Dom in Bengal… With these castes only a small proportion are employed on scavengers' work and the rest are labourers like the Chamars and Mahars" — [Russell Vol IV, Mehtar](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-4_20668)
- "The majority of the Chhattisgarhi Chamars are cultivators with tenant right" — [Russell Vol II, Chamar](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-2_22010)
- Crooke on Nesfield's occupational scheme: "there are few of the present occupational groups which invariably adhere to the original trade" — [Crooke Vol I §6](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-North-Western-Provinces-and-Oudh-Volume-I-of-4_74620)
- Internal inconsistency within Russell: Teli 9% (Vol I) vs about 7% (Vol IV); Ahir 20% (Vol I) vs 30% (Vol II).

### Inferences
- Even for the Chamar, the archetypal "polluting-occupation" caste, about 88% of members in 1911 CP were not tanners, yet the whole caste was in group 5. This is direct evidence that status tracked birth (endogamous group membership), not current hygienic exposure.

### Gaps
- No caste-by-occupation census tables (1901/1911/1931 Subsidiary Tables) were obtained, so the shares for Mahar, Bhangi, Dhobi, Kori and others are missing. These tables would allow a proper individual-level estimate.

## Statistical tests (pre-registered)

### Takeaway
- **H_occ1.** Direct faeces, corpse or hide contact is associated with untouchability. All 7 such rows are untouchable: OR = ∞, exact CI 4.8–∞, region-stratified permutation p = 0.0003. But it accounts for only **19%** of untouchable rows (sensitivity 7/36). Moderate-contact trades (laundering, barbering, fishing) are no more untouchable than zero-contact trades (25% vs 21%).
- **H_occ2.** Strict sufficiency is falsified: 6 of 12 occupations are discordant across regions. ICC_occupation = 0.26 (0.15–0.53) and ICC_region = 0.30 (0.03–0.57) on the ordinal scale.
- **H_beef.** Significant in complete cases (n = 29, Firth OR = 64, p = 0.0015). It collapses to OR = 1.1 (p = 0.42) if missing diet is coded Y. Beef-eating tribes are not impure.

### Cited Findings
- All figures are in `occupation_status_results.md` and `occupation_status_results.json`, computed from the CSV in this folder. Power with only 7 contact-2 rows: 0.40 for OR = 4 and 0.69 for OR = 7.
- Russell's own theory: "the status of impurity… was originally the mark of a subjugated and inferior race"; later "the impure status came to attach to certain despised occupations and to customs abhorrent to Hinduism, such as that of eating beef" — [Russell Vol I §40](https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583)

### Inferences
- The pattern (high specificity, low sensitivity, no dose-response, cross-regional flips, birth-level persistence) fits a model in which a few stigmatised trades are markers of an endogamous servile status. It does not fit one in which hygienic exposure generates the status. The sources' explanations for exceptions are economic and political (convenience, lucrative trade, incorporation as serfs vs autonomous tribes), not sanitary.
- Circularity: Russell built group 5 partly *from* occupations ("tanners, bamboo-workers, sweepers, hunters and fowlers… village weavers"), so the H_occ1 association is inflated by construction. Dirks (2001) argues the colonial census made such rankings more rigid and uniform than local practice. Treat the statuses as the ethnographers' c. 1880–1916 rendering.

### Gaps
- Outside CP the rows are a selected, not exhaustive, sample, so region effects partly reflect selection. Few regions (6) and few contact-2 rows (7) limit precision. GEE was not estimable, and the BIC Bayes factors rest on a penalised likelihood because of separation.
