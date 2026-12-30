"""Builds textual_mixed_castes.csv, textual_mixed_castes_by_caste.csv and candala_chronology.csv.
Every row was coded by hand from passages read on 2026-12-30 (see textual_evidence.md). Coding rules: textual_analysis_plan.md."""
import csv, os, sys, collections
K = 'https://github.com/vishvAsa/kalpantaram/blob/content/dharmaH/'
OLI = K + 'smRtiH/olivelle_dharmasutras/'
KANE2 = K + 'nibandhaH/en/kANe/history/v2p1/02_varNa.md'
KANE4 = K + 'nibandhaH/en/kANe/history/v2p1/04_Untouchability.md'
HELL = 'https://github.com/OliverHellwig/sanskrit/blob/master/'
MANU_SKT = HELL + 'corpus/GRETIL/sa_manusmRti.txt (Sanskrit seen via the copy downloaded in the earlier session; path as in Hellwig repo)'
TXT = {  # key: (name, approx_date, url, order)
 'G':  ('Gautama Dharmasutra', 'c. 3rd-2nd c. BCE (Olivelle 1999 intro: yavana puts upper limit mid-3rd c. BCE); Kane 600-400 BCE', OLI + '02_gautama.md', 1),
 'Gs': ('Gautama Dharmasutra (view of some)', 'as Gautama', OLI + '02_gautama.md', 2),
 'B':  ('Baudhayana Dharmasutra', 'c. 2nd c. BCE (Olivelle: not before mid-2nd c. BCE); Kane 500-200 BCE', OLI + '03_baudhayana.md', 3),
 'Bs': ('Baudhayana Dharmasutra (view of some)', 'as Baudhayana', OLI + '03_baudhayana.md', 4),
 'Va': ('Vasistha Dharmasutra', 'c. 1st c. BCE-1st c. CE (Olivelle); Kane 300-100 BCE', OLI + '04_vasistha.md', 5),
 'A':  ('Arthasastra (Kautilya) 3.7', 'c. 1st c. BCE-3rd c. CE (Olivelle 2013; conventional, not verified this session)', KANE2, 6),
 'M':  ('Manusmrti', 'c. 2nd c. CE (Olivelle 2005; not re-checked this session)', K + 'smRtiH/manuH/sarva-prastutiH/10.md', 7),
 'Y':  ('Yajnavalkyasmrti', 'c. 4th-5th c. CE (conventional; not verified this session)', K + 'smRtiH/yAJNavalkyaH/sarva-prastutiH/01_AchAraH/04_varNa-jAti-viveka-prakaraNam.md', 8),
 'N':  ('Naradasmrti (stripumsa)', 'c. 5th-6th c. CE (conventional; not verified this session)', K + 'smRtiH/nAradaH/vyavahArapadAni/12_strIpuMsayogaH.md', 9),
 'Vi': ('Visnusmrti', 'c. 7th c. CE (Olivelle 2009; not verified this session)', K + 'smRtiH/viShNuH/016.md', 10),
}
VN = {'B': 'Brahmin', 'K': 'Ksatriya', 'V': 'Vaisya', 'S': 'Sudra'}
VR = {'B': 1, 'K': 2, 'V': 3, 'S': 4}
ROWS = []
def R(t, v, given, norm, f, m, occ='', cat='', pc='', pcmin=None, inf=0, st='', gen='', genlvl=0, s=1, sch=None, lin='', ver='VERIFIED', note='', gap=None, ut=None, url=None):
    ROWS.append(dict(t=t, v=v, given=given, norm=norm, f=f, m=m, occ=occ, cat=cat, pc=pc, pcmin=(pc if pcmin is None else pcmin), inf=inf,
                     st=st, gen=gen, genlvl=genlvl, s=s, sch=(s if sch is None else sch), lin=lin, ver=ver, note=note, gap=gap, ut=ut, url=url))
# ---------------- Gautama 4.16-28 (Olivelle numbering; Kane/Buhler IV.14-21 = Olivelle 4.16-23, offset +2)
gn = 'Olivelle 4.16-17 = Kane/Buhler Gaut. IV.14-15. Order-to-parent mapping per Haradatta as reported by Kane'
gv = 'VERIFIED (Olivelle transl.); father-mother mapping QUOTED (Haradatta via Kane)'
g25 = '4.25 children born in the reverse order are outside the Law'
g26 = '4.26 as also those born to a Sudra woman (outside the Law)'
g27 = '4.27 a child of a Sudra man from a woman of a different class shall be treated like an outcaste'
CAND_G = ("4.28 'the one listed last being the vilest' (after 4.27); 14.30 touching a Candala -> bathe with clothes on; "
          "15.24 an ancestral offering is ruined if seen by a dog, a Candala or an outcaste; 16.19 recitation suspended when a corpse or a Candala is in the village")
R('G', '4.16', 'Savarna', 'Savarna_G', 'B', 'K', ver=gv, note=gn)
R('G', '4.16', 'Ambastha', 'Ambastha', 'K', 'V', ver=gv, note=gn)
R('G', '4.16', 'Ugra', 'Ugra', 'V', 'S', gen=g26, genlvl=2, ver=gv, note=gn)
R('G', '4.16', 'Nisada', 'Nisada', 'B', 'V', ver=gv, note=gn)
R('G', '4.16', 'Dausyanta', 'Dausyanta', 'K', 'S', gen=g26, genlvl=2, ver=gv, note=gn)
R('G', '4.16', 'Parasava', 'Parasava', 'B', 'S', gen=g26, genlvl=2, ver=gv, note=gn)
R('G', '4.17', 'Suta', 'Suta', 'K', 'B', gen=g25, genlvl=2, ver=gv, note=gn)
R('G', '4.17', 'Magadha', 'Magadha', 'V', 'K', gen=g25, genlvl=2, ver=gv, note=gn)
R('G', '4.17', 'Ayogava', 'Ayogava', 'S', 'V', gen=g25 + '; ' + g27, genlvl=2, ver=gv, note=gn)
R('G', '4.17', 'Ksattr', 'Ksattr', 'V', 'B', gen=g25, genlvl=2, ver=gv, note=gn)
R('G', '4.17', 'Vaideha', 'Vaidehaka', 'S', 'K', gen=g25 + '; ' + g27, genlvl=2, ver=gv, note=gn)
R('G', '4.17', 'Candala', 'Candala', 'S', 'B', st=CAND_G, gen=g25 + '; ' + g27, genlvl=2, s=3, sch=3, ver=gv, note=gn)
gsn = "4.18-21 explicitly 'respectively'; 4.21 'That is the opinion of some'"
for v, given, norm, f, m in [('4.18', 'Suta', 'Suta', 'K', 'B'), ('4.18', 'Magadha', 'Magadha', 'V', 'B'), ('4.19', 'Murdhavasikta', 'Murdhavasikta', 'B', 'K'),
        ('4.19', 'Dhivara', 'Dhivara', 'V', 'K'), ('4.19', 'Pulkasa', 'Pulkasa', 'S', 'K'), ('4.20', 'Bhrjyakantha', 'Bhrjyakantha', 'B', 'V'),
        ('4.20', 'Mahisya', 'Mahisya', 'K', 'V'), ('4.20', 'Vaideha', 'Vaidehaka', 'S', 'V'), ('4.21', 'Parasava', 'Parasava', 'B', 'S'),
        ('4.21', 'Yavana', 'Yavana', 'K', 'S'), ('4.21', 'Karana', 'Karana', 'V', 'S')]:
    prat = VR[m] < VR[f]
    gen = (g25 + ('; ' + g27 if f == 'S' else '')) if prat else (g26 if m == 'S' else '')
    R('Gs', v, given, norm, f, m, gen=gen, genlvl=2 if gen else 0, note=gsn + ('; name means fisherman but no occupation is assigned' if given == 'Dhivara' else ''))
