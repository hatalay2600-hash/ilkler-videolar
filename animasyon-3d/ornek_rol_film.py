"""KUTUK, basrolde Halit. python3 rol_film.py kare 100,200 | film a b cikti"""
import sys,os,json; sys.path.insert(0,'/home/claude/kutuk2'); os.chdir('/home/claude/kutuk2')
GOL='/home/claude/mekan/gol/'
import motor
from motor import *
import film
from film import *
exec(open('/home/claude/kayik/deneme.py').read().split("if __name__")[0].replace("import film,motor","import motor"),globals())
GOL='/home/claude/mekan/gol/'; HIP=(877.6,942.2); FL=json.load(open(K+'k2/den/000.json')) if os.path.exists(K+'k2/den/000.json') else {}
# --- gol
PN=cv2.imread(GOL+'pano.png'); PN=PN if PN is None or PN.shape[1]==3240 else cv2.resize(PN,(3240,1000),interpolation=cv2.INTER_CUBIC)
def bulut():
    a=PN.astype(np.float32)/255; c=np.clip((fbm(3240,1000,820,170,7,8)-.50)/.27,0,1); s=fbm(3240,1000,420,110,6,9); b,g,r=a[...,0],a[...,1],a[...,2]; yy=np.arange(1000)[:,None]
    m=np.clip((255-yy)/110,0,1)*np.ones((1,3240),np.float32); al=(c*(1-.45*yy/600.)).clip(0,1)*m*.92; return a,al[...,None],(np.float32([.97,.96,.99])*(.86+.16*s[...,None]))
def hazirla():
    a,al,cb=bulut(); o=a*(1-al)+cb*al; return np.clip(o*255,0,255).astype(np.uint8)
