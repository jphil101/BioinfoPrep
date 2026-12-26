"""Which concepts still lack a sentence?  cover.py [from] [to]   prints gloss|ta|te|kn rows (ASCII) with * on the languages still uncovered"""
import sys,re,glob,collections
from make_dr import build,rows,oldhead,CONV,find,COL,sentences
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
        W,_,M=B[l];S,_,hit=sentences(l,M,W);tot=0
        for s in S:
            for a,b,k in s['k']:
                tot+=1
                if k<0:unk[l][s['t'][a:b]]+=1
        cov[l]=hit;print(l,len(SS),'sentences; covered',len(hit),'of',len(W),'| first 500:',sum(i in hit for i in range(500)),'| first 1000:',sum(i in hit for i in range(1000)),'| words unmatched',sum(unk[l].values()),'/',tot)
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
            if i not in cov[l]:need+={'ta':'a','te':'e','kn':'n'}[l]
        if len(r)>=2 and need:
            k=tuple(p[1:])
            if k in seen:continue
            seen.add(k);R.append((sum(r)/len(r)+(150 if len(need)==1 else 0),need,p))
    R.sort(key=lambda t:t[0]);a,b=int(sys.argv[1]),int(sys.argv[2]);print('open rows',len(R))
    for _,need,p in R[a:b]:
        x=p[1].split('~');ta=x[0].split('.')[0]+('~'+x[1] if len(x)>1 else '');te=p[2].split(',')[0];kn=p[3].split(',')[0]
        print('|'.join([p[0].split(' (')[0].split(',')[0],ta if 'a' in need else '',te if 'e' in need else '',kn if 'n' in need else '']),end=' ; ')
