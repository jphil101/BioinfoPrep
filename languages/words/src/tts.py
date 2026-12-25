"""usage: tts.py jobs.json outdir  (jobs: [[name,text,voice,sid,speed],...]) - resumable, writes mp3"""
import sys,json,os,glob,multiprocessing as mp
import numpy as np,soundfile as sf
V='/tmp/claude-0/s/540974363290/scratchpad/voices/'
_c={}
def engine(v):
    import sherpa_onnx as so
    if v not in _c:
        m=glob.glob(V+v+'/*.onnx')[0]
        _c[v]=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=m,lexicon='',data_dir=V+v+'/espeak-ng-data',tokens=V+v+'/tokens.txt'),num_threads=1),max_num_sentences=1))
    return _c[v]
def clean(x,sr):
    x=np.asarray(x,dtype=np.float32);n=int(sr*.01);e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'));t=e.max()*.02;i=np.where(e>t)[0]
    a=max(0,i[0]-int(.04*sr));b=min(len(x),i[-1]+int(.12*sr));x=x[a:b].copy()
    f=int(.01*sr);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    r=np.sqrt((x[np.abs(x)>.02*np.abs(x).max()]**2).mean());x*=.1/r;p=np.abs(x).max()
    if p>.97:x*=.97/p
    return np.concatenate([np.zeros(int(.05*sr),np.float32),x,np.zeros(int(.08*sr),np.float32)])
def job(j):
    name,text,v,sid,sp=j;o=OUT+'/'+name+'.mp3'
    if os.path.exists(o) and os.path.getsize(o)>500:return 0
    a=engine(v).generate(text,sid=sid,speed=sp);x=clean(a.samples,a.sample_rate)
    sf.write(o+'.tmp',x,a.sample_rate,format='MP3',subtype='MPEG_LAYER_III',bitrate_mode='VARIABLE',compression_level=.55);os.rename(o+'.tmp',o);return len(x)/a.sample_rate
if __name__=='__main__':
    OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True);J=json.load(open(sys.argv[1]));J.sort(key=lambda j:j[2])
    with mp.Pool(4) as p:
        for i,s in enumerate(p.imap_unordered(job,J,chunksize=8)):
            if i%500==0:print(i,len(J),flush=True)
    print('done')
