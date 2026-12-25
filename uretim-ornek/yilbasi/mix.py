import sys,json,subprocess,numpy as np
SR=48000;A=sys.argv[1];KK=json.load(open(f'/home/claude/{A}/mix/k.json'));DUR=float(subprocess.run("ffprobe -v error -show_entries format=duration -of csv=p=0 /home/claude/"+A+"/ses/ses.wav",shell=True,capture_output=True,text=True).stdout)
O='/home/claude/mos/corpora/oculus-audio-pack/ogg/';S='/home/claude/sfx-kit/sounds/'
def K(s,n): return [k for k in KK if k['satir']==s][n]['s']
R=lambda s:K(s,0) if any(k['satir']==s for k in KK) else DUR
def oku(p):
    p=p if p[0]=='/' else O+p+'.ogg';r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout;return np.frombuffer(r,np.float32).reshape(-1,2).copy()
N=int(DUR*SR);ses=oku(f'/home/claude/{A}/ses/ses.wav')[:N];ses=np.pad(ses,((0,N-len(ses)),(0,0)));ses*=10**(-17/20)/np.sqrt((ses[np.abs(ses[:,0])>.01]**2).mean())
fx=np.zeros((N,2),np.float32)
def don(p,a,b,db,ofs=0.):
    x=oku(p);x/=np.sqrt((x**2).mean())+1e-9;n=int((b-a)*SR);x=np.resize(x[int(ofs*SR):],(n,2)) if len(x)-int(ofs*SR)<n else x[int(ofs*SR):][:n].copy();h=int(.18*SR);x[:h]*=np.linspace(0,1,h)[:,None];x[-h:]*=np.linspace(1,0,h)[:,None];i=int(a*SR);e=min(N,i+n);fx[i:e]+=x[:e-i]*10**(db/20)
def vur(p,t,g):
    x=oku(p);x/=np.abs(x).max()+1e-9;i=max(0,int(t*SR));e=min(N,i+len(x));fx[i:e]+=x[:e-i]*g
RT,FA,DZ,CT,RZ='AMBHome_RoomTone_LOOP_01','AMBFarm_FarmGeneric_LOOP_01','AMBSea_BeachWavesStonesBirds_LOOP_01','AMBUrbn_CityEuroDaytime_LOOP_01','WINDVege_LightWindTreesBirds_LOOP_01'
def ort(L):
    for p,a,b,d in L: don(p,a,min(DUR,b+.2),d)
def gec(L):
    for i,t in enumerate(L): vur(S+'whooshes/whoosh-%s.wav'%['medium-soft','fast-soft','slow-soft'][i%3],t-.05,.15)
pop=lambda t,g=.16,k='small-in':vur(S+f'pops/pop-{k}.wav',t,g)
sf=lambda p,t,g:vur(S+p+'.wav',t,g)
def tok(t): vur('FGHTImpt_PunchRegular_OS_03',t-.02,.42);vur(S+'swishes-and-zips/'+SW,t-.16,.2) if SW else None
import os
SW=sorted(os.listdir(S+'swishes-and-zips'))[0]
def fis(t,g=.2): vur(S+'whooshes/whoosh-slow-medium.wav',t,g*.6);vur(S+'impacts/impact-deep-soft.wav',t+.43,g*1.5);vur(S+'shimmers/shimmer-short-sparkle.wav',t+.5,g*.7)
if A=='samoa':
    ort([(DZ,0,R(2),-35),(RT,R(2),R(3),-44),(DZ,R(3),R(4),-39),(RT,R(4),R(7),-42),(DZ,R(7),R(8),-38),(RT,R(8),DUR,-42)])
    gec([R(1),R(2),R(3),K(3,2),R(4),R(5),R(6),R(7),R(8)]);vur('PAPRRip_PaperTear_OS_01',K(0,4)-.05,.42);sf('impacts/impact-light-firm',K(0,5),.3);pop(K(2,4));sf('mechanical/mechanical-slider-heavy',K(4,2),.32);sf('impacts/impact-medium-soft',K(4,5),.35)
    sf('whooshes/whoosh-fast-soft',K(5,3),.25);sf('writing-and-drawing/writing-marker-draw',K(5,3)+.05,.4);sf('money/money-notes',K(6,3),.4);sf('money/money-register',K(6,4),.22);sf('celebration/celebration-fireworks',R(7)+.05,.4);sf('celebration/celebration-applause-small',R(7)+.3,.16);pop(R(8)+.2)
