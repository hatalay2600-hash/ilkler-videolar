from motor import *
import motor
S_='stroke="#170d12" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
def sp(ad,w,h,cx,cy,ic): return (svg_png(ad,w,h,ic),cx,cy)
BAL=sp('balon',900,1160,450,1130,'<defs><clipPath id="c"><path d="M450 20C700 20 860 200 860 420C860 640 640 780 560 930H340C260 780 40 640 40 420C40 200 200 20 450 20Z"/></clipPath><radialGradient id="g" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#1a0a30" stop-opacity=".45"/></radialGradient></defs><g clip-path="url(#c)"><rect width="900" height="1000" fill="#f6e7c4"/><path d="M450 0C300 200 280 600 400 960H500C620 600 600 200 450 0Z" fill="#d8443a"/><path d="M200 0C20 200 60 700 330 960H400C240 600 260 200 420 0ZM700 0C880 200 840 700 570 960H500C660 600 640 200 480 0Z" fill="#f6e7c4"/><path d="M200 0C20 200 60 700 330 960L0 900V0ZM700 0C880 200 840 700 570 960L900 900V0Z" fill="#d8443a"/><path d="M0 400Q450 540 900 400V470Q450 610 0 470Z" fill="#e8b23a" stroke="#170d12" stroke-width="7"/></g><path d="M450 20C700 20 860 200 860 420C860 640 640 780 560 930H340C260 780 40 640 40 420C40 200 200 20 450 20Z" fill="url(#g)" '+S_+'/><path d="M340 930H560V964H340Z" fill="#a8733c" '+S_+'/><path d="M350 964L440 1124M550 964L460 1124M450 964V1130" stroke="#170d12" stroke-width="8"/>')
KAP=sp('kapali',300,760,150,740,'<path d="M150 20Q176 200 214 520Q222 600 196 640L170 610 150 650 130 610 104 640Q78 600 86 520Q124 200 150 20Z" fill="#fbf3dc" '+S_+'/><path d="M150 20Q160 300 150 650M150 20Q190 300 170 610M150 20Q110 300 130 610" stroke="#b99e74" stroke-width="7" fill="none"/><path d="M150 60Q176 200 214 520Q222 600 196 640L182 624Q200 400 150 60Z" fill="#d8c49a" opacity=".7"/><path d="M104 640L60 740M196 640L240 740M130 612L110 740M170 612L190 740" stroke="#170d12" stroke-width="6"/>')
ACK=sp('acik',1300,980,650,960,'<defs><linearGradient id="g" x2="1" y2=".6"><stop offset="0" stop-color="#fffdf2"/><stop offset=".6" stop-color="#f3e6c4"/><stop offset="1" stop-color="#cdb585"/></linearGradient></defs>'+''.join(f'<path d="M{x} {y}L{650+(x-650)*.16:.0f} 960" stroke="#170d12" stroke-width="6"/>' for x,y in((60,440),(210,476),(370,496),(530,506),(770,506),(930,496),(1090,476),(1240,440)))+'<path d="M40 430C60 170 330 24 650 24S1240 170 1260 430Q1190 400 1130 462Q1050 410 980 480Q890 424 810 496Q730 434 650 500Q570 434 490 496Q410 424 320 480Q250 410 170 462Q110 400 40 430Z" fill="url(#g)" '+S_+'/><path d="M650 24C420 60 330 260 320 480M650 24C540 90 490 280 490 496M650 24V500M650 24C760 90 810 280 810 496M650 24C880 60 970 260 980 480M650 24C300 40 180 240 170 462M650 24C1000 40 1120 240 1130 462" stroke="#a88c5c" stroke-width="7" fill="none"/><path d="M170 462Q250 410 320 480Q410 424 490 496Q570 434 650 500Q730 434 810 496Q890 424 980 480Q1050 410 1130 462" stroke="#170d12" stroke-width="9" fill="none"/>')
hs=''.join(f'<path d="M{20+k*4} {24+k*30}Q160 {48+k*30} {300-k*4} {24+k*30}" stroke="#7a4e24" stroke-width="7" fill="none"/>' for k in range(1,5))+''.join(f'<path d="M{44+k*33} 40L{54+k*30.5:.0f} 178" stroke="#7a4e24" stroke-width="6"/>' for k in range(8))
SEP=sp('sepet',320,200,160,190,'<path d="M10 22Q160 50 310 22L286 178Q160 204 34 178Z" fill="#c8924e" '+S_+'/>'+hs+'<path d="M200 44Q250 40 310 22L286 178Q250 190 210 192Z" fill="#7a4e24" opacity=".35"/><path d="M4 20Q160 52 316 20" stroke="#170d12" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M6 20Q160 52 314 20" stroke="#e0b070" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M70 60Q160 96 250 60" stroke="#d8443a" stroke-width="20" fill="none"/>')
SEPA=sp('sepeta',320,200,160,190,'<path d="M10 22Q160 -6 310 22L300 70H20Z" fill="#7a4e24" '+S_+'/>')
KAZ=[sp(f'kaz{i}',360,260,180,150,f'<path d="M60 150Q120 104 210 128Q250 100 286 96Q316 92 322 112Q318 130 290 132Q256 170 200 178Q110 188 60 150Z" fill="#f4f1ea" {S_}/><path d="M318 106L352 116 318 124Z" fill="#f29a2c" {S_}/><circle cx="302" cy="108" r="6" fill="#111"/><path d="{w}" fill="#d8d6d2" {S_}/>') for i,w in enumerate(('M120 134Q110 40 60 14Q170 20 206 132Z','M120 150Q100 210 60 246Q170 230 206 150Z'))]
BIC=sp('bicak',620,200,60,100,'<path d="M20 64H250V136H20Q0 100 20 64Z" fill="#6a3a20" '+S_+'/><circle cx="80" cy="100" r="9" fill="#e0c060"/><circle cx="180" cy="100" r="9" fill="#e0c060"/><path d="M250 58H290V142H250Z" fill="#d8b050" '+S_+'/><path d="M290 70H520Q590 76 610 120Q500 140 290 134Z" fill="#dfe5ea" '+S_+'/><path d="M290 112Q450 120 600 118Q500 140 290 134Z" fill="#a4aeb8"/>')
@functools.lru_cache(None)
def gok_():
    h=3400; y=np.linspace(0,1,h)[:,None,None]; g=renk(44,112,196)*(1-y)+renk(178,216,240)*y; return u8(np.repeat(g,W,1).astype(np.float32))
