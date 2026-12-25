"""Build ../malayalam-script.apkg from the same data as the course.
Usage: python build_deck.py <node_modules/@fontsource dir>   (needs genanki, fonttools, brotli)"""
import re, shutil, sys, tempfile
from html import escape
from pathlib import Path
import genanki
from fontTools import subset
from fontTools.ttLib import TTFont
from build_course import BR, GR, FS, payload, AID
from data import L, LESSONS, WORDS, SENTENCES, SOURCES, PAIRS
import json

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'malayalam-script.apkg'
AUD = HERE.parent / 'course' / 'audio'
TMP = Path(tempfile.mkdtemp())
P = payload(); S = P['S']; BY = {l['ch']: l for l in P['L']}
WINFO = {w['w']: w for ws in P['W'].values() for w in ws}
DICTATE = 8                     # words per lesson that also get a listen-and-write card
OLD_PRINT = re.compile('[ുൂൃ]|്ര')   # shapes that joined-style fonts draw differently
media = []

# ---- media: names are prefixed so they cannot clash with other decks; a leading _ keeps Anki's media check off fonts
def font(name, pkg, sub, text=None):
    f = TTFont(FS / pkg / 'files' / f'{pkg}-{sub}-400-normal.woff2')
    if text:
        s = subset.Subsetter(subset.Options(layout_features=['*'])); s.populate(text=text); s.subset(f)
    f.flavor = None; p = TMP / f'_mlscript_{name}.ttf'; f.save(p); media.append(str(p))
font('noto', 'noto-sans-malayalam', 'malayalam'); font('manjari', 'manjari', 'malayalam'); font('hand', 'chilanka', 'malayalam')
font('dev', 'noto-sans-devanagari', 'devanagari'); font('brahmi', 'noto-sans-brahmi', 'brahmi', ''.join(map(chr, BR.values())))
font('grantha', 'noto-sans-grantha', 'grantha', ''.join(map(chr, GR.values())))
def snd(a):
    p = TMP / f'mlscript_{a}.mp3'
    if not p.exists(): shutil.copy(AUD / f'{a}.mp3', p); media.append(str(p))
    return f'[sound:{p.name}]'

CSS = '''
@font-face{font-family:mlNoto;src:url("_mlscript_noto.ttf")}@font-face{font-family:mlManjari;src:url("_mlscript_manjari.ttf")}
@font-face{font-family:mlHand;src:url("_mlscript_hand.ttf")}@font-face{font-family:mlDev;src:url("_mlscript_dev.ttf")}
@font-face{font-family:mlBrahmi;src:url("_mlscript_brahmi.ttf")}@font-face{font-family:mlGrantha;src:url("_mlscript_grantha.ttf")}
.card{--ink:#23090e;--mute:#6d4a50;--act:#a8142c;--tint:#fbe9ea;--line:#e6c9cd;--sun:#ffc21a;background:#fff;color:var(--ink);
 font:18px/1.45 -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,mlNoto,mlDev,mlBrahmi,mlGrantha,sans-serif;text-align:center;margin:0;padding:16px}
.card.nightMode,.card.night_mode,.nightMode .card,.night_mode .card{--ink:#fbeef0;--mute:#cfa9af;--act:#ff8b9b;--tint:#32141a;--line:#56303a;background:#1b0b0e;color:var(--ink)}
.wrap{max-width:560px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr);gap:14px;justify-items:center}
.ask{color:var(--mute);font-size:16px}.ml{font-family:mlNoto,sans-serif;font-weight:400}.f1{font-family:mlNoto}.f2{font-family:mlManjari}.f3{font-family:mlHand}
.glyph{font-size:120px;line-height:1.45}.word{font-size:64px;line-height:1.5;max-width:100%;overflow-wrap:anywhere}.sent{font-size:32px;line-height:1.6;max-width:100%;overflow-wrap:anywhere}
.snd{font-size:30px;font-weight:700}.dv{font-family:mlDev,sans-serif;font-weight:400;font-size:1.15em}.mean{font-size:21px}
.faces{display:flex;flex-wrap:wrap;gap:6px 22px;justify-content:center;font-size:52px;line-height:1.5}.faces small,.lin small{display:block;font:13px/1.3 -apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--mute)}
.box{text-align:left;width:100%;box-sizing:border-box;border-top:1px solid var(--line);padding-top:12px}.box b{display:block;font-size:14px;color:var(--act)}
.lin{display:flex;flex-wrap:wrap;gap:20px;justify-content:center;font-size:34px;line-height:1.4}
.pen{background:var(--tint);border-radius:12px;padding:14px;width:220px;height:170px;box-sizing:border-box}.pen svg{width:100%;height:100%;overflow:visible}
.pen path{fill:none;stroke-width:15;stroke-linecap:round;stroke-linejoin:round}.pen .g{stroke:var(--line)}
.pen .p{stroke:var(--act);stroke-dasharray:1.02;animation:mldraw .8s ease-in-out both;animation-delay:calc(.3s + var(--i)*.95s)}
.pen circle{fill:var(--sun)}.pen text{fill:#23090e;font:700 15px Arial,sans-serif;text-anchor:middle}
@keyframes mldraw{0%{stroke-dashoffset:1.02;opacity:0}1%{opacity:1}100%{stroke-dashoffset:0;opacity:1}}
@media(prefers-reduced-motion:reduce){.pen .p{animation:none;stroke-dasharray:none}}
.parts{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}.parts span{background:var(--tint);border-radius:10px;padding:4px 12px;font-size:28px;line-height:1.5}.parts small{display:block;font-size:14px;color:var(--mute)}
.pair{display:flex;flex-wrap:wrap;gap:34px;justify-content:center;font-size:88px;line-height:1.45}.pair small{display:block;font-size:19px;font-weight:700;line-height:1.3}
a{color:var(--act)}
'''
# picks one of three typefaces for the question, so the letter is learned rather than one font
VARY = '{{#Vary}}<script>(function(){var e=document.getElementById("mlg");if(e)e.className+=" f"+(1+Math.floor(Math.random()*3))})()</script>{{/Vary}}'
W = lambda s: f'<div class="wrap">{s}</div>'
FACES = ('<div class="faces"><span class="f1">{{%s}}<small>print</small></span><span class="f2">{{%s}}<small>rounded</small></span>'
         '<span class="f3">{{%s}}<small>handwritten</small></span></div>')
