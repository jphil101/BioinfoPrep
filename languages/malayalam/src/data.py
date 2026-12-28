"""Single source of truth for the Malayalam course and the Anki deck.

Every letter carries two separate kinds of memory hook:
  look   - an invented look-alike hook (a memory aid, NOT history)
  origin - a sourced historical fact; the code in brackets points at SOURCES
"""

SOURCES = {
    "icann": ("ICANN Neo-Brahmi Generation Panel, Proposal for a Malayalam Script Root Zone LGR (2020)",
              "https://www.icann.org/en/system/files/files/proposal-malayalam-lgr-26jun20-en.pdf"),
    "names": ("The Unicode Standard, Malayalam names list (U+0D00–0D7F)",
              "https://www.unicode.org/charts/nameslist/n_0D00.html"),
    "core":  ("The Unicode Standard, core specification, chapter 12 (Malayalam)",
              "https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-12/"),
    "mlwiki": ("Malayalam script, Wikipedia", "https://en.wikipedia.org/wiki/Malayalam_script"),
    "nnna":  ("Unicode Technical Committee document L2/09-341, annotations for NNNA and TTTA",
              "https://www.unicode.org/L2/L2009/09341-anno-nnna-ttta.pdf"),
    "brahmi": ("Brahmi script, Wikipedia (summarising Bühler, Salomon and Falk)",
               "https://en.wikipedia.org/wiki/Brahmi_script"),
    "ttha":  ("Ṭha, Wikipedia", "https://en.wikipedia.org/wiki/%E1%B9%ACha"),
    "reform": ("Onmanorama, Revised Malayalam script to come into effect soon (11 May 2022)",
               "https://www.onmanorama.com/news/kerala/2022/05/11/revised-malayalam-script-to-come-into-effect-soon.html"),
    "plos":  ("Nambiar, Kishore & Bhargava (2023), PLOS ONE 18(8): e0285781",
              "https://doi.org/10.1371/journal.pone.0285781"),
    "phon":  ("Malayalam phonology, Wikipedia (citing Namboodiripad & Garellek 2016 and others)",
              "https://en.wikipedia.org/wiki/Malayalam_phonology"),
    "nupuram": ("Nupuram typeface sources by Santhosh Thottingal / SMC (MIT): pen paths",
                "https://gitlab.com/smc/fonts/Nupuram"),
    "msc":   ("SMC Malayalam Speech Corpus (CC BY-SA 4.0): human sentence recordings",
              "https://gitlab.com/smc/msc-reviewed-speech"),
}

GRANTHA_IMPORT = ("Part of the Sanskrit set. Vatteluttu, Kerala's older everyday script, had no letters for voiced "
                  "or aspirated consonants; these came in with Grantha. [mlwiki]")

# ch, lesson, kind, devanagari twin, Manglish, anchor word, look-alike hook, sourced origin, confusable with
L = []
def add(ch, les, kind, dev, rom, word, look, origin="", conf=""):
    L.append(dict(ch=ch, lesson=les, kind=kind, dev=dev, rom=rom, word=word, look=look, origin=origin, conf=conf))

# ---------------------------------------------------------------- lesson 1: arches
add("റ", 1, "c", "ऱ", "ra (hard, rolled)", "തറ",
    "A plain open arch, like a doorway. The hard, rolled r of paaRa (rock).",
    "The poet Ezhuthachan wrote in Arya-eluttu, a Grantha-based script with no letter for this sound, so he took it from Vatteluttu, as he did ള and ഴ. [icann]", "രഠ")
add("ര", 1, "c", "र", "ra (soft)", "അര",
    "The same arch, but the end curls softly back inside. Soft curl, soft r.", "", "റ")
add("ന", 1, "c", "न", "na", "ആന",
    "A small arch, then a big one: a baby elephant walking behind its mother (aana).", "", "തണ")
add("ത", 1, "c", "त", "tha", "താ",
    "Two arches that overlap, like two hands clasping as you say thaa! (give!).", "", "നഅ")
add("ാ", 1, "s", "ा", "aa", "താ",
    "A small arc after the letter. It does the same job as the Hindi ा: stretch the a.")
add("അ", 1, "v", "अ", "a", "അര",
    "Looks like ത with the curl of ര stuck on the end. The tail stays tucked in: a short sound.", "", "ആത")
add("ആ", 1, "v", "आ", "aa", "ആന",
    "അ with the tail swinging down and under, like the trunk of an aana. Longer tail, longer sound.", "", "അ")

# ---------------------------------------------------------------- lesson 2: posts
add("പ", 2, "c", "प", "pa", "പനി",
    "Small hook, floor, post on the right. Put Hindi प beside it: a cup with a post on the right too.",
    "Brahmi 𑀧, a simple hook, is the shared ancestor of പ and Hindi प. [brahmi]", "വചഫ")
add("വ", 2, "c", "व", "va", "വാ",
    "പ with a much bigger arch in front. V for vast.", "", "പഖ")
add("ച", 2, "c", "च", "cha", "ചിരി",
    "Like പ, but the floor line pokes out to the left, past the hook.", "", "പ")
add("ി", 2, "s", "ि", "i", "ചിരി",
    "A hood over the top right. In Hindi ि is written before the letter; here it comes after.", "", "ീ")
