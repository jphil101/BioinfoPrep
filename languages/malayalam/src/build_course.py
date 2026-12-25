"""Build ../course/index.html from data.py, strokes.json and template.html.
Usage: python build_course.py <node_modules/@fontsource dir> [units.json with symbol counts]"""
import json, sys, base64, io, re
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from data import *
from check import units, need, level, HANG
HERE = Path(__file__).resolve().parent
FS = Path(sys.argv[1])
COVF = HERE / 'coverage.json'
if len(sys.argv) > 2:
    U = json.load(open(sys.argv[2])); tot = sum(U.values())
    COVF.write_text(json.dumps({n: round(100*sum(c for u, c in U.items() if (need(u) or 99) <= n)/tot, 1) for n in range(1, 13)}))
COV = json.loads(COVF.read_text())

# ---- letter ancestry: same letter in Brahmi and Grantha, by Unicode identity
BR = dict(zip('അആഇഈഉഊഋഎഏഐഒഓഔ', [0x11005, 0x11006, 0x11007, 0x11008, 0x11009, 0x1100A, 0x1100B, 0x1100F, 0x1100F, 0x11010, 0x11011, 0x11011, 0x11012]))
BR.update({c: 0x11013+i for i, c in enumerate('കഖഗഘങചഛജഝഞടഠഡഢണതഥദധനപഫബഭമയരലവശഷസഹ')})
GR = {c: 0x11300 + ord(c) - 0xD00 for c in BR}
GR['എ'], GR['ഒ'] = 0x1130F, 0x11313
short = lambda l: re.split(r'[ ,]', l['rom'].replace('cuts the vowel / tiny ŭ', 'ŭ'))[0]
SH = {}
for l in L: SH.setdefault(l['ch'], short(l))
def breakdown(w):
    out = []
    for u in units(w):
        if u in SH: out.append([u, SH[u]]); continue
        parts, tail = u.split('്'), []
        while len(parts) > 1 and parts[-1] in HANG and '്'.join(parts) not in SH: tail.insert(0, HANG[parts.pop()])
        head = '്'.join(parts)
        out += [[head, SH[head]]] if head in SH else [[p + ('്' if i < len(parts)-1 else ''), SH[p]] for i, p in enumerate(parts)]
        out += [[t, SH[t]] for t in tail]
    return out
order = [w for l in WORDS.values() for w, _, _ in l]
AID = {w: f'w{i:03d}' for i, w in enumerate(order)}
def payload():
    ls = []
    for l in L:
        d = dict(l)
        if l['kind'] == 'j' and l['ch'][0] == '്': d['hang'] = 1
        if l['ch'] in BR and l['ch'] not in 'ളഴറ': d['brahmi'], d['grantha'] = chr(BR[l['ch']]), chr(GR[l['ch']])
        if l['ch'] in 'ളഴറ': d['vatt'] = 1
        ls.append(d)
    return dict(L=ls, S=json.loads((HERE/'strokes.json').read_text()),
        W={k: [dict(w=w, r=r, g=g, a=AID[w], u=breakdown(w)) for w, r, g in v] for k, v in WORDS.items()},
        LES=LESSONS, COV=COV, SRC=SOURCES,
        SEN=[dict(t=t, g=g, a=f's{i:02d}', l=level(t)) for i, (t, g) in enumerate(SENTENCES)])

def font_b64(path, text=None):
    f = TTFont(path)
    if text:
        o = subset.Options(); o.layout_features = ['*']; o.flavor = 'woff2'
        s = subset.Subsetter(o); s.populate(text=text); s.subset(f)
    f.flavor = 'woff2'; b = io.BytesIO(); f.save(b); return base64.b64encode(b.getvalue()).decode()
def fonts():
    fp = lambda n, s: FS / n / 'files' / f'{n}-{s}-400-normal.woff2'
    dev = ''.join(l['dev'] for l in L) + 'नक'
    F = [('ML Noto', fp('noto-sans-malayalam', 'malayalam'), None), ('ML Manjari', fp('manjari', 'malayalam'), None),
         ('BR', fp('noto-sans-brahmi', 'brahmi'), ''.join(map(chr, BR.values()))), ('GR', fp('noto-sans-grantha', 'grantha'), ''.join(map(chr, GR.values()))),
         ('DV', fp('noto-sans-devanagari', 'devanagari'), dev)]
    return F, ''.join(f'@font-face{{font-family:"{n}";font-display:block;src:url(data:font/woff2;base64,{font_b64(p, t)}) format("woff2")}}\n' for n, p, t in F)
if __name__ == '__main__':
    html = (HERE/'template.html').read_text()
    data = json.dumps(payload(), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    html = html.replace('/*FONTS*/', fonts()[1]).replace('/*DATA*/', data)
    clips = {f.stem: base64.b64encode(f.read_bytes()).decode() for f in sorted((HERE.parent/'course'/'audio').glob('*.mp3'))}
    html = html.replace('/*CLIPS*/', json.dumps(clips))
    out = HERE.parent/'course'/'index.html'; out.write_text(html); print(out, len(html)//1024, 'KB')
