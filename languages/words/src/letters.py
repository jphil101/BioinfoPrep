"""Letter cards for Tamil, Telugu and Kannada. Twins come from the shared layout of the Unicode blocks (same place = same letter historically and in sound);
"look" tips were written while looking at the rendered glyphs."""
SND=dict(zip('ക ഖ ഗ ഘ ങ ച ഛ ജ ഝ ഞ ട ഠ ഡ ഢ ണ ത ഥ ദ ധ ന പ ഫ ബ ഭ മ യ ര റ ല ള ഴ വ ശ ഷ സ ഹ'.split(),
 'ka kha ga gha nga cha chha ja jha nya ṭa ṭha ḍa ḍha ṇa ta tha da dha na pa pha ba bha ma ya ra ṟa la ḷa ḻa va sha ṣa sa ha'.split()))
VS=dict(zip('അ ആ ഇ ഈ ഉ ഊ ഋ എ ഏ ഐ ഒ ഓ ഔ'.split(),['a (as in about)','ā (long: father)','i (sit)','ī (long: see)','u (put)','ū (long: food)','ru (Hindi ऋ)','e (short: met)','ē (long: may)','ai (as in my)','o (short)','ō (long: go)','au (as in now)']))
BASE={'ta':0x0B80,'te':0x0C00,'kn':0x0C80};ML=0x0D00;DV=0x0900
def tw(cp,lg):
    """Malayalam and Hindi letters at the same place of the block"""
    o=cp-BASE[lg];return [[chr(ML+o),'Malayalam'],[chr(DV+o),'Hindi']]
