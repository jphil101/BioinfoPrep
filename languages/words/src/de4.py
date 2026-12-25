import json,re,glob,collections
S='/tmp/claude-0/s/540974363290/scratchpad/';C={l:n for l,n,f in json.load(open(S+'work/de_lem.json'))}
raw=collections.Counter()
for l in open('/home/user/hermitdave/frequencywords/content/2018/de/de_50k.txt'):
    w,n=l.split();raw[w]=int(n)
rows=[];pos=None
for f in sorted(glob.glob('/home/user/BioinfoPrep/languages/words/src/lex/de?.txt')):
    for l in open(f):
        l=l.strip()
        if l[:1]=='#':pos=l[1:]
        elif '=' in l:
            w,g=l.split('=',1);k=re.sub(r' \(.*\)','',w);k=re.sub(r'^(der|die|das|sich) ','',k).lower().rstrip('!')
            n=max(C.get(k,0),raw.get(k,0)) if ' ' not in k else min(raw.get(x,0) for x in k.split())*0.5
            rows.append((w,g,pos,n))
rows.sort(key=lambda r:-r[3]);print(len(rows));print('zero',[r[0] for r in rows if r[3]==0]);print('cut',[r[0] for r in rows[2000:]])