MORE = ('<div class="box"><b>Picture it</b>{{Look}}</div>{{#History}}<div class="box"><b>History</b>{{History}}</div>{{/History}}'
        '{{#Family}}<div class="lin">{{Family}}</div>{{/Family}}')
SOUND = '<div class="snd">{{Sound}} {{#Hindi}}&nbsp;<span class="dv">{{Hindi}}</span>{{/Hindi}}</div>'
ANCHOR = '<div class="mean"><span class="ml">{{Word}}</span> {{WordSound}}, {{WordMeaning}}</div>'
def model(i, name, fields, tmpl):
    return genanki.Model(i, name, fields=[{'name': f} for f in fields], css=CSS, sort_field_index=0,
                         templates=[{'name': n, 'qfmt': W(q), 'afmt': W(a)} for n, q, a in tmpl])
LETTER = model(1735100101, 'Malayalam script: letter',
    ['Key', 'Letter', 'Kind', 'Sound', 'Hindi', 'Word', 'WordSound', 'WordMeaning', 'Audio', 'Look', 'History', 'Family', 'Strokes', 'Vary'],
    [('1 Read', '<div class="ask">{{Kind}}. What sound?</div><div class="glyph ml" id="mlg">{{Letter}}</div>' + VARY,
      FACES % (('Letter',)*3) + SOUND + '{{Audio}}' + ANCHOR + MORE + '<div class="pen">{{Strokes}}</div>'),
     ('2 Write', '<div class="ask">Write it on paper, then check. {{Kind}}.</div>' + SOUND + '<div class="mean">as in {{WordSound}}, {{WordMeaning}}</div>{{Audio}}',
      '<div class="glyph ml">{{Letter}}</div><div class="pen">{{Strokes}}</div>' + SOUND + ANCHOR + MORE)])
WORD = model(1735100102, 'Malayalam script: word', ['Key', 'Word', 'Sound', 'Meaning', 'Audio', 'Parts', 'Dictate', 'Vary'],
    [('1 Read aloud', '<div class="ask">Read it aloud</div><div class="word ml" id="mlg">{{Word}}</div>' + VARY,
      '<div class="word ml">{{Word}}</div><div class="snd">{{Sound}}</div><div class="mean">{{Meaning}}</div>{{Audio}}<div class="parts">{{Parts}}</div>'
      '<div class="faces" style="font-size:34px"><span class="f2">{{Word}}<small>rounded</small></span><span class="f3">{{Word}}<small>handwritten</small></span></div>'),
     ('2 Dictation', '{{#Dictate}}<div class="ask">Listen, then write it on paper</div>{{Audio}}<div class="snd">{{Sound}}</div><div class="mean">{{Meaning}}</div>{{/Dictate}}',
      '<div class="word ml">{{Word}}</div><div class="snd">{{Sound}}</div><div class="mean">{{Meaning}}</div><div class="parts">{{Parts}}</div>')])
PAIR = model(1735100103, 'Malayalam script: look-alikes', ['Key', 'Letters', 'Answers', 'Tell'],
    [('1 Tell apart', '<div class="ask">Look-alikes. Say each one, and say what gives it away.</div><div class="pair ml">{{Letters}}</div>',
      '<div class="pair ml">{{Answers}}</div><div class="mean">{{Tell}}</div>')])
SENT = model(1735100104, 'Malayalam script: sentence', ['Key', 'Sentence', 'Audio', 'Meaning'],
    [('1 Read aloud', '<div class="ask">Read it aloud. What does it mean?</div><div class="sent ml">{{Sentence}}</div>',
      '<div class="sent ml">{{Sentence}}</div>{{Audio}}<div class="mean">{{Meaning}}</div><div class="ask">Recording: SMC Malayalam Speech Corpus, CC BY-SA 4.0</div>')])

