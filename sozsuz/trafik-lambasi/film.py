from nesne import *
import nesne
def gokp(a):
    w,h=3240,1000; y=np.linspace(0,1,h)[:,None,None]
    if a=='gun': g=renk(150,158,170)*(1-y)+renk(236,214,180)*y; c1,c2=renk(236,226,212),.75
    elif a=='gece': g=renk(16,20,48)*(1-y)+renk(92,70,104)*y; c1,c2=renk(66,64,98),.6
    else: g=renk(70,150,226)*(1-y)+renk(206,234,248)*y; c1,c2=renk(255,255,255),.9
    g=np.repeat(g,w,1).astype(np.float32); c=np.clip((fbm(w,h,800,160,7,31)-.48)/.28,0,1)[...,None]; q=fbm(w,h,400,90,6,32)[...,None]; return g*(1-c*c2)+c*c2*c1*(.84+.18*q)
def pano_(a):
    y=K+f'pano-{a}.png'
    if os.path.exists(y): return cv2.imread(y)
    p=cv2.imread(K+a+'.png',-1).astype(np.float32)/255; g=gokp(a); al=p[...,3:]; c=p[...,:3]; c=np.clip((c-.45)*dict(gun=1.22,gece=1.15,bugun=1.18)[a]+.47,0,1); o=g*(1-al)+c*al
    if a!='bugun':
        s=(np.exp(-((np.arange(1000)-930)/230.)**2)[:,None,None]*.42+.10)*(.55+.6*fbm(3240,1000,700,160,5,9)[...,None]); fr=renk(226,206,178) if a=='gun' else renk(86,74,112); o=o*(1-s)+s*fr
        o=o+cv2.GaussianBlur(np.clip(o-(.86 if a=='gun' else .62),0,1),(0,0),22)*np.float32([.35,.8,1.25])*(.5 if a=='gun' else 2.6)
    o=u8(np.clip(o,0,1)); cv2.imwrite(y,o); return o
def tas(N=2048):
    y=K+'tas.png'
    if os.path.exists(y): return cv2.imread(y)
    r=np.random.default_rng(4); a=np.full((N,N,3),(44,42,46),np.uint8); n=16; h=N//32; w=N//16
    for j in range(32):
        of=(j%2)*w//2
        for i in range(-1,17):
            x0,y0=i*w+of+4,j*h+4; x1,y1=x0+w-9,y0+h-9
            c=np.array([(120,122,130),(104,108,118),(136,134,138),(112,104,104),(96,100,108)][((i%16)*7+j*3)%5])*(.88+.22*((((i%16)*37+j*53)%17)/17))
            for q,m in((0,.72),(1,1.),(2,1.12)):
                X0,Y0,X1,Y1=x0+q*5,y0+q*3,x1-q*8-(q>0)*3,y1-q*7-(q>0)*3; cv2.rectangle(a,(X0+8,Y0),(X1-8,Y1),tuple(map(float,c*m)),-1); cv2.rectangle(a,(X0,Y0+8),(X1,Y1-8),tuple(map(float,c*m)),-1); [cv2.circle(a,p,8,tuple(map(float,c*m)),-1,cv2.LINE_AA) for p in((X0+8,Y0+8),(X1-8,Y0+8),(X0+8,Y1-8),(X1-8,Y1-8))]
    cv2.imwrite(y,a); return a
def asf(N=2048):
    n=fbm(N,N,60,60,5,6)[...,None]; return u8(renk(78,82,92)*(.86+.28*n))
