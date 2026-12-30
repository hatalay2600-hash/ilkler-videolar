"""Gercek ses kayitlariyla miks (Oculus Audio Pack + wyzowl/sfx-kit)"""
import numpy as np,subprocess,glob,sys
SR=48000; import os; SFX=os.environ.get('SFX','/home/claude/sfx'); O=SFX+'/Meta-open-sound/corpora/oculus-audio-pack'; Z=SFX+'/sfx-kit'
bul=lambda a:sorted(glob.glob(f'{O}/**/{a}*.ogg',recursive=True)+glob.glob(f'{Z}/**/{a}.wav',recursive=True))
def al(a,k=0,hiz=1.,ss=0,t=None):
    _f=bul(a) or bul(a.replace('_LOOP','')); assert _f,a; f=_f[k%len(_f)]; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',f'asetrate={int(48000*hiz)},aresample=48000' if hiz!=1 else 'anull','-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    p=np.abs(x).max(); return x/p if p else x
M=None
def basla(sure):
    global M
    M=np.zeros((int(sure*SR),2),np.float32)
def koy(x,t,g,fi=0,fo=.03,pan=0):
    i=int(t*SR); x=x[:max(0,len(M)-i)].copy(); n=len(x)
    if n<10: return
    a=min(int(fi*SR),n); b=min(int(fo*SR),n)
    if a: x[:a]*=np.linspace(0,1,a)[:,None]
    if b: x[-b:]*=np.linspace(1,0,b)[:,None]
    x*=np.float32([1-max(0,pan),1+min(0,pan)]); M[i:i+n]+=x*g
def dongu(a,sure,hiz=1.,k=0,cf=.25):
    x=al(a,k,hiz); c=min(int(cf*SR),len(x)//3); N=int(sure*SR); o=np.zeros((N+len(x)+c,2),np.float32); i=0; r=np.sqrt(np.linspace(0,1,c))[:,None]
    while i<N: y=x.copy(); y[:c]*=r; y[-c:]*=r[::-1]; o[i:i+len(y)]+=y; i+=len(y)-c
    return o[:N]
def alcak(x,f):  # yumusak alcak geciren
    X=np.fft.rfft(x,axis=0); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/f)**4)[:,None],len(x),axis=0).astype(np.float32)

def bitir(ad='ses.wav',I=-15):
    m=M/max(1,np.abs(M).max()/.98); m.astype('<f4').tofile('m.raw'); subprocess.run(f'ffmpeg -y -v error -f f32le -ar 48000 -ac 2 -i m.raw -af loudnorm=I={I}:TP=-1.5:LRA=11 -ar 48000 {ad}',shell=True)
