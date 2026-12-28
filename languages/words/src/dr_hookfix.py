"""Malayalam relatives from the DEDR, reviewed one by one.

A hook card says "You already know: Malayalam ...", so the Malayalam word has to be one a speaker
uses today, spelled the way it is written today, and close in meaning.  The DEDR lists old and
dictionary forms side by side, and a mechanical spelling of them is sometimes wrong (mukam for
മുഖം) or a different word today (വാങ്ങുക is "buy", not "bend").

Key: DEDR Malayalam form | DEDR entry number.
  None                    leave the hook out
  (form, script)          show this form from the same entry, spelled like this
  (form, script, note)    the same, adding "but there it means <note>"
Every replacement form was checked to be listed as Malayalam under the same DEDR entry."""
HOOK={
# not in use today, or a different word today
**{k:None for k in '''anaittum|1 akar̤uka|11 anuppuka|329 aṇṇācci|131 aṇukuka|120 aṭayuka|79 atta|142 arikka|214
camekka|2342 ceppuka|1955 ceṇṭu|2766 cinna|2594 citaṟikka|1546 ciṟṟu|1594 cīla|2632 daśappu|3016 erakkam|473 ica|470
inivu|530 irumal|489 iṟakkuka|514 iṟuti|514 kalkka|1297 kampu|1242 kannam|1413 kappuka|1221 karakkuka|1292 karuvi|1290
kavanam|1328 kātalan|1445 kāḷuka|1500 kīṟuka|1623 koṟi|2165 kunikka|1863 kural|1774 kuvikka|1741 miñcal|4838
mutakkuka|4841 mutu|4954 muṭivu|4922 muṭiyuka|4922 mūḷa|5051 mūṅkil|5028 nakekka|3569 oppantam|924 paṇṭika|3899
peḷika|4194 perukkuka|4415 polluka|4554 poṟuma|4565 pūti|4316 putekka|4509 sarappaḷi|2358 sāri|2464 tappu|3071
taṭṭu|3035 tēva|3469 teriyuka|3419 tiriṭan|3250 tuṭeppam|3301 tūḷi|3283 ñerippu|2929 uṛiñcuka|709 utavi|609
utayuka|616 utekka|616 uṭampu|586 uṟavu|710 uruṅṅuka|665 vempal|5517 veṟṟi|5493 vekkam|5500 virumpuka|5416
vāṅṅuka|5335 vari|5265 viṭukka|5393 āḷuka|5157 ēmāṟṟuka|898 pāna|4124 pēcuka|4430 pēccu|4430 paṭuka|3852
paṭukka|3852 erutu|815 keṭukka|1942 pai|4450 utaṭu|606'''.split()},
# a better form from the same entry
'ivaḷ|410':('ivar','ഇവർ'),'itu|410':('iva','ഇവ'),'atu|1':('ava','അവ'),'iṅṅiṭa|410':('iṅṅu','ഇങ്ങ്'),
'peyar|4410':('pēr','പേര്'),'pēr|4410':('pēr','പേര്'),'vēṇṭum|5528':('vēṇam','വേണം'),'vēṟu|5548':('vēṟē','വേറെ'),
'maṟu|4766':('maṟṟavan','മറ്റവൻ'),'katavu|1187':('kataku','കതക്'),'kaṇ|1159':('kaṇṇu','കണ്ണ്'),'kal|1298':('kallu','കല്ല്'),
'eṇ|793':('eṇṇam','എണ്ണം'),'eṇṇikka|793':('eṇṇuka','എണ്ണുക'),'ninayuka|3683':('ninekka','നിനയ്ക്കുക'),'nilama|3675':('nila','നില'),
'kanavuka|1407':('kanavu','കനവ്'),'kākkacci|1425':('kākka','കാക്ക'),'kāppāttuka|1416':('kākkuka','കാക്കുക'),
'kūliyāḷ|1905':('kūli','കൂലി'),'mun|5020':('miniñānnu','മിനിഞ്ഞാന്ന്'),'munnam|5020':('miniñānnu','മിനിഞ്ഞാന്ന്'),
'muniñānnu|5020':('miniñānnu','മിനിഞ്ഞാന്ന്'),'minnu|4876':('minnal','മിന്നൽ'),'nanekka|3630':('nanayuka','നനയുക'),
'naṭuka|3582':('naṭakka','നടക്കുക'),'naṭakka|3582':('naṭakka','നടക്കുക'),'naṭuvikka|3583':('naṭuka','നടുക'),
'muttu|4960':('muttam','മുത്തം'),'muttuka|4960':('muttam','മുത്തം'),'mukakka|4886':('mukaruka','മുകരുക'),
'nannālu|3655':('nālu','നാല്'),'māṟu|4834':('māṟṟam','മാറ്റം'),'noyi|3793':('nōvu','നോവ്'),'nōvuka|3793':('nōvuka','നോവുക'),
'elumpu|839':('ellu','എല്ല്'),'tēṭikka|3456':('tēṭuka','തേടുക'),'par̤uppikka|4004':('par̤ukka','പഴുക്കുക'),
'taṇ|3045':('taṇuppu','തണുപ്പ്'),'maṭaṅṅuka|4645':('maṭakkuka','മടക്കുക'),'uṭa|587':('uṭuppu','ഉടുപ്പ്'),
'pukar̤uka|4235':('pukar̤ttuka','പുകഴ്ത്തുക'),'puḷikka|4322':('puḷi','പുളി'),'paravuka|3949':('parakka','പരക്കുക'),
'tirumpuka|3246':('tiriyuka','തിരിയുക'),'tirukuka|3246':('tiriyuka','തിരിയുക'),'kūṭuka|1882':('kūṭṭam','കൂട്ടം'),
'kīra|1617':('cīra','ചീര'),'miḷaku|4867':('muḷaku','മുളക്'),'kaḷ|1374':('kaḷḷu','കള്ള്'),'maṇ|4666':('maṇṇu','മണ്ണ്'),
'pal|3986':('pallu','പല്ല്'),'kotu|2086':('kotuku','കൊതുക്'),'tuḷi|3361':('tuḷḷi','തുള്ളി'),'tūkku|3376':('tūkkuka','തൂക്കുക'),
'payiṅṅa|3821':('pacca','പച്ച'),'paikka|3825':('pai','പൈ','hunger: an old word, still heard in പൈദാഹം "hunger and thirst"'),
# same word, today's spelling
'mukam|4889':('mukam','മുഖം'),'vekka|5549':('vekka','വെക്കുക'),'nāḷa|3656':('nāḷa','നാളെ'),'tayir|3088':('tayir','തൈര്'),
'caṇṭa|2318':('caṇṭa','ശണ്ഠ'),'tuṭekka|3301':('tuṭekka','തുടയ്ക്കുക'),'cuvekka|2396':('cuvekka','ചുവയ്ക്കുക'),
'arekka|228':('arekka','അരയ്ക്കുക'),'taikka|3473':('taikka','തയ്ക്കുക'),'kurekka|1796':('kurekka','കുരയ്ക്കുക'),
'cāyka|2456':('cāyka','ചായുക'),'mēyka|5093':('mēyka','മേയുക'),'cumma|2678':('cumma','ചുമ്മാ'),'viṟuku|5440':('viṟuku','വിറക്'),
'kiṇaru|1998':('kiṇaru','കിണർ'),'nel|3753':('nel','നെല്ല്'),'ney|3746':('ney','നെയ്യ്'),'cuttika|2668':('cuttika','ചുറ്റിക'),
'koppara|2105':('koppara','കൊപ്ര'),'tēṅṅā|3408':('tēṅṅā','തേങ്ങ'),'innalē|3758':('innalē','ഇന്നലെ'),'eṭam|449':('eṭam','ഇടം'),
'kaṭan|1113':('kaṭan','കടം'),'iḷa|513':('iḷa','ഇളം'),'tāyi|364':('tāyi','തായ്'),'potu|4507':('potu','പൊതു'),'naṭu|3584':('naṭu','നടു'),
'mai|5073':('mey','മെയ്'),'ūr|752':('ūr','ഊര്'),'pul|4300':('pul','പുല്ല്'),'muḷ|4995':('muḷ','മുള്ള്'),'teru|3422':('teru','തെരുവ്'),
'cīka|1610':('cīka','ചീകുക'),'varayuka|5263':('varayuka','വരയ്ക്കുക'),
# shared root, meaning moved
'il|494':('illam','ഇല്ലം','the house of a Nambudiri family'),'nālkkāli|3655':('nālkkāli','നാൽക്കാലി','a four-legged animal'),
'aḷiyan|2410':('aḷiyan','അളിയൻ','brother-in-law'),'ceṭi|1941':('ceṭi','ചെടി','a plant'),
'varekka|5263':('varekka','വരയ്ക്കുക','to draw'),'aṭuka|76':('aṭukkaḷa','അടുക്കള','kitchen'),
'porunnuka|4541':('poruttam','പൊരുത്തം','a good match, compatibility'),'virunnan|5415':('virunnu','വിരുന്ന്','a feast, guests'),
}
# a note for one word only
HEAD={('te','నూనె'):'ghee',('te','ఆడడం'):'to dance, to swing',('kn','ಆಡು'):'to dance, to swing'}

