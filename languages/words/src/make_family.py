"""tool/data/family.json: one row per meaning with Tamil, Telugu, Kannada and Malayalam; words that share an entry of the Dravidian Etymological Dictionary are marked."""
import json,re
from pathlib import Path
from make_dr import rows,oldhead,split,CONV,rom,HK,COL,DROP,LISTS
D=Path(__file__).resolve().parent.parent
from malml import modern,FIX
from dr_hookfix import HOOK,MLW,MLW_HEAD
import unicodedata
rank={}
for l in COL:
    for i,e in enumerate(LISTS[l]):rank.setdefault((l,e['w']),i)
R=[];seen=set()
for pos,p in rows():
    r=[p[0]];ds={};ml=None;ranks=[]
    for l in('ta','te','kn'):
        x=p[1+COL[l]]
        if x=='-':r.append(None);continue
        c,sp=split(l,x);w=CONV[l](c);k=oldhead(l,x);r.append([w,rom(c,l,l=='ta')[0]]+([CONV[l](sp)] if sp and CONV[l](sp)!=w else []));h=HK[l].get(k+'|'+p[0]) or {}
        if 'dedr' in h:ds[l]=h['dedr']
        if 'ml' in h and (h['ml'][0] not in DROP or h['ml'][0]=='ammāyi') and (not ml or l=='ta'):
            f=unicodedata.normalize('NFC',FIX.get(h['ml'][0],h['ml'][0]));hk=f+'|'+h['ml'][1][5:]
            if hk not in HOOK:ml=[modern(f,pos=='verb'),f+', '+h['ml'][1]]
            elif HOOK[hk]:f2,scr,nt=(HOOK[hk]+('',))[:3];ml=[scr,f2+', '+h['ml'][1]+(f', but there it means {nt}' if nt else '')]
        elif 'mlw' in h and not ml:
            m=MLW.get(*(lambda x:(x,x))(re.sub('([ലനരളണ])്\u200d',lambda m:dict(zip('ലനരളണ','ൽൻർൾൺ'))[m[1]],h['mlw'])))
            m=MLW_HEAD[(l,w)] if (l,w) in MLW_HEAD else m
            if m:ml=[m,'IndoWordNet'] if isinstance(m,str) else [m[0],'IndoWordNet, but there it means '+m[1]]
        ranks.append(rank.get((l,w),2500))
    if sum(x is not None for x in r[1:])<2:continue
    k=tuple(json.dumps(x) for x in r[1:])
    if k in seen:continue
    seen.add(k)
    v=list(ds.values());same=[l for l,d in ds.items() if v.count(d)>1]
    r+=[ml,''.join(l+' ' for l in same).strip()];R.append((sum(ranks)/len(ranks),r))
R.sort(key=lambda t:t[0]);R=[r for _,r in R if _<2400]
if __name__=='__main__':
    (D/'tool/data/family.json').write_text('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in R)+'\n]')
    print(len(R),'rows; with Malayalam',sum(bool(r[4]) for r in R),'; shared root in 2+',sum(bool(r[5]) for r in R),'in 3',sum(len(r[5].split())==3 for r in R))
    for r in R:
        if len(r[5].split())==3 and r[4]:print(r[0],'|',r[1][1],'|',r[2][1],'|',r[3][1],'|',*r[4],end='  ;; ')
