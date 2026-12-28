"""Tamil, Telugu, Kannada: word data for decks and tool.  usage: make_dr.py <out dir for jobs>   -> ../data/{ta,te,kn}.json + jobs"""
import json,re,sys,hashlib,collections
from pathlib import Path
from translit import tamil,telugu,kannada
from readings import norm,latin,deva,mlym
from dr_forms import ta_forms,te_forms,kn_forms
import letters as LT
from malml import modern,FIX
from dr_glossfix import FIX as GFIX
from dr_hookfix import HOOK,HEAD,MLW,MLW_HEAD,HI
import unicodedata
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
IRR={'te':{'illu':'iMTi iMTlO iMTiki iMTini iLLu iLLa','uNDaDaM':'uMdA unnA uMDE uMTU lEru lEvu','ceyyi':'cEti cEtu','cEyi':'cEti cEtu cEtulu','peddadi':'','veyyi':'veyyi vEla','kannu':'kaLLu kaLLa kaLLalO kaMTi','pannu':'paLLu paLLa','nIru':'nITi','nILLu':'nITi nILLa nILLatO','kALu':'kALLu kALLa kAli','kAlu':'kALLu kALLa kAli','cETTu':'ceTlu ceTla','ceTTu':'ceTlu ceTla','Uru':'ULLO ULLu ULLa','guDDu':'guDlu','baTTalu':'baTTa','kAvAli':'kAvAlA','telusu':'telusA','rAvaDaM':'rAnu rAlEdu rA rAku rAvAli ravaDAniki','veLLaDaM':'veLdAM veLLu veLLi veLLAlani veLLAli','rOju':'rOjulu rOjUla','snEhituDu':'snEhitul snEhitula','avvaDaM':'ayiMdi ayyAnu ayipOyiMdi avutuMdi avvAli','gadi':'gadulu gadulalO','rAyi':'rALLu rAti','gOru':'gOLLu','goDDu':'','pilla':'','manci':'maMcidi','pedda':'peddadi','cinna':'cinnadi','pAta':'pAtadi','kotta':'kottadi'},
 'kn':{'nIru':'nIrina nIrinalli nIriniMda','baru':'baMtu baMda baMde baMdaru baMdu baralu baraballa bA barabEku barabahudu baralla baruvudu baMdare','iru':'ittu iddAre idde iddaru ide iddEne iddEve ive irali','taru':'tA taMda taMdu taMde tanni','taMdu':'','Agu':'Ayitu Agide Ada AgabEku Agalla Agalilla Aguttade','bILu':'bitta bittu biddu bidditu bILa','hOgu':'hOyitu hOda','kai':'kaiya','ellA':'ella ellara ellaru','dhanyavAdagaLu':'dhanyavAda','kuLitukoLLu':'kuLitu kUtu kUta','obbaru':'obba obbana','koDu':'koTTa koTTu koTTe koDa','sAyu':'satta sattu','kIlikai':'kIlikai','nillu':'niMta niMtu','bareyu':'','tinnu':'tiMda tiMdu tiMde','eraDu':'','ettara':'','doDDa':'doDDadu','cikka':'cikkadu','haLeya':'haLeyadu','hosa':'hosadu'},
 'ta':{'pazhaiya':'pazhaya pazheya pazhasu pazhaiyatu pazhamaiyAna','naNpan':'freND freNDs freNDsODa freNDe naNpa','naNpar':'freND naNpa','mANavan':'mANavar sTUDaNTs','civappu':'sigappu','munnAl':'mun munnADi','koNTu vA':'','taru':'tarum','peyaku':'','peru':'','puttakam':'buk bukla bukkODa','mazhai':'mazhe','malai':'','un':'','nAn':'nAnum','Aku':'AccU AyiDuccu AkiviTTatu AyiRRu Akum AnAn','vITu':'vITTu vITTukku vITTil vITTai vITTula vITla vITTe','iru':'uLLa uLLana uLLatu','mE':'','mEl':'mEla mEle','periya':'periyatu perusu','ciRiya':'ciRiyatu cinnadu','tinamum':'tenamum','atikam':'atika adigam','paiyan':'payyan','payyan':'','paNNu':'paNRa paNRE paNRI','kai':'kaiyil kaiyai kaiyila','cuvar':'sevuttula sevuru cuvaril cuvarai','ARu':'ARRil ARRin Attula Attu','vA':'','varu':'vara varamATTEn varaNum varIGga varE vandu','pO':'pORE pOkalAm pOkaNum pOgaNum pOlAm','kiNaRu':'kiNaRRil keNattula'}}