elif A=='sezar':
    ort([(RZ,0,R(2),-38),(FA,R(2),R(3),-37),(RZ,R(3),R(4),-39),(RT,R(4),R(5),-43),(FA,R(5),R(6),-38),(RZ,R(6),R(7),-39),(RT,R(7),DUR,-42)])
    gec([R(1),R(2),R(3),R(4),K(4,2),R(5),R(6),R(7),R(8),R(9)]);[sf('mechanical/mechanical-ratchet-light',.05+x,.16) for x in(0,.35,.7)];sf('impacts/impact-medium-firm',K(0,3),.4);pop(K(2,4));vur('PAPRHndl_PaperCrumple_OS_01',K(4,2)+.1,.3);[sf('impacts/impact-light-firm',K(4,n)+.08,.42) for n in(5,7,8)]
    [sf('mechanical/mechanical-ratchet-light',R(5)+x,.14) for x in(0,.4,.8)];vur('PAPRHndl_BookPageTurns_OS_01',R(7)+.1,.45);sf('shimmers/shimmer-short-bright',K(7,3),.2);sf('celebration/celebration-popper',R(8)+.1,.35);pop(K(9,2),.22,'medium-in')
elif A=='tokat':
    ort([(RT,0,R(2),-41),(RZ,R(2),R(3),-37),(RT,R(3),R(9),-41),(RZ,R(9),R(10),-38),(RT,R(10),DUR,-41)])
    gec([R(1),R(2),R(3),R(4),K(4,8)-.2,R(6),R(7),R(8),R(9),R(10)]);tok(K(0,3));tok(K(4,2));tok(K(6,4));sf('shimmers/shimmer-short-bright',K(3,2),.2);sf('whooshes/whoosh-fast-soft',K(3,3),.22);vur('CLOTHMvmt_ClothingMovement_OS_01',K(4,8),.35);sf('impacts/impact-deep-soft',K(4,9),.35);sf('shimmers/shimmer-short-soft',R(6)+.4,.2)
    sf('impacts/impact-deep-firm',R(8)+.15,.42);sf('impacts/impact-light-firm',K(5,0),.2);sf('pops/pop-small-bubble',R(7)+.3,.25);sf('pops/pop-small-bubble',R(7)+.7,.2);sf('pops/pop-small-bubble',K(9,4),.25)
else:
    ort([('AMBUrbn_CityEuroDaytime_LOOP_01',0,R(5),-39),(RT,R(5),K(7,5),-41),(CT,K(7,5),R(8),-39),('CRWDConv_Restaurant_LOOP_01',R(8),R(9),-37),(CT,R(9),DUR,-39)])
    gec([R(1),R(2),K(2,6)-.2,R(3),R(4),R(5),R(6),R(7),K(7,5),R(8),R(9)]);sf('celebration/celebration-fireworks',R(2)+.1,.45);sf('celebration/celebration-applause-small',R(1)+.2,.14);sf('impacts/impact-medium-firm',K(3,2),.42);sf('shimmers/shimmer-medium-soft',K(4,6),.2);vur('METLImpt_MetalObjDrop_OS_02',K(5,0),.35);sf('impacts/impact-deep-firm',K(5,2)+.2,.45);sf('shimmers/shimmer-short-bright',K(6,1),.2)
    vur('METLImpt_MetalHitSurface_OS_02',K(7,1),.22);[sf('mechanical/mechanical-ratchet-light',K(7,5)+x,.22) for x in(.1,.5,.9,1.3)];sf('mechanical/mechanical-switch-light',K(8,3),.35);sf('shimmers/shimmer-short-sparkle',K(8,3)+.05,.2);[pop(K(9,3)+x*13/30,.22,'medium-in') for x in range(3)]
# ses konuşurken efekt kısılır
e=np.sqrt(np.convolve((ses[:,0]**2),np.ones(4800)/4800,'same'));g=1-.42*np.clip(e/.09,0,1);m=ses+fx*g[:,None]
m[-600:]*=np.linspace(1,0,600)[:,None];np.clip(m,-3,3).astype(np.float32).tofile('/tmp/m.raw')
def yaz(db):
    subprocess.run(f"ffmpeg -v error -y -f f32le -ar {SR} -ac 2 -i /tmp/m.raw -af volume={db}dB,alimiter=limit=0.82:level=false:attack=4:release=60 -c:a aac -b:a 192k /home/claude/{A}/mix/mix.m4a",shell=True,check=True)
    r=subprocess.run(f"ffmpeg -hide_banner -i /home/claude/{A}/mix/mix.m4a -af loudnorm=print_format=json -f null -",shell=True,capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):]);return float(j['input_i']),float(j['input_tp'])
i,_=yaz(0);print(i);i2=yaz(-14.4-i);print(i2);print(yaz(-14.4-i+(-14.4-i2[0])) if abs(i2[0]+14.4)>.4 else '')
x=np.sqrt((ses**2).mean()),np.sqrt(((fx*g[:,None])**2).mean());print('ses/efekt dB',20*np.log10(x[0]/x[1]))