P2=hazirla() if PN is not None else None
rg=np.random.default_rng(4); DL2=(per(1024,8,7,3)*255).astype(np.uint8); DL2=cv2.GaussianBlur(DL2,(0,0),1.2)
def su(t,cx=0,bl=0):
    "gercekci su: yansima, ince dalga, derinlik rengi, pirilti"
    ox=int(round(560+cx*26+PAN*.30)); g=P2[:,ox:ox+W]; o=np.empty((H,W,3),np.uint8); o[:KY]=g[1000-KY:]
    u=lambda D,s,vx,vz,k:cv2.remap(D,(((X0+cx)*s+vx*t)%1024).astype(np.float32),((Z0*s*k+vz*t)%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)/255-.5
    n=.75*u(DL,60,14,16,.55)+.55*u(DL2,120,-22,30,.42)+.35*u(DL2,310,40,-52,.38); gm=np.clip(DP/130,.10,1)
    mx=np.clip(SX+n*70*gm,0,W-1).astype(np.float32); my=np.clip(998-DP*.94-3+n*165*gm-10*gm,0,999).astype(np.float32); r=cv2.remap(cv2.GaussianBlur(g,(0,0),1.2),mx,my,cv2.INTER_LINEAR).astype(np.float32)
    fr=np.clip(1.0-DP/1050+n*.55*gm,.18,.95)[...,None]; dp=np.float32([70,66,22])*(1.12-np.clip(DP/1000,0,1)[...,None]*.60); y=r*fr*.90+dp*(1-fr)
    pr=np.clip((n-.30)*7,0,1)[...,None]*gm[...,None]; y+=pr*np.float32([205,225,238])*.42
    y=cv2.resize(np.clip(y,0,255).astype(np.uint8),(W,H-KY),interpolation=cv2.INTER_CUBIC); o[KY:]=y; e=np.linspace(.62,1,16)[:,None,None]; o[KY:KY+16]=(o[KY:KY+16]*e).astype(np.uint8); return o
# --- kutuk
KT_={}
def _kt(i):
    i=int(i)%120
    if i not in KT_: q=cv2.imread(GOL+f'kutuk/{i*3:03d}.png',-1).astype(np.float32); q[...,:3]*=q[...,3:]/255; KT_[i]=q
    return KT_[i]
SPH=1.
def kutuk_(o,a,dy,hz,ay=None):
    "acilar arasi yumusak; hizliyken hareket bulanikligi"
    b=abs(hz)/24*.55; k=max(1,min(7,int(b/3)+2)); q=0
    for j in range(k): x=(a+(j-(k-1)/2)*(b/max(1,k)))/3; i=math.floor(x); u=x-i; q=q+(_kt(i)*(1-u)+_kt(i+1)*u)/k
    s=R/224*760/q.shape[1]; w,h=q.shape[1]*s,q.shape[0]*s; kk=760/q.shape[1]
    q=q.copy()
    if ay: # ayak golgesi
        yy,xx=np.mgrid[:q.shape[0],:q.shape[1]]; q[...,:3]*=(1-.55*np.exp(-(((xx*kk-250-ay)/95)**2+((yy*kk-(440-224))/34)**2)))[...,None]
    p=q.copy(); p[...,:3]/=np.maximum(q[...,3:]/255,1e-3); p=p.clip(0,255).astype(np.uint8)
    # suya yansima
    y0=int((WL_-CY-dy)/s/kk*1.+440/kk); ys_=p[max(0,y0-int(150/kk)):y0][::-1]
    if len(ys_)>8: z=cv2.GaussianBlur(ys_,(0,0),sigmaX=3,sigmaY=5); z[...,3]=(z[...,3]*np.linspace(.62,0,len(z))[:,None]).astype(np.uint8); bin_(o,(z,250/kk,0),CX,WL_,s)
    bin_(o,(p,250/kk,440/kk),CX,CY+dy,s)
WL_=1490; WL=WL_
ORD=(cv2.imread(GOL+'ordek.png',-1),350*1.0,430*1.0) if os.path.exists(GOL+'ordek.png') else None
def yumusak(o,L,rk=(250,248,240)): L=np.clip(L,0,1)[...,None]; o[:]=(o*(1-L)+np.float32(rk)*L).clip(0,255).astype(np.uint8)
def sicra(o,t,x,y,t0,n=60,yas=.8,b=1.,rk=None):
    "damla + ince su perdesi"
    if not 0<=t-t0<yas: return
    r=np.random.default_rng(int(t0*97)+n); q=t-t0; k=2; L=np.zeros((H//k,W//k),np.float32); n=int(n*(9 if n>40 else 3.2))
    for _ in range(n):
        a=r.uniform(-2.75,-.4); v=r.uniform(200,1080)*b*r.uniform(.6,1); vx,vy=v*math.cos(a)*.8,v*math.sin(a); f=lambda z:(x+vx*z,y+vy*z+1500*z*z*b); p,p2=f(q),f(max(0,q-.022)); s=(.8+4.2*r.random()**3)*b*(1-q/yas*.5)
        if p[1]<y+14: cv2.line(L,(int(p2[0]/k*16),int(p2[1]/k*16)),(int(p[0]/k*16),int(p[1]/k*16)),float(r.uniform(.45,1)),max(1,int(s)),cv2.LINE_AA,4)
    L=cv2.max(cv2.GaussianBlur(L,(0,0),.8),cv2.GaussianBlur(L,(0,0),5)*1.1); yumusak(o,cv2.resize(L,(W,H))*.95*min(1,(yas-q)/.25))
KG=None
def kopuk(o,x,y,t,w=520,yon=1):
    global KG
    if KG is None: KG=per(512,14,5,6)
    yy,xx=np.mgrid[int(y)-46:int(y)+66,0:W].astype(np.float32); u=(x-xx)*yon/w; m=np.clip(u*9,0,1)*np.clip(1-u,0,1)**1.2; v=(yy-y)/(14+44*np.clip(u,0,1)); m=m*np.exp(-v*v); n=cv2.remap(KG,((xx*1.1+t*260*yon)%512).astype(np.float32),((yy*3.1)%512).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); L=np.clip((n-.60+.30*m)*3.4,0,1)*m; r=o[int(y)-46:int(y)+66]; yumusak(r,L*.95)
def halka(o,x,y,t,n=3,w=230,hiz=1.):
    y0,y1=max(0,int(y)-110),min(H,int(y)+110); L=np.zeros((y1-y0,W),np.float32)
    for i in range(n): p=(t*hiz*.5+i/n)%1; e=w*(.45+.75*p); cv2.ellipse(L,(int(x*8),int((y-y0)*8)),(int(e*8),int(e*.17*8)),0,0,360,float((1-p)*min(1,p*5)*.55),3,cv2.LINE_AA,3)
    L=cv2.GaussianBlur(L,(0,0),1.6); G2=np.roll(L,5,0); r=o[y0:y1]; r[:]=(r*(1-G2[...,None]*.45)).astype(np.uint8); yumusak(r,L,(236,226,205))
def damla(o,L): yumusak(o,cv2.GaussianBlur(L,(0,0),.8),(250,244,232))
def kisi_boya(im): return im
def renk_(o,t):
    x=o.astype(np.float32)/255; x=x+.12*(x*x*(3-2*x)-x); l=x.mean(2,keepdims=True); x=x*(1+np.float32([-.045,.0,.035])*l)+np.float32([.012,.005,0])*(1-l)**3; return (np.clip(x*VG,0,1)*255).astype(np.uint8)
def kus(o,t):
    "uzakta suzulen kuslar: ince kanat, govde"
    k=4; L=np.zeros((420*k,W*k),np.float32) if 0 else None
    for i in range(4):
        x=(180+i*95+38*t*2+i*i*20)%1300-100; y=230+34*math.sin(i*2.1)+10*math.sin(t+i); c=math.sin(t*(5.2+.4*i)+i*2); z=9+2*(i%3); P=[]
        for sg in(-1,1): P.append([(x,y),(x+sg*z*.55,y-z*(.30+.28*c)),(x+sg*z*1.25,y-z*(.10+.55*c))])
        for p in P: q=np.array(p); u=np.linspace(0,1,9)[:,None]; b=(1-u)**2*q[0]+2*u*(1-u)*q[1]+u*u*q[2]; [cv2.line(o,tuple((b[j]*16).astype(int).tolist()),tuple((b[j+1]*16).astype(int).tolist()),(88,80,78),2 if j<4 else 1,cv2.LINE_AA,4) for j in range(8)]
        cv2.ellipse(o,(int(x*16),int(y*16)),(int(z*.36*16),int(z*.13*16)),8,0,360,(80,72,70),-1,cv2.LINE_AA,4)
def kask_(t): j=adam(t)[1]; p=otb(j); x,y=nokta(t,p[0],p[1]); return x-6,y+30
def meta(j): return json.load(open(f'{K}k2/otur/{j:03d}.json'))
PAN=0
def kare(n):
    global CX,PAN
    t=n/FPS; PAN=175*S(10.95,11.6,t)*(1-S(11.95,12.5,t))-165*S(12.0,12.6,t)*(1-S(12.95,13.6,t))+185*S(15.05,15.7,t); CX=520-PAN; o=su(t*.7,3); kus(o,t*.25+6.2); v=hiz(ek(t)); th=teta(t) if t>=T0 else 0; a=aci(ek(t))+th; vt=(teta(t+.02)-teta(t-.02))/.04 if t>T0+.5 else 0; hz=v if t<T0+.5 else vt
    bob=7*math.sin(t*2.1); halka(o,CX+50,WL+2,t,3,400+abs(hz)*.30); dl=abs(hz)>120
    if dl: g=1 if hz>0 else -1; kopuk(o,CX-(190*g if hz>0 else -330),WL+4,t*1.5,320,g)
    kutuk_(o,a,bob,hz,8 if t<T0 or teta(t)<25 else None)
    # suyun altinda kalan kisim
    w=su(t*.7,3); m=np.zeros((H,1,1),np.float32); m[WL:,0]=np.clip(np.linspace(.35,1.15,H-WL)*1.9,0,1)[:,None]; b=o[WL:].astype(np.float32); o[WL:]=(b*(1-m[WL:])+w[WL:]*m[WL:]).astype(np.uint8)
    L=np.zeros((90,W),np.float32); xx=np.arange(W); q=(xx-CX-40)/235.; y=30+15*np.sqrt(np.clip(1-q*q,0,1))+2.2*np.sin(xx/17+t*5)+1.6*np.sin(xx/7-t*8); i=np.abs(q)<1; cv2.polylines(L,[np.int32(np.stack([xx[i]*8,y[i]*8],1))],False,.62,5,cv2.LINE_AA,3); r=o[WL-26:WL+64]; yumusak(r,cv2.GaussianBlur(L,(0,0),2.2),(244,240,228))
    if t<T0:
        i=min(121.5,t*12); im=kr('den',i); dn=sum(alt('den',max(0,min(121.5,i+d))) for d in(-1,-.5,0,.5,1))/5-10*min(1,abs(v)/300); c=S(9.75,T0,t); dn=dn*(1-c)+DN0*c
        bin_(o,(im,HIP[0]+2,dn),CX,CY-R+bob+14,SC,egim(t)*(1-S(9.7,T0,t)))
    elif teta(t)<560:
        im,j,x,y,tt,ex,ey=adam(t); y+=1100*max(0,t-15.92); bb=im.b; h,ww=im.shape[:2]
        if abs(ex-1)>.004: im=cv2.resize(np.asarray(im),(int(ww*ex),int(h*ey)),interpolation=cv2.INTER_AREA).view(Spr); im.b=bb
        k=o[WL+6:].copy(); bin_(o,(im,HIP[0]*ex,HIP[1]*ey),x,y,SC,tt); s_=np.clip(np.linspace(.0,1.3,H-WL-6)*2.6,0,1)[:,None,None]; o[WL+6:]=(o[WL+6:]*(1-s_)+k*s_).astype(np.uint8)
    if dl: sicra(o,(t*1.3)%.8,CX-190*(1 if hz>0 else -1),WL,0,20,.6,.42*min(1.2,abs(hz)/400))
    for c,x_,n_,b_ in((DAL[0],CX+430,110,1.2),(DAL[0]+.09,CX+330,60,1.),(DAL[1],CX-400,70,.95),(DAL[1]+.1,CX-300,60,1.05),(DAL[2],CX+430,110,1.15),(DAL[2]+.1,CX+330,60,.9)):
        sicra(o,t-c,x_,WL,0,n_,1.1,b_); 0<t-c<1.6 and halka(o,x_,WL+26,t-c,3,300)
    L=np.zeros((H,W),np.float32); var=0
    for c0,c1 in((DAL[0]+.3,DAL[1]),(DAL[2]+.3,16.8)): # kabarciklar
        for k in range(18):
            q=(t-c0)*1.5+k*.41; p=q%1; x_=CX+(330-560*s01(c0,c1,t) if c0<14 else 300)+55*math.sin(k*2.4)
            if c0+.05*k<t<c1: var=1; cv2.circle(L,(int(x_),int(WL+90-84*p)),int(4+9*p*(k%3+1)/2),.75,2,cv2.LINE_AA)
    if 13.4<t<15.3: # ustunden su damlar
        for k in range(26):
            p=((t*1.7+k*.37)%1); x_,y_=nokta(t,700+(k*83)%360,(330,600,720,880)[k%4]); al_=1-S(14.4,15.3,t); y2=y_+420*p*p
            if y2<CY-R+20 and (k%5)/5<al_: var=1; cv2.ellipse(L,(int(x_),int(y2)),(3,8),0,0,360,.9,-1,cv2.LINE_AA)
    if 13.86<t<14.80: # agzindan su
        A=meta(int(min(135,(t-T0)*24)))['agiz']; x_,y_=nokta(t,A[0],A[1])
        for k in range(150):
            u=(t-13.88)-k*.0032
            if 0<u<.62: var=1; rr=np.random.default_rng(k); cv2.circle(L,(int(x_-4-(520+90*rr.random())*u),int(y_-(330+70*rr.random())*u+1350*u*u)),int(2+4.5*rr.random()**2*(1+u)),float(.95-.5*u),-1,cv2.LINE_AA)
    if var: damla(o,L)
    if t>7.72:
        x,y,rr=ordek(t); s=.36
        if ORD[0] is not None: bin_(o,(ORD[0],350,428),x,y+4,s,rr)
    o=renk_(kamera(o,t),t); filigran(o,t); return o
if __name__=='__main__': hazir(); calistir(kare,SURE,globals())