# the small verb that ends a compound (to do, to put, to come ...) in its usual sentence forms
LIGHT={'te':{'ceyyaDaM':'cEs cEz cEyi cEya cEst ceyy','cEyaDaM':'cEs cEz cEyi cEya cEst ceyy','peTTaDaM':'peDut peTT peTTA peTTu peDat','avvaDaM':'ayi ayy avut avv','vEyaDaM':'vEs vEz vEst vEy veyy','ivvaDaM':'icc ist ivv','kOvaDaM':'kun kOv kuM kO koni kO','cEsukOvaDaM':'cEsuk','tIsukOvaDaM':'tIsuk','paDaDaM':'paDut paDD paDi paDat','pOvaDaM':'pO pOy pOt','rAvaDaM':'vacc vast rA','veLlaDaM':'veLt veLl veLd','veLLaDaM':'veLt veLL veLd','ceppaDaM':'cepp ceb','cUDaDaM':'cUs cUz cUD','unDaDaM':'uMd unn uMT','uMDaDaM':'uMd unn uMT','uNDaDaM':'uMd unn uMT uND'},
 'kn':{'mADu':'mAD','koDu':'koTT koD','hAku':'hAk','Agu':'Ay Ag Ad','hOgu':'hOg hOd hOy hO','baru':'baMd baMt baMda bar bA','koLLu':'koMD koLL kO','bILu':'bidd bitt bIL','paDu':'paTT paD','iDu':'iTT iD','iru':'idd it ide iru','hELu':'hEL','nODu':'nOD','biDu':'biTT biD','paDe':'paDed','hoDe':'hoDed'},
 'ta':{'cey':'cey paNN sey senj paNR','koTu':'koT kuDu koDu','eTu':'eT eDu','pO':'pO','pOTu':'pOT pOD','vai':'vai vey vekk vecc vait','koL':'koN koL kiTT kkO','paTu':'paT paD','vA':'va vA','viTu':'viT viD uTT uD','col':'col con so','naTattu':'naT naD','vAGku':'vAGk vAGg','pey':'pey penj','paNNu':'paNN paNR','iru':'iru irukk','aTi':'aTi aDi','piTi':'piTi piDi','kAN':'kaN kAN','muTi':'muTi muDi'}}
def light(l,w):
    if not hasattr(light,'m'):light.m={L:{CONV[L](k):[re.sub('[\u0b4d\u0bcd\u0c4d\u0ccd]$','',CONV[L](x)) for x in v.split()] for k,v in d.items()} for L,d in LIGHT.items()}
    a,_,b=w.rpartition(' ');return [a+' '+x for x in light.m[l].get(b,[])]
def irr(l,w):
    if not hasattr(irr,'m'):irr.m={L:{CONV[L](k):[CONV[L](x) for x in v.split()] for k,v in d.items()} for L,d in IRR.items()}
    return irr.m[l].get(w,[])