add("ം", 2, "s", "ं", "m (at the end)", "നിറം",
    "The Hindi bindu, grown into a ring and moved down beside the letter. At the end of a word it is a clean m.", "", "ഠ")

# ---------------------------------------------------------------- lesson 3: curls
add("ക", 3, "c", "क", "ka", "കറി",
    "A pair of spectacles (kannada) on a nose: loop, tall nose, loop.",
    "In Brahmi, ka was a simple cross, 𑀓. [brahmi]")
add("ല", 3, "c", "ल", "la", "തല",
    "A spiral that starts in the middle and rolls out, like an unfinished @. Hindi ल has the same curl on its left.")
add("മ", 3, "c", "म", "ma", "മല",
    "A closed, round hill with a post beside it: mala (mountain).")
add("യ", 3, "c", "य", "ya", "ചായ",
    "A ribbon: the left loop crosses over itself, the right side stays open like a cup of chaaya.", "", "ധ")
add("ു", 3, "s", "ु", "u", "പുക",
    "A little tail that drops below the line, on the same side as Hindi ु.",
    "Before the 1971 reform this sign was fused into each consonant, so older print has a different-looking ku, gu, nu and so on. [plos]", "ൂ")

# ---------------------------------------------------------------- lesson 4: standalone vowels
add("ഇ", 4, "v", "इ", "i", "ഇല",
    "A curled leaf (ila) lying on a table. The flat line underneath is the table.", "", "ഉള")
add("ഉ", 4, "v", "उ", "u", "ഉറി",
    "One big open mouth above the same table line. ഇ has an extra arch; ഉ does not.", "", "ഇള")
add("എ", 4, "v", "ऎ", "e (short)", "എലി",
    "A rat (eli) seen from the side: small nose on the left, tail looping up over its back.",
    "Grantha had one letter for short and long e, because Sanskrit has no short e. [mlwiki]", "ഏ")
add("ഒ", 4, "v", "ऒ", "o (short)", "ഒരു",
    "A snail: a curl in front and a shell with a notch behind.",
    "Same story as എ: Grantha did not separate short and long o. [mlwiki]", "ദള")
add("്", 4, "s", "्", "cuts the vowel / tiny ŭ", "അത്",
    "A thin crescent moon; its name, chandrakkala, means just that. Inside a word it works like the Hindi halant. At the end of a word it is the short ŭ you already say in athŭ and veedŭ.")

# ---------------------------------------------------------------- lesson 5: the tongue-back letters
add("ട", 5, "c", "ट", "ta (hard)", "കട",
    "It is just an S. The tongue bends back like the letter does.",
    "Its Brahmi ancestor 𑀝 was an open C shape. [brahmi]")
add("ണ", 5, "c", "ण", "na (hard)", "മണി",
    "The widest n: a curl, then arch after arch. More arches, tongue further back.",
    "Brahmi 𑀡 was shaped like a capital I. It is also the ancestor of Hindi ण. [brahmi]", "ന")
add("ള", 5, "c", "ळ", "la (hard)", "വള",
    "ഒ sitting on a table line.",
    "Missing from Arya-eluttu, the Grantha-based script Ezhuthachan wrote in, so he used the Vatteluttu letter. [icann]", "ഒഉ")
add("ഴ", 5, "c", "ऴ", "zha", "മഴ",
    "A raindrop (mazha) rolling round and sliding off with a tail. No other letter ends in that tail.",
    "The famous one. Also missing from Arya-eluttu, so Ezhuthachan used the Vatteluttu letter. [icann]")
add("ീ", 5, "s", "ी", "ee", "വീട്",
    "ി with a knot tied in the top. The knot makes it long.", "", "ി")
add("ൂ", 5, "s", "ू", "oo", "പൂ",
    "The ു tail, doubled up. Two hooks, long sound.", "", "ു")

# ---------------------------------------------------------------- lesson 6: signs that stand in front
add("െ", 6, "s", "ॆ", "e (short)", "ചെവി",
    "Stands in front of its letter but is said after it, exactly the trick Hindi ि plays.", "", "േ")
add("േ", 6, "s", "े", "e (long)", "പേര്",
    "Curls in twice, top and bottom, where െ curls once. Longer to write, longer to say.",
    "Hermann Gundert added the signs that separate short from long e and o in the mid-1800s. This mark is far younger than the letters around it. [mlwiki]", "െ")
add("ൊ", 6, "s", "ॊ", "o (short)", "പൊടി",
    "െ in front and ാ behind, hugging the letter. e + aa = o.", "", "ോ")
add("ോ", 6, "s", "ो", "o (long)", "ചോറ്",
    "േ in front and ാ behind. Long front sign, long o.",
    "Also from the mid-1800s, by Hermann Gundert. [mlwiki]", "ൊ")
add("ൈ", 6, "s", "ै", "ai", "കൈ",
    "െ written twice. In kai (hand) you can count the fingers.")
add("ഏ", 6, "v", "ए", "e (long)", "ഏണി",
    "എ with a notch folded into its back. Extra fold, extra length.", "", "എ")
add("ഓ", 6, "v", "ओ", "o (long)", "ഓണം",
    "ഒ plus the ാ arc. The stretching mark stretches the o.", "", "ഒ")
add("ഐ", 6, "v", "ऐ", "ai", "ഐസ്",
    "എ with one more curl in front, the way ൈ is one more െ.", "", "എ")

