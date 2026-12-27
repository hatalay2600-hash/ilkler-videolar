"""Kemik paten filmi: python3 film.py kare 10,50,.. | python3 film.py film"""
import cv2,numpy as np,math,sys,os,subprocess,functools
cv2.setNumThreads(2)
K='/home/claude/paten/'; W,H,FPS=1080,1920,30; HY,KY,F=640,870,2160. ; CH=1.5   # ufuk, kiyi, odak, goz yuksekligi
s01=lambda a,b,t:min(1,max(0,(t-a)/(b-a))); S=lambda a,b,t:(lambda u:u*u*(3-2*u))(s01(a,b,t))
def fbm(w,h,sx,sy,n=6,t=1):
    r=np.random.default_rng(t); a=np.zeros((h,w),np.float32); g=1.
    for i in range(n): q=r.random((max(2,int(h/sy*2**i)+3),max(2,int(w/sx*2**i)+3))).astype(np.float32); a+=g*cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC); g*=.52
    return (a-a.min())/(a.max()-a.min())
u8=lambda a:np.clip(a*255,0,255).astype(np.uint8)
def renk(*r): return np.float32(r)[::-1]/255
def gok(aksam):
    w,h=3240,1000; y=np.linspace(0,1,h)[:,None,None]
    if aksam:
        a=renk(10,16,48)*(1-y)+renk(74,66,128)*y; a=a+np.clip((y-.45)/.45,0,1)**2*renk(190,96,96)*.55; a=np.repeat(a,w,1).astype(np.float32); r=np.random.default_rng(3); st=np.zeros((h,w),np.float32)
        for _ in range(900): st[r.integers(0,620),r.integers(0,w)]=r.uniform(.3,1)
        st=np.maximum(st,cv2.GaussianBlur(st,(0,0),1.1)*3); a+=st[...,None]*.9
        x=np.arange(w); au=np.zeros((h,w),np.float32); n=fbm(w,1+8,90,4,5,4)[0]
        for k,(b,amp,g) in enumerate(((330,70,1.),(250,50,.6),(400,40,.45))):
            yb=b+amp*np.sin(x/310+k*2)+amp*.4*np.sin(x/120+k); d=yb[None]-np.arange(h)[:,None]; au+=g*np.where(d>0,np.exp(-d/(130+60*n[None])),np.exp(d/14))*(.45+.75*n[None])
        a+=np.clip(au,0,1.3)[...,None]*renk(70,235,170)*.50; a+=np.clip(np.roll(au,-70,0),0,1)[...,None]*renk(150,70,210)*.16
    else:
        a=renk(66,128,200)*(1-y)+renk(196,222,240)*y; a=np.repeat(a,w,1).astype(np.float32); a+=np.clip((y-.35)/.4,0,1)**2*renk(255,206,150)*.16; c=np.clip((fbm(w,h,900,190,7,8)-.50)/.28,0,1)[...,None]*(1-.55*y); s=fbm(w,h,500,120,6,9)[...,None]; a=a*(1-c*.9)+c*.9*(renk(255,250,242)*(.86+.16*s))
    return np.clip(a,0,1)
def pano(aksam):
    y=K+f'pano-{int(aksam)}.png'
    if os.path.exists(y): return cv2.imread(y)
    p=cv2.imread(K+('aksam' if aksam else 'gun')+'.png',-1).astype(np.float32)/255; g=gok(aksam); al=p[...,3:]; c=p[...,:3]
    if not aksam:
        h_=np.clip((600-np.arange(1000))/330,0,1)[:,None,None]; l=c.mean(2,keepdims=True); c=np.where((l<.16)&(h_>.02),renk(120,146,186)*.8,c); mv=np.clip(h_*2.2,0,1)*np.clip((l-.35)/.2,0,1); c=c*(1-.30*mv)+.30*mv*renk(170,200,232); c=np.clip((c-.5)*1.10+.545,0,1)*np.float32([.98,1.,1.03])
    else: c=np.clip(c*1.45,0,1)
    o=g*(1-al)+c*al
    if aksam: o=o+cv2.GaussianBlur(np.clip(o-.72,0,1)*(np.arange(1000)[:,None,None]>450),(0,0),16)*2.2*np.float32([.35,.75,1.2])
    o=u8(o); cv2.imwrite(y,o); return o
