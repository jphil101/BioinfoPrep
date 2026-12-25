import sys,collections;S='/tmp/claude-0/s/540974363290/scratchpad/';sys.path.insert(0,S+'de_lib')
import simplemma
from german_nouns.lookup import Nouns
N=Nouns();c=collections.Counter();forms=collections.defaultdict(collections.Counter);T=0
for i,ln in enumerate(open('/home/user/hermitdave/frequencywords/content/2018/de/de_50k.txt')):
    w,n=ln.split();n=int(n);T+=n
    if i>=30000:continue
    if not w.isalpha():continue
    noun=N[w.capitalize()] or []
    a=simplemma.lemmatize(w,lang='de');b=simplemma.lemmatize(w.capitalize(),lang='de')
    lem=a if a!=w or not noun else (noun[0].get('lemma') or b)
    c[lem.lower()]+=n;forms[lem.lower()][w]+=n
import json;json.dump([[l,n,forms[l].most_common(6)] for l,n in c.most_common(6000)],open(S+'work/de_lem.json','w'),ensure_ascii=False)
print(T,len(c));L=[l for l,_ in c.most_common(3000)];print(' '.join(L))
