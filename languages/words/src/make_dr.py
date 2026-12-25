"""Tamil, Telugu, Kannada: word data for decks and tool.  usage: make_dr.py <out dir for jobs>   -> ../data/{ta,te,kn}.json + jobs"""
import json,re,sys,hashlib,collections
from pathlib import Path
from translit import tamil,telugu,kannada
from readings import norm,latin,deva,mlym
from dr_forms import ta_forms,te_forms,kn_forms
import letters as LT
from malml import modern,FIX
H=Path(__file__).resolve().parent;D=H.parent/'data';JOBS=Path(sys.argv[1]) if len(sys.argv)>1 else None
NAME=dict(ta='Tamil',te='Telugu',kn='Kannada',ml='Malayalam');CONV=dict(ta=tamil,te=telugu,kn=kannada);COL=dict(ta=0,te=1,kn=2)
LISTS=json.load(open(D/'dr_lists.json'));HK=json.load(open(D/'dr_hooks.json'))
# what a first conversation needs comes first, in ranking order; written-only words wait
CORE=set('''I|me|my|to me|you (polite, or several people)|you (to a friend or child)|your (polite)|to you (polite)|we (including you)|we (not including you)|our (including you)|our (not including you)|to us|he|she|he (polite)|she (polite)|they (people)|this|that, it|this (before a noun)|that|yes|no, not (it isn't there)|not (that is not it)|is not there, does not exist|there is, it exists|what|what (is it)|who|where|when|why|how|how much|how many|which|here|there|now|today|tomorrow|yesterday|want, need|need|must, have to|don't want, no need|okay, all right|okay|please|thank you|hello|sorry|good|well|very|a little|work, job|need, necessity|to want, to need|hello, greetings|sorry, forgive me|sorry (casual)|hello (on the phone)|to like|I like it|I don't like it|a, one|one|two|three|four|five|and|but|or|also, too|to come|to go|to eat|to drink|to give|to take|to see|to say|to speak|to do|to be, to exist|to know|I know|I don't know|to sit|water|food|house, home|name|friend|mother|father|child|person, human|day|time|money|work|with (someone)|in, at|from (a place)|again|enough|slowly|to understand|to like|I like, is liked|language|tea|coffee'''.split('|'))
LATE={'ta':{'மற்றும்':350,'அல்லது':120,'பெறு':250},'te':{'మరియు':350,'ద్వారా':250,'పొందడం':250,'సంఖ్య':250,'వినియోగించడం':400},'kn':{'ಮತ್ತು':90,'ಅಥವಾ':110,'ಹೊಂದು':250,'ಮೂಲಕ':250,'ಪಡೆ':250}}
def reorder(l):
    a=LISTS[l];o=[];norm_=lambda g:g.strip()
    for i,e in enumerate(a):
        w=CONV[l](split(l,e['src'])[0]);k=i+2000
        if any(norm_(g) in CORE and not(g=='well' and e['pos']=='noun') for g in e['g']):k=i
        if w in LATE[l]:k=1900+LATE[l][w] if LATE[l][w]>200 else LATE[l][w]
        o.append((k,i,e))
    LISTS[l]=[e for _,_,e in sorted(o,key=lambda t:t[:2])]
ORDER=['func','verbs','x','adj','n1','n2','n3','n4','n5','n6','own']
DROP=set('tūṅṅuka ammāyi ennu tañcuka vitar onnuka ñālam muḷekka ir̤ikka anaivar kacci veruku cikkiṇi teṅṅaṅkāyi teṅṅaṅkāyi eluka cuma'.split())
def rows():
    for f in ORDER:
        pos=None
        for l in open(H/'lex'/f'dr_{f}.txt'):
            l=l.strip()
            if l[:1]=='#':pos=l[1:]
            elif l.count('|')==3:yield pos,l.split('|')
