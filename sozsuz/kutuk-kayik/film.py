from motor import *
import motor
PN=None
def panoy():
    y=K+'pano.png'
    if os.path.exists(y): return cv2.imread(y)
    p=cv2.imread(K+'yaz.png',-1)[:,::-1].astype(np.float32)/255; w,h=3240,1000; yy=np.linspace(0,1,h)[:,None,None]
    g=np.repeat(renk(98,160,214)*(1-yy)+renk(255,226,178)*yy,w,1).astype(np.float32); c=np.clip((fbm(w,h,760,150,7,21)-.52)/.25,0,1)[...,None]*(1-.6*yy); q=fbm(w,h,420,100,6,22)[...,None]; g=g*(1-c*.92)+c*.92*(renk(255,240,222)*(.88+.14*q))
    al=p[...,3:]; c=p[...,:3]; l=c.mean(2,keepdims=True); hz=np.clip((590-np.arange(1000))/300,0,1)[:,None,None]; c=np.where((l<.12)&(hz>.05),renk(120,130,140)*.8,c); mv=np.clip(hz*2,0,1)*np.clip((l-.35)/.15,0,1); c=c*(1-.42*mv)+.42*mv*renk(228,214,206); c=np.clip((c-.45)*1.25+.50,0,1)*np.float32([.86,1.,1.09])
    sis=np.exp(-((np.arange(1000)-600)/70.)**2)[:,None,None]*fbm(w,h,500,60,4,5)[...,None]*.55; o=g*(1-al)+c*al; o=o*(1-sis)+sis*renk(255,238,214); o=u8(np.clip(o,0,1)); cv2.imwrite(y,o); return o
def doku(ad,f):
    y=K+ad+'.png'
    if not os.path.exists(y): cv2.imwrite(y,f())
    return cv2.imread(y)
def per(N,sx,n,t):
    r=np.random.default_rng(t); a=np.zeros((N,N),np.float32); g=1.
    for i in range(n): m=int(sx*2**i); q=np.pad(r.random((m,m)).astype(np.float32),2,mode='wrap'); z=N/m; q=cv2.resize(q,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); o=int(round(2*z)); a+=g*q[o:o+N,o:o+N]; g*=.6
    return (a-a.min())/(a.max()-a.min())
def cakil(N=2048):
    r=np.random.default_rng(8); a=np.zeros((N,N,3),np.float32)+renk(128,112,92); a*=(.8+.4*per(N,9,6,3))[...,None]; a=np.clip(a*255,0,255).astype(np.uint8)
    for k in range(9000):
        x,y_=r.integers(0,N,2); s=float(r.gamma(2.2,8)+5); b=s*r.uniform(.6,.9); an=float(r.uniform(0,180)); c=np.array([(168,154,136),(140,132,126),(196,178,150),(118,108,104),(176,140,112)][r.integers(5)])*r.uniform(.8,1.12)
        for ox in((0,) if 90<x<N-90 else (-N,0,N)):
            for oy in((0,) if 90<y_<N-90 else (-N,0,N)):
                q=(int(x+ox),int(y_+oy)); cv2.ellipse(a,(q[0]+4,q[1]+6),(int(s),int(b)),an,0,360,(38,46,54),-1,cv2.LINE_AA); cv2.ellipse(a,q,(int(s),int(b)),an,0,360,tuple(map(float,c[::-1])),-1,cv2.LINE_AA); cv2.ellipse(a,(q[0]-int(s*.2),q[1]-int(b*.25)),(int(s*.55),int(b*.45)),an,0,360,tuple(map(float,np.minimum(255,c[::-1]*1.14))),-1,cv2.LINE_AA)
    return a
P_=panoy(); CK=doku('cakil',cakil); DL=(per(1024,6,5,1)*255).astype(np.uint8); DL=cv2.GaussianBlur(DL,(0,0),2)
SX,SY=np.meshgrid(np.arange(0,W,2),np.arange(KY,H,2)); DD=(SY-HY).astype(np.float32); X0=((SX-540)/DD*CH).astype(np.float32); Z0=(F*CH/DD).astype(np.float32); DP=(SY-KY).astype(np.float32)
def panox(cx,hiz=26):
    ox=int(round(700+cx*hiz))%(3240*2); i=(np.arange(W)+ox)%6480; i=np.where(i<3240,i,6479-i); return P_[:,i]
