"""Compact ASCII romanisation -> Tamil / Telugu / Kannada script, plus reader-friendly romanisation and Devanagari."""
import re
V=['au','ai','aa','A','I','U','E','O','a','i','u','e','o','x']
TA_V=dict(a='அ',A='ஆ',i='இ',I='ஈ',u='உ',U='ஊ',e='எ',E='ஏ',ai='ஐ',o='ஒ',O='ஓ',au='ஔ');TA_M=dict(a='',A='ா',i='ி',I='ீ',u='ு',U='ூ',e='ெ',E='ே',ai='ை',o='ொ',O='ோ',au='ௌ')
TA_C=dict(k='க',g='க',G='ங',c='ச',J='ஞ',T='ட',D='ட',N='ண',t='த',d='த',w='ந',W='ன',p='ப',b='ப',m='ம',y='ய',r='ர',l='ல',v='வ',Z='ழ',zh='ழ',L='ள',R='ற',j='ஜ',S='ஷ',s='ஸ',h='ஹ',f='ஃப',q='ஃ')
TE_V=dict(a='అ',A='ఆ',i='ఇ',I='ఈ',u='ఉ',U='ఊ',x='ఋ',e='ఎ',E='ఏ',ai='ఐ',o='ఒ',O='ఓ',au='ఔ');TE_M=dict(a='',A='ా',i='ి',I='ీ',u='ు',U='ూ',x='ృ',e='ె',E='ే',ai='ై',o='ొ',O='ో',au='ౌ')
C2=['kh','gh','ch','jh','Th','Dh','th','dh','ph','bh']
TE_C=dict(k='క',kh='ఖ',g='గ',gh='ఘ',G='ఙ',c='చ',ch='ఛ',j='జ',jh='ఝ',J='ఞ',T='ట',Th='ఠ',D='డ',Dh='ఢ',N='ణ',t='త',th='థ',d='ద',dh='ధ',n='న',p='ప',ph='ఫ',b='బ',bh='భ',m='మ',y='య',r='ర',l='ల',v='వ',z='శ',S='ష',s='స',h='హ',L='ళ',R='ఱ')
def toks(w,ta=False):
    out=[];i=0
    while i<len(w):
        for n in (2,1):
            c=w[i:i+n]
            if len(c)<n:continue
            if c in V and c!='aa' and not(ta and c=='x'):out.append(('V',c));break
            if ta and c in TA_C or ta and c in('n',):out.append(('C',c));break
            if not ta and c in TE_C:out.append(('C',c));break
            if not ta and c in('M','H'):out.append((c,c));break
            if n==1:out.append(('X',c))
        i+=len(c) if len(c)==n else 1
    return out
def tamil(s):
    r=[]
    for w in re.split(r'([^A-Za-z]+)',s):
        if not re.match('[A-Za-z]',w):r.append(w);continue
        T=toks(w,True);o='';p=None
        for j,(k,c) in enumerate(T):
            nx=T[j+1] if j+1<len(T) else None
            if k=='V':o+=TA_M[c] if p=='C' else TA_V[c]
            elif k=='C':
                if c=='n':g='ந' if j==0 or (nx and nx[0]=='C' and nx[1] in('t','d')) else 'ஞ' if nx and nx[1] in('c','j') and nx[0]=='C' else 'ன'
                elif c=='j' and j and T[j-1] in(('C','n'),('C','J')):g='ச'
                elif c=='s' and nx and (nx[0]=='V' or nx==('C','s')) and (j==0 or T[j-1][0]=='V' or T[j-1]==('C','s')):g='ச'   # spoken forms are written the usual way: சாப்பிடு, not ஸாப்பிடு
                elif c=='s' and j and T[j-1]==('C','s'):g='ச'
                else:g=TA_C[c]
                o+=g+('' if nx and nx[0]=='V' else '' if c=='q' else '்')
            else:raise ValueError((s,c))
            p=k
        r.append(o)
    return ''.join(r)
HOM=set('k kh g gh c ch j jh T Th D Dh t th d dh p ph b bh'.split())
def telugu(s):
    r=[]
    for w in re.split(r'([^A-Za-z]+)',s):
        if not re.match('[A-Za-z]',w):r.append(w);continue
        T=toks(w);o='';p=None
        for j,(k,c) in enumerate(T):
            nx=T[j+1] if j+1<len(T) else None
            if k=='V':o+=TE_M[c] if p=='C' else TE_V[c]
            elif k=='M':o+='ం'
            elif k=='H':o+='ః'
            elif k=='C':
                if c in('n','N','m','G','J') and nx and nx[0]=='C' and nx[1] in HOM and (c=='m')==(nx[1] in('p','ph','b','bh')):o+='ం';k='M'
                else:o+=TE_C[c]+('' if nx and nx[0]=='V' else '్')
            else:raise ValueError((s,c))
            p=k
        r.append(o)
    return ''.join(r)
def kannada(s):return ''.join(chr(ord(c)+0x80) if 0xC00<=ord(c)<=0xC7F else c for c in telugu(s))
