"""German: joins the word list, plurals, verb forms, cognates and sentences into data/de.json (read by the deck and the web tool)."""
import json,sys,collections,html
from pathlib import Path
HERE=Path(__file__).resolve().parent;D=HERE.parent/'data';sys.path.insert(0,str(HERE))
from de_match import LST,match,key,PAIR,LOOSE
import re
STOP={'a','an','the','to','of','and','or','is','it','something','someone','one'}
def words_of(t):return [w for w in re.findall(r"[a-z]+",t.lower())]
def gloss_words(g):return {w for w in words_of(re.sub(r'\([^)]*\)','',g)) if w not in STOP}
def hit(G,E):return any(a==b or (len(a)>=3 and len(b)>=3 and (a.startswith(b) or b.startswith(a))) for a in G for b in E)
HAB={'hat','habe','hast','haben','habt','hatte','hatten','hattest'};SEI={'ist','bin','bist','sind','seid','war','waren','warst'}
def part(i,t,T):
    """0: a verb whose participle is t and whose own auxiliary is in the sentence; 2: such a verb without it; 1: anything else"""
    w,g,p=LST[i];v=F.get(w+'|'+p,{}).get('v')
    if p!='verb' or not v or v[2].split()[-1]!=t:return 1
    aux=HAB if v[2].split()[0]=='hat' else SEI
    return 0 if aux&{x.lower() for x in T} else 1 if v[0]==t else 2   # vermisst is also present tense: no clue without the auxiliary
def choose(j,T,cand,en,start,bang=False):
    """one meaning per word: two-word units first, then the candidate whose English gloss is in the translation, then spelling"""
    E=set(words_of(en));t=T[j]
    def rank(i):
        k=key(LST[i][0])
        h=hit(gloss_words(LST[i][1]),E)
        pair=i in PAIR.get(j,()) or (i in LOOSE.get(j,()) and h)
        return (not pair, part(i,t,T), not h, k!=t and not (start and k.lower()==t.lower()), k.lower()!=t.lower(), not ((LST[i][0].endswith('!') or LST[i][2]=='interjection')==bang), i)
    if t.lower().startswith('möcht'):cand=[i for i in cand if LST[i][0]=='möchten'] or cand   # möchte is its own entry, not mögen
    c=sorted(cand,key=rank)
    if len(c)>1 and len({rank(i)[:3] for i in c})==1:   # translation does not separate them: fall back to spelling only
        c=sorted(cand,key=lambda i:rank(i)[:2]+rank(i)[3:])
    return c[0]
S=Path(sys.argv[1])  # folder with de_full2.json and de_sents.json
F=json.load(open(S/'de_full2.json'));SS=json.load(open(S/'de_sents.json'))
sents=[];by=collections.defaultdict(list)
for si,(de,en,a) in enumerate(SS):
    T,o=match(de)
    pos,cur=[],0
    for t in T:
        i=de.index(t,cur);pos.append((i,i+len(t)));cur=i+len(t)
    tk=[]
    for j,(x,y) in enumerate(pos):
        st=j==0 or de[:x].rstrip()[-1:] in '.!?:"„“»'
        tk.append([x,y,choose(j,T,o[j],en,st,de[y:y+1]=='!') if o.get(j) else -1])
    ids=sorted({k for _,_,k in tk if k>=0})
    lv=max(ids) if ids else 0
    sents.append({'t':de,'en':en,'a':a,'k':tk,'lv':lv})
    for i in ids:by[i].append((len(T)>9,lv,abs(len(T)-6),si))
NOPL={'die '+x for x in open(Path(__file__).resolve().parent/'de_noplural.txt').read().split()}  # plurals nobody says
FIXV={'abbiegen|verb':(['biegt ab','bog ab','ist abgebogen'],'df-2f389ef3')}   # turning a corner takes sein
for k,(v,fa) in FIXV.items():F[k]={**F[k],'v':v,'fa':fa}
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
