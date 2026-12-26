"""word forms in my sentences that real text does not support -> review list.   attest.py <scratch> <freq dir> <lang> [wr|sp]
A form counts as supported if it occurs in the corpora, or if a corpus form shares all but its last two letters."""
import sys,re,glob,collections,bisect
from make_dr import build,sentences,RX,rom
S,F,l=sys.argv[1:4];C=collections.Counter();rx=re.compile(RX[l])
def add(f):C.update(rx.findall(re.sub(r'\\u([0-9a-f]{4})',lambda m:chr(int(m[1],16)),open(f,encoding='utf-8',errors='ignore').read()).replace('\u200c','').replace('\u200d','')))
for f in glob.glob(f'{F}/{l}/{l}_full.txt')+glob.glob(f'{S}/sent_dl/massive/1.1/data/{l}-IN.jsonl')+glob.glob(f'{S}/sent_dl/wmt-{l}.jsonl')+glob.glob(f'{S}/fl/{l}_in/*.tsv')+glob.glob(f'{S}/sp/iwn/**/*{dict(ta="tamil",te="telugu",kn="kannada")[l]}*',recursive=True):
    try:add(f)
    except IsADirectoryError:pass
W,_,M=build(l);SS,_,_=sentences(l,M,W);L=sorted(C);HD={w['w'] for w in W}|{x for w in W for x in w['w'].split()}|{w.get('sp') for w in W}
V='\u0bcd\u0c4d\u0ccd'
def units(w):return re.findall('.[\u0b82\u0bbe-\u0bcd\u0c3e-\u0c56\u0cbe-\u0cd6\u0c02\u0c82]*',w)
def ok(w):
    if w in C or w in HD:return True
    u=units(w)
    for cut in range(1,len(u)-1 if len(u)>2 else 0):
        p=''.join(u[:-cut])
        if len(u)-cut<2 and cut>1:break
        if cut>5:break
        i=bisect.bisect_left(L,p)
        if (i<len(L) and L[i].startswith(p)) or p in HD:return cut<=2
    return False
key=(lambda s:s.get('wr',s['t'])) if len(sys.argv)<5 or sys.argv[4]=='wr' else (lambda s:s['t'])
U=collections.OrderedDict()
for s in SS:
    for w in rx.findall(key(s)):
        if not ok(w):U.setdefault(w,s['en'])
print(l,'corpus forms',len(C),'; not supported',len(U))
print(' '.join(f'{w}' for w in sorted(U)))
