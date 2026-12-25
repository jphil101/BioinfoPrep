"""Re-voice every German clip whose automatic pronunciation is wrong (eSpeak errors found by reading its phonemes for all words).
usage: de_say.py <voices dir> <out dir> jobs.json...    jobs: [[name,text,voice,sid,speed]]    (needs espeak-ng, onnxruntime, soundfile)"""
import re,sys,json,glob,os,subprocess,unicodedata,multiprocessing as mp
FIX='''
vˈoːvoːn>voːfˈɔn vˈoːfyːɾ>voːfˈyːɾ vˈoːtsuː>voːtsˈuː vˈoːrʊm>voːrˈʊm vˈoːryːbɜ>voːrˈyːbɜ zˈoːviːl>zoːfˈiːl nˈɛɾvøːs>nɛɾvˈøːs ɪɾɡˈɛndvoː>ˈɪɾɡəntvoː
ˈɪɾɡəndvˌɑːs>ˈɪɾɡəntvˌas ɛtvɑːs>ɛtvas hˈiːɾhɜ>hˈiːɾheːɾ hˈɪntɜhɜ>hɪntɜhˈeːɾ ^hˈaɪ$>hˈɛɪ mˈœɡlɪçɜ>mˈøːklɪçɜ dˈɛɾjeːnˌɪɡə>dˈeːɾjeːnˌɪɡə dɛɾzˈɛlb>deːɾzˈɛlb jˈeːdɔx>jeːdˈɔx
tsuːmˈaxən>tsˈuːmˌaxən tsuːkˈ(ʊ|y)nft>tsˈuːk\\1nft tsuːfˈ(a|ɛ)l>tsˈuːf\\1l tsuːʃtˈɛnd>tsˈuːʃtɛnd tsuːʃtˈɪmən>tsˈuːʃtɪmən tsuːlˈasən>tsˈuːlasən tsuːhˈøːrən>tsˈuːhøːrən tsuːzˈɛtslɪç>tsˈuːzɛtslɪç
tsˈuːɡeːˌœɾt>tsˈuːɡəhˌøːɾt tsˈuːɡɛstˌɪmt>tsˈuːɡəʃtˌɪmt tsˈuːɡeːɡˌeːbən>tsˈuːɡəɡˌeːbən ʊmɡˈeːˌən>ˈʊmɡˌeːən ʊmɡˈeːbɾaxt>ˈʊmɡəbɾˌaxt dɔlˈɑːɾ>dˈɔlaɾ hˈɪŋeːən>hˈɪnɡˌeːən
ˌʊntɜlˈɑːɡən>ˈʊntɜlˌɑːɡən hˌɪntɜɡɾˈʊnt>hˈɪntɜɡɾˌʊnt hˌɪntɜɡɾˈyndə>hˈɪntɜɡɾˌyndə kˈɑpiːtˌɛːn>kapiːtˈɛːn tˈoːiːlˌɛtə>toalˈɛtə tˌoːiːlˈɛtən>toalˈɛtən tsˈiːɡarˌɛtə>tsiːɡarˈɛtə
kˈɑtastɾˌoːfə>katastɾˈoːfə klˈɑmɔtən>klamˈɔtən lˈɔsvɜdən>lˈoːsvˌeːɾdən lˈɔsɡeːən>lˈoːsɡˌeːən lˈɔsɡeːɡˌaŋən>lˈoːsɡəɡˌaŋən lˈɔsɡeːvˌɔɾdən>lˈoːsɡəvˌɔɾdən
poːliːtˈiːkɜ>poːlˈiːtɪkɜ mˈɪtˌaɪnandɜ>mɪtaɪnˈandɜ ˈaʊsaɪnˌandɜ>aʊsaɪnˈandɜ ˈiːdɪˌoːt>iːdjˈoːt kɾˈeːdɪtk>kɾeːdˈiːtk ɡeːɡənvˈaɾt>ɡˈeːɡənvaɾt ɡeːɡənzˈaɪtɪç>ɡˈeːɡənzaɪtɪç
dˈɑːaɪm>dahˈaɪm vˈøːɡəl>fˈøːɡəl mˈoːntɑːkə>mˈoːntɑːɡə ʃpˈɑtsiːɾɡˌaŋ>ʃpatsˈiːɾɡˌaŋ rˌeːɡənbˈoːɡən>rˈeːɡənbˌoːɡən lˌiːblɪŋstˈiːɾ>lˈiːblɪŋstˌiːɾ hˈɔlt(ə?)$>hˈoːlt\\1
ɡˈɛnɛɾft>ɡənˈɛɾft zˈoːlaŋə>zoːlˈaŋə ɡˈɑːns>ɡˈans flˈuːɡhɑːfən>flˈuːkhɑːfən dʒˈɒb>dʒˈɔp pˈɑːti>pˈɑːɾti dˈeɪt>dˈɛɪt dˈɑːtəs>dˈɛɪts hˈandyːs>hˈɛndiːs hˈɔbyːs>hˈɔbiːs pˈaɾtyːs>pˈɑːɾtiːs
bˈeɪbiz>bˈeɪbiːs iːmz>iːms eɪlz>eɪls zˈoːviːzˌoː>zoːviːzˈoː vˈoːandɜs>voːˈandɜs ^dˈɛɾ$>dˈeːɾ ^ˈɛɾ$>ˈeːɾ vˈɛɾdən>vˈeːɾdən vˈɛɾt$>vˈeːɾt vˈɛɾtə$>vˈeːɾtə
dɾˈɑːn>dɾˈan ^rˈɑːn$>rˈan ^dɾˈiːn$>dɾˈɪn ^fˈɑːn(s?)$>fˈɛn\\1 hˈoːtəl>hoːtˈɛl kˈɑpʊt>kapˈʊt ^ˈaʊɡʊst>aʊɡˈʊst blˈʊmə>blˈuːmə lˈɑboːɾ>labˈoːɾ pˈiːloːt>piːlˈoːt mˈoːnstɜ>mˈɔnstɜ
kˈuːɾs>kˈʊɾs dˈuːɾst>dˈʊɾst vˈuːɾst>vˈʊɾst rˈɛɡn>rˈeːɡn hˈanttˌʊx>hˈanttˌuːx ʃpˈɑnɪʃ>ʃpˈɑːnɪʃ dˈɑtuːm>dˈɑːtʊm nˈaxhɜ>naxhˈeːɾ ^ˈatmə>ˈɑːtmə ɡəbˈʊɾt>ɡəbˈuːɾt ɡəhˌɔlt$>ɡəhˌoːlt dʒˈɔpz>dʒˈɔps ɡəˈatmə>ɡəˈɑːtmə
(?<!v)(?<!vˈ)([ˈˌ]?)œɾt>\\1øːɾt ʃp(ˈ|ˌ)aɾt>ʃp\\1ɑːɾt ʃp(ˈ|ˌ)yɾt>ʃp\\1yːɾt kl(ˈ|ˌ)ɛɾt>kl\\1ɛːɾt l(ˈ|ˌ)œst>l\\1øːst ^lˈɛt$>lˈɛːt ʃ(ˈ|ˌ)ɛmt>ʃ\\1ɛːmt pl(ˈ|ˌ)ant>pl\\1ɑːnt ɡˈaɪɾt>ɡəˈɪɾt ɡˈəvɔlt>ɡəvˈɔlt
'''
R=[(re.compile(a),b.replace('\\\\','\\')) for a,b in (x.split('>') for x in FIX.split())]
NOUN=[(re.compile('ˌʊntɜʃˈiː'),'ˈʊntɜʃˌiː'),(re.compile('ˌʊntɜrˈɪçt'),'ˈʊntɜrˌɪçt')]
def ipa(t):
    o=[]
    for part in re.split(r'(?<=[.!?,;:])\s+',t.strip()):
        m=re.match(r'^(.*?)([.!?,;:]*)$',part);r=subprocess.run(['espeak-ng','-v','de','--ipa','-q',m[1]],capture_output=True).stdout
        x=r.decode()
        o.append((' '.join(x.split()),(m[2] or '.')[-1]))
    return o
