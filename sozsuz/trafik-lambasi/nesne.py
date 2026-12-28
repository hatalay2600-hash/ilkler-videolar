from motor import *
import motor
S_='stroke="#170d12" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
def sp(ad,w,h,cx,cy,ic): return (svg_png(ad,w,h,ic),cx,cy)
def renkle(q,**d):
    for a,b in d.items(): q=q.replace('{'+a+'}',b)
    return q
ATG='<path d="M70 176Q22 200 34 330Q44 372 66 344Q62 270 96 214Z" fill="{y}" '+S_+'/><path d="M80 176C94 134 150 124 206 138C246 146 290 140 322 118C350 96 370 60 394 40L400 10 416 38C446 48 462 84 490 118C500 134 490 152 472 150C452 148 440 134 420 120C406 130 398 152 388 184C382 224 366 254 330 262C276 274 214 270 164 258C124 262 72 226 80 176Z" fill="{g}" '+S_+'/><path d="M88 216C100 246 130 262 164 258C214 270 276 274 330 262C366 254 382 224 388 184C372 214 350 232 320 234C250 246 180 240 140 232Q106 232 88 216Z" fill="{k}" opacity=".8"/><path d="M394 40Q356 58 338 96Q318 126 286 136Q318 150 344 124Q366 92 400 62Z" fill="{y}" '+S_+'/><path d="M400 10L396 44 420 62 418 40Z" fill="{y}"/><circle cx="436" cy="78" r="8" fill="#120a0c"/><circle cx="438" cy="75" r="3" fill="#fff"/><circle cx="478" cy="132" r="5" fill="#120a0c"/><path d="M412 118L452 76M452 140L470 112M412 118L300 170" stroke="#2a1614" stroke-width="9" fill="none"/><path d="M318 112Q306 190 336 262M216 138Q206 200 216 268" stroke="#2a1614" stroke-width="15" fill="none"/>'
def at_(ad,g,k,y,a):
    q=lambda s:renkle(s,g=g,k=k,y=y,a=a)
    return dict(gv=sp(ad+'g',520,400,260,200,q(ATG)),us=sp(ad+'u',90,150,45,22,q('<path d="M14 24Q45 -8 76 24Q70 90 60 126Q44 140 30 126Q18 80 14 24Z" fill="{g}" '+S_+'/>')),al=sp(ad+'a',90,150,42,16,q('<path d="M26 14Q42 2 58 14Q58 50 54 92L62 128H26L30 92Q24 50 26 14Z" fill="{g}" '+S_+'/><path d="M30 84H54L58 108H28Z" fill="{a}"/><path d="M26 108H60L68 134H20Z" fill="#1a1214" '+S_+'/>')),
        uk=sp(ad+'uk',90,150,45,22,q('<path d="M14 24Q45 -8 76 24Q70 90 60 126Q44 140 30 126Q18 80 14 24Z" fill="{k}" '+S_+'/>')),ak=sp(ad+'ak',90,150,42,16,q('<path d="M26 14Q42 2 58 14Q58 50 54 92L62 128H26L30 92Q24 50 26 14Z" fill="{k}" '+S_+'/><path d="M26 108H60L68 134H20Z" fill="#1a1214" '+S_+'/>')))
ATLAR=[at_('at1','#9a5a30','#74401f','#3a2016','#f0e2cc'),at_('at2','#d8d2c8','#b0a8a2','#8a8280','#f6f2ea'),at_('at3','#5a3a2a','#3f281e','#1c1212','#5a3a2a')]
def bas(o,p,x,y,s,ac,ay,ton=None):
    im,cx,cy=p
    if ay: im=im[:,::-1]; cx=im.shape[1]-cx; ac=-ac
    bin_(o,(im,cx,cy),x,y,s,ac,1,ton)