TA_SND={'க':'ka; ga between vowels and after ங்','ங':'nga','ச':'sa at the start; cha when doubled; ja after ஞ்','ஞ':'nya','ட':'ṭa when doubled; ḍa between vowels and after ண்','ண':'ṇa (tongue curled back)','த':'ta (tongue on teeth); da between vowels and after ந்','ந':'na (start of a word, and before த)','ப':'pa; ba between vowels and after ம்','ம':'ma','ய':'ya','ர':'ra','ல':'la','வ':'va','ழ':'ḻa, written zh: the last sound of Tamizh','ள':'ḷa (tongue curled back)','ற':'ra, a little harder; ற்ற is tta, ன்ற is ndra','ன':'na (middle and end of a word)','ஜ':'ja','ஷ':'ṣa (sh)','ஸ':'sa','ஹ':'ha'}
TIP={'ta':{'ப':'An open box: left wall, floor, right wall, no roof.','ய':'Like ப with one more stroke inside, on the left.','ட':'Only one wall and a floor: ப without its right side.','ம':'Closed: the right side curls into a loop. ழ is the same with a tail below.','ழ':'Like ம with a tail hanging below the line. The curl hangs down; the tongue curls up.','ல':'Loop on the left, open curve on the right.','வ':'Loop on the left like ல, but the right side is a straight wall that closes the box.','ன':'One loop inside. Its big brother ண has two.','ண':'Two loops inside; ன has one.','ள':'A loop, then two straight legs.','ர':'Two posts and a roof; a small tail slants down to the left.','ற':'Two arches, and a long tail that sweeps back underneath.','ந':'Starts with a square corner. த starts with a loop.','த':'Starts with a loop. ந starts with a square corner.','க':'Has a loop on the right. ச ends in a flat arm.','ச':'Ends in a flat arm. க has a loop there.','ஏ':'எ with a slash at its foot: longer letter, longer sound.','ஓ':'ஒ whose lower end closes into a loop: longer sound.','ஒ':'The lower end stays open. In ஓ it closes.','எ':'No slash at the foot. ஏ has one.'},
'te':{'ప':'వ with its tick floating free.','స':'Looks like న with the tick floating free.','వ':'The tick is joined to the bowl. In ప it floats free.','న':'The tick is joined. In స it floats free.','మ':'వ with one more curl on the right.','ష':'ప with an extra stroke at the bottom right. Hindi ष is also प with a stroke added.','ఛ':'చ with a small stem below: the stem adds breath.','ఢ':'డ with a small stem below: the stem adds breath.','ధ':'ద with a small stem below: the stem adds breath.','భ':'బ with a tick and a small stem below: the stem adds breath.','ఫ':'ప with a small stem below: the stem adds breath.','ఘ':'A stem below, as in the other breathy letters.','థ':'ధ with a dot inside.','ఠ':'A circle with a dot inside and no stem.','బ':'No tick on top. భ has a tick and a stem.','అ':'The right side is one smooth curve. In ఆ it has a pinch, like a 3.','ఆ':'అ with a pinch on the right side, like a 3: longer sound.','ఏ':'ఎ with an extra hook on top: longer sound.','ఉ':'One tick on top. ఊ has two.','ఊ':'Two ticks on top and an extra curl at the right: longer sound.','ఓ':'ఒ with a hook on top: longer sound.'},
'kn':{'ಪ':'A dot-like curl sits inside. ವ is empty inside.','ಸ':'A dot-like curl sits inside. ನ is empty inside.','ವ':'Empty inside. ಪ has a curl inside.','ನ':'Empty inside. ಸ has a curl inside.','ಮ':'ವ with one more curl on the right.','ಷ':'ಪ with a slash through it. Hindi ष is also प with a stroke added.','ಛ':'ಚ with a small stem below: the stem adds breath.','ಢ':'ಡ with a small stem below: the stem adds breath.','ಧ':'ದ with a small stem below: the stem adds breath.','ಭ':'A flat line on top and a stem below; ಬ has neither.','ಫ':'ಪ with a small stem below: the stem adds breath.','ಘ':'A stem below, as in the other breathy letters.','ಥ':'ಧ with a dot inside.','ಠ':'A circle with a dot inside and no stem.','ಬ':'No flat line on top. ಭ has one, and a stem.','ಅ':'The right side is one smooth curve. In ಆ it has a pinch, like a 3.','ಆ':'ಅ with a pinch on the right side, like a 3: longer sound.','ಏ':'ಎ with a dip at the top: longer sound.','ಓ':'ಒ with a hook on top: longer sound.','ಊ':'ಉ whose end rolls into a curl: longer sound.'}}
SIGNS=[(0x3E,'ā'),(0x3F,'i'),(0x40,'ī'),(0x41,'u'),(0x42,'ū'),(0x43,'ru'),(0x46,'e (short)'),(0x47,'ē (long)'),(0x48,'ai'),(0x4A,'o (short)'),(0x4B,'ō (long)'),(0x4C,'au')]

# ---- builder
import re,hashlib
from collections import OrderedDict
MLV='അആഇഈഉഊഋഎഏഐഒഓഔ'
BR=dict(zip(MLV,[0x11005,0x11006,0x11007,0x11008,0x11009,0x1100A,0x1100B,0x1100F,0x1100F,0x11010,0x11011,0x11011,0x11012]));BR.update({c:0x11013+i for i,c in enumerate('കഖഗഘങചഛജഝഞടഠഡഢണതഥദധനപഫബഭമയരലവശഷസഹ')})
SET=dict(v='vowel',c='consonant',g='letter for borrowed words',s='vowel-sign',u='u-sign',d='doubled',j='joined')
VOW=dict(ta='அஆஇஈஉஊஎஏஐஒஓஔ',te='అఆఇఈఉఊఋఎఏఐఒఓఔ',kn='ಅಆಇಈಉಊಋಎಏಐಒಓಔ')
CON=dict(ta='கஙசஞடணதநபமயரலவழளறன',te='కఖగఘచఛజఝటఠడఢణతథదధనపఫబభమయరలవశషసహళ',kn='ಕಖಗಘಚಛಜಝಟಠಡಢಣತಥದಧನಪಫಬಭಮಯರಲವಶಷಸಹಳ')
VIR=dict(ta='்',te='్',kn='್');AM=dict(te='ం',kn='ಂ');KA=dict(ta='க',te='క',kn='ಕ')
def ml(c,l):return chr(ML+ord(c)-BASE[l])
def ex(W,test,used):
    """example: the most common word that shows the letter"""
    for free in(True,False):
        for i,w in enumerate(W):
            if ' ' in w['w'] or len(w['w'])>9 or (free and w['w'] in used):continue
            if test(w['w']):used.add(w['w']);return w
