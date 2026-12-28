import json,re,sys,glob,collections;S='/tmp/claude-0/s/540974363290/scratchpad/';sys.path.insert(0,S+'de_lib')
import simplemma;from german_nouns.lookup import Nouns
N=Nouns();V=json.load(open(S+'work/de_verbs.json'));LST=json.load(open(__import__('pathlib').Path(__file__).resolve().parent.parent/'data/de_list.json'))
def flat(x):
    if isinstance(x,str):yield x
    elif isinstance(x,list):yield from (y for y in [' '.join(x)] ) if x and all(isinstance(i,str) for i in x) and len(x)==2 else x
    elif isinstance(x,dict):
        for v in x.values():yield from flat(v)
def key(w):return re.sub(r'^(der|die|das|sich) ','',re.sub(r' \(.*\)','',w)).rstrip('!')
def forms(w,p):
    k=key(w);F={k}
    if p=='verb':
        d=V.get(k,{})
        for t in('PRÄ','PRT','KJ2','IMP'):
            F.update(flat(d.get(t,{})))
        F.update(d.get('PA2',[]))
        for f in list(F):
            a=f.split(' ')
            if a[0].endswith('e') and len(a[0])>3:F.add(' '.join([a[0][:-1]]+a[1:]))
        X={'übernehmen':'übernimmt','vorhaben':'hast vor','zugeben':'gib zu','festhalten':'halt fest','stattfinden':'findet statt','loswerden':'werde los','mitkommen':'kommst mit','wehtun':'wehgetan'}
        if k in X:F.add(X[k])
        if k=='geboren werden':F.add('geboren')
        if k=='vergleichen':F.add('vergleich')
        m=re.match(r'(ab|an|auf|aus|bei|ein|fest|herum|herein|hin|her|los|mit|nach|statt|vor|weg|weiter|zu|zurück|zusammen|um|rein|raus|kennen|fern|teil|runter|durch|herunter|heraus|unter|über)(.+en|.+n)$',k)
        if m and d.get('hasPrefix'):F.add(m[1]+'zu'+m[2])
    elif p in('noun','number') and w[:4] in('der ','die ','das '):
        for e in N[k] or []:
            for x,y in e.get('flexion',{}).items():F.add(y)
    else:
        if p in('adjective','pronoun','article','number') or w=='andere':
            b=k[:-1] if k.endswith('e') else k
            F.update(b+x for x in('e','er','en','es','em','ere','eren','erer','eres','sten','ste','ster','stes'))
            if k in('grün','positiv'):F.update([k.capitalize(),k.capitalize()+'e'])
            if k=='hoch':F.update(['hohe','hohen','hoher','hohes','höher','höchsten'])
            if k in('dunkel','teuer','sauer'):F.update([k[:-2]+k[-1]+x for x in('e','er','en','es','em')])
    F|={f.replace('ß','ss') for f in F if p=='verb' and 'ß' in f}
    if k in('jeder','dieser','jener','welcher','mancher','jede','welche','diese','manche','solche','solcher'):F|={re.sub('er?$','',k)+x for x in('e','er','es','en','em')}
    if k=='möchten':F|={'möchte','möchtest','möchtet','möchten'}
    return {x for x in F if x}
FM=[forms(w,p) for w,g,p in LST]
PAIR=collections.defaultdict(set)   # token position -> ids matched as a two-word unit (filled by match)
LOOSE=collections.defaultdict(set)  # separable verb whose particle is not at the clause end: counts only if the translation agrees
def toks(s):return re.findall(r"[A-Za-zÄÖÜäöüß]+(?:-[A-Za-zÄÖÜäöüß]+)*",s)
IDX=collections.defaultdict(set)
for i,F in enumerate(FM):
    for f in F:IDX[f].add(i)
def match(s):
    """returns {token position: [list ids]} for a sentence"""
    T=toks(s);out=collections.defaultdict(set);PAIR.clear();LOOSE.clear()
    pos,cur=[],0
    for t in T:i=s.index(t,cur);pos.append(i);cur=i+len(t)
    start=[j==0 or s[:pos[j]].rstrip()[-1:] in '.!?:"„“»–—-' for j in range(len(T))]
    for j,t in enumerate(T):
        for c in {t,t[0].lower()+t[1:]} if j==0 or True else {t}:
            for i in IDX.get(c,()):
                w,g,p=LST[i];noun=p=='noun'
                if noun and not t[0].isupper():continue
                if not noun and t[0].isupper() and j>0 and p in('verb','adjective') and t not in FM[i]:continue
                if key(w)[0].isupper() and not t[0].isupper():continue
                if not noun and t[0].isupper() and not start[j] and key(w)[0].islower() and t not in FM[i]:continue
                out[j].add(i)
    low=[t.lower() for t in T]
    for f,ids in IDX.items():
        if ' ' in f:
            a,b=f.split(' ',1)[0],f.split(' ')[-1]
            fw=f.lower().split()
            for i in ids:
                if LST[i][2]=='verb' and len(fw)==2:
                    if fw[0] in low and fw[1] in low[low.index(fw[0])+1:]:
                        x,y=low.index(fw[0]),len(low)-1-low[::-1].index(fw[1])
                        rest=s[pos[y]+len(T[y]):].lstrip()
                        out[x].add(i);out[y].add(i)
                        if rest[:1] in ('','.',',','!','?',';','–') or (y+1<len(low) and low[y+1] in ('und','aber','oder','weil','dass','wenn','als','denn')):PAIR[x].add(i);PAIR[y].add(i)
                        else:LOOSE[x].add(i);LOOSE[y].add(i)
                elif ' '+' '.join(fw)+' ' in ' '+' '.join(low)+' ':
                    k=(' '+' '.join(low)+' ').split(' '+' '.join(fw)+' ')[0].count(' ');[(out[k+q].add(i),PAIR[k+q].add(i)) for q in range(len(fw))]
    return T,out
def load():return [l.rstrip('\n').split('|') for f in sorted(glob.glob('/home/user/BioinfoPrep/languages/words/src/sent/de?.txt')) for l in open(f) if '|' in l]
if __name__=='__main__':
    cov=collections.Counter()
    for l in load():
        assert len(l)==2,l
        T,o=match(l[0])
        for i in set().union(*o.values()) if o else ():cov[i]+=1
    un=[LST[i] for i in range(len(LST)) if not cov[i]];print(len(load()),'sentences; uncovered',len(un))
    for p in dict.fromkeys(x[2] for x in un):print('##',p,', '.join(x[0] for x in un if x[2]==p))