@functools.lru_cache(None)
def bulut(i):
    y=K+f'bulut{i}.png'
    if os.path.exists(y): return cv2.imread(y,-1)
    r=np.random.default_rng(i+20); w,h=900,460; a=np.zeros((h,w),np.float32); L=np.zeros((h,w),np.float32)
    for _ in range(38): x=r.normal(450,170); q=60+90*r.random()*(1-abs(x-450)/520); yy=300-q*r.uniform(.1,1.1); cv2.circle(a,(int(x),int(yy)),int(max(20,q)),1.,-1,cv2.LINE_AA); cv2.circle(L,(int(x-q*.2),int(yy-q*.25)),int(max(14,q*.8)),float(r.uniform(.75,1)),-1,cv2.LINE_AA)
    a[330:]*=0; a=cv2.GaussianBlur(a,(0,0),9); L=cv2.GaussianBlur(L,(0,0),12); n=fbm(w,h,120,80,5,i)*.35+.75; a=np.clip(a*n*1.15,0,1); ex=np.minimum(np.arange(w),np.arange(w)[::-1])/110.; ey=np.minimum(np.arange(h)/70.,1); a*=np.clip(ex,0,1)[None]*ey[:,None]; a=cv2.GaussianBlur(a,(0,0),5); c=renk(168,190,218)*(1-L[...,None])+renk(255,252,244)*L[...,None]; o=np.dstack([u8(c),u8(a*.96)]); cv2.imwrite(y,o); return o
BB=[(r_:=np.random.default_rng(7),0)] and [(float(r_.uniform(-100,1180)),float(r_.uniform(0,2600)),float(r_.uniform(.35,1.5)),int(r_.integers(5))) for _ in range(17)]
def bulutlar(o,yol,on=0,yx=0):
    """yol: yukari kayma (px)"""
    for x,y,z,i in BB:
        if on: x=(-60 if x<540 else 1140); z=min(z,1.3)
        if (z>1.05)!=bool(on): continue
        Y=(y-yol*z)%2600-340; b=bulut(i); bin_(o,(b,450,230),x+yx*z,Y,z*(1.25 if on else .9),0,.72 if on else .95)