def stems(l,w,sp,pos,forms):
    """spellings that count as this word in running text (the reader then allows an ending after them)"""
    S=[w]+([sp] if sp else [])
    if ' ' in w:
        if pos!='verb':
            a,_,b=w.rpartition(' ');return [w]+[a+' '+x for x in irr(l,b)]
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
    S+=irr(l,w)
    if ' ' in w:
        for x in [w]+([sp] if sp else []):S+=light(l,x)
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
PAST=dict(p.split('-') for p in """came-come went-go gone-go ate-eat eaten-eat drank-drink bought-buy gave-give given-give took-take taken-take saw-see seen-see said-say told-tell got-get made-make did-do done-do was-is were-is are-is am-is been-is had-have has-have knew-know known-know thought-think felt-feel fell-fall fallen-fall ran-run sat-sit slept-sleep stood-stand spoke-speak spoken-speak wrote-write written-write broke-break broken-break brought-bring taught-teach caught-catch lost-lose left-leave met-meet paid-pay sold-sell sent-send sang-sing sung-sing swam-swim threw-throw thrown-throw wore-wear worn-wear won-win kept-keep held-hold heard-hear hid-hide hidden-hide grew-grow grown-grow flew-fly forgot-forget forgotten-forget fought-fight found-find drove-drive drew-draw drawn-draw chose-choose chosen-choose began-begin began-start bit-bite bitten-bite blew-blow built-build burnt-burn died-die dying-die lying-lie lay-lie led-lead lent-lend rose-rise rode-ride rang-ring shook-shake shone-shine shot-shoot sank-sink spent-spend stole-steal stolen-steal stuck-stick swept-sweep tore-tear torn-tear woke-wake understood-understand became-become dug-dig froze-freeze frozen-freeze hung-hang bent-bend children-child men-man women-woman feet-foot teeth-tooth mice-mouse people-person knives-knife leaves-leaf lives-life loaves-loaf wives-wife his-his her-her sad-sad better-good best-good worse-bad tried-try cried-cry married-marry carried-carry worried-worry sorry-sorry ladies-lady countries-country cities-city babies-baby stories-story""".split())
def enset(en):
    """the words of an English line, plus their base forms"""
    E=set(re.findall('[a-z]+',en.lower()));return E|{PAST[x] for x in E if x in PAST}
def meant(g,E):
    """is this dictionary meaning in the English line?"""
    G={x for x in re.findall('[a-z]+',g.lower()) if x not in EN_STOP}
    return any(a==b or (min(len(a),len(b))>=4 and a[:4]==b[:4] and abs(len(a)-len(b))<4 and (a.startswith(b[:-1]) or b.startswith(a[:-1]) or a[:5]==b[:5])) or (len(b)==3 and re.fullmatch(b+b[-1]+'?(s|ed|ing|es)',a)) for a in E for b in G)
def pick(A,W,t,E,k):
    """several entries can start this word form: take the longest one whose meaning is in the English line, else the default k"""
    if k>=0 and meant(W[k]['g'],E):return k
    d=max((n for n in range(len(t),1,-1) if t[:n] in A and k in A[t[:n]]),default=2) if k>=0 else 3
    for n in range(len(t),max(1,d-3),-1):
        if len(t)-n>11 or (n<3 and len(t)-n>3):break
        for i in A.get(t[:n],[]):
            if meant(W[i]['g'],E):return i
    return k
def rest(A,t,k):
    """what follows the longest known stem of entry k"""
    for n in range(len(t),1,-1):
        if k in A.get(t[:n],()):return t[n:],n
    return None,0
def proven(P,t,k):
    if k<0:return k
    A,W,E,END=P;r,n=rest(A,t,k)
    if not r:return k
    if meant(W[k]['g'],E):
        END['new'][r].add(k);return k
    if END['ok'] is None:return k
    v=len(END['ok'].get(r,()));return k if v>=(1 if n>4 else 2 if n>3 else 3) else -1
def forms(l,G):
    """lex/forms.txt: extra everyday forms, attached to the entry by the start of one of its meanings"""
    if not hasattr(forms,'m'):
        forms.m=collections.defaultdict(list);forms.used=set()
        for i,x in enumerate(open(H/'lex'/'forms.txt')):
            if x[0]!='#' and x.count('|')==2:a,g,f=x.strip().split('|');forms.m[a].append((i,g,[y[:y[0]=='!']+CONV[a](y[y[0]=='!':].replace('_',' ')) for y in f.split()]))
    o=[]
    for i,g,f in forms.m[l]:
        if any(y==g or re.match(re.escape(g)+r'(?![A-Za-z ])',y) for y in G):forms.used.add(i);o+=f
    return o