# ---------------------------------------------------------------- lesson 7: chillu
add("ൻ", 7, "x", "न्", "n (no vowel)", "മീൻ",
    "ന with its last stroke thrown upwards. In every chillu, the raised tail means: stop, no vowel.", "", "ന")
add("ർ", 7, "x", "र्", "r (no vowel)", "അവർ",
    "ര with a raised tail.",
    "Unicode's names list records it as historically derived from ര, though it now serves for റ as well. [names]", "ര")
add("ൽ", 7, "x", "ल्", "l (no vowel)", "പാൽ",
    "Looks nothing like ല, and there is a reason. Think ത with a raised tail, but say l.",
    "Historically derived from ത (ta), not from ല. Unicode's names list still notes its use for a vowelless t or d. [names]", "ൻ")
add("ൾ", 7, "x", "ळ्", "l (hard, no vowel)", "മകൾ",
    "Nothing like ള, so learn it whole: a rope swing like ഗ whose end loops up into a raised tail.", "", "ൽഗ")
add("ൺ", 7, "x", "ण्", "n (hard, no vowel)", "തൂൺ",
    "ണ with a raised tail.", "", "ൻ")
add("ഈ", 7, "v", "ई", "ee", "ഈ",
    "ഇ with a two-arch tail. That tail turns ഇ ഉ ഒ into ഈ ഊ ഔ.", "", "ഇ")
add("ഊ", 7, "v", "ऊ", "oo", "ഊണ്",
    "ഉ with the same two-arch tail.", "", "ഉ")

# ---------------------------------------------------------------- lesson 8: doubles
for ch, dev, rom, word, look in [
    ("ക്ക", "क्क", "kka", "ചക്ക", "ക with one more loop: two of them sharing a single cross-stroke."),
    ("ച്ച", "च्च", "chcha", "പൂച്ച", "ച with a tiny copy tucked underneath."),
    ("ട്ട", "ट्ट", "tta (hard)", "മുട്ട", "An S with a smaller S hanging below."),
    ("ത്ത", "त्त", "ttha", "പത്ത്", "ത written twice without lifting the pen: loop, loop, loop, loop."),
    ("പ്പ", "प्प", "ppa", "അപ്പം", "Two hooks sharing one post. Some fonts put the second hook below, some above."),
    ("റ്റ", "—", "tta (as in English 'butter')", "കാറ്റ്",
     "Two റ stacked, but it is not said rra. It is the t of kaattu, a t Hindi has no letter for."),
    ("ന്ന", "न्न", "nna", "ഒന്ന്", "ന with one arch more."),
    ("മ്മ", "म्म", "mma", "അമ്മ", "Two മ leaning together: amma holding a child."),
    ("ല്ല", "ल्ल", "lla", "ഇല്ല", "ല with a small one hanging below."),
    ("ള്ള", "ळ्ळ", "lla (hard)", "വെള്ളം", "Two ള side by side on the table."),
    ("ണ്ണ", "ण्ण", "nna (hard)", "കണ്ണ്", "ണ with a small copy hanging underneath."),
    ("യ്യ", "य्य", "yya", "അയ്യോ", "യ with a small one attached below."),
    ("വ്വ", "व्व", "vva", "ചൊവ്വ", "വ with a small triangle below. ച്ച and യ്യ play the same trick."),
]: add(ch, 8, "j", dev, rom, word, look)

# ---------------------------------------------------------------- lesson 9: nasals
add("ങ", 9, "c", "ङ", "nga", "മാങ്ങ",
    "A curl, an arch, then a notched back: a mango with a bite out of it. You will nearly always meet it doubled, as ങ്ങ.", "", "ഞഒ")
add("ഞ", 9, "c", "ञ", "nja", "ഞാൻ",
    "A crab (njandŭ): one curled claw on the left, two round legs on the right.", "", "ങത")
for ch, dev, rom, word, look in [
    ("ങ്ങ", "ङ्ङ", "nnga", "തേങ്ങ", "ങ with one more loop before the notched back."),
    ("ഞ്ഞ", "ञ्ञ", "nnja", "കുഞ്ഞ്", "ഞ with an extra loop."),
    ("ങ്ക", "ङ्क", "nka", "പങ്ക്", "A small arch glued to the front of ക."),
    ("ഞ്ച", "ञ्च", "ncha", "അഞ്ച്", "The front of ഞ glued to ച."),
    ("ണ്ട", "ण्ट", "nda (hard)", "രണ്ട്", "ണ whose last arch bends into the S of ട."),
    ("ന്ത", "न्त", "ntha", "എന്ത്", "ന running straight into ത."),
    ("മ്പ", "म्प", "mba", "പാമ്പ്", "Looks like ന joined to the post of പ, but it is said mba."),
    ("ന്റ", "—", "nte (as in English 'enter')", "എന്റെ",
     "ന with a small റ beneath, but said nt, not nra. It is the ending of ente, ninte, avante."),
]: add(ch, 9, "j", dev, rom, word, look)

# ---------------------------------------------------------------- lesson 10: Sanskrit set, part one
add("ഗ", 10, "c", "ग", "ga", "ഗുരുവായൂർ",
    "One swing of a rope: down, up and over.",
    "Brahmi 𑀕 was a plain peak, Λ. [brahmi] " + GRANTHA_IMPORT, "ശ")
add("ജ", 10, "c", "ज", "ja", "ജോലി",
    "A dancer: curl of hair, arched back, and a skirt that sweeps out below.", GRANTHA_IMPORT, "ഇ")