def buz(aksam,N=3072):
    """ustten gorunen buz, kenarlari birlesir; 12 m x 12 m"""
    y=K+f'buz-{int(aksam)}.png'
    if os.path.exists(y): return cv2.imread(y)
    def per(sx,n,t):
        r=np.random.default_rng(t); a=np.zeros((N,N),np.float32); g=1.
        for i in range(n):
            m=int(sx*2**i); q=r.random((m,m)).astype(np.float32); q=np.pad(q,2,mode='wrap'); z=N/m; q=cv2.resize(q,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); o=int(round(2*z)); a+=g*q[o:o+N,o:o+N]; g*=.55
        return (a-a.min())/(a.max()-a.min())
    n1,n2=per(3,7,1),per(7,6,2); a=renk(96,150,178)*(1-n1[...,None])+renk(176,214,228)*n1[...,None]; a*= .90+.16*n2[...,None]; r=np.random.default_rng(11); L=np.zeros((N,N),np.float32); G=np.zeros((N,N),np.float32)
    def cat(x,y_,an,uz,w,d=0):
        p=[(x,y_)]
        while uz>0: an+=r.normal(0,.22); q=r.uniform(25,80); x+=q*math.cos(an); y_+=q*math.sin(an); uz-=q; p.append((x,y_)); 
        for ox in(-N,0,N):
            for oy in(-N,0,N): cv2.polylines(L,[np.int32((np.array(p)+[ox,oy])*8)],False,1.,max(1,int(w)),cv2.LINE_AA,3); cv2.polylines(G,[np.int32((np.array(p)+[ox+w*2+3,oy+3])*8)],False,1.,max(1,int(w*4)),cv2.LINE_AA,3)
        if d<2:
            for q in p[2::4]: 
                if r.random()<.45: cat(*q,an+r.choice([-1,1])*r.uniform(.5,1.2),r.uniform(150,500),max(1,w*.55),d+1)
    for _ in range(13): cat(r.uniform(0,N),r.uniform(0,N),r.uniform(0,6.3),r.uniform(1500,3500),r.uniform(2.5,5))
    for _ in range(1100): x,y_=r.integers(20,N-20,2); cv2.circle(L,(int(x),int(y_)),int(r.integers(2,7)),float(r.uniform(.15,.5)),-1,cv2.LINE_AA)
    a=a*(1-.55*cv2.GaussianBlur(G,(0,0),6)[...,None])+.0; a=a*(1-.8*L[...,None])+.8*L[...,None]*renk(236,246,250)
    k=np.clip((per(5,7,5)-.60)/.14,0,1)[...,None]; a=a*(1-k*.88)+k*.88*(renk(238,244,250)*(.93+.1*per(40,4,6)[...,None])); 
    cz=np.zeros((N,N),np.float32)
    for _ in range(90): x,y_=r.uniform(0,N,2); cv2.ellipse(cz,(int(x),int(y_)),(int(r.uniform(300,900)),int(r.uniform(80,300))),r.uniform(-15,15),0,int(r.uniform(30,80)),float(r.uniform(.2,.5)),1,cv2.LINE_AA)
    a=a*(1-.35*cz[...,None])+.35*cz[...,None]
    if aksam: a=a*np.float32([.72,.50,.40])
    o=u8(a); cv2.imwrite(y,o); return o