R('Gs', '4.18', 'Candala', 'Candala', 'S', 'B', st=CAND_G.split('; ', 1)[1], gen=g25 + '; ' + g27, genlvl=2, s=3, sch=1,
  note=gsn + "; 4.28 'vilest' not applied in chapter-only score because its referent under this view is ambiguous")
# ---------------- Baudhayana 1.16.6-1.17.15 (Olivelle; = Kane/Buhler I.8-9)
bn = 'Olivelle 1.16-17 = Kane/Buhler Baud. I.8-9'
bgen = "1.16.16 / 1.17.15 'sons born from a union between people of different classes are Vratyas'"
CAND_B = ("1.9.5 a Brahmin who touches a Candala bathes with clothes on; 1.9.7 seats, beds, vehicles... in contact with Candalas purified by wind; "
          "1.11.36 touching a dog or Candala -> bath; 2.4.13 penance for sex with a Candala woman")
R('B', '1.17.3', 'Ambastha', 'Ambastha', 'B', 'V', gen=bgen, genlvl=2, note=bn)
R('B', '1.17.3', 'Nisada', 'Nisada', 'B', 'S', st="1.16.13-14 a fifth-generation son of a Nisada by a Nisada woman 'rids himself of the Sudra status'; may be initiated; sixth may be sacrificed for",
  gen=bgen, genlvl=2, s=0, sch=0, note=bn)
R('Bs', '1.17.4', 'Parasava', 'Parasava', 'B', 'S', gen=bgen, genlvl=2, note=bn + "; 'or, according to some, a Parasava'")
R('B', '1.17.5', 'Ugra', 'Ugra', 'K', 'S', gen=bgen, genlvl=2, note=bn)
R('B', '1.17.6', 'Rathakara', 'Rathakara', 'V', 'S', gen=bgen, genlvl=2, note=bn + '; listed first in 1.17.1')
R('B', '1.17.7', 'Magadha', 'Magadha', 'S', 'V', gen=bgen, genlvl=2, note=bn)
R('B', '1.17.7', 'Ksattr', 'Ksattr', 'S', 'K', gen=bgen, genlvl=2, note=bn)
R('B', '1.17.7', 'Candala', 'Candala', 'S', 'B', st=CAND_B, gen=bgen, genlvl=2, s=3, sch=1, note=bn + '; status markers are outside the mixed-caste chapter')
R('B', '1.17.8', 'Ayogava', 'Ayogava', 'V', 'K', gen=bgen, genlvl=2, note=bn)
R('B', '1.17.8', 'Vaidehaka', 'Vaidehaka', 'V', 'B', gen=bgen, genlvl=2, note=bn)
R('B', '1.17.8', 'Suta', 'Suta', 'K', 'B', gen=bgen, genlvl=2, note=bn)
b168 = "1.16.8 lists Ayogava, Magadha, Vaina, Ksattr, Pulkasa, Kukkuta, Vaidehaka, Candala as 'born from wives in the reverse order'"
R('B', '1.16.9', 'Svapaka', 'Svapaka', 'Ambastha', 'Brahmin (woman of the first class)', gen=bgen, genlvl=2, lin=1, note=bn + '; mother varna above father group')
R('B', '1.16.10', 'Vaina', 'Vena', 'Ugra', 'Ksatriya', gen=bgen, genlvl=2, lin=1, note=bn + '; ' + b168)
R('B', '1.16.11', 'Pulkasa', 'Pulkasa', 'Nisada', 'Vaisya', gen=bgen, genlvl=2, lin=1, note=bn + '; ' + b168)
R('B', '1.16.12', 'Kukkuta', 'Kukkuta', 'Vaisya', 'Nisada', gen=bgen, genlvl=2, lin=1, note=bn + "; 'the inverse produces a Kukkuta' (reading of 'inverse' ambiguous); " + b168)
R('B', '1.17.11', 'Svapaka', 'Svapaka', 'Ugra', 'Ksattr', gen=bgen, genlvl=2, lin=1, note=bn + '; mother from a pratiloma caste; contradicts 1.16.9')
R('B', '1.17.12', 'Vaina', 'Vena', 'Vaidehaka', 'Ambastha', gen=bgen, genlvl=2, lin=1, note=bn + '; father from a pratiloma caste; contradicts 1.16.10')
R('B', '1.17.13', 'Pulkasa', 'Pulkasa', 'Nisada', 'Sudra', gen=bgen, genlvl=2, lin=0, note=bn + '; contradicts 1.16.11')
R('B', '1.17.14', 'Kukkuta', 'Kukkuta', 'Sudra', 'Nisada', gen=bgen, genlvl=2, lin=1, note=bn)
# ---------------- Vasistha 18.1-10 (Olivelle)
v7 = "18.7 those 'tainted with the attributes arising from relationships in the inverse order of class... are devoid of virtue and good conduct'"
CAND_V = ("11.9 food thrown on the ground for dogs, Candalas, outcastes and crows; 13.11 no recitation where there is a corpse or a Candala; 20.17 eating a Candala's food -> re-initiation; "
          "23.33 touching a dog, Candala or outcaste -> bath with clothes on; 23.34 on hearing the sound of an outcaste or Candala, remain silent and fast three days; 23.41 penance for sex with a Candala woman")
R('Va', '18.1', 'Candala', 'Candala', 'S', 'B', st=CAND_V, gen=v7, genlvl=2, s=3, sch=1, note='status markers are outside the mixed-caste chapter')
R('Va', '18.2', 'Vaina', 'Vena', 'S', 'K', gen=v7, genlvl=2)
R('Va', '18.3', 'Antyavasayin', 'Antyavasayin', 'S', 'V', gen=v7, genlvl=2, note='name means roughly one who dwells at the end/edge; no occupation or marker in Vas.')
R('Va', '18.4', 'Ramaka', 'Ramaka', 'V', 'B', gen=v7, genlvl=2)
R('Va', '18.5', 'Pulkasa', 'Pulkasa', 'V', 'K', gen=v7, genlvl=2)
R('Va', '18.6', 'Suta', 'Suta', 'K', 'B', gen=v7, genlvl=2)
R('Va', '18.8', 'Ambastha', 'Ambastha', 'twice-born (B/K/V, unspecified)', 'woman one class lower', gap=1, ut='anuloma', note="18.8 'one, two, or three classes below... Ambasthas, Ugras, and Nisadas, respectively'")
R('Va', '18.8', 'Ugra', 'Ugra', 'twice-born (B/K, unspecified)', 'woman two classes lower', gap=2, ut='anuloma', note='as above')
R('Va', '18.8', 'Nisada', 'Nisada', 'B', 'S', note='three classes below = Brahmin x Sudra (Kane concurs)')
R('Va', '18.9', 'Parasava', 'Parasava', 'B', 'S', st="18.10 'a Parasava is neither fully alive nor fully a corpse'; 18.11-13 Sudras are a cremation ground", s=2, sch=2)
# ---------------- Manu 10 (Buhler, verified verse by verse)
mg = "10.6/10.10 anulomas of 2-3 steps 'blamed on account of the fault in their mothers', 'base-born (apasada)'"
mgp = "10.16-17 the six pratilomas are 'base-born (apasada)'; 10.41 those born of violation are 'equal to Sudras' in duties"
CAND_M = ("'the lowest of men' (adhamo nrnam, 10.12, 10.16; 10.26); 10.51 dwellings outside the village, apapatra, wealth = dogs and donkeys; 10.52 garments of the dead, broken dishes, black iron ornaments, always wander; "
          "10.53 no intercourse with the righteous, marry among equals; 10.54 food given in a broken dish, may not walk in villages/towns at night; 10.55 marks at the king's command; "
          "also 3.239 must not see Brahmins eat; 4.79 one should not dwell with Candalas; 5.85 touching a Candala (divakirti) -> bath; 11.175; 12.55")