add("ദ", 10, "c", "द", "da", "ദോശ",
    "A dosa folded in half; the notch on the right is the fold.", GRANTHA_IMPORT, "ഭഒ")
add("ബ", 10, "c", "ब", "ba", "ബസ്",
    "A bus: a curl for the wheel, arches for windows, and a flat front.",
    "Brahmi 𑀩 was a square box. [brahmi] " + GRANTHA_IMPORT, "ണ")
add("ഡ", 10, "c", "ड", "da (hard)", "ഡൽഹി",
    "A hump, then two cups.", GRANTHA_IMPORT, "ധസഢ")
add("ശ", 10, "c", "श", "sha", "ശരി",
    "ഗ with its end curled inside, just as ര is റ with its end curled inside.",
    "Brahmi 𑀰 was an arrow-like peak with a line in the middle. [brahmi]", "ഗ")
add("ഷ", 10, "c", "ष", "sha (hard)", "വിഷു",
    "Hindi ष is प with a stroke through it. ഷ is പ with a stroke through it. Same recipe.", "", "പ")
add("സ", 10, "c", "स", "sa", "സാരി",
    "ന that ends in a cup, like the drape of a saree.", "", "ഡന")
add("ഹ", 10, "c", "ह", "ha", "മഹാബലി",
    "Small hook, floor, then a big open arch: breath going out, haa.", "", "പഫ")

# ---------------------------------------------------------------- lesson 11: aspirates and rare vowels
add("ഖ", 11, "c", "ख", "kha", "സുഖം", "വ with a curl tucked inside its mouth: extra breath.", GRANTHA_IMPORT, "വ")
add("ഘ", 11, "c", "घ", "gha", "മേഘം", "പ whose post has wound round into a cloud (megham).", GRANTHA_IMPORT, "പഫ")
add("ഛ", 11, "c", "छ", "chha", "അച്ഛൻ", "The floor of ച with the head of ര.", GRANTHA_IMPORT, "ചര")
add("ച്ഛ", 11, "j", "च्छ", "chchha", "അച്ഛൻ", "ച with a small ഛ hanging below. Worth learning for one word alone: achan.")
add("ഝ", 11, "c", "झ", "jha", "ഝാൻസി", "ത and ധ side by side. The rarest consonant: recognise it and move on.", GRANTHA_IMPORT)
add("ഠ", 11, "c", "ठ", "ttha (hard)", "പാഠം",
    "A full circle. Hindi ठ is the same circle hanging from the headline.",
    "The living fossil. In Ashoka's Brahmi (3rd century BCE) it was already a circle, 𑀞, and it reached Malayalam through Grantha still a circle. [ttha]", "റം")
add("ഢ", 11, "c", "ढ", "ddha (hard)", "ഗൂഢം", "ഡ with its end curled into a loop: more breath, more curl.", GRANTHA_IMPORT, "ഡ")
add("ഥ", 11, "c", "थ", "thha", "കഥ", "ധ with its right-hand cup roofed over.",
    "Brahmi 𑀣 was a circle with a dot in it. Some scholars connect it with the Aramaic letter teth, but where Brahmi came from is still debated. [brahmi]", "ധ")
add("ധ", 11, "c", "ध", "dha", "മധുരം", "Two open cups, like the Greek ω.",
    "Brahmi 𑀥 was a D shape. [brahmi] " + GRANTHA_IMPORT, "ഥയഡ")
add("ഫ", 11, "c", "फ", "pha / fa", "ഫോൺ", "പ with the right side puffed up and closed. Used for f in loanwords, as Hindi does with फ.", GRANTHA_IMPORT, "പഹ")
add("ഭ", 11, "c", "भ", "bha", "ഭാഷ", "ദ with one more fold: heavier, like bhaaram (weight).", GRANTHA_IMPORT, "ദ")
add("ഋ", 11, "v", "ऋ", "ru", "ഋഷി", "A sage (rishi) with two hair buns, sitting cross-legged. Only in Sanskrit words.")
add("ഔ", 11, "v", "औ", "au", "ഔഷധം", "ഒ with the two-arch tail you met in ഈ and ഊ.", "", "ഒ")
add("ൃ", 11, "s", "ृ", "ru", "മൃഗം", "A curl under the letter, in the same place as Hindi ृ.", "", "ു")
add("ൗ", 11, "s", "ौ", "au", "ഗൗരവം", "Only the two-arch tail, after the letter. Older books also put a െ in front: ൌ.", "", "ന")
add("ഃ", 11, "s", "ः", "h (a puff)", "ദുഃഖം", "Two rings, one above the other: the Hindi visarga exactly.", "", "ം")

