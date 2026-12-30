"""Builds caste_occupation_status.csv from hand-coded rows (coded 2026-12-30 under occupation_rubric.md).
Every row is tied to a passage in a Gutenberg/GITenberg plain-text edition; 'loc' gives file:line of the passage
(line numbers refer to the -8.txt / -0.txt files in the GITenberg repos listed in SRC)."""
import csv, os
SRC = {
 'R1': 'Russell & Hira Lal 1916, Tribes and Castes of the Central Provinces Vol I (Introduction) — https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-1_20583 (20583-8.txt)',
 'R2': 'Russell & Hira Lal 1916 Vol II (articles A–Dh) — https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-2_22010 (22010-8.txt)',
 'R3': 'Russell & Hira Lal 1916 Vol III (articles G–Ko) — https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-IndiaVolume-3-of-4_41424 (41424-8.txt)',
 'R4': 'Russell & Hira Lal 1916 Vol IV (articles Ku–Z) — https://github.com/GITenberg/The-Tribes-and-Castes-of-the-Central-Provinces-of-India-Volume-4_20668 (20668-8.txt)',
 'C1': 'Crooke 1896, Tribes and Castes of the North-Western Provinces and Oudh Vol I (A–Bh) — https://github.com/GITenberg/The-Tribes-and-Castes-of-the-North-Western-Provinces-and-Oudh-Volume-I-of-4_74620 (74620-0.txt)',
 'PRIOR': 'distance_pollution.csv (prior session; Thurston 1909 passages)',
}
for i in range(1,8): SRC[f'T{i}'] = f'Thurston 1909, Castes and Tribes of Southern India Vol {i} — https://github.com/GITenberg/Castes-and-Tribes-of-Southern-IndiaVol.-{i}-of-7_4299{i} (4299{i}-8.txt)'
CONTACT = {'night_soil':2,'corpse':2,'carcass_hide':2,'laundering':1,'midwifery':1,'barbering':1,'slaughter':1,'fishing':1}
# caste|region|occ_text|occ_cat|occ_secondary|status_ord|untouchable|status_basis|status_inferred|beef|widow|tribal|ident_set|src|loc|verification|note
G1='R1:2030-2041 §19 group 1 (castes ranking above cultivators)'; G2='R1:2108-2145 §20 group 2 "castes from whom a Brahman can take water"'
G2b='R1:2660-2671 §25 group 2 higher artisans (Brahman takes water)'; G2s='R1:3129-3150 §31 serving castes "ceremonially pure and Brahmans will take water from them"'
G3='R1:2752-2836 §26-29 group 3 "Brahman cannot take water, though they are not regarded as impure and are permitted to enter Hindu temples"'
G33='R1:3268-3290 §33 "from whom a Brahman cannot take water, but who are not impure"'; G4='R1:3315-3510 §34-37 group 4 tribes "rank below all castes except those who cannot be touched"'
G5='R1:3648-3740 §40 group 5 "impure castes who cannot be touched. If a high-caste Hindu touches one of them he should bathe"'
rows_txt = f"""
Brahman|CP|priests|priesthood||3|0|{G1}|N|NA|NA|N||R1|{G1}|VERIFIED|<1/5 of CP Brahmans perform priestly functions (R1 §4)
Rajput|CP|warrior and landholder|cultivation||3|0|{G1}|N|NA|NA|N||R1|{G1}|VERIFIED|
Bania|CP|merchants, bankers|trade||3|0|{G1}|N|NA|NA|N||R1|{G1}|VERIFIED|
Khatri|CP|mercantile caste|trade||3|0|{G1}|N|NA|N|N||R1|{G1}; widow R3:18050|VERIFIED|
Kayasth|CP|writer caste|other||3|0|{G1}|N|NA|N|N||R1|{G1}; widow R3:16020|VERIFIED|
Karan|CP|writer caste (Orissa)|other||3|0|{G1}|N|NA|N|N||R1|{G1}; widow R3:13694|VERIFIED|
Prabhu|CP|writer caste (Bombay)|other||3|0|{G1}|N|NA|N|N||R1|{G1}; widow R4:15530|VERIFIED|
Gurao|CP|priests of village Siva temples; musicians|priesthood|entertainment|3|0|{G1}|N|NA|NA|N||R1|{G1}|VERIFIED|Russell: rose from below cultivators
Bhat|CP|bards, heralds, genealogists|entertainment||3|0|{G1}|N|NA|NA|N||R1|{G1}|VERIFIED|also listed in group 3 ('Bhat and Mirasi'); sensitivity: status 1
Agharia|CP|cultivators|cultivation||2|0|{G2}|N|NA|Y|N||R1|{G2}; widow R2:470|VERIFIED|
Ahir|CP|graziers, cattle-breeders|cultivation||2|0|{G2}|N|NA|Y|N||R1|{G2}; occ share R1 §4 & R2:838|VERIFIED|only 20% (R1) / 30% (R2) tend cattle
Bhilala|CP|landholders (Bhil-Rajput)|cultivation||2|0|{G2}|N|NA|Y|Y||R1|{G2}; widow R2:11495|VERIFIED|
Bishnoi|CP|cultivators|cultivation||2|0|{G2}|N|NA|NA|N||R1|{G2}|VERIFIED|
Chasa|CP|cultivators (Uriya)|cultivation||2|0|{G2}|N|N|Y|N||R1|{G2}; beef R2:16517|VERIFIED|abjure beef
Daharia|CP|cultivators|cultivation||2|0|{G2}|N|NA|N|N||R1|{G2}; widow R2:17684|VERIFIED|
Dangi|CP|cultivators|cultivation||2|0|{G2}|N|N|N|N||R1|{G2}; R2:17835|VERIFIED|
Dumal|CP|cultivators (Uriya)|cultivation||2|0|{G2}|N|N|Y|N||R1|{G2}; R2:20690|VERIFIED|
Gujar|CP|cultivators/graziers|cultivation||2|0|{G2}|N|NA|Y|N||R1|{G2}; R3:6752|VERIFIED|
Jadum|CP|cultivators|cultivation||2|0|{G2}|N|NA|Y|N||R1|{G2}; R3:8746 (Jadam)|VERIFIED|widow remarriage called 'dog-marriage'
Jat|CP|cultivators|cultivation||2|0|{G2}|N|NA|NA|N||R1|{G2}|VERIFIED|
Khandait|CP|cultivators/soldiers (Uriya)|cultivation||2|0|{G2}|N|NA|Y|N||R1|{G2}; R3:17296|VERIFIED|
Kirar|CP|cultivators|cultivation||2|0|{G2}|N|NA|Y|N||R1|{G2}; R3:19196|VERIFIED|
Kolta|CP|cultivators (Uriya)|cultivation||2|0|{G2}|N|NA|Y|N||R1|{G2}; R3:21217|VERIFIED|
Kunbi|CP|cultivators (Maratha)|cultivation||2|0|{G2}|N|NA|NA|N||R1|{G2}|VERIFIED|Russell §18: Maratha Brahmans do not take water from Kunbis yet rank = Kurmi
Kurmi|CP|cultivators|cultivation||2|0|{G2}|N|N|NA|N||R1|{G2}; beef R4:2214|VERIFIED|expulsion for eating beef; water taken in northern Districts not Chhattisgarh (R4)
Lodhi|CP|cultivators|cultivation||2|0|{G2}|N|NA|NA|N||R1|{G2}|VERIFIED|
Mali|CP|gardener, garland-maker|cultivation||2|0|{G2}; {G2s} (gardening castes)|N|NA|Y|N||R1|{G2}; R4:6342|VERIFIED|also in group-3 list; §31 resolves to water-acceptable
Maratha|CP|soldiers/cultivators|cultivation||2|0|{G2}|N|N|N|N||R1|{G2}; R4:7775|VERIFIED|lower groups allow widow marriage
Mina|CP|cultivators (Deswali)|cultivation||2|0|{G2}|N|NA|Y|Y||R1|{G2}; R4:9245|VERIFIED|Dhedia (impure) Minas eat cow's flesh; Russell asserts Dravidian origin
Panwar Rajput|CP|cultivators|cultivation||2|0|{G2}|N|NA|NA|N||R1|{G2}|VERIFIED|
Raghuvansi|CP|cultivators|cultivation||2|0|{G2}|N|NA|Y|N||R1|{G2}; R4:15675|VERIFIED|
Velama|CP|cultivators (Telugu)|cultivation||2|0|{G2}|N|NA|N|N||R1|{G2}; R4:22907|VERIFIED|
Barhai|CP|carpenter|artisan||NA|0|{G2b} AND {G3} (contradiction)|N|NA|Y|N||R1|{G2b}; {G3}; R2:7808|VERIFIED|listed in both group 2 and group 3; both non-impure so untouchable=0 is unambiguous
Bharbhunja|CP|grain-parcher|other||2|0|{G2b}|N|NA|Y|N||R1|{G2b}; R2:9345|VERIFIED|
Halwai|CP|confectioner|other||2|0|{G2b}|N|NA|Y|N||R1|{G2b}; R3:8163|VERIFIED|
Kasar|CP|brass and bell-metal worker|artisan||2|0|{G2b}|N|NA|Y|N||R1|{G2b}; R3:14698|VERIFIED|
Komti|CP|traders (Telugu)|trade||2|0|{G2b}|N|NA|NA|N||R1|{G2b}|VERIFIED|
Sansia (Uriya mason)|CP|stone-mason of the Uriya country|artisan||2|0|{G2b}|N|NA|NA|N||R1|{G2b}|VERIFIED|distinct from gipsy Sansia (group 5)
Sunar|CP|goldsmith|artisan||2|0|{G2b}|N|NA|Y|N||R1|{G2b}; R4:19917|VERIFIED|
Tamera|CP|coppersmith|artisan||2|0|{G2b}|N|NA|NA|N||R1|{G2b}|VERIFIED|
Vidur|CP|mixed (Brahman fathers); clerks|other||2|0|{G2b}|N|NA|NA|N||R1|{G2b}|VERIFIED|occupation weakly stated
Nai|CP|barber|barbering||2|0|{G2s}|N|NA|Y|N|barbers|R1|{G2s}; R4:10301|VERIFIED|listed among village menials but §31: Brahmans take water
Kahar|CP|palanquin-bearer|other|household servant|2|0|{G2s}|N|N|NA|N||R1|{G2s}; R3:11693|VERIFIED|beef N inferred from refusal to touch cooked cow-flesh
Dhimar|CP|waterman, fisherman, household servant|fishing|other|2|0|{G2s}|N|NA|Y|Y|fishermen|R1|{G2s}; R2:19565|VERIFIED|keep pigs yet water-acceptable (R1 §40); Russell: derived from primitive tribes
Bari|CP|leaf-plate maker, household servant|other||2|0|{G2s}|N|NA|NA|Y||R1|{G2s}|VERIFIED|Risley: offshoot of Bhuiya/Musahar
Lohar|CP|blacksmith|artisan||1|0|{G3}|N|NA|Y|N|artisans|R1|{G3}; R4:4931|VERIFIED|
Kumhar|CP|potter|artisan||1|0|{G3}|N|NA|Y|N|potters|R1|{G3}; R4:259|VERIFIED|'sometimes included among the impure' (R1 §40); Sungaria pig-keeping Kumhars 'are not touched'; sensitivity: 0
Dhobi|CP|washerman|laundering||1|0|{G3}|N|NA|Y|N|washermen|R1|{G3}; R1:3150 §31; R2:20230|VERIFIED|'considered to some extent impure' due to washing clothes of women in childbirth; sensitivity: 0
Darzi|CP|tailor|other||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Mirasi|CP|bard and genealogist|entertainment||1|0|{G3}|N|NA|NA|N|drummers|R1|{G3}|VERIFIED|
Halba|CP|house-servant and farm-servant|other||1|0|{G3}; also 'tribal caste' (§37)|N|N|Y|Y||R1|{G3}; R3:7360|VERIFIED|abstain from beef
Khangar|CP|village watchman|watchman||1|0|{G3}|N|N|Y|N||R1|{G3}; R3:17343|VERIFIED|
Chadar|CP|village watchman|watchman||1|0|{G3}|N|NA|Y|N||R1|{G3}; R2:15627|VERIFIED|
Chauhan|CP|village watchman|watchman||1|0|{G3}|N|N|Y|N||R1|{G3}; R2:16644|VERIFIED|mixed Rajput-tribal descent per Russell
Dahait|CP|village watchman, gatekeeper|watchman||1|0|{G3}|N|NA|Y|NA||R1|{G3}; R2:17313|VERIFIED|
Panka|CP|village watchman; weavers and labourers|watchman|weaving|1|0|{G3}|N|NA|Y|Y|weavers|R1|{G3}; R4:12687|VERIFIED|a weaving caste that is NOT impure in CP (contrast Kori/Ganda/Mahar/Balahi)
Joshi|CP|village priest and astrologer|priesthood||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Garpagari|CP|hail-averter|priesthood||1|0|{G3}|N|NA|Y|N||R1|{G3}; R3:914|VERIFIED|
Gondhali|CP|musician (village priest group)|entertainment||1|0|{G3}|N|NA|Y|N|drummers|R1|{G3}; R3:5930|VERIFIED|
Manbhao|CP|wandering priests and mendicants|priesthood||1|0|{G3}|N|NA|Y|N||R1|{G3}; R4:7037|VERIFIED|
Jangam|CP|wandering priests|priesthood||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Basdewa|CP|wandering mendicants|priesthood||1|0|{G3}|N|N|Y|N||R1|{G3}; R2:8046|VERIFIED|
Satani|CP|wandering priests|priesthood||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Waghya|CP|wandering priests|priesthood||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Barai|CP|betel-vine grower and seller|cultivation||1|0|{G3}|N|NA|Y|N||R1|{G3}; R2:7570|VERIFIED|
Kalar|CP|liquor-vendor|trade||1|0|{G3}; {G2s} ('Lohar, Teli and Kalar, from whom Brahmans will not take water')|N|NA|Y|N|toddy-tappers|R1|{G3}; R3:12242|VERIFIED|distiller/vendor not tapper
Teli|CP|oil-presser|artisan||1|0|{G3}|N|NA|Y|N||R1|{G3}; R4:20889|VERIFIED|only 9% (R1) / ~7% (R4) press oil
Hatwa|CP|pedlar|trade||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Manihar|CP|pedlar|trade||1|0|{G3}|N|N|Y|N||R1|{G3}; R4:7637|VERIFIED|Muslim
Banjara|CP|carrier|trade||1|0|{G3}|N|NA|Y|NA||R1|{G3}|VERIFIED|
Bahelia|CP|fowler and hunter|hunting_fowling||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|R1 §40 names 'hunters and fowlers' among impure callings, yet group list puts them in group 3
Pardhi|CP|fowler and hunter|hunting_fowling||1|0|{G3}|N|NA|Y|NA||R1|{G3}; R4:13992|VERIFIED|same tension as Bahelia
Bahna|CP|cotton-cleaner|other||1|0|{G3}|N|NA|Y|N||R1|{G3}; R2:2854|VERIFIED|entirely lost occupation (R1 §4)
Chhipa|CP|calico-printer and dyer|artisan||1|0|{G3}|N|NA|Y|N||R1|{G3}; R2:16735|VERIFIED|
Chitrakathi|CP|painter, picture-maker|artisan||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Kachera|CP|glass bangle-maker|artisan||1|0|{G3}|N|NA|Y|N||R1|{G3}; R3:11271|VERIFIED|
Kadera|CP|fireworks-maker|artisan||1|0|{G3}|N|NA|Y|N||R1|{G3}; R3:11582|VERIFIED|
Nat|CP|acrobat|entertainment||1|0|{G3}|N|NA|NA|NA||R1|{G3}|VERIFIED|
Gadaria|CP|shepherd|cultivation||1|0|{G3}|N|NA|Y|N||R1|{G3}; R3:235|VERIFIED|
Dhangar|CP|shepherd|cultivation||1|0|{G3}|N|NA|Y|N||R1|{G3}; R2:18728|VERIFIED|
Kuramwar|CP|shepherd (Telugu)|cultivation||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Beldar|CP|digger, navvy|other||1|0|{G3}|N|NA|NA|N||R1|{G3}|VERIFIED|
Murha|CP|digger, navvy|other||1|0|{G3}|N|N|Y|N||R1|{G3}; R4:9882|VERIFIED|
Nunia|CP|salt-refiner, digger|other||1|0|{G3}|N|NA|Y|N||R1|{G3}; R4:11496|VERIFIED|
Kachhi|CP|market-gardener|cultivation||1|0|{G33}|N|NA|Y|N||R1|{G33}; R3:11413|VERIFIED|
Mowar|CP|market-gardener|cultivation||1|0|{G33}|N|NA|NA|N||R1|{G33}|VERIFIED|
Dangri|CP|melon-grower|cultivation||1|0|{G33}|N|NA|Y|N||R1|{G33}; R2:18069|VERIFIED|
Kohli|CP|sugarcane cultivator|cultivation||1|0|{G33}|N|NA|Y|N||R1|{G33}; R3:19468|VERIFIED|
Bhoyar|CP|sugarcane cultivator|cultivation||1|0|{G33}|N|NA|Y|N||R1|{G33}; R2:11778|VERIFIED|
Rajbhar|CP|former labourers, now cultivators|cultivation||1|0|{G33}|N|NA|NA|NA||R1|{G33}|VERIFIED|
Kir|CP|former labourers, now cultivators|cultivation||1|0|{G33}|N|NA|Y|N||R1|{G33}; R3:19011|VERIFIED|
Mana|CP|former labourers, now cultivators|cultivation||1|0|{G33}|N|NA|Y|Y||R1|{G33}; §34|VERIFIED|'tribe as a whole has become a Hindu caste'
Kol (Munda, Ho)|CP|forest tribe|NA||1|0|{G4}|N|N|Y|Y||R1|{G4}; R3:19732|VERIFIED|'in CP they have generally abjured beef'
Bhumij|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Santal|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Kharia|CP|forest tribe|NA||1|0|{G4}|N|N|Y|Y||R1|{G4}; R3:17557|VERIFIED|'now generally abandoned beef'
Korwa|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Korku|CP|forest tribe|NA||1|0|{G4}|N|Y|Y|Y||R1|{G4}; R3:21714|VERIFIED|beef eaten in some localities
Nahal|CP|forest tribe|NA||1|0|{G4}|N|Y|Y|Y||R1|{G4}; R4:10172|VERIFIED|those who graze cattle eat beef
Savar|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Mal|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Gadba|CP|forest tribe|NA||1|0|{G4}|N|Y|Y|Y||R1|{G4}; R3:518|VERIFIED|beef at funeral feast
Gond|CP|forest tribe|NA||1|0|{G4}|N|Y|Y|Y||R1|{G4}; R3:1615|VERIFIED|Raj-Gonds abstain from beef
Oraon|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Khond|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Kolam|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Parja|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Kamar|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Bhatra|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Dhoba|CP|forest tribe|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Kawar|CP|forest tribe (doubtful)|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Dhanwar|CP|forest tribe (doubtful)|NA||1|0|{G4}|N|NA|NA|Y||R1|{G4}|VERIFIED|
Audhelia|CP|labouring caste who keep pigs|agri_labour||0|1|{G5}|N|NA|Y|N||R1|{G5}; R2:1935|VERIFIED|'of mixed descent'
Balahi|CP|weavers; village messengers and watchmen|weaving|watchman|0|1|{G5}|N|Y|Y|N|weavers|R1|{G5}; R2:4243|VERIFIED|beef: only the Nimari Balahis eat dead cattle
Basor|CP|bamboo basket-maker; village musician|artisan|entertainment|0|1|{G5}; also listed in group 3 as 'Basor or Dhulia--Village musician'|N|Y|Y|N|basket-makers;drummers|R1|{G5}; R2:8148|VERIFIED|beef: 'many have now given up cow's flesh'; sensitivity: status 1
Chamar|CP|tanner; labourer|carcass_hide|agri_labour|0|1|{G5}|N|Y|Y|N|leatherworkers|R1|{G5}; R2:15707|VERIFIED|only 12% supported by tanning (R1 §4); majority of Chhattisgarhi Chamars are cultivators with tenant right
Ganda|CP|weaver; village musician|weaving|entertainment|0|1|{G5}|N|NA|Y|N|weavers;drummers|R1|{G5}; R3:696|VERIFIED|
Ghasia|CP|grass-cutter, labourer, sweeper|other|night_soil|0|1|{G5}|N|NA|Y|N||R1|{G5}; R3:1180|VERIFIED|touching a dead cow entails excommunication
Kaikari|CP|vagrant basket-maker|artisan||0|1|{G5}|N|N|Y|NA|basket-makers|R1|{G5}; R3:11893|VERIFIED|eat pork, fowls but not beef
Kanjar|CP|gipsy|other||0|1|{G5}|N|NA|NA|N||R1|{G5}|VERIFIED|
Beria|CP|gipsy|other||0|1|{G5}|N|NA|NA|N||R1|{G5}|VERIFIED|
Sansia (gipsy)|CP|gipsy, thief|other||0|1|{G5}|N|NA|Y|N||R1|{G5}; R4:18809|VERIFIED|
Katia|CP|cotton-spinner|weaving||0|1|{G5}|N|NA|NA|N|weavers|R1|{G5}|VERIFIED|
Kori|CP|weaver; labourer|weaving|agri_labour|0|1|{G5}|N|NA|Y|N|weavers|R1|{G5}; R3:21521|VERIFIED|
Madgi|CP|Telugu tanner and hide-currier|carcass_hide||0|1|{G5}|N|NA|NA|N|leatherworkers|R1|{G5}|VERIFIED|
Mahar|CP|weaver; labourer|weaving|agri_labour;watchman|0|1|{G5}|N|Y|Y|Y|weavers;agri_labourers|R1|{G5}; R4:5237|VERIFIED|'eat the flesh of dead cattle'; Russell asserts non-Aryan origin
Mala|CP|Telugu weaver and labourer|weaving|agri_labour|0|1|{G5}|N|NA|NA|N|weavers|R1|{G5}|VERIFIED|
Mang|CP|broom- and mat-maker; village musician; castrate cattle|artisan|entertainment;corpse|0|1|{G5}|N|Y|NA|N|drummers;basket-makers|R1|{G5}; R4:7289|VERIFIED|some eat beef; hangman and remover of strangers' corpses (R4)
Mehtar|CP|sweeper and scavenger|night_soil||0|1|{G5}|N|Y|Y|N|sweepers|R1|{G5}; R4:8434|VERIFIED|'generally confine themselves to their hereditary occupation of scavenging'; eat carrion
Nambutiri Brahman|KERALA|priests|priesthood||3|0|rubric anchor (Brahman)|N|NA|NA|N||T5|T5 Nambutiri entry|VERIFIED|
Nayar|KERALA|soldiers, landholders|cultivation||2|0|rubric rule (Nayar = clean Sudra; 6 paces from Nambutiri does not make -1)|N|NA|NA|N||PRIOR|T5 (6 paces)|VERIFIED|
Kammalan (Asari)|KERALA|artisans (carpenter, smith)|artisan||-1|1|'pollute Nayars by approaching within twelve feet, and Brahmans by coming within thirty-six feet'|N|NA|NA|N|artisans|T1|T1:3660 (Asari)|VERIFIED|Asari with measuring rod exempt
Kaniyan|KERALA|astrologer|priesthood||-1|1|12 ft from Sudra (Nayar), 24 ft from Brahman (Travancore)|N|NA|NA|N||PRIOR|T3:5106 (Kaniyan)|VERIFIED|'punctilious cleanness' yet distance-polluting
Kanakkan|KERALA|agrestic labourers (Cochin)|agri_labour||-1|1|48 ft from high-caste Hindus|N|NA|NA|NA|agri_labourers|PRIOR|T3:4301|VERIFIED|occupation not re-read this session
Kudan|KERALA|NA|NA||-1|1|48 ft from all high-caste Hindus|N|NA|NA|NA||PRIOR|T4:2665|VERIFIED|
Ulladan|KERALA|NA|NA||-1|1|'approach within sixty-four feet pollutes Brahmans, and all higher castes, including the Sudras (Nayars)'|N|NA|NA|NA||T7|T7:6334|VERIFIED|
Vettuvan|KERALA|NA|NA||-1|1|64 ft from higher castes; 24 ft from Kammalar|N|NA|NA|NA||PRIOR|T7:11525|VERIFIED|
Pulayan/Cheruman|KERALA|agrestic labourers/serfs|agri_labour||-1|1|Pulaya 64 ft from Nayars (S. Cochin); Cheruman 30 ft from any superior caste|N|Y|NA|NA|agri_labourers|PRIOR|T2:1381 (Cheruman)|VERIFIED|beef: 'Pula Cherumas are said to eat beef, and sell the hides of cattle'
Paraiyan (Kerala)|KERALA|agricultural labourer/drummer|agri_labour|entertainment|-1|1|128 ft from Brahmans, 'double the distance required of a Pulaya' (Pulaya: 64 ft from Nayar)|Y|NA|NA|N|agri_labourers;drummers|PRIOR|T6:2253|VERIFIED|-1 inferred via Pulaya comparison
Panan|KERALA|exorcists, devil-dancers; umbrella-makers; barbers of polluting classes|entertainment|barbering|-1|1|pollution distance 36 ft (higher castes); keep Pulayas 32 ft|Y|NA|NA|NA|drummers|T6|T6:876|VERIFIED|'higher castes' assumed to include Nayars (inferred)
Nayadi|KERALA|beggars|other||-1|1|'approach within three hundred feet ... contaminate a Brahman'; 100 ft from upper castes|N|N|NA|NA||T5|T5:7986|VERIFIED|abstain from beef
Ernadan|KERALA|hill tribe|NA||-1|1|polluting within 100 yards of higher castes|N|NA|NA|Y||PRIOR|Thurston Vol 2 (Ernadan)|VERIFIED|
Vilkurup|KERALA|NA|NA||-1|1|32 ft from Brahmans and Nayars|N|NA|NA|NA||PRIOR|Thurston (Vilkurup)|VERIFIED|
Mannan (Malabar washermen)|KERALA|washermen for polluting castes and for higher castes under pollution|laundering||0|1|'at other times these [clothes] cause pollution to them'; 24 ft from Brahmans|N|NA|NA|NA|washermen|T7|T7:9245 (Vannan entry, quoting Francis)|VERIFIED|distance documented only vs Brahmans so coded 0 not -1
Velan|KERALA|NA|NA||0|1|24 ft from Brahmans|Y|NA|NA|NA||PRIOR|T7:10014|VERIFIED|
Tiyan|KERALA|toddy-drawers|toddy||-1|1|36 paces from Nambutiri (T5); 16 ft from Nayar only in secondary 'Hutton' scale|Y|N|NA|N|toddy-tappers|PRIOR|T7:1147; T5 ladder|SECONDARY|beef forbidden 'as in the case of all Hindus'
Izhava (Travancore)|KERALA|toddy-drawers|toddy||NA|NA|'Over several temples the Travancore Izhavas have a joint right with the Nayars'|N|NA|NA|N|toddy-tappers|T2|T2:11817|VERIFIED|status ambiguous in Thurston
Malabar barber|KERALA|barber|barbering||NA|NA|12 paces from Nambutiri only (vs Nayar 6)|N|NA|NA|N|barbers|PRIOR|T5 ladder|VERIFIED|
Malayan|KERALA|NA|NA||NA|NA|64 paces from Nambutiri only|N|NA|NA|NA||PRIOR|T5 ladder; T4:12601|VERIFIED|
Mukkuvan|KERALA|fishermen|fishing||NA|NA|'not admitted to enter within the precincts of any of the temples' (no person-pollution statement)|N|NA|NA|N|fishermen|T5|T5:3129|VERIFIED|
Valan|KERALA|fishermen (Cochin)|fishing||NA|NA|worship 'standing at a long distance from the outer walls' of temples|N|NA|NA|N|fishermen|T7|T7:8252|VERIFIED|
Chaliyan|KERALA|weavers|weaving||NA|NA|silent|N|NA|NA|N|weavers|T2|T2:348|VERIFIED|
Paraiyan|MADRAS|agricultural labourers; drummers|agri_labour|entertainment|0|1|Sonnerat quoted: 'If any Indian whatever ... touches a Paraiya, he is obliged to purify himself in a bath'; barred from wells of other castes|N|Y|NA|N|agri_labourers;drummers|T6|T6:2253; beef via Pallan entry T5:13610|VERIFIED|18th-c. observer quoted by Thurston
Pallan|MADRAS|agricultural labourers|agri_labour||0|1|'Personal contact with them is avoided by all respectable men, and they are never permitted to dwell within the limits of a village'|N|N|NA|N|agri_labourers|T5|T5:13610|VERIFIED|'superior to Paraiyans and Chakkiliyans, as they do not eat beef'
Chakkiliyan|MADRAS|leather-workers; remove dead cattle|carcass_hide||0|1|'on all hands regarded as unclean' (Shanan entry T6:10541); 'lowest rank'|N|Y|NA|N|leatherworkers|T2|T2:101; T6:10541|VERIFIED|'will eat any flesh, including beef'
Madiga|MADRAS|leather-workers|carcass_hide|entertainment|0|1|separate wells for Malas and Madigas; Mangala barbers shave only 'non-polluting castes' and lend razors to Madigas and Malas|Y|Y|NA|N|leatherworkers|T4|T4:8527; T4:12962|VERIFIED|'eating of carrion is now forbidden' (caste reform)
Mala|MADRAS|musicians; weavers of coarse cloth; labourers|weaving|entertainment;agri_labour|0|1|'debarred entrance to the temples and the use of the ordinary village wells, and have to serve as their own barbers and washermen'|N|Y|NA|N|weavers|T4|T4:9602|VERIFIED|eat beef
Holeya|MADRAS|agrestic labourers (Kanara/Mysore)|agri_labour||0|1|'the outcastes, i.e., the Holeyas and Madigs'; name derived 'from hole, pollution'|Y|Y|NA|N|agri_labourers|T2|T2:9928|VERIFIED|occupation not re-read
Domb|MADRAS|NA|NA||0|1|'regarded as a low and polluting class'|N|Y|NA|NA||T2|T2:5160|VERIFIED|eat beef and animals that died a natural death
Mangala|MADRAS|barber (Telugu)|barbering||NA|0|'carries no pollution with him, when he is not actually engaged in his professional duties'|N|NA|NA|N|barbers|T4|T4:12962|VERIFIED|ordinal level not stated
Bhondari|MADRAS|barber (Oriya)|barbering||NA|0|'the touch of a Bhondari at other times is not regarded as polluting'|N|NA|NA|N|barbers|T1|T1:8655|VERIFIED|
Bestha|MADRAS|fishermen, palanquin-bearers (Telugu)|fishing|other|NA|0|'employ Brahmans ... for their domestic ceremonies'|Y|NA|N|N|fishermen|T1|T1:8298|VERIFIED|prohibit widow remarriage
Shanan|MADRAS|toddy-drawers|toddy||NA|0|position 'just above that of Pallas, Pariahs, and Chucklies, who are on all hands regarded as unclean'|Y|NA|NA|N|toddy-tappers|T6|T6:10541|VERIFIED|Travancore/temple-entry disputes not coded
Ambattan|MADRAS|barber, musician, 'medicine-man'|barbering||NA|NA|only Manu-based and Puri statements|N|NA|NA|N|barbers|T1|T1:2789|VERIFIED|
Vannan|MADRAS|washermen (Tamil)|laundering||NA|NA|silent|N|NA|NA|N|washermen|T7|T7:9245|VERIFIED|
Tsakala|MADRAS|washermen (Telugu)|laundering||NA|NA|silent|N|NA|NA|N|washermen|T7|T7:5848|VERIFIED|
Agasa|MADRAS|washermen (Kannada)|laundering||NA|NA|silent|N|NA|NA|N|washermen|T1|T1:2330|VERIFIED|
Kusavan|MADRAS|potters (Tamil)|artisan||NA|NA|Brahmans buy their pots for temples (no person-status statement)|N|NA|NA|N|potters|T4|T4:5513|VERIFIED|
Kaikolan|MADRAS|weavers (Tamil)|weaving||NA|NA|silent|N|NA|NA|N|weavers|T3|T3:921|VERIFIED|
Sale|MADRAS|weavers (Telugu)|weaving||NA|NA|silent|N|NA|NA|N|weavers|T6|T6:7724|VERIFIED|
Devanga|MADRAS|weavers|weaving||NA|NA|silent|N|NA|NA|N|weavers|T2|T2:4546|VERIFIED|
Pattanavan|MADRAS|sea fishermen (Tamil)|fishing||NA|NA|only intra-low-caste food rule|N|NA|NA|N|fishermen|T6|T6:5109|VERIFIED|
Sembadavan|MADRAS|fresh-water fishermen (Tamil)|fishing||NA|NA|silent|N|NA|NA|N|fishermen|T6|T6:10162|VERIFIED|
Idiga|MADRAS|toddy-drawers (Telugu)|toddy||NA|NA|silent|N|NA|NA|N|toddy-tappers|T2|T2:11052|VERIFIED|
Billava|MADRAS|toddy-drawers (Tulu)|toddy||NA|NA|silent|N|NA|NA|N|toddy-tappers|T1|T1:9040|VERIFIED|
Valluvan|MADRAS|priests of Paraiyans|priesthood||NA|NA|silent|N|N|NA|N||T7|T7:8906|VERIFIED|abstain from beef
Bhangi|NWP|sweeper|night_soil||0|1|Nesfield: 'a Hindu must give up whatever he is doing when he is touched by a sweeper'; Baghel Rajputs 'will not touch a Bhangi, Dom, Dhobi'|N|NA|NA|N|sweepers|C1|C1:14407; C1:8434|VERIFIED|
Chamar|NWP|tanner, labourer|carcass_hide|agri_labour|0|1|Audhiya 'object to touch none but a sweeper or Chamar' (C1:7874); Russell: 'despised as impure ... like the Chamars of northern India' (R2)|N|NA|NA|N|leatherworkers|C1|C1:7874; R2 (Bhuiya/aboriginal passage)|VERIFIED|Crooke's own Chamar article is in Vol II (not available)
Dhobi|NWP|washerman|laundering||0|1|Baghel Rajputs 'will not touch a Bhangi, Dom, Dhobi' (C1:8434); Bansphor 'will not ... touch a Dom, Dhobi' (C1:10919)|N|NA|NA|N|washermen|C1|C1:8434; C1:10919|VERIFIED|contrast CP Dhobi = group 3 (not impure)
Dom|NWP|NA|NA||0|1|Baghel and Bansphor will not touch a Dom|N|NA|NA|NA|sweepers;basket-makers|C1|C1:8434; C1:10919|VERIFIED|Crooke's Dom article in Vol II (not available)
Balahar|NWP|NA|NA||0|1|'No other caste will touch anything from their hands'|N|NA|NA|NA||C1|C1:9549|VERIFIED|
Bari|NWP|leaf-plate maker, torch-bearer|other||2|0|'In Mirzapur all Hindus drink water touched by them'|N|NA|NA|NA||C1|C1:12092|VERIFIED|
Beldar|NWP|navvy, digger|other||2|0|'in Gorakhpur ... Brahmans and Kshatriyas drink water from their hands' (though they eat pork)|N|NA|NA|N||C1|C1:13574|VERIFIED|
Kahar|NWP|palanquin-bearer, household servant|other||2|0|Russell: 'Brahmans in northern India will take water and food cooked in butter from his hands'|N|NA|NA|N||R2|R2 (Dhimar/Kahar passage)|VERIFIED|cross-regional statement by Russell
Baghel|NWP|Rajput clan|cultivation||3|0|Rajput clan; 'Brahmans and Rajputs drink water from their hands'|N|N|NA|N||C1|C1:8434|VERIFIED|
Agariya|NWP|iron-smelters (Dravidian tribe)|artisan||NA|NA|'do not employ a Dhobi ... very low stage of ceremonial purity'|N|Y|NA|Y||C1|C1:4668|VERIFIED|
Aheriya|NWP|hunters, fowlers|hunting_fowling||NA|NA|silent on touch|N|NA|NA|NA||C1|C1:6157|VERIFIED|
Bawariya|NWP|hunters|hunting_fowling||NA|NA|silent on touch|N|N|NA|NA||C1|C1:13219|VERIFIED|hold the cow sacred
Bansphor|NWP|bamboo-workers|artisan||NA|NA|silent on touch|N|N|NA|NA|basket-makers|C1|C1:10919|VERIFIED|
Basor (NWP)|NWP|bamboo-workers|artisan||NA|NA|silent on touch|N|Y|NA|NA|basket-makers|C1|C1:12978|VERIFIED|eat beef and pork
Bajgi|NWP|musicians|entertainment||NA|NA|silent|N|N|NA|NA|drummers|C1|C1:9460|VERIFIED|
Kumhar|BENGAL|potter|artisan||2|0|'In Bengal the Kumhars have a much higher status and Brahmans will take water from their hands'|N|NA|NA|N|potters|R4|R4 Kumhar article|VERIFIED|cross-regional statement by Russell
Lohar|BENGAL|blacksmith|artisan||2|0|'In Bengal ... the Lohar ranks as the equal of Koiris and Kurmis, and Brahmans will take water from his hands'|N|NA|NA|N|artisans|R4|R4 Lohar article (l.~5033)|VERIFIED|cross-regional statement by Russell
Tanti|BENGAL|weaver of fine cloth|weaving||2|0|'In Bengal Brahmans will take water from Tantis'|N|NA|NA|N|weavers|R1|R1:3760 §40; R3 (Koshti)|VERIFIED|Russell: 'higher status is a consequence of the lucrative ... nature of their occupation'
Bhuiya|BENGAL|forest tribe (Chota Nagpur)|NA||2|0|Risley quoted: Bhuiyas 'in parts of Chota Nagpur been recognised as Jal-Acharani'|N|NA|NA|Y||R1|R1:3150 §31 (quoting Risley)|SECONDARY|
Musahar|BENGAL|NA|NA||0|1|Bhuiyas 'degraded into the servile and impure caste of Musahars'|N|NA|NA|Y||R4|R4 (Rajwar article)|VERIFIED|
Rajwar|BENGAL|NA|NA||0|1|'are also looked upon as impure' (Bengal); Bihar: 'very impure ... will not take water from their hands'|N|NA|NA|Y||R4|R4 (Rajwar article)|VERIFIED|
Ganda|BENGAL|weaver, village musician (Chota Nagpur and Uriya Districts)|weaving|entertainment|0|1|'A servile and impure caste of Chota Nagpur and the Uriya Districts'|N|NA|NA|N|weavers|R3|R3 (Ganda article opening)|VERIFIED|region = Chota Nagpur/Orissa (Bengal Presidency in 1891)
Mahar|BOMBAY|menials, labourers, village watchmen|weaving|agri_labour;watchman|0|1|'The impure caste of ... the Maratha country'; Bombay spit-pot/thorn-branch rules (historical, R1 §40)|N|Y|NA|Y|weavers;agri_labourers|R4|R4:5237; R1:3660|VERIFIED|occupation coded as in CP for comparability
"""
cols=['caste','region','occupation_text','occupation_category','occupation_secondary','status_ord','untouchable','status_basis','status_inferred','beef_carrion','widow_remarriage','tribal_origin_claim','ident_set','source','loc','verification','note']
rows=[]
for ln in rows_txt.strip().split('\n'):
    f=ln.split('|')
    assert len(f)==len(cols), (len(f), ln[:60])
    d=dict(zip(cols,f)); d['source']=SRC[d['source']]
    oc=d['occupation_category']; d['pathogen_contact']='NA' if oc=='NA' else str(CONTACT.get(oc,0))
    d['sc_1936']='NA'; d['sc_1950']='NA'
    d['cross_regional_report']='Y' if (d['region'] in ('BENGAL','BOMBAY') or d['caste']=='Kahar' and d['region']=='NWP') else 'N'
    rows.append(d)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'caste_occupation_status.csv')
allc=cols[:5]+['pathogen_contact']+cols[5:]+['sc_1936','sc_1950','cross_regional_report']
with open(out,'w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=allc); w.writeheader(); w.writerows(rows)
import collections
print(len(rows),'rows'); print(collections.Counter(r['region'] for r in rows))
print('coded untouchable:',collections.Counter((r['region'],r['untouchable']) for r in rows))