CORPSE = "'carry out the corpses (of persons) who have no relatives' (10.55); 'by the king's order... execute the criminals... take the clothes, the beds, and the ornaments of (such) criminals' (10.56)"
R('M', '10.8; occ 10.47', 'Ambashtha', 'Ambastha', 'B', 'V', occ="'the art of healing' (10.47)", cat='medicine', pc=1, gen=mg, genlvl=2)
R('M', '10.8; occ 10.48', 'Nishada (also called Parasava)', 'Nisada', 'B', 'S', occ="'killing fish' (matsyaghata, 10.48)", cat='fishing', pc=1, gen=mg, genlvl=2,
  st='4.215 food of a nisada not to be eaten (food-ban list; not scored)', note='Buhler: Govindaraja/Narayana think the fishing Nisada of 10.48 may be the pratiloma Nisada')
R('M', '10.9; occ 10.49', 'Ugra', 'Ugra', 'K', 'S', occ="'catching and killing (animals) living in holes' (10.49)", cat='hunting/trapping', pc=1,
  st="'ferocious in his manners, and delighting in cruelty' (10.9)", s=2, gen=mg, genlvl=2)
R('M', '10.11; occ 10.47', 'Suta', 'Suta', 'K', 'B', occ="'the management of horses and of chariots' (10.47)", cat='chariot/horses', pc=0, gen=mgp, genlvl=2)
R('M', '10.11; occ 10.47', 'Magadha', 'Magadha', 'V', 'K', occ="'trade' (10.47)", cat='trade', pc=0, gen=mgp, genlvl=2)
R('M', '10.11; occ 10.47', 'Vaideha', 'Vaidehaka', 'V', 'B', occ="'the service of women' (10.47)", cat='attending women', pc=0, gen=mgp, genlvl=2)
R('M', '10.12; occ 10.48', 'Ayogava', 'Ayogava', 'S', 'V', occ="'carpenters' work' (10.48)", cat='carpentry', pc=0,
  st="10.35 Ayogava women 'wear the clothes of the dead, are wicked, and eat reprehensible food'", s=2, gen=mgp, genlvl=2)
R('M', '10.12; occ 10.49', 'Kshattri', 'Ksattr', 'S', 'K', occ="'catching and killing (animals) living in holes' (10.49)", cat='hunting/trapping', pc=1, gen=mgp, genlvl=2)
R('M', '10.12; 10.51-56', 'Kandala (candala)', 'Candala', 'S', 'B', occ=CORPSE, cat='corpse/execution', pc=2, st=CAND_M, s=3, gen=mgp, genlvl=2)
R('M', '10.15', 'Avrita', 'Avrta', 'B', 'Ugra', lin=0)
R('M', '10.15', 'Abhira', 'Abhira', 'B', 'Ambastha', lin=0)
R('M', '10.15; occ 10.49', 'Dhigvana', 'Dhigvana', 'B', 'Ayogava', occ="'working in leather' (10.49)", cat='leather', pc=2, lin=1)
R('M', '10.18; occ 10.49', 'Pukkasa', 'Pulkasa', 'Nisada', 'Sudra', occ="'catching and killing (animals) living in holes' (10.49)", cat='hunting/trapping', pc=1, lin=0,
  st="4.79 one should not dwell with patitas, Candalas, Pulkasas...; 12.55 a Brahmin-killer enters the wombs of dogs, pigs... Candalas and Pukkasas", s=2, sch=1)
R('M', '10.18', 'Kukkutaka', 'Kukkuta', 'Sudra', 'Nisada', lin=1)
R('M', '10.19; 10.51-56', 'Svapaka', 'Svapaka', 'Ksattr', 'Ugra', occ=CORPSE + ' (10.51-56 apply to Candalas and Svapacas jointly)', cat='corpse/execution', pc=2, lin=1,
  st='10.51-55 bundle as for Candala (dwelling outside the village, apapatra, dogs and donkeys, clothes of the dead, broken dishes, no night movement); 3.92 offering set on the ground for dogs, patitas, svapacas, the sinfully diseased, crows, insects', s=3)
R('M', '10.19; occ 10.49', 'Vena', 'Vena', 'Vaidehaka', 'Ambastha', occ="'playing drums' (10.49)", cat='drums/music', pc=0, lin=1, st='4.215 food of a vena not to be eaten (food-ban list; not scored)')
m35 = "10.35 'those three base-born ones (apasada)'; their Ayogava mothers wear clothes of the dead"
R('M', '10.32', 'Sairandhra', 'Sairandhra', 'Dasyu', 'Ayogava', occ="'skilled in adorning and attending (his master)... (or) subsists by snaring (animals)'", cat='service/snaring', pc=1, pcmin=0, lin=1,
  st="'(though) not a slave, lives like a slave'", gen=m35, genlvl=2)
R('M', '10.33', 'Maitreyaka', 'Maitreyaka', 'Vaidehaka', 'Ayogava', occ="'ringing a bell at the appearance of dawn, continually praises (great) men'", cat='praise/bard', pc=0, lin=1, gen=m35, genlvl=2)
R('M', '10.34', 'Margava (Dasa, Kaivarta)', 'Margava', 'Nisada', 'Ayogava', occ="'subsists by working as a boatman'", cat='boat work', pc=0, lin=1, gen=m35, genlvl=2)
R('M', '10.36', 'Karavara', 'Karavara', 'Nisada', 'Vaidehaka', occ="'works in leather' (carmakara)", cat='leather', pc=2, lin=1)
R('M', '10.36; occ 10.48', 'Andhra', 'Andhra', 'Vaidehaka', 'Karavara (per Buhler bracket)', occ="'the slaughter of wild animals' (10.48)", cat='hunting/trapping', pc=1, lin=1,
  st="'dwell outside the village' (10.36)", s=2, note='mother per commentators (Buhler bracket)')
R('M', '10.36; occ 10.48', 'Meda', 'Meda', 'Vaidehaka', 'Nisada (per Buhler bracket)', occ="'the slaughter of wild animals' (10.48)", cat='hunting/trapping', pc=1, lin=1,
  st="'dwell outside the village' (10.36)", s=2, note='mother per commentators (Buhler bracket)')
R('M', '10.37', 'Pandusopaka', 'Pandusopaka', 'Candala', 'Vaidehaka', occ="'deals in cane' (tvaksaravyavaharavan)", cat='cane trade', pc=0, lin=1)
R('M', '10.37', 'Ahindika', 'Ahindika', 'Nisada', 'Vaidehaka', lin=1)
R('M', '10.38', 'Sopaka', 'Sopaka', 'Candala', 'Pulkasa', occ="'lives by the occupations of his sire' (Buhler for mulavyasanavrttiman)", cat='corpse/execution (inferred from father)', pc=2, inf=1, lin=1,
  st="'the sinful Sopaka... ever despised by good men' (10.38)", s=2)
R('M', '10.39', 'Antyavasayin', 'Antyavasayin', 'Candala', 'Nisada', occ="'employed in burial-grounds' (smasanagocara)", cat='burial-ground work', pc=2, lin=1,
  st="'despised even by those excluded (from the Aryan community)' (10.39); 4.79 not to dwell with antyavasayins", s=3, sch=3)