# ---------------------------------------------------------------- lesson 12: hangers and big clusters
for ch, dev, rom, word, look in [
    ("്യ", "्य", "-ya", "കാര്യം", "A tail hanging off the right side, like a long comma. Say it second: rya, kya, dya."),
    ("്ര", "्र", "-ra", "രാത്രി", "A tall curve standing on the left; in older print it scoops right under the letter. Written first, said second: tra, pra, kra."),
    ("്വ", "्व", "-va", "വിശ്വാസം", "A small bent post on the right: shva, sva, tva."),
    ("്ല", "्ल", "-la", "ക്ലാസ്", "A small ല hanging below: kla, pla, bla."),
    ("ക്ഷ", "क्ष", "ksha", "ക്ഷമ", "ക running into ഷ, the same pair hidden in Hindi क्ष."),
    ("ജ്ഞ", "ज्ञ", "njna", "ജ്ഞാനം", "ജ with ഞ, the same pair hidden in Hindi ज्ञ."),
    ("ദ്ധ", "द्ध", "ddha", "ബുദ്ധി", "ദ running straight into the cup of ധ."),
    ("ന്ദ", "न्द", "nda", "നന്ദി", "ന joined to ദ."),
    ("ന്ധ", "न्ध", "ndha", "ബന്ധം", "ന joined to ധ."),
    ("സ്ഥ", "स्थ", "stha", "സ്ഥലം", "സ joined to ഥ."),
    ("ഷ്ട", "ष्ट", "shta", "ഇഷ്ടം", "ഷ plus ട. Reformed print often leaves them apart as ഷ്‌ട; older print hangs the S below."),
    ("സ്റ്റ", "स्ट", "sta (English st)", "സ്റ്റേഷൻ", "സ with two small റ below: the st of station."),
]: add(ch, 12, "j", dev, rom, word, look,
       "In reformed print this sign stands apart; the traditional script fused it to the letter. [plos]" if ch in ("്ര",) else "")

LESSONS = {
    1: ("Arches", "Five shapes built from one move, the arch, plus a and aa.",
        "Every consonant already contains an a, exactly as in Hindi: ന is na, not n. The sign ാ stretches it: നാ is naa."),
    2: ("Hook, floor, post", "Three letters drawn on the same frame, and the most common sign in the language.",
        "ി turns up more often than any letter, about one symbol in ten. It sits after the letter, although Hindi ि sits before it. The sound order is the same."),
    3: ("Curls", "Four curled letters and the u sign. After this you can read most two-letter words.",
        "Between vowels a single ക, ച, ട, ത or പ goes soft: മകൻ is written makan but said closer to magan. You already do this when you speak. Read the letter, then let your mouth do what it always does."),
    4: ("Vowels that stand alone", "A vowel gets its own letter only at the start of a word. Plus the crescent.",
        "Hindi has no short e or o, so English spelling tends to hide the difference. Malayalam writes it: എ is short, ഏ is long. The crescent ് at the end of a word is the little ŭ in athŭ, veedŭ, naadŭ."),
    5: ("Tongue-back letters", "ട ണ ള ഴ, the sounds that make Malayalam sound like Malayalam.",
        "You can already say all four, and that is the hard part for most learners. You only need to attach a shape to each."),
    6: ("Signs that stand in front", "െ േ ൈ are written before the letter but said after it.",
        "ൊ and ോ wrap round the letter: കൊ is െ + ക + ാ. When you see a front sign, look one letter ahead, say that letter, then add the vowel."),
    7: ("Letters with the vowel cut off", "Five special letters, the chillu, that end words like avan, aval, avar.",
        "Hindi would need a halant here. Malayalam has five ready-made letters instead. They never start a word."),
    8: ("Doubles", "A doubled sound gets a joined shape.",
        "Doubling changes meaning and keeps the sound crisp: single ട in കട (kada, shop) is soft, double ട്ട in മുട്ട (mutta, egg) is hard. One surprise: റ്റ is not rra. It is the t of kaattŭ."),
    9: ("Nasal pairs", "njaan, ningal, enthŭ, ente: everyday speech runs on these.",
        "A stop after a nasal goes soft: പാമ്പ് is paambŭ, and എന്ത് (enthŭ, what) is said closer to endhŭ. ന്റ looks like nra but is the nt of ente."),
    10: ("The Sanskrit set", "ga ja da ba, sha sa ha: letters that came with Sanskrit words.",
         "Native Malayalam words mostly get by without these. They appear in Sanskrit loans you know from Hindi, and in English ones such as ബസ്."),
    11: ("Breathy and rare letters", "The aspirates. You already know every one of them from Hindi.",
         "Traditional charts give these equal billing, but in running text they are rare: together, all ten aspirates make up about 2 symbols in 100. Learn to recognise them; do not grind them."),
    12: ("Hangers and clusters", "Small signs that attach a second consonant.",
         "്ര is written first and said second: പ്ര is pra. For any cluster not listed here, read the parts in order. Newer fonts and the traditional script just join them more tightly."),
}