def fix(t):
    raw=' '.join(a+b for a,b in ipa(t));out=[]
    for a,b in ipa(t):
        a=re.sub(r'\((en|de)\)','',a);w=[]
        for k in a.split():
            k=k.replace('??','ʊɾ')
            for p,q in R:
                if q=='hˈɛɪ' and 'ey' not in t:continue
                k=p.sub(q,k)
            if re.search('Unterschied|Unterricht|unterschiedlich',t):
                for p,q in NOUN:k=p.sub(q,k)
            w.append(k)
        out.append(' '.join(w)+b)
    return re.sub(r'\((en|de)\)','',raw),' '.join(out)
_s={}
def synth(ph,v,speed,VD):
    import onnxruntime as ort,numpy as np
    if v not in _s:
        m=glob.glob(f'{VD}/{v}/*.onnx')[0];o=ort.SessionOptions();o.intra_op_num_threads=1;_s[v]=(ort.InferenceSession(m,o,providers=['CPUExecutionProvider']),json.load(open(m+'.json')))
    s,c=_s[v];M=c['phoneme_id_map'];ids=list(M['^'])+[0]
    if '\u0327' in M:ph=unicodedata.normalize('NFD',ph)   # voices trained on split accents want c + cedilla, the older ones want one ç
    for ch in ph:
        if ch not in M:raise ValueError((ph,ch))
        ids+=M[ch]+[0]
    ids+=M['$'];inp={'input':np.array([ids],np.int64),'input_lengths':np.array([len(ids)],np.int64),'scales':np.array([.667,1/speed,.8],np.float32)}
    return s.run(None,inp)[0].squeeze(),c['audio']['sample_rate']
def job(a):
    j,ph,VD,OUT=a;import soundfile as sf;from tts import clean
    x,sr=synth(ph,j[2],j[4],VD);x=clean(x,sr);o=f'{OUT}/{j[0]}.mp3';sf.write(o+'.tmp',x,sr,format='MP3',subtype='MPEG_LAYER_III',bitrate_mode='VARIABLE',compression_level=.55);os.rename(o+'.tmp',o)
if __name__=='__main__':
    VD,OUT,*F=sys.argv[1:];dry=OUT=='-';J=[j for f in F for j in json.load(open(f))]
    with mp.Pool(4) as p:
        T=p.map(fix,[j[1] for j in J],chunksize=32);A=[(j if '\u0303' not in b else [*j[:2],'thorsten-high',*j[3:]],b,VD,OUT) for j,(a,b) in zip(J,T) if a!=b or ('ç' in b or '\u0303' in b) and 'high' not in j[2]]   # the standard engine drops ç in the low voices;print(len(J),'clips,',len(A),'to re-voice')
        if dry:json.dump([[a[0][0],a[0][1],a[1]] for a in A],open(sys.argv[0]+'.dry.json','w'),ensure_ascii=False)
        else:p.map(job,A,chunksize=8);print('done')