def split(l,x):
    """ASCII citation form, everyday spoken form (Tamil)"""
    if l=='ta':
        w=x.split('~');return w[0].split('.')[0],(w[1] if len(w)>1 else None)
    if l=='te':
        h=[re.sub(r'\.n$','',y) for y in x.split(',')]
        if len(h)==3 and h[2]!='-':
            i=h[2];return i+('vaDaM' if i[-1] in 'AEIOU' else 'DaM'),None
        return h[0],None
    return re.sub(r'\.n$','',x.split(',')[0]),None
def oldhead(l,x):
    if l=='ta':return tamil(x.split('~')[0].split('.')[0])
    if l=='te':
        h=x.split(',');return telugu(h[2] if len(h)==3 and h[2]!='-' else h[0])
    return kannada(x.split(',')[0])
for _l in CONV:reorder(_l)
FM={'ta':ta_forms,'te':te_forms,'kn':kn_forms}
LAB={'ta':['I do','I did','I will','please do'],'te':["I'm doing",'I did','I (will) do','please do'],'kn':["I'm doing",'I did','I (will) do','please do']}
LABN={'ta':['it does','it did','it will',''],'te':['it does','it did',"it doesn't",''],'kn':['it does','it did','','']}
def rom(s,l,w=False):v=norm(s,l,w);return latin(v),deva(v),mlym(v)
def md(s):return hashlib.md5(s.encode()).hexdigest()[:8]
def cut(w,ends):
    for e in ends:
        if w.endswith(e) and len(w)-len(e)>=2:return w[:-len(e)]
    return None
def stems(l,w,sp,pos,forms):
    """spellings that count as this word in running text (the reader then allows an ending after them)"""
    S=[w]+([sp] if sp else [])
    if ' ' in w:
        if pos!='verb':return [w]
    if l=='ta':
        for x in list(S):
            if x.endswith('ம்'):S+=[x[:-2]+'த்த',x[:-2]+'ங்க',x[:-2]+'மா']
            elif x.endswith('ு'):
                b=x[:-1];S.append(b) if len(b)>2 else None
                if re.search('[ாீூேோை]?[டற]ு$',x):S.append(b+'்'+b[-1])
            elif x.endswith('்'):
                S.append(x[:-1]) if len(x)>4 else None
                if len(x)==3 and x[-2] in 'ணனலளய':S.append(x+x[-2])
        for f in forms:
            c=cut(f,['ேன்','ுங்கள்','ுங்க','ங்கள்','ங்க','து','து','ும்'])
            if c:S.append(c)
    if l=='te':
        if w.endswith('ం') and pos!='verb':S.append(w[:-1]+'ా')
        if w.endswith('ు') and len(w)>3 and pos!='verb':S+=[w[:-1]+'ి']
        if w.endswith('ి') and len(w)>3 and pos!='verb':S+=[w[:-1]+'ు']
        if pos=='verb':
            for f in forms:
                c=cut(f,['ున్నాను','తున్నాను','ాను','ండి','ంది'])
                if c:S+=[c]+([c[:-1]+'ి'] if f.endswith('ాను') and c[-1]=='ా' else [])
            b=re.sub('(వడం|డం)$','',w);S.append(b)
            for f in forms[1:2]:
                c=cut(f,['ాను']);S.append(c+'ి') if c else None
    if l=='kn':
        if w.endswith('ು') and len(w)>3:S.append(w[:-1])
        if pos=='verb':
            for f in forms:
                c=cut(f,['ತ್ತಿದ್ದೇನೆ','ತ್ತೇನೆ','ೆ','ತು'])
                if c:S.append(c)
            if w.endswith('ು'):S.append(w[:-1]+'ಿ')
    o=[]
    for s in S:
        s=s.strip()
        if s and s not in o:o.append(s)
    return o
def find(M,t):
    if t in M:return M[t]
    for n in range(min(len(t)-1,24),1,-1):
        if t[:n] in M and len(t)-n<=10 and (n>2 or len(t)-n<=3):return M[t[:n]]
    return -1