@functools.lru_cache(None)
def sehir_():
    p=cv2.imread(K+'sehir.png',-1).astype(np.float32)/255; a=p[...,3:]; h,w=p.shape[:2]; g=np.linspace(0,1,h)[:,None,None]; c=np.clip((p[...,:3]-.45)*1.15+.48,0,1); s=np.clip(1-g*2.1,0,1)*.62+.06; hz=renk(186,212,234); c=c*(1-s)+s*hz; o=c*a+(1-a)*(renk(70,136,208)*(1-g*4).clip(0,1)+hz*(g*4).clip(0,1)); return u8(np.clip(o,0,1))
def sehir(z,cx=.5,cy=.55,ac=0):
    p=sehir_(); h,w=p.shape[:2]; s=max(W/w,H/h)*z; M=cv2.getRotationMatrix2D((w*cx,h*cy),ac,s); M[0,2]+=W/2-w*cx; M[1,2]+=H/2-h*cy; return cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
@functools.lru_cache(None)
def parkp():
    p=cv2.imread(K+'park.png',-1).astype(np.float32)/255; al=p[...,3:]; y=np.linspace(0,1,1000)[:,None,None]; g=np.repeat(renk(86,156,220)*(1-y)+renk(214,232,240)*y,3240,1).astype(np.float32); q=np.clip((fbm(3240,1000,760,170,7,12)-.5)/.26,0,1)[...,None]; g=g*(1-q*.9)+q*.9*renk(255,250,240)*(.9+.12*fbm(3240,1000,400,90,5,13)[...,None]); c=np.clip((p[...,:3]-.45)*1.18+.47,0,1); s=np.exp(-((np.arange(1000)-880)/160.)**2)[:,None,None]*.16; c=c*(1-s)+s*renk(226,232,236); return u8(np.clip(g*(1-al)+c*al,0,1))
KUM=u8(np.clip(renk(206,178,128)*(.80+.34*fbm(2048,2048,60,60,6,3)[...,None]),0,1)); KUMf=cv2.GaussianBlur(KUM,(0,0),4)
def park(cx=0):
    g=parkp(); o=np.empty((H,W,3),np.uint8); ix=np.clip(np.arange(W)+int(1080+cx*30),0,3239); o[:KY]=g[950-KY:950][:,ix]; tr=lambda q:np.abs((q+2047)%4094-2047).astype(np.float32); u=tr((MX[KY:]+cx)*260+700); v=tr(MZ[KY:]*200); y=cv2.remap(KUM,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); f=cv2.remap(KUMf,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); z=np.clip((Zm[KY:]-4)/6,0,1)[...,None]; y=y*(1-z)+f*z; q=np.exp(-np.arange(H-KY)/60.)[:,None,None]*.6; y=y*(1-q)+np.float32([64,120,96])*q; o[KY:]=y.astype(np.uint8); return o