def at(o,A,x,y,s,t,ay=0,kos=1.,ton=None,bas_=0):
    """x,y: ayaklarin yerdeki ortasi; kos: 0 durur 1 kosar"""
    f=-1 if ay else 1; w=2*math.pi*2.3*t; hop=kos*9*abs(math.sin(w)); y0=y-414*s-hop*s
    def bacak(px,py,fz,on,uk):
        a=kos*32*math.sin(w+fz); b=kos*(26+26*math.cos(w+fz))*(-1 if on else 1)*(1 if not on else .9); b=-b if on else b
        ax=x+f*(px-245)*s; ay_=y0+(py)*s; r=math.radians(a); kx=ax-f*math.sin(r)*104*s; ky=ay_+math.cos(r)*104*s
        bas(o,A['ak' if uk else 'al'],kx,ky,s,a+max(0,b)*(1),ay,ton); bas(o,A['uk' if uk else 'us'],ax,ay_,s,a,ay,ton)
    bacak(350,226,0.6,1,1); bacak(118,214,math.pi+.6,0,1)
    bas(o,A['gv'],x+f*15*s,y0+200*s,s,(2.2*math.sin(w*2)*kos+bas_),ay,ton)
    bacak(330,232,math.pi,1,0); bacak(134,220,0,0,0)
TK='<circle cx="150" cy="150" r="136" fill="none" stroke="#170d12" stroke-width="30"/><circle cx="150" cy="150" r="136" fill="none" stroke="{c}" stroke-width="15"/>'+''.join(f'<path d="M150 150L{150+128*math.cos(i*math.pi/6):.0f} {150+128*math.sin(i*math.pi/6):.0f}" stroke="#170d12" stroke-width="15"/><path d="M150 150L{150+126*math.cos(i*math.pi/6):.0f} {150+126*math.sin(i*math.pi/6):.0f}" stroke="{{c}}" stroke-width="7"/>' for i in range(12))+'<circle cx="150" cy="150" r="24" fill="#d8b050" '+S_+'/>'
KB='<path d="M250 330H620" stroke="#170d12" stroke-width="22" stroke-linecap="round"/><path d="M250 330H620" stroke="{c}" stroke-width="10" stroke-linecap="round"/><path d="M92 96Q98 60 150 56H330Q366 62 360 110L352 300Q340 338 300 338H150Q104 330 100 290Z" fill="{b}" '+S_+'/><path d="M100 290Q104 330 150 338H300Q340 338 352 300L354 250H98Z" fill="{b2}"/><path d="M92 96Q98 60 150 56H330Q366 62 360 110L352 300Q340 338 300 338H150Q104 330 100 290Z" fill="none" '+S_+'/><path d="M230 90H326Q336 92 335 106L330 214H230Z" fill="#ffdf96" '+S_+'/><path d="M280 90V214" stroke="#170d12" stroke-width="8"/><path d="M120 262H336" stroke="#d8b050" stroke-width="7"/><path d="M126 96H200V220H126Z" fill="none" stroke="#d8b050" stroke-width="6"/><path d="M58 52H128V80H58ZM70 80V150H100" fill="#6a2a24" '+S_+'/><path d="M362 130h34v58h-34z" fill="#ffd060" '+S_+'/><path d="M356 130h46l-23-24z" fill="#2a2024" '+S_+'/>'
def araba_(ad,b,b2,c): q=lambda s:renkle(s,b=b,b2=b2,c=c); return dict(kb=sp(ad+'k',640,360,240,340,q(KB)),tk=sp(ad+'t',300,300,150,150,q(TK)))
ARB=[araba_('ar1','#2c3a5a','#1c2742','#c8503a'),araba_('ar2','#7a2a2c','#571b1f','#e0c060'),araba_('ar3','#2f5a44','#1f4030','#d8b050')]
def araba(o,i,x,y,s,t,yol,ay=0,kos=1.,surucu=True,ton=None,at_no=None):
    """x: arabanin ortasi, at onde; yol: donme icin gidilen piksel"""
    f=-1 if ay else 1; A=ARB[i%3]; hop=kos*5*math.sin(t*17); 
    golge(o,x+f*170*s,y+6,430*s,26*s); at(o,ATLAR[(i if at_no is None else at_no)%3],x+f*500*s,y,s*1.05,t+i*.13,ay,kos,ton)
    if surucu:
        im=kr('surucu',int(t*12)%8 if kos>.3 else 0); im=im[:,::-1] if ay else im; bin_(o,(im,im.shape[1]/2,560),x-f*165*s,y-352*s+hop*s-8*s,s*.66,0,1,ton)
    bas(o,A['kb'],x,y-66*s+hop*s,s,1.2*math.sin(t*15)*kos,ay,ton); bas(o,A['tk'],x-f*20*s,y-136*s,s*.92,yol/(136*s)*57.3,ay,ton)
