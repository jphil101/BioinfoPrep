"""spoken Tamil: write the r of the written word (R where the book spelling has it), as people do when they text"""
import re,glob
LEX={'vayaru':'vayiRu','keNaru':'keNaRu','kayaru':'kayiRu','sOru':'sORu','kAykari':'kAykaRi','parave':'paRave','erumbu':'eRumbu','porAme':'poRAme','porume':'poRume','muyarci':'muyaRci','terame':'teRame','kore':'koRe','aruvaDe':'aRuvaDe','sEru':'sERu','pAre':'pARe','ErpADu':'ERpADu','korancadu':'koRanjadu','kUDapporandavaGka':'kUDapoRandavaGka','kari':'kaRi'}
for f in glob.glob('lex/dr*.txt'):
    t=open(f).read();n=re.sub(r'~([^|,;\s.]+)',lambda m:'~'+LEX.get(m[1],m[1]),t)
    if n!=t:open(f,'w').write(n);print(f)
W=[(r'ur(AGga|AGgaLA|An|Aru|A|IGga|IGgaLA|En|Om|E|adukku|adukkAga|adu|a|e|iyA)\b',r'uR\1'),(r'(?<=[aeiouAEIOUr])rad(u|ukku|ukkAga)\b',r'Rad\1'),(r'rR',r'rR'),
 (r'\bAru\b(?= (ODudu|Ure|romba|pakk|maNi|mAsam|mAdam|nAL))','ARu'),(r'\bnUru\b','nURu'),(r'(iruw|aiw|toNN|oru |erun|ain)Uru\b',r'\1URu'),(r'\berakku\b','eRakku'),(r'\beraGg','eRaGg'),(r'\bErum','ERum'),(r'\bErun','ERun'),(r'\bmAri(DuccU?|yirukku|Duccu)','mARi\\1'),
 (r'\bverupp','veRupp'),(r'\bverukk','veRukk'),(r'\bmarand','maRand'),(r'\bmare(kk|nj|cc|yudu)',r'maRe\1'),(r'\bkor(enj|anj|aikk|avu)',r'koR\1'),(r'\btor(akkum|and|akka|a)\b',r'toR\1'),(r'\btorand','toRand'),(r'\btorannGga','toRaGga'),
 (r'\bporand','poRand'),(r'\bporume','poRume'),(r'\bporuppu\b','poRuppu'),(r'\b[tT]oRatt','toratt'),(r'\bmore\b(?! vEN)','moRe'),(r'\bmoreccu','moReccu'),(r'\bpAre','pARe'),(r'\barive\b','aRive'),(r'\barivu','aRivu'),(r'\berumbu','eRumbu'),(r'\bvayaru','vayiRu'),(r'\bvayare','vayiRe'),
 (r'\bverag','veRag'),(r'\bterame','teRame'),(r'\btiran\b','tiRan'),(r'\bvarume','vaRume'),(r'\bnarukku','naRukku'),(r'\barundu','aRundu'),(r'\bporila','poRila'),(r'\btUkki eri\b','tUkki eRi'),(r'kiTTe eri\b','kiTTe eRi'),(r'eNNela varu\b','eNNela vaRu'),(r'modalla sIragatte varu\b','modalla sIragatte vaRu'),(r'\bpUrA sEru\b','pUrA sERu'),
 (r'\btavari\b','tavaRi'),(r'\boreyudu','oReyudu'),(r'\bvEra\b','vERa'),(r'\bvevvEra','vevvERa'),(r'\bErpADu','ERpADu'),(r'\biyarke','iyaRke'),(r'\bseyarke','seyaRke'),(r'\bpayirci','payiRci'),(r'\bmuyarci','muyaRci'),(r'\bparave','paRave'),(r'\bkeNaru','keNaRu'),(r'\bkayaru','kayiRu'),(r'\bsOru','sORu'),(r'\bkAykari','kAykaRi'),(r'\bporAme','poRAme'),(r'\baruvaDe','aRuvaDe'),(r'\bkAttu irunduccu','kAttu irunduccu'),
 (r'\bstrOG(g?)(?=[nA ]|$)',r'sTrAG\1'),(r'Ukkappa Duttun','UkkappaDuttun'),(r'\bsoNNA\b','sonnA'),(r'\bsituvEsanla','siccuvESanla'),(r'\bsAmAnGgaLe\b','sAmAne'),(r'\bpaDaGga iLanjarGga mEla','paDaGga iLaiJar mEla'),(r'\bvAzhepazha','vAzhappazha'),(r'\bkuLu kAttu','jillunnu kAttu'),(r'\bgyAs\b','kEs'),(r'\bpona\b','pOna'),(r'\bseyAGga','senjAGga'),(r'\bseyAru\b','senjAru'),(r'\bkolekkudu','korekkudu'),(r'anbuGgura\b','anbuGguRa'),(r'\bnozhayaRadukku','nozhayaRadukku')]
for f in sorted(glob.glob('sent/dr*.txt')):
    o=[]
    for l in open(f):
        p=l.rstrip('\n').split('|')
        if len(p)==4 and '~' in p[1]:
            a,b=p[1].split('~')
            for x,y in W:b=re.sub(x,y,b)
            p[1]=a+'~'+b
        o.append('|'.join(p))
    open(f,'w').write('\n'.join(o)+'\n')