face = lambda l: 'ക' + l['ch'] if l['kind'] == 's' or l.get('hang') else l['ch']
def kind(l):
    if l['ch'] in '്ംഃ': return 'Sign, shown on ക'
    if l.get('hang'): return 'Attached consonant, shown on ക'
    return {'v': 'Vowel letter, used at the start of a word', 's': 'Vowel sign, shown on ക', 'c': 'Consonant',
            'x': 'Chillu, a consonant with no vowel', 'j': 'Joined letter'}[l['kind']]
def cite(t): return re.sub(r'\s*\[(\w+)\]', lambda m: f' <a href="{escape(SOURCES[m[1]][1])}">source</a>', escape(t, quote=False))
def family(l):
    if not l.get('brahmi'): return ''
    row = [(l['brahmi'], 'Brahmi', ''), (l['grantha'], 'Grantha', ''), (l['ch'], 'Malayalam', 'ml'), (l['dev'], 'Hindi cousin', 'dv')]
    return ''.join(f'<span class="{c}">{g}<small>{n}</small></span>' for g, n, c in row if g and g != '—')
def pen(ch):
    s = S[ch]; n = len(s['s']); o = f'<svg viewBox="-16 -16 {s["w"]+32} {s["h"]+32}">'
    o += ''.join(f'<path class="g" d="{d}"></path>' for d in s['s'])
    o += ''.join(f'<path class="p" pathLength="1" style="--i:{i}" d="{d}"></path>' for i, d in enumerate(s['s']))
    for i, d in enumerate(s['s']):
        x, y = map(int, re.findall(r'-?\d+', d)[:2])
        o += f'<circle cx="{x}" cy="{y}" r="{11 if n > 1 else 9}"></circle>' + (f'<text x="{x}" y="{y+5}">{i+1}</text>' if n > 1 else '')
    return o + '</svg>'

DESC = ('Read and write Malayalam script. Twelve lesson decks, then real sentences. Study the top deck and the lessons come in order. '
        'Word audio is computer generated. Sentence audio is by human speakers, from the SMC Malayalam Speech Corpus (CC BY-SA 4.0). '
        'Pen paths come from the Nupuram typeface by Santhosh Thottingal / SMC (MIT). Fonts: Noto, Manjari, Chilanka (OFL).')
ROOT = 'Malayalam script'
decks = {0: genanki.Deck(1735100200, ROOT, DESC)}
for n, (name, _, _) in LESSONS.items(): decks[n] = genanki.Deck(1735100200 + n, f'{ROOT}::{n:02d} {name}')
decks[13] = genanki.Deck(1735100213, f'{ROOT}::13 Real sentences')
due = 0
def note(n, m, key, fields, tags):
    global due; due += 1
    decks[n].add_note(genanki.Note(m, fields, guid=genanki.guid_for('ml-script-v1', m.name, key), tags=['ml-script', f'lesson-{n:02d}'] + tags, due=due))
RARE = set('ഝഢഛഋൃഃഔൗ')
for n in LESSONS:
    for i, l in enumerate([l for l in P['L'] if l['lesson'] == n]):
        a = WINFO[l['word']]; dev = '' if l['dev'] == '—' else ('क' + l['dev'] if l['kind'] == 's' or l.get('hang') else l['dev'])
        note(n, LETTER, l['ch'], [f'{n:02d}-{i+1:02d} {face(l)}', face(l), kind(l), escape(l['rom'], quote=False), dev, a['w'], a['r'], escape(a['g'], quote=False),
             snd(a['a']), escape(l['look'], quote=False), cite(l['origin']), family(l), pen(l['ch']), '' if OLD_PRINT.search(l['ch']) else '1'],
             ['letter'] + (['rare'] if l['ch'] in RARE else []))
    for i, (w, r, g) in enumerate(WORDS[n]):
        parts = ''.join(f'<span class="ml">{"ക"+u if BY.get(u, {}).get("kind") == "s" or u[0] == "്" else u}<small>{escape(s, quote=False)}</small></span>' for u, s in WINFO[w]['u'])
        note(n, WORD, w, [f'{n:02d}-{i+1:02d} {w}', w, r, escape(g, quote=False), snd(AID[w]), parts, '1' if i < DICTATE else '',
             '1' if n >= 8 and not OLD_PRINT.search(w) else ''], ['word'])
    for i, (_, p, t) in enumerate([x for x in PAIRS if x[0] == n]):
        ls = [BY[c] for c in p.split()]
        note(n, PAIR, p, [f'{n:02d}-{i+1:02d} {p}', ''.join(f'<span>{face(l)}</span>' for l in ls),
             ''.join(f'<span>{face(l)}<small>{escape(l["rom"], quote=False)}</small></span>' for l in ls), t], ['look-alike'])
for i, (t, g) in enumerate(SENTENCES):
    note(13, SENT, t, [f'13-{i+1:02d}', t, snd(f's{i:02d}'), escape(g, quote=False)], ['sentence'])
pk = genanki.Package(list(decks.values())); pk.media_files = media
pk.write_to_file(OUT); shutil.rmtree(TMP)
print(OUT, OUT.stat().st_size // 1024, 'KB', due, 'notes', len(media), 'media')
