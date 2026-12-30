# Textual evidence on the origin of untouchability: occupation/pollution vs birth/endogamy in Sanskrit normative literature

**Files in this folder:**
- `textual_analysis_plan.md`: written before any status coding.
- `build_textual_datasets.py`: all row-level coding is inline here.
- `textual_mixed_castes.csv`: 120 rows.
- `textual_mixed_castes_by_caste.csv`: 39 castes.
- `candala_chronology.csv`: 42 attestations.
- `textual_analysis.py`.
- `textual_results_raw.txt`.
- `textual_results.md`: tables and the full set of numbers.

**Provenance tags:**
- **VERIFIED:** primary text read this session (Sanskrit, Pali, or a full scholarly translation).
- **QUOTED:** seen only through Kane or another scholar.
- **UNVERIFIED:** neither of the above.

**Sources and access:**
- Primary texts came from GitHub mirrors: vishvAsa/kalpantaram (Olivelle's Dharmasūtras; Manu with Bühler; Yājñavalkya; Viṣṇu with Jolly; Nārada; Kane), OliverHellwig/sanskrit (DCS Sanskrit corpus) and suttacentral/bilara-data (Pali).
- Faxian, Xuanzang, the Jātakas, Vājasaneyi Saṃhitā 30 and Arthaśāstra book 3 could not be read here. VS 30 and AŚ book 3 are not in the DCS corpus. ccnmtl.columbia.edu, macmillanusa.com and gutenberg.org were blocked by the session network.

## Q1. What do the mixed-caste lists say (Dataset A), and how consistent are they?

### Takeaway
Every Dharmasūtra and Smṛti list defines mixed castes **by parentage first**. Only Manu and Viṣṇu (plus Manu's secondary list) assign occupations. Parentages disagree across texts, and even within one text, far more than occupations do. The Caṇḍāla (Śūdra father × Brahmin mother) is the one group every text agrees on, and the one that texts single out as lowest.

### Cited Findings
**Gautama (4.16–28)**
- **Lists (4.16–17):** anuloma children are Savarṇas, Ambaṣṭhas, Ugras / Niṣādas, Dauṣyantas / Pāraśavas. Pratiloma children are Sūtas, Māgadhas, Āyogavas / Kṣattṛs, Vaidehas / "from women three classes above the man's, Cāṇḍālas". — [Olivelle, Gautama](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md)
- **Second grid (4.18–21):** "That is the opinion of some". It contains Mūrdhāvasikta, Dhīvara, Pulkasa, Bhṛjyakaṇṭha, Māhiṣya, Yavana and Karaṇa. — [Olivelle, Gautama](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md)
- **Status (4.25–28):** "Children born to parents in the reverse order of classes… are outside the Law, as also those born to a Śūdra woman. A child of a Śūdra man from a woman of a different class shall be treated like an outcaste, the one listed last being the vilest." — [Olivelle, Gautama](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md)
- **Mobility (4.22–23):** status can move by intermarriage over 7 generations, or 5 according to the Teachers. — [Olivelle, Gautama](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md)
- **Haradatta's reading:** Kane reports how Haradatta maps Gautama's names onto fathers and mothers. Ambaṣṭha is Kṣatriya × Vaiśya woman; Ugra is Vaiśya × Śūdra woman; Vaidehaka is Śūdra × Kṣatriya woman. Kane cites these as Gaut. IV.14–15, two less than Olivelle's 4.16–17. — [Kane HDhS II.1 ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)

**Baudhāyana (Olivelle 1.16.6–1.17.15; Kane and Bühler number this I.8–9)**
- **Two inconsistent derivations** of the same groups:
  - 1.16.9–12: Ambaṣṭha × Brahmin wife → Śvapāka; Ugra × Kṣatriya wife → Vaiṇa; Niṣāda × Vaiśya wife → Pulkasa; "the inverse" → Kukkuṭa.
  - 1.17.11–14: Ugra × Kṣattṛ mother → Śvapāka; Vaidehaka × Ambaṣṭha → Vaiṇa; Niṣāda × Śūdra → Pulkasa; Śūdra × Niṣāda → Kukkuṭa.
  — [Olivelle, Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)
- **Niṣāda (1.16.13–14):** a fifth-generation Niṣāda "rids himself of the Śūdra status, and one may perform his initiation". — [Olivelle, Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)
- **Caṇḍāla (1.17.7):** a Śūdra father and a Brahmin wife. — [Olivelle, Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)
- **No occupation or status marker** is given in the chapter itself. — [Olivelle, Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)

**Vasiṣṭha (18.1–10)**
- **Pratiloma names:** Śūdra × Brahmin woman → Cāṇḍāla; × Kṣatriya → Vaiṇa; × Vaiśya → Antyāvasāyin; Vaiśya × Brahmin → Rāmaka; × Kṣatriya → Pulkasa; Kṣatriya × Brahmin → Sūta. — [Olivelle, Vasiṣṭha](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/04_vasistha.md)
- **Hidden parentage (18.7):** "You can know by their actions all those who have been secretly conceived… in the inverse order of class." — [Olivelle, Vasiṣṭha](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/04_vasistha.md)
- **Pāraśava (18.9–10):** a Brahmin × Śūdra woman, "neither fully alive nor fully a corpse". — [Olivelle, Vasiṣṭha](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/04_vasistha.md)

**Manu 10 (Bühler)**
- **Caṇḍāla (10.12):** "From a Sudra are born an Ayogava, a Kshattri, and a Kandala, the lowest of men". Sanskrit: *caṇḍālaś cādhamo nṛṇām*. — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- **Assigned occupations (10.46–49):** to those "produced in consequence of a violation… occupations reprehended by the twice-born". The list:
  - Sūta: horses and chariots;
  - Ambaṣṭha: healing;
  - Vaidehaka: service of women;
  - Māgadha: trade;
  - Niṣāda: killing fish;
  - Āyogava: carpentry;
  - Meda, Andhra, Cuñcu, Madgu: slaughter of wild animals;
  - Kṣattṛ, Ugra, Pukkasa: animals living in holes;
  - Dhigvaṇa: leather;
  - Veṇa: drums.
  — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- **Caṇḍālas and Śvapacas (10.51–56):**
  - dwellings outside the village; *apapātra*; their wealth is dogs and donkeys;
  - "garments of the dead", broken dishes, iron ornaments; they must wander;
  - no walking in villages or towns at night; marks at the king's command;
  - they "shall carry out the corpses (of persons) who have no relatives", and "by the king's order they shall always execute the criminals".
  — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- **Secondary mixtures (10.32–39):** Sairandhra, Maitreyaka, Mārgava/Kaivarta (boatman), Kārāvara (leather), Andhra and Meda ("dwell outside the village"), Pāṇḍusopāka (cane), Āhiṇḍika, Sopāka ("sinful… ever despised by good men"), and Antyāvasāyin, a Caṇḍāla × Niṣāda woman, "employed in burial-grounds, and despised even by those excluded". — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- **Self-concealment (10.40):** "These races… may be known by their occupations, whether they conceal or openly show themselves." — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)

**Yājñavalkya (1.91–95, Sanskrit)**
- **Twelve primary mixed castes.** No occupations are given.
- **Caṇḍāla (1.93):** *śūdrāj jātas tu caṇḍālaḥ sarva-dharma-bahiṣ-kṛtaḥ* ("born of a Śūdra [from a Brahmin woman] is the Caṇḍāla, excluded from all dharma").
- **Verdict on unions (1.95):** *asat-santas tu vijñeyāḥ pratilomānulomajāḥ* ("pratiloma-born are bad, anuloma-born good").
— [Yājñavalkya, vishvAsa edition](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/yAJNavalkyaH/sarva-prastutiH/01_AchAraH/04_varNa-jAti-viveka-prakaraNam.md)

**Viṣṇu 16 (Jolly)**
- **Pratilomas (16.3):** "despised by the twice-born".
- **Occupations:** Āyogava, stage performance (16.8); Pukkasa, hunting (16.9); Māgadha, praising (16.10); Caṇḍāla, "executing criminals sentenced to death" (16.11); Vaidehaka, keeping women (16.12); Sūta, horses (16.13).
- **Caṇḍāla (16.14):** "must live out of the town, and their clothes must be the mantles of the deceased. In this their condition is different."
- **Self-concealment (16.17):** members "may be found out by their acts".
— [Viṣṇu 16](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/viShNuH/016.md)

**Nārada (strīpuṃsa 12.116, Sanskrit)**
- *dvyantaraḥ prātilomyena pāpiṣṭhaḥ sati saṅkare / cāṇḍālo jāyate śūdrād brāhmaṇī yatra muhyati*: the Caṇḍāla, born of a Śūdra from a Brahmin woman, is "the most sinful" of the mixtures.
- In this repository Jolly's English is misaligned with the Sanskrit by 1–3 verses.
— [Nārada 12](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/nAradaH/vyavahArapadAni/12_strIpuMsayogaH.md)

**Arthaśāstra 3.7 (via Kane)**
- Gives the standard pratilomas. Pulkasa is Niṣāda × Ugra woman; Śvapāka is Ugra × Kṣattṛ woman.
- *śūdradharmāṇo vā anyatra caṇḍālebhyaḥ*: all are of Śūdra dharma "except Caṇḍālas". QUOTED.
— [Kane HDhS II.1 ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)

**Kane's survey of variants (QUOTED)**
- Āyogava is a Śūdra × Vaiśya woman in Gautama, Manu, Kauṭilya and Yāj, but a Vaiśya × Kṣatriya woman in Baudhāyana. Its occupation is carpentry in Manu, weaving or bronze in Uśanas, and the stage in Viṣṇu.
- Pulkasa has at least four parentages, and in Uśanas he makes liquor.
- Vaidehaka tends cattle in Uśanas and Vaikhānasa but guards women in Manu.
— [Kane HDhS II.1 ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)

### Inferences
- In my dataset, 11 of the 14 castes attested ≥ 3 times have conflicting parentages; the mean agreement with the modal parentage is 0.70.
- Across Manu and Viṣṇu, all 6 castes with occupations in both keep the same pathogen-contact level. Two of the six have different parentages.
- The texts are therefore more consistent about *what a group does and how low it is* than about *where it came from*. Together with "known by their occupations/acts" (Manu 10.40; Viṣṇu 16.17; Vas. 18.7), this suggests the genealogies are a classificatory rationalisation fitted onto existing groups. It does not suggest they are a record of how the groups arose.

### Gaps
- Arthaśāstra 3.7 was not read directly; book 3 is absent from DCS and Kangle is not mirrored.
- Kane's Kṣattṛ entry for Kauṭilya was truncated, so that parentage is UNVERIFIED.
- Uśanas and Vaikhānasa, the late texts with the richest occupational lists, were not coded.
- The Mitākṣarā and other commentaries on occupations, e.g. Sopāka's *mūlavyasana*, were not consulted.

## Q2. Which variable better predicts textual status, occupation-pathogen contact (H_occ) or pratiloma birth and varṇa gap (H_end)?

### Takeaway
Within the texts, status tracks occupation and not pratiloma birth. Kendall τ = 0.47, Holm p = 0.040, versus τ = 0.16, p = 0.46. But the result rests on three groups (Caṇḍāla, Śvapāka, Antyāvasāyin) whose occupations Manu assigns. H_end "wins" only when the texts' blanket condemnations of pratilomas are counted as status, which is circular.

### Cited Findings
All numbers come from this session's analysis of the datasets built from the passages in Q1. Code and output are in [textual_results.md](textual_results.md) and [textual_results_raw.txt](textual_results_raw.txt); the passages are in the [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md) and [Olivelle Dharmasūtras](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md) sources.

**Primary tests (caste level)**

| Test | n | Estimate | Permutation p | Holm p | Other |
|---|---|---|---|---|---|
| P1 H_occ: τ_b(status, contact) | 24 | 0.466 | 0.013 (200k) | 0.040 | bootstrap 95% CI [0.10, 0.74]; MDE τ ≈ 0.41 |
| P2 H_end: τ_b(status, end_index) | 20 | 0.159 | 0.46 | 0.46 | CI [−0.32, 0.61]; MDE ≈ 0.45 |
| P3 Fisher: lowest vs contact = 2 | 24 | 3/6 vs 0/18 | 0.0099 | 0.040 | |
| P4 Fisher: lowest vs pratiloma | 37 | 2/9 vs 1/28 | 0.14 | 0.28 | |

**Model comparison** (common subset n = 9; ordinal logit):

| Model | Akaike weight |
|---|---|
| M_occ | 0.65 |
| M_end | 0.10 |
| M_joint | 0.25 (separated) |

Vuong test: z = 0.74, p = 0.46, so the models are not distinguishable.

**Text level** (cluster-robust SEs by caste):
- contact: β = 0.57, p = 0.002.
- pratiloma: β = 0.42, p = 0.14; gap: β = 0.40, p = 0.14. Adding text fixed effects leaves these unchanged.

**Circularity check (S1):** if the generic class markers count as status ("pratilomas are outside the Law / despised / bad", Gautama 4.25, Viṣṇu 16.3, Yāj 1.95), H_end becomes significant (τ = 0.49, Holm p = 0.048) and H_occ vanishes (τ = 0.13).

**Influence:**
- Dropping the Caṇḍāla: H_occ τ = 0.41 (raw p = 0.038); H_end τ = −0.07.
- Also dropping the Śvapāka: H_occ τ = 0.33 (p = 0.12).

**Robustness:** P1 holds under these sensitivity specifications:
- S2: secondary mixtures included;
- S3a: medicine coded 0;
- S4: minimum occupation code;
- S6: Manu only;
- S7: VERIFIED rows only.

It weakens to Holm p ≈ 0.06–0.08 under:
- S3b: medicine coded 2;
- S5: inferred occupation dropped;
- S8: chapter-only status.

### Inferences
- **No caste-specific degradation for pratilomas.** Outside the Caṇḍāla, pratiloma groups (Sūta, Māgadha, Vaidehaka, Kṣattṛ, Rāmaka) carry *no* caste-specific degradation markers, and some anuloma groups do. Examples: the Ugra, "ferocious… delighting in cruelty" (Manu 10.9); the Pāraśava, "neither fully alive nor fully a corpse" (Vas. 18.10).
  - So the textual pattern does not support "the forbidden union itself makes untouchables" as a general rule.
  - It supports "the most extreme forbidden union is mapped onto the group that is already lowest".
- **Ambedkar's 1916 endogamy argument predicts a structure, not a ranking.** It is about how endogamy creates closed groups. The lists support the structure: Manu 10.53 says Caṇḍālas marry "with their equals", and Viṣṇu 16.15 says all mixed castes marry only among themselves. They do not support pratiloma birth as the general driver of untouchability.

### Gaps
- n is tiny: 24 castes with occupation, 20 with primary parentage, 9 with both.
- Occupations come almost entirely from one textual lineage, Manu → Viṣṇu, so they are not independent evidence.
- Status markers outside the mixed-caste chapters were searched more thoroughly for the five Dataset-B groups. This is an asymmetry, partly handled by sensitivity S8.
- No inter-rater coding; one coder applied all rules.

## Q3. Chronology: were Caṇḍālas first defined by birth, occupation or impurity?

### Takeaway
In surviving texts the order is:
1. Birth/karmic status first (Chāndogya Upaniṣad).
2. Then, together, the impurity rules (Āpastamba, Gautama) and the pratiloma-parentage theory (Gautama, Baudhāyana).
3. Then residential segregation (Arthaśāstra 2.4, Manu).
4. Occupational assignment last: corpses and executions (Manu 10.55–56; Viṣṇu 16.11).

This order holds under both the earliest and the latest dates for each text.

### Cited Findings
- **Vedic names only.** Kane (prior-session notes): early Vedic texts name the carmamṇa, Caṇḍāla and Paulkasa, "But there is no indication in these passages whether these, even if they formed castes, were at all untouchables." VS 30 was not read; QUOTED. — [Kane, Untouchability](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)
- **BĀU 4.3.22** (DCS Sanskrit) uses the Caṇḍāla only as a social category: *cāṇḍālo 'caṇḍālaḥ paulkaso 'paulkasaḥ śramaṇo 'śramaṇaḥ*. In deep sleep, distinctions dissolve. VERIFIED. — [DCS corpus](https://github.com/OliverHellwig/sanskrit/tree/master/dcs/data/conllu/files)
- **ChU 5.10.7** (DCS Sanskrit): those of "stinking conduct" (*kapūya-caraṇāḥ*) enter a "stinking womb": a dog's, a pig's or a Caṇḍāla's (*śva-yoniṃ… sūkara-yoniṃ… caṇḍāla-yoniṃ*). This is the first statement of Caṇḍāla status as birth, a karmic birth. It has no contact rule and no occupation. VERIFIED. — [DCS corpus](https://github.com/OliverHellwig/sanskrit/tree/master/dcs/data/conllu/files)
- **AN 4.85** (Pali root text): rebirth "in a low family (*nīce kule*): *caṇḍālakule vā venakule vā nesādakule vā rathakārakule vā pukkusakule vā*, poor, with little food or drink". It gives no occupation and no impurity.
  - Sujato's English "corpse-workers… scavengers" is a translator's gloss.
  - VERIFIED. — [AN 4.85 Pali](https://github.com/suttacentral/bilara-data/blob/published/root/pli/ms/sutta/an/an4/an4.85_root-pli-ms.json); [Sujato transl.](https://github.com/suttacentral/bilara-data/blob/published/translation/en/sujato/sutta/an/an4/an4.85_translation-en-sujato.json)
- **Snp 1.7 (Vasala Sutta):** "*Caṇḍālaputto sopāko, Mātaṅgo iti vissuto*". A Caṇḍāla's son attained renown. VERIFIED segment. — [Snp 1.7](https://github.com/suttacentral/bilara-data/blob/published/root/pli/ms/sutta/kn/snp/vagga1/snp1.7_root-pli-ms.json)
- **Āpastamba 2.2.6–8:**
  - A Brahmin thief or heinous sinner "is born here again… a Brahmin as a Cāṇḍāla, a Kṣatriya as a Paulkasa, and a Vaiśya as a Vaiṇa".
  - "As it is a sin to touch a Cāṇḍāla, so is it to speak to or to look at one."
  - Kane notes Āpastamba "is entirely silent about anuloma and pratiloma castes".
  — [Olivelle, Āpastamba](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/01_apastamba.md); [Kane ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)
- **Gautama's contact rules:**
  - 14.30: touching a Cāṇḍāla → bathe with clothes on.
  - 15.24: an ancestral offering is ruined if seen by a dog, a Cāṇḍāla or an outcaste.
  - 16.19: recitation stops when a Cāṇḍāla is in the village.
  — [Olivelle, Gautama](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md)
- **Baudhāyana's contact rules:**
  - 1.9.5 and 1.11.36: touching → bath.
  - 1.9.7: seats, beds, boats and roads touched by Caṇḍālas "are purified by just the wind".
  - 2.4.13: penance for sex with a Caṇḍāla woman.
  — [Olivelle, Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)
- **Vasiṣṭha's contact rules:**
  - 23.33: touching → bath.
  - 23.34: on hearing a Caṇḍāla's sound, sit silent and fast three days.
  - 20.17: eating a Caṇḍāla's food → re-initiation.
  — [Olivelle, Vasiṣṭha](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/04_vasistha.md)
- **Arthaśāstra 2.4.23** (DCS Sanskrit): *pāṣaṇḍacaṇḍālānāṃ śmaśānānte vāsaḥ*, "heretics and Caṇḍālas live at the edge of the cremation ground". This is residence, not an assigned occupation. VERIFIED. — [DCS corpus](https://github.com/OliverHellwig/sanskrit/tree/master/dcs/data/conllu/files)
- **Manu 10.55–56:** the first text in the dataset to give Caṇḍālas work: carrying unclaimed corpses and executing criminals. — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- **Viṣṇu 16.11:** the Caṇḍāla's livelihood is to execute criminals. — [Viṣṇu 16](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/viShNuH/016.md)
- **Manu 5.131** (Sanskrit): meat of an animal killed "by Caṇḍālas and other Dasyus" is pure (*caṇḍālādyaiś ca dasyubhiḥ*). VERIFIED. — [Manu Sanskrit, GRETIL via Hellwig](https://github.com/OliverHellwig/sanskrit/tree/master/corpus/GRETIL)
- **Dating:**
  - Kane's tentative dates are "Gautama 600–400, Āpastamba 450–350, Baudhāyana 500–200, and Vasiṣṭha 300–100, all BCE".
  - Olivelle narrows the three earlier texts to "from the beginning of the third to the middle of the second centuries BCE", with Vasiṣṭha "closer to the beginning of the common era".
  — [Olivelle intro](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/00_frontmatter_intro.md)
- **Faxian (c. 400 CE), UNVERIFIED.** A search summary of Legge's translation: Caṇḍālas live apart, are the only people who hunt and sell flesh, and strike wood on entering a city or market so others avoid them. — [Gutenberg Legge (blocked here)](https://gutenberg.org/files/64535/old/64535-h/64535-h.htm)
- **Xuanzang (Beal), UNVERIFIED.** A search summary: butchers, fishers, dancers, executioners and scavengers live outside the city and keep to the left of the road. The bracketed "[untouchables]" in reprints is an editorial gloss. — [Silk Road texts page (blocked here)](https://depts.washington.edu/silkroad/texts/xuanzang.html)

### Inferences
- **The Caṇḍāla's birth status predates any surviving assignment of polluting work by several centuries.** The earliest corpse/execution assignment is Manu, c. 2nd c. CE (range −200 to +300). The karmic birth status (ChU) and the touch, speech, sight and food rules (Āpastamba, Gautama; −600 to −150) come first.
- **The textual record therefore runs opposite to the "pathogen-handling caused untouchability" story.** Manu itself frames occupations as what the base-born "shall subsist by" (10.46).
- **Several early rules are not contagion-like:**
  - sight and sound pollution (Gaut. 15.24; Vas. 23.34; Āp. 2.2.8);
  - wind-purification of touched objects (Baudh. 1.9.7);
  - Caṇḍāla-killed meat declared pure (Manu 5.131).
- **Caution:** non-attestation is not non-existence. Corpse or execution work could have preceded Manu in practice. The Pali gloss tradition and Kane's Vedic list (where the Caṇḍāla sits among occupational names) leave that open.

### Gaps
- VS 30, TB 3.4 and the Jātakas (Mātaṅga, Citta-Sambhūta) were not read. The Mātaṅga Jātaka's sight-pollution episode is UNVERIFIED.
- Absolute dates of every text are uncertain by centuries.
- The Mahābhārata attestations (Anuśāsana 48, 29.17; Śānti 141) are QUOTED via Kane only.

## Q4. Do the texts state the causal direction, and how bad is the circularity?

### Takeaway
The texts make parentage the *defining* fact. Manu 10.12 names the Caṇḍāla "lowest of men" in the very verse that gives his parentage, before 10.51–56 assigns corpse and execution work. Yet the same texts treat occupation as the *observable* by which hidden parentage is inferred. Because one set of authors wrote parentage, occupation and status, the datasets measure the authors' theory of status, not history.

### Cited Findings
- **Status attaches at birth.** Manu 10.12 gives "Kandala, the lowest of men" in the parentage verse, and 10.16 and 10.26 repeat the phrase. The corpse and execution duties appear only at 10.55–56. — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- **Occupation as observable sign:** Manu 10.40, Viṣṇu 16.17 and Vas. 18.7 all say mixed castes are known by their occupations or acts. — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md); [Viṣṇu 16](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/viShNuH/016.md); [Vasiṣṭha](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/04_vasistha.md)
- **Seed over field (Manu 10.70–72):** "hence the seed is declared to be more important". — [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- **Other routes to Caṇḍāla status (Kane, QUOTED):**
  - Veda-Vyāsa lists three kinds of Caṇḍāla: a Śūdra's son by a Brahmin woman, the son of an unmarried woman, and the child of a sagotra union.
  - Yama adds the child of an ascetic who returned to household life.
  - So "Caṇḍāla" was also a stigma category for any forbidden birth, not only pratiloma.
  — [Kane HDhS II.1 ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)
- **Medieval antyaja/antyāvasāyin lists (Kane, QUOTED):**
  - Atri 199 names seven antyajas, mostly occupational: washerman, leather-worker, dancer, bamboo-worker, fisherman, Meda, Bhilla.
  - The Mitākṣarā calls a lower group of seven "antyāvasāyins": Caṇḍāla, Śvapaca, Kṣattṛ, Sūta, Vaidehika, Māgadha, Āyogava.
  - Four of those seven (Kṣattṛ, Sūta, Vaidehika, Māgadha) carry *no* polluting occupation in Manu but *are* pratilomas.
  — [Kane HDhS II.1 ch. II](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/02_varNa.md)

### Inferences
- **A later, birth-based widening.** The Mitākṣarā's antyāvasāyin list (c. 12th c., per Kane) is the clearest textual case where *pratiloma birth alone*, with no polluting work, puts groups among the lowest. That is a later, birth-based widening.
- **Atri's list points the other way.** It is a later, occupation-based widening.
- **Both mechanisms appear, at different periods and in different authors.** Neither is the single "origin".

### Gaps
- The Mitākṣarā and Atri were not read directly.
- The date and context of Veda-Vyāsa and Yama were not checked.

## Q5. Secondary literature (Jha 1975; R.S. Sharma; Olivelle 1998; Ambedkar)

### Takeaway
Most of the secondary literature could not be read from this container. A search confirmed only the bibliographic details of Vivekanand Jha's work.

### Cited Findings
- Jha's works on this topic:
  - "From Tribe to Untouchable: The Case of Nishadas" (1958);
  - "Varnasankara in the Dharma Sutras: Theory and Practice" (1970);
  - "Stages in the History of Untouchables" (1975);
  - "Candala and the Origin of Untouchability" (1986–87).
  — [Round Table India](https://roundtableindia.co.in/?p=15657)
- The 1975 essay is reprinted at pp. 62–82 of Jha's collected *Candalas* (Primus, 2017). — [Primus Books](https://primusbooks.com/?p=10294)
- A secondary report (not verified) says Jha dismissed Ambedkar's theory of the origin of untouchability as the work of a partisan political leader. — [Round Table India](https://roundtableindia.co.in/?p=15657)

### Inferences
- From its title, Jha's "From Tribe to Untouchable: The Case of Nishadas" argues a tribe → occupation → untouchable path. That would align with the Niṣāda's upward-mobility clause in Baudhāyana 1.16.13–14 and its fishing occupation in Manu 10.48. **This is unverified and inferred from the title only.**

### Gaps
- Not read:
  - Jha 1975 (Indian Historical Review volume and issue not found);
  - R.S. Sharma, *Śūdras in Ancient India*;
  - Olivelle 1998, "Caste and purity" (Contributions to Indian Sociology);
  - Ambedkar, BAWS vol. 7.
- None was reachable (archive.org and publisher sites are blocked). Their arguments must not be attributed from these notes.
- A 2026 NLS working paper, "Caṇḍala–Brāhmaṇa Pair and the History of Untouchability", appeared in search but was not read. — [NLS PDF](https://www.nls.ac.in/wp-content/uploads/2026/07/8-july-26_Caṇḍala–Brahmaṇa-Pair-and-the-History-of-Untouchability-1.pdf)
