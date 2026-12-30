# Occupation and status coding rubric (written 2026-12-30 BEFORE any status was coded)

This rubric is fixed before data entry. Any later deviation is logged in the "Deviations" section at the bottom with the reason.

## 1. Unit of observation
One row = one jāti (caste name as printed in the source) × one region (province / ethnographic tract as defined by the source).
Where a source splits a caste by sub-region with different status (e.g. "in Chhattisgarh…, in the Maratha districts…"), each sub-region becomes its own row only if the source gives an explicit, separate status statement.

Regions (source-defined, not modern states):
- CP = Central Provinces & Berar (Russell & Hira Lal 1916)
- MADRAS_TAMIL_TELUGU_KANNADA = Madras Presidency outside Malabar/Cochin/Travancore (Thurston 1909)
- KERALA = Malabar district + Cochin + Travancore (Thurston 1909, quoting Stuart, Logan, Fawcett, Anantha Krishna Iyer, Travancore Census)
- NWP_OUDH = North-Western Provinces & Oudh (Crooke 1896)
- other regions only if the text of a source available this session gives explicit status statements for them.

## 2. occupation_category (traditional occupation as the SOURCE states it; first-named / "hereditary" / "traditional" occupation)
night_soil (night-soil/faeces removal, scavenging, sweeping latrines)
corpse (corpse handling, cremation-ground service, funeral priesthood)
carcass_hide (removal of dead cattle, flaying, tanning, leather/shoe work)
slaughter (butchery, mutton/pork selling, castration of cattle when it is the named occupation)
laundering
barbering
midwifery
fishing (incl. boatmen/watermen whose named occupation is fishing)
hunting_fowling
agri_labour (agricultural labourers/serfs whose named occupation is field labour)
weaving (incl. coarse-cloth weaving, spinning)
artisan (smith, potter, carpenter, basket/mat/bamboo work, stone-mason, oil-presser, metal workers)
entertainment (music, drumming, acrobatics, dancing, bards)
watchman (village watchman/messenger/servant)
priesthood
trade (merchants, shopkeepers, liquor-sellers who are vendors not tappers)
cultivation (landholders, cultivators, graziers/herdsmen counted as cultivation+pastoral)
toddy (toddy-tapping, palm-climbing)
other (palanquin-bearers, water-carriers, household servants, gipsies/vagrants, grass-cutters, writers, etc.)

Rule: if the source lists several occupations, the FIRST named / explicitly "traditional"/"hereditary" one is coded; the others go in `occupation_secondary`.

## 3. pathogen_contact (from occupation_category ONLY, mechanically, never from status)
2 = night_soil, corpse, carcass_hide (direct handling of faeces, corpses, carcasses or hides)
1 = laundering, midwifery, barbering, slaughter, fishing
0 = all other categories
(hunting_fowling = 0 by rule: the rubric names only the five categories above for level 1; sensitivity analysis recodes hunting to 1.)

## 4. status (relation to Brahmans/clean castes; MUST be tied to an explicit statement in the source text)
 3 = twice-born: source places caste among Brahman/Kshatriya/Vaishya or says it wears the sacred thread as of right / ranks with twice-born.
 2 = clean Śūdra: source says Brahmans (or high castes) take water from them / they are "pure", "jal-acharani".
 1 = water not accepted, touch not defiling: source says Brahmans do not take water from them BUT they are not impure / touch does not pollute / may enter temples.
 0 = touch-polluting / untouchable: source says their touch defiles / impure / "untouchable" / Brahman must bathe after touch / barber & washerman refuse to serve them / must live outside village because impure.
−1 = distance/sight-polluting: source says the caste pollutes by APPROACH within a stated distance (or by sight) — AND the rule applies vis-à-vis non-Brahman clean castes (Nayars/Vellalas), not only vis-à-vis Brahmans. (Nayar-to-Nambutiri "six paces" alone does not make Nayars −1; Nayars are coded 2.)
NA = source silent or contradictory without a resolvable statement.

Status source rules:
- CP: Russell & Hira Lal 1916 Vol I Introduction §§18–41 social-precedence groups (Group 1 → 3; Group 2 → 2 (incl. "serving castes from whom a Brahman takes water"); Group 3 → 1; Group 4 (tribes) → 1 with tribal_origin = Y and status_basis "Group 4, ranks above impure castes"; Group 5 list ("usually regarded as impure") → 0). Explicitly mentioned exceptions (e.g. Dhobi and Kumhar "sometimes included among the impure", Sungaria Kumhars "are not touched") are logged in `status_note` and coded at the main statement; the exception enters only the sensitivity analysis.
- Madras/Kerala: explicit phrases in the caste's Thurston entry or in distance_pollution.csv (reused from prior session).
- NWP&O: explicit phrases in Crooke's caste entry.
- binary outcome untouchable = 1 if status ∈ {0, −1}, 0 if status ∈ {1, 2, 3}.

## 5. Other variables
beef_carrion: Y if the source says the caste eats beef or the flesh of dead cattle (carrion); N if the source says they abstain from beef / will not eat beef or carrion; NA if silent. (Pork/fowl/rats do not count.)
widow_remarriage: Y / N / NA as stated.
tribal_origin_claim: Y if the source (ethnographer) asserts derivation from a forest tribe/aboriginal group or places it in a tribe group; N if the source asserts non-tribal origin; NA if silent.
sc_1936 / sc_1950: Y/N/NA by province/state, only from a seen list; otherwise NA.
verification: VERIFIED (I read the passage in the primary text this session) / SECONDARY (seen only quoted in another work) / UNVERIFIED (from memory or snippet; not used in confirmatory tests).

## Deviations (logged after coding, 2026-12-30)
1. A binary `untouchable` field was coded where a source states that touch does/does not pollute but gives no water rule (Mangala, Bhondari, Bestha, Shanan). For those rows `status_ord` = NA. This follows the rubric's own binary definition.
2. A `status_inferred` flag (Y) marks codes that rest on a comparison rather than a direct statement (e.g. Kerala Paraiyan "double the distance required of a Pulaya"; Madiga from the Mangala entry; Holeya "outcastes"). Sensitivity analysis (e) drops these rows.
3. Forest tribes whose occupation the source does not state get occupation_category = NA (so pathogen_contact = NA). They drop out of H_occ1 and H_occ2 and enter only the H_tribe and beef-without-occupation analyses.
4. Kerala rule as pre-specified: −1 only if the source gives a distance vis-à-vis Nayars or other clean non-Brahmans. Rows with a distance only vis-à-vis Brahmans were coded 0 if another statement shows they pollute (Mannan, Velan) and NA otherwise (Malabar barber, Malayan).
5. BENGAL and BOMBAY rows come from Russell's cross-regional remarks (flag `cross_regional_report` = Y), because Risley 1891/1908, Enthoven and Ibbetson/Rose were not obtainable this session. Sensitivity analysis (g) drops them.
6. `sc_1936` and `sc_1950` are NA throughout: no list was obtained this session.