def make(l,W):
    out=[];jobs=[];used=set();V=VIR[l]
    def add(c,s,tw,w,tip,st,say=None):
        e=OrderedDict(c=c,s=s,tw=tw,w='',tip=tip,set=st)
        if w:e['w']=f'{w["w"]} <small>{w["r"]} · {w["g"].split(";")[0]}</small>'
        t=(say or c)+'.'+(f' {w["w"]}.' if w else '');e['a']='l'+hashlib.md5(t.encode()).hexdigest()[:8];jobs.append([e['a'],t,0,.85]);out.append(e)
    def twins(c):
        m=ml(c,l);r=tw(ord(c),l)
        if m in 'ഴളറ' or m not in BR:r=[x for x in r if x[1]!='Hindi' or m in 'ള']
        return r+([[chr(BR[m]),'Brahmi, about 250 BCE']] if m in BR and m not in 'എഒ' else [])
    sg=lambda c,x:lambda w:x in w
    for c in VOW[l]:add(c,VS[ml(c,l)],twins(c),ex(W,lambda w:w[0]==c,used),TIP[l].get(c,''),SET['v'])
    if l=='ta':
        for c in CON[l]:
            r=twins(c)
            if c in 'ற':r=[[ml(c,l),'Malayalam']]
            if c=='ன':r=[['ന','Malayalam: same sound, written like ந']]
            if c=='ழ':r=[['ഴ','Malayalam']]
            i=c in 'கசஞதநபமயவ';add(c,TA_SND[c],r,ex(W,(lambda w:w[0]==c) if i else (lambda w:c in w and (len(w)==w.find(c)+1 or w[w.find(c)+1] not in VIR['ta'])),used) or ex(W,lambda w:c in w,used),TIP[l].get(c,''),SET['c'])
        for c in 'ஜஷஸஹ':add(c,TA_SND[c]+'; only in borrowed words',twins(c),ex(W,lambda w:c in w,used),'',SET['g'])
        add('க்','k: the dot (puḷḷi) removes the built-in a',[['ക്','Malayalam'],['क्','Hindi']],ex(W,lambda w:'க்' in w,used),'A dot on top means: no vowel here.',SET['s'],'க்')
    else:
        for c in CON[l]:
            s=SND[ml(c,l)]
            if c in 'చಚ':s='cha (as in church)'
            if c in 'ఛಛ':s='chha (with breath)'
            if c in 'శಶ':s='śa (soft sh)'
            if c in 'షಷ':s='ṣa (sh)'
            add(c,s,twins(c),ex(W,lambda w:w[0]==c,used) or ex(W,lambda w:c in w,used),TIP[l].get(c,''),SET['c'])
        m=AM[l];add('ಂ' if 0 else KA[l]+m,'a nasal: n or m, whichever fits the next letter',[['കം','Malayalam'],['कं','Hindi']],ex(W,lambda w:m in w[:-1],used),'A small circle on the line.',SET['s'])
        add(KA[l]+V,'k: this mark removes the built-in a',[['ക്','Malayalam'],['क्','Hindi']],None,'No vowel here.',SET['s'],KA[l]+V)
    for o,s in SIGNS:
        if l=='ta' and o==0x43:continue
        k=chr(BASE[l]+o);dv=chr(DV+o) if o not in(0x46,0x4A) else None
        tip={('ta',0x46):'Written before the letter, said after it. Malayalam does the same.',('ta',0x47):'Written before the letter, said after it.',('ta',0x48):'Written before the letter, said after it.',('ta',0x4A):'Two parts: one before the letter, one after.',('ta',0x4B):'Two parts: one before the letter, one after.'}.get((l,o),'')
        r=[['ക'+chr(ML+o) if o!=0x4C else 'കൗ','Malayalam']]+([['क'+dv,'Hindi']] if dv else [])
        add(KA[l]+k,'k + '+s,r,ex(W,lambda w:k in w,used),tip,SET['s'])
    if l=='ta':
        G=[('கு ரு','A loop is added below or at the end; learn these two whole.',''),('சு பு யு வு','A straight line drops down at the right.',''),('டு மு ழு ளு','The last stroke curls round the letter.',''),('து நு லு று னு ணு','The end swings down and up into a tall hook.','')]
        for g,tip,_ in G:
            for x in g.split():add(x,TA_SND[x[0]].split(';')[0].split('a')[0].split(' ')[0]+'u',[[x[0]+'ூ','the long one: ū'],[x[0],'without u']],ex(W,lambda w:x in w,used),tip+' The long ū (beside it) adds one more stroke.',SET['u'])
    else:
        big=CON[l];P=lambda s:[(a,a) for a in s]
        sm={'te':'కచటడణతదనపబమయలవసళ','kn':'ಕಚಟಡಣತದನಪಬಮಯಲವಸಳ'}[l]
        odd={'te':'తనమయలర','kn':'ತನಮಯಲರ'}[l]
        for a in sm:
            r=SND[ml(a,l)];r='cha' if r=='cha' else r
            add(a+V+a,('ch' if r=='cha' else r[:-1])+r,[[a,'on the line'],[a,'hangs below']],ex(W,lambda w:a+V+a in w,used),'The second letter hangs below in its own shape: learn this one whole.' if a in odd else 'The second letter hangs below, small.',SET['d'])
        J={'te':'క్ర ప్ర త్ర స్త స్య న్య త్య క్ష ష్ట జ్ఞ స్థ ద్య ర్మ','kn':'ಕ್ರ ಪ್ರ ತ್ರ ಸ್ತ ಸ್ಯ ನ್ಯ ತ್ಯ ಕ್ಷ ಷ್ಟ ಜ್ಞ ಸ್ಥ ದ್ಯ ರ್ಮ'}[l]
        for x in J.split():
            a,b=x[0],x[2];tip='Top letter first, then the one below.'
            if l=='kn' and a=='ರ':tip='Kannada writes this r after the letter, as a small hook at the end, but it is said first.'
            if b in 'రರ':tip='r hangs below as a curve that wraps round the letter.'
            if b in 'యಯ':tip='y hangs below as a long tail at the right.'
            s={'జ్ఞ':'gnya','ಜ್ಞ':'gnya'}.get(x) or SND[ml(a,l)][:-1]+SND[ml(b,l)]
            add(x,s,[[a,'said first'],[b,'said second']],ex(W,lambda w:x in w,used),tip,SET['j'])
    return out,jobs
if __name__=='__main__':
    import json,sys
    from pathlib import Path
    D=Path(__file__).resolve().parent.parent/'data'
    for l in('ta','te','kn'):
        d=json.load(open(D/f'{l}.json'));L,J=make(l,d['words']);d['letters']=L;json.dump(d,open(D/f'{l}.json','w'),ensure_ascii=False,separators=(',',':'))
        print(l,len(L),'letters; without example:',[e['c'] for e in L if not e['w']])
        for e in L:print('  ',e['c'],'|',e['s'],'|',' '.join(x[0]+'='+x[1] for x in e['tw']),'|',re.sub('<.*?>','',e['w']),'|',e['tip'],'|',e['set'])
        if len(sys.argv)>1:json.dump(J,open(Path(sys.argv[1])/f'{l}_letter_jobs.json','w'),ensure_ascii=False)
