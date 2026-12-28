"""How a word is read, for people who read Hindi: Latin letters, Devanagari and Malayalam script, from the ASCII spelling used in lex/.
Tamil writes one letter for ka/ga, ta/da, pa/ba, sa/cha; voice() works out which one is said."""
import re
V='aiueoAIUEOx'
VOICED='''patil tUram tEcam tEciya kOpuram kuNTu kuru tinam tairiyam tIpAvaLi tEvi tEvatai pUmi pas putti pATTari pATTil kirAmam kavanam karppiNi kuNam tiTIr tayavuceytu turatirS pUtam palam palavIn pommai
pajAr pOtai tukkam tOcai teyvam pASai puk pEk pEGk pirTj pirEk pAram payam payaGkar pAkki palpu kauravam Tajan ArTar tEWILavu tirAviTa tEkam tAWam tiyAnam pattiramAka jAkkiratai pisi pelT pOrTu peTrUm kiTTAr kAs kEs kAsol kiliT kyAs pAttrUm pAtrUm kUkuL pAcam pirAWti kiLAs* tinacari tuyaram* paTTan pIr pirau pISa* piccai*'''.split()
VOICED=[v for v in VOICED if not v.endswith('*')]
PH={'k':'g','t':'d','p':'b','T':'D','c':'j'}
def _v1(w):
    init=any(w.startswith(v) for v in VOICED);keep_p=w.startswith('etirpAr') or w.startswith('nErk') or w.startswith('palkal')
    s=w.replace('Z','zh').replace('w','n').replace('W','n').replace('zh','Z');o='';i=0
    s=re.sub('nR','nDR',s) if False else s
    while i<len(s):
        c=s[i];p=s[i-1] if i else '';n=s[i+1] if i+1<len(s) else ''
        if c=='R' and n=='R':o+='Tt';i+=2;continue        # alveolar tt
        if c=='R' and p=='n':o+='dr';i+=1;continue
        if c in 'ktpTc':
            if n==c:o+=c+c;i+=2;continue
            if p==c:o+=c
            elif i==0:o+='s' if c=='c' and n in V else PH[c] if init and c in PH else c
            elif p in('G','n','m','N','J') and p:o+=PH[c]
            elif c=='c':o+='s' if (p in V or p in 'rylL') and n in V else 'c'
            elif p in V and n and (n in V or n in 'yrlv'):o+=PH[c]
            elif p in 'yrlLZ' and n in V and not keep_p:o+=PH[c]
            else:o+=c
        else:o+=c
        i+=1
    return o
def voice(src):
    """written Tamil in ASCII -> the same with voiced sounds shown"""
    return ''.join(_v1(w) if re.match('[A-Za-z]',w) else w for w in re.split('([^A-Za-z]+)',src))
def norm(src,lang,written=False):
    s=voice(src) if lang=='ta' and written else src
    return s.replace('zh','Z').replace('W','n').replace('w','n') if lang=='ta' else s
LV=dict(a='a',A='ā',i='i',I='ī',u='u',U='ū',e='e',E='ē',o='o',O='ō',x='ṛ')
LC=dict(G='ng',c='ch',J='ñ',T='ṭ',D='ḍ',N='ṇ',Z='ḻ',L='ḷ',R='ṟ',z='sh',S='ṣ',M='m',H='ḥ',q='ḵ',f='f')
def latin(s):
    s=re.sub('Tt','tt',s);o=''
    s=re.sub('G(?=[kg])','n',s);s=re.sub('J(?=[cj])','n',s);s=re.sub('M(?=[TD])','N',s);s=re.sub('M(?=[kgcjtdn])','n',s)   # before p, b, m, y, r, l, v, s, h it stays m: గ్రామంలో grāmamlō, ಸಿಂಹ simha
    i=0
    while i<len(s):
        c=s[i]
        if c=='c' and s[i+1:i+3]=='ch':o+='cchh';i+=3;continue
        if s[i:i+2]=='cc':o+='cch';i+=2;continue
        if s[i:i+2]=='ch':o+='chh';i+=2;continue
        o+=LV.get(c) or LC.get(c) or c;i+=1
    return o
