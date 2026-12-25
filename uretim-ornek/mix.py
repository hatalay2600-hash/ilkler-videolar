import json,subprocess,numpy as np
SR=48000;KK=json.load(open('/home/claude/otomat/mix/k.json'));DUR=float(subprocess.run("ffprobe -v error -show_entries format=duration -of csv=p=0 /home/claude/otomat/ses/ses.wav",shell=True,capture_output=True,text=True).stdout);DUR=29.0
O='/home/claude/mos/corpora/oculus-audio-pack/ogg/';S='/home/claude/sfx-kit/sounds/'
def K(s,n): return [k for k in KK if k['satir']==s][n]['s']
R=lambda s:K(s,0) if s<=10 else DUR
def oku(p):
    p=p if p[0]=='/' else O+p+'.ogg';r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout;return np.frombuffer(r,np.float32).reshape(-1,2).copy()
N=int(DUR*SR);ses=oku('/home/claude/otomat/ses/ses.wav')[:N];ses=np.pad(ses,((0,N-len(ses)),(0,0)));ses*=10**(-17/20)/np.sqrt((ses[np.abs(ses[:,0])>.01]**2).mean())
fx=np.zeros((N,2),np.float32)
def don(p,a,b,db,ofs=0.):
    x=oku(p);x/=np.sqrt((x**2).mean())+1e-9;n=int((b-a)*SR);x=np.resize(x[int(ofs*SR):],(n,2)) if len(x)-int(ofs*SR)<n else x[int(ofs*SR):][:n].copy();h=int(.18*SR);x[:h]*=np.linspace(0,1,h)[:,None];x[-h:]*=np.linspace(1,0,h)[:,None];i=int(a*SR);e=min(N,i+n);fx[i:e]+=x[:e-i]*10**(db/20)
def vur(p,t,g):
    x=oku(p);x/=np.abs(x).max()+1e-9;i=max(0,int(t*SR));e=min(N,i+len(x));fx[i:e]+=x[:e-i]*g
RT,FA='AMBHome_RoomTone_LOOP_01','AMBFarm_FarmGeneric_LOOP_01'
for p,a,b,d in [(RT,0,R(1),-44),(FA,R(1),R(2),-39),(RT,R(2),K(2,4),-44),(FA,K(2,4),R(4),-39),(RT,R(4),R(7),-44),(FA,R(7),R(9),-39),(RT,R(9),DUR,-42)]: don(p,a,min(DUR,b+.2),d)
MU='WATRPlmb_FaucetWaterRun_LOOP_01'
don(MU,K(0,2)-.25,R(1)+.25,-31,2);don(MU,R(1)+.1,R(2),-41,8);don(MU,K(4,8),R(5)+.2,-34,4);don(MU,R(5),R(6)+.2,-29,10);don(MU,R(6),K(6,5)+.25,-35,14)
w=lambda t,k='medium-soft',g=.16: vur(S+f'whooshes/whoosh-{k}.wav',t-.05,g)
vur('OBJCoin_CoinDrop_OS_01',.42,.42);vur('WATRPlmb_FaucetOn_OS_01',K(0,2)-.3,.2)
for i in range(1,11): w(R(i),['medium-soft','fast-soft','slow-soft'][i%3],.15)
w(K(2,4));w(K(9,5),'fast-soft')
vur(S+'foley/foley-paper-slide.wav',R(2)+.15,.35);vur(S+'money/money-coin-spin.wav',K(3,2),.2);vur('OBJCoin_CoinDrop_OS_01',K(3,3)+.2,.4)
vur('METLImpt_MetalObjDrop_OS_02',K(4,4),.34);vur(S+'mechanical/mechanical-ratchet-light.wav',K(4,4)+.1,.2);vur(S+'mechanical/mechanical-latch-light.wav',K(4,7),.3);vur(S+'pops/pop-small-in.wav',K(4,2),.14);vur(S+'pops/pop-small-in.wav',K(4,7)+.02,.14)
vur(S+'shimmers/shimmer-short-soft.wav',R(5)+.2,.13);vur(S+'foley/foley-glass-slide.wav',K(6,1),.2);vur('WATRBubl_WaterBubbles_LOOP_01',K(6,1)+.5,0)
vur(S+'pops/pop-large-bubble.wav',K(6,1)+.5,.3);vur(S+'mechanical/mechanical-latch-heavy.wav',K(6,3)+.08,.3);vur('WATRPlmb_FaucetOff_OS_01',K(6,5),.2)
vur(S+'money/money-coin-drop.wav',K(9,3)+.25,.32);vur('UIAlert_MetalError_OS_01',K(9,4)+.15,.22)
# ses konuşurken efekt kısılır
e=np.sqrt(np.convolve((ses[:,0]**2),np.ones(4800)/4800,'same'));g=1-.42*np.clip(e/.09,0,1);m=ses+fx*g[:,None]
m[-600:]*=np.linspace(1,0,600)[:,None];np.clip(m,-3,3).astype(np.float32).tofile('/tmp/m.raw')
def yaz(db):
    subprocess.run(f"ffmpeg -v error -y -f f32le -ar {SR} -ac 2 -i /tmp/m.raw -af volume={db}dB,alimiter=limit=0.82:level=false:attack=4:release=60 -c:a aac -b:a 192k /home/claude/otomat/mix/mix.m4a",shell=True,check=True)
    r=subprocess.run("ffmpeg -hide_banner -i /home/claude/otomat/mix/mix.m4a -af loudnorm=print_format=json -f null -",shell=True,capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):]);return float(j['input_i']),float(j['input_tp'])
i,_=yaz(0);print(i);i2=yaz(-14.4-i);print(i2);print(yaz(-14.4-i+(-14.4-i2[0])) if abs(i2[0]+14.4)>.4 else '')
x=np.sqrt((ses**2).mean()),np.sqrt(((fx*g[:,None])**2).mean());print('ses/efekt dB',20*np.log10(x[0]/x[1]))