def golge(o,x,y,w,h=22,a=.42):
    y0,y1=max(0,int(y)-90),min(H,int(y)+90)
    if y1<=y0: return
    G_=np.zeros(((y1-y0)//4+1,W//4),np.float32); cv2.ellipse(G_,(int(x/4),int((y-y0)/4)),(max(1,int(w/4)),max(1,int(h/4))),0,0,360,1,-1); G_=cv2.resize(cv2.GaussianBlur(G_,(0,0),4),(W,y1-y0))[...,None]; o[y0:y1]=(o[y0:y1]*(1-a*G_)).astype(np.uint8)
def don(x,y,a): r=math.radians(a); return x*math.cos(r)-y*math.sin(r),x*math.sin(r)+y*math.cos(r)
def adam(o,ad,i,x,y,s,ac=0,mod='acik',nef=1.,ayna=0,kub=1.):
    """sepet tabani (x,y); mod: kapali/acik/yok; hepsi birlikte ac kadar doner"""
    P=lambda a,b:(x+don(a*s,b*s,ac)[0],y+don(a*s,b*s,ac)[1])
    if mod=='kapali': bin_(o,KAP,*P(0,-560),s*1.15,ac)
    if mod=='acik':
        im=ACK[0]; im2=im if nef>=.99 else cv2.resize(im,(max(4,int(1300*nef)),int(980*(1.12-.12*nef)))); bin_(o,(im2,im2.shape[1]/2,im2.shape[0]-20),*P(0,-500),s*1.0,ac)
        for a in(-104,104): cv2.line(o,tuple(map(int,P(a*.98,-150))),tuple(map(int,P(a*nef,-520))),(18,13,23),max(3,int(7*s)),cv2.LINE_AA)
    else: [cv2.line(o,tuple(map(int,P(a,-150))),tuple(map(int,P(a*.8,-590))),(18,13,23),max(3,int(7*s)),cv2.LINE_AA) for a in(-104,104)]
    bin_(o,SEPA,x,y,s,ac); im=kr(ad,i); im=im[:,::-1] if ayna else im; im=im[:640].copy(); bin_(o,(im,im.shape[1]/2,640),*P(0,-40),s*.86,ac); bin_(o,SEP,x,y,s,ac)
def f_(o,ad,i,x,y,s,ay=0,g=1):
    im=kr(ad,i); im=im[:,::-1] if ay else im
    if g: golge(o,x,y+4,120*s,18*s)
    bin_(o,(im,im.shape[1]/2,alt(ad,i)),x,y,s)
def yazi(o,s,x,y,b,a=1.):
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype('/tmp/fg.ttf',b); im=Image.new('L',(1000,int(b*1.5))); ImageDraw.Draw(im).text((500,b*.75),s,255,f,anchor='mm'); d=np.array(im,np.float32)[...,None]/255; e=cv2.dilate(d,np.ones((13,13)))[...,None]*a; d=d*a; x0,y0=int(x-500),int(y-b*.75); q=o[y0:y0+len(d),x0:x0+1000].astype(np.float32); q=q*(1-e)+e*np.float32([48,24,16]); q=q*(1-d)+d*255; o[y0:y0+len(d),x0:x0+1000]=q.astype(np.uint8)
def toz_(o,x,y,q,b=1.,n=26,yas=1.1):
    if not 0<=q<yas: return
    r=np.random.default_rng(9); L=np.zeros((H//4,W//4),np.float32)
    for _ in range(n): d=r.choice([-1,1])*r.uniform(40,430)*b*(1-math.exp(-q*4)); cv2.circle(L,(int((x+d)/4),int((y-r.uniform(0,110)*q*b*1.4)/4)),max(1,int(r.uniform(26,74)*b*(.4+q)/4)),float(r.uniform(.5,1)*(1-q/yas)),-1,cv2.LINE_AA)
    L=cv2.resize(cv2.GaussianBlur(L,(0,0),3),(W,H))[...,None]*.8; o[:]=np.clip(o*(1-L)+L*np.float32([170,206,228]),0,255).astype(np.uint8)
C=[('yuz',2.0),('ip',1.4),('dus',2.2),('alt',1.7),('ac',1.5),('sal',3.3),('kos',2.0),('kon',1.5),('son',2.4)]
T0=np.r_[0,np.cumsum([c[1] for c in C])]; SURE=float(T0[-1])
def kare(n):
    t=n/FPS; j=min(int(np.searchsorted(T0,t+1e-6,'right')-1),len(C)-1); ad,D=C[j]; q=t-T0[j]; f=int(q*12+1e-6)
    if ad=='yuz':
        o=sehir(1.25+.05*q,.5,.60,1.5*math.sin(q)); bulutlar(o,-200+30*q,0,20*q); im=kr('yut',min(19,f)); [(cv2.line(o,(x,-10),(x+k*40,1500),(18,13,23),22,cv2.LINE_AA),cv2.line(o,(x,-10),(x+k*40,1500),(110,176,214),10,cv2.LINE_AA)) for x,k in((120,-1),(960,1))]; bin_(o,(im,430,856),540,1760,1.42,1.5*math.sin(q*2.2)); bin_(o,SEP,540,2030+6*math.sin(q*2.2),3.3,1.5*math.sin(q*2.2)); a=S(.1,.3,q)*(1-S(1.6,1.85,q)); a and yazi(o,'PARIS, 1797',540,330,112,a); o=yakinla(o,1+.05*q/D,540,1000)
    elif ad=='ip':
        o=cv2.GaussianBlur(gok_()[600:600+H].copy(),(0,0),2); bulutlar(o,300+40*q); p=min(1,q/.92); kop=q>.92; e=q-.92; bin_(o,(BAL[0],450,1130),540,470-(1700*e*e if kop else 0),1.05); xx=540+(70*math.sin(q*21))*(1-p*.4); 
        y1=900; r=int(26)
        if not kop: cv2.line(o,(540,470),(540,2200),(18,13,23),60,cv2.LINE_AA); cv2.line(o,(540,470),(540,2200),(96,160,204),40,cv2.LINE_AA); [cv2.line(o,(522,y),(558,y+26),(60,104,140),6,cv2.LINE_AA) for y in range(480,2000,44)]; cv2.ellipse(o,(566,960),(int(4+40*p),16),0,0,360,(190,140,80),-1,cv2.LINE_AA); r2=np.random.default_rng(3); [cv2.line(o,(int(560),int(960+k*5)),(int(560+50*p*r2.uniform(.4,1.3)),int(960+k*16)),(120,184,226),4,cv2.LINE_AA) for k in(-2,-1,0,1,2)]
        else:
            yb=960-1700*e*e; cv2.line(o,(540,int(470-1700*e*e)),(540,int(yb)),(18,13,23),60,cv2.LINE_AA); cv2.line(o,(540,int(470-1700*e*e)),(540,int(yb)),(96,160,204),40,cv2.LINE_AA); ya=960+1500*e*e+40; cv2.line(o,(540,int(ya)),(540+int(50*math.sin(e*20)),int(ya+1500)),(18,13,23),60,cv2.LINE_AA); cv2.line(o,(540,int(ya)),(540+int(50*math.sin(e*20)),int(ya+1500)),(96,160,204),40,cv2.LINE_AA); [cv2.line(o,(522,int(z_)),(558,int(z_+26)),(60,104,140),6,cv2.LINE_AA) for z_ in list(np.arange(yb-30,yb-460,-44))+list(np.arange(ya+20,ya+900,44)) if -50<z_<H]
        bin_(o,BIC,xx+410+(300*e if kop else 0),1130-(0 if not kop else -900*e*e),1.15,(200 if 0 else 180+24)); o=yakinla(o,1+.08*p,540,960)
    elif ad=='dus':
        v=q*2300+300*q*q; o=gok_()[300:300+H].copy() if 0 else sehir(1.0+.10*q,.5,.56,2*math.sin(q*2)); bulutlar(o,v*.9); by=560-1500*q-300*q*q; by>-900 and bin_(o,BAL,540+60*q,by,.62*(1-.12*q)); adam(o,'bagir',f%6,540+26*math.sin(q*9),1450+60*S(0,.3,q)+10*math.sin(q*23),1.0,5*math.sin(q*9),'kapali'); bulutlar(o,v*1.3,1)
        for k in range(16): x=(k*173+60)%W; y=(k*611-int(q*5200))%(H+500)-250; (abs(x-540)>190) and cv2.line(o,(x,y),(x,y+190),(255,250,244),3,cv2.LINE_AA)
    elif ad=='alt':
        o=park(0); s=.10+.10*q; adam(o,'bagir',f%6,620+10*math.sin(q*8),150+230*q,s*1.35,6*math.sin(q*9),'kapali')
        for a,x,y,s in(('ffy',250,1470,1.05),('mmy',860,1450,1.05),('hhy',560,1590,1.14),('ccy',240,1690,.98)): f_(o,a,(f+x)%8,x,y+(-14 if (f//2+x//10)%3==0 else 0),s,1 if x>700 else 0)
        o=yakinla(o,1.02+.05*q/D,540,1100)
    elif ad=='ac':
        o=sehir(1.35+.12*q,.5,.57,3*math.sin(q*3)); fr=1-S(.35,.6,q); v=2500*min(q,.45)+350*max(0,q-.45); bulutlar(o,v); u=S(.30,.55,q); nf=.18+.82*u*(1+.10*math.sin((q-.45)*16)*math.exp(-max(0,q-.45)*4)); dy=-190*math.sin(min(1,max(0,q-.4)/.5)*math.pi)*(q>.4); adam(o,'bagir' if q<.8 else 'bulan',f%6,540,1500+dy,.80,4*math.sin(q*10)*fr,'kapali' if u<.02 else 'acik',nf); bulutlar(o,v*1.4,1)
    elif ad=='sal':
        o=sehir(1.6+.18*q,.5+.012*math.sin(q*3.1),.58,4*math.sin(q*3.1)); bulutlar(o,500+130*q); G=46*S(0,.7,q); a=-G*math.sin(q*3.1); px,py=540,330; L_=1130; x=px-L_*math.sin(math.radians(a))*.72; y=py+L_*math.cos(math.radians(a)); adam(o,'bulan',int(q*10)%12,x,y,.78,a,'acik'); kx=-200+620*q; bin_(o,KAZ[(f//2)%2],kx,560+30*math.sin(q*4),.62)
    elif ad=='kos':
        o=park(.0); w_=math.sin(q*4.2+.4); a=-30*w_; x=540+300*w_; adam(o,'bulan',int(q*10)%12,x,700+190*q,.42,a,'acik'); yn=math.cos(q*4.2+.4)>0; fx=250*math.sin(q*4.2+.1)
        for k,(ad_,x0,y,s) in enumerate((('ffk',300,1450,.98),('mmk',800,1440,.98),('hhk',560,1570,1.06),('cck',330,1680,.92))): f_(o,ad_,(int(q*14)+k*2)%10,x0+fx*(.9+.1*k),y,s,0 if yn else 1)
        golge(o,x,1330,150,22,.25); o=yakinla(o,1.04,540,1100)
    elif ad=='kon':
        o=park(-1.5+1.5*S(.3,1.5,q)); yb=1560; h=1-S(0,.35,q); b2=90*abs(math.sin((q-.35)*9))*math.exp(-(q-.35)*3.2) if q>.35 else 0; x=170+430*S(.0,1.4,q); y=yb-900*h-b2; a=-24*h+(18*math.sin((q-.35)*9)*math.exp(-(q-.35)*2.2) if q>.35 else 0); golge(o,x,yb+4,200*(1-.6*h),26); toz_(o,x-40,yb,q-.35,1.1); f_(o,'ffk',(f*1)%10,1020+500*S(.1,.9,q),1420,.9,0); f_(o,'cck',f%10,900+600*S(0,.8,q),1700,.9,0)
        ck=S(.7,1.5,q); adam(o,'bagir' if q<.6 else 'bulan',f%6,x,y,.92,a,'acik',1-.12*ck); toz_(o,x+80,yb+10,q-.7,.7)
    else:
        o=park(0); cn=cv2.resize(ACK[0][:512],(1080,int(210+14*math.sin(q*5)))); golge(o,560,1400,520,40); bin_(o,(cn,540,cn.shape[0]),560,1410,1.); f_(o,'ffs',(f+2)%12,190,1400,.94); f_(o,'mms',(f+5)%12,900,1400,.94); 
        golge(o,500,1604,230,28); 
        im=kr('dizz',f%12); sw=5*math.sin(q*4); f_(o,'dizz',f%12,500,1600,1.16)
        f_(o,'hhs',f%12,150,1660,1.02); f_(o,'ccs',(f+4)%12,900,1690,.98); r=np.random.default_rng(2)
        for k in range(5): an=q*4+k*1.257; sx,sy=500+150*math.cos(an),800+34*math.sin(an); p_=[(sx+(24 if m%2==0 else 10)*math.cos(m*math.pi/5-math.pi/2),sy+(24 if m%2==0 else 10)*math.sin(m*math.pi/5-math.pi/2)) for m in range(10)]; cv2.fillPoly(o,[np.int32(p_)],(60,214,255),cv2.LINE_AA); cv2.polylines(o,[np.int32(p_)],True,(18,13,23),4,cv2.LINE_AA)
        for k in range(46): x=(r.uniform(0,W)+30*math.sin(q*3+k))%W; y=-80+(r.uniform(500,1300))*q-r.uniform(0,900); an=r.uniform(0,360)+300*q; cv2.fillConvexPoly(o,np.int32(cv2.boxPoints(((x,y),(22,12),an))),[(60,68,216),(255,255,255),(170,90,40)][k%3],cv2.LINE_AA)
        o=yakinla(o,1+.06*q/D,500,1200)
    return son(o,t)
if __name__=='__main__': calistir(kare,SURE,globals())