def su(t,cx=0,bl=0):
    """hareketli su + uzak kiyi"""
    g=panox(cx); o=np.empty((H,W,3),np.uint8); o[:KY]=g[1000-KY:]
    u=lambda s,vx,vz:cv2.remap(DL,(((X0+cx)*s+vx*t)%1024).astype(np.float32),((Z0*s*.55+vz*t)%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)/255-.5
    n=u(150,38,30)+.6*u(330,-60,44); gm=np.clip(DP/160,.12,1)
    mx=np.clip(SX+n*150*gm,0,W-1).astype(np.float32); my=np.clip(999-DP*.92-6+n*230*gm,0,999).astype(np.float32); r=cv2.remap(g,mx,my,cv2.INTER_LINEAR).astype(np.float32)
    fr=np.clip(1.02-DP/900,.28,.92)[...,None]; dp=(renk(26,92,98)*255)*(1-np.clip(DP/1000,0,1)[...,None]*.45); y=r*fr*.94+dp*(1-fr); y+=np.clip((n-.13)*5,0,1)[...,None]*np.float32([120,175,205])*.42*gm[...,None]; y-=np.clip((-n-.12)*4,0,1)[...,None]*34*gm[...,None]
    y=cv2.resize(np.clip(y,0,255).astype(np.uint8),(W,H-KY),interpolation=cv2.INTER_CUBIC); o[KY:]=y; o[KY-2:KY+3]=(o[KY-2:KY+3]*.72).astype(np.uint8)
    if bl: o[:KY]=cv2.blur(o[:KY],(bl|1,1))
    return o
XX=np.arange(W)
def kiyi(o,t,y0,cx=0,eg=0):
    """yakin cakil kiyi; y0: su cizgisi"""
    e=y0+eg*(XX-540)/540+16*np.sin(XX/170+cx)+7*np.sin(XX/61+2)+9*math.sin(t*1.7)+5*np.sin(XX/90+t*2); top=int(e.min())-40; ys=np.arange(top,H)[:,None]; m=np.clip((ys-e[None])/3,0,1)[...,None]
    u=((MX[top:]+cx)*300%2048).astype(np.float32); v=(MZ[top:]*300*.9%2048).astype(np.float32); c=cv2.remap(CK,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32); w=np.clip(1-(ys-e[None])/85,0,1)[...,None]; c=c*(1-.42*w)+0*w; kp=np.exp(-((ys-e[None]-2)/7.)**2)[...,None]*.85+np.exp(-((ys-e[None]+16)/9.)**2)[...,None]*.35
    a=o[top:].astype(np.float32); a=a*(1-m)+c*m; a=a*(1-kp)+np.float32([240,246,246])*kp; o[top:]=a.astype(np.uint8)
S_='stroke="#170d12" stroke-width="9" stroke-linejoin="round"'
KBK=''.join(f'<path d="M{150+i*62} {70+((i*37)%50)}q30 {(-1)**i*8} {70+(i*29)%60} 4" stroke="#4a2c1a" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M{190+i*58} {150+((i*53)%70)}q40 {(-1)**i*6} {80+(i*31)%70} 0" stroke="#4a2c1a" stroke-width="6" fill="none" stroke-linecap="round"/>' for i in range(14))
KTK=f'<path d="M110 50H1030Q1090 60 1090 150T1030 250H110Z" fill="#7c5030" {S_}/><path d="M112 190H1060Q1050 240 1030 250H110Z" fill="#5a3722"/>{KBK}<path d="M110 50H1030Q1090 60 1090 150T1030 250H110" fill="none" {S_}/><ellipse cx="110" cy="150" rx="58" ry="100" fill="#e2b981" {S_}/><ellipse cx="110" cy="150" rx="40" ry="70" fill="none" stroke="#a8763f" stroke-width="6"/><ellipse cx="110" cy="150" rx="22" ry="38" fill="none" stroke="#a8763f" stroke-width="6"/><path d="M700 52l30-46 22 6-12 42z" fill="#7c5030" {S_}/>'
def oyuk(a): # a: 0..1 oyulma
    x0,x1=560-400*a,560+410*a; d=34+38*a
    return f'<path d="M{x0} 58Q{560} {40-6*a} {x1} 58Q{x1-30} {58+d} 560 {62+d}T{x0} 58Z" fill="#b98450" {S_}/><path d="M{x0+26} 64Q560 {52} {x1-26} 64Q{x1-70} {70+d*.55} 560 {72+d*.55}T{x0+26} 64Z" fill="#7a4e2c"/>'
KAY=lambda g1,g2,g3,ic:(f'<path d="M20 66Q560 -4 1100 66Q1010 104 560 112T20 66Z" fill="{ic}" {S_}/>',f'<path d="M20 66Q300 128 560 128T1100 66Q1072 200 960 236Q560 268 160 236Q48 200 20 66Z" fill="{g1}" {S_}/><path d="M60 170Q300 214 560 214T1062 170Q1030 216 960 236Q560 268 160 236Q92 216 60 170Z" fill="{g2}"/><path d="M20 66Q300 128 560 128T1100 66" fill="none" stroke="{g3}" stroke-width="15"/>'+f'<path d="M20 66Q300 128 560 128T1100 66Q1072 200 960 236Q560 268 160 236Q48 200 20 66Z" fill="none" {S_}/>')
A1,O1=KAY('#a8703e','#7e5029','#d9a567','#6b4426'); A2,O2=KAY('#e23b32','#a92322','#ffffff','#5a1a1c')
iz=''.join(f'<path d="M{150+i*86} {150+(i*41)%46}q26 8 52 0" stroke="#7e5029" stroke-width="7" fill="none" stroke-linecap="round"/>' for i in range(10))
G=lambda ad,ic:(svg_png(ad,1120,300,ic),560,240)
KT=[G('kt0',KTK),G('kt1',KTK+oyuk(.42)),G('kt2',KTK+oyuk(1.))]; KA,KO=G('ka',A1),G('ko',O1+iz); KKA,KKO=G('kka',A2),G('kko',O2+'<path d="M300 168l90 26-90 20z" fill="#fff"/>')
def boya_(sp):
    im=sp[0].copy(); h=cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2HSV); h[...,0]=np.where((h[...,1]>90)&(h[...,2]>60),(h[...,0].astype(int)+25)%180,h[...,0]); im[...,:3]=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR); return (im,)+sp[1:]
