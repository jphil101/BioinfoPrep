"""Drop repeated sentences from a lab data file, the way build_decks.py does.

Some sentences were written for two different words. The decks keep one copy of each
sentence text: the first in order of level (lv), then position. This does the same for
the lab and points every word at the copy that is kept.

    dedupe_sents.py tool/data/ta.json ...     rewrites the files in place
make_tool.py calls dedupe() before it writes each file."""
import json, sys
from pathlib import Path

def dedupe(d):
    S = d['sents']
    keep = {}
    for i in sorted(range(len(S)), key=lambda i: (S[i]['lv'], i)):
        keep.setdefault(S[i]['t'], i)
    if len(keep) == len(S):
        return 0
    old = sorted(keep.values())
    new = {o: n for n, o in enumerate(old)}
    where = {i: new[keep[s['t']]] for i, s in enumerate(S)}
    d['sents'] = [S[o] for o in old]
    for w in d['words']:
        w['s'] = list(dict.fromkeys(where[i] for i in w['s']))
    return len(S) - len(old)

def write(d, p):
    """The layout make_tool.py uses: one sentence, word or letter per line."""
    o = '{\n' + ''.join(f'{json.dumps(k)}:{json.dumps(v, ensure_ascii=False)},\n' for k, v in d.items() if k not in ('words', 'sents', 'letters'))
    for k in ('letters', 'sents', 'words'):
        if k in d:
            o += f'{json.dumps(k)}:[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in d[k]) + '\n],\n'
    Path(p).write_text(o.rstrip(',\n') + '\n}')
    json.load(open(p))

if __name__ == '__main__':
    for p in sys.argv[1:]:
        d = json.load(open(p))
        n = dedupe(d)
        if n:
            write(d, p)
        print(p, 'removed', n, 'repeated sentences; now', len(d['sents']))