SENSE={'ta':{'cuTu':['to burn; to make (dosa, roti)']},'te':{},'kn':{}}
def build(l):
    R={};Rk={}
    for pos,p in rows():
        x=p[1+COL[l]]
        if x!='-':R.setdefault((oldhead(l,x),p[0]),p)
    out=[];jobs=[];seen=collections.Counter()
    for i,e in enumerate(LISTS[l]):
        c,sp=split(l,e['src']);w=CONV[l](c);pos=e['pos'];x=e['src']
        o={'w':w,'g':GFIX[l].get(w+'|'+pos) or GFIX[l].get(w) or '; '.join(dict.fromkeys(e['g']+SENSE[l].get(c,[]))),'p':pos}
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
        o['st']=list(dict.fromkeys(stems(l,w,o.get('sp'),pos,F)+forms(l,e['g'])))
        # hooks and sisters
        h=[];hh=None
        for g in e['g']:
            hh=HK[l].get(oldhead(l,x)+'|'+g)
            if hh and set(hh)&{'ml','mlw','hi'}:break
        if hh:
            f,src=hh.get('ml',('',''));f=unicodedata.normalize('NFC',FIX.get(f,f));hk=f+'|'+src[5:]
            if hk in HOOK and HOOK[hk] is None:f=''   # reviewed: not a word in use today
            if f=='tūṅṅuka' and 'sleep' in o['g']:h.append(['ml',modern(f)+' '+f,src+', but there it means to hang'])
            elif f and f not in DROP|({'mana'} if l=='ta' else set()):
                f2,scr,nt=(HOOK[hk]+('',))[:3] if hk in HOOK else (f,modern(f,pos=='verb'),'')
                nt=HEAD.get((l,w),nt);h.append(['ml',scr+' '+f2,src+(f', but there it means {nt}' if nt else '')])
            elif 'mlw' in hh:
                mw=re.sub('ല്\u200d','ൽ',re.sub('ന്\u200d','ൻ',re.sub('ര്\u200d','ർ',re.sub('ള്\u200d','ൾ',re.sub('ണ്\u200d','ൺ',hh['mlw'])))))
                mw=MLW_HEAD[(l,w)] if (l,w) in MLW_HEAD else MLW.get(mw,mw)
                if mw:mw,nt=(mw,'') if isinstance(mw,str) else mw;h.append(['ml',mw,'IndoWordNet'+(f', but there it means {nt}' if nt else '')])
            hi=HI.get(hh.get('hi'),hh.get('hi'))
            if hi and hi not in('कोट','कड़कड़'):h.append(['hi',hi,'IndoWordNet'])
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
        for s in(o['w'],o.get('sp')):M.setdefault(s,i) if s else None
    for i,o in enumerate(out):
        for s in o['st']:
            if s[0]=='!':M[s[1:]]=i
        o['st']=[s.lstrip('!') for s in o['st']]
        for s in o['st']:M.setdefault(s,i)
    for _,g,f in forms.m[l]:
        if g=='-':M.update({x:-1 for x in f})
    return out,jobs,M
def read(M,ends,t):
    """look a word of running text up: the word itself, or its longest known stem followed by an ending that is known to occur"""
    if t in M:return M[t]
    for n in range(len(t)-1,1,-1):
        if M.get(t[:n],-1)>=0 and t[n:] in ends and (n>2 or len(t)-n<=3):return M[t[:n]]
    return -1
RX={'ta':'[\u0b80-\u0bff]+','te':'[\u0c00-\u0c7f]+','kn':'[\u0c80-\u0cff]+'}
EN_STOP={'to','a','the','of','in','on','at','be','something','someone','for','or','and','with','is','it','polite','casual','formal'}
def senses(W):
    G=collections.defaultdict(list)
    for i,w in enumerate(W):
        for x in {w['w'],w.get('sp',w['w'])}:G[x].append(i)
    return {i:v for v in G.values() if len(v)>1 for i in v}
def sense(W,D,ids,en):
    """a spelling with several entries: pick the entry whose meaning is in the English line"""
    E={x[:4] for x in re.findall('[a-z]+',en.lower())};o={}
    for i in ids:
        if i not in D:continue
        f=lambda j:-len({x[:4] for x in re.findall('[a-z]+',W[j]['g'].lower().split(';')[0]) if x not in EN_STOP}&E)
        o[i]=min([i]+[j for j in D[i] if j!=i],key=f)
    return o