R('M', '10.48', 'Kunku (Cuncu)', 'Cuncu', '', '', occ="'the slaughter of wild animals' (10.48)", cat='hunting/trapping', pc=1, ut='unspecified', note='no parentage given in Manu 10')
R('M', '10.48', 'Madgu', 'Madgu', '', '', occ="'the slaughter of wild animals' (10.48)", cat='hunting/trapping', pc=1, ut='unspecified', note='no parentage given in Manu 10')
# ---------------- Yajnavalkya 1.91-95 (Sanskrit; my literal reading)
yv = 'VERIFIED (Sanskrit, vishvAsa edition; translation mine)'
y95 = "1.95 asat-santas tu vijneyah pratilomanulomajah ('the pratiloma-born are to be known as bad, the anuloma-born as good')"
for v, given, norm, f, m in [('1.91', 'murdhavasikta', 'Murdhavasikta', 'B', 'K'), ('1.91', 'ambastha', 'Ambastha', 'B', 'V'), ('1.91', 'nisada / parasava', 'Nisada', 'B', 'S'),
        ('1.92', 'mahisya', 'Mahisya', 'K', 'V'), ('1.92', 'ugra', 'Ugra', 'K', 'S'), ('1.92', 'karana', 'Karana', 'V', 'S'),
        ('1.93', 'suta', 'Suta', 'K', 'B'), ('1.93', 'vaidehaka', 'Vaidehaka', 'V', 'B'), ('1.94', 'magadha', 'Magadha', 'V', 'K'),
        ('1.94', 'ksattr', 'Ksattr', 'S', 'K'), ('1.94', 'ayogava', 'Ayogava', 'S', 'V')]:
    prat = VR[m] < VR[f]
    R('Y', v, given, norm, f, m, gen=y95 if prat else '', genlvl=2 if prat else 0, ver=yv)
R('Y', '1.93', 'candala', 'Candala', 'S', 'B', st="sarva-dharma-bahis-krtah 'excluded from all dharma' (1.93)", gen=y95, genlvl=2, s=3, ver=yv)
R('Y', '1.95', 'rathakara', 'Rathakara', 'Mahisya', 'Karana', lin=0, ver=yv)
# ---------------- Visnu 16 (Jolly)
v3 = "16.3 pratiloma sons are 'despised by the twice-born' (aryavigarhitah)"
R('Vi', '16.4; occ 16.8', 'Ayogava', 'Ayogava', 'S', 'V', occ="'artistic performances' (rangavatarana, 16.8)", cat='stage performance', pc=0, gen=v3, genlvl=2)
R('Vi', '16.5; occ 16.9', 'Pukkasa', 'Pulkasa', 'V', 'K', occ="'hunting' (vyadhata, 16.9)", cat='hunting/trapping', pc=1, gen=v3, genlvl=2)
R('Vi', '16.5; occ 16.10', 'Magadha', 'Magadha', 'S', 'K', occ="'calling out in public the good qualities' (stutikriya, 16.10)", cat='praise/bard', pc=0, gen=v3, genlvl=2)
R('Vi', '16.6; 16.11; 16.14', 'Kandala', 'Candala', 'S', 'B', occ="'executing criminals sentenced to death' (vadhyaghatitva, 16.11)", cat='corpse/execution', pc=2,
  st="16.14 'must live out of the town, and their clothes must be the mantles of the deceased. In this their condition is different'", s=3, gen=v3, genlvl=2)
R('Vi', '16.6; occ 16.12', 'Vaidehaka', 'Vaidehaka', 'V', 'B', occ="'keeping (dancing girls and other public) women and profiting by what they earn' (16.12)", cat='keeping women', pc=0, gen=v3, genlvl=2)
R('Vi', '16.6; occ 16.13', 'Suta', 'Suta', 'K', 'B', occ="'managing horses' (asvasarathya, 16.13)", cat='chariot/horses', pc=0, gen=v3, genlvl=2)
# ---------------- Narada stripumsa 12.103-116 (Sanskrit; Jolly's English in the repo is misaligned by 1-3 verses)
nv = 'VERIFIED (Sanskrit; Jolly transl. misaligned in source)'
n103 = '12.103 birth in the inverse order is varnasankara'
R('N', '12.105; 12.111', 'nisada', 'Nisada', 'K', 'S', ver=nv, note='Narada makes the Nisada Ksatriya x Sudra')
R('N', '12.105; 12.112', 'parasava', 'Parasava', 'B', 'S', st="12.112 'uttaram sutam' (a superior son)", s=0, ver=nv)
R('N', '12.105', 'ugra', 'Ugra', 'V', 'S', ver='VERIFIED (Sanskrit); parentage by elimination', note='12.105 makes Ugra a Sudra woman\'s son; 12.110 seems to make him Ksatriya x Vaisya: internal inconsistency')
R('N', '12.107; 12.110', 'ambastha', 'Ambastha', 'B', 'K', ver=nv, note='Kane reads stripumsa 107 as Brahmin x Vaisya; my reading of 12.107/12.110 gives Brahmin x Ksatriya')
R('N', '12.111', 'dausanta', 'Dausyanta', 'B', 'V', ver=nv)
R('N', '12.114', 'suta', 'Suta', 'K', 'B', gen=n103, genlvl=1, ver=nv)
R('N', '12.114', 'magadha', 'Magadha', 'V', 'K', gen=n103, genlvl=1, ver=nv)
R('N', '12.114', 'ayogava', 'Ayogava', 'S', 'V', gen=n103, genlvl=1, ver=nv)
R('N', '12.115', 'vaidehaka', 'Vaidehaka', 'V', 'B', gen=n103, genlvl=1, ver=nv)
R('N', '12.115', 'ksattr', 'Ksattr', 'S', 'K', gen=n103, genlvl=1, ver=nv)
R('N', '12.116', 'candala', 'Candala', 'S', 'B', st="12.116 papisthah 'most sinful'", s=3, gen=n103, genlvl=1, ver=nv)
# ---------------- Arthasastra 3.7 via Kane (book 3 not in the DCS corpus)
aq = 'QUOTED (Kane HDhS II.1 ch. II caste list)'
a37 = "3.7 pratilomas are 'of Sudra dharma' (sudradharmano va)"
R('A', '3.7', 'ayogava', 'Ayogava', 'S', 'V', gen=a37, genlvl=1, ver=aq)
R('A', '3.7', 'ugra', 'Ugra', 'K', 'S', ver=aq)
R('A', '3.7', 'magadha', 'Magadha', 'V', 'K', gen=a37, genlvl=1, ver=aq)
R('A', '3.7', 'vaidehaka', 'Vaidehaka', 'V', 'B', gen=a37, genlvl=1, ver=aq)
R('A', '3.7', 'suta', 'Suta', 'K', 'B', st='Kautilya adds that this suta differs from the bard of the puranas (neutral)', gen=a37, genlvl=1, ver=aq)
R('A', '3.7', 'ksattr', 'Ksattr', 'S', 'K', gen=a37, genlvl=1, ver=aq + '; parentage UNVERIFIED (Kane entry truncated; inferred from co-cited Manu/Yaj)')
R('A', '3.7', 'pulkasa', 'Pulkasa', 'Nisada', 'Ugra', lin=0, ver=aq)
R('A', '3.7', 'svapaka', 'Svapaka', 'Ugra', 'Ksattr', lin=1, ver=aq)
R('A', '3.7; 2.4.23', 'candala', 'Candala', '', '', ut='unspecified',
  st="3.7 'sudradharmano va anyatra candalebhyah' (all are of Sudra dharma except Candalas; QUOTED Kane n.124); 2.4.23 'pasandacandalanam smasanante vasah' (heretics and Candalas live at the edge of the cremation ground; VERIFIED DCS Sanskrit)",
  s=3, ver='QUOTED (3.7 via Kane) + VERIFIED (2.4.23 DCS)', note='Kautilya parentage for the Candala not seen',
  url=HELL + 'dcs/data/conllu/files/Arthasastra (ArthaS 2.4 file); ' + KANE2)

