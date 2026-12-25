"""Which concepts still lack a sentence?  cover.py [from] [to]   prints gloss|ta|te|kn rows (ASCII) with * on the languages still uncovered"""
import sys,re,glob,collections
from make_dr import build,rows,oldhead,CONV,find,COL
RX={'ta':'[\u0b80-\u0bff]+','te':'[\u0c00-\u0c7f]+','kn':'[\u0c80-\u0cff]+'}
def sents():
    out=[]
    for f in sorted(glob.glob('sent/dr*.txt')):
        for l in open(f):
            l=l.strip()
            if not l or l[0]=='#':continue
            p=l.split('|')
            if len(p)!=4:print('BAD',f,l);continue
            out.append(p)
    return out
def tamsp(x):
    a=x.split('~');return a[0],(a[1] if len(a)>1 else a[0])
if __name__=='__main__':
    SS=sents();B={l:build(l) for l in('ta','te','kn')};cov={};unk=collections.defaultdict(collections.Counter)
    for l in B:
        W,_,M=B[l];c=set();tot=0
        for p in SS:
            for t in(tamsp(p[1]) if l=='ta' else [p[1+COL[l]]]):
                s=CONV[l](t)
                for i,w in enumerate(W):
                    pass
                T=re.findall(RX[l],s)
                for j in range(len(T)):
                    for n in(3,2):
                        q=' '.join(T[j:j+n]);
                        if len(T)-j>=n and (k:=(M.get(q,-1) if q in M else find(M,q) if any(q.startswith(m) for m in()) else -1))>=0:c.add(k)
                    k=find(M,T[j]);tot+=1
                    if k>=0:c.add(k)
                    else:unk[l][T[j]]+=1
        cov[l]=c;print(l,len(SS),'sentences; covered',len(c),'of',len(W),'| first 500:',sum(i in c for i in range(500)),'| tokens unmatched',sum(unk[l].values()),'/',tot)
    if len(sys.argv)<3:
        for l in unk:print(l,' '.join(f'{w}{n if n>1 else ""}' for w,n in unk[l].most_common(60)))
        sys.exit()
    IX={l:{} for l in B}
    for l in B:
        from make_dr import split
        for i,w in enumerate(B[l][0]):IX[l].setdefault(w['w'],i)
    R=[];seen=set()
    for pos,p in rows():
        r=[];need=''
        for l in('ta','te','kn'):
            x=p[1+COL[l]]
            if x=='-':continue
            i=IX[l].get(CONV[l](split(l,x)[0]))
            if i is None:continue
            r.append(i)
            if i not in cov[l]:need+=l[1]
        if len(r)>=2 and need:
            k=tuple(p[1:])
            if k in seen:continue
            seen.add(k);R.append((sum(r)/len(r)+(300 if len(need)==1 else 0),need,p))
    R.sort(key=lambda t:t[0]);a,b=int(sys.argv[1]),int(sys.argv[2]);print('open rows',len(R))
    sh=lambda x:re.sub(r'\.n$','',x)
    for _,need,p in R[a:b]:
        te=p[2].split(',');print(p[0].split(',')[0].replace('to ','to '),p[1].split('.')[0] if '.' in p[1] else p[1],te[0] if len(te)<3 else te[0]+','+te[1],p[3].split(',')[0],'' if len(need)==3 else '*'+need,sep='|')