# Malayalam words from IndoWordNet (same synset): spelling put right, or left out (None).
# A pair (word, note) adds "but there it means <note>".
MLW={'ഉപഗൃഹം':'ഉപഗ്രഹം','ഉരുളകിഴങ്ങു':'ഉരുളക്കിഴങ്ങ്','എഴുത്ത്‌':'എഴുത്ത്','കണ്ടക്ട്ര്':'കണ്ടക്ടർ','കണ്ണു':'കണ്ണ്','കാലു':'കാൽ',
 'കഴുത്തു':'കഴുത്ത്','കേകു്':'കേക്ക്','ചണ്ടമാരുതൻ':'ചണ്ഡമാരുതൻ','ജന്നല്':'ജനൽ','ജീവ്യം':'ജീവിതം','ടാക്ടര്':'ഡോക്ടർ','ദയ്':'ദയ',
 'ദ്രിഷ്ടി':'ദൃഷ്ടി','നമ്പറ്':'നമ്പർ','നിഴല്':'നിഴൽ','പാറ്ക്ക്':'പാർക്ക്','പെന്':'പേന','പ്രക്ര്‌തി':'പ്രകൃതി','പ്രാറ്ത്ഥന':'പ്രാർത്ഥന',
 'ബട്ടണ്':'ബട്ടൺ','ബാദ്ധ്യത':'ബാധ്യത','മദ്ധ്യ രാത്രി':'മധ്യരാത്രി','മാർക്':'മാർക്ക്','മോരു':'മോര്','യക്ര്ത്ത്':'യകൃത്ത്',
 'വറ്ത്തമാനം':'വർത്തമാനം','വെറുപ്പു':'വെറുപ്പ്','വ്രിത്തം':'വൃത്തം','സന്ദോഷം':'സന്തോഷം','സന്തോഷത്തോടെ':'സന്തോഷം','സൂര്യന്':'സൂര്യൻ',
 'സ്കൂള്':'സ്കൂൾ','സ്വാതന്ത്രയം':'സ്വാതന്ത്ര്യം','ഹാള്':'ഹാൾ','ആപ്പീസ്':'ഓഫീസ്','അലമാരി':'അലമാര','അർദ്ധ രാത്രി':'അർധരാത്രി',
 'കന്നട':'കന്നഡ','കിഴക്ക്‌':'കിഴക്ക്','ചെമ്മരിയാട്‌':'ചെമ്മരിയാട്','ദയവു ചെയ്‌ത്‌':'ദയവുചെയ്ത്',
 'പക്ഷം':None,'പൊറായ്മ':None,'ഉത്തരം':None,
 'പരിശോധന':('പരിശോധന','checking, inspection'),'പദ്ധതി':('പദ്ധതി','a plan, a scheme'),'പ്രപഞ്ചം':('പ്രപഞ്ചം','the universe')}
