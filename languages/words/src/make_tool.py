"""Data for the web tool.  make_tool.py <audio root> <hermitdave content/2018> [lang ...]   writes ../tool/data and ../tool/audio"""
import json,re,sys,collections
import dedupe_sents
from pathlib import Path
H=Path(__file__).resolve().parent;D=H.parent/'data';T=H.parent/'tool'
AU=Path(sys.argv[1]);FQ=Path(sys.argv[2]);LG=sys.argv[3:] or ['de','ta','te','kn']
def lines(p,a):p.parent.mkdir(parents=True,exist_ok=True);p.write_text('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in a)+'\n]')
def body(d,p):
    d=dict(d);o='{\n';ks=[k for k in d if k not in('words','sents','letters')]
    o+=''.join(f'{json.dumps(k)}:{json.dumps(d[k],ensure_ascii=False)},\n' for k in ks)
    for k in('letters','sents','words'):
        if k in d:o+=f'{json.dumps(k)}:[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in d[k])+'\n],\n'
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(o.rstrip(',\n')+'\n}');json.load(open(p));return p.stat().st_size
def pack(l,names,size=3_600_000):
    """clips back to back in a few larger files; the most common words come first"""
    out=T/'audio'/l;out.mkdir(parents=True,exist_ok=True)
    for f in out.glob('*'):f.unlink()
    packs=[];idx={};b=bytearray();miss=[]
    def flush():
        nonlocal b
        if b:n=f'p{len(packs):02d}.mp3';(out/n).write_bytes(b);packs.append(n);b=bytearray()
    for n in names:
        f=AU/l/f'{n}.mp3'
        if not f.exists():miss.append(n);continue
        x=f.read_bytes()
        if len(b)+len(x)>size:flush()
        idx[n]=[len(packs),len(b),len(x)];b+=x
    flush();(out/'index.json').write_text(json.dumps({'packs':packs,'clips':idx},separators=(',',':')));return len(packs),len(idx),miss
def uniq(a):return list(dict.fromkeys(x for x in a if x))
CRED={'de':'Word ranking from FrequencyWords (OpenSubtitles 2018, CC BY-SA 4.0). Noun and verb forms from german-nouns (CC BY-SA 4.0) and german-verbs-dict (Apache 2.0). English relatives from CogNet (CC BY-NC-SA 4.0) and IE-CoR (CC BY 4.0). Sentences written with AI help. Computer voices: Piper (Thorsten, Kerstin, Ramona, Karlsson, Eva K).'}
for l in LG:
    d=json.load(open(D/f'{l}.json'));dedupe_sents.dedupe(d);W=d['words'];S=d['sents'];d['credit']=d.get('credit') or CRED.get(l,'')
    if l=='de':
        import de_match
        F={f:min(s,key=lambda i:(de_match.key(W[i]['w'])!=f,i)) for f,s in de_match.IDX.items() if ' ' not in f}
        for i,w in enumerate(W):
            k=w['w'].split(' ')[-1] if w['p']=='noun' else w['w'];F.setdefault(k,i)
        tot=0;c=collections.Counter()
        for ln in open(FQ/'de/de_50k.txt'):
            w,n=ln.rsplit(' ',1);n=int(n);tot+=n;i=F.get(w,F.get(w[:1].upper()+w[1:],-1))
            if i>=0:c[i]+=n
        json.dump(F,open(T/'data/de_forms.json','w'),ensure_ascii=False,separators=(',',':'))
    else:
        from make_dr import build,read,sentences;WW,_,M=build(l);sentences(l,M,WW);ends=set(sentences.ends);d['ends']=sorted(ends)
        import cover_counts;cnt=cover_counts.counts(l);tot=sum(cnt.values());c=collections.Counter()
        for w,n in cnt.items():
            i=read(M,ends,w)
            if i>=0:c[i]+=n
        for w in W:w.pop('rd',None);w.pop('st',None)
        json.dump({k:v for k,v in M.items() if v>=0},open(T/f'data/{l}_forms.json','w'),ensure_ascii=False,separators=(',',':'))
    for i,w in enumerate(W):w['c']=round(c[i]/tot,6)
    d['cov']=round(sum(c.values())/tot,4);d['covn']={'kn':'a set of Kannada news and travel-guide sentences'}.get(l,'film and series subtitles')
    n=[];
    for w in W:
        n+=[w['a'],w.get('spa'),w.get('fa')]+[S[i]['a'] for i in w['s']]
    n+=[s['a'] for s in S]+[x.get('a') for x in d.get('letters',[])];n=uniq(n)
    if l=='de':
        P=json.load(open(T/'data/de_pairs.json'));V=P['voices'];n+=uniq(f'{x[0]}-{v}' for s in P['sets'] for pr in s['pairs'] for x in pr for v in V)
    sz=body(d,T/f'data/{l}.json');k=pack(l,n);print(l,'covers',d['cov'],'json',sz//1000,'KB; packs',k[0],'clips',k[1],'missing',len(k[2]),k[2][:5],flush=True)
