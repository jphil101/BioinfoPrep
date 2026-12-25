"""word counts from running text, for the coverage figures (Tamil and Telugu: film subtitles; Kannada: read-aloud news sentences)"""
import re,collections
from pathlib import Path
import os,csv
ROOT=Path(os.environ.get('FREQ','/home/user/hermitdave/frequencywords/content/2018'));FL=Path(os.environ.get('FLEURS','/tmp/claude-0/s/540974363290/scratchpad/fl'))
def counts(l):
    c=collections.Counter()
    f=ROOT/l/f'{l}_full.txt'
    if l!='kn' and f.exists():
        for ln in open(f):
            a=ln.split()
            if len(a)==2 and ord(a[0][0])>0xB00:c[a[0].replace('\u200c','').replace('\u200d','')]+=int(a[1])
        return c
    for p in (FL/f'{l}_in').glob('*.tsv'):
        for ln in open(p,encoding='utf-8'):c.update(re.findall('[\u0c80-\u0cff]+',ln.split('\t')[2].replace('\u200c','').replace('\u200d','')))
    return c