def union(r):
    if r['ut']: return r['ut']
    if r['f'] in VR and r['m'] in VR:
        return 'pratiloma' if VR[r['m']] < VR[r['f']] else ('anuloma' if VR[r['m']] > VR[r['f']] else 'same')
    return 'secondary mixture' if (r['f'] or r['m']) else 'unspecified'
def gap(r):
    if r['gap'] is not None: return r['gap']
    if r['f'] in VR and r['m'] in VR: return abs(VR[r['f']] - VR[r['m']])
    return ''
def build_rows():
    out = []
    for i, r in enumerate(ROWS, 1):
        t = TXT[r['t']]; ut = union(r); g = gap(r)
        end = (0 if ut == 'anuloma' else (g if ut == 'pratiloma' else ''))
        out.append(dict(entry_id=f'A{i:03d}', text=t[0], text_key=r['t'], verse=r['v'], approx_date=t[1], caste_name_as_given=r['given'],
            caste_name_normalized=r['norm'], father_varna_or_group=VN.get(r['f'], r['f']), mother_varna_or_group=VN.get(r['m'], r['m']), union_type=ut,
            varna_gap=g, end_index=end, pratiloma_lineage=(r['lin'] if ut == 'secondary mixture' else ''), assigned_occupation_verbatim=r['occ'],
            occupation_category=r['cat'], occupation_pathogen_contact=r['pc'], occ_contact_min=r['pcmin'], occ_inferred=r['inf'],
            status_markers_verbatim=r['st'], generic_class_markers=r['gen'], generic_level=r['genlvl'], status_rank_ordinal=r['s'],
            status_chapter_only=r['sch'], verification_status=r['ver'], numbering_note=r['note'], source_url=r['url'] or t[2]))
    return out

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return float('nan')
def collapse(rows):
    """One row per normalized caste, following textual_analysis_plan.md section 2."""
    import math
    order = {k: v[3] for k, v in TXT.items()}
    by = collections.OrderedDict()
    for r in rows: by.setdefault(r['caste_name_normalized'], []).append(r)
    out = []
    for c, rs in by.items():
        par = [r for r in rs if r['union_type'] not in ('unspecified', '')]
        cnt = collections.Counter((r['father_varna_or_group'], r['mother_varna_or_group']) for r in par)
        modal = None
        if cnt:
            top = max(cnt.values()); tied = [k for k, v in cnt.items() if v == top]
            if len(tied) == 1: modal = tied[0]
            else:
                man = [k for k in tied if any(r['text_key'] == 'M' and (r['father_varna_or_group'], r['mother_varna_or_group']) == k for r in par)]
                modal = man[0] if man else sorted(tied, key=lambda k: min(order[r['text_key']] for r in par if (r['father_varna_or_group'], r['mother_varna_or_group']) == k))[0]
        mrow = [r for r in par if (r['father_varna_or_group'], r['mother_varna_or_group']) == modal][0] if modal else None
        ut = mrow['union_type'] if mrow else 'unspecified'
        g = num(mrow['varna_gap']) if mrow and mrow['varna_gap'] != '' else float('nan')
        share = (sum(r['union_type'] == 'pratiloma' for r in par) / len(par)) if par else float('nan')
        pcs = [num(r['occupation_pathogen_contact']) for r in rs if r['occupation_pathogen_contact'] != '']
        pcm = [num(r['occ_contact_min']) for r in rs if r['occ_contact_min'] != '']
        noninf = [num(r['occupation_pathogen_contact']) for r in rs if r['occupation_pathogen_contact'] != '' and int(r['occ_inferred']) == 0]
        man = [r for r in rs if r['text_key'] == 'M']
        end = (0.0 if ut == 'anuloma' else (g if ut == 'pratiloma' else float('nan')))
        lin = num(mrow['pratiloma_lineage']) if (mrow and ut == 'secondary mixture' and mrow['pratiloma_lineage'] != '') else float('nan')
        out.append(dict(caste_name_normalized=c, n_rows=len(rs), n_texts=len({r['text_key'].rstrip('s') for r in rs}), texts='; '.join(sorted({r['text_key'] for r in rs}, key=lambda k: order[k])),
            modal_father=modal[0] if modal else '', modal_mother=modal[1] if modal else '', n_parentage_variants=len(cnt), parentage_agreement=(max(cnt.values()) / len(par)) if par else float('nan'),
            union_type_modal=ut, varna_gap=g, pratiloma_share=share, pratiloma_major=(1 if share >= 0.5 else 0) if par else float('nan'), end_index=end,
            pratiloma_lineage=lin, end_index_S2=(end if not math.isnan(end) else (2 * lin if not math.isnan(lin) else float('nan'))),
            occupation_pathogen_contact=max(pcs) if pcs else float('nan'), occ_contact_min=min(pcm) if pcm else float('nan'),
            occ_contact_noninferred=max(noninf) if noninf else float('nan'), occ_is_medicine=int(any(r['occupation_category'] == 'medicine' for r in rs)),
            occupation_categories='; '.join(sorted({r['occupation_category'] for r in rs if r['occupation_category']})),
            status_rank=max(int(r['status_rank_ordinal']) for r in rs), status_chapter_only=max(int(r['status_chapter_only']) for r in rs),
            status_with_generic=max(max(int(r['status_rank_ordinal']), int(r['generic_level'])) for r in rs),
            status_manu=(max(int(r['status_rank_ordinal']) for r in man) if man else float('nan')),
            occ_manu=(max([num(r['occupation_pathogen_contact']) for r in man if r['occupation_pathogen_contact'] != ''], default=float('nan')) if man else float('nan')),
            share_verified=sum(r['verification_status'].startswith('VERIFIED') for r in rs) / len(rs)))
    return out

# ---------------- Dataset B: chronology of attestations
def C(i, text, passage, date, lo, hi, dsrc, group, birth, btype, occ, occwhat, imp, chan, res, quote, ver, url):
    return dict(attestation_id=f'C{i:02d}', text=text, passage=passage, approx_date=date, date_lower=lo, date_upper=hi, date_source=dsrc, group=group,
                mentions_birth_or_parentage=birth, birth_type=btype, mentions_occupation=occ, occupation_what=occwhat, mentions_impurity_or_avoidance=imp,
                impurity_channel=chan, residence_segregation=res, quote=quote, verification_status=ver, source_url=url)
