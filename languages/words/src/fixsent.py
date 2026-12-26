"""small mechanical repairs in sent/dr*.txt (run after editing)"""
import re,glob
for f in glob.glob('sent/dr*.txt'):
    o=[]
    for l in open(f):
        p=l.rstrip('\n').split('|')
        if len(p)==4:
            t=p[1];t=re.sub('M(?=[dt])','n',t);t=re.sub('M(?=[pb])','m',t);t=re.sub('M(?=[kg])','G',t);t=re.sub('M(?=[cj])','n',t);t=t.replace('M','m');p[1]=t
        o.append('|'.join(p))
    open(f,'w').write('\n'.join(o)+'\n')
for f in glob.glob('sent/dr*.txt'):
    o=[]
    for l in open(f):
        p=l.rstrip('\n').split('|')
        if len(p)==4:
            t=p[1]
            t=re.sub(r'(?<![A-Za-z])njA','JA',t);t=re.sub(r'(kalai|iLai|kavi|vazhakkaRi|kale)nja',r'\1Ja',t);t=t.replace('aRinja','aRiJa')
            p[1]=t
        o.append('|'.join(p))
    open(f,'w').write('\n'.join(o)+'\n')
