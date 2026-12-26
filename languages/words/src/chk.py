import glob,make_dr
C=make_dr.CONV;bad=0
for f in sorted(glob.glob('sent/dr*.txt')):
  for i,l in enumerate(open(f),1):
    p=l.rstrip('\n').split('|')
    if not l.strip() or l[0]=='#':continue
    if len(p)!=4 or any(ord(c)>126 for c in l.strip()): print(f,i,len(p),l[:90]);bad+=1;continue
    try:
      for x in p[1].split('~'):
        if x!='-':C['ta'](x)
      for L,x in(('te',p[2]),('kn',p[3])):
        if x!='-':C[L](x)
      if p[1]!='-' and len(p[1].split('~'))!=2:print(f,i,'tilde',p[1])
    except Exception as e: print(f,i,e);bad+=1
print('bad',bad)
