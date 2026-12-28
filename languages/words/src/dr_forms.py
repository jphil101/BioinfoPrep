"""Verb forms for Tamil (written + everyday spoken), Telugu and Kannada, built from the short entries in lex/dr_*.txt.
Tamil entry  root.PAST.flags   s = strong verb (-kk-/-pp-), n = only used with "it"
Telugu entry I-do,I-did,infinitive      Kannada entry root,I-did   (.n = only used with "it")"""
import re
from translit import tamil, telugu, kannada
IRR_TA = {  # everyday spoken I-do, I-did, I-will, please-do
 'iru': ('irukkEn','irundEn','iruppEn','iruGga'),'varu':('varEn','vandEn','varuvEn','vAGga'),'pO':('pOREn','pOnEn','pOvEn','pOGga'),
 'cey':('seyREn','senjEn','seyvEn','seyyuGga'),'col':('solREn','sonnEn','solvEn','solluGga'),'kol':('kolREn','konnEn','kolvEn','kolluGga'),
 'nil':('nikkiREn','ninnEn','nippEn','nilluGga'),'kEL':('kEkkiREn','kETTEn','kEppEn','kELuGga'),'vil':('vikkiREn','vittEn','vippEn','villuGga'),
 'kAN':('kANREn','kaNDEn','kANbEn','kANuGga'),'uTkAr':('ukkArREn','ukkAndEn','ukkAruvEn','ukkAruGga'),'cA':('sAgaREn','settEn','sAvEn',''),
 'cAppiTu':('sAppiDREn','sAppiTTEn','sAppiDuvEn','sAppiDuGga'),'pOTu':('pODREn','pOTTEn','pODuvEn','pODuGga'),'viTu':('viDREn','viTTEn','viDuvEn','viDuGga'),
 'toTu':('toDREn','toTTEn','toDuvEn','toDuGga'),'Aku':('AguREn','AnEn','AvEn',''),'kUppiTu':('kUppiDREn','kUppiTTEn','kUppiDuvEn','kUppiDuGga'),
 'ezhuntiru':('ezhundirikkiREn','ezhundEn','ezhundirippEn','ezhundiriGga'),'eTu':('eDukkiREn','eDuttEn','eDuppEn','eDuGga'),'koTu':('kuDukkiREn','kuDuttEn','kuDuppEn','kuDuGga'),
 'tA':('tarEn','tandEn','taruvEn','tAGga'),'aZu':('azhudREn','azhudEn','azhuvEn','azhuGga'),'pAr':('pAkkiREn','pAttEn','pAppEn','pAruGga'),'vai':('vekkiREn','veccEn','veppEn','veyyiGga')}
def _last(root):
    a=root.rsplit(' ',1);return (a[0]+' ' if len(a)>1 else ''),a[-1]
ALT={'tiRa':'toRa','piRa':'poRa','kiLampu':'keLambu','uTai':'oDe','tuTai':'toDe','tuvai':'tove','iRaGku':'eRaGgu','kiTai':'keDe','viLaiyATu':'veLayADu','ninai':'nene','nirampu':'rombu','col':'sol'}
def spoken(w,past=False):
    """rough everyday spelling of a written Tamil word given in ASCII; past=True adds the sound changes of past-tense stems"""
    p=w.replace('Z','zh').replace('w','n').replace('W','n')
    for a,b in ALT.items():
        if p.startswith(a) or p.startswith(a[:-1]) and a[-1]=='a':p=b+p[len(a):] if p.startswith(a) else p;break
    if past:
        p=re.sub(r'(?<=[iI])tt',r'cc',p);p=re.sub(r'(ai|(?<=[a-zA-Z])e)tt','ecc',p);p=re.sub('yt(?=E|a)','nj',p)
        p=re.sub(r'(?<=[iI])nt','nj',p);p=re.sub(r'(ai|e)nt','enj',p) if p[:4]!='cent' else p;p=re.sub('nR','nn',p)
    p=re.sub('nR','nDR',p)
    p=p.replace('RR','tt');p=re.sub(r'^c(?=[aiueoAIUEO])','s',p);p=re.sub(r'(?<=[aiueoAIUEO])c(?=[aiueoAIUEO])','s',p)
    p=re.sub(r'(?<=[aiueoAIUEO])T(?=[aiueoAIUEO])','D',p);p=re.sub(r'(?<=[aiueoAIUEO])t(?=[aiueoAIUEO])','d',p);p=re.sub(r'(?<=[aiueoAIUEO])p(?=[aiueoAIUEO])','b',p);p=re.sub(r'(?<=[aiueoAIUEO])k(?=[aiueoAIUEO])','g',p)
    p=re.sub('nt','nd',p);p=re.sub('NT','ND',p);p=re.sub('mp','mb',p);p=re.sub('Gk','Gg',p)
    p=re.sub(r'ai$','e',p);p=re.sub(r'(?<=[aiueoAIUEO])([^aiueoAIUEO]+)ai(?=[a-zA-Z])',r'\1e',p)
    return p