MLW_HEAD={('te','ప్రపంచ కప్పు'):None,('te','ఉపయోగం'):'ഉపയോഗം',('kn','ಪ್ರಯೋಜನ'):'പ്രയോജനം'}
# Hindi words from IndoWordNet: standard spelling, or left out where a Hindi speaker would not
# know the word or knows it with another meaning (लोग is "people", बन्दर "monkey", पाद "fart").
HI={'अनुसरना':'अनुसरण','अनेग':'अनेक','आकर्षना':'आकर्षण','आरोगिता':'आरोग्य','उपयोजन':'उपयोग','कटा':'काटना','केन्सर':'कैंसर',
 'चिल्हर':'चिल्लर','जलापात':'जलप्रपात','दक्षिणा':'दक्षिण','देस':'देश','नक्सा':'नक़्शा','बंदूख':'बंदूक','ब्रियानी':'बिरयानी',
 'महा समुद्र':'महासमुद्र','मेकप':'मेकअप','मेघा':'मेघ','लवंग':'लौंग','लिबि':'लिपि','विज्ञानी':'वैज्ञानिक','विश्रान्ति':'विश्राम',
 'व्यक्तिगत्':'व्यक्तिगत','संगणक यंत्र':'संगणक','संदेसा':'संदेश','साक्ष्य':'साक्षी','सोग':'शोक','स्थानिक':'स्थानीय','हाल':'हॉल',
 'किरन':'किरण','तरबूजा':'तरबूज','इञ्जन':'इंजन','आदेश देना':'आदेश',
 **{k:None for k in 'अगुरु अलं असूया आँगुल खलियाना तन्तु थर नफ़र निमिष पाद प्रतिवेश फाल मध्यकाल रंध्र रहस्यात्मक लोग सन्धि उद्योग द्राक्षा कप बन्दर चक्कर'.split()}}
