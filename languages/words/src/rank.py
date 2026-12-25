import sys,math;sys.path.insert(0,'/tmp/claude-0/s/540974363290/scratchpad/work');from drload import *;import gaps
S='/tmp/claude-0/s/540974363290/scratchpad/';sys.path.insert(0,S+'wf')
from wordfreq import word_frequency as wf
LL=['ta','te','kn'];POSI={'ta':1,'te':2,'kn':3}
def corpus(L):
    c=collections.Counter()
    if L in('ta','te'):
        for l in open(f'/home/user/hermitdave/frequencywords/content/2018/{L}/{L}_full.txt'):
            a=l.split()
            if len(a)==2 and ord(a[0][0])>0xB00:c[a[0]]+=int(a[1])*(1e6/144000 if L=='ta' else 1e6/118000)
    if L=='ta':
        from wordfreq import get_frequency_dict
        for w,f in get_frequency_dict('ta').items():
            if ord(w[0])>0xB00:c[w]+=f*1e6*.7
    txt=[]
    for p in glob.glob(S+f'fl/{L}_in/*.tsv'):
        for l in open(p,encoding='utf-8'):txt.append(l.split('\t')[2])
    for p in glob.glob(f'/home/user/common-voice/cv/server/data/{L}/*.txt'):txt.append(open(p,encoding='utf-8').read())
    T=[w.replace('\u200c','').replace('\u200d','') for w in re.findall('[\u0b80-\u0cff\u200c\u200d]+',' '.join(txt))]
    k=(5e5 if L!='kn' else 1e6)/len(T)
    for w in T:c[w]+=k
    return c,len(T)
def forms(L,x,pos):
    conv={'ta':tamil,'te':telugu,'kn':kannada}[L];ex=set();st=set()
    if L=='ta':
        w=x.split('~')[0];r=w.split('.')
        if len(r)>1:
            ex.add(conv(r[0]));st|={conv(r[1]+'a')[:],conv(r[0]+'ki') if not(len(r)>2 and 's' in r[2]) else conv(r[0]+'kki')};st={s.rstrip('ாிீுூெேைொோௌ்') for s in st}
            if len(conv(r[0]))>=3:st.add(conv(r[0]).rstrip('்ு'))
        else:ex.add(conv(w));b=re.sub('(ம்|்|ு)$','',conv(w));st|={b} if len(b)>=3 else set()
    else:
        ys=[re.sub(r'\.n$','',y) for y in x.split(',') if y!='-']
        for y in ys:
            c=conv(y);ex.add(c)
            if L=='te' and y.endswith('Anu') and len(ys)==3:c=conv(y[:-3]+'a')
            b=re.sub('(ాను|ంది|ಿದೆ|ದೆ|ం|ు|ు|ು|్|ె|ి|ೆ|ಿ|ಿತು)$','',c)
            if len(b)>=3:st.add(b)
    return ex,st
if __name__=='__main__':
    R=list(rows());own={}
    for L in LL:
        C,n=corpus(L);E=collections.defaultdict(set);ST=collections.defaultdict(set)
        for i,(f,pos,p) in enumerate(R):
            x=p[POSI[L]]
            if x=='-':continue
            ex,st=forms(L,x,pos)
            for w in ex:E[w].add(i)
            for w in st:ST[w].add(i)
        F=collections.Counter()
        for w,k in C.items():
            if w in E:
                for i in E[w]:F[i]+=k
                continue
            for j in range(min(len(w),24),2,-1):
                if w[:j] in ST:
                    if len(w)-j<=9:
                        for i in ST[w[:j]]:F[i]+=k*.7
                    break
        # multiword heads
        for i,(f,pos,p) in enumerate(R):
            x=p[POSI[L]]
            if x!='-' and ' ' in head(L,x) and not F[i]:
                F[i]=min((C.get(t,0) for t in head(L,x).split()),default=0)*.15
        own[L]=F;print(L,'corpus',n,'unattested',sum(1 for i,(f,pos,p) in enumerate(R) if p[POSI[L]]!='-' and not F[i]))
    def en(g):
        g=re.sub(r'\([^)]*\)','',g.split(',')[0].lower()).strip();g=re.sub('^to ','',g);w=[x for x in re.findall("[a-z']+",g)]
        return min((wf(x,'en') for x in w),default=1e-7)*1e6*(1 if len(w)<2 else .5)
    lg=lambda v:math.log(v+1)
    out={}
    concept=[]
    for i,(f,pos,p) in enumerate(R):
        v=[lg(own[L][i]) for L in LL if p[POSI[L]]!='-'];concept.append((sum(v)/len(v)+lg(en(p[0])))/2)
    seenidli=None;adj=[]
    names=[p[0] for f,pos,p in R];a=names.index('idli');b=names.index('jasmine');h0=names.index('pocket')
    for i,(f,pos,p) in enumerate(R):
        z={'n1':1.9,'verbs':1.1,'func':.9,'n2':.7,'adj':.5,'x':.1,'n4':-.1,'own':.2}.get(f,0)
        if a<=i<=b:z=1.7
        elif h0<=i<a:z=.7
        if '(formal' in p[0]:z-=2.2
        if '(poetic' in p[0] or '(literary' in p[0]:z-=2
        adj.append(z)
    for L in LL:
        M={}
        for i,(f,pos,p) in enumerate(R):
            x=p[POSI[L]]
            if x=='-':continue
            k=(head(L,x),'verb' if pos=='verb' else 'x')
            s=.5*lg(own[L][i])+.5*concept[i]+adj[i]
            if k in M:
                M[k]['g'].append((concept[i],p[0]));M[k]['s']=max(M[k]['s'],s)
            else:M[k]={'x':x,'pos':pos,'g':[(concept[i],p[0])],'s':s,'a':own[L][i]>0}
        KEEP_F={'func'}
        keep={(head(L,p[POSI[L]]),'verb' if pos=='verb' else 'x') for f,pos,p in R if p[POSI[L]]!='-' and (f=='func' or re.search(r'day$|January|colour|^(red|blue|green|white|black|yellow|brown|rice|idli|dosa|onion|tomato|potato|spoon|curd|headache|fever|thirst|umbrella|rupee|tamil|Tamil|Telugu|Kannada|Malayalam|Hindi|English|hungry|thirsty|sour|spicy|salty|sweet|bitter|tasty|ripe|tired|neighbour|to be hungry|to be thirsty|to be careful|to lend|to borrow|elder brother.s wife|house rent|notebook|sandals|to rain|ticket|boring|lucky|earring|litre|handkerchief|to vomit)\b',p[0]))}
        A=sorted(M.items(),key=lambda kv:-kv[1]['s']);K=[a for a in A if a[0] in keep];O=[a for a in A if a[0] not in keep]
        sel=K+O[:2000-len(K)];sel.sort(key=lambda kv:-kv[1]['s'])
        out[L]=[{'w':k[0],'src':m['x'],'pos':m['pos'],'g':[g for _,g in sorted(m['g'],key=lambda t:-t[0])]} for k,m in sel]
        print(L,len(M),len(sel),'dropped:',' '.join(m['g'][0][1].split(',')[0]+';' for k,m in O[2000-len(K):]))
        print('top',' '.join(o['w'] for o in out[L][:60]))
    json.dump(out,open(S+'work/dr_lists.json','w'),ensure_ascii=False)