KS=(boya_(KKA),boya_(KKO))
ORD=(svg_png('ordek',300,260,f'<path d="M40 150Q30 226 120 232Q230 236 244 166Q262 140 280 118Q236 128 206 138Q150 132 128 112Q134 40 82 32Q34 34 38 80Q50 104 56 120Q44 132 40 150Z" fill="#8a6a48" {S_}/><path d="M128 112Q134 40 82 32Q34 34 38 80Q50 112 70 118Q104 124 128 112Z" fill="#1f7a4d" {S_}/><path d="M58 116Q90 132 130 114L128 128Q92 144 56 128Z" fill="#fff"/><path d="M44 66L-2 78Q8 98 46 92Z" transform="translate(6 0)" fill="#f2b32c" {S_}/><circle cx="76" cy="66" r="10" fill="#111"/><circle cx="73" cy="62" r="3.5" fill="#fff"/><path d="M110 168Q170 140 226 164Q200 206 140 200Q112 192 110 168Z" fill="#b08d62" {S_}/>'),150,228)
def cisim(o,sp,x,y,s,ac=0,ayna=0,yans=.35,ton=None):
    im,cx,cy=sp
    if ayna: im=im[:,::-1]; cx=im.shape[1]-cx
    if yans: q=cv2.GaussianBlur(im[:int(cy)+4][::-1],(0,0),sigmaX=4,sigmaY=9); q=q.copy(); q[...,3]=(q[...,3]*np.linspace(1,.1,len(q))[:,None]).astype(np.uint8); bin_(o,(q,cx,4),x,y,s,-ac,yans)
    bin_(o,(im,cx,cy),x,y,s,ac,1,ton)
def figur(o,ad,i,x,y,s,ac=0,kes=None,ayna=0,oy=None):
    """kes: bu ekran satirindan asagisi cizilmez (su/tekne)"""
    im=kr(ad,i); im=im[:,::-1] if ayna else im; g=alt(ad,i) if oy is None else oy*1.25
    if kes is None: bin_(o,(im,im.shape[1]/2,g),x,y,s,ac); return
    k=int(kes); al_=o[k:].copy(); bin_(o,(im,im.shape[1]/2,g),x,y,s,ac); o[k:]=al_