D_V=dict(a='अ',A='आ',i='इ',I='ई',u='उ',U='ऊ',x='ऋ',e='ऎ',E='ए',ai='ऐ',o='ऒ',O='ओ',au='औ');D_M=dict(a='',A='ा',i='ि',I='ी',u='ु',U='ू',x='ृ',e='ॆ',E='े',ai='ै',o='ॊ',O='ो',au='ौ')
D_C=dict(k='क',kh='ख',g='ग',gh='घ',G='ङ',c='च',ch='छ',j='ज',jh='झ',J='ञ',T='ट',Th='ठ',D='ड',Dh='ढ',N='ण',t='त',th='थ',d='द',dh='ध',n='न',p='प',ph='फ',b='ब',bh='भ',m='म',y='य',r='र',l='ल',v='व',z='श',S='ष',s='स',h='ह',L='ळ',R='ऱ',Z='ऴ',f='फ़',q='ख़')
M_V=dict(a='അ',A='ആ',i='ഇ',I='ഈ',u='ഉ',U='ഊ',x='ഋ',e='എ',E='ഏ',ai='ഐ',o='ഒ',O='ഓ',au='ഔ');M_M=dict(a='',A='ാ',i='ി',I='ീ',u='ു',U='ൂ',x='ൃ',e='െ',E='േ',ai='ൈ',o='ൊ',O='ോ',au='ൗ')
M_C={k:chr(ord(v[0])-0x0900+0x0D00) for k,v in D_C.items()};M_C.update(f='ഫ',q='ഖ',n='ന')
CH=dict(n='ൻ',N='ൺ',l='ൽ',L='ൾ',r='ർ',m='ം')
def _ab(s,C,Vv,Vm,mal):
    s=s.replace('Tt','tt') if not mal else s.replace('Tt','RR');out=''
    for w in re.split('([^A-Za-z]+)',s):
        if not re.match('[A-Za-z]',w):out+=w;continue
        T=[];i=0
        while i<len(w):
            two=w[i:i+2]
            if two in('ai','au') and not (T and False):T.append(('V',two));i+=2;continue
            if two in C and len(two)==2:T.append(('C',two));i+=2;continue
            c=w[i];T.append(('V' if c in Vv else 'M' if c=='M' else 'H' if c=='H' else 'C',c));i+=1
        for j,(k,c) in enumerate(T):
            pk=T[j-1][0] if j else '';nk=T[j+1] if j+1<len(T) else None
            if k=='V':out+=Vm[c] if pk=='C' else Vv[c]
            elif k=='M':out+='ം' if mal else 'ं'
            elif k=='H':out+='ഃ' if mal else 'ः'
            else:
                if mal and c in CH and (nk is None or nk[0]=='C' and c in 'rlL' and nk[1]!=c and nk[1] not in('y','v')):out+=CH[c]
                else:out+=C[c]+('' if nk and nk[0]=='V' else ('്' if mal else '्'))
    return out
def deva(s):return _ab(s,D_C,D_V,D_M,False)
def mlym(s):return _ab(s,M_C,M_V,M_M,True)
if __name__=='__main__':
    import json,sys
    d=json.load(open('../data/dr_lists.json'))
    from dr_forms import ta_forms
    for x in d['ta'][::13]:
        s=x['src'].split('~')[0].split('.')[0];v=norm(s,'ta',True);print(s,latin(v),deva(v),mlym(v),end=' | ')
    print()
    for l in('te','kn'):
        for x in d[l][::40]:
            v=norm(x['src'].split(',')[0],l);print(v,latin(v),deva(v),mlym(v),end=' | ')
        print()