def golge(o,x,y,w,h=22,a=.42):
    y0,y1=max(0,int(y)-90),min(H,int(y)+90)
    if y1<=y0: return
    G_=np.zeros(((y1-y0)//4+1,W//4),np.float32); cv2.ellipse(G_,(int(x/4),int((y-y0)/4)),(max(1,int(w/4)),max(1,int(h/4))),0,0,360,1,-1); G_=cv2.resize(cv2.GaussianBlur(G_,(0,0),4),(W,y1-y0))[...,None]; o[y0:y1]=(o[y0:y1]*(1-a*G_)).astype(np.uint8)
# --- 1868 isareti
DIR=sp('direk',300,1500,150,1490,'<defs><linearGradient id="g"><stop offset="0" stop-color="#3d7a58"/><stop offset=".45" stop-color="#2c5e44"/><stop offset=".46" stop-color="#1f4633"/></linearGradient></defs><path d="M120 340H180L190 1240H110Z" fill="url(#g)" '+S_+'/><path d="M100 1240H200L222 1420H78Z" fill="url(#g)" '+S_+'/><path d="M56 1420H244V1490H56Z" fill="url(#g)" '+S_+'/><path d="M98 470h104v34H98zM98 800h104v34H98zM94 1190h112v44H94z" fill="#d8b050" '+S_+'/><path d="M110 1300h80v70h-80z" fill="#1a3428" stroke="#d8b050" stroke-width="7"/>')
FEN='<path d="M70 96H250L270 310H50Z" fill="#26443a" '+S_+'/><circle cx="160" cy="206" r="76" fill="{c}" '+S_+'/><circle cx="160" cy="206" r="76" fill="none" stroke="#d8b050" stroke-width="8"/><ellipse cx="136" cy="176" rx="24" ry="16" fill="#fff" opacity=".75" transform="rotate(-35 136 176)"/><path d="M40 100Q160 20 280 100Z" fill="#2c5e44" '+S_+'/><path d="M144 48V14H176V48" fill="#d8b050" '+S_+'/><path d="M42 306H278V340H42Z" fill="#d8b050" '+S_+'/>'
FENER={k:sp('fen'+k,320,360,160,332,renkle(FEN,c=c)) for k,c in dict(k='#ff3a2a',y='#3ee07a',s='#5a5048').items()}
KOL=sp('kol',470,110,40,55,'<path d="M20 22H430V88H20Z" fill="#f4ecdc" '+S_+'/><path d="M330 22H380V88H330Z" fill="#d8352c"/><path d="M20 22H430V88H20Z" fill="none" '+S_+'/><circle cx="40" cy="55" r="17" fill="#d8b050" '+S_+'/>')
LEV=sp('lev',60,320,30,300,'<path d="M20 60H40V300H20Z" fill="#8d9298" '+S_+'/><circle cx="30" cy="40" r="26" fill="#c8352c" '+S_+'/>')
def isik(o,x,y,r,c,g=1.):
    """yumusak isik halesi"""
    q=int(r*2.2); y0,y1,x0,x1=max(0,int(y)-q),min(H,int(y)+q),max(0,int(x)-q),min(W,int(x)+q)
    if y1<=y0 or x1<=x0: return
    yy,xx=np.mgrid[y0:y1:4,x0:x1:4].astype(np.float32); d2=((xx-x)**2+(yy-y)**2)/(r*r); a=np.exp(-d2*1.6)*g; L=cv2.resize((a[...,None]*np.float32(c[::-1])).astype(np.float32),(x1-x0,y1-y0)); o[y0:y1,x0:x1]=cv2.add(o[y0:y1,x0:x1],np.clip(L,0,255).astype(np.uint8))
RC=dict(k=(255,70,40),y=(60,235,120),s=(0,0,0))
def levye(o,x,y,s,lev=0,elde=None):
    "direge bagli cekme kolu; elde: ucunu tutan elin ekran noktasi"
    px,py=x+30*s,y-540*s; a=math.radians(-36+72*lev); hx,hy=elde if elde else (px+175*s*math.cos(a),py+175*s*math.sin(a)); P=lambda u,v:(int(u),int(v))
    cv2.circle(o,P(px,py),int(30*s),(18,13,23),-1,cv2.LINE_AA); cv2.circle(o,P(px,py),int(21*s),(80,176,216),-1,cv2.LINE_AA)
    for w,c in((34,(18,13,23)),(17,(170,158,150))): cv2.line(o,P(px,py),P(hx,hy),c,max(1,int(w*s)),cv2.LINE_AA)
    cv2.circle(o,P(hx,hy),int(31*s),(18,13,23),-1,cv2.LINE_AA); cv2.circle(o,P(hx,hy),int(22*s),(44,53,200),-1,cv2.LINE_AA)
def isaret(o,x,y,s,kol=0,isk='s',lev=0,parca=3,ac=0,sis=1.,g=1.,elde=None):
    """kol: 0 asagida, 1 yatay (DUR)"""
    golge(o,x,y,150*s,24*s); 
    bin_(o,DIR,x,y,s,ac)
    if parca>=3: levye(o,x,y,s,lev,elde)
    r=math.radians(ac); ux,uy=x+1150*s*math.sin(r),y-1150*s*math.cos(r)
    if parca>=2:
        for f in(0,1): bas(o,KOL,ux,uy+75*s,s*.9,78-78*kol+ac,f)
    if parca>=3:
        fx,fy=x+1165*s*math.sin(r),y-1165*s*math.cos(r); bin_(o,FENER[isk],fx,fy,s*sis,ac)
        if isk!='s': isik(o,fx,fy-126*s*sis,300*s*sis,RC[isk],.62*g)
def duman(o,x,y,t,n=10,w=60,yuk=360,rk=(232,232,236),al=.5,sd=1,b=1.):
    r=np.random.default_rng(sd); L=np.zeros((H//4,W//4),np.float32)
    for _ in range(n): p=(t*.45*r.uniform(.8,1.2)+r.random())%1; cv2.circle(L,(int((x+w*math.sin(p*5+r.random()*6)*(.3+p))/4),int((y-yuk*p)/4)),max(1,int((14+46*p)*b/4)),float(math.sin(math.pi*p)),-1,cv2.LINE_AA)
    L=cv2.resize(cv2.GaussianBlur(L,(0,0),4),(W,H)); y0=max(0,int(y-yuk*1.3)); y1=min(H,int(y+90)); a=L[y0:y1,:,None]*al; o[y0:y1]=np.clip(o[y0:y1]*(1-a)+a*np.float32(rk[::-1]),0,255).astype(np.uint8)
def puf(o,x,y,q,b=1.):
    """cizgi film dumani: sert parlama yok"""
    r=np.random.default_rng(5); g=1-math.exp(-q*7); so=S(.9,2.0,q)
    if so>=1: return
    L=o.copy(); P=[(x+math.cos(a)*d*330*b*g,y+math.sin(a)*d*250*b*g-140*q*b,(70+r.uniform(30,105))*b*(.45+.75*g),k) for a,d,k in [(r.uniform(0,6.3),r.uniform(.15,1.)**.7,r.integers(3)) for _ in range(44)]]
    for px,py,rr,k in P: cv2.circle(L,(int(px),int(py)),int(rr+7),(18,13,23),-1,cv2.LINE_AA)
    sc=S(.12,.75,q); R=[np.float32([60,140,240]),np.float32([72,170,250]),np.float32([50,100,214])]; K_=[np.float32([104,98,100]),np.float32([134,128,128]),np.float32([82,78,82])]
    for px,py,rr,k in P: c=R[k]*(1-sc)+K_[k]*sc; cv2.circle(L,(int(px),int(py)),int(rr),tuple(map(float,c*.8)),-1,cv2.LINE_AA)
    for px,py,rr,k in P: c=R[k]*(1-sc)+K_[k]*sc; cv2.circle(L,(int(px-rr*.13),int(py-rr*.15)),int(rr*.8),tuple(map(float,c)),-1,cv2.LINE_AA)
    cv2.addWeighted(L,1-so,o,so,0,o)
MODG='<path d="M108 420H132V1490H108Z" fill="#4a5058" '+S_+'/><path d="M80 1440H160V1490H80Z" fill="#33383e" '+S_+'/><rect x="30" y="20" width="180" height="440" rx="30" fill="#22262c" '+S_+'/>'
def mod_(k): return sp('mod'+k,240,1500,120,1490,MODG+''.join(f'<circle cx="120" cy="{y}" r="54" fill="{c if a in k else d}" stroke="#0c0e12" stroke-width="8"/><path d="M58 {y-22}Q120 {y-92} 182 {y-22}" stroke="#0c0e12" stroke-width="16" fill="none"/>' for a,y,c,d in(('k',100,'#ff3a2a','#4a1c1a'),('a',240,'#ffc23a','#4a3a16'),('y',380,'#3ee07a','#16402a'))))
MOD={k:mod_(k) for k in('k','ka','y')}
OTO='<path d="M20 200Q22 150 80 142L170 70Q190 54 240 54H400Q440 56 470 88L520 138Q600 146 612 190L610 232H20Z" fill="{b}" '+S_+'/><path d="M22 196H612L610 232H20Z" fill="{b2}"/><path d="M190 136L236 84H306V136ZM326 84H398Q420 86 440 108L462 136H326Z" fill="#bfe4f2" '+S_+'/><path d="M590 160h24v30h-20z" fill="#fff2b0" '+S_+'/><path d="M20 160h22v30H18z" fill="#ff5a4a" '+S_+'/><path d="M316 140V226M340 160h34" stroke="#170d12" stroke-width="7"/>'
def oto_(ad,b,b2): return (sp(ad,640,250,320,232,renkle(OTO,b=b,b2=b2)),sp('teker',120,120,60,60,'<circle cx="60" cy="60" r="50" fill="#1c1c22" '+S_+'/><circle cx="60" cy="60" r="26" fill="#c8ced6" '+S_+'/><path d="M60 36V84M36 60H84" stroke="#170d12" stroke-width="6"/>'))
OTOL=[oto_('o1','#f2c230','#c8961c'),oto_('o2','#3a8ad8','#2566a8'),oto_('o3','#e2483c','#ae2e28')]
def oto(o,i,x,y,s,yol,ay=0):
    f=-1 if ay else 1; golge(o,x,y+4,330*s,26*s); g,t=OTOL[i%3]; bas(o,g,x,y-34*s,s,0,ay)
    for d in(-185,180): bas(o,t,x+f*d*s,y-52*s,s,yol/(50*s)*57.3,ay)
LOK=sp('lok',1200,620,600,600,'<path d="M60 170H330V480H60Z" fill="#b8322c" '+S_+'/><path d="M30 130H360V172H30Z" fill="#2a2228" '+S_+'/><path d="M100 206H190V320H100ZM214 206H300V320H214Z" fill="#ffe2a0" '+S_+'/><path d="M330 240H900Q960 250 960 350T900 460H330Z" fill="#2f6a4c" '+S_+'/><path d="M330 400H940Q930 450 900 460H330Z" fill="#214c37"/><path d="M430 236V464M620 236V464M800 236V464" stroke="#d8b050" stroke-width="14"/><path d="M800 240L786 90H884L870 240Z" fill="#2a2228" '+S_+'/><path d="M768 60H902V96H768Z" fill="#d8b050" '+S_+'/><path d="M520 240Q520 170 580 170T640 240Z" fill="#d8b050" '+S_+'/><circle cx="968" cy="290" r="38" fill="#ffe27a" '+S_+'/><path d="M40 460H1000V510H40Z" fill="#2a2228" '+S_+'/><path d="M1000 470L1100 590H980Z" fill="#8a2a28" '+S_+'/>')
def tekerlek(r): return '<circle cx="110" cy="110" r="96" fill="none" stroke="#170d12" stroke-width="28"/><circle cx="110" cy="110" r="96" fill="none" stroke="#c8382e" stroke-width="13"/>'+''.join(f'<path d="M110 110L{110+90*math.cos(i*math.pi/4):.0f} {110+90*math.sin(i*math.pi/4):.0f}" stroke="#c8382e" stroke-width="11"/>' for i in range(8))+'<circle cx="110" cy="110" r="20" fill="#d8b050" '+S_+'/>'
LTK=sp('ltk',220,220,110,110,tekerlek(1))
def tren(o,x,y,s,yol):
    bin_(o,LOK,x,y,s); 
    for d in(-430,-215,0,215): bin_(o,LTK,x+d*s,y-100*s,s*.98,yol/(110*s)*57.3)
    a=yol/(110*s); cy=y-100*s+42*s*math.sin(a); cx=42*s*math.cos(a); cv2.line(o,(int(x-430*s+cx),int(cy)),(int(x+215*s+cx),int(cy)),(18,13,23),int(26*s),cv2.LINE_AA); cv2.line(o,(int(x-430*s+cx),int(cy)),(int(x+215*s+cx),int(cy)),(190,196,204),int(13*s),cv2.LINE_AA)
