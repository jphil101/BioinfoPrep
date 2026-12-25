"""German: joins the word list, plurals, verb forms, cognates and sentences into data/de.json (read by the deck and the web tool)."""
import json,sys,collections,html
from pathlib import Path
HERE=Path(__file__).resolve().parent;D=HERE.parent/'data';sys.path.insert(0,str(HERE))
from de_match import LST,match,key
S=Path(sys.argv[1])  # folder with de_full2.json and de_sents.json
F=json.load(open(S/'de_full2.json'));SS=json.load(open(S/'de_sents.json'))
sents=[];by=collections.defaultdict(list)
for si,(de,en,a) in enumerate(SS):
    T,o=match(de);ids=sorted(set().union(*o.values())) if o else []
    # best meaning per token: rarest matching entry unless exact form
    pos,cur=[],0
    for t in T:
        i=de.index(t,cur);pos.append((i,i+len(t)));cur=i+len(t)
    tk=[]
    for j,(x,y) in enumerate(pos):
        c=sorted(o.get(j,()),key=lambda i:(key(LST[i][0])!=T[j] and key(LST[i][0]).lower()!=T[j].lower(),i))
        tk.append([x,y,c[0] if c else -1])
    lv=max(ids) if ids else 0
    sents.append({'t':de,'en':en,'a':a,'k':tk,'lv':lv})
    for i in ids:by[i].append((len(T)>9,lv,abs(len(T)-6),si))
NOPL={'die '+x for x in open(Path(__file__).resolve().parent/'de_noplural.txt').read().split()}  # plurals nobody says
words=[]
for i,(w,g,p) in enumerate(LST):
    d=F[w+'|'+p];r=[s[3] for s in sorted(by[i])[:2]]
    e={'w':w,'g':g,'p':p,'a':d['a'],'s':r}
    if d.get('pl') in NOPL:d={k:v for k,v in d.items() if k not in('pl','fa')}
    if 'pl' in d:e['pl']=d['pl']
    if 'v' in d:e['v']=d['v']
    if 'fa' in d:e['fa']=d['fa']
    if 'cog' in d and d['cog'][0].lower()!=key(w).lower():e['h']=[['en',d['cog'][0],d['cog'][1]]]
    words.append(e)
json.dump({'lang':'de','name':'German','words':words,'sents':sents},open(D/'de.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(words),len(sents),sum(1 for w in words if not w['s']),collections.Counter(len(w['s']) for w in words),'with cognate',sum('h' in w for w in words))
import random;random.seed(4)
for s in random.sample(sents,14):print(s['t'],'|',' '.join(s['t'][a:b]+'='+(words[i]['w'] if i>=0 else '?') for a,b,i in s['k']))
