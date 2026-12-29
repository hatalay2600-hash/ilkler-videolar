"""Atesli magara ve tapinak goruntu denemeleri. python3 doku.py ates|tapinak|ates_kare N|tapinak_kare N"""
import sys,glob,os,math,subprocess,numpy as np,cv2
sys.path.insert(0,'/home/claude/mekan'); from hareketli import Plaka
K='/home/claude/mekan/plaka/'; W,H,F=1080,1920,24; tur=sys.argv[1].split('_')[0]; S=lambda a,b,t:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
PL={}
def pl(a,mm): PL.setdefault(a,None); PL[a]=PL[a] or Plaka(K+a+'.png',mm); return PL[a]
KAM=np.array([.10,-2.05,.92]); HED=np.array([.05,1.2,.40]); ile=(HED-KAM)/np.linalg.norm(HED-KAM); sag=np.cross(ile,[0,0,1]); sag/=np.linalg.norm(sag); yuk=np.cross(sag,ile)
def nokta(p): d=np.array(p)-KAM; z=d@ile; f=32/24*H; return W/2+f*(d@sag)/z,H/2-f*(d@yuk)/z,z
def katman(ad,t,gen,yks,z0,yy0=.9):
    "akiskan karesini (metre olcusunde) sahnedeki yerine oturtur"
    q=np.load(f'/tmp/aks/{ad}_{min(int(t*F+1e-6),214):04d}.npy').astype(np.float32); x,y,z=nokta((.05,yy0,z0)); _,y2,_=nokta((.05,yy0,z0+yks)); k=32/24*H/z*gen/q.shape[1]; ky=(y-y2)/q.shape[0]; M=np.float32([[k,0,x-k*q.shape[1]/2],[0,ky,y2]]); q=cv2.GaussianBlur(q,(0,0),.55); return cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_CUBIC).clip(0,1),z
def yerlestir(q,P,dx,dy,dz,z):
    "katmani z uzakliginda duzlem gibi sahneyle birlikte kaydirir"
    k=W/q.shape[1]; a=P.pay*z/(z-dz); q=cv2.GaussianBlur(q,(0,0),.6); M=np.float32([[k*a,0,W/2-W/2*a-P.f*dx/(z-dz)*P.pay],[0,k*a,H/2-H/2*a-P.f*dy/(z-dz)*P.pay]]); return cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_CUBIC).clip(0,255)
yy,xx=np.mgrid[:H,:W].astype(np.float32); q_=np.random.default_rng(5); KV=q_.random((70,7)); ON=None
def ates(t):
    P=pl('ates',32); u=S(-1,10,t); dx,dy,dz=.014*math.sin(t*.35-1),.0,.30*u; o=P.kare(dx,dy,dz).astype(np.float32)
    r=.5+.22*math.sin(t*9.1)+.16*math.sin(t*14.7+1)+.12*math.sin(t*23.3+2)+.10*math.sin(t*5.3); cx,cy=W/2,H*.60; d=np.exp(-((xx-cx)**2+(yy-cy)**2)/(2*760**2)); o*=(1+(.24*(r-.5))*(.45+.55*d))[...,None]
    D,z=katman('duman',t,1.5,3.0,.42); D=yerlestir(D*255,P,dx,dy,dz,z); al=D[...,3:]/255; o=o*(1-al*.85)+D[...,:3]*(.92+.5*(r-.5))
    global ON
    if ON is None: ON=cv2.imread(K+'ates_on.png',-1)[...,3].astype(np.float32); ON=cv2.GaussianBlur(ON,(0,0),1.)
    A,z=katman('alev',t,.76,.9984,.085); on=yerlestir(np.repeat(ON[...,None],3,2),P,dx,dy,dz,z-.12)/255; ho=o.copy(); kz=np.clip((o[...,2]-o[...,1]-45)/60,0,1)*np.clip((o[...,2]-95)/60,0,1)*np.exp(-(((xx-505)/250)**4+((yy-1290)/110)**4)); o[...,0]*=1-.75*kz; o[...,1]*=1+.35*kz; o*=(1+.35*(r-.3)*kz)[...,None]
    A=yerlestir(A*255,P,dx,dy,dz,z); isi=cv2.resize(cv2.GaussianBlur(cv2.resize(A,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),15),(W,H)); isi2=cv2.resize(cv2.GaussianBlur(cv2.resize(A,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),42),(W,H))
    isi=isi[...,2:]*np.float32([.13,.46,1.]); isi2=isi2[...,2:]*np.float32([.10,.42,1.])
    A=A*(1-on); o=255-(255-o)*(1-A/255*.98)*(1-np.clip(isi*.7+isi2*.8,0,255)/255*.55)
    L=np.zeros((H,W),np.float32)
    for a,b,c,e,g,h,k in KV: # kivilcim
        om=1.3+1.5*a; s=((t+b*9)%om)/om; x=W*.5+(c-.5)*190+(e-.5)*420*s**1.4+22*math.sin(s*11+g*9); y=H*.60-(300+780*h)*s; cv2.circle(L,(int(x*16),int(y*16)),int((1.3+2.0*k)*(1-s*.6)*16),float((1-s)**1.3*min(1,s*9)),-1,cv2.LINE_AA,4)
    L=cv2.GaussianBlur(L,(0,0),1.2)+.6*cv2.GaussianBlur(L,(0,0),6); return renk(255-(255-o)*(1-np.clip(L[...,None]*np.float32([.22,.62,1.]),0,1)))
