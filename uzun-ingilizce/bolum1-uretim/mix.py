import subprocess,numpy as np,glob,sys,json
SR=48000;D=112.9;O='/home/claude/mos/corpora/oculus-audio-pack/ogg/'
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
v=al('ses/p1.mp3')[:int(112.65*SR)]; s=np.sqrt(np.convolve((v[:,0]**2),np.ones(4800)/4800,'same')); v=nor(v,-19.5)
R=nor(dongu(o('RAINVege_ForestRain'),D),-37)*zarf(N,[(0,0),(6.4,0),(7.8,.45),(9.5,.8),(14,1.35),(18,1.35),(18.6,.8),(25,.9),(27.5,1.1),(30,1.1),(31.6,.7),(32.4,.0),(107.6,0),(107.9,1.1),(112.2,1.1),(112.85,0)]); M+=R
M+=nor(dongu(o('WINDVege_LightWindTreesBirds'),D),-41)*zarf(N,[(0,0),(32.6,0),(33.4,1),(64.2,1),(64.4,0),(92.6,0),(92.8,.9),(105.7,.9),(105.9,0),(112.9,0)])
M+=nor(dongu(o('AMBForst_Night'),D),-41)*zarf(N,[(0,0),(66.3,0),(66.8,1),(90.4,1),(90.7,0),(105.8,0),(106,.8),(107.6,.8),(107.8,0),(112.9,0)])
M+=nor(dongu(o('MACHHvac_HVAC'),D),-44)*zarf(N,[(0,0),(64.3,0),(64.4,1),(66.2,1),(66.3,0),(112.9,0)])
M+=nor(dongu(o('AMBSea_BeachWaves') if 0 else o('RAIN_CityRain'),D),-46)*zarf(N,[(0,0),(6.4,0),(9,1),(31.9,1),(32.4,0),(107.6,0),(107.9,1),(112.2,1),(112.85,0)])
c=nor(dongu(np.concatenate([o('PAPRHndl_PaperCrumple',i) for i in range(len(glob.glob(O+'PAPRHndl_PaperCrumple*')))]),D),-40); M+=c*zarf(N,[(0,1.2),(1.7,1.2),(1.75,.35),(3.8,.35),(3.85,1),(6.5,1),(6.55,.3),(7.8,.3),(7.85,1),(18.2,.9),(18.25,.4),(22,.4),(22.05,0),(23.6,0),(24.4,1.6),(24.6,1.6),(24.65,.6),(26.7,.7),(27.7,0),(66.3,0),(66.4,.8),(67.4,.8),(68.1,0),(68.6,0),(68.8,.5),(69.9,0),(89.5,0),(89.7,.7),(90.5,.7),(90.6,0),(105.8,0),(105.95,1.3),(107.6,1.3),(107.7,0),(111.2,0),(111.3,.9),(112.8,0)])
ad=[('FEETHmn_ShoeDirtWalk',t,-39) for t in np.arange(18.3,22,.5)]+[('FEETHmn_ShoeDirtWalk',t+.22,-42) for t in np.arange(18.3,21.8,.5)]+[('FEETHmn_ShoeDirtWalk',t,-37) for t in(24.65,25.1,25.45)]
g=sorted(glob.glob(O+'FEETHmn_ShoeDirtWalk*'))
for i,(q,t,db) in enumerate(ad): koy(al(g[i%len(g)])[:int(.45*SR)],t,db)
b=sorted(glob.glob(O+'CERMImpt*')) 
for i in range(3): koy(al(b[i%len(b)],'-af lowpass=f=2600')[:int(.3*SR)],22.12+i*.507,-36)
def tasv(t,db=-31,i=0): koy(al(b[i%len(b)],'-af lowpass=f=3200')[:int(.35*SR)],t,db)
for i in range(7): tasv(36.2+i/1.9+.0,-33,i)
tasv(45.25,-29,1)
for a,q in ((.20,1),(1.60,1),(2.92,1),(3.24,1),(3.64,1),(4.0,1),(4.56,1)): tasv(53.0+a,-30,int(a*10))
for i in range(7): tasv(71.55+i/2.1,-31,i)
for t in(79.05,84.4,84.9,85.4,85.9,88.57,89.15): tasv(t,-31,int(t*3))
for i in range(6): tasv(108.0+i/2.1-.2,-32,i)
koy(o('TOOLHand_WoodCutSaw')[:int(1.05*SR)],46.85,-35,.03,.1); koy(o('UIClick_KeyboardTyping')[:int(1.7*SR)],64.45,-40,.05,.2)
for t in(34.5,90.6): koy(o('WHSH_WhooshSmall'),t,-36)
for i in range(4): koy(al(g[i%len(g)])[:int(.45*SR)],42.4+i*.45,-40); koy(al(g[(i+2)%len(g)])[:int(.45*SR)],98.5+i*.62,-37)
koy(o('CLOTHMvmt_ClothingMovement'),14.3,-38); koy(o('HMNBrth_MaleBreathing')[:int(2.2*SR)],10.6,-38,.2,.3)
koy(al('/home/claude/sfx-kit/'+[q for q in json.load(open('/home/claude/sfx-kit/sounds.json'))['sounds'] if q['id']=='cinematic-thunder-big'][0]['file']),23.44,-33,.05,1.2)
k=np.clip(s/s.max()*3,0,1); k=np.convolve(k,np.ones(9600)/9600,'same'); du=np.ones(N); du[:len(k)]=1-.28*k; M*=du[:,None]; print('ortam-ses farki dB',20*np.log10(rms(v)/rms(M[:len(v)])))
M[:len(v)]+=v; M.astype(np.float32).tofile('mix.f32'); subprocess.run(f'ffmpeg -y -v error -f f32le -ar {SR} -ac 2 -i mix.f32 -af loudnorm=I=-15:TP=-1.5:LRA=11,aresample={SR} mix.wav'.split())
