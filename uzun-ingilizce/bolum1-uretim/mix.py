import subprocess,numpy as np,glob,sys,json
SR=48000;D=32.6;O='/home/claude/mos/corpora/oculus-audio-pack/ogg/'
def al(p,ek=''): return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {p} {ek} -ac 2 -ar {SR} -f f32le -'.split(),capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def o(ad,i=0): return al(sorted(glob.glob(O+ad+'*'))[i])
def rms(a): return np.sqrt((a**2).mean()+1e-12)
def nor(a,db): return a*10**(db/20)/rms(a)
def dongu(a,s): n=int(s*SR); return np.tile(a,(int(np.ceil(n/len(a))),1))[:n]
def zarf(n,P): t=np.arange(n)/SR; return np.interp(t,*zip(*P))[:,None]
N=int(D*SR); M=np.zeros((N,2)); 
def koy(a,t,db=None,fi=.01,fo=.05):
    if db is not None: a=nor(a,db)
    a=a.copy(); k=int(fi*SR); a[:k]*=np.linspace(0,1,k)[:,None]; k=int(fo*SR); a[-k:]*=np.linspace(1,0,k)[:,None]; i=int(t*SR); e=min(N,i+len(a)); M[i:e]+=a[:e-i]
v=al('ses/p1.mp3')[:int(31.75*SR)]; s=np.sqrt(np.convolve((v[:,0]**2),np.ones(4800)/4800,'same')); v=nor(v,-19.5)
R=nor(dongu(o('RAINVege_ForestRain'),D),-37)*zarf(N,[(0,0),(6.4,0),(7.8,.45),(9.5,.8),(14,1.35),(18,1.35),(18.6,.8),(25,.9),(27.5,1.1),(30,1.1),(31.6,.9),(32.6,.0)]); M+=R
M+=nor(dongu(o('WINDVege_LightWindTreesBirds'),D),-44)*zarf(N,[(0,0),(.4,0),(32,0),(32.6,0)])  # kus sesli: kapali
M+=nor(dongu(o('AMBSea_BeachWaves') if 0 else o('RAIN_CityRain'),D),-46)*zarf(N,[(0,0),(6.4,0),(9,1),(32,1),(32.6,0)])
c=nor(dongu(np.concatenate([o('PAPRHndl_PaperCrumple',i) for i in range(len(glob.glob(O+'PAPRHndl_PaperCrumple*')))]),D),-40); M+=c*zarf(N,[(0,1.2),(1.7,1.2),(1.75,.35),(3.8,.35),(3.85,1),(6.5,1),(6.55,.3),(7.8,.3),(7.85,1),(18.2,.9),(18.25,.4),(22,.4),(22.05,0),(23.6,0),(24.4,1.6),(24.6,1.6),(24.65,.6),(26.7,.7),(27.7,0),(32.6,0)])
ad=[('FEETHmn_ShoeDirtWalk',t,-39) for t in np.arange(18.3,22,.5)]+[('FEETHmn_ShoeDirtWalk',t+.22,-42) for t in np.arange(18.3,21.8,.5)]+[('FEETHmn_ShoeDirtWalk',t,-37) for t in(24.65,25.1,25.45)]
g=sorted(glob.glob(O+'FEETHmn_ShoeDirtWalk*'))
for i,(q,t,db) in enumerate(ad): koy(al(g[i%len(g)])[:int(.45*SR)],t,db)
b=sorted(glob.glob(O+'CERMImpt*')) 
for i in range(3): koy(al(b[i%len(b)],'-af lowpass=f=2600')[:int(.3*SR)],22.12+i*.507,-36)
koy(o('CLOTHMvmt_ClothingMovement'),14.3,-38); koy(o('HMNBrth_MaleBreathing')[:int(2.2*SR)],10.6,-38,.2,.3)
koy(al('/home/claude/sfx-kit/'+[q for q in json.load(open('/home/claude/sfx-kit/sounds.json'))['sounds'] if q['id']=='cinematic-thunder-big'][0]['file']),23.44,-33,.05,1.2)
k=np.clip(s/s.max()*3,0,1); k=np.convolve(k,np.ones(9600)/9600,'same'); du=np.ones(N); du[:len(k)]=1-.28*k; M*=du[:,None]; print('ortam-ses farki dB',20*np.log10(rms(v)/rms(M[:len(v)])))
M[:len(v)]+=v; M.astype(np.float32).tofile('mix.f32'); subprocess.run(f'ffmpeg -y -v error -f f32le -ar {SR} -ac 2 -i mix.f32 -af loudnorm=I=-15:TP=-1.5:LRA=11,aresample={SR} mix.wav'.split())