def serit(o,ad,i,x,y,s,ayna,oy,c0,c1,ust):
    im=kr(ad,i).copy(); im[:,:int(c0*1.25),3]=0; im[:,int(c1*1.25):,3]=0; im=im[:,::-1] if ayna else im; al_=o[:int(ust)].copy(); bin_(o,(im,im.shape[1]/2,oy*1.25),x,y,s,0,.92); o[:int(ust)]=al_
def golge(o,x,y,w,h=22,a=.42):
    G_=np.zeros((H//4,W//4),np.float32); cv2.ellipse(G_,(int(x/4),int(y/4)),(int(w/4),int(h/4)),0,0,360,1,-1); G_=cv2.resize(cv2.GaussianBlur(G_,(0,0),5),(W,H))[...,None]; y0,y1=max(0,int(y)-140),min(H,int(y)+140); o[y0:y1]=(o[y0:y1]*(1-a*G_[y0:y1])).astype(np.uint8)
def halka(o,x,y,t,n=3,w=230,hiz=1.):
    L=np.zeros((H//2,W//2),np.float32)
    for i in range(n): p=(t*hiz*.6+i/n)%1; cv2.ellipse(L,(int(x/2),int(y/2)),(int(w*(.35+.75*p)/2),int(w*(.35+.75*p)*.2/2)),0,0,360,float((1-p)*.75),2,cv2.LINE_AA)
    L=cv2.resize(cv2.GaussianBlur(L,(0,0),.9),(W,H))[...,None]; y0,y1=max(0,int(y)-90),min(H,int(y)+90); o[y0:y1]=np.clip(o[y0:y1]*(1-L[y0:y1])+L[y0:y1]*np.float32([246,250,250]),0,255).astype(np.uint8)
def kopuk(o,x,y,t,w=520,yon=1):
    r=np.random.default_rng(3); 
    for k in range(46):
        a,b,c=r.random(3); p=(t*(.9+.7*a)+b)%1; px=x-yon*w*p; py=y+(c-.35)*46*(1+p); cv2.ellipse(o,(int(px),int(py)),(int(5+24*a*(1-p*.5)),int(3+6*a)),0,0,360,(248,250,248),-1,cv2.LINE_AA)
def sicra(o,t,x,y,t0,n=60,yas=.8,b=1.,rk=(250,244,232)):
    if not 0<=t-t0<yas: return
    r=np.random.default_rng(int(t0*97)+n); q=t-t0
    for _ in range(n): a=r.uniform(-2.75,-.4); v=r.uniform(260,1050)*b; px=x+v*math.cos(a)*q*.8; py=y+v*math.sin(a)*q+1500*q*q*b; s=r.uniform(3,14)*b*(1-q/yas*.5); (py<y+30) and cv2.ellipse(o,(int(px),int(py)),(int(s),int(s*1.5)),math.degrees(math.atan2(v*math.sin(a)+3000*q*b,v*math.cos(a)))+90,0,360,rk,-1,cv2.LINE_AA)
def yonga(o,t,x,y,t0):
    if not 0<=t-t0<.75: return
    r=np.random.default_rng(int(t0*31)); q=t-t0
    for _ in range(13): a=r.uniform(-2.7,-.5); v=r.uniform(350,900); px=x+v*math.cos(a)*q; py=y+v*math.sin(a)*q+1500*q*q; an=r.uniform(0,360)+700*q; w,h_=r.uniform(14,34),r.uniform(6,12); b=np.int32(cv2.boxPoints(((px,py),(w,h_),an))); cv2.fillConvexPoly(o,b,(120,178,222),cv2.LINE_AA); cv2.polylines(o,[b],True,(20,14,24),3,cv2.LINE_AA)
def kus(o,t):
    for i in range(4): x=(180+i*95+38*t*2+i*i*20)%1300-100; y=250+40*math.sin(i*2.1)+12*math.sin(t+i); w=17+4*math.sin(t*9+i*2); cv2.polylines(o,[np.int32([[x-20,y-w*.6],[x-7,y-2],[x,y+3],[x+7,y-2],[x+20,y-w*.6]])],False,(60,52,60),4,cv2.LINE_AA)
C=[('cagir',2.5),('cocuk',1.35),('su',1.9),('kutuk',2.3),('fikir',1.65),('otur',2.75),('yont1',1.75),('yont2',1.6),('yont3',1.75),('indir',1.7),('cek',3.6),('don',2.8),('bugun',3.6)]
T0=np.r_[0,np.cumsum([c[1] for c in C])]; SURE=float(T0[-1])
def kare(n):
    t=n/FPS; j=min(int(np.searchsorted(T0,t+1e-6,'right')-1),len(C)-1); ad,D=C[j]; q=t-T0[j]; f=q*12
    if ad=='cagir':
        o=su(t); kus(o,t); figur(o,'csalla',(f+3)%12,770,905,.27); kiyi(o,t,1370,0,-40); golge(o,390,1604,170); figur(o,'salla',f%12,390,1600,1.18); o=yakinla(o,1+.10*S(0,D,q),640,980)
    elif ad=='cocuk':
        g=P_[380:940,1500:1815]; o=np.empty((H,W,3),np.uint8); o[:]=cv2.GaussianBlur(cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),3); golge(o,540,1786,210); figur(o,'csalla',f%12,540,1780,1.62); o=yakinla(o,1+.05*q/D,540,900)
    elif ad=='su':
        o=su(t); kus(o,t); x=520+10*math.sin(q*3); k=1440+10*math.sin(q*3.2); halka(o,x,k+8,q,3,300); figur(o,'usu',f%8,x,1790,1.28,kes=k); halka(o,x,k+10,q+.2,2,210); kopuk(o,x+120,k+16,q*.6,330,1); sicra(o,q,x,k,.0,40,.6,.7); o=yakinla(o,1+.05*q/D,540,1100)
    elif ad=='kutuk':
        o=su(t); kus(o,t); x=-260+1050*q/D; y=1330+9*math.sin(q*3); a=2.5*math.sin(q*2.3); halka(o,x+40,y+24,q,3,640); cisim(o,KT[0],x,y+36,.80,a); cisim(o,ORD,x+90,y-138+3*math.sin(q*9),.72,a+3*math.sin(q*6),1,0); kopuk(o,x-300,y+30,q*.5,300)
    elif ad=='fikir':
        o=cv2.GaussianBlur(su(t),(0,0),7); im=kr('yuz',min(19,f)); bin_(o,(im,688,1370),540,1925,1.95+.08*S(.8,1.05,q))
    elif ad=='otur':
        o=su(t); kus(o,t); y=1390; g=min(1,max(0,q-.0)/1.35); a=(7+9*g)*math.sin(q*7.5)*(q<1.55); d=S(1.45,1.95,q); ax=-105*d; px,py=540+190*d,y-70+470*d*d
        halka(o,540,y+34,q,3,620); 
        if d<1: figur(o,'bin',f%12,px,py+95,1.2,ac=-ax+a*.8,kes=y+(-15 if d<.05 else 30),oy=540)
        cisim(o,KT[0],540,y+46,.86,a*.5); sicra(o,q,740,y+20,1.80,110,.95,1.25); 
        if q>1.8: halka(o,735,y+44,q-1.8,3,330,1.6)
        cisim(o,ORD,170,y-10+5*math.sin(q*4),.62,0,1); o=yakinla(o,1+.04*q/D,540,1200)
    elif ad in('yont1','yont3'):
        o=su(t,1.4); kiyi(o,t,1180,1.4,30); s3=ad=='yont3'; v=(f+4)%12; vur=[(m*12+9-4)/12 for m in range(3)]
        if not s3: golge(o,610,1560,470,34); golge(o,300,1596,220); cisim(o,KT[1],650,1580,.80,0,0,0); figur(o,'yont',v,300,1600,1.16); [yonga(o,q,505,1400,z) for z in vur]
        else: golge(o,560,1590,520,36); cisim(o,KA,540,1590,.92,0,0,0); cisim(o,ORD,330,1470,.72,3*math.sin(q*7),0,0); cisim(o,KO,540,1590,.92,0,0,0); golge(o,880,1640,200); figur(o,'yont',v,905,1650,1.1,ayna=1); [yonga(o,q,700,1450,z) for z in vur]
        o=yakinla(o,1+.05*q/D,540,1400)
    elif ad=='yont2':
        o=cv2.GaussianBlur(su(t,1.4),(0,0),3); kiyi(o,t,1000,1.4); golge(o,560,1560,640,40); cisim(o,KT[2],560,1580,1.32,0,0,0); p=((f+4)%12)/12; u=S(0,.55,p)-S(.55,.75,p); kb=svg_png('keser',340,900,f'<path d="M140 230L170 890H214L196 220Z" fill="#7a5030" {S_}/><path d="M60 150Q190 90 300 120L306 236Q180 250 40 300Z" fill="#8d9298" {S_}/><path d="M60 150L40 300 96 272 104 136Z" fill="#c3c8cc"/><path d="M130 116L222 104 230 262 146 276Z" fill="#5a3722" {S_}/><path d="M134 160l92-14M140 210l90-14" stroke="#d9a567" stroke-width="8"/>'); bin_(o,(kb,190,880),860-40*u,1560-150*u,1.1,-58+62*u); [yonga(o,q,540,1330,(m*12+9-4)/12) for m in range(3)]; o=yakinla(o,1.04+.04*q/D,540,1350)
    elif ad=='indir':
        o=su(t,2.2); e=S(0,.8,q); kiyi(o,t,1560,2.2,-60); x=170+390*e; y=1640-270*e+8*math.sin(q*4)*(q>.7); a=(-13)*(1-S(.5,.95,q))+3*math.sin(q*5)*math.exp(-max(0,q-.9)*1.5)*(q>.7); halka(o,x,y+6,q,3,640*S(.5,.9,q)+1); cisim(o,KA,x,y,.90,a,0,.0); cisim(o,ORD,x-30,y-112,.72,a+2*math.sin(q*6),1,0); cisim(o,KO,x,y,.90,a,0,.35*S(.6,.9,q)); sicra(o,q,x+380,y,.55,70,.8,.95); o=yakinla(o,1+.04*q/D,540,1300)
    elif ad in('cek','don'):
        cx=3+1.9*q if ad=='cek' else 14-1.7*q; o=su(t,cx,5); kus(o,t); y=1430+9*math.sin(q*4.1); a=1.8*math.sin(q*4.1+.8); i=(q*14)%16; yn=ad=='don'; X=lambda d:540+(d if not yn else -d)
        halka(o,540,y+4,q,2,700); cisim(o,KA,540,y,.95,a,0,0)
        if yn: figur(o,'cbin',f%12,X(230),y+170,.92,kes=y-120,ayna=1)
        cisim(o,ORD,X(-330 if yn else 330),y-105,.66,a+2*math.sin(q*6),0 if yn else 1,0); figur(o,'cek',i,X(-60),y-55,1.22,ac=a*.5,ayna=yn,oy=536,kes=y-58); cisim(o,KO,540,y,.95,a,0,.35); serit(o,'cek',i,X(-60),y-55,1.22,yn,536,535,655,y-8)
        kopuk(o,X(-400),y+8,q,360,-1 if yn else 1); [sicra(o,q,X(170),y+4,z,16,.45,.45) for z in np.arange(.25,D,16/14)]; o=yakinla(o,1.05-.05*S(0,1,q),540,1250)
    else:
        z=1+.55*(1-S(0,.9,q)); cx=20+2.7*q; o=su(t,cx,7); kus(o,t); y=1430+10*math.sin(q*4.6); a=2.*math.sin(q*4.6+.8); x2=980-95*q; cisim(o,KS[0],x2,1175,.42); figur(o,'mcek',((q*15)+7)%16,x2+40,1152,.54,oy=470,kes=1150,ayna=1); cisim(o,KS[1],x2,1175,.42); halka(o,540,y+4,q,2,720); cisim(o,KKA,540,y,.98,a,0,0); figur(o,'mcocuk',f%12,770,y+170,.92,kes=y-120); figur(o,'mcek',(q*15)%16,430,y-55,1.22,ac=a*.5,oy=470,kes=y-58); cisim(o,KKO,540,y,.98,a,0,.35); kopuk(o,130,y+8,q*1.3,360); cisim(o,ORD,160+30*q,y+150+5*math.sin(q*5),.60,2*math.sin(q*6),1); [sicra(o,q,700 if k%2 else 250,y+4,zz,18,.45,.5) for k,zz in enumerate(np.arange(.2,D,8/15))]; o=yakinla(o,z,540,1330)
    return son(o,t)
if __name__=='__main__': calistir(kare,SURE,globals())
