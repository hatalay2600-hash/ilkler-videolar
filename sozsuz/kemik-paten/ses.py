import numpy as np,subprocess,glob,sys
sys.argv=['x']; from film import T0,SURE; SR=48000; O='/home/claude/sfx/Meta-open-sound/corpora/oculus-audio-pack'; Z='/home/claude/sfx/sfx-kit'
bul=lambda a:sorted(glob.glob(f'{O}/**/{a}*.ogg',recursive=True)+glob.glob(f'{Z}/**/{a}.wav',recursive=True))
def al(a,k=0,hiz=1.,ss=0,t=None):
    f=bul(a)[k]; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',f'asetrate={int(48000*hiz)},aresample=48000' if hiz!=1 else 'anull','-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    p=np.abs(x).max(); return x/p if p else x
M=np.zeros((int((SURE+.0)*SR),2),np.float32)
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
T=dict(zip(('dus','kay','yuz','bag','sal','on','yan','uc','mod'),T0))
# ortam: ruzgar (gercek kayit), aksam sahnesi
koy(alcak(dongu('WINDVege_LightWindTreesBirds',SURE),900),0,.20,.02,.02)
# 1 dusus
t=T['dus']-.25; [koy(al('FEETHmn_ShoeSnowWalk',i%5),t+q,.35) for i,q in enumerate((.25,.40))]; [koy(al('foley-plastic-slide',0,1.15+.1*i),t+q,.30) for i,q in enumerate((.42,.72,1.0))]; koy(al('VOXEfrt_Male01Effort'),t+.55,.30); koy(al('CLOTHMvmt_ClothingMovement',1),t+.5,.30); koy(al('swish-medium'),t+1.10,.30)
koy(al('FEETHmn_ShoeSnowLand'),t+1.48,.9); koy(al('impact-medium-soft'),t+1.48,.75); koy(al('VOXMale_Male01Hurt',0),t+1.52,.34); koy(al('foley-wood-touch',0,.8),t+1.70,.8,pan=.4); koy(al('foley-wood-touch',0,.95),t+1.92,.45,pan=.5)
# 2 kemik kayar
t=T['kay']; koy(alcak(dongu('foley-glass-slide',1.9,.55,cf=.08),2600),t,.42,.05,.5); koy(al('WHSH_WhooshMedium',0,.8),t,.40)
# 3 fikir
t=T['yuz']; koy(al('foley-glass-slide',0,.6),t+.1,.22,0,.3); koy(al('tone-ding-mid'),t+1.12,.30)
# 4 baglama
t=T['bag']; koy(al('foley-plastic-slide',0,.75),t+.08,.35); koy(al('foley-wood-touch',0,.85),t+.44,.8); koy(al('foley-plastic-slide',0,.8),t+.38,.3); koy(al('foley-wood-touch',0,.95),t+.74,.8); [koy(al('OBJBag_KnapsackLeatherClose',0,1.1+.06*i),t+q,.42,0,.05) for i,q in enumerate((.78,1.28))]; [koy(al('foley-fabric-slide',0,1.+.1*i),t+q,.45) for i,q in enumerate((.78,.98,1.27,1.47))]; [koy(al('click-snap-firm',0,.7),t+q,.22) for q in(1.16,1.36,1.66,1.86)]
# 5 denge
t=T['sal']; [koy(al('foley-wood-touch',0,.8+.1*(i%2)),t+q,.5,pan=(-.3,.3)[i%2]) for i,q in enumerate((.05,.36,.66,.98))]; koy(al('foley-glass-slide',0,.7),t+.2,.3); koy(al('foley-glass-slide',0,.62),t+1.0,.3,0,.3); koy(al('HMNBrth_MaleBreathing',0,1,0,1.6),t+.2,.22,0,.3)
# 6-8 kayis: kemigin buzda sesi + sirik vuruslari
ka=lambda s,h:alcak(dongu('foley-glass-slide',s,h,cf=.09),2800)
t=T['on']; koy(ka(2.35,.55),t,.24,.5,.1); t=T['yan']; koy(ka(4.0,.68),t,.32,.1,.1); koy(alcak(dongu('SWSH_Swoosh',4.0,.45,2,.12),1100),t,.13,.4,.3); t=T['uc']; koy(ka(2.35,.62),t,.32,.1,.12)
for sh,n,d in(('on',2,14/12),('yan',4,1.),('uc',3,1.)):
    for i in range(n): koy(al('WOODImpt_LargeWoodDrop',0,1.7,0,.5) if 0 else al('foley-wood-touch',0,.62),T[sh]+.24+i*d,.75); koy(al('FEETHmn_ShoeSnowWalk',i%5,1.2),T[sh]+.25+i*d,.38); koy(al('swish-soft'),T[sh]+.34+i*d,.18)
koy(al('VOXLaff_Male01Laugh',0),T['on']+1.35,.34); koy(al('WHSH_WhooshSmall',0),T['yan']+1.2,.42,pan=-.2); koy(al('VOXFem_Female01Hurt',1),T['yan']+1.05,.22,pan=.5); koy(al('WHSH_WhooshSmall',1),T['yan']+2.45,.42,pan=-.2); koy(al('VOXMale_Male02Hurt',1,1.12),T['yan']+2.3,.20,pan=.5); koy(al('VOXLaff_Female02Laugh',0),T['uc']+.35,.24,pan=-.4); koy(al('VOXLaff_Male02Laugh',0),T['uc']+.15,.22,pan=.3); koy(al('reverse-whoosh-short-soft'),T['mod']-.55,.40)
# 9 bugun
t=T['mod']; koy(al('METLFric_ScratchCreepy',0,1.5,0,.25),t,.10); 
for i in range(4): koy(al('WEAPKnif_KnifeScrape',0,1.15+.1*(i%2)),t+.05+i*.615,.34,.03,.12,(-.25,.25)[i%2])
koy(al('VOXLaff_Female01Laugh',0),t+.9,.20); k=t+2.45; koy(al('VOXFem_Female01Hurt',0,1.05),k+.30,.28); [koy(al('WEAPKnif_KnifeScrape',0,1.5+.2*i,0,.22),k+q,.22) for i,q in enumerate((.15,.45,.7))]; koy(al('FEETHmn_ShoeSnowLand',1),k+1.24,.9); koy(al('impact-medium-soft'),k+1.24,.75)
np.save('m.npy',M); M/=max(1,np.abs(M).max()/.98); M.astype('<f4').tofile('m.raw')
subprocess.run('ffmpeg -y -v error -f f32le -ar 48000 -ac 2 -i m.raw -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 ses.wav',shell=True); print(SURE,len(M)/SR)