SUF={'ta':{'uTan':'(ுடன்|ோட)$','Al':'(ால்|ால)$','il':'(ில்|ில|ல)$','inta':'^$'},'te':{'tO':'తో$','lO':'(లో|ల్లో)$','ki':'(కి|కు)$'},'kn':{'inda':'ಿಂದ$','alli':'ಲ್ಲಿ$','ige':'(ಿಗೆ|ಕ್ಕೆ)$'}}
def suffixes(l,W):
    d={CONV[l](k):re.compile(v) for k,v in SUF[l].items()}
    return [(i,d[w['w']]) for i,w in enumerate(W) if w['w'] in d]
def sentences(l,M,W):
    END={"ok":None,"new":collections.defaultdict(set)};sentences_(l,M,W,END);END["ok"]=END["new"];END["new"]=collections.defaultdict(set)
    sentences.ends=END["ok"];return sentences_(l,M,W,END)
def sentences_(l,M,W,END):
    """own sentences: English|Tamil written~spoken|Telugu|Kannada in ASCII -> records; Tamil shows the spoken line first"""
    import glob
    S=[];jobs=[];hit=set();DU=senses(W);A=collections.defaultdict(list)
    for i,w in enumerate(W):
        for x in dict.fromkeys([w['w']]+([w['sp']] if 'sp' in w else [])+w['st']):A[x].append(i)
    SF=suffixes(l,W)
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
            E=enset(en);P=(A,W,E,END);K,ids=spans(l,t,M,P);s['k']=K
            if 'wr' in s:ids|=spans(l,s['wr'],M,P)[1]
            sw=sense(W,DU,ids,en);ids={sw.get(i,i) for i in ids};K[:]=[[a,b,sw.get(k,k)] for a,b,k in K]
            E=set(re.findall('[a-z]+',en.lower()))
            for i,rx in SF:
                if set(re.findall('[a-z]+',W[i]['g'].lower()))&E&{'with','in','at','from','to','by','for','since'} and any(rx.search(x) and len(x)>3 for x in re.findall(RX[l],t+' '+s.get('wr',''))):ids.add(i)
            if not ids:continue
            names=len(re.findall(r'(?<=[a-z,] )(?!I\b)[A-Z]',en));odd=sum(k<0 for _,_,k in K)>names # a word outside the 2,000 makes a sentence hard; a name does not
            s['lv']=len(W)-1 if odd else max(ids);s['_']=ids;S.append(s);hit|=ids
    return S,jobs,hit
def spans(l,t,M,P=None):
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
            a,b=T[j];k=find(M,t[a:b]);k=pick(P[0],P[1],t[a:b],P[2],k) if P else k;k=proven(P,t[a:b],k) if P else k;K.append([a,b,k]);j+=1
            if k>=0:ids.add(k)
    return K,ids
CREDIT={'ta':'Meanings and forms checked against IndoWordNet and corpora where possible; shared roots from Burrow and Emeneau, A Dravidian Etymological Dictionary. Sentences written with AI help. Voices: AI4Bharat Indic-TTS.'}
CREDIT['te']=CREDIT['ta'];CREDIT['kn']=CREDIT['ta'].replace('IndoWordNet','IndoWordNet, the Alar dictionary (V. Krishna)')
if __name__=='__main__':
    for l in('ta','te','kn'):
        W,J,M=build(l);L,LJ=LT.make(l,W);S,SJ,hit=sentences(l,M,W);by=collections.defaultdict(list)
        for i,s in enumerate(S):
            for k in s.pop('_'):by[k].append((len(s['k'])>8,max(0,s['lv']-k),len(s['k']),i))
        for i,w in enumerate(W):w['s']=[x[3] for x in sorted(by[i])[:2]]
        J=list({j[0]:j for j in J+SJ+LJ}.values());print(l,len(W),'words',len(L),'letters',len(S),'sentences; words with a sentence',len(hit),'first 500:',sum(i in hit for i in range(500)),'|',len(J),'clips; hooks',sum('h' in w for w in W),'spoken',sum('sp' in w for w in W),'dup ids',len(W)-len({w['id'] for w in W}))
        json.dump({'lang':l,'name':NAME[l],'words':W,'sents':S,'letters':L,'credit':CREDIT[l]},open(D/f'{l}.json','w'),ensure_ascii=False,separators=(',',':'))
        if JOBS:json.dump(J,open(JOBS/f'{l}_jobs.json','w'),ensure_ascii=False)