def build(l):
    R={};Rk={}
    for pos,p in rows():
        x=p[1+COL[l]]
        if x!='-':R.setdefault((oldhead(l,x),p[0]),p)
    out=[];jobs=[];seen=collections.Counter()
    for i,e in enumerate(LISTS[l]):
        c,sp=split(l,e['src']);w=CONV[l](c);pos=e['pos'];x=e['src']
        o={'w':w,'g':'; '.join(dict.fromkeys(e['g'])),'p':pos}
        k=w+'|'+pos;seen[k]+=1;o['id']=k if seen[k]==1 else k+str(seen[k])
        r,dv,ml=rom(c,l,l=='ta');o.update(r=r,dv=dv,ml=ml)
        F=[]
        fm=FM[l](x) if pos=='verb' else None
        if l=='ta' and sp and tamil(sp)!=w:o['sp']=tamil(sp);o['spr']=rom(sp,'ta')[0]
        if fm:
            if l=='ta':
                wr,sk,nt=fm;lab=LABN[l] if nt else LAB[l];o['fm']=[[a,tamil(s),f'{rom(s,"ta")[0]} · written: {tamil(t)}'] for a,t,s in zip(lab,wr,sk) if s and a];F=[tamil(t) for t in wr+sk if t];say=', '.join(tamil(s) for s in sk[:3] if s)
            else:
                nt=x.endswith('.n') or '.n' in x;lab=LABN[l] if nt else LAB[l];o['fm']=[[a,CONV[l](s),rom(s,l)[0]] for a,s in zip(lab,fm) if s and a];F=[CONV[l](s) for s in fm if s];say=', '.join(f[1] for f in o['fm'][:3])
            o['fa']='f'+md(say);jobs.append([o['fa'],say+'.',i%2,.95])
        o['a']='w'+md(w);jobs.append([o['a'],w+'.',i%2,.92])
        if 'sp' in o:o['spa']='w'+md(o['sp']);jobs.append([o['spa'],o['sp']+'.',i%2,.92])
        o['st']=stems(l,w,o.get('sp'),pos,F)
        # hooks and sisters
        h=[];hh=None
        for g in e['g']:
            hh=HK[l].get(oldhead(l,x)+'|'+g)
            if hh and set(hh)&{'ml','mlw','hi'}:break
        if hh:
            f,src=hh.get('ml',('',''));f=FIX.get(f,f)
            if f=='tūṅṅuka' and 'sleep' in o['g']:h.append(['ml',modern(f)+' '+f,src+', but there it means to hang'])
            elif f and f not in DROP|({'mana'} if l=='ta' else set()):h.append(['ml',modern(f,pos=='verb')+' '+f,src])
            elif 'mlw' in hh:h.append(['ml',re.sub('ല്\u200d','ൽ',re.sub('ന്\u200d','ൻ',re.sub('ര്\u200d','ർ',re.sub('ള്\u200d','ൾ',re.sub('ണ്\u200d','ൺ',hh['mlw']))))),'IndoWordNet'])
            if 'hi' in hh and hh['hi'] not in('कोट','कड़कड़'):h.append(['hi',hh['hi'],'IndoWordNet'])
        if h:o['h']=h
        p=R.get((oldhead(l,x),e['g'][0]))
        if p:
            si=[]
            for m in('ta','te','kn'):
                y=p[1+COL[m]]
                if m!=l and y!='-':cc,_=split(m,y);si.append([NAME[m],f'{CONV[m](cc)} · {rom(cc,m,m=="ta")[0]}'])
            if si:o['si']=si
        o['rd']=f'{r} · {dv}'+(f'<br>Everyday speech: <b>{o["sp"]}</b> {o["spr"]}' if 'sp' in o else '')
        out.append(o)
    M={}
    for i,o in enumerate(out):
        for s in o['st']:M.setdefault(s,i)
    return out,jobs,M