PX=256.; ys=np.arange(H)[:,None]; d=np.maximum(ys-HY,40).astype(np.float32); Zm=F*CH/d; MX=((np.arange(W)[None]-540)/d*CH).astype(np.float32); MZ=np.repeat(Zm,W,1).astype(np.float32); uz_=np.clip((Zm[:,0]-6)/9,0,1)[:,None,None]
VG=1-.16*np.clip((((np.arange(W)[None]-540)/760)**2+((ys-880)/1250)**2),0,1.4)[...,None]
RF=np.clip(1-(np.arange(H)-KY)/620,0,1)**1.4
@functools.lru_cache(None)
def dun(ak): p=pano(ak); b=buz(ak); r=cv2.flip(p,0); r=cv2.GaussianBlur(r,(0,0),sigmaX=5,sigmaY=26); return p,b,cv2.GaussianBlur(b,(0,0),7),r
def zemin(ak,cx,kx=1.,bl=0):
    """cx: kameranin yana yolu (m), kx: arka plan orani"""
    p,b,bf,r=dun(ak); o=np.empty((H,W,3),np.uint8); ox=int(round(900+cx*26*kx))%(3240*2); 
    def dil(im):
        P=im.shape[1]; q=ox%(2*P); idx=(np.arange(W)+q)%(2*P); idx=np.where(idx<P,idx,2*P-1-idx); return im[:,idx]
    g=dil(p); o[:KY]=g[1000-KY-0:1000] if KY<=1000 else g[:KY]
    u=(((MX[KY:]+cx)*PX)%3072).astype(np.float32); v=((MZ[KY:]*PX)%3072).astype(np.float32); y=cv2.remap(b,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); f=cv2.remap(bf,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); y=(y*(1-uz_[KY:])+f*uz_[KY:]).astype(np.float32)
    if bl: y=cv2.blur(y,(int(bl)|1,1))
    n=min(1000,H-KY); R=dil(r)[:n].astype(np.float32); a=(RF[KY:KY+n,None,None]*(.62 if ak else .50)); y[:n]=y[:n]*(1-a)+R*a
    o[KY:]=np.clip(y,0,255).astype(np.uint8); o[KY-3:KY+5]=cv2.GaussianBlur(o[KY-10:KY+12],(1,9),0)[7:15]; 
    if bl: o[:KY]=cv2.blur(o[:KY],(max(1,int(bl*.35))|1,1))
    return o
@functools.lru_cache(400)
def kr(ad,i): a=cv2.imread(f'{K}k2/{ad}/{i:03d}.png',-1); assert a is not None,(ad,i); return a
@functools.lru_cache(400)
def alt(ad,i):
    a=kr(ad,i)[...,3]>90
    if (ad=='dusbos' and i>=5) or (ad=='dus2' and i>=15): a=a[:,:int(a.shape[1]*.52)]   # otururken kalca yere degsin
    if (ad=='dusbos' and i in(3,4)) or (ad=='dus2' and i in(13,14)): return int((a.sum(1)>3).nonzero()[0].max())-int(22*(i-(2 if ad=='dusbos' else 12)))
    return int(a.sum(1).__gt__(3).nonzero()[0].max())
def bin_(o,sp,x,y,s,ac=0,al=1.,ton=None):
    """sp: BGRA, (x,y): sprite icindeki (cx,cy) noktasinin ekrandaki yeri"""
    im,cx,cy=sp; c,s_=math.cos(math.radians(ac))*s,math.sin(math.radians(ac))*s; M=np.float32([[c,-s_,x-c*cx+s_*cy],[s_,c,y-s_*cx-c*cy]]); q=im
    h,w=im.shape[:2]; ko=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]])@M.T; x0,y0=np.maximum(np.floor(ko.min(0)).astype(int)-1,0); x1,y1=np.minimum(np.ceil(ko.max(0)).astype(int)+1,[W,H])
    if x1<=x0 or y1<=y0: return
    M[0,2]-=x0; M[1,2]-=y0; pm=q.astype(np.float32); pm[...,:3]*=pm[...,3:]/255; t=cv2.warpAffine(pm,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA); t=np.clip(t,0,255); 
    if ton is not None: t[...,:3]*=ton
    r=o[y0:y1,x0:x1].astype(np.float32); r=r*(1-t[...,3:]/255*al)+t[...,:3]*al; o[y0:y1,x0:x1]=np.clip(r,0,255).astype(np.uint8)
