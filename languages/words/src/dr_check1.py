import sys;sys.path.insert(0,'/home/user/BioinfoPrep/languages/words/src');from translit import *
for l in open('/home/user/BioinfoPrep/languages/words/src/lex/dr_verbs.txt'):
    if '|' in l:
        g,a,b,c=l.strip().split('|');print(g,tamil(a.split('.')[0]) if a!='-' else '-',telugu(b) if b!='-' else '-',kannada(c) if c!='-' else '-',sep=' | ')
