"""Malayalam in the dictionary's Latin letters -> Malayalam script (nilkka -> നിൽക്ക)"""
import re
V=dict(a='അ',ā='ആ',i='ഇ',ī='ഈ',u='ഉ',ū='ഊ',e='എ',ē='ഏ',ai='ഐ',o='ഒ',ō='ഓ',au='ഔ',ŭ='ഉ');M=dict(a='',ā='ാ',i='ി',ī='ീ',u='ു',ū='ൂ',e='െ',ē='േ',ai='ൈ',o='ൊ',ō='ോ',au='ൗ',ŭ='്')
C={'k':'ക','ṅ':'ങ','c':'ച','ñ':'ഞ','ṭ':'ട','ṇ':'ണ','t':'ത','n':'ന','p':'പ','m':'മ','y':'യ','r':'ര','l':'ല','v':'വ','ḻ':'ഴ','r̤':'ഴ','ẓ':'ഴ','ḷ':'ള','ṟ':'റ','ṯ':'റ','ṉ':'ന','g':'ഗ','j':'ജ','ḍ':'ഡ','d':'ദ','b':'ബ','ś':'ശ','ṣ':'ഷ','s':'സ','h':'ഹ','bh':'ഭ','dh':'ധ','gh':'ഘ','kh':'ഖ','ph':'ഫ','th':'ഥ'}
CH={'n':'ൻ','ṇ':'ൺ','l':'ൽ','ḷ':'ൾ','r':'ർ','ṟ':'ർ','m':'ം','ṉ':'ൻ'}
def rom2ml(s):
    s=s.replace('ṟṟ','ṯṯ').replace('nṟ','nṯ');o='';p=None;i=0
    T=[]
    while i<len(s):
        for n in(2,1):
            c=s[i:i+n]
            if len(c)==n and (c in V or c in C):T.append(c);i+=n;break
        else:T.append(s[i]);i+=1
    for j,c in enumerate(T):
        nx=T[j+1] if j+1<len(T) else None
        if c in V:o+=M[c] if p=='C' else V[c];p='V'
        elif c in C:
            if nx in V:o+=C[c]
            elif c in CH and (nx is None or nx not in C or (nx!=c and not(c in('n','ṉ') and nx in('t','ṯ','m','y','v','n')) and not(c=='ṇ' and nx in('ṭ','ṇ','m')) and not(c=='m'))):o+=CH[c]
            else:o+=C[c]+'്'
            p='C' if nx in V else 'X'
        else:o+=c;p=None
    return o
def modern(f,verb=False):
    """dictionary form -> today's spelling: nilkka -> നിൽക്കുക, kaṇṇu -> കണ്ണ്"""
    if verb and f.endswith('kka'):f=re.sub('ekka$','akka',f)[:-1]+'uka'
    f={'ceyka':'ceyyuka','cāka':'cākuka'}.get(f,f)
    o=rom2ml(f)
    if f.endswith('u') and not re.match('^[^aeiouāīūēō]*[aeiou](r|ḻ|r̤|ẓ|ṟ)u$',f) and len(f)>2:o=o[:-1]+'്'
    return o
FIX={'nāṅku':'nālu','iṅṅiṭē':'iṅṅu','āṭṭu':'āṭuka','peṇṭi':'peṇ','ammāyi':'amma'}
if __name__=='__main__':
    import json
    h=json.load(open('../data/dr_hooks.json'));S=sorted({v['ml'][0] for l in h for v in h[l].values() if 'ml' in v});print(len(S));print(' '.join(f'{x}={rom2ml(x)}' for x in S[::3]))