def kisi(o,ad,i,x,y,s,ak=0,yer=.892,golge=1,yans=.26,w=150,ayna=0):
    im=kr(ad,i); im=im[:,::-1] if ayna else im; h,ww=im.shape[:2]; g=alt(ad,i); ton=np.float32([.96,.80,.76]) if ak else None
    if golge:
        G=np.zeros((H//4,W//4),np.float32); cv2.ellipse(G,(int(x/4),int((y+4)/4)),(int(w*s/4),int(15*s/4)+2),0,0,360,1,-1); G=cv2.GaussianBlur(G,(0,0),5); G=cv2.resize(G,(W,H))[max(0,int(y)-150):min(H,int(y)+150),:,None]; o[max(0,int(y)-150):min(H,int(y)+150)]=(o[max(0,int(y)-150):min(H,int(y)+150)]*(1-.42*G)).astype(np.uint8)
    if yans: 
        q=im.copy(); q=q[:g+8][::-1]; q=cv2.GaussianBlur(q,(0,0),sigmaX=2.5,sigmaY=9); q[...,3]=(q[...,3]*np.linspace(1,.15,len(q))[:,None]).astype(np.uint8); bin_(o,(q,ww/2,8),x,y,s,0,yans,ton)
    bin_(o,(im,ww/2,g),x,y,s,0,1.,ton)
def kemik_png():
    y=K+'kemik.png'
    if not os.path.exists(y):
        sv='<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="-450 -150 900 300"><defs><linearGradient id="g" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset=".55" stop-color="#f3e6c6"/><stop offset=".56" stop-color="#cdb79a"/><stop offset="1" stop-color="#b79f86"/></linearGradient></defs><path d="M-250-32Q0-6 250-32C262-92 330-112 366-76 402-44 384-14 372 0 392 20 396 54 366 78 328 106 262 90 250 36Q0 18-250 36C-262 90-326 104-362 76-394 52-386 18-370 2-386-16-396-48-364-76-328-104-262-90-250-32Z" fill="url(#g)" stroke="#170d12" stroke-width="11" stroke-linejoin="round"/><path d="M-342-40Q-318-52-300-36M322-46Q344-52 352-30M-150-6Q0 6 120-4" stroke="#170d12" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'
        open(K+'kemik.html','w').write('<style>*{margin:0;background:transparent}</style>'+sv); subprocess.run(['google-chrome','--headless','--no-sandbox','--hide-scrollbars','--default-background-color=00000000','--window-size=900,300',f'--screenshot={y}',K+'kemik.html'],capture_output=True)
    return cv2.imread(y,-1)
def toz(o,t,x,y,n,yas,t0,hiz=1,b=1.):
    """kar tozu puskurmesi"""
    if not 0<=t-t0<yas: return
    r=np.random.default_rng(int(t0*100)); q=t-t0; L=np.zeros((H//2,W//2),np.float32)
    for _ in range(n): a=r.uniform(-math.pi,0); v=r.uniform(120,620)*b; px=x+v*math.cos(a)*q*1.3; py=y+v*math.sin(a)*q*.75+620*q*q; cv2.circle(L,(int(px/2),int(py/2)),int(r.uniform(2,9)*b*(1-q/yas*.6)),float(1-q/yas),-1,cv2.LINE_AA)
    L=cv2.GaussianBlur(L,(0,0),1.6); L=cv2.resize(L,(W,H))[...,None]*.9; o[:]=np.clip(o*(1-L)+255*L,0,255).astype(np.uint8)
RK=np.random.default_rng(2).random((130,5))
def kar(o,t,hiz=0,guc=1.):
    for a,b,c,d_,e in RK:
        z=.35+1.1*c; x=(a*1400-(hiz*330*z+18)*t+22*math.sin(t*1.3+e*9))%1400-160; y=(b*2100+(70+60*d_)*z*t)%2100-90; r=1.2+3.0*z*d_; u=min(60,hiz*7*z); al=.75*guc
        if u>4: cv2.line(o,(int(x),int(y)),(int(x+u),int(y-u*.06)),(255,255,255),max(1,int(r)),cv2.LINE_AA)
        else: cv2.circle(o,(int(x*8),int(y*8)),int(r*8),(255,255,255),-1,cv2.LINE_AA,3)
def yakinla(o,z,cx=540,cy=1000):
    if abs(z-1)<.002: return o
    return cv2.warpAffine(o,np.float32([[z,0,cx-z*cx],[0,z,cy-z*cy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def filigran(o,t):
    from PIL import Image,ImageDraw,ImageFont
    global _FG
    try: _FG
    except NameError:
        f=ImageFont.truetype('/tmp/fg.ttf',38); im=Image.new('L',(360,60)); ImageDraw.Draw(im).text((8,6),'Halit ATALAY',255,f); _FG=np.array(im,np.float32)[...,None]/255*.20
    x,y=[(70,330),(610,470),(90,1700),(560,1735),(640,300),(80,520)][int(t/2)%6]; a=min(1,(t%2)/.3,(2-t%2)/.3); r=o[y:y+60,x:x+360].astype(np.float32); o[y:y+60,x:x+360]=(r*(1-_FG*a)+255*_FG*a).astype(np.uint8)
KB=(kemik_png(),450,150)
# ---- cekimler: (ad, sure)
C=[('dus',2.2),('kay',1.95),('yuz',1.95),('bag',2.35),('sal',1.85),('on',2.35),('yan',4.0),('uc',2.35),('mod',4.45)]
T0=np.r_[0,np.cumsum([c[1] for c in C])]; SURE=T0[-1]
def kare(n):
    t=n/FPS; j=int(np.searchsorted(T0,t+1e-6,'right')-1); j=min(j,len(C)-1); ad=C[j][0]; q=t-T0[j]; f12=int(q*12+1e-6); D=C[j][1]
    if ad=='dus':
        q+=.25; D+=.25; f12=int(q*12+1e-6)
        x=330+230*S(0,1.35,q)+40*S(1.45,2.2,q); o=zemin(0,.12*q); i=min(26,f12); kisi(o,'dus' if i<13 else 'dusbos',i if i<13 else min(13,i-13),x,1440,1.24,w=170)
        a=q-13/12
        if a>=0: # kemik elden firlar, duser, kayar
            if a<.62: bx,by=x+40+430*a,900-900*a+2180*a*a; ac=-30+620*a
            else: bx,by=x*0+(330+230+40+306)+260*(a-.62),1180; by=1190; ac=-8+3*math.sin(a*20)*math.exp(-(a-.62)*6)
            if a>=.62: by-=60*abs(math.sin((a-.62)*13))*math.exp(-(a-.62)*7)
            bin_(o,KB,min(bx,1000),by if a>=.62 else min(by,1190),.27,ac)
        toz(o,q,x-20,1430,46,.7,1.5); toz(o,q,900,1200,16,.45,1.70,b=.6); o=yakinla(o,1.0+.05*q/D,540,1200)
    elif ad=='kay':
        v=7.2; cx=2+v*q-.9*q*q; o=zemin(0,cx,1.2,34*(1-.45*q/D)); y=1290+5*math.sin(q*31); x=430+190*S(0,D,q)
        L=np.zeros((H,W,4),np.uint8); g=(KB[0][::-1].copy(),450,150); g[0][...,3]=(g[0][...,3]*.30).astype(np.uint8); bin_(o,g,x,y+118,.98,0,1); bin_(o,KB,x,y,1.0,-2+1.8*math.sin(q*9)); 
        for k in range(26):
            r=np.random.default_rng(k); ph=(q*2.6+r.random())%1; px=x-370-520*ph; py=y+75-150*ph*r.random()+30*ph; cv2.circle(o,(int(px),int(py)),int(3+11*r.random()*(1-ph)),(255,255,255),-1,cv2.LINE_AA)
        o=yakinla(o,1.12-.10*q/D,540,1290)
    elif ad=='yuz':
        o=zemin(0,.3+.1*q); o=cv2.GaussianBlur(o,(0,0),7); i=min(22,f12); im=kr('yuz',i); z=1.92+.10*S(1.05,1.35,q); bin_(o,(im,430,856),540,1925,z); a=max(0,1-abs(q-1.2)/.5)
    elif ad=='bag':
        o=zemin(0,1.0); o=cv2.GaussianBlur(o,(0,0),2.2); i=min(27,f12); z=1.14+.05*q/D; im=kr('bag2',i); a=(im[...,3]>60).any(1).nonzero()[0].max(); G=np.zeros((H//4,W//4),np.float32); cv2.ellipse(G,(135,354),(100,9),0,0,360,1,-1); G=cv2.resize(cv2.GaussianBlur(G,(0,0),6),(W,H))[...,None]; o=(o*(1-.45*G)).astype(np.uint8); bin_(o,(im,540,a),540,1420,z)
    elif ad=='sal':
        o=zemin(0,1.1+.5*S(.9,D,q)); i=min(21,f12); kisi(o,'sal',i,520+14*math.sin(q*5),1440,1.17,yer=.865,w=170); o=yakinla(o,1.0+.06*q/D,540,1100)
    elif ad=='on':
        cx=1.7+.9*q+.75*q*q; o=zemin(0,cx,1,4+7*q/D); kisi(o,'iton',f12%14,520+50*q/D,1450,1.16,yer=.864,w=170); kar(o,t,.8*q/D,.8)
        if f12%14 in(3,4,5): toz(o,q,430,1440,12,.3,math.floor(f12/14)*14/12+3/12,b=.45)
        o=yakinla(o,1.0+.16*S(0,D,q),540,900); return son(o,t,0)
    elif ad=='yan':
        cx=5+6.2*q; o=zemin(0,cx,1.05,22); 
        for a_,t_,yy,s,sg in(('kadinsal',.75,1235,.86,0),('gencsal',2.0,1215,.84,0)):
            xx=1300-(q-t_)*760
            if -300<xx<1350: kisi(o,a_,int(t*12.5)%10,xx,yy,s,yer=.93 if 'genc' in a_ else .905,w=130)
        kisi(o,'it',int(q*14)%14,500+45*math.sin(q*1.5),1455,1.30,yer=.864,w=190); toz(o,q%.99,330,1450,20,.4,.28,b=.6); kar(o,t,2.1,.85); o=yakinla(o,1.05-.05*S(0,1,q),540,1200); return son(o,t,0)
    elif ad=='uc':
        cx=32+5.2*q; o=zemin(0,cx,1,18); kisi(o,'kadinit',int(q*13+5)%14,250+20*q,1245,.98,yer=.875,w=130); kisi(o,'gencit',int(q*13+9)%14,850-12*q,1275,1.0,yer=.875,w=130); kisi(o,'it',int(q*14)%14,520,1470,1.25,yer=.864,w=190); kar(o,t,1.7,.85); z=1+1.9*S(1.65,D,q)**1.6; o=yakinla(o,z,540,1440); return son(o,t,0)
    else:
        z=1+1.9*(1-S(0,.75,q)); du=f12>=32-4
        t2=2.45
        if q<t2: cx=3.4*q; o=zemin(1,cx,1,10); kisi(o,'suz',int(q*13)%16,520,1470,1.27,1,.89,w=165)
        else: k=q-t2; cx=3.4*t2+3.4*(k-.33*k*k*(k<1.5)) if k<1.45 else 3.4*t2+3.4*(1.45-.33*1.45**2); o=zemin(1,cx,1,8*(k<1.2)); i=min(20,int(k*12)); kisi(o,'dus2',i,520,1455,1.27,1,.89,w=180); toz(o,k,500,1445,46,.7,1.27)
        kar(o,t,.35 if q<t2 else .1,.8); o=yakinla(o,z,540,1440); return son(o,t,1)
    kar(o,t,.05 if ad!='kay' else 1.6,.8); return son(o,t,0)
def son(o,t,ak): 
    o=(o*VG).clip(0,255).astype(np.uint8); filigran(o,t); return o
if __name__=='__main__':
    if sys.argv[1]=='kare':
        for n in sys.argv[2].split(','): cv2.imwrite(f'{K}on/{int(n):04d}.jpg',kare(int(n)))
    else:
        N=int(round(SURE*FPS)); a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,N); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p',sys.argv[4] if len(sys.argv)>4 else K+'sessiz.mp4'],stdin=subprocess.PIPE)
        for n in range(a,min(b,N)): p.stdin.write(kare(n).tobytes())
        p.stdin.close(); p.wait(); print('bitti',SURE)
