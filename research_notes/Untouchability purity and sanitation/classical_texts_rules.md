# Classical and medieval Sanskrit normative texts on purity, pollution and purification: hygiene content, caste differentiation, and whether a low-caste person could be purified

**Sources and verification conventions.** Most of the original target sites were blocked from this container: sacred-texts.com, wisdomlib.org, GRETIL, archive.org, gutenberg.org, Wikisource and depts.washington.edu. The primary texts were instead read from two public GitHub repositories, which hold full digitised texts:
- **vishvAsa/kalpantaram** (branch `content`). It contains:
  - Kane, *History of Dharmaśāstra* (HDhS), all volumes;
  - Manusmṛti with Bühler's SBE 25 translation, Gaṅgānātha Jha's translation and Medhātithi's commentary, verse by verse;
  - Olivelle's *Dharmasūtras* (Oxford World's Classics, 1999), complete, with his explanatory notes.
- **OliverHellwig/sanskrit** (branch `master`): the Vedic Prose Corpus Sanskrit text of the Āpastamba Dharmasūtra (Bühler's edition).

Tags used below:
- **VERIFIED**: I read the primary text, a scholarly translation, or both this session.
- **VERIFIED-SECONDARY**: I saw the item only as quoted or paraphrased in Kane. Kane gives the Sanskrit in his footnotes.
- **PARTIAL**: seen only in search-engine snippets.
- **UNVERIFIED**: from memory.

Key base URLs:
- Manu ch. 5: https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/05.md (the other chapters are in the same folder: `10.md`, `11.md`, `04/…`, `03/…`)
- Olivelle, Āpastamba: https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/01_apastamba.md (Gautama, Baudhāyana and Vasiṣṭha are in `02_gautama.md`, `03_baudhayana.md`, `04_vasistha.md`)
- Kane, "Untouchability" (HDhS II.1 ch. IV, pp. 165–179): https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md
- Kane, "Bhojana" (HDhS II.2 ch. XXII): https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p2/22_Bhojana.md
- Kane, "Upanayana" (Devala and the vrātyastoma): https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/07_Upanayana.md
- Kane, "Śuddhi" (HDhS IV): https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v4/2_antyeShTi_Ashaucha_shuddhi/08_shuddhi.md
- Āpastamba Sanskrit: https://github.com/OliverHellwig/sanskrit/blob/master/corpus/VPC/Dharmasutra%20texts/%C4%80pDhS.txt

**Numbering cautions.**
- **Manu.** The vishvAsa edition uses the vulgate numbering, the same as Bühler's and Jha's. Medhātithi's numbering usually runs one lower: Manu 5.83 is Medhātithi 5.82, and 5.129 is Medhātithi 5.127. I did not check Olivelle's 2005 critical edition of Manu, so its numbering may differ (UNVERIFIED).
- **Āpastamba.** Bühler cites by praśna.paṭala.khaṇḍa.sūtra; Olivelle and the Vedic Prose Corpus drop the paṭala. So Bühler II.2.3.4 = Olivelle 2.3.4, and Bühler II.1.2.8 = Olivelle 2.2.8.
- **Baudhāyana.** References are to Olivelle's numbering.

**Companion file.** The CSV `pollution_rules_catalogue.csv` in this folder has 90 coded rules.

---

## Q1. Personal hygiene (śauca) rules: did minimum standards exist, and were they caste-differentiated or āśrama-differentiated?

### Takeaway
Yes, there were explicit minimum standards for bodily and household cleanliness:
- earth and water after excretion, with counted applications;
- rinsing the mouth (ācamana) before meals and after sleeping, sneezing or spitting;
- material-specific cleaning of objects, ending when smell and stain are gone;
- a list of twelve polluting bodily discharges.

The quantity is scaled by stage of life (āśrama), not caste: double for students, triple for forest hermits, quadruple for ascetics. Where caste does enter, the requirement for Śūdras and women is *reduced* (one sip instead of three). That is the opposite of what a hygienic model would predict if these groups were thought to carry contamination. The same chapter declares flies, shadows, an artisan's hand and goods for sale "always pure".

### Cited Findings
**Cleaning after excretion**
- Manu 5.134–136 (Bühler): "In order to cleanse (the organs) by which urine and faeces are ejected, earth and water must be used, as they may be required…" The counts are "one (application of) earth" on the penis, three on the anus, ten on the left hand alone, and seven on both hands. Sanskrit: *ekā liṅge gude tisras tathaikatra kare daśa / ubhayoḥ sapta dātavyā mṛdaḥ*. VERIFIED. [Manu 5 (Bühler/Jha/Skt)](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/05.md)
- Manu 5.137 (Bühler): "Such is the purification ordained for householders; (it shall be) double for students, treble for hermits, but quadruple for ascetics." Sanskrit: *etac chaucaṃ gṛhasthānāṃ dviguṇaṃ brahmacāriṇām / triguṇaṃ syād vanasthānāṃ yatīnāṃ tu caturguṇam*. VERIFIED: the multiplier is by āśrama, not caste. [Manu 5](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/05.md)
- Vasiṣṭha 6.17–19 (Olivelle) has a variant count and adds a cross-contamination rule. Do not take earth from under water, a temple, an anthill, a rat-mound, "and earth left behind by someone after his purification". The counts are: penis 1; left hand 3; both hands 2; anus 5; left hand 10; both hands 7. The same multipliers apply: twice for students, three times for hermits, four times for ascetics. VERIFIED. [Olivelle, Vasiṣṭha](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/04_vasistha.md)

**Bodily discharges**
- Manu 5.135 lists the twelve bodily impurities (malas): "Oily exudations, semen, blood, (the fatty substance of the) brain, urine, faeces, the mucus of the nose, ear-wax, phlegm, tears, the rheum of the eyes, and sweat" (Bühler). VERIFIED. [Manu 5](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/05.md)
- Manu 5.132: openings above the navel are pure, those below are impure, "as well as excretions that fall from the body". VERIFIED. Baudhāyana 1.10.18–19 grounds the same idea in a Vedic text (TS 6.1.3.4): "A man's body is clean above the navel and unclean below the navel". VERIFIED. [Olivelle, Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)

**Rinsing the mouth (ācamana): caste-reduced**
- Manu 5.138–139 (Bühler): sip water after voiding urine or faeces, before reciting the Veda, and "always before he takes food". "Let him who desires bodily purity first sip water three times, and then twice wipe his mouth; but a woman and a Sudra (shall perform each act) once (only)." Sanskrit: *strī śūdras tu sakṛt sakṛt*. VERIFIED. [Manu 5](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/05.md)
- Manu 5.145: sip water "after sleeping, sneezing, eating, spitting, telling untruths, and drinking water". VERIFIED.
- Manu 5.144: "He who has vomited or purged shall bathe, and afterwards eat clarified butter." VERIFIED.

**Hygiene prescribed for Śūdras themselves**
- Manu 5.140 (Bühler): "Sudras who live according to the law, shall each month shave (their heads); their mode of purification (shall be) the same as that of Vaisyas, and their food the fragments of an Aryan's meal." VERIFIED. [Manu 5](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/05.md)
- Baudhāyana 1.10.20 (Olivelle): "Śūdras employed by Āryas should shave their hair and cut their nails every fortnight or every month and follow the Ārya mode of sipping water." VERIFIED. [Olivelle, Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)

**Cleaning objects, with an empirical endpoint** (Manu 5.111–126, Bühler, all VERIFIED)
- Metals, gems and stone: ashes, earth and water.
- Copper, iron, brass, pewter, tin and lead: "alkaline (substances), acids or water".
- Ladles, winnowing basket, pestle and mortar: hot water.
- Wood: planing.
- Clay vessels: a second firing. However, "An earthen vessel which has been defiled by spirituous liquor, urine, ordure, saliva, pus or blood cannot be purified by another burning" (5.123).
- Textiles: silk and wool with alkaline earth; blankets with Ariṣṭa (soapberry); linen with yellow-mustard paste.
- A house: sweeping and smearing.
- Land: sweeping, smearing, sprinkling, scraping, and letting cows stay on it.
- Endpoint (5.126): "As long as the (foul) smell does not leave an (object) defiled by impure substances, and the stain caused by them (does not disappear), so long must earth and water be applied."
- Gautama 1.42–44 (Olivelle) states the same principle: purification "consists in removing their stains and smell by washing first with water and then with earth and water". This applies also when urine, excrement or semen falls on a person, or when one is stained with food remnants. Olivelle's note: "soft earth, as well as other substances such as ash and cowdung, were used with water as cleansing agents, much like soap powders today." VERIFIED. [Olivelle, Gautama](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md)

**Water and food**
- Manu 5.128 (Bühler) gives a test for water: water "sufficient (in quantity) in order to slake the thirst of a cow, possessing the (proper) smell, colour, and taste, and unmixed with impure substances, is pure, if it is collected on (pure) ground". VERIFIED.
- Manu 5.125 identifies real contamination routes but prescribes a remedy that would not work. "(Food) which has been pecked at by birds, smelt at by cows, touched (with the foot), sneezed on, or defiled by hair or insects, becomes pure by scattering earth (over it)." VERIFIED.

**Things declared always pure (exemptions)**
- Manu 5.129 (Bühler): "The hand of an artisan is always pure, so is (every vendible commodity) exposed for sale in the market, and food obtained by begging which a student holds (in his hand) is always fit for use; that is a settled rule." Sanskrit: *nityaṃ śuddhaḥ kāruhastaḥ paṇye yac ca prasāritam*. VERIFIED.
- Manu 5.130: "The mouth of a woman is always pure, likewise a bird when he causes a fruit to fall; a calf is pure on the flowing of the milk, and a dog when he catches a deer." VERIFIED.
- Manu 5.131: "the flesh (of an animal) killed by dogs is pure, likewise (that) of a (beast) slain by carnivorous (animals) or by men of low caste (Dasyu), such as Kandalas." VERIFIED.
- Manu 5.133 (Bühler): "Flies, drops of water, a shadow, a cow, a horse, the rays of the sun, dust, earth, the wind, and fire one must know to be pure to the touch." Sanskrit: *makṣikā vipruṣaś chāyā gaur aśvaḥ sūryaraśmayaḥ / rajo bhūr vāyur agniś ca sparśe medhyāni nirdiśet*. VERIFIED. Kane notes Viṣṇu 23.52 and Yāj. 1.198 as near-parallels. [Kane, Untouchability](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)
- Gautama 2.1–3 (Olivelle): before initiation a child may void urine and excrement whenever he has the urge; only wiping, washing and sprinkling apply to him, "and no one is made impure by his touch." VERIFIED.

**The text itself ranks moral purity above physical purity**
- Manu 5.106 (Bühler): "Among all modes of purification, purity in (the acquisition of) wealth is declared to be the best; for he is pure who gains wealth with clean hands, not he who purifies himself with earth and water." VERIFIED.
- Manu 5.109: "The body is cleansed by water, the internal organ is purified by truthfulness…" VERIFIED.

### Inferences
- The śauca chapter contains genuine, specific hygiene content:
  - hand-cleansing after defecation with an abrasive;
  - not reusing earth someone else has used;
  - washing before eating and after sneezing or spitting;
  - heat, alkali, acid, saponin (soapberry) and abrasion for objects;
  - discarding porous pots soiled with body fluids;
  - a functional endpoint ("until smell and stain are gone").
  Gautama 1.42–44 and Manu 5.126 are the closest thing to an operational hygiene standard in the corpus.
- The standards are not caste-graded in the hygienic direction.
  - Counted earth applications scale by āśrama, i.e. with how much ascetic discipline is expected, not with exposure.
  - The only caste-specific bodily rules are *lighter* for Śūdras and women (Manu 5.139), or are grooming rules Śūdras must follow to be fit for service (Manu 5.140; Baudhāyana 1.10.20).
  - A hygiene-based theory of untouchability would predict stricter washing demanded of those deemed contaminating. The texts do the reverse for ācamana, while still holding the high-caste person polluted by their touch.
- Several exemptions contradict a germ logic: the artisan's hand, goods for sale, the uninitiated child's touch, and, starkly, **flies** (Manu 5.133), which are mechanical vectors of enteric pathogens. The exemptions follow economic and ritual necessity: markets and crafts must work, and children are pre-ritual persons.

### Gaps
- I did not see Bühler's SBE 2 and SBE 14 translations of Āpastamba, Gautama, Baudhāyana and Vasiṣṭha this session; Olivelle 1999 was used instead.
- I did not see Yājñavalkya's ācārādhyāya verses on śauca (1.16–17, 1.182–197) directly. Kane is the source for Yāj. 1.194 and 1.197.
- Olivelle's 2005 critical edition of Manu (readings and numbering) was not checked.

---

## Q2. Caste-differentiated impurity periods (birth and death) and impurity triggered by news

### Takeaway
Death and birth impurity periods are explicitly graded by varṇa, and the lower the varṇa, the longer the period. However, the four main texts give **different numbers** for Kṣatriyas and Vaiśyas, so the values were not calibrated against anything observed. Impurity can also be triggered by **news** of a distant death. That rules out any contagion model: the impurity follows kinship and knowledge, not exposure.

### Cited Findings
- **Manu 5.83** (Bühler): "A Brahmana shall be pure after ten days, a Kshatriya after twelve, a Vaisya after fifteen, and a Sudra is purified after a month." Sanskrit: *śuddhyed vipro daśāhena dvādaśāhena bhūmipaḥ / vaiśyaḥ pañcadaśāhena śūdro māsena śudhyati*. This is Medhātithi's 5.82. VERIFIED. [Manu 5](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/05.md)
- **Gautama 14.1–5** (Olivelle): ten days for those of the same ancestry; Kṣatriyas eleven days; Vaiśyas twelve days, "or, according to some, for a fortnight"; Śūdras a month. VERIFIED. [Olivelle, Gautama](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/02_gautama.md)
- **Vasiṣṭha 4.27–30** (Olivelle): Brahmin ten days, Kṣatriya fifteen, Vaiśya twenty, Śūdra a month. VERIFIED. [Olivelle, Vasiṣṭha](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/04_vasistha.md)
- Manu 5.59 (Bühler): among sapiṇḍas, death impurity lasts "ten days, (or) until the bones have been collected, (or) three days or one day only". These alternatives exist even for the same caste. VERIFIED.
- Manu 5.64: "Those who have touched a corpse are purified after one day and night (added to) three periods of three days; those who give libations of water, after three days." VERIFIED.
- **Manu 5.75–77** (Bühler), on remote deaths:
  - Hearing, within the ten days, of a relative's death "in a distant country": "impure for the remainder of the period of ten (days and) nights only".
  - Hearing after ten days: three nights.
  - Hearing after a year: "pure merely by bathing".
  - Hearing of a relative's death or a son's birth after the ten days: bathing "dressed in his garments" (5.77).
  VERIFIED.
- Manu 5.99: at the end of impurity a Brahmin touches water, a Kṣatriya his mount and weapons, a Vaiśya his goad or reins, and a Śūdra his staff. VERIFIED.
- Manu 5.92: a dead Śūdra is carried out by the southern town gate, the twice-born by the western, northern or eastern gates. VERIFIED.
- Manu 5.104: do not let a Śūdra carry a dead Brahmin when men of his own caste are available, "for that burnt-offering which is defiled by a Sudra's touch is detrimental to (the deceased's passage to) heaven." VERIFIED.
- Parāśara 3.43–46 and the Kūrma Purāṇa (per Kane) set the penalty for a Brahmin who follows a corpse by the caste of the dead:
  - a Kṣatriya: one day of impurity plus pañcagavya;
  - a Vaiśya: two days plus six breath-controls;
  - a Śūdra: three days plus a bath in a river flowing to the sea, 100 breath-controls and ghee.
  VERIFIED-SECONDARY. [Kane, Śuddhi](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v4/2_antyeShTi_Ashaucha_shuddhi/08_shuddhi.md)

### Inferences
- Under a quarantine logic, the length of isolation would depend on the pathogen's incubation and infectious periods. It would be the same for every household exposed to the same disease, and would vary with the *cause* of death. The texts do the opposite on every count:
  - the period depends on the caste of the household, and in Parāśara on the caste of the corpse;
  - it does not depend on the cause of death;
  - it is triggered by news, with no exposure at all;
  - its values for Kṣatriya and Vaiśya are inconsistent across Manu, Gautama and Vasiṣṭha (Kṣatriya: 12, 11, 15 days; Vaiśya: 15, 12 or 15, 20 days).
- There is a defensible kernel: corpse handling is a real exposure route, and the texts single it out (Manu 5.64, 5.85, 5.87). Manu 5.87 even grades a fatty fresh bone (bath) above a dry bone (sip water), which tracks decay hazard. The caste gradient is layered on top and has no physical rationale.

### Gaps
- I did not search for an explicit epidemic-related (e.g. "maraka", "upasarga") suspension or extension of āśauca. Kane's āśauca chapter discusses exceptions (e.g. for kings, physicians, artisans), but I did not extract them.

---

## Q3. Contact with Caṇḍālas: what the high-caste person must do, and whether any text lets a low-caste person be individually purified

### Takeaway
Every remedy for Caṇḍāla contact in the texts examined is performed by the high-caste person who was touched, spoken to, seen, approached or shadowed. Remedies for speech and sight are non-physical (speaking to a Brahmin, looking at the stars, mantras). I found no text that lets a person who is a Caṇḍāla by birth become touchable by any purification. By contrast:
- impurity acquired by events (death, birth, menstruation, contact) or by sin (the patita) is removable by bath, time or penance (Q8);
- Śūdras, though not Caṇḍālas, could be made fit for specific contact by grooming rules (Q4).

Over time the triggers multiplied: touch, then speech and sight, then shadow, then distance thresholds of up to 16 cubits. Penal law also punished the Caṇḍāla for deliberate touch.

### Cited Findings
**Remedies performed by the person touched**
- **Āpastamba 2.2.8–9** (Olivelle; Bühler II.1.2.8–9): "As it is a sin to touch a Cāṇḍāla, so is it to speak to or to look at one. These are the expiations for such offences: for touching, submerging completely in water; for speaking, speaking to a Brahmin; for looking, looking at the heavenly lights." VERIFIED. [Olivelle, Āpastamba](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/01_apastamba.md)
  - Kane n.398 gives the Sanskrit: *yathā cāṇḍālopasparśane saṃbhāṣāyāṃ darśane ca doṣas tatra prāyaścittam / avagāhanam apām upasparśane saṃbhāṣāyāṃ brāhmaṇasaṃbhāṣaṇaṃ darśane jyotiṣāṃ darśanam*. VERIFIED. [Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)
  - The immediately preceding sūtras (2.2.6–7) explain Caṇḍāla birth as karmic: a Brahmin thief or heinous sinner is reborn "as a Cāṇḍāla". VERIFIED.
- **Manu 5.85** (Bühler): "When he has touched a Kandala, a menstruating woman, an outcast, a woman in childbed, a corpse, or one who has touched a (corpse), he becomes pure by bathing." The Sanskrit word is *divākīrti*, which the commentators gloss as Caṇḍāla. VERIFIED.
  - Medhātithi on this verse says the barber is not meant, "because he is touchable and his food may be eaten" (Kane n.402). VERIFIED-SECONDARY.
- Manu 5.86: on seeing anything impure, sip water and mutter the solar and Pāvamānī verses. VERIFIED.
- Gautama 14.30–32 (Olivelle): touching an outcaste, Cāṇḍāla, a woman who has just given birth or is menstruating, a corpse, or one who has touched these: "he becomes purified by bathing with his clothes on". The same applies after going behind a corpse or touching a dog. VERIFIED.

**Proximity and sight rules**
- Āpastamba 1.9.14–15: Vedic recitation is suspended "in a village in which there is a corpse or a Cāṇḍāla". VERIFIED.
- Gautama 16.19: recitation is suspended "when there is a foul smell; when there is a corpse or a Cāṇḍāla in the village; when a Śūdra is near by". VERIFIED.
- Manu 3.239–241 (Bühler): "A Kandala, a village pig, a cock, a dog, a menstruating woman, and a eunuch must not look at the Brahmanas while they eat… A boar makes (the rite) useless by inhaling the smell…, a cock by the air of his wings, a dog by throwing his eye (on them), a low-caste man by touching (them)." VERIFIED.
- Gautama 15.24–26: an ancestral offering "is ruined if it is seen by a dog, a Cāṇḍāla, or an outcaste. Therefore, he should offer it in an enclosed place", or scatter sesame over it. VERIFIED.

**Medieval escalation** (all via Kane, VERIFIED-SECONDARY)
- Atri 267–269: a dvija touched by a Caṇḍāla, patita, mleccha, liquor pot or menstruating woman must not eat. If touched while eating, he throws the food away and bathes.
- Vṛddha-Yājñavalkya (Aparārka p. 923): bathe in one's clothes after touching "cāṇḍālas, pukkasas, mlecchas, Bhillas and Pārasīkas" and mahāpātakins.
- Ṣaṭtriṃśanmata (Aparārka p. 923; Smṛticandrikā I p. 118): bathe after touching Bauddhas, Pāśupatas, Jainas, Lokāyatikas and Kāpilas. In other versions Śaivas also appear.
- Cyavana (Mitākṣarā on Yāj. 3.30): a multi-step rite after touching a dog, a śvapāka, a paid temple priest (devalaka), a village priest, a soma-seller, a pyre, a menstruating woman or a corpse. The steps are: bathe in clothes, touch fire, 108 Gāyatrīs, eat ghee, bathe again, sip three times.
- Hārīta (Aparārka p. 279; given as Śātātapa in Smṛticandrikā): a limb touched (other than the head) by a dyer, shoemaker, hunter, fisherman, washerman, butcher, naṭa, oil-man and others needs only washing that limb plus ācamana, not a bath.
- Aṅgiras 17: a washerman, shoemaker, naṭa, fisherman or bamboo-worker requires only ācamana.
- Kane: Medhātithi (about 900 CE) and Kullūka held that **only the Caṇḍāla** among the pratilomas is untouchable.
- Kane on shadows: Manu 5.133 declares a shadow pure, and "It does not appear from the ancient smṛtis that the shadow of even the cāṇḍāla was deemed to be polluting." Later texts changed this:
  - Atri 288–289 and Aṅgiras: a Brahmin stepping on a śvapāka's shadow must bathe and drink ghee.
  - Aparārka (p. 275) quotes a verse saying a Caṇḍāla's or patita's shadow does not pollute, but limits it to "a greater distance… than the length of a cow's tail".
  - Vyāghrapāda (Mitākṣarā on Yāj. 3.30): bathe if a Caṇḍāla comes closer than a cow's tail.
  - Bṛhaspati: keep a patita, a menstruating woman, a new mother and a Caṇḍāla at 1, 2, 3 and 4 yugas respectively. Kane: "As yuga is four cubits, this means that a cāṇḍāla cannot approach within 16 cubits of a caste Hindu."
- Penal rules: Viṣṇu Dh.S. 5.104, "kāmakāreṇāspṛśyas traivarṇikaṃ spṛśan vadhyaḥ" (an untouchable deliberately touching a member of the three upper varṇas is to be beaten), and Yāj. 2.234 (the Caṇḍāla is fined 100 paṇas).

**Segregation by birth**
- Manu 10.51–56 (Bühler), on Caṇḍālas and Śvapacas:
  - they live outside the village, are made "Apapatras", and their wealth is "dogs and donkeys";
  - their dress is "the garments of the dead", they eat "from broken dishes", and "they must always wander";
  - their food is given "in a broken dish", and "at night they shall not walk about";
  - they are "distinguished by marks at the king's command";
  - they "carry out the corpses (of persons) who have no relatives" and "execute the criminals".
  VERIFIED. [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- Manu 10.4: "there is no fifth (caste)". VERIFIED. Kane infers that Caṇḍālas were originally classed as (niravasita) Śūdras, citing Pāṇini 2.4.10 and Patañjali. VERIFIED-SECONDARY.

**Is there any text where the low-caste person is purified?**
- Kane: "Untouchability did not and does not arise by birth alone": also from grave sin (removable by prāyaścitta), sect, occupation and temporary states. However, "The only caste that is said by the most ancient Dharmasūtras to be untouchable by birth is that of cāṇḍālas." And: "Medieval and modern usage had no doubt reached the stage that if a man belonged by birth to a caste deemed by custom to be untouchable he remained an untouchable whatever profession or craft he may pursue." VERIFIED-SECONDARY (Kane's own words). [Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)
- Kane cites devotional (bhakti) exceptions:
  - the Nityācārapaddhati (p. 130): no bath is needed after touching Caṇḍālas or Pukkasas who stand near a Viṣṇu temple "and have come for the worship of Viṣṇu";
  - Bhāgavata 10.70.43: "even the antyāvasāyins are purified by listening to the praises or names of Hari".
  VERIFIED-SECONDARY.

### Inferences
- The purification grammar is asymmetric. The *contaminated* person (the high-caste toucher) undergoes the remedy; the *contaminating* person is never cleansed. The one partial exception is the Śūdra (not Caṇḍāla) whose grooming is regulated (Q4).
- The remedies for speech and sight (talking to a Brahmin, looking at luminaries, mantras) show that the system did not model a physical transmission route for those channels.
- The answer to "could a low-caste person be individually purified?":
  - **For Śūdras: partly, and only for specific functions** (cooking, service), via grooming and ācamana under supervision.
  - **For birth-Caṇḍālas: no text found.** Their status was changed only through lineage-level mechanisms (Manu 10.64–65, Q8), devotional exceptions, or contextual suspensions (Q5).
  - Kane shows that early commentators drew the category narrowly, against wider later custom.
- Several features invert any hygiene logic:
  - Shadow pollution and distance thresholds were added later and contradict Manu 5.133.
  - Bṛhaspati's distance list puts a Caṇḍāla farther away (16 cubits) than a newly delivered mother.
  - Manu 10.55–56 *assigns* corpse removal and the clothes of the dead to Caṇḍālas. Any real exposure risk the group carried was produced by the law itself (reverse causation).

### Gaps
- No exhaustive search was possible across all minor smṛtis and nibandhas. The "no text found" for individual purification of a born Caṇḍāla is a negative finding limited to the Dharmasūtras, Manu, Kane's chapter surveys and the passages cited.
- R.S. Sharma (*Śūdras in Ancient India*), Vivekanand Jha (1975, *Indian Historical Review*, "Stages in the history of untouchables"), Olivelle 1998 ("Caste and purity", *Contributions to Indian Sociology*) and Ambedkar 1946/1948 were not accessed this session. Their positions are not reported here.

---

## Q4. Śūdra cooks under supervision and Śūdras whose food may be eaten: hygiene-like procedures that enabled contact

### Takeaway
Āpastamba 2.3.1–9 is the clearest historical case where hygiene-like procedures applied to the low-status person enabled contact.
- Ārya cooks must not speak, cough or sneeze facing the food, and must wash after touching hair, body or garment.
- Śūdras may cook for the twice-born under Ārya supervision if they follow the same sipping rules *plus* daily shaving of head, beard and body hair, nail-clipping and bathing with clothes on (or shaving at fortnightly or lunar intervals).
- Food cooked out of sight must be reheated on the fire and sprinkled.

Separately, Manu 4.253 and its parallels allow food from specific Śūdras (sharecropper, family friend, cowherd, slave, barber). That criterion is a relationship of dependence, not hygiene. Kane documents a progressive narrowing of acceptable Śūdra food over time.

### Cited Findings
- **Āpastamba 2.3.1–9**, Sanskrit (VPC, Bühler's edition):
  - *āryāḥ prayatā vaiśvadeve 'nnasaṃskartāraḥ syuḥ*
  - *bhāṣāṃ kāsaṃ kṣavathum ity abhimukho 'nnaṃ varjayet*
  - *keśān aṅgaṃ vāsaś cālabhyāpa upaspṛśet*
  - *āryādhiṣṭhitā vā śūdrāḥ saṃskartāraḥ syuḥ*
  - *teṣāṃ sa evācamanakalpaḥ*
  - *adhikam ahar ahaḥ keśaśmaśrulomanakhavāpanam*
  - *udakopasparśanaṃ ca saha vāsasā*
  - *api vāṣṭamīṣv eva parvasu vā vaperan*
  - *parokṣam annaṃ saṃskṛtam agnāv adhiśrityādbhiḥ prokṣet / tad devapavitram ity ācakṣate*
  VERIFIED. [VPC ĀpDhS](https://github.com/OliverHellwig/sanskrit/blob/master/corpus/VPC/Dharmasutra%20texts/%C4%80pDhS.txt)
- **Olivelle's translation** of the same passage:
  - "Ārya men who are pure should cook the food intended for the offering to All-gods. The cook should refrain from speaking, coughing, or sneezing while facing the food. Should he touch his hair, body, or garment, he should wash himself with water."
  - "Alternatively, Śūdra men under the supervision of an Ārya may do the cooking. They are to follow the identical procedure of sipping (A 1.16.1–10), with the additional requirement that every day they should shave the hair of their heads, bodies, and beards; clip their nails; and bathe with their clothes on. Alternatively, they may shave only on the eighth day of each fortnight or on new- and full-moon days."
  - "If the food has been prepared by them out of his sight, the householder should place it over the fire and sprinkle it with water. Such food, they say, is pure enough even for gods."
  VERIFIED. [Olivelle, Āpastamba](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/01_apastamba.md)
- Kane's summary (Bhojana ch.): "As brāhmaṇas could in very ancient times eat the food of all varṇas including at least some śūdras, no difficulty must have been felt." He then paraphrases Āp. II.2.3.1–6 the same way. Later works narrowed the circle of cooks: Laghu-Āśvalāyana 1.176 names "one's wife, daughter-in-law, son, pupil, elderly relative, or one's ācārya or … oneself". VERIFIED-SECONDARY. [Kane, Bhojana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p2/22_Bhojana.md)
- **Manu 4.253** (Bühler): "His labourer in tillage, a friend of his family, his cow-herd, his slave, and his barber are, among Sudras, those whose food he may eat, likewise (a poor man) who offers himself (to be his slave)." Sanskrit: *ārdhikaḥ kulamitraṃ ca gopālo dāsanāpitau / ete śūdreṣu bhojyānnā yaś cātmānaṃ nivedayet*. This is Medhātithi's 4.254. VERIFIED. [Manu 4.253](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/04/26_pratigrahaH.md)
  - Kane lists the parallels: Gaut. 17.6, Viṣṇu 57.16, Yāj. 1.166, Aṅgiras 120–121, Vyāsa 3.55, Parāśara 11.21. Devala adds the potter. VERIFIED-SECONDARY.
- Kane on the trajectory:
  - "in the times of Gautama and Āpastamba and others a brāhmaṇa was allowed to take food prepared in the houses of kṣatriyas, vaiśyas, and even śūdras. Gradually this latitude came to be restricted."
  - Medhātithi on Manu 5.84 "expressly states that the barber is touchable and bhojyānna… up to the 9th century A.D. the rules about taking food from even certain śūdras had not become rigid in all provinces."
  - Late texts (Aṅgiras 77–78, Yama) rank the food of the four varṇas "respectively like nectar, milk, food and blood".
  VERIFIED-SECONDARY.
- **Early debate on whose food may be accepted** (Āp. I.6.18–19 per Kane): Kāṇva (only from one who wishes to give), Kautsa (from one who is holy), Vārṣyāyaṇi (from anyone who offers), and Hārīta (not if it was announced beforehand). Kane calls the rules "rather vague". VERIFIED-SECONDARY.
- Āpastamba 1.17.1 (Olivelle): "If, while he is eating, he is touched by a Śūdra, he should stop eating." VERIFIED. This rule is about status, not hygiene: it is the eater who is touched, not the food.

### Inferences
- Āpastamba 2.3 shows that at least one early tradition (c. 3rd c. BCE by Olivelle's reckoning) treated a Śūdra's fitness to handle food as achievable through grooming, washing and supervision. The behavioural rules on the cook (no speaking, coughing or sneezing toward food; washing after touching hair or body) are recognisably hygienic. Reheating food cooked out of sight has real microbiological value; sprinkling with water does not.
- The extra requirements (*adhikam*) placed on Śūdra cooks still encode rank, as does Ārya supervision. Āpastamba itself also has status-only rules (1.17.1).
- The later shift from "hygienic Śūdra cook allowed" to "only kin cook" (Laghu-Āśvalāyana) and "Śūdra food = blood" (Aṅgiras, Yama) is a hardening of rank-based restriction. It is not a response to new hygienic knowledge.

### Gaps
- I did not see Bühler's SBE 2 wording for Āp. II.2.3. A search snippet of sacred-texts gave "under the superintendence of men of the first three castes… daily shall cause the hair of their heads, beards, body hair, and nails to be cut… bathe, keeping their clothes on" (PARTIAL).
- How far Āpastamba 2.3 was followed in practice is unknown. I found no evidence on this.

---

## Q5. Contextual suspensions of touch-pollution (festivals, processions, markets, battles, calamities)

### Takeaway
Several medieval smṛti verses and digests suspend touch-pollution (*spṛṣṭāspṛṣṭi*) in exactly the settings where crowds are densest:
- temple processions, marriages, sacrifices, festivals;
- market roads, pilgrimage sites (tīrthas), battle, riots and invasions, fires and great calamities.

The "devayātrā-vivāheṣu…" verse is Atri 249; Smṛticandrikā also attributes it to the Ṣaṭtriṃśanmata. Commentators disagreed on its scope. Epidemiologically, mass gatherings are among the highest-transmission settings, so the relaxations are the reverse of what disease control would prescribe.

### Cited Findings
All items below are from Kane, HDhS II.1 pp. 175–176, notes 410–413. [Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)
- **Atri 249**: *devayātrāvivāheṣu yajñaprakaraṇeṣu ca / utsaveṣu ca sarveṣu spṛṣṭāspṛṣṭir na vidyate*. Kane translates: "there is no taint of untouchability when a person is touched by an untouchable in a temple, religious processions and marriages, in sacrifices, and in all festivals". Kane adds that Smṛticandrikā I pp. 121–122 quotes it "as from Ṣaṭtriṃśanmata (v. l. yajñeṣu prakṛteṣu ca)". VERIFIED-SECONDARY.
- **Śātātapa** (quoted in Smṛticandrikā I p. 119): *grāme tu yatra saṃsṛṣṭir yātrāyāṃ kalahādiṣu / grāmasandūṣaṇe caiva spṛṣṭidoṣo na vidyate*. Kane renders it as no fault "in a village (i.e. on the public road), or in a religious procession or in an affray and the like, and also when the whole village is involved in a calamity". VERIFIED-SECONDARY.
- **Bṛhaspati**: no fault (and so no prāyaścitta) for contact "at a sacred place, in marriage processions and religious processions, in battle, when the country is invaded, or when the town or village is on fire". VERIFIED-SECONDARY.
- **Smṛtyarthasāra p. 79**: *saṃgrāme haṭṭamārge ca yātrādevagṛheṣu ca / utsavakratutīrtheṣu viplave grāmadeśayoḥ // mahājalasamīpeṣu mahājanavareṣu ca / agnyutpāte mahāpatsu spṛṣṭāspṛṣṭir na duṣyati*. The places are: battle, roads to market, processions, temples, festivals, sacrifices, tīrthas, upheaval in village or country, near large waters, in the presence of great persons, fire, and great calamities. Kane: "It is somewhat remarkable that the Smṛtyarthasāra speaks of untouchables entering temples." VERIFIED-SECONDARY.
- **Disputes over scope** (Smṛticandrikā per Kane): the verses "were variously interpreted; some saying that they apply only where one does not know that the man who has touched him is an untouchable, while others hold that they apply to the touch of impure persons who are not ucchiṣṭa". VERIFIED-SECONDARY.
- **Water** (Parāśara-Mādhavīya II.1 p. 115, quoting Viṣṇu): "there is no doṣa when cāṇḍālas take water from a large tank… but as regards small reservoirs the same rules apply… [as] to the purification of wells". VERIFIED-SECONDARY.
- **Roads**: Yāj. 1.194 says public roads become pure "by the rays of the sun and the moon and by the wind even when they are trodden by cāṇḍālas". Yāj. 1.197: *rathyākardamatoyāni spṛṣṭāny antyaśvavāyasaiḥ / mārutenaiva śudhyanti pakveṣṭakacitāni ca*. Kane contrasts this with the Malabar distance-pollution customs, which the smṛtis "do not countenance". VERIFIED-SECONDARY.
- **Baudhāyana 1.3.33–34** (Olivelle), the earliest instance of a situational exemption: a young man must not greet his brothers' wives and the teacher's young wives, "but it is not an offence to sit with them in a boat, on a rock, plank, elephant, terrace, or mat, or in a carriage". This is a gender-avoidance rule, not a caste rule, but it shows the same logic. VERIFIED. [Olivelle, Baudhāyana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/03_baudhayana.md)

### Inferences
- The suspensions apply exactly where avoidance is impractical (crowds, roads, markets, war, fire) or where religious and social goods require mixing (festivals, temples, marriages). This is consistent with a purity system that is a status code adjusted for feasibility. It is not consistent with a disease-avoidance system: a contagion-motivated rule would tighten, not relax, during festivals, pilgrimages and calamities.
- The dilution rule for large tanks (Parāśara-Mādhavīya) is the one place where the reasoning resembles physical intuition. Even so, it frames the hazard as *who* draws water, not faecal input.
- The commentators' debate shows the jurists worrying about *knowledge* and *ucchiṣṭa status*, not about illness.

### Gaps
- I did not see the Atri, Śātātapa, Bṛhaspati and Smṛtyarthasāra originals directly; everything is through Kane's footnotes.
- The vishvAsa repo contains Atri, Śātātapa and Bṛhaspati texts (`dharmaH/smRtiH/`), but I did not check them for verse numbering.

---

## Q6. Ucchiṣṭa (leftovers and saliva): is contamination directional by rank?

### Takeaway
Yes, explicitly. Leftovers (ucchiṣṭa) are "extremely impure", yet the leftovers of a superior are edible and even sacralised:
- the student eats the teacher's leftovers;
- the wife eats the husband's;
- everyone eats a god's or a sacrifice's;
- a sick student may eat his teacher's leftovers "as medicine".

Eating a Śūdra's or a woman's leftovers requires penance. Leftovers are *prescribed* as payment flowing down to Śūdra servants, though Manu and Vasiṣṭha each also prohibit this. Āpastamba even requires adding one's tooth-pickings to leftovers before giving them to a non-Brahmin. Saliva-borne transmission is symmetric, so the directionality is a rank marker, not a hygiene rule.

### Cited Findings
- **Olivelle's note on Āp. 1.3.27**: ucchiṣṭa "refers most frequently to the food left over after one has eaten. Such remnants are considered extremely impure and polluting… Some types of ucchiṣṭa, however, are good and can be eaten. Generally such leftovers belong to a person superior to oneself. Thus, a wife may eat the leftovers of her husband, a student the leftovers of his teacher, and everyone the leftovers of a sacrifice or an offering to a god (A 1.4.1–11; G 2.31–2)." VERIFIED. [Olivelle, Āpastamba](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/01_apastamba.md)
- **Upward-to-downward flow treated as sacred**:
  - Āp. 1.3.45–1.4.2: after feeding his teacher, the student "eats what is left over–– that is indeed the leftovers from a sacrificial oblation".
  - Āp. 1.4.11: "It is permissible to eat the leftovers of one's father or an older brother".
  VERIFIED.
- Baudhāyana 2.1.26 (Olivelle): "If he is sick, he may freely eat all the leftovers of his teacher as medicine". Vas. 23.9 says the same. VERIFIED.
- **Downward flow treated as polluting**:
  - Āp. 1.21.17: "eating a Śūdra's leftovers" is among acts that make one sordid.
  - Āp. 2.9.7: "An initiated man should avoid eating the leftover food of women or uninitiated men."
  - Vas. 14.20: "Leftover food from anyone other than one's teacher is unfit to be eaten".
  VERIFIED.
- Manu 11.152 (Bühler): eating "the leavings of women and Sudras" requires drinking barley gruel for seven nights. VERIFIED. [Manu 11](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/11.md)
- **Leftovers prescribed for Śūdras**:
  - Manu 5.140: Śūdras' food is "the fragments of an Aryan's meal" (*dvijocchiṣṭaṃ ca bhojanam*).
  - Manu 10.125: "The remnants of their food must be given to him, as well as their old clothes, the refuse of their grain, and their old household furniture."
  - Gautama 10.58–59: the Śūdra uses the upper classes' "discarded shoes, umbrellas, clothes, and mats" and eats "their leftovers".
  - Vas. 11.10: give "leftover or fresh food to a Śūdra".
  VERIFIED.
- **Contradictory prohibitions**:
  - Manu 4.80: "Let him not give to a Sudra advice, nor the remnants (of his meal), nor food offered to the gods."
  - Vas. 18.14 (a verse ascribed to Yama): one should not give a Śūdra "one's leftovers or the remnants of a sacrificial offering".
  VERIFIED.
- **Deliberate marking of leftovers**: Āp. 1.31.22 (Olivelle): "He should not give his leftovers to someone who is not a Brahmin. If he does so, he should pick his teeth, place what he has picked from his teeth on the leftovers, and then give it." VERIFIED.
- **Disposal**: Āp. 1.3.38–41: a student who cannot finish his alms-food should bury the leftovers, throw them in water, or "place them before an Ārya or before a Śūdra who is a family servant". VERIFIED.
- **Leftovers as a defilement in a Vedic formula**: Baudhāyana 2.8.10 and 3.6 include "eaten leftovers" among the defilements the expiation formulas ask to be cleansed. VERIFIED.

### Inferences
- The asymmetry rules out a hygiene reading of ucchiṣṭa. Microbiologically, oral pathogens (streptococci, herpes simplex, hepatitis A via food handling, enteric pathogens) pass from teacher to student as readily as from servant to master. The texts nevertheless *encourage* the first direction, even for a sick student, and penalise the second.
- Āpastamba 1.31.22 deliberately adds oral contamination to mark the food's status. It is the clearest single demonstration that the operative variable is rank, not cleanliness.
- The internal contradictions (Manu 4.80 vs 10.125; Vas. 18.14 vs 11.10) suggest leftovers-as-wages was a social practice that the normative texts both reflected and tried to restrict.

### Gaps
- I did not extract the later "kaccā/pakkā" (water-cooked vs fried) distinction from the primary texts. Kane (Bhojana ch.) notes the modern pattern: "more lax in taking food prepared with oil or ghee or milk… but ordinarily he would not take food cooked in water from any person belonging to another caste". VERIFIED-SECONDARY.
- Prasāda practice in temple contexts was not researched.

---

## Q7. Purifying agents: which have hygienic plausibility?

### Takeaway
Manu's list of purifiers mixes physical agents (fire, water, earth, wind, sun, time, cow-dung smearing) with mental and moral ones (knowledge, austerity, mind, ritual acts), and Manu itself ranks honesty in money above washing with earth and water.
- **Physically plausible**: fire and heat, hot water, alkali and acid, abrasion with earth or ash, soapberry saponins, sunlight and drying, planing wood, re-firing clay.
- **Implausible as decontaminants**: cow-dung smearing, cow urine, mantras, looking at the sun, touching a cow, speaking to a Brahmin.

### Cited Findings
- **Manu 5.105** (Bühler): "The knowledge (of Brahman) austerities, fire, (holy) food, earth, (restraint of) the internal organ, water, smearing (with cowdung), the wind, sacred rites, the sun, and time are the purifiers of corporeal (beings)." Sanskrit: *jñānaṃ tapo 'gnir āhāro mṛn mano vāry upāñjanam / vāyuḥ karmārkakālau ca śuddheḥ kartṝṇi dehinām*. VERIFIED. [Manu 5](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/05.md)
- **Material-specific agents** (Manu 5.111–124; see Q1): ashes, earth and water; alkalis and acids; hot water; planing; re-firing; alkaline earth; Ariṣṭa (soapberry); Bel fruit; mustard; cow's urine mixed with water for shell, horn, bone and ivory (5.121); land cleaned by cows staying on it (5.124). VERIFIED.
- **Manu 5.108** (Bühler): "a river by its current, a woman whose thoughts have been impure by the menstrual secretion, a Brahmana by abandoning the world." VERIFIED.
- **Manu 5.87**: after touching a fat-free human bone, sip water "and … touch a cow or look at the sun". VERIFIED.
- **Pañcagavya**:
  - Parāśara 3.43 (per Kane): one day of impurity plus pañcagavya after following a Kṣatriya's bier.
  - Smṛtyarthasāra pp. 73–74 (per Kane): a slightly polluted metal idol is purified "by means of pañcagavya after rubbing it with ashes". An idol polluted "with ordure, urine or village mud" must be flooded five days with pañcagavya and re-installed.
  VERIFIED-SECONDARY. [Kane, Śuddhi](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v4/2_antyeShTi_Ashaucha_shuddhi/08_shuddhi.md)
- **Ground** (Kane, Śuddhi ch.): ground "where a corpse is cremated or caṇḍālas dwell" is *amedhyā* and needs the full five-fold purification. VERIFIED-SECONDARY.

### Inferences
- Fire, heat and boiling water inactivate most vegetative pathogens. Alkali (ash lye) and abrasion remove biofilm and grease, and soapberry contains saponin surfactants. Sunlight (UV) and drying reduce many surface pathogens over time. "Time" as a purifier is plausible for many environmental pathogens, which decay outside a host. These items have real decontaminating value.
- Cow dung and urine can carry enteric pathogens (e.g. *E. coli*, *Cryptosporidium*) and are not plausible disinfectants. Mantras, looking at the sun and touching a cow have no physical action.
- The juxtaposition in a single list (5.105), and Manu's own ranking of moral purity above earth-and-water (5.106), show that the tradition did not separate physical from moral purification. It treated them as one continuum.

### Gaps
- Kane's long śuddhi chapter (239 KB) was only sampled. Rules on wells, tanks, Gaṅgā water and pañcagavya composition were not catalogued exhaustively.
- I made no microbiological literature check for this file; the pathogen statements above are general knowledge and should be checked by the microbiology researcher.

---

## Q8. Ritual mechanisms of readmission and status change

### Takeaway
Acquired impurity was reversible.
- The outcaste (patita) for grave sin was ritually "killed" (a water pot kicked over as for the dead) and later restored after penance by a joint bath and a new pot thrown into water (Manu 11.183–188).
- People enslaved or forcibly converted by Mlecchas were readmitted by varṇa-graded penances (Devala).
- Those whose initiation had lapsed could perform the vrātyastoma.

None of these mechanisms applies to impurity by birth. The only route for a birth status to change is lineage-level, through seven generations of intermarriage (Manu 10.64–65).

### Cited Findings
- **Manu 11.183–188** (Bühler):
  - "A female slave shall upset with her foot a pot filled with water, as if it were for a dead person; (his Sapindas) as well as the Samanodakas shall be impure for a day and a night."
  - Thereafter, conversing, sitting with him, inheritance and "intercourse … usual among men" are forbidden.
  - "But when he has performed his penance, they shall bathe with him in a holy pool and throw down a new pot, filled with water. But he shall throw that pot into water, enter his house and perform, as before, all the duties incumbent on a relative."
  - The same rule applies to women, "but clothes, food, and drink shall be given to them, and they shall live close to the (family-) house".
  These are Medhātithi's 11.182–187. VERIFIED. [Manu 11](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/11.md)
- Kane on Manu 9.235–239: mahāpātakins are excommunicated, "But if they perform the proper prāyaścitta they are restored to caste and become touchable." VERIFIED-SECONDARY. [Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)
- **Devala Smṛti** (per Kane HDhS II.1 pp. 389–391). VERIFIED-SECONDARY. [Kane, Upanayana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/07_Upanayana.md)
  - Kane links the text to the 8th-century Muslim invasions of Sindh: Devala is addressed "sitting on the banks of the Sindhu".
  - Verses 7–10 set graded penances for a person carried off by Mlecchas who ate forbidden food or had forbidden sex:
    - Brahmin: cāndrāyaṇa plus parāka;
    - Kṣatriya: parāka plus pādakṛcchra;
    - Vaiśya: half a parāka;
    - Śūdra: parāka for five days.
  - Verses 17–22 cover persons "forcibly made slaves by Mlecchas, cāṇḍālas and robbers" and made to kill cows, sweep or eat leftovers, eat the flesh of asses, camels or pigs, or have sex with their women:
    - a twice-born man after a month: prājāpatya; one who keeps the sacred fires: cāndrāyaṇa or parāka;
    - after a year: cāndrāyaṇa plus parāka;
    - a Śūdra after a month: kṛcchrapāda; after a year: yāvaka for half a month;
    - "in four years the person … is reduced to their condition".
  - Verses 53–55 allow purification by two prājāpatyas or cāndrāyaṇas after 5–20 years, which Kane reconciles as applying to those who did not do the forbidden acts.
  - Kane praises Śūlapāṇi's *Prāyaścittaviveka* (pp. 455–456) for accepting these verses "in toto". His Bṛhadyama discussion dates the parallel verses "certainly older than 1000 A.D."
- **Vrātyastoma** (per Kane). VERIFIED-SECONDARY.
  - The Tāṇḍya (Pañcaviṃśa) Brāhmaṇa "describes four vrātyastomas in chap. 17. 1–4". They are one-day (ekāha) sacrifices, and "the meaning of many words and passages in that chapter … is uncertain and somewhat cryptic".
  - Yāj. 1.38 prescribes the vrātyastoma for the *patitasāvitrīka*, those whose initiation was not performed in time.
  - [Kane, Upanayana](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/07_Upanayana.md); [Kane, Prāyaścitta n.153](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v4/1_pAtaka_prAyashchitta_karmavipAka/03_prayashchitta.md)
- **Lineage-level change, Manu 10.64–65** (Bühler): "If (a female of the caste), sprung from a Brahmana and a Sudra female, bear (children) to one of the highest caste, the inferior (tribe) attains the highest caste within the seventh generation. (Thus) a Sudra attains the rank of a Brahmana, and (in a similar manner) a Brahmana sinks to the level of a Sudra." VERIFIED. [Manu 10](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/manuH/sarva-prastutiH/10.md)
- Manu 10.43: Kṣatriya tribes "have gradually sunk… to the condition of Sudras" through omission of rites. VERIFIED.
- Manu 10.126: "A Sudra cannot commit an offence, causing loss of caste (pataka), and he is not worthy to receive the sacraments". VERIFIED.
- Kane on assimilation: "persons of foreign descent and their children were absorbed into the Hindu community from time to time". He cites inscriptions of Indian kings marrying Hūṇa princesses. VERIFIED-SECONDARY.

### Inferences
- The tradition had a well-developed technology of *reversal* for impurity caused by events or sin: water-pot rites, penances, the vrātyastoma, Devala's readmission. So the absence of any equivalent rite for birth-Caṇḍālas is a structural choice, not an oversight.
- Readmission penances are graded by varṇa (lighter for Śūdras) and by duration of exposure. They are penitential (fasting, prājāpatya, cāndrāyaṇa), not hygienic. Notably, Devala treats "eating leftovers of Mlecchas" and "sweeping leftovers" as defilements to be expiated.

### Gaps
- I did not read Pañcaviṃśa Brāhmaṇa 17 directly. Caland's translation is in the DCS/VPC repo (`corpus/VPC/Brahmana texts/translation/PB-Caland.txt`), but its line format did not match my search.
- Medieval nibandha discussions of śuddhi for converts beyond Devala and Śūlapāṇi (e.g. Smṛticandrikā, Parāśara-Mādhavīya) were not extracted.

---

## Q9. Historical development and dating; secondary scholarship

### Takeaway
The trajectory the user hypothesised is supported. The early Dharmasūtras make the Caṇḍāla alone untouchable by birth; allow food from Śūdras, including Śūdra cooks; and treat shadows as pure. Later smṛtis and digests add shadow, distance, sect and occupation pollution and narrow acceptable cooks. Medieval and modern custom extended untouchability to many castes regardless of occupation, which Kane says lacked "warrant of the śāstras". Absolute dates for all these texts are educated guesses.

### Cited Findings
- **Olivelle (Dharmasūtras intro)**: Kane's tentative dates are "Gautama 600–400, Āpastamba 450–350, Baudhāyana 500–200, and Vasiṣṭha 300–100, all BCE. These dates are often repeated by scholars, even though they are at best educated guesses." Olivelle argues that Gautama's use of *yavana* "places the upper limit of Gautama in the middle of the third century BCE". VERIFIED. [Olivelle intro](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/smRtiH/olivelle_dharmasutras/00_frontmatter_intro.md)
- **Kane on the Vedic layer**: early Vedic texts name the carmamṇa, Caṇḍāla, Paulkasa, barber and washerwoman, "But there is no indication in these passages whether these, even if they formed castes, were at all untouchables." The only definite Vedic statement is Chāndogya Up. 5.10.7, which places rebirth "as a dog, or a boar or a cāṇḍāla" for evil conduct. VERIFIED-SECONDARY.
- Kane: "Fresh castes were then added to the list of untouchables by custom and usage and the spirit of exclusiveness, though there is no warrant of the śāstras for such a procedure." And: "Once the spirit of exclusiveness and exaggerated notions of ceremonial purity got the upper hand they were carried to extremes." VERIFIED-SECONDARY. [Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)
- **Kane's own hygiene interpretation**, as an example of the 20th-century discourse the user asks about: "These restrictions were not inspired by any hardness of heart or any racial or caste pride as is often said, but they were due to psychological or religious views and the requirements of hygiene… The ancient Hindus had a horror of uncleanliness and they desired to segregate those who followed unclean professions… This segregation cannot be said to have been quite unjustifiable." In the same passage he stresses that "The underlying notions of untouchability are religious and ceremonial purity and impurity". His examples are a man's mother, wife or daughter, who are untouchable to him during menstruation, and mourners, cases where "there is no idea of superiority or inferiority". VERIFIED-SECONDARY.
- Kane on how numbers vary by region (Census 1931 and Simon Commission): Harijans were about 14% of India's population, about 11% of Hindus in the Bombay Presidency, and about 32% in Bengal. VERIFIED-SECONDARY. This may be useful for the regional-dataset researcher.
- **Rough relative chronology** (UNVERIFIED this session; from general knowledge of Olivelle's dating, to be checked):
  - Āpastamba c. 3rd c. BCE;
  - Gautama, Baudhāyana c. 2nd c. BCE;
  - Vasiṣṭha c. 1st c. BCE–1st c. CE;
  - Manu c. 2nd c. CE;
  - Yājñavalkya c. 4th–5th c. CE;
  - Viṣṇu c. 7th c. CE;
  - Medhātithi c. 9th–10th c. (Kane: "about 900 A.D.", VERIFIED-SECONDARY);
  - Mitākṣarā c. late 11th–early 12th c.; Aparārka 12th c.; Smṛticandrikā c. 13th c.; Parāśara-Mādhavīya 14th c.

### Inferences
- The mid-1st-millennium-BCE Dharmasūtras already contain Caṇḍāla untouchability by touch, speech and sight (Āp. 2.2.8–9). So the core is old. Its *extension* is what grew: to shadows and distances, to more castes, to religious others, and to a hardening of food restrictions.
- Kane (1941) is himself an instance of the "hygiene rationalisation". He combines a hygienic justification of occupational segregation with the admission that the core is ceremonial, and that birth-based untouchability regardless of occupation lacks śāstric warrant.

### Gaps
- R.S. Sharma, *Śūdras in Ancient India*; Vivekanand Jha, "Stages in the history of untouchables" (*IHR* 1975); Olivelle 1998 "Caste and purity" (*Contributions to Indian Sociology*); D.N. Jha; and Ambedkar ("Who were the Shudras?" 1946; "The Untouchables" 1948): none was accessed. Their periodisations should come from the other researchers' notes or be marked UNVERIFIED.

---

## Q10. External travellers' accounts (Faxian, Xuanzang, al-Bīrūnī)

### Takeaway
- Faxian (c. 399–414 CE) reports that Caṇḍālas lived apart and, when entering a city or market, struck a piece of wood so others would avoid them. This is evidence that touch avoidance was enforced in practice in the Gangetic heartland by c. 400 CE.
- Xuanzang (7th c.) reports occupational groups living outside cities.
- al-Bīrūnī (c. 1030) distinguishes eight antyaja guilds from four groups (Hāḍī, Ḍoma, Caṇḍāla, Badhatau) ranked below all.

All three are only partially verified this session.

### Cited Findings
- **Faxian** (Legge tr., ch. XVI on Madhyadeśa). Search-engine snippets reproducing the Legge translation give:
  - the Caṇḍālas are the exception to the local rule against killing; "That is the name for those who are (held to be) wicked men, and live apart from others";
  - when entering a city gate or market they strike a piece of wood "so that men know and avoid them".
  One source adds that they worked as fishermen or hunters. PARTIAL (full text not seen; gutenberg.org and depts.washington.edu were blocked). [Columbia PDF of Legge tr.](https://ccnmtl.columbia.edu/services/dropoff/china_civ_temp/week05/pdfs/faxian.pdf)
  - UNVERIFIED from memory: Legge's fuller sentence adds "and do not come into contact with them", and says only the Caṇḍālas are fishermen and hunters who sell flesh.
- **Xuanzang** (Beal tr., *Si-yu-ki* Book II). Snippets: butchers, fishers, dancers, executioners and scavengers have their dwellings outside the city and keep to the left side of the road until they reach their homes. PARTIAL. [Strayer textbook excerpt of Beal](https://digfir-published.macmillanusa.com/strayer3e/strayer3e_ch7_25.html)
- **al-Bīrūnī** (Sachau tr., vol. I ch. IX), per Kane:
  - one class of antyajas forms eight guilds (seven matching the smṛtis' seven antyajas, plus the weaver), which intermarry except the fuller, shoemaker and weaver;
  - a second group of four (Hāḍī, Ḍoma, Caṇḍāla and "Bhadatau") ranks below.
  Kane: "Alberuni seems to have been misinformed as to this and what caste he means by Bhadatau is not clear." VERIFIED-SECONDARY. [Kane](https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/nibandhaH/en/kANe/history/v2p1/04_Untouchability.md)
- **Literary evidence**: Kane notes that in Bāṇa's *Kādambarī* (7th c.) a Caṇḍāla girl enters the royal assembly hall and stands at a distance, with "no difficulty about her entering… or polluting the assembly by her shadow". VERIFIED-SECONDARY.

### Inferences
- Faxian's wooden clapper parallels the clappers and rattles of European lepers. The European device signalled a *diagnosed disease* in an individual; the Caṇḍāla signal attached to a hereditary group with no disease criterion. That marks the difference between quarantine and caste segregation. The leper-clapper comparison is general historical knowledge, UNVERIFIED this session.
- Manu 10.55 ("distinguished by marks at the king's command") and Faxian's report together suggest that marking and warning practices existed in both norm and practice by the early centuries CE.

### Gaps
- I did not read the full Legge, Beal and Sachau texts; all hosts serving them were blocked.
- The exact Beal wording, and whether Xuanzang mentions marked houses, was not verified.

---

## Q11. What the coded catalogue shows (descriptive statistics, with caveats)

### Takeaway
I coded 90 rules from the texts above in `pollution_rules_catalogue.csv`. Only 6 rules have a fully plausible pathogen pathway:
- cleaning after excretion with counted applications (Manu 5.134–136; Vas. 6.17–19);
- the Āpastamba cook rules (2.3.1–3 and 2.3.4–8);
- cleaning objects with an endpoint (Manu 5.111–124; Manu 5.126 / Gaut. 1.42–44).

Only one of these six is caste-differentiated: the Śūdra-cook rule, where the hygiene burden falls on the Śūdra. Of the 56 caste-differentiated rules, 41 have no plausible pathway, 14 a partial one, and 1 a full one.

### Cited Findings
- **Cross-tabulation**:

| Caste-differentiated | Pathway Y | Pathway Partial | Pathway N |
|---|---|---|---|
| Yes | 1 | 14 | 41 |
| No | 5 | 12 | 17 |

  - By asymmetry by rank: Y/Y 1; Y/Partial 13; Y/N 38; N/Y 5; N/Partial 13; N/N 20.
  - Trigger channels across rules (multi-coded): touch 32, other 29, food 17, saliva 14, proximity 8, death 6, sight 4, birth 3, shadow 3, water 2, death-news 1, speech 1.
  - Verification: 62 VERIFIED-primary, 26 VERIFIED-SECONDARY (via Kane), 2 PARTIAL.
  - Source: computed this session from [pollution_rules_catalogue.csv](./pollution_rules_catalogue.csv).

### Inferences
- These counts are descriptive only. The rules are a **purposive, non-random selection** made by a single coder to answer the research questions, and rules within a text are not independent (they share an author and a tradition). A significance test, e.g. Fisher's exact test of caste-differentiation × pathway plausibility, would therefore not be valid inference about "the Dharmaśāstra corpus".
- A defensible test would need:
  1. A defined sampling frame. For example, *every* verse of Manu ch. 5 (169 verses) plus Gautama chs. 1, 14–16 and Āpastamba 1.15–17 and 2.2–3, coded exhaustively.
  2. Two independent coders with a codebook for "plausible pathway" and "caste-differentiated", reporting Cohen's κ.
  3. A null hypothesis such as H0: P(pathway plausible | caste-differentiated) = P(pathway plausible | not caste-differentiated), tested with Fisher's exact test, or a mixed model with text as a random effect.

  The direction seen here (hygienic content concentrated in non-caste rules) is a hypothesis for that test, not a result.

### Gaps
- I computed no inter-coder reliability, and only one coder coded the rules.
- The pathway-plausibility codes are my own judgements from general microbiology and should be reviewed by the microbiology researcher.