W = {
1: "ആന aana elephant|താ thaa give!|അതാ athaa there it is!|തറ thara floor, ground|അര ara half; waist|നര nara grey hair|അറ ara store-room, chamber|ആ aa that|താര thaara Thaara (a name); star",
2: "പനി pani fever|ചിരി chiri laughter, smile|അരി ari rice (uncooked)|പാവ paava doll|പാറ paara rock|വാ vaa come!; mouth|പറ para say it!|നിറം niram colour|താരം thaaram star|വരി vari line, queue|തിര thira wave|പാതി paathi half|വിവരം vivaram information|ആവി aavi steam|വനം vanam forest",
3: "ചായ chaaya tea|കറി kari curry|മല mala mountain|മരം maram tree|തല thala head|മതി mathi enough|വില vila price|പുക puka smoke|മുറി muri room|കുതിര kuthira horse|പുലി puli leopard, tiger|മുതല muthala crocodile|വലിയ valiya big|പുതിയ puthiya new|കാലം kaalam time, era|ചുമ chuma cough|കല kala art|കര kara shore|പല pala many",
4: "ഇല ila leaf|എലി eli rat|ഒരു oru one, a|അത് athu that|ഇത് ithu this|ആറ് aaru six|ഇനി ini from now on, next|എരുമ eruma buffalo|വയറ് vayaru belly|കാത് kaathu ear|എരിവ് erivu spiciness|മാവ് maavu mango tree; batter|ചിറക് chiraku wing|ഉയരം uyaram height|അറിവ് arivu knowledge|ഉറി uri hanging pot-holder",
5: "വീട് veedu house|മഴ mazha rain|പുഴ puzha river|വഴി vazhi way, road|പഴം pazham banana, fruit|നാട് naadu homeland, native place|കട kada shop|കുട kuda umbrella|പണം panam money|മണി mani bell; o'clock|വള vala bangle|കളി kali game, play|കിളി kili bird|മുടി mudi hair|മുളക് mulaku chilli|പുളി puli tamarind; sourness|ആട് aadu goat|തീ thee fire|നീ nee you|പൂ poo flower|ചൂട് choodu heat|കൂട് koodu nest, cage|വാഴ vaazha banana plant|നീളം neelam length",
6: "പേര് peru name|കൈ kai hand|ചോറ് choru cooked rice|കോഴി kozhi chicken|ഇവിടെ ivide here|അവിടെ avide there|എവിടെ evide where|വേണം venam want, need|ചെവി chevi ear|പേന pena pen|രാവിലെ raavile in the morning|ചെറിയ cheriya small|തൈര് thairu curd|മോര് moru buttermilk|പൊടി podi powder, dust|കൊതുക് kothuku mosquito|വേറെ vere other, different|പോയി poyi went|പോകാം pokaam let's go|ചോര chora blood|ഏണി eni ladder|ഓണം onam Onam|ഓല ola palm leaf|കേരളം keralam Kerala",
7: "അവൻ avan he|അവൾ aval she|അവർ avar they|മകൻ makan son|മകൾ makal daughter|മീൻ meen fish|പാൽ paal milk|തേൻ then honey|കാൽ kaal leg|കടൽ kadal sea|വാതിൽ vaathil door|മുയൽ muyal rabbit|മയിൽ mayil peacock|കയർ kayar rope, coir|വെയിൽ veyil sunshine|പകൽ pakal daytime|തൂൺ thoon pillar|കൂൺ koon mushroom|ഊണ് oonu meal, lunch|ഈ ee this|മലയാളം malayaalam Malayalam",
8: "അമ്മ amma mother|ഇല്ല illa no, there isn't|വെള്ളം vellam water|ഒന്ന് onnu one|മൂന്ന് moonnu three|പത്ത് patthu ten|ഇന്ന് innu today|പൂച്ച poocha cat|പട്ടി patti dog|കാക്ക kaakka crow|ചക്ക chakka jackfruit|അപ്പം appam appam|പുട്ട് puttu puttu|മുട്ട mutta egg|ഉപ്പ് uppu salt|ഉള്ളി ulli onion|കണ്ണ് kannu eye|പല്ല് pallu tooth|കാറ്റ് kaattu wind|മുറ്റം muttam front yard|തെറ്റ് thettu mistake|നല്ല nalla good|പച്ച pacha green|ചേച്ചി chechi elder sister|ചേട്ടൻ chettan elder brother|അയ്യോ ayyo oh no!|ചൊവ്വ chovva Tuesday; Mars|കൊച്ചി kochi Kochi",
9: "ഞാൻ njaan I|നിങ്ങൾ ningal you (plural, polite)|എന്ത് enthu what|എന്റെ ente my|നിന്റെ ninte your|എങ്ങനെ engane how|ഉണ്ട് undu there is, have|രണ്ട് randu two|അഞ്ച് anchu five|മാങ്ങ maanga mango|തേങ്ങ thenga coconut|കുഞ്ഞ് kunju baby|കഞ്ഞി kanji rice porridge|മഞ്ഞ manja yellow|ഇഞ്ചി inchi ginger|പാമ്പ് paambu snake|അമ്പലം ambalam temple|വണ്ടി vandi vehicle|മുണ്ട് mundu mundu|മുന്തിരി munthiri grape|ചന്ത chantha market|പങ്ക് panku share, portion",
10: "ശരി shari okay, right|സമയം samayam time|ദിവസം divasam day|മാസം maasam month|ജോലി joli job, work|ജനൽ janal window|ബസ് bas bus|ഐസ് ais ice|ദോശ dosha dosa|ബിരിയാണി biriyaani biryani|സാരി saari saree|സിനിമ sinima film|പൈസ paisa money|മീശ meesha moustache|ദൂരം dooram distance|ആകാശം aakaasham sky|ജീവിതം jeevitham life|വിശപ്പ് vishappu hunger|വിഷു vishu Vishu|മഹാബലി mahaabali Mahabali|ഗുരുവായൂർ guruvaayoor Guruvayur|ഡൽഹി dalhi Delhi|രാജാവ് raajaavu king",
11: "അച്ഛൻ achan father|സുഖം sukham well-being, comfort|മുഖം mukham face|കഥ katha story|ഫോൺ phon phone|ഭാഷ bhaasha language|മധുരം madhuram sweetness|ഭയം bhayam fear|ഭാരം bhaaram weight|പാഠം paadam lesson|മേഘം megham cloud|ആഘോഷം aaghosham celebration|മൃഗം mrugam animal|കൃഷി krushi farming|രഥം ratham chariot|ഗൂഢം goodam secret, hidden|ഔഷധം aushadham medicine|ഗൗരവം gauravam seriousness|ഋഷി rishi sage|ദുഃഖം dukham sorrow|ഝാൻസി jhaansi Jhansi",
12: "എത്ര ethra how much, how many|രാത്രി raathri night|യാത്ര yaathra journey|കാര്യം kaaryam matter, thing|നന്ദി nandi thanks|ഇഷ്ടം ishtam liking|സ്ഥലം sthalam place|സദ്യ sadya feast|വിദ്യ vidya learning|ക്ലാസ് klaas class|സ്റ്റേഷൻ steshan station|സ്കൂൾ skool school|പുസ്തകം pusthakam book|വിശ്വാസം vishwaasam belief, trust|സ്വപ്നം swapnam dream|ബുദ്ധി buddhi intelligence|ബന്ധം bandham relationship|ക്ഷമ kshama patience|ക്ഷേത്രം kshethram temple|പ്രേമം premam love|ഗ്രാമം graamam village|വ്യാഴം vyaazham Thursday; Jupiter|ഡോക്ടർ doktar doctor|ജ്ഞാനം njnaanam wisdom",
}
WORDS = {}
for les, s in W.items():
    WORDS[les] = [(p.split(" ", 2)[0], p.split(" ", 2)[1], p.split(" ", 2)[2]) for p in s.split("|")]