DCS = HELL + 'dcs/data/conllu/files/'
BIL = 'https://github.com/suttacentral/bilara-data/blob/published/'
OD = 'Olivelle 1999/2000 intro (Kane 1962-75 limits as lower bound, Olivelle as upper bound)'
CHRON = [
 C(1, 'Vajasaneyi Samhita 30 (purusamedha list)', '30 (exact verses not verified)', 'late Vedic', -1000, -600, 'conventional Vedic chronology; not verified this session', 'Candala; Paulkasa',
   'N', '', 'N (named in a list of social/occupational types)', '', 'N', '', 'N',
   "Not read this session. Kane: early Vedic texts name the carmamna, Candala, Paulkasa, barber and washerwoman, 'But there is no indication in these passages whether these, even if they formed castes, were at all untouchables.'",
   'QUOTED (Kane HDhS II.1 ch. IV, via prior-session notes); verse numbers UNVERIFIED', KANE4),
 C(2, 'Chandogya Upanisad', '5.10.7', 'c. 7th-5th c. BCE', -700, -400, 'conventional (oldest Upanisads pre-Buddhist; Olivelle 1998); not verified this session', 'Candala',
   'Y', 'karmic rebirth into a womb', 'N', '', 'N (evaluative only)', "the womb is called kapuya 'stinking/foul' and listed with dog and pig wombs; no contact rule", 'N',
   'atha ye iha kapuya caranah abhyasah ha _ te kapuyam yonim apadyeran sva yonim _ sukara yonim _ candala yonim (DCS sandhi-split text)', 'VERIFIED (DCS Sanskrit)',
   DCS + 'Chandogyopanisad (ChU 5.10 file)'),
 C(3, 'Brhadaranyaka Upanisad', '4.3.22', 'c. 7th-5th c. BCE', -700, -400, 'conventional; not verified this session', 'Candala; Paulkasa', 'N', '', 'N', '', 'N', '', 'N',
   "atra steno 'steno bhavati bhrunahabhrunaha candalo 'candalah paulkaso 'paulkasah sramano 'sramanas tapaso 'tapasah (in deep sleep a Candala is not a Candala...)", 'VERIFIED (DCS Sanskrit)',
   DCS + 'Brhadaranyakopanisad (BAU 4.3 file)'),
 C(4, 'Panini, Astadhyayi (gana kulaladi)', '4.3.118', 'c. 5th-4th c. BCE', -500, -350, 'conventional; not verified', 'Candala', 'N', '', 'unclear (word in a gana headed by kulala, potter)', '', 'N', '', 'N',
   "Kane: 'The word occurs in the kulaladi gana (Pan. IV. 3. 118).'", 'QUOTED (Kane HDhS II.1 ch. II)', KANE2),
 C(5, 'Patanjali, Mahabhasya on Panini 2.4.10', '2.4.10', 'c. 2nd c. BCE', -180, -120, 'conventional; not verified', 'Candala; Mrtapa', 'N', '', 'N', '', 'Y (UNVERIFIED wording)', 'vessels (classed as niravasita Sudras)', 'N',
   'Kane infers that Candalas were originally classed as (niravasita) Sudras, citing Panini 2.4.10 and Patanjali (prior-session notes). Vessel-impurity wording not seen.', 'QUOTED (Kane, prior session); detail UNVERIFIED', KANE4),
 C(6, 'Anguttara Nikaya (Tamotama Sutta)', 'AN 4.85', 'Pali canon, c. 4th-1st c. BCE', -400, -100, 'conventional; not verified', 'Candala; Pukkusa; Nesada; Vena; Rathakara',
   'Y', 'hereditary low family (nice kule paccajato, reborn into)', 'N in Pali (translator glosses only)', "Sujato renders candala-kula as 'corpse-workers' and pukkusa-kula as 'scavengers': translator's glosses, not in the Pali",
   'N', 'poverty only (dalidde appannapanabhojane)', 'N',
   'nice kule paccajato hoti, candalakule va venakule va nesadakule va rathakarakule va pukkusakule va dalidde appannapanabhojane kasiravuttike', 'VERIFIED (Pali root text, SuttaCentral bilara-data)',
   BIL + 'root/pli/ms/sutta/an/an4/an4.85_root-pli-ms.json'),
 C(7, 'Sutta Nipata (Vasala Sutta)', 'Snp 1.7 (segment 25.3-26.2)', 'Pali canon, c. 4th-1st c. BCE', -400, -100, 'conventional; not verified', 'Candala',
   'Y', 'hereditary (Candala-son)', 'N', '', 'N', '', 'N', "Candalaputto sopako, Matango iti vissuto ... (the outcaste-born Matanga attained what is hard to attain); the sutta's thesis that one is an outcaste by deeds not birth was not re-read this session",
   'VERIFIED (segments quoted); thesis line UNVERIFIED', BIL + 'root/pli/ms/sutta/kn/snp/vagga1/snp1.7_root-pli-ms.json'),
 C(8, 'Apastamba Dharmasutra', '2.2.6-7', 'c. 3rd-2nd c. BCE', -450, -150, OD, 'Candala; Paulkasa; Vaina', 'Y', 'karmic rebirth of sinners', 'N', '', 'N', '', 'N',
   "a thief or heinous sinner 'is born here again-- a Brahmin as a Candala, a Ksatriya as a Paulkasa, and a Vaisya as a Vaina'", 'VERIFIED (Olivelle)', OLI + '01_apastamba.md'),
 C(9, 'Apastamba Dharmasutra', '2.2.8-9', 'c. 3rd-2nd c. BCE', -450, -150, OD, 'Candala', 'N', '', 'N', '', 'Y', 'touch; speech; sight', 'N',
   "'As it is a sin to touch a Candala, so is it to speak to or to look at one.' Expiations: bathing (touch), speaking to a Brahmin (speech), looking at the stars (sight)", 'VERIFIED (Olivelle; Sanskrit via Kane n.398)', OLI + '01_apastamba.md'),
 C(10, 'Apastamba Dharmasutra', '2.9.5', 'c. 3rd-2nd c. BCE', -450, -150, OD, 'Candala', 'N', '', 'N', '', 'N', 'graded with dogs (charity)', 'N',
   "'He should make all creatures, down to dogs and Candalas, partake of the offering to All-gods.'", 'VERIFIED (Olivelle)', OLI + '01_apastamba.md'),
 C(11, 'Gautama Dharmasutra', '4.17; 4.28', 'c. 3rd-2nd c. BCE', -600, -150, OD, 'Candala', 'Y', 'parentage: pratiloma (Sudra father x Brahmin mother)', 'N', '', 'N', '', 'N',
   "'from women three classes above the man's, Candalas' (4.17); 'the one listed last being the vilest' (4.28)", 'VERIFIED (Olivelle)', OLI + '02_gautama.md'),
 C(12, 'Gautama Dharmasutra', '14.30; 15.24; 16.19', 'c. 3rd-2nd c. BCE', -600, -150, OD, 'Candala', 'N', '', 'N', '', 'Y', 'touch (bath with clothes); sight (ruins ancestral offering); presence in village (suspends recitation)', 'N',
   "14.30 'When a man touches an outcaste, a Candala... he becomes purified by bathing with his clothes on'; 15.24 'An ancestral offering is ruined if it is seen by a dog, a Candala, or an outcaste'",
   'VERIFIED (Olivelle)', OLI + '02_gautama.md'),
 C(13, 'Baudhayana Dharmasutra', '1.16.8; 1.17.7', 'c. 2nd c. BCE', -500, -100, OD, 'Candala', 'Y', 'parentage: pratiloma (Sudra father x Brahmin mother)', 'N', '', 'N', '', 'N',
   "'A Sudra fathers... a Candala from a Brahmin wife' (1.17.7)", 'VERIFIED (Olivelle)', OLI + '03_baudhayana.md'),
 C(14, 'Baudhayana Dharmasutra', '1.9.5; 1.9.7; 1.11.36', 'c. 2nd c. BCE', -500, -100, OD, 'Candala', 'N', '', 'N', '', 'Y', 'touch; indirect contact via objects (purified by wind)', 'N',
   "'If a Brahmin touches... a Candala... he should bathe with his clothes on' (1.9.5); 'seats, beds, vehicles, boats, roads, and grass [in contact] with Candalas or outcastes... are purified by just the wind' (1.9.7)",
   'VERIFIED (Olivelle)', OLI + '03_baudhayana.md'),
 C(15, 'Baudhayana Dharmasutra', '1.16.9; 1.17.11', 'c. 2nd c. BCE', -500, -100, OD, 'Svapaka', 'Y', 'parentage: secondary (Ambastha x Brahmin woman; or Ugra x Ksattr woman)', 'N', '', 'N', '', 'N',
   "'From a wife belonging to the first class an Ambastha fathers a Svapaka' (1.16.9); 'From an Ugra father and a Ksattr mother is born a Svapaka' (1.17.11)", 'VERIFIED (Olivelle)', OLI + '03_baudhayana.md'),
 C(16, 'Baudhayana Dharmasutra', '1.16.11; 1.17.13', 'c. 2nd c. BCE', -500, -100, OD, 'Pulkasa', 'Y', 'parentage: secondary (Nisada x Vaisya or Sudra woman)', 'N', '', 'N', '', 'N',
   "'From a wife belonging to the third class a Nisada fathers a Pulkasa' (1.16.11)", 'VERIFIED (Olivelle)', OLI + '03_baudhayana.md'),
 C(17, 'Baudhayana Dharmasutra', '1.16.13-14; 1.17.3', 'c. 2nd c. BCE', -500, -100, OD, 'Nisada', 'Y', 'parentage: anuloma (Brahmin x Sudra); upward mobility after 5 generations', 'N', '', 'N', '', 'N',
   "'A fifth-generation son fathered by a Nisada from a Nisada woman rids himself of the Sudra status, and one may perform his initiation'", 'VERIFIED (Olivelle)', OLI + '03_baudhayana.md'),
 C(18, 'Baudhayana Dharmasutra', '2.4.13', 'c. 2nd c. BCE', -500, -100, OD, 'Candala', 'N', '', 'N', '', 'Y', 'sexual contact', 'N', "'The same applies to sex with a Candala woman.'", 'VERIFIED (Olivelle)', OLI + '03_baudhayana.md'),
 C(19, 'Vasistha Dharmasutra', '18.1; 18.3; 18.5', 'c. 1st c. BCE-1st c. CE', -300, 100, OD, 'Candala; Antyavasayin; Pulkasa', 'Y', 'parentage: pratiloma (Sudra x Brahmin; Sudra x Vaisya; Vaisya x Ksatriya)', 'N', '', 'N', '', 'N',
   "'A child sired by a Sudra man on a Brahmin woman... becomes a Candala... on a Vaisya woman, an Antyavasayin'", 'VERIFIED (Olivelle)', OLI + '04_vasistha.md'),
 C(20, 'Vasistha Dharmasutra', '11.9; 13.11; 20.17; 23.33-34; 23.41', 'c. 1st c. BCE-1st c. CE', -300, 100, OD, 'Candala', 'N', '', 'N', '', 'Y', 'touch; hearing (sound); food (commensality); proximity; sexual contact', 'N',
   "23.34 'When people hear the sound of an outcaste or a Candala, they should remain seated silently and without eating for three days'; 20.17 eating a Candala's food -> re-initiation", 'VERIFIED (Olivelle)', OLI + '04_vasistha.md'),
 C(21, 'Arthasastra', '2.4.23', 'c. 1st c. BCE-3rd c. CE', -300, 300, 'Olivelle 2013 (later) vs traditional Mauryan (earlier); not verified', 'Candala', 'N', '', 'N', '', 'N', '', 'Y (edge of cremation ground)',
   'pasandacandalanam smasanante vasah', 'VERIFIED (DCS Sanskrit)', DCS + 'Arthasastra (ArthaS 2.4 file)'),
 C(22, 'Arthasastra', '3.7', 'c. 1st c. BCE-3rd c. CE', -300, 300, 'as above', 'Candala', 'N (parentage not in quoted line)', '', 'N', '', 'Y (excluded from Sudra dharma)', 'ritual-legal exclusion', 'N',
   'sudradharmano va anyatra candalebhyah', 'QUOTED (Kane n.124)', KANE2),
 C(23, 'Manusmrti', '10.12; 10.16', 'c. 2nd c. CE', -200, 300, 'Olivelle 2005 (2nd c. CE); range conventional', 'Candala', 'Y', 'parentage: pratiloma (Sudra x Brahmin)', 'N', '', 'N', '', 'N',
   "sudrad ayogavah ksatta candalas cadhamo nrnam ('From a Sudra are born an Ayogava, a Kshattri, and a Kandala, the lowest of men')", 'VERIFIED (Sanskrit + Buhler)', TXT['M'][2]),
 C(24, 'Manusmrti', '10.51-54', 'c. 2nd c. CE', -200, 300, 'as above', 'Candala; Svapaka', 'N', '', 'N', '', 'Y', 'vessels (apapatra), food in broken dishes, no night movement, no intercourse; residence', 'Y (outside the village)',
   "candalasvapacanam tu bahir gramat pratisrayah ('the dwellings of Kandalas and Svapakas shall be outside the village, they must be made Apapatras')", 'VERIFIED (Sanskrit + Buhler)', TXT['M'][2]),
 C(25, 'Manusmrti', '10.55-56', 'c. 2nd c. CE', -200, 300, 'as above', 'Candala; Svapaka', 'N', '', 'Y', 'carrying unclaimed corpses; executing criminals; taking clothes of the executed', 'N', '', 'N',
   "'they shall carry out the corpses (of persons) who have no relatives... By the king's order they shall always execute the criminals'", 'VERIFIED (Buhler)', TXT['M'][2]),
 C(26, 'Manusmrti', '10.39', 'c. 2nd c. CE', -200, 300, 'as above', 'Antyavasayin', 'Y', 'parentage: secondary (Candala x Nisada woman)', 'Y', 'employed in burial grounds', 'N', '', 'N',
   "nisadastri tu candalat putram antyavasayinam ('employed in burial-grounds, and despised even by those excluded')", 'VERIFIED (Sanskrit + Buhler)', TXT['M'][2]),
 C(27, 'Manusmrti', '10.18; 10.49', 'c. 2nd c. CE', -200, 300, 'as above', 'Pulkasa', 'Y', 'parentage: secondary (Nisada x Sudra woman)', 'Y', 'catching and killing burrow animals', 'N', '', 'N',
   'jato nisadac chudrayam jatya bhavati pukkasah; ksattrugrapukkasanam tu bilaukovadhabandhanam', 'VERIFIED (Sanskrit + Buhler)', TXT['M'][2]),
 C(28, 'Manusmrti', '10.8; 10.48', 'c. 2nd c. CE', -200, 300, 'as above', 'Nisada', 'Y', 'parentage: anuloma (Brahmin x Sudra)', 'Y', 'killing fish', 'N', '', 'N',
   'nisadah sudrakanyayam yah parasava ucyate; matsyaghato nisadanam', 'VERIFIED (Sanskrit + Buhler)', TXT['M'][2]),
 C(29, 'Manusmrti', '10.19; 10.51', 'c. 2nd c. CE', -200, 300, 'as above', 'Svapaka', 'Y', 'parentage: secondary (Ksattr x Ugra woman)', 'Y (jointly with Candala, 10.55-56)', 'corpses; executions', 'Y', 'as Candala', 'Y',
   'ksattur jatas tathograyam svapaka iti kirtyate', 'VERIFIED (Sanskrit + Buhler)', TXT['M'][2]),
 C(30, 'Manusmrti', '3.239; 4.79; 11.175', 'c. 2nd c. CE', -200, 300, 'as above', 'Candala; Pulkasa; Antyavasayin', 'N', '', 'N', '', 'Y', 'sight (3.239); co-residence (4.79); sexual/commensal (11.175)', 'N',
   "candalas ca varahas ca kukkutah sva tathaiva ca... neksherann asnato dvijan (3.239); na samvasec ca patitair na candalair na pulkasaih... nantyavasayibhih (4.79)", 'VERIFIED (Sanskrit)', MANU_SKT),
 C(31, 'Manusmrti', '5.85', 'c. 2nd c. CE', -200, 300, 'as above', 'Candala', 'N', '', 'N', '', 'Y', 'touch', 'N',
   "'When he has touched a Kandala... he becomes pure by bathing' (Skt divakirti, glossed Candala)", 'VERIFIED (prior session; Buhler)', K + 'smRtiH/manuH/sarva-prastutiH/05.md'),
 C(32, 'Manusmrti', '5.131', 'c. 2nd c. CE', -200, 300, 'as above', 'Candala', 'N', '', 'Y (killing animals, implied)', 'meat of animals killed by Candalas', 'N (declared pure)', 'meat killed by carnivores, Candalas and Dasyus is pure', 'N',
   'kravyadbhis ca hatasyanyais candaladyais ca dasyubhih (5.131 = Medhatithi 5.129)', 'VERIFIED (Sanskrit)', MANU_SKT),
 C(33, 'Manusmrti', '11.24; 12.55', 'c. 2nd c. CE', -200, 300, 'as above', 'Candala; Pukkasa', 'Y', 'karmic rebirth', 'N', '', 'N', '', 'N',
   'yajamano hi bhiksitva candalah pretya jayate (11.24); candalapukkasanam ca brahmaha yonim rcchati (12.55)', 'VERIFIED (Sanskrit)', MANU_SKT),
 C(34, 'Yajnavalkyasmrti', '1.93', 'c. 4th-5th c. CE', 200, 500, 'conventional; not verified', 'Candala', 'Y', 'parentage: pratiloma (Sudra x Brahmin)', 'N', '', 'Y', "ritual exclusion ('excluded from all dharma')", 'N',
   'brahmanyam ksatriyat suto vaisyad vaidehakas tatha / sudraj jatas tu candalah sarva-dharma-bahis-krtah', 'VERIFIED (Sanskrit)', TXT['Y'][2]),
 C(35, 'Yajnavalkyasmrti', '2.234', 'c. 4th-5th c. CE', 200, 500, 'conventional; not verified', 'Candala', 'N', '', 'N', '', 'Y', 'touch (fine of 100 panas)', 'N',
   'the Candala is fined 100 panas (for touching)', 'QUOTED (Kane, via prior-session notes)', KANE4),
 C(36, 'Narada (stripumsa)', '12.116', 'c. 5th-6th c. CE', 200, 600, 'conventional; not verified', 'Candala', 'Y', 'parentage: pratiloma (Sudra x Brahmin)', 'N', '', 'N', '', 'N',
   'dvyantarah pratilomyena papisthah sati sankare / candalo jayate sudrad brahmani yatra muhyati', 'VERIFIED (Sanskrit)', TXT['N'][2]),
 C(37, 'Visnusmrti', '16.6; 16.11; 16.14', 'c. 7th c. CE', 600, 900, 'Olivelle 2009; not verified', 'Candala', 'Y', 'parentage: pratiloma (Sudra x Brahmin)', 'Y', 'executing criminals', 'N', '', 'Y (outside the town)',
   "vadhyaghatitvam candalanam (16.11); candalanam bahirgramanivasanam mrtacailadharanam iti visesah (16.14)", 'VERIFIED (Sanskrit + Jolly)', TXT['Vi'][2]),
 C(38, 'Visnusmrti', '5.104', 'c. 7th c. CE', 600, 900, 'as above', 'aspṛśya (untouchables, generic)', 'N', '', 'N', '', 'Y', 'touch (penal: deliberate touch punishable)', 'N',
   'kamakarenasprsyas traivarnikam sprsan vadhyah', 'QUOTED (Kane, via prior-session notes)', KANE4),
 C(39, 'Mahabharata (Anusasana 48.11; 29.17; Santi 141.29-32)', 'per Kane', 'c. 2nd c. BCE-4th c. CE', -200, 400, 'conventional; not verified', 'Candala', 'Y', 'parentage: pratiloma; Matanga as son of a barber x Brahmin woman', 'N', '', 'N', 'Santi 141 describes a Candala hamlet', 'Y',
   'Kane: Anusasana 48.11 makes the Candala a pratiloma of Sudra x Brahmin; Anusasana 29.17 calls Matanga a Candala because born of a Brahmin woman from a barber; Santi 141.29-32 gives a graphic description of their hamlet',
   'QUOTED (Kane HDhS II.1 ch. II)', KANE2),
 C(40, 'Faxian, Foguo ji (Record of Buddhistic Kingdoms), Madhyadesa chapter', 'Legge transl. ch. 16 (not read)', 'travels 399-414 CE', 399, 414, 'Faxian travel dates', 'Candala', 'N', '', 'Y', 'hunting; selling meat (Legge: fishermen and hunters)', 'Y', 'avoidance; sound signal (strike wood at city gate/market)', 'Y (live apart)',
   'Search-result summary of Legge: Candalas live apart, are the only people who hunt and sell flesh, and strike a piece of wood on entering a city gate or market so people know and avoid them. Verbatim text not read.',
   'UNVERIFIED (Gutenberg/Columbia copies blocked)', 'https://www.gutenberg.org/ebooks/64535 (blocked from this session)'),
 C(41, 'Xuanzang, Da Tang Xiyu ji, bk. 2 (Beal, Si-yu-ki I)', 'Beal vol. 1 bk. 2 (not read)', '629-645 CE travels; record 646 CE', 629, 646, 'travel dates', '(Beal lists occupations; group term not seen)', 'N', '', 'Y', 'butchers, fishers, dancers, executioners, scavengers', 'Y', 'avoidance: keep to the left side of the road', 'Y (outside the city)',
   'Search-result summary of Beal: butchers, fishers, dancers, executioners and scavengers have their abodes outside the city and must keep to the left side of the road. Bracketed [untouchables] in reprints is an editorial gloss.',
   'UNVERIFIED (reprint pages blocked)', 'https://depts.washington.edu/silkroad/texts/xuanzang.html (blocked from this session)'),
 C(42, 'Matanga Jataka (Ja 497), prose', 'Ja 497 (Cowell transl.; not read)', 'Jataka prose commentary c. 5th c. CE (verses older)', 400, 500, 'conventional; not verified', 'Candala', 'Y', 'hereditary (Matanga, a Candala)', 'N', '', 'Y', 'sight (a merchant daughter washes her eyes after seeing a Candala)', 'Y',
   'Standard summary, not read this session: a merchant daughter who sees the Candala Matanga washes her eyes with scented water to remove the inauspicious sight.',
   'UNVERIFIED (not read; needs checking)', ''),
]

def main(D):
    A = build_rows()
    with open(os.path.join(D, 'textual_mixed_castes.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(A[0].keys())); w.writeheader(); w.writerows(A)
    Cc = collapse([{k: str(v) for k, v in r.items()} for r in A])
    with open(os.path.join(D, 'textual_mixed_castes_by_caste.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(Cc[0].keys())); w.writeheader(); w.writerows(Cc)
    with open(os.path.join(D, 'candala_chronology.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(CHRON[0].keys())); w.writeheader(); w.writerows(CHRON)
    print('rows A', len(A), 'castes', len(Cc), 'chronology', len(CHRON))
if __name__ == '__main__':
    main(sys.argv[1])