def renk(o,sicak=1.):
    "renk duzenleme: hafif S egrisi, koyularda mavi, acikta sicak, kenar karartma, film greni"
    x=np.clip(o,0,255)/255; x=x+.10*(x*x*(3-2*x)-x); l=x.mean(2,keepdims=True); x=x*(1+np.float32([-.05,0,.035])*l*sicak)+np.float32([.012,.004,0])*(1-l)**3; v=1-.22*(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.62))**2).clip(0,1.4)**1.4; x*=v[...,None]
    g=cv2.randn(np.zeros((H//2,W//2),np.float32),0,.010); return (np.clip(x+cv2.resize(g,(W,H))[...,None],0,1)*255).astype(np.uint8)
sis=None
def tapinak(t):
    global sis
    if sis is None: a=np.random.default_rng(2).random((24,64)).astype(np.float32); sis=cv2.GaussianBlur(cv2.resize(np.hstack([a,a[:,:16]]),(4*W,H//2),interpolation=cv2.INTER_CUBIC),(0,0),30); sis=((sis-sis.min())/(np.ptp(sis)))**1.8
    if t<4.6: P=pl('tapinak',25); u=t/4.6; p=(-.05+.10*u,0.,.75*u)
    elif t<8.2: P=pl('tilki',30); u=(t-4.6)/3.6; p=(.09-.18*u,0.,.05+.16*u)
    else: P=pl('tapinak',25); u=(t-8.2)/2.3; p=(.04,0.,.80-.50*u)
    o=P.kare(*p).astype(np.float32); x=int(t*42)%(2*W); s=sis[:,x:x+W]; s=cv2.resize(s,(W,H//2)); z=cv2.resize(P.D,(W,H//2)); uz=np.clip(1-z*2.6,0,1); m=np.zeros((H,W),np.float32); m[H//4:H//4+H//2]=s*np.sin(np.linspace(0,np.pi,H//2,dtype=np.float32))[:,None]; uz=cv2.resize(uz,(W,H)); m=(m*uz*.34)[...,None]; o=o*(1-m)+np.float32([150,190,235])*m
    return P.toz(renk(o),t,.55,(.15,.8))
SURE={'ates':8.9,'tapinak':10.5}[tur]; kare={'ates':ates,'tapinak':tapinak}[tur]
if 'kare' in sys.argv[1]:
    for n in sys.argv[2].split(','): cv2.imwrite(f'/tmp/dk_{tur}_{float(n):05.2f}.jpg',kare(float(n)))
else:
    ad={'ates':'Gece_Atesi','tapinak':'Tas_Tapinak'}[tur]; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',f'/tmp/ses_{tur}.wav','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'/home/claude/kayik/{ad}.mp4'],stdin=subprocess.PIPE)
    for n in range(int(SURE*F)): p.stdin.write(kare(n/F).tobytes())
    p.stdin.close(); p.wait(); print('bitti')