RX={'ta':'[\u0b80-\u0bff]+','te':'[\u0c00-\u0c7f]+','kn':'[\u0c80-\u0cff]+'}
def sentences(l,M):
    """own sentences: English|Tamil written~spoken|Telugu|Kannada in ASCII -> records; Tamil shows the spoken line first"""
    import glob
    S=[];jobs=[];hit=set()
    for f in sorted(glob.glob(str(H/'sent'/'dr*.txt'))):
        for ln in open(f):
            p=ln.rstrip('\n').split('|')
            if len(p)!=4 or ln[0]=='#':continue
            en=p[0].replace('Tamil / Telugu / Kannada',NAME[l]);x=p[1+COL[l]].strip()
            if not x or x=='-':continue
            wr=None
            if l=='ta' and '~' in x:wr,x=x.split('~')
            q=en[-1] if en[-1] in '.?!' else '.';fin=lambda y:y if y[-1] in '.?!' else y+q
            t=fin(CONV[l](x));s={'t':t,'en':en,'r':fin(rom(x,l)[0]),'dv':fin(rom(x,l)[1])};s['r']=s['r'][0].upper()+s['r'][1:] if 0 else s['r']
            if wr:
                w=fin(CONV[l](wr))
                if w!=t:s['wr']=w
            s['a']='s'+md(t);jobs.append([s['a'],t if l!='ta' else re.sub('[?!]','.',t),len(S)%2,.95])
            K,ids=spans(l,t,M);s['k']=K
            if 'wr' in s:ids|=spans(l,s['wr'],M)[1]
            if not ids:continue
            s['lv']=max(ids);s['_']=ids;S.append(s);hit|=ids
    return S,jobs,hit
def spans(l,t,M):
    T=[(m.start(),m.end()) for m in re.finditer(RX[l],t)];K=[];ids=set();j=0
    while j<len(T):
        for n in(3,2):
            if j+n<=len(T):
                q=t[T[j][0]:T[j+n-1][1]];k=-1
                if q in M:k=M[q]
                else:
                    for c in range(len(q)-1,max(len(q)-8,T[j+n-1][0]-T[j][0]+1),-1):
                        if q[:c] in M:k=M[q[:c]];break
                if k>=0 and ' ' in q:K.append([T[j][0],T[j+n-1][1],k]);ids.add(k);j+=n;break
        else:
            a,b=T[j];k=find(M,t[a:b]);K.append([a,b,k]);j+=1
            if k>=0:ids.add(k)
    return K,ids
CREDIT={'ta':'Meanings and forms checked against IndoWordNet and corpora where possible; shared roots from Burrow and Emeneau, A Dravidian Etymological Dictionary. Sentences written with AI help. Voices: AI4Bharat Indic-TTS.'}
CREDIT['te']=CREDIT['ta'];CREDIT['kn']=CREDIT['ta'].replace('IndoWordNet','IndoWordNet, the Alar dictionary (V. Krishna)')
if __name__=='__main__':
    for l in('ta','te','kn'):
        W,J,M=build(l);L,LJ=LT.make(l,W);S,SJ,hit=sentences(l,M);by=collections.defaultdict(list)
        for i,s in enumerate(S):
            for k in s.pop('_'):by[k].append((len(s['k'])>8,max(0,s['lv']-k),len(s['k']),i))
        for i,w in enumerate(W):w['s']=[x[3] for x in sorted(by[i])[:2]]
        J=list({j[0]:j for j in J+SJ+LJ}.values());print(l,len(W),'words',len(L),'letters',len(S),'sentences; words with a sentence',len(hit),'first 500:',sum(i in hit for i in range(500)),'|',len(J),'clips; hooks',sum('h' in w for w in W),'spoken',sum('sp' in w for w in W),'dup ids',len(W)-len({w['id'] for w in W}))
        json.dump({'lang':l,'name':NAME[l],'words':W,'sents':S,'letters':L,'credit':CREDIT[l]},open(D/f'{l}.json','w'),ensure_ascii=False,separators=(',',':'))
        if JOBS:json.dump(J,open(JOBS/f'{l}_jobs.json','w'),ensure_ascii=False)