def ta_forms(x):
    parts=x.split('~')[0].split('.')
    if len(parts)<2:return None
    r,past=parts[0],parts[1];fl=parts[2] if len(parts)>2 else '';s='s' in fl;n='n' in fl
    pre,b=_last(r);pp,pb=_last(past);j=pre
    if b=='vA':b='varu'
    # written
    if b=='nil':P,F='niRkiR','niRp'
    elif b=='vil':P,F='viRkiR','viRp'
    elif b=='kEL':P,F='kETkiR','kETp'
    elif b=='kAN':P,F='kANkiR','kANp'
    elif b=='iru':P,F='irukkiR','irupp'
    elif s:P,F=b+'kkiR',b+'pp'
    else:P,F=b+'kiR',b+'v'
    if b=='varu':imp='vAruGkaL'
    elif b=='tA':imp,P,F='tAruGkaL','tarukiR','taruv'
    elif b[-1] in 'uU':imp=b[:-1]+'uGkaL'
    elif b in('col','nil','kol','cel','vel','vil'):imp=b+'luGkaL'
    elif b=='koL':imp='koLLuGkaL'
    elif b in('cA','Aku','pAtukA'):imp=''
    elif b in('cey','poy','pey'):imp=b+'yuGkaL'
    elif b[-1] in 'iI' or b.endswith('ai'):imp=b+'yuGkaL'
    elif b[-1]=='a':imp=b+'vuGkaL'
    elif b[-1]=='O':imp=b+'GkaL'
    else:imp=b+'uGkaL'
    inpast=pb.endswith('in') and b[-1]=='u'
    if n:
        W=[P+'atu',(pb[:-1]+'yatu') if inpast else ('Akiyatu' if pb=='An' else pb+'atu'),(b[:-1] if b[-1]=='u' and not s else b)+('kkum' if s else 'yum' if b[-1] in 'iI' or b.endswith('ai') else 'vum' if b[-1]=='a' else 'um')]
        W=[j+w for w in W]+[''];sb=spoken(b)
        base=spoken(b+'X')[:-1];base+='y' if base[-1] in 'ie' and not s else ''
        S=[(base+'kkudu' if s else (base[:-1] if base[-1]=='u' and len(base)>3 else base)+'udu'),('Accu' if pb=='An' else base[:-1]+'uccu' if inpast else spoken(pb+'atu',True)),spoken(W[2].split(' ')[-1])]
        S=[spoken(j) and (spoken(j.strip())+' ' if j else '')+x for x in S] if j else S
        S.append('')
        return W,S,True
    W=[j+P+'En',pp+pb+'En',j+F+'En',j+imp if imp else '']
    if b in IRR_TA:S=list(IRR_TA[b])
    elif b=='koL':  # reflexive helper: -kiTTu
        S=['kkiREn','kkiTTEn','kkuvEn','kkOGga'];q=spoken(j.strip());q=re.sub('k$','',q);q=re.sub('NTu$','NDu',q)
        return W,[q+x for x in S],False
    else:
        sb=spoken(b);base=re.sub('X$','',spoken(b+'X'))   # the u of -uREn drops only after a single D (ODREn); nambuREn, udavuREn keep it
        cut=base[:-1] if base[-1]=='u' and len(re.findall('[aiueoAIUEO]',base))>1 else base
        S=[base+'kkiREn' if s else (cut+'REn' if re.search('[aiueoAIUEO]D$',cut) else base+'REn'),spoken(pb+'En',True) if not inpast else base[:-1]+'unEn',base+('ppEn' if s else 'vEn'),(base+'Gga' if b[-1]=='a' else spoken(imp).replace('GkaL','Gga').replace('GgaL','Gga'))]
    if not imp:S[3]=''
    J=(' '.join(spoken(t) for t in j.split())+' ') if j else ''
    J=re.sub('[kptc] $',' ',J)
    return W,[J+x if x else '' for x in S],False
def te_forms(x):
    a=x.split(',')
    if len(a)!=3 or '-' in a:return None
    h,p,i=a;n=h.endswith('undi')
    if n:
        c=re.sub('undi$','OMdi',h);c=re.sub('tundi$','tUMdi',h) if False else h
        return [re.sub('undi$','undi',h),p,i+'du','']
    d=re.sub('atAnu$','utunnAnu',h) if h.endswith('atAnu') else re.sub('Anu$','unnAnu',h)
    if h=='uNTAnu':d='unnAnu'
    if i.endswith('Ova'):imp=i[:-2]+'MDi'
    elif i.endswith('rA') and (i=='rA' or i[-3] in ' u'):imp=i[:-1]+'aMDi'
    elif i.endswith('tE'):imp=i[:-1]+'eMDi'
    else:imp=i+'MDi'
    return [d,p,h,imp]
def kn_forms(x):
    a=x.split(',')
    if len(a)!=2 or '-' in a:return None
    r,p=a;n=p.endswith('.n');p=p.replace('.n','');v=r[-1]
    st=r[:-1]+'u' if v=='u' else r+'yu'
    if n:return [st+'ttade',p,'','']
    b=r.split(' ')[-1];pre=r[:len(r)-len(b)]
    imp={'baru':'banni','taru':'tanni','iru':'iri','koLLu':'koLLi','nillu':'nilli','tinnu':'tinni'}.get(b) or (b[:-1]+'i' if v=='u' else b+('yiri' if v in 'ei' else 'ri'))
    return [st+'ttiddEne',p,st+'ttEne',pre+imp]
if __name__=='__main__':
    import sys;sys.path.insert(0,'/tmp/claude-0/s/540974363290/scratchpad/work');from drload import rows
    sel=sys.argv[1];c=0
    for f,pos,p in rows():
        if pos!='verb':continue
        x=p[{'ta':1,'te':2,'kn':3}[sel]]
        if x=='-':continue
        r={'ta':ta_forms,'te':te_forms,'kn':kn_forms}[sel](x)
        if r is None:print('??',p[0],x);continue
        if sel=='ta':print(p[0][3:22],'|',' '.join(r[0]),'|',', '.join(r[1]))
        else:print(p[0][3:22],'|',', '.join(r))
