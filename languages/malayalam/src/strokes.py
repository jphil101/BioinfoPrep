"""Turn the Nupuram MetaPost pen paths (rendered to SVG centrelines) into compact, tightly cropped stroke data.
Usage: python strokes.py <dir with one SVG per glyph> strokes.json"""
import re, sys, json
from pathlib import Path
from data import L

def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3*a + 3*u*u*t*b + 3*u*t*t*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3))

def load(svg):
    out, pts = [], []
    for d in re.findall(r'<path d="([^"]+)"', svg):
        n = [float(x) for x in re.findall(r'-?\d+\.?\d*', d)]
        cmds = re.findall(r'([MCLZ])([^MCLZ]*)', d)
        cur, segs = None, []
        for c, a in cmds:
            v = [float(x) for x in re.findall(r'-?\d+\.?\d*', a)]
            if c == 'M': cur = (v[0], v[1]); segs.append(('M', [cur])); pts.append(cur)
            elif c == 'L':
                for i in range(0, len(v), 2): cur = (v[i], v[i+1]); segs.append(('L', [cur])); pts.append(cur)
            elif c == 'C':
                for i in range(0, len(v), 6):
                    p1, p2, p3 = (v[i], v[i+1]), (v[i+2], v[i+3]), (v[i+4], v[i+5])
                    pts += [bez(cur, p1, p2, p3, k/12) for k in range(13)]
                    segs.append(('C', [p1, p2, p3])); cur = p3
        out.append(segs)
    return out, pts

# The font lists a few parts in design order, not left-to-right writing order. Put those right.
REORDER = {'ഐ': [3, 0, 1, 2], 'ങ്ക': [1, 0], 'ഃ': [1, 0]}

def compact(svg, order=None):
    strokes, pts = load(svg)
    if order: strokes = [strokes[i] for i in order]
    x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
    x1, y1 = max(p[0] for p in pts), max(p[1] for p in pts)
    f = lambda p: f'{round((p[0]-x0)/4)} {round((p[1]-y0)/4)}'
    return dict(w=round((x1-x0)/4), h=round((y1-y0)/4),
                s=[''.join(c + ' '.join(f(p) for p in ps) for c, ps in s) for s in strokes])

if __name__ == '__main__':
    src, res = Path(sys.argv[1]), {}
    for l in L:
        f = src / f"{l['ch']}.svg"
        if f.exists(): res[l['ch']] = compact(f.read_text(), REORDER.get(l['ch']))
        else: print('no strokes for', l['ch'])
    Path(sys.argv[2]).write_text(json.dumps(res, ensure_ascii=False, separators=(',', ':')))
    print(len(res), 'glyphs', Path(sys.argv[2]).stat().st_size, 'bytes')