P_={}; TS_=tas(); AS=asf()
TS_f=cv2.GaussianBlur(TS_,(0,0),6)
def yol_(a,cx=0,bl=0):
    if a not in P_: P_[a]=pano_(a)
    g=P_[a]; o=np.empty((H,W,3),np.uint8); ox=int(1330+cx*26); idx=np.clip(np.arange(W)+ox,0,3239); b=946; o[:KY]=g[b-KY:b][:,idx]
    u=(((MX[KY:]+cx)*300)%2048).astype(np.float32); v=((MZ[KY:]*210)%2048).astype(np.float32); T=AS if a=='bugun' else TS_
    y=cv2.remap(T,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)
    if a!='bugun': f=cv2.remap(TS_f,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32); z=np.clip((Zm[KY:]-4.5)/6,0,1)[...,None]; y=y*(1-z)+f*z
    r=o[KY-1:KY-1-(H-KY):-1] if H-KY<KY else o[KY-1::-1]; n=min(len(r),500); R=cv2.GaussianBlur(cv2.resize(r[:n],(W//4,n//4)),(0,0),sigmaX=2,sigmaY=9); R=cv2.resize(R,(W,n)).astype(np.float32); q=np.linspace(.42 if a!='bugun' else .12,0,n)[:,None,None]*(1.3 if a=='gece' else 1); y[:n]=y[:n]*(1-q)+R*q
    y=y*np.float32(dict(gun=[.96,1.02,1.08],gece=[.86,.62,.58],bugun=[1,1,1])[a]); o[KY:]=np.clip(y,0,255).astype(np.uint8); o[KY-4:KY]=(o[KY-4:KY]*.6).astype(np.uint8)
    return cv2.blur(o,(bl|1,1)) if bl else o
def cizgi(o,cx=0):
    """yaya gecidi"""
    for i in range(-3,7):
        X=(i-1.5)*.62; p=[]
        for x,z in((X,5.2),(X+.34,5.2),(X+.34,2.55),(X,2.55)): d_=F*CH/z; p.append([540+x*d_/CH,HY+d_])
        cv2.fillConvexPoly(o,np.int32(np.array(p)*8),(236,238,240),cv2.LINE_AA,3)
def f_(o,ad,i,x,y,s,ay=0,ton=None,g=1):
    im=kr(ad,i); im=im[:,::-1] if ay else im
    if g: golge(o,x,y+4,130*s,20*s)
    bin_(o,(im,im.shape[1]/2,alt(ad,i)),x,y,s,0,1,ton)
EL_=__import__('json').load(open(K+'k2/el_polkol.json'))
def ELP(i): j=i*2; a=int(j); p,r=EL_[f'{a}R'],EL_[f'{a+1}R']; return p[0],p[1]
GT=np.float32([.92,.78,.76])
def kirsal(t,cx=0):
    y=K+'kir.png'
    if not os.path.exists(y):
        w=2400; g=gokp('bugun')[:,:w]*np.float32([.92,.98,1.04]); o=np.zeros((H,w,3),np.float32); o[:1000]=g; o[1000:]=g[-1:]; x=np.arange(w); Y=np.arange(H)[:,None]
        for k,(b,am,c,sd) in enumerate(((800,90,(150,178,190),3),(900,70,(112,160,120),4),(1000,50,(84,142,74),5))):
            e=b+am*(fbm(w,8,700,8,5,sd)[0]*2-1); m=np.clip((Y-e[None])/2,0,1)[...,None]; n=fbm(w,H,90,40,5,sd+9)[...,None]; o=o*(1-m)+m*renk(*c)*(.82+.32*n)
        r=np.random.default_rng(6); o=u8(np.clip(o,0,1))
        for _ in range(46):
            X,yy=int(r.integers(0,w)),int(r.integers(930,1120)); z=(yy-840)/200
            for q in range(7): cc=np.float32([52,112,56])*r.uniform(.75,1.25); cv2.circle(o,(int(X+r.normal(0,26*z)),int(yy-52*z+r.normal(0,20*z))),int(28*z),tuple(map(float,cc)),-1,cv2.LINE_AA)
        cv2.rectangle(o,(0,1330),(w,H),(88,104,122),-1); n=(fbm(w,H-1330,14,12,4,3)[...,None]*.7+.62); o[1330:]=np.clip(o[1330:]*n,0,255); 
        for X in range(-40,w,120): cv2.fillConvexPoly(o,np.int32([[X,1400],[X+58,1400],[X+34,1500],[X-34,1500]]),(40,58,84),cv2.LINE_AA)
        for yy,hh in((1404,14),(1478,20)): cv2.rectangle(o,(0,yy),(w,yy+hh),(150,150,158),-1); cv2.rectangle(o,(0,yy+hh),(w,yy+hh+7),(40,34,38),-1)
        cv2.imwrite(y,o)
    return cv2.imread(y)[:,int(300+cx):int(300+cx)+W].copy()
def yazi(o,s,x,y,b,a=1.,renk_=(255,255,255)):
    from PIL import Image,ImageDraw,ImageFont
    f=yf(b); im=Image.new('L',(900,int(b*1.5))); ImageDraw.Draw(im).text((450,b*.75),s,255,f,anchor='mm',stroke_width=0); d=np.array(im,np.float32)[...,None]/255; e=cv2.dilate(d,np.ones((13,13)))[...,None]; 
    x0,y0=int(x-450),int(y-b*.75); X0=max(0,x0); X1=min(W,x0+900); q=slice(X0-x0,X1-x0); r=o[y0:y0+len(d),X0:X1].astype(np.float32); e=e[:,q]*a; d=d[:,q]*a; r=r*(1-e)+e*np.float32([28,18,20]); r=r*(1-d)+d*np.float32(renk_[::-1]); o[y0:y0+len(d),X0:X1]=r.astype(np.uint8)
@functools.lru_cache(None)
def yf(b):
    from PIL import ImageFont; return ImageFont.truetype('/tmp/fg.ttf',b)
def is_yuz(im):
    """birkac gri is lekesi; ten gorunur kalir"""
    im=im.copy(); h,w=im.shape[:2]; m=np.zeros((h//2,w//2),np.float32); r=np.random.default_rng(3)
    for x,y,b in((.405,.505,.030),(.575,.40,.026),(.50,.455,.014),(.585,.545,.018),(.44,.375,.016),(.46,.14,.05),(.60,.22,.035),(.33,.70,.06),(.62,.80,.07),(.45,.92,.06),(.68,.66,.04)):
        for _ in range(7): cv2.circle(m,(int((x+r.normal(0,b*.55))*w/2),int((y+r.normal(0,b*.4))*h/2)),int(r.uniform(.35,.75)*b*w/2),1.,-1,cv2.LINE_AA)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),1.5),(w,h))[...,None]*.72; im[...,:3]=(im[...,:3]*(1-m)+m*np.float32([92,84,82])).astype(np.uint8); return im
C=[('koku',2.3),('sis',1.7),('puf',2.4),('isli',2.3),('geri',1.5),('kaos',3.2),('bekle',2.4),('polis',2.1),('tren',3.6),('kur',3.0),('fener',2.5),('dur',3.2),('gec',4.0),('son',2.4)]
T0=np.r_[0,np.cumsum([c[1] for c in C])]; SURE=float(T0[-1])
def kare(n):
    t=n/FPS; j=min(int(np.searchsorted(T0,t+1e-6,'right')-1),len(C)-1); ad,D=C[j]; q=t-T0[j]; ters=ad=='geri'
    if ters: q0=q; ad='puf'; D=2.4; q=max(0,1.95-q*1.45); t=30+q
    f=q*12; L=lambda a,b,u:a+(b-a)*u
    if ad=='kaos':
        o=yol_('gun',.0); araba(o,2,1500-560*q,1010,.44,t,-560*q,1); araba(o,1,-700+760*q,1130,.60,t,760*q,0)
        x=300+60*S(0,.45,q); f_(o,'urk',min(17,f),x,1490,1.12); araba(o,0,-1000+1850*max(0,q-.12),1640,1.12,t,1850*q,0); araba(o,2,2350-1250*max(0,q-.9),1560,.98,t,-1250*q,1,at_no=1)
        a=S(.25,.5,q)*(1-S(2.1,2.4,q)); a and yazi(o,'1868',540,330,130,a); o=yakinla(o,1+.05*q/D,460,1300)
    elif ad=='bekle':
        o=yol_('gun',-9); araba(o,1,1500-900*q,1120,.62,t,-900*q,1); f_(o,'cbekle',f%16,760,1560,1.05); f_(o,'hbekle',f%16,370,1540,1.18); araba(o,0,-900+1500*max(0,q-.35),1830,1.28,t,1500*q,0); o=yakinla(o,1.04+.05*q/D,540,1200)
    elif ad=='polis':
        o=yol_('gun',7); araba(o,2,-500+620*q,1060,.52,t,620*q,0); araba(o,0,1500-700*q,1180,.66,t,-700*q,1); f_(o,'polel',f%12,540,1530,1.22); araba(o,1,-900+1300*max(0,q-.2),1800,1.2,t,1300*q,0,at_no=0); o=yakinla(o,1.02+.05*q/D,540,1200)
    elif ad=='tren':
        o=kirsal(t); kl=S(.9,1.25,q); e=S(0,2.2,q); x=-560+1010*(1-(1-min(1,q/2.1))**2.2); sx,sy=880,1390; cv2.rectangle(o,(sx-13,640),(sx+13,sy),(18,13,23),-1); cv2.rectangle(o,(sx-7,646),(sx+7,sy),(236,240,244),-1); cv2.rectangle(o,(sx-7,1000),(sx+7,1060),(40,52,216),-1); bas(o,KOL,sx,700,.72,72*(1-kl),1); rk='k' if kl>.5 else 'y'; bin_(o,FENER[rk],sx,650,.36); isik(o,sx,605,130,RC[rk],.5)
        tren(o,x,1510,.92,x); dx=x+.92*237; duman(o,dx,1510-.92*530,q+3,12,60,420,(240,240,244),.75,2,1.1); [duman(o,x+230,1500,(q-1.2)*1.4,9,150,150,(246,246,248),.6*(1-S(2.2,2.9,q)),7)] if q>1.2 else 0
        f_(o,'muhyuru' if q<1.3 else 'muhsev',(q*15)%14 if q<1.3 else f%12,-170+290*min(q,1.3),1720,1.02); o=yakinla(o,1+.10*S(.6,1.6,q),800,900)
    elif ad=='kur':
        o=yol_('gun',1); araba(o,2,1300-120*q,1040,.46,0,0,1,0); z=lambda a:(lambda u:(1-u)**2*(1 if u<1 else 0))(s01(a,a+.28,q)); sq=lambda a:1+.05*math.sin(26*(q-a))*math.exp(-7*(q-a))*(q>a)
        y=1600; s=.93; dy=-1700*z(.05); golge(o,560,y,150,24); bin_(o,DIR,560,y+dy,s)
        if q>.75: ka=S(1.55,1.95,q); d2=-1200*z(.8); [bas(o,KOL,560,y-1075*s+d2,s*.9,(78-78*ka),k) for k in(0,1)]
        if q>1.15: d3=-900*z(1.15); bin_(o,FENER['s'],560,y-1165*s+d3,s*sq(1.43)); levye(o,560,y,s,0)
        for z0 in(.33,): duman(o,560,1610,q-z0+.2,14,260,110,(214,204,190),.7*(1-S(.5,.9,q-z0)),3) if q>z0 else 0
        f_(o,'muhsev',f%12,215,1660,1.02); f_(o,'cocuk' if 0 else 'cbekle',f%16,905,1680,1.02); o=yakinla(o,1.0+.0*q,540,1000)
    elif ad=='fener':
        o=cv2.GaussianBlur(cv2.resize(yol_('gece',4)[150:950,200:650],(W,H)),(0,0),9); k='s' if q<.45 else ('y' if q<1.55 else 'k'); s=2.35; g=(.85+.15*math.sin(q*31)*math.sin(q*13)); [bas(o,KOL,540,1620,1.5,78 if q<1.55 else 78-78*S(1.5,1.75,q),m) for m in(0,1)]; bin_(o,DIR,540,1500+1160*s,s); bin_(o,FENER[k],540,1500,s*(1+.03*math.sin(20*q)*math.exp(-6*((q-.45)%1.1))))
        if k!='s': isik(o,540,1500-126*s,760,RC[k],.55*g)
        o=yakinla(o,1+.06*q/D,540,1200)
    elif ad=='dur':
        o=yol_('gece',1); u=S(.55,.95,q); kl=S(.6,.95,q); br=S(.8,1.9,q); xx=-1550+(1300*min(q,.9)+420*(1-math.exp(-max(0,q-.9)*2.6))); ks=1-S(1.3,1.9,q); araba(o,0,xx-60,1330,.80,t if ks>.05 else 0,xx,0,ks,ton=GT); araba(o,1,xx-260,1120,.56,t if ks>.05 else 0,xx,0,ks,ton=GT)
        i=float(np.clip((q-.30)*12,0,8.5)); hx,hy=ELP(i); X=965; isaret(o,640,1570,.88,kl,'k' if q>.75 else 'y',u,g=.9+.1*math.sin(q*29),elde=(X-(hx-537.5)*1.10/1.25,1590-(alt('polkol',i)-hy)*1.10/1.25)); f_(o,'polkol',i,X,1590,1.10,1,GT); o=yakinla(o,1+.05*S(.5,1.5,q),700,1100)
    elif ad=='gec':
        o=yol_('gece',2.5); araba(o,1,130,1120,.56,0,0,0,0,ton=GT); araba(o,0,120,1330,.72,0,0,0,0,ton=GT,at_no=0) if 0 else None
        isaret(o,905,1330,.72,1,'k',1,g=.9+.1*math.sin(q*29)); f_(o,'polel',(f/2)%12,1000,1380,.80,1,GT)
        for a,x0,v,y,s in(('muhyuru',-560,390,1500,1.0),('hanim',-130,390,1580,1.10),('cocuk',210,400,1650,1.0)): f_(o,a,(q*15)%14,x0+v*q,y,s,0,GT)
        o=yakinla(o,1.04+.0*q,540,1200)
    elif ad=='koku':
        o=cv2.GaussianBlur(yol_('gece',6),(0,0),8); bin_(o,(kr('koku',min(23,f)),688,1370),470,1925,1.85,0,1,GT); duman(o,930,1700,q+2,16,150,1000,(150,214,140),.62,4,1.5); aa=S(.05,.25,q)*(1-S(1.75,2.0,q)); aa and yazi(o,'LONDON, JANUARY 1869',540,330,66,aa); o=yakinla(o,1+.06*q/D,470,900)
    elif ad=='sis':
        o=yol_('gece',1); a=(2+5*S(.4,1.7,q))*math.sin(q*30)*.25; sk=1+.20*S(.5,1.8,q)+.04*math.sin(q*30); isaret(o,650,1560,.90,1,'k',1,ac=a,sis=sk,g=.7+.3*math.sin(q*24)*math.sin(q*11)); duman(o,650,1500,q+2,18,170,700,(150,214,140),.6,4,1.2); f_(o,'polkok',min(23,f),300,1610,1.12,0,GT); o=yakinla(o,1+.08*S(0,D,q),620,900)
    elif ad=='puf':
        o=yol_('gece',1); t1=.62
        if q<t1+.08: isaret(o,650,1560,.90,1,'k',1,ac=2.5*math.sin(q*38),sis=1.24+.45*S(0,t1,q),g=.8)
        else: bin_(o,DIR,650,1560,.90)
        x=330-560*max(0,q-.08); f_(o,'kac',f%16,x,1640,1.12,1,GT)
        if q>=t1:
            p=q-t1; puf(o,650,640,p,1.05); X=650-180*p; Y=640-900*p+1050*p*p; bin_(o,(FENER['s'][0],160,180),650+330*p,600-760*p+1000*p*p,.72,400*p); [bin_(o,(KOL[0],235,55),650+d*420*p,700-560*p+1000*p*p,.72,d*500*p) for d in(-1,1)]
    elif ad=='isli':
        o=cv2.GaussianBlur(yol_('gece',6),(0,0),8); b=.05*math.exp(-3*q)*math.sin(q*16); bin_(o,(is_yuz(kr('isli',f%24)),688,1370),540,1925,1.85*(1+b),2*math.sin(q*4),1,GT); duman(o,560,640,q+2,12,110,460,(120,116,122),.8,5,1.1); duman(o,300,1500,q+4,6,60,500,(110,106,112),.5,6,1.); o=yakinla(o,1+.05*q/D,540,900)
    elif ad=='son':
        o=yol_('gece',1); araba(o,1,300+900*q,1090,.50,t,900*q,0,ton=GT); isaret(o,650,1560,.90,1,'k',1,g=.85+.15*math.sin(q*26)*math.sin(q*11)); f_(o,'hanim',(q*15)%14,-120-380*q+160,1420,.9,1,GT); u=S(.5,1.4,q); duman(o,650,1500,q+1,int(4+14*u),170,700,(150,214,140),.6*u,4,1.2)
        if q<1.0: f_(o,'polel',0,300,1610,1.12,0,GT) if 0 else f_(o,'polkok',0,300,1610,1.12,0,GT)
        else: f_(o,'polkok',min(23,((q-1.0)*12)),300,1610,1.12,0,GT)
        o=yakinla(o,1+.55*S(1.5,2.4,q),330,1000)
    if ters:
        g_=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY)[...,None].astype(np.float32); o=(o*.45+g_*np.float32([.72,.55,.42])).clip(0,255).astype(np.uint8); [cv2.line(o,(0,int((yy+q0*900)%H)),(W,int((yy+q0*900)%H)),(210,196,186),2,cv2.LINE_AA) for yy in(200,760,1380)]
        for k in(0,1): p_=np.int32([[470-k*110,470],[570-k*110,405],[570-k*110,535]])+[60,0]; cv2.polylines(o,[p_],True,(28,18,20),22,cv2.LINE_AA); cv2.fillConvexPoly(o,p_,(255,255,255),cv2.LINE_AA)
        yazi(o,'1869' if q0<.7 else '1868',540,660,190); t=n/FPS
    return son(o,t)
if __name__=='__main__': calistir(kare,SURE,globals())
