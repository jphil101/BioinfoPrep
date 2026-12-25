"""Checks: every word is readable with the letters taught so far, exists in the corpus, and anchors resolve."""
import re, json, sys, collections
from data import *
unit = re.compile(r'[ക-ഹ](?:്[ക-ഹ])*|[അ-ഔ]|[ാ-്ൗംഃൺ-ൿ]')
known = {}
for l in L: known.setdefault(l['ch'], l['lesson'])
HANG = {'യ':'്യ','ര':'്ര','വ':'്വ','ല':'്ല'}
def need(u):
    """Lesson at which unit u is readable (None if never taught)."""
    if u in known: return known[u]
    if '്' in u:
        head, last = u.rsplit('്', 1)
        h = need(head)
        if last in HANG and h: return max(h, known[HANG[last]])
        parts = u.split('്')
        if all(p in known for p in parts): return max([12]+[known[p] for p in parts])
    return None
def units(w): return unit.findall(w)
def level(text): return max(need(u) or 99 for w in re.findall(r'[\u0d00-\u0d7f]+', text) for u in units(w))
if __name__ == '__main__':
    bad = 0
    freq = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
    U = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
    seen = set()
    for les, ws in WORDS.items():
        for w, r, g in ws:
            if ''.join(units(w)) != w: print('UNPARSED', w); bad += 1
            lv = level(w)
            if lv > les: print(f'TOO EARLY L{les} {w} needs L{lv}', [(u, need(u)) for u in units(w)]); bad += 1
            if w in seen: print('DUP', w); bad += 1
            seen.add(w)
            if freq and w not in freq: print('not in corpus sample:', w)
    for l in L:
        w = l['word']
        if w not in seen: print('ANCHOR not a word:', l['ch'], w); bad += 1
        if l['kind'] != 'j' and l['ch'] not in w: print('ANCHOR lacks letter', l['ch'], w); bad += 1
        if l['kind'] == 'j' and l['ch'] not in w: print('ANCHOR lacks cluster', l['ch'], w); bad += 1
        for c in l['conf']:
            if c not in known: print('CONF unknown', l['ch'], c); bad += 1
        for k in re.findall(r'\[(\w+)\]', l['origin']):
            if k not in SOURCES: print('SRC', k); bad += 1
    if U:
        tot = sum(U.values()); acc = 0
        for n in range(1, 13):
            print(n, LESSONS[n][0], f"{100*sum(c for u, c in U.items() if (need(u) or 99) <= n)/tot:.1f}%")
        asp = sum(c for u, c in U.items() if any(x in u for x in 'ഖഘഛഝഠഢഥധഫഭ'))
        print('aspirates share', round(100*asp/tot, 2))
        print('not taught', sorted(((c, u) for u, c in U.items() if need(u) is None), reverse=True)[:12])
    for s, g in SENTENCES: print(level(s), s)
    print(len(L), 'letters', len(seen), 'words', 'BAD', bad)