# Human recordings from the SMC Malayalam Speech Corpus (CC BY-SA 4.0). Text must match metadata.tsv exactly.
SENTENCES = [
 ("നിന്റെ പേരെന്താണ്?", "What's your name?"),
 ("ഇന്ന് ഓഫിസിൽ പോയോ?", "Did you go to the office today?"),
 ("കുറച്ച് കൂടി കഴിയ്ക്കൂ.", "Eat a little more."),
 ("ഭക്ഷണം കഴിച്ചിട്ടേ പോകാവൂ.", "You can't leave until you've eaten."),
 ("ഇന്നെന്താണ് ഊണിന് കൂട്ടാൻ?", "What's the curry with lunch today?"),
 ("മൊത്തം എത്ര രൂപയായി?", "How much did it come to altogether?"),
 ("സ്വർണ്ണത്തിനൊക്കെ ഇപ്പൊ എന്താ വില?", "What's gold going for these days?"),
 ("കാര്യമായിട്ടൊന്നുമില്ല.", "Nothing much."),
 ("എന്നാൽ പിന്നെ നമുക്ക് ഓടാം.", "In that case, let's run."),
 ("നീ താജ്മഹൽ കണ്ടിട്ടുണ്ടോ?", "Have you seen the Taj Mahal?"),
 ("നിങ്ങൾ ഏത് ട്രെയിനിലാണ് വന്നത്?", "Which train did you come on?"),
 ("ആശുപത്രിയിൽ ഒന്ന് പോകണം.", "I need to go to the hospital."),
 ("ഒരു സന്തോഷ വാർത്ത അറിയിക്കാനുണ്ട്.", "There's some happy news to share."),
 ("ഇപ്പോഴാണ് ശ്വാസം നേരെ വീണത്.", "Only now can I breathe easy."),
 ("മീശ വടിച്ചാൽ ഇനി വരുമോ ആവോ?", "If I shave off my moustache, will it ever grow back, I wonder?"),
 ("ഇയാൾ വൻ കോമഡിയാണല്ലോ.", "This guy is hilarious."),
 ("താൻ പാതി ദൈവം പാതി.", "Half you, half God. (God helps those who help themselves.)"),
 ("ഗതികെട്ടാൽ പുലി പുല്ലും തിന്നും.", "When desperate, even a tiger eats grass."),
 ("അണ്ണാൻ മൂത്താലും മരം കേറ്റം മറക്കുമോ?", "However old the squirrel, does it forget how to climb a tree?"),
 ("അണ്ണാൻ കുഞ്ഞും തന്നാലായത്.", "Even a baby squirrel does what it can."),
 ("ഐക്യമത്യം മഹാബലം.", "Unity is great strength."),
 ("പലതുള്ളിപ്പെരുവെള്ളം.", "Many drops make a flood."),
 ("തീയില്ലാതെ പുകയില്ല.", "No smoke without fire."),
 ("കുരക്കുന്ന പട്ടി കടിക്കില്ല.", "A barking dog doesn't bite."),
 ("മിന്നുന്നതെല്ലാം പൊന്നല്ല", "All that glitters is not gold."),
 ("വന്ന വഴി മറക്കരുത്.", "Don't forget the road you came by."),
 ("കാക്കയ്ക്കും തൻകുഞ്ഞ് പൊൻകുഞ്ഞ്.", "Even to a crow, its own chick is golden."),
 ("അടിതെറ്റിയാൽ ആനയും വീഴും.", "Lose its footing and even an elephant falls."),
 ("എലിയെ പേടിച്ച് ഇല്ലം ചുട്ടു.", "Burnt the house down for fear of a rat."),
 ("പാലം കുലുങ്ങിയാലും കേളൻ കുലുങ്ങില്ല.", "The bridge may shake, but Kelan won't."),
 ("മെല്ലെത്തിന്നാൽ മുള്ളും തിന്നാം.", "Eat slowly and you can eat even thorns."),
 ("അരിയെറിഞ്ഞാൽ ആയിരം കാക്ക.", "Throw some rice and a thousand crows turn up."),
 ("കാണം വിറ്റും ഓണമുണ്ണണം.", "Celebrate Onam even if you must sell your land."),
 ("നിറകുടം തുളുമ്പില്ല.", "A full pot doesn't splash."),
 ("കള്ളൻ കപ്പലിൽ തന്നെ.", "The thief is right here on the ship."),
 ("ഒരു വെടിക്കു രണ്ടു പക്ഷി.", "Two birds with one shot."),
 ("പൂച്ചയ്ക്കാര് മണികെട്ടും?", "Who will bell the cat?"),
 ("ആന മെലിഞ്ഞാൽ തൊഴുത്തിൽ കെട്ടാമോ?", "Can you tie an elephant in the cowshed just because it's grown thin?"),
]

