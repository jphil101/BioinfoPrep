"""Detect labels that are a scientific name written in another script.

Wikidata labels in many languages are transliterated binomials (Malayalam
"സിംബോപോഗോൺ സിട്രാറ്റസ്" = Cymbopogon citratus, Hindi "मिरिस्तिका फ्राग्रान्स" =
Myristica fragrans). They are article titles, not vernacular names, and must not
count as "the language has a word for it". A label that only spells the genus
("यूकेलिप्टस" = Eucalyptus) is often a genuine, adopted loanword, so it is kept as
a name but flagged as a loan.

Method: romanise the label (ISO-15919-like via indic_transliteration for Indic
scripts, unidecode otherwise), map both it and the Latin name onto coarse phonetic
classes that survive transliteration into scripts without voicing, aspiration or
v/b contrasts (Tamil, Bengali), drop vowels, and compare token by token with
rapidfuzz.
"""
import re
import unicodedata

from rapidfuzz import fuzz
from unidecode import unidecode

try:
    from indic_transliteration import sanscript
    from indic_transliteration.sanscript import transliterate
    _INDIC = {
        "DEVANAGARI": sanscript.DEVANAGARI, "BENGALI": sanscript.BENGALI, "GURMUKHI": sanscript.GURMUKHI,
        "GUJARATI": sanscript.GUJARATI, "ORIYA": sanscript.ORIYA, "TAMIL": sanscript.TAMIL,
        "TELUGU": sanscript.TELUGU, "KANNADA": sanscript.KANNADA, "MALAYALAM": sanscript.MALAYALAM,
    }
except ImportError:  # pragma: no cover
    _INDIC = {}


def script_of(s):
    for ch in str(s):
        if ch.isalpha():
            try:
                return unicodedata.name(ch).split(" ")[0]
            except ValueError:
                return "UNKNOWN"
    return "NONE"


def romanise(s):
    s = re.sub(r"\(.*?\)", " ", str(s))           # drop parentheticals, e.g. "അകിൽ (Aquilaria …)"
    s = s.replace("\u200c", "").replace("\u200d", "")
    sc = script_of(s)
    if sc in _INDIC:
        r = transliterate(s, _INDIC[sc], sanscript.IAST)
        # Malayalam/Tamil write alveolar t as doubled ṟ; Tamil ṉṟ = ndr
        r = r.replace("ṟṟ", "t").replace("ṉṟ", "ndr").replace("ṟ", "r").replace("ḻ", "l")
        r = r.replace("ẏ", "y")
        return unidecode(r).lower()
    r = unidecode(s).lower()
    if sc == "ARABIC":  # waw / ya are mostly vowels in Perso-Arabic spellings of Latin names
        r = r.replace("w", "u").replace("y", "i")
    return r


_LATIN_RULES = [
    (r"ph", "f"), (r"rh", "r"), (r"th", "t"), (r"ch", "k"), (r"sch", "sk"), (r"qu", "kv"),
    (r"c(?=[eiy])", "s"), (r"c", "k"), (r"q", "k"), (r"x", "ks"), (r"y", "i"), (r"ae", "e"), (r"oe", "e"),
]
# coarse classes: labials P, dentals/retroflex T, velars K, sibilants/affricates S, nasals N, M, liquids R, L
_CLASS = str.maketrans({"p": "P", "b": "P", "f": "P", "v": "P", "w": "P",
                        "t": "T", "d": "T",
                        "k": "K", "g": "K",
                        "s": "S", "z": "S", "j": "S", "c": "S",
                        "n": "N", "m": "M", "r": "R", "l": "L"})


def _classes(s):
    s = re.sub(r"[^a-z]", "", s)
    s = re.sub(r"([bcdgjkpt])h", r"\1", s)   # drop aspiration
    s = s.replace("sh", "s").replace("h", "")
    s = re.sub(r"[aeiouy]", "", s).translate(_CLASS)
    s = re.sub(r"[a-z]", "", s)              # anything left unmapped (e.g. stray x) is dropped
    return re.sub(r"(.)\1+", r"\1", s)        # collapse geminates


def latin_key(w):
    w = w.lower()
    for a, b in _LATIN_RULES:
        w = re.sub(a, b, w)
    return _classes(w)


def label_keys(label):
    toks = [t for t in re.split(r"[\s\-‐–_/,]+", romanise(label)) if t]
    return [_classes(t) for t in toks if _classes(t)]


def sim(a, b):
    if not a or not b:
        return 0.0
    return fuzz.ratio(a, b) / 100


def classify(label, genus, epithet):
    """Return 'translit_binomial', 'genus_loan' or 'other' for one label."""
    if not genus:
        return "other"
    g, e = latin_key(genus), latin_key(epithet or "")
    ks = label_keys(label)
    if not ks:
        return "other"
    whole = "".join(ks)
    if len(ks) >= 2 and e:
        if sim(ks[0], g) >= 0.75 and max(sim(k, e) for k in ks[1:]) >= 0.75:
            return "translit_binomial"
    if e and len(whole) >= 5 and sim(whole, g + e) >= 0.8:
        return "translit_binomial"
    if len(g) >= 3 and (sim(ks[0], g) >= 0.8 or (len(ks) == 1 and sim(whole, g) >= 0.8)):
        return "genus_loan"
    if len(g) == 2 and ks[0] == g:
        return "genus_loan"
    return "other"