# ---------------------------------------------------------------- look-alikes: lesson, letters, how to tell them apart
PAIRS = [
    (1, "റ ര", "ര curls back inside itself. റ just stops."),
    (1, "ന ത", "ന is two arches meeting at a middle leg. In ത the arches cross and make a loop in the middle."),
    (1, "അ ആ", "Look at the end. In അ the tail stays tucked in; in ആ it swings down and under."),
    (2, "പ വ", "Look at the left. പ starts with a small hook, വ with an arch as tall as the letter."),
    (2, "ച പ", "Follow the floor line to the left. In ച it pokes out past the hook."),
    (4, "ഇ ഉ", "Both sit on a table line. ഇ has one more arch above it."),
    (5, "ന ണ", "ണ opens with a curl and has an extra arch. ന has two arches and no curl."),
    (5, "ഒ ഉ ള", "ഒ has a notch on the right and no table. ഉ has a table and no notch. ള has both."),
    (6, "എ ഏ", "Look at the curve on the right. ഏ has a notch folded into it. Extra fold, extra length."),
    (6, "ഒ ഓ", "ഓ is ഒ with the stretching mark ാ on the end."),
    (6, "െ േ", "െ curls in once, at the bottom. േ curls in twice, top and bottom. Two curls, long e."),
    (6, "ി ീ", "ീ has a small knot in the top. The knot makes it long."),
    (6, "ു ൂ", "ൂ has a second hook. Two hooks, long oo."),
    (7, "ൻ ൽ", "ൻ has a straight middle leg, like ന. ൽ has crossed arches, like ത."),
    (7, "ൽ ൾ", "ൽ opens with an arch, ൾ with a cup."),
    (7, "ൻ ൺ", "Same as ന and ണ: the hard one starts with a curl and has one more arch."),
    (7, "ഈ ഊ", "Cover the two-arch tail and you are back to ഇ and ഉ."),
    (9, "ങ ഞ", "Look at the right. ങ ends in a notch, ഞ in two crossed arches like ത."),
    (9, "ന്ന ന്ത", "ന്ന is a row of plain arches. ന്ത has the crossed loop of ത in it."),
    (9, "മ്മ മ്പ", "മ്മ stays closed all along the floor. മ്പ starts with an open arch."),
    (9, "ണ്ണ ണ്ട", "ണ്ണ has a small copy hanging below. ണ്ട ends in the S of ട."),
    (9, "റ്റ ന്റ", "Read the top letter. റ over റ is tta; ന over റ is nte."),
    (10, "ഗ ശ", "The same pair as റ and ര: ശ curls its end inside, ഗ leaves it open."),
    (10, "ദ ഒ", "Look at the left. ദ is an open arch, ഒ starts with a curl."),
    (10, "സ ഡ", "Look at the middle. സ comes down as a straight leg, then a cup on the right. ഡ goes arch, cup, post, cup."),
    (10, "ബ ണ", "ബ ends in a straight post, ണ in an open arch."),
    (10, "ഷ പ", "ഷ has a stroke running through it, just like Hindi ष beside प."),
    (10, "ഇ ജ", "Under ഇ is a flat table line. Under ജ the line crosses over and curls into a loop."),
    (11, "ദ ഭ", "ഭ has a bar and a second fold inside. ദ has only the notch."),
    (11, "ഖ വ", "ഖ starts with a curl inside the arch. വ starts with a plain arch."),
    (11, "ഘ ഫ ഹ", "In ഘ the hook sits high up. In ഫ and ഹ it sits on the floor: ഫ ends closed, ഹ ends in an open arch."),
    (11, "ച ഛ", "ഛ ends in a curl like ര. ച ends in a straight post."),
    (11, "ഡ ഢ", "ഢ curls its end into a loop. More curl, more breath."),
    (11, "ഥ ധ യ", "ഥ is closed on the right. ധ is two open cups. In യ the left loop crosses over itself."),
    (11, "റ ഠ ം", "റ is open below, ഠ is a full circle, and ം is a small ring that sits low and always follows another letter."),
    (12, "ക്ക ക്ഷ", "ക്ക ends in a loop. ക്ഷ ends in the post of ഷ, with a stroke through it."),
    (12, "ദ്ധ ന്ധ", "Both end in the cups of ധ. Read the first arch: with a notch it is ദ, with a leg it is ന."),
]
