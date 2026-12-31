"""Sozsuz: kup seker nasil dogdu (Jakob Christoph Rad ve Juliana, Dacice 1841). Yazi okumadan anlasilir: dev seker kulahi -> caya kaya duser -> parmak -> fikir -> toz -> kalip -> kup -> cay."""
from motor import *
q=math.sin; pi=math.pi
_K=('#fbd0ae','#e39c78','#c0705a')
KADRO.update(jul=dict(sac='topuz',srenk='#8a4a1e',isik='#e09a52',kadin=1,ust='tunik',uzunluk=1,uzunkol=1,renk=('#c9466a','#8f2a48'),kusak='#fffdf5',cubbe='#fffdf5',pabuc='#3a2418',pant='#fffdf5',ten=('#fbd0b2','#e6a07e','#c4735c')),
 rad=dict(sac='kabarik',srenk='#2a1c18',isik='#7a5a45',sakal=1,biyik=1,ust='onluk',palto=('#2f7f86','#1c5459'),kravat='#f2c14a',pant='#5a4a3c',pabuc='#1c1218',ten=('#f6c39a','#d98d66','#b5654a'),sis=1.08),
 kizs=dict(ufak=1,sac='orgu',srenk='#1f1614',isik='#6b5a78',genc=1,ust='kazakk',kravat=None,pant='#ff8a5c',pabuc='#ffffff',ten=_K,boy=.62,basb=1.42),
 kaf1=dict(sac='dalga',srenk='#d9a03a',isik='#fff0a0',kadin=1,ust='kazakk',kravat=None,pant='#2f4a6b',ten=('#fbd0b2','#e6a07e','#c4735c')),
 kaf2=dict(sac='kel',srenk='#8f8f96',isik='#d8d8de',biyik=1,gozluk=1,ust='yelek',kravat='#2b5fa8',pant='#3b4358',ten=('#f9cfae','#e09a78','#bb6e55'),sis=1.15),
 kaf3=dict(sac='kivir',srenk='#a34a1e',isik='#e08a4a',genc=1,ust='kazak',kravat=None,pant='#4d5b78',ten=_K))
def hed(X,Y,x,y,s,b=1.): return ((X-x)/(s*b),(Y-(y-780*b*s))/(s*b))
def dny(f,x,y,s):
    def g(k,O): k.c.save(); k.c.scale(1/s,1/s); k.c.translate(-x,-y); f(k); k.c.restore()
    return g
def yildiz(k,x,y,r,c='#ffe03a',n=9,ac=0,w=11):
    P=[(x+(r if i%2==0 else r*.55)*math.cos(pi*i/n+ac),y+(r if i%2==0 else r*.55)*q(pi*i/n+ac)) for i in range(2*n)]; k.dol(P,c,ham=True); k.cizgi(P+[P[0]],w,.95,.95,ham=True)
def piril(k,x,y,r,c='#ffffff'):
    if r<3: return
    P=[(x,y-r),(x+r*.2,y-r*.2),(x+r,y),(x+r*.2,y+r*.2),(x,y+r),(x-r*.2,y+r*.2),(x-r,y),(x-r*.2,y-r*.2)]; k.dol(P,c,ham=True); k.cizgi(P+[P[0]],max(4,r*.14),.95,.95,ham=True)
def kulah(k,x,y,s=1.,ac=0,t=0,catlak=0,kagit=1):
    "seker kulahi: 1,5 metrelik beyaz koni, altinda mavi kagit"
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); E=egri([(-150,0),(-130,-200),(-94,-460),(-58,-660),(0,-732),(58,-660),(94,-460),(130,-200),(150,0)]); P=yol(E)
    k.dol(E,'#ffffff',ham=True); k.kes(P); k.dol([(30,-760),(200,-760),(200,20),(60,20),(74,-240),(46,-520)],'#c3d2ec',ham=True); k.nokta((-60,-740,160,0),17,lambda a,b:max(0,min(.36,(a+10)/300)),'#8fa8d8',.8); k.cizgi([(-52,-600),(-84,-420),(-106,-240)],20,.1,.1,c='#eaf3ff')
    r=np.random.default_rng(5); [k.cizgi([(a,b),(a+14,b+8)],6,.3,.3,c='#9fb4dc') for a,b in zip(r.uniform(-110,110,22),r.uniform(-640,-220,22))]
    if kagit: Z=[(-170,20),(-170,-190)]+[(-150+i*30,-190-(26 if i%2 else 0)) for i in range(11)]+[(170,-190),(170,20)]; k.dol(Z,'#4f74d6',ham=True); k.dol([(60,20),(66,-230),(180,-230),(180,20)],'#33509e',ham=True); k.cizgi(Z[1:-1],11,.95,.95,ham=True); k.cizgi([(-160,-90),(160,-90)],16,.95,.95,ham=True); k.cizgi([(-160,-90),(160,-90)],7,.95,.95,ham=True,c='#f2c14a')
    k.bit(); k.cizgi(np.vstack([E,E[:1]]),16,.95,.95,ham=True); catlak and [k.cizgi(e,9,.9,.1,ham=True) for e in([(-70,-560),(-30,-530),(-44,-490),(0,-460)],[(-30,-530),(10,-548)])]; c.restore()
def cekic(k,x,y,ac,s=1.,L=250):
    "sap elden yukari uzar; ac=0 dik, + saga yatar"
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); k.cizgi([(0,50),(0,-L)],40,.95,.95,ham=True); k.cizgi([(0,50),(0,-L)],23,.95,.95,ham=True,c='#c98350'); H=[(-80,-L-50),(70,-L-50),(100,-L-26),(100,-L+26),(70,-L+50),(-80,-L+50)]; k.dol(H,'#8fa0b4',ham=True); k.dol([(-80,-L+10),(100,-L+10),(100,-L+26),(70,-L+50),(-80,-L+50)],'#5f7088',ham=True); k.cizgi(H+[H[0]],14,.95,.95,ham=True); k.cizgi([(-60,-L-30),(30,-L-30)],9,.3,.3,c='#e4ecf4'); c.restore()
def fincan(k,x,y,s=1.,t=0,cay=1,tabak=1,buhar=1,sev=0):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s)
    if tabak: c.save(); c.scale(1,.22); daire(k,0,40,200,'#e8eef8',13); daire(k,0,20,140,'#c9d6ea',7); c.restore()
    k.cizgi([(112,-120),(190,-130),(186,-50),(86,-34)],36,.9,.9); k.cizgi([(112,-120),(190,-130),(186,-50),(86,-34)],16,.9,.9,c='#ffffff')
    G=egri([(-130,-170),(-122,-80),(-70,-10),(0,0),(70,-10),(122,-80),(130,-170)]); k.dol(G,'#ffffff',ham=True); k.kes(yol(G)); k.dol([(30,-180),(150,-180),(150,10),(20,10),(70,-60)],'#c9d6ea',ham=True); k.cizgi([(-140,-118),(0,-96),(140,-118)],20,.9,.9,c='#e0506a'); k.bit(); k.cizgi(G,14,.95,.95,ham=True); c.save(); c.translate(0,-170); c.scale(1,.26); daire(k,0,0,137,'#ffffff',12); cay and c.drawCircle(0,10,112,k.boya('#b5602a')); cay and c.drawCircle(-20,-6,70,k.boya('#d98440',.8)); c.restore()
    if buhar: [k.cizgi(egri([(a+14*q(t*4+a),-230),(a-20+10*q(t*4+1),-290),(a+18,-350),(a-6+14*q(t*4+a),-410)]),15,.1,.1,c='#ffffff') for a in(-44,44)]
    c.restore()
def kup_(k,x,y,s=1.,ac=0,c0='#ffffff',c1='#dfe8f8',c2='#b4c4e2'):
    "bir kup seker; (x,y) alt orta"
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); A=[(-60,0),(-60,-100),(34,-100),(34,0)]; B=[(-60,-100),(-26,-132),(66,-132),(34,-100)]; D=[(34,0),(34,-100),(66,-132),(66,-34)]
    k.dol(A,c1,ham=True); k.dol(B,c0,ham=True); k.dol(D,c2,ham=True); [k.cizgi([(a,b),(a+7,b+4)],6,.6,.6,c=c2) for a,b in((-44,-78),(-16,-60),(8,-82),(-36,-30),(-6,-18),(16,-40))]; [k.cizgi(e+[e[0]],11,.95,.95,ham=True) for e in(A,B,D)]; k.cizgi([(-50,-90),(-20,-90)],8,.2,.2,c='#ffffff'); c.restore()
PEM=('#ffd0de','#ff9db8','#d96a8c')
def sargi(k,x,y,ac,s,D,ayna=1,sis=1.):
    "isaret parmagi sargili el"
    c=k.c; elcik(k,(x,y),ac,'isaret',D,ayna,s); c.save(); c.translate(x,y); c.rotate(ac); c.scale(ayna*s,s); g=19*sis; Q=[(-14-g,52),(-14-g,96),(-14-g*.6,112),(-14+g*.6,112),(-14+g,96),(-14+g,52)]; k.dol(Q,'#ffffff'); k.kes(Q); k.dol([(-14+g*.3,40),(20,40),(20,120),(-14+g*.3,120)],'#cdd8ea',ham=True); [k.cizgi([(-14-g,58+i*13),(-14+g,66+i*13)],5,.9,.9,ham=True) for i in range(4)]; k.bit(); k.cizgi(Q,9,kapali=True); [k.cizgi([(-14,58),(-14+a*30,44),(-14+a*36,62),(-14,60)],8,.8,.8) for a in(-1,1)]; c.restore()
def bulb(k,x,y,s,t):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); [k.cizgi([(140*math.cos(z),140*q(z)),(196*math.cos(z),196*q(z))],18,.3,.3,c='#ffe03a') for z in np.linspace(-3.5,.36,7)]; kutu(k,-44,84,44,160,'#aab4c4','#7d8898',11); daire(k,0,0,106,'#ffe03a',14); k.c.drawCircle(-34,-36,22,k.boya('#fffbe0')); k.cizgi([(-34,60),(-18,-10),(0,26),(18,-10),(34,60)],10,.8,.8,ham=True); c.restore()
def f_mut(k):   # 1841 mutfagi: ocak, bakir kaplar, pencere
    R(k,0,0,W,1240,'#f2b866'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.38*(1-y/900)),'#d9803a',.9); R(k,0,0,W,110,'#7a4a2a'); [kutu(k,x,60,x+70,190,'#9a6236','#6b3f1f',11) for x in(80,420,760)]; k.cizgi([(0,110),(W,110)],13,.95,.95,ham=True)
    kutu(k,40,270,350,690,'#fff4dc','#e0c890',15); R(k,70,300,320,660,'#8fdcf0'); k.kes([(70,300,1),(320,300,1),(320,660,1),(70,660,1)]); k.c.drawCircle(250,380,46,k.boya('#fff3b8')); k.dol([(60,670),(60,560),(150,480),(230,550),(330,500),(330,670)],'#7ec86a',ham=True); [kutu(k,a,560,a+54,640,'#fff4dc',None,7) or k.dol([(a-10,562),(a+27,524),(a+64,562)],'#c9462c',ham=True) for a in(100,220)]; k.bit(); [k.cizgi(e,12,.95,.95,ham=True) for e in([(195,300),(195,660)],[(70,470),(320,470)])]; [k.dol([(a,262),(a+b*96,262),(a+b*70,480),(a,560)],'#c9466a',ham=True) or k.cizgi([(a,262),(a+b*96,262),(a+b*70,480),(a,560),(a,262)],11,.9,.9,ham=True) for a,b in((36,1),(354,-1))]
    kutu(k,400,520,1100,552,'#9a6236',None,12); r=np.random.default_rng(2)
    for i,x in enumerate((420,530,660,770)): (daire(k,x+50,462,54,['#fffdf5','#5f8fd6'][i%2],11),daire(k,x+50,462,32,['#5f8fd6','#fffdf5'][i%2],6)) if i%2==0 else (k.dol([(x+8,518),(x,420),(x+86,420),(x+78,518)],'#d9864a',ham=True),k.cizgi([(x+8,518),(x,420),(x+86,420),(x+78,518)],11,.95,.95,ham=True))
    [ (k.cizgi([(x,552),(x,620)],9,.95,.95,ham=True),daire(k,x,664,48,'#e0803a',11),k.cizgi([(x-24,640),(x-6,630)],9,.3,.3,c='#ffd0a0')) for x in(470,600)]
    kutu(k,730,640,1100,1244,'#a8593a','#7a3a24',15); [k.cizgi([(730,y),(1100,y)],8,.95,.95,ham=True,c='#6b2f1c') for y in range(700,1240,60)]; k.dol([(790,1240),(790,900),(850,820),(980,800),(1100,820),(1100,1240)],'#2a1a1c'); k.cizgi([(790,1240),(790,900),(850,820),(980,800),(1100,820)],13,.9,.9); kutu(k,700,610,1110,652,'#c98350',None,13); k.dol([(840,1236),(850,1120),(890,1160),(930,1040),(970,1140),(1020,1070),(1040,1236)],'#ff8a2a'); k.dol([(880,1236),(900,1170),(930,1120),(960,1180),(990,1236)],'#ffe03a')
    R(k,0,1240,W,H,'#d9a878'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.3,H)],8,.9,.9,ham=True,c='#a8744a') for x in range(-300,1400,150)]; [k.cizgi([(0,y),(W,y)],8,.95,.95,ham=True,c='#a8744a') for y in(1320,1430,1590,1800)]
def f_atl(k):   # seker fabrikasi atolyesi
    R(k,0,0,W,1240,'#5f7fa8'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.4*(1-y/900)),'#33507a',.9); [k.cizgi([(x,y),(x+70,y)],7,.6,.6,ham=True,c='#466692') for y in range(180,1240,70) for x in range((y//70%2)*60-20,1080,170)]
    for x in(70,760): p=[(x,640),(x,320)]+[(x+125-125*math.cos(a),320-125*q(a)) for a in np.linspace(0,pi,14)]+[(x+250,320),(x+250,640)]; k.dol(p,'#ffe9a0',ham=True); k.cizgi(p+[p[0]],15,.95,.95,ham=True); [k.cizgi([(x+a,210),(x+a,640)],10,.95,.95,ham=True) for a in(84,166)]; [k.cizgi([(x,b),(x+250,b)],10,.95,.95,ham=True) for b in(420,530)]
    for y in(900,1200): kutu(k,-20,y,1100,y+34,'#9a6236','#6b3f1f',13)
    [kulah(k,x,y,.28) for y in(900,1200) for x in(70,180,900,1010)]
    R(k,0,1234,W,H,'#b98a5c'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.4,H)],9,.9,.9,ham=True,c='#85582f') for x in range(-300,1400,150)]
def f_kafe(k):  # bugun: kafe
    R(k,0,0,W,1240,'#3f9a8c'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.38*(1-y/900)),'#1f6a60',.9); kutu(k,60,220,1020,900,'#fff4dc',None,18); R(k,90,250,990,870,'#aee4f7'); k.kes([(90,250,1),(990,250,1),(990,870,1),(90,870,1)]); r=np.random.default_rng(4)
    for x in range(80,1000,118): h=float(r.uniform(240,520)); cc=['#e87a8a','#f2c14a','#8f7fd8','#f0925a','#6fc9a0'][int(r.integers(0,5))]; kutu(k,x,870-h,x+110,880,cc,koyu(cc,.8),10); [kutu(k,x+18+a*42,900-h+b*80,x+48+a*42,946-h+b*80,'#fff6d8',None,6) for a in(0,1) for b in range(int((h-60)//80))]
    k.bit(); [k.cizgi([(x,250),(x,870)],16,.95,.95,ham=True) for x in(390,690)]; [(k.cizgi([(x,0),(x,110)],9,.95,.95,ham=True),k.dol([(x-70,190),(x-40,110),(x+40,110),(x+70,190)],'#f0762a',ham=True),k.cizgi([(x-70,190),(x-40,110),(x+40,110),(x+70,190),(x-70,190)],12,.95,.95,ham=True)) for x in(200,540,880)]
    R(k,0,1240,W,H,'#e8dcc8'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.3,H)],8,.9,.9,ham=True,c='#c0ad90') for x in range(-300,1400,150)]
def f_oda(k):   # bugun: evin odasi
    R(k,0,0,W,1240,'#ff9a7a'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.36*(1-y/900)),'#e0603f',.9); [R(k,x,0,x+34,1240,'#ffab8f') for x in range(20,1080,150)]; kutu(k,60,280,380,720,'#fffdf5',None,16); R(k,88,308,352,692,'#8fdcf0'); k.c.drawCircle(280,390,44,k.boya('#fff3b8')); k.dol([(88,692),(88,600),(180,540),(270,600),(352,560),(352,692)],'#7ec86a',ham=True); [k.cizgi(e,11,.95,.95,ham=True) for e in([(220,308),(220,692)],[(88,500),(352,500)])]
    kutu(k,700,420,1040,1244,'#8a5a38','#5f3a22',14); [kutu(k,700,y,1040,y+22,'#a8744a',None,10) for y in(610,810,1010)]; r=np.random.default_rng(6)
    for y in(610,810,1010):
        x=720
        while x<1000: w=int(r.integers(26,44)); h=int(r.integers(90,150)); cc=['#e0506a','#4f9ae8','#ffd64a','#6fc97a','#9a6fd8'][int(r.integers(0,5))]; kutu(k,x,y-h,x+w,y,cc,None,8); x+=w+3
    k.yaz('♥',540,330,1,'#ffffff') if 0 else None; R(k,0,1240,W,H,'#c98f5c'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.3,H)],8,.9,.9,ham=True,c='#94623a') for x in range(-300,1400,150)]; k.c.save(); k.c.translate(540,1600); k.c.scale(1,.30); daire(k,0,0,500,'#4f9ae8',14); daire(k,0,0,410,'#8fc4ff',8); k.c.restore()
def masa(k,x0,x1,y,yk=1500,c='#a8693a',g='#744322'): [kutu(k,a,y+30,a+42,yk,g,None,12) for a in(x0+36,x1-78)]; kutu(k,x0,y,x1,y+44,c,None,14); k.cizgi([(x0+20,y+14),(x1-30,y+14)],7,.3,.3,c='#e0a870')
def vur(t,per): # 0 yukarida, 1 vurus ani; (aci 0..1, sekme)
    u=(t%per)/per; return (S(0,.30,u) if u<.30 else 1.) if u<.55 else 1-S(.55,.95,u), u
def s1(k,t,L):   # kadin dev kulaha cekicle vurur, cekic seker
    hit=.34; u=S(hit-.16,hit,t)-S(hit+.12,hit+.62,t)+S(hit+.92,hit+1.06,t)-S(hit+1.2,hit+1.6,t); im=[d for d in(t-hit,t-hit-1.06) if d>0]; d=im[-1] if im else 9; tr=8*math.exp(-7*d)*q(d*70)
    kam(k,1.05,540,1000); fon(k,'mut',f_mut); X,Y,s=285,1440,1.02; golge(k,X,Y+8,170); golge(k,690,1452,250); kulah(k,690+tr,1450,1.30,tr*.25,t,1)
    a=-46+126*u; hx,hy=X+(40+250*u)*s,Y-(1090-330*u)*s+0; HX,HY=hed(hx,hy,X,Y,s); f=lambda k,z:cekic(k,float(z[0][0]),float(z[0][1]),a,1.02,250)
    insan(k,'jul',X,Y,s,dict(yaw=.45,egim=-7+16*u,bas=-3+4*u+tr*.6,I=dict(kizgin=1,goz=-.35,kas=.1,agiz=.10+.35*u,bakis=(.8,-.2),ter=t),sol=(40+30*u,200),sag=(HX,HY),aysol=(-80,0),aysag=(90,0),elt=('acik','yumruk')),{1:f})
    if d<.35: yildiz(k,592,640,150*(1-d*1.6)+40,'#ffe03a',9,d*3); [k.dol([(592-(60+520*d)*math.cos(z)-20,640+(60+520*d)*q(z)+700*d*d),(592-(60+520*d)*math.cos(z)+14,640+(60+520*d)*q(z)-18+700*d*d),(592-(60+520*d)*math.cos(z)+18,640+(60+520*d)*q(z)+16+700*d*d)],'#ffffff') for z in(-1.,-.5,0.,.5)]
    im and efekt(k,'KLONK!',700,300,170,'#ffe03a',d,-7 if len(im)<2 else 8)
def s2(k,t,L):   # adamin cayina kaya kadar parca duser
    b=.95; p=t-b; kam(k,1.03,540,960); fon(k,'mut',f_mut); X,Y,s=600,1900,1.62; ofk=p>0; golge(k,120,1335,190); kulah(k,125,1330,1.02,0,t,1); t<.3 and yildiz(k,170,740,150*(1-t*2.6),'#ffe03a',9,t*3)
    insan(k,'rad',X,Y,s,dict(yaw=.12,egim=0 if not ofk else -8*math.exp(-3*p),I=dict(gul=.9 if not ofk else -.4,mutlu=(.3<t<b-.25),goz=-.4 if not ofk else -.9,kas=.4 if t<b-.25 else 1,agiz=.05 if not ofk else .06,bakis=(0,.8) if t<b-.25 else (.1,-.9),kir=ofk and p<.5),sol=(-170,300),sag=(170,300)))
    masa(k,60,1020,1420,1960); fincan(k,540,1412,1.5,t,1,1,not ofk)
    kx=[(0,-150),(74,-120),(110,-40),(80,50),(-10,78),(-90,50),(-116,-40),(-70,-120)]
    if not ofk: v=min(1,t/b); xx=190+350*v; y=790+260*v-980*4*v*(1-v)*.62; c=k.c; c.save(); c.translate(xx,y); c.scale(.45+.55*v,.45+.55*v); c.rotate(120*t); k.dol(kx,'#ffffff',ham=True); k.kes(yol(kx)); k.dol([(20,-170),(140,-170),(140,100),(-20,100),(40,-20)],'#c3d2ec',ham=True); k.bit(); k.cizgi(kx+[kx[0]],15,.95,.95,ham=True); k.cizgi([(-60,-60),(-20,-30),(-30,20)],9,.3,.3); c.restore(); v>.55 and [k.cizgi([(xx+a-20,y-150),(xx+a-50,y-290)],14,.1,.4,c='#ffffff') for a in(-60,0,60)]
    else:
        c=k.c; c.save(); c.translate(560,1140+20*math.exp(-5*p)*q(p*30)); c.rotate(24); k.dol(kx,'#ffffff',ham=True); k.kes(yol(kx)); k.dol([(20,-170),(140,-170),(140,100),(-20,100),(40,-20)],'#c3d2ec',ham=True); k.bit(); k.cizgi(kx+[kx[0]],15,.95,.95,ham=True); c.restore()
        r=np.random.default_rng(3); g=min(1,p/.3)
        if p<.55: [(lambda x,y,z:(k.c.drawCircle(x,y,z+7,k.boya(k.mur)),k.c.drawCircle(x,y,z,k.boya('#c06a2e'))))(540+math.cos(a)*v*p,1130+q(a)*v*p+1500*p*p,z) for a,v,z in zip(r.uniform(-2.9,-.25,26),r.uniform(500,1400,26),r.uniform(14,34,26))]
        [(k.dol([(x-w,y),(x-w*.5,y-w*.7),(x+w*.6,y-w*.6),(x+w,y),(x+w*.4,y+w*.4),(x+w*.2,y+w*.4+90*min(1,p)),(x-w*.1,y+w*.5)],'#c06a2e',.92),k.cizgi([(x-w,y),(x-w*.5,y-w*.7),(x+w*.6,y-w*.6),(x+w,y),(x+w*.4,y+w*.4),(x+w*.2,y+w*.4+90*min(1,p)),(x-w*.1,y+w*.5)],8,kapali=True)) for x,y,w in((455,470,48),(655,610,42),(500,900,60),(680,950,52))] if p>.12 else None
        efekt(k,'SPLASH!',540,250,190,'#8fe0ff',p,-6)
def s3(k,t,L):   # yakin: cekic parmaga iner
    b=.72; p=t-b; kam(k,1.0+.05*t/L,540,900); fon(k,'z3',lambda z:isin(z,560,900,'#f2b43a','#f7c75a',28,'#fff6c8',950)); kulah(k,800,2050,2.3,0,t,0,0); D=KADRO['jul']; tr=10*math.exp(-4*p)*q(p*60) if p>0 else 0
    c=k.c; uzuv(k,(-260,1500),(-60,1380),(300+tr,1230),[230,216,196,176,160],'#c9466a','#8f2a48'); c.save(); c.translate(300+tr,1230); c.rotate(-105); kutu(k,-92,-34,92,30,'#ffffff','#cdd8ea',13); c.restore(); elcik(k,(330+tr,1222),-98,'isaret',D,1,4.2)
    fx,fy=722+tr,1150
    if p>0: z=1+.16*q(p*16); daire(k,fx-8,fy+6,72*z,'#ff4a3c',13); k.c.drawCircle(fx-34,fy-22,17,k.boya('#ffd0c8')); [k.cizgi([(fx+math.cos(a)*(110+20*q(p*16)),fy+q(a)*(110+20*q(p*16))),(fx+math.cos(a)*180,fy+q(a)*180)],17,.3,.3,c='#ff4a3c') for a in(-2.6,-2.0,-1.3,2.5,2.0)]
    u=S(b-.14,b,t)-.62*S(b+.05,b+.4,t); hy=260+640*u-40*S(.1,.5,t)*(t<b); cekic(k,1180,hy+60-120*(1-u),-78+4*u,2.6,190) if 0 else None
    c.save(); c.translate(fx-6,fy-120-820*(1-u)); c.rotate(-10*(1-u)); k.cizgi([(120,-150),(820,-330)],110,.95,.95,ham=True); k.cizgi([(120,-150),(820,-330)],78,.95,.95,ham=True,c='#c98350'); Q=[(-120,-290),(130,-290),(130,40),(96,66),(-86,66),(-120,40)]; k.dol(Q,'#8fa0b4',ham=True); k.dol([(40,-290),(130,-290),(130,40),(96,66),(30,66)],'#5f7088',ham=True); k.cizgi(Q+[Q[0]],18,.95,.95,ham=True); k.cizgi([(-90,-250),(-90,-40)],16,.3,.3,c='#e4ecf4'); c.restore()
    0<p<.22 and yildiz(k,fx,fy,320*(1-p*2.4),'#ffffff',11,p*4,16); efekt(k,'OUCH!',400,470,230,'#ff4a3c',p,-9)
def s4(k,t,L):   # agzi acik ciglik, sargi, islak koca bakar
    b=.95; kam(k,1.02,540,960)
    if t<b: fon(k,'z4',lambda z:isin(z,540,760,'#c9281e','#e04a34',28,'#ffd98a',950)); a=q(t*34); insan(k,'jul',470,2830,2.35,dict(yaw=.05*a,bas=4*a,I=dict(sok=1,kizgin=.4,kas=1,goz=-.95,agiz=1.05,kir=1,ter=t),sol=(-150,340),sag=(205,20),elsiz=1),{}); z=1.+.12*q(t*18); X,Y=470+205*2.35,2830-780*2.35+20*2.35; elcik(k,(X-10,Y),178,'isaret',KADRO['jul'],-1,2.9); daire(k,X-62,Y-262,58*z,'#ff4a3c',12); [k.cizgi([(X-62+math.cos(w)*90,Y-262+q(w)*90),(X-62+math.cos(w)*140,Y-262+q(w)*140)],15,.3,.3,c='#ffe03a') for w in(-2.6,-1.57,-.6)]; efekt(k,'AAAH!',430,1640,230,'#ffffff',t-.02,-6)
    else:
        t-=b; fon(k,'mut',f_mut); s=1.05; golge(k,320,1450,170); golge(k,790,1450,180); f=lambda k,z:None
        insan(k,'jul',320,1440,s,dict(yaw=.3,bas=5+4*q(t*9),egim=3+2*q(t*9),I=dict(uzgun=1,kas=.6,goz=-.5,agiz=.02+.12*max(0,q(t*9)),gul=-.7,bakis=(.6,.5)),sol=(-60,250),sag=(150,215),elt=('acik','isaret'),ela=(None,180),elsiz=0),{}); 
        sargi(k,320+150*s-0,1440-780*s+215*s,178,1.5,KADRO['jul'],-1,1.35)
        insan(k,'rad',790,1440,1.05,dict(yon=-1,yaw=.4,bas=-4+7*q(t*6.5),egim=5,I=dict(uzgun=1,kas=1,goz=.2,agiz=.05,gul=-.3,bakis=(.8,.3)),sag=(150,170+34*q(t*11)),sol=(-130,320),elt=('yumruk','acik'),ela=(None,-120+16*q(t*11))))
        t>.35 and [pirl for pirl in ()]; [k.cizgi([(440+a,560-20*i),(458+a,600-20*i)],1,.1,.1) for a,i in ()]
def baloncuk(k,x,y,w,h,kx,ky):
    [daire(k,kx+(x-kx)*u,ky+(y+h*.8-ky)*u,r,'#ffffff',10) for u,r in((.12,20),(.42,32))]; P=[(x+w*math.cos(a)*(1+.07*q(a*9)),y+h*q(a)*(1+.10*q(a*9))) for a in np.linspace(0,2*pi,90)]; k.dol(P,'#ffffff',ham=True); k.cizgi(P,15,.95,.95,ham=True)
def s5(k,t,L):   # fikir: kulah -> kupler
    kam(k,1.02+.03*t/L,540,960); fon(k,'z5',lambda z:isin(z,540,1200,'#5a3fb0','#7253cc',28,'#ffe27a',950)); g=t>1.15; insan(k,'rad',540,2560,1.72,dict(yaw=.05,bas=3*q(t*5),I=dict(goz=-.3+.8*g,kas=.3+.7*g,gul=.95*g,agiz=.45*g,mutlu=False,bakis=(0,-.9)),sol=(-170,320) if not g else (-210,-40),sag=(60,170) if not g else (210,-40),elt=('yumruk','yumruk') if not g else ('acik','acik'),ela=(None,200) if not g else (180,180)))
    u=min(1.05,yay(t,.05,2.2,7)); c=k.c; c.save(); c.translate(540,440); c.scale(u,u); c.translate(-540,-440); baloncuk(k,540,440,410,250,560,860)
    kulah(k,290,600,.46); w=S(.45,.75,t); w>0 and (k.cizgi([(400,450),(400+100*w,450)],34,.95,.95,ham=True),k.cizgi([(400,450),(400+100*w,450)],18,.95,.95,ham=True,c='#ff4a3c'),w>.9 and k.dol([(490,400),(560,450),(490,500)],'#ff4a3c',ham=True),w>.9 and k.cizgi([(490,400),(560,450),(490,500),(490,400)],11,.95,.95,ham=True))
    for i in range(9):
        z=min(1.1,yay(t,.8+.05*i,2.6,9)); a,b=i%3,i//3; z>.05 and kup_(k,640+a*104,560-b*100,.86*z,0,*(PEM if (a+b)%2 else ()))
    c.restore(); g and bulb(k,880,1020,min(1.1,yay(t,1.15,2.4,7))*.95,t); efekt(k,'!',190,1010,230,'#ffe03a',t-1.2,-10)
def s6(k,t,L):   # kulah tokmakla toz olur
    b=(.42,1.0,1.5); n=sum(t>z for z in b); d=min([t-z for z in b if t>z],default=9); kam(k,1.04,540,1000); fon(k,'atl',f_atl); X,Y,s=290,1440,1.02; golge(k,X,Y+8,180); golge(k,700,1460,300); masa(k,470,960,1300,1470)
    h=[1.,.62,.28,0.][n]; u=max(S(z-.16,z,t)-S(z+.1,z+.36,t) for z in b); k.c.save(); k.c.clipRect(skia.Rect(0,0,W,1302)); h>0 and kulah(k,715,1300+(1-h)*560,.95,0,t,0,0); k.c.restore()
    w=[0,.5,.8,1.][n]; 
    if w>0: P=[(715-230*w,1300),(715-150*w,1300-90*w),(715-40*w,1300-170*w),(715+50*w,1300-160*w),(715+150*w,1300-80*w),(715+230*w,1300)]; k.dol([(a,b_,1) if i in(0,5) else (a,b_) for i,(a,b_) in enumerate(P)],'#ffffff'); k.dol([(715+20*w,1300-150*w),(715+150*w,1300-80*w),(715+225*w,1298),(715+40*w,1298)],'#c3d2ec'); k.cizgi(P,14,.9,.9)
    hx,hy=X+(40+270*u)*s,Y-(1080-(330+90*n*u)*u)*s; a=-46+136*u; insan(k,'rad',X,Y,s,dict(yaw=.45,egim=-6+15*u,I=dict(gul=.9,goz=-.2,kas=.5,agiz=.3+.3*u,bakis=(.8,.2),ter=t),sol=(-150,200),sag=hed(hx,hy,X,Y,s),aysol=(-80,0),aysag=(90,0)),{1:lambda k,z:cekic(k,float(z[0][0]),float(z[0][1]),a,1.05,260)})
    if d<.4: [daire(k,715+a_*(120+500*d),1210-abs(a_)*0-60*q(i)-240*d,(46+i%3*16)*(1-d*2.2),'#ffffff',8) for i,a_ in enumerate((-1.1,-.7,-.3,.2,.6,1.))]
    efekt(k,('BAM!','BAM!','CRUNCH!')[max(0,n-1)],700,300,(170,190,170)[max(0,n-1)],'#ffe03a',d if n else -1,(-7,7,-4)[max(0,n-1)])
def kalip(k,x,y,s,dolu=0.,pem=1,t=0):
    "ustten bakilan kare gozlu kalip 4x3; dolu 0..1 soldan dolar"
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); kutu(k,-330,-250,330,250,'#e0a83a','#b07a1e',18,gx=290); R(k,-318,225,318,250,'#9a6414'); [daire(k,a*304,b*224,14,'#fff0b0',5) for a in(-1,1) for b in(-1,1)]
    for i in range(4):
        for j in range(3):
            X,Y=-276+i*142,-198+j*138; kutu(k,X,Y,X+122,Y+118,'#5a3a14',None,11); R(k,X+8,Y+8,X+114,Y+30,'#3a240a'); v=S(i/4,(i+1)/4,dolu)
            if v>.02: cc=PEM if (i+j)%2 and pem else ('#ffffff','#e6eefc','#c3d2ec'); q0=57*v; kutu(k,X+61-q0,Y+59-55*v,X+61+q0,Y+59+55*v,cc[0],None,8); [k.cizgi([(X+a,Y+b),(X+a+8,Y+b+4)],6,.6,.6,c=cc[2]) for a,b in((34,40),(70,32),(86,74),(44,84),(66,60))] if v>.8 else None
    c.restore()
def s7(k,t,L):   # toz kaliba dolar, su damlar
    kam(k,1.0+.04*t/L,540,960); fon(k,'z7',lambda z:isin(z,540,960,'#1f8f86','#2ba89c',28,'#d8fff4',950)); u=S(.15,1.25,t); kalip(k,540,1120,1.36,u,1,t); D=KADRO['rad']; X=200+700*u; c=k.c
    if t<1.4:
        r=np.random.default_rng(int(t*24)); P=[(X-110,820),(X-40,760),(X+50,770),(X+110,830),(X+30,860)]; [ (k.c.drawCircle(X+a,b,z+5,k.boya(k.mur)),k.c.drawCircle(X+a,b,z,k.boya('#ffffff'))) for a,b,z in zip(r.uniform(-70,70,22),r.uniform(760,1150,22),r.uniform(6,13,22))]
        uzuv(k,(X+420,250),(X+300,400),(X+90,560),[180,170,150,136,124],'#2f7f86','#1c5459'); c.save(); c.translate(X+80,566); c.rotate(40); kutu(k,-76,-24,76,26,'#ffffff','#cdd8ea',12); c.restore(); elcik(k,(X+66,584),24+10*q(t*22),'acik',D,1,3.1)
    else:
        p=t-1.4; [(lambda y:(k.dol([(a,y-62),(a+34,y+4),(a,y+36),(a-34,y+4)],'#5fc3ff'),k.cizgi([(a,y-62),(a+34,y+4),(a,y+36),(a-34,y+4)],11,kapali=True),k.cizgi([(a-14,y-4),(a-8,y+16)],8,.3,.3,c='#ffffff')))(560+1500*(p-z)**2) for a,z in((250,.0),(540,.1),(830,.2)) if 0<p-z<.55]; efekt(k,'DRIP!',540,400,170,'#8fe0ff',p,-5)
def pres(k,x,y,u,t):
    "vidali pres; u 0..1 iner"
    kutu(k,x-330,y-60,x+330,y,'#7a4a2a','#543018',15); [kutu(k,x+a,y-880,x+a+64,y-60,'#a8693a','#744322',14) for a in(-300,236)]; kutu(k,x-350,y-960,x+350,y-860,'#a8693a','#744322',16); yy=y-560+300*u; kutu(k,x-34,y-1000+300*u,x+34,yy,'#8fa0b4','#5f7088',12); [k.cizgi([(x-32,z),(x+32,z-22)],9,.9,.9,ham=True) for z in np.arange(y-980+300*u,yy,38)]; kutu(k,x-230,yy,x+230,yy+90,'#8fa0b4','#5f7088',15); kutu(k,x-210,y-170,x+210,y-60,'#e0a83a','#b07a1e',14); [R(k,x-180+i*92,y-168,x-110+i*92,y-140,['#ffffff','#ffb8cc'][i%2]) for i in range(4)]; k.cizgi([(x-210,y-170),(x+210,y-170)],10,.9,.9,ham=True)
def s8(k,t,L):   # vidali pres sikistirir
    b=1.15; u=S(.05,b,t); kam(k,1.03,540,1000,dx=6*q(t*50)*(t>b)*math.exp(-6*max(0,t-b))); fon(k,'atl',f_atl); golge(k,640,1470,380); pres(k,640,1460,u,t); X,Y,s=640,1470,1.0; a=t*7; hy=1460-1010+300*u; w=S(.0,b,t); bx=290*math.cos(a)*(t<b)+(290 if t>=b else 0)
    k.cizgi([(640-bx,hy-6),(640+bx,hy+6)],52,.95,.95,ham=True); k.cizgi([(640-bx,hy-6),(640+bx,hy+6)],32,.95,.95,ham=True,c='#c98350'); [daire(k,640+e*bx,hy+6*e,32,'#f2c14a',10) for e in(-1,1)]
    X,Y,s=215,1450,1.05; gx=640-max(130,abs(bx)); golge(k,X,Y+8,170); insan(k,'rad',X,Y,s,dict(yaw=.5,egim=6+8*q(a*2),I=dict(kizgin=.5,gul=.4,goz=-.5,agiz=.2+.1*q(a*2),bakis=(.8,-.2),ter=t),sag=hed(min(gx,X+330),hy+20,X,Y,s),sol=hed(min(gx,X+300)-60,hy+50,X,Y,s),aysol=(-90,0),aysag=(80,0)))
    efekt(k,'SQUEEEZE!',600,240,150,'#ffe03a',t-.25,-4)
def s9(k,t,L):   # kalip kalkar, kupler sirayla
    b=.38; p=t-b; kam(k,1.0+.05*t/L,540,1000); fon(k,'z9',lambda z:isin(z,540,1050,'#e0387a','#f0578f',28,'#fff0b0',1000)); masa(k,-40,1120,1470,2000)
    for j in range(3):
        for i in range(4): z=yay(p,.05*i+.03*j,2.4,6); y=1380+j*0-(j*0)+[-0,0,0][j]; kup_(k,190+i*230-j*0+(2-j)*36,1690-(2-j)*165-90*math.exp(-6*max(0,p-.05*i))*abs(q(p*14+i))*(p>0),1.55,0,*(PEM if (i+j)%2 else ()))
    c=k.c; u=S(b-.05,b+.55,t); c.save(); c.translate(540,1420-1500*u); c.rotate(-10*u); u<1 and (kutu(k,-490,-240,490,250,'#e0a83a','#b07a1e',18),[k.cizgi([(-490+a*245,-240),(-490+a*245,250)],10,.9,.9,ham=True) for a in(1,2,3)]); c.restore()
    p>.3 and [piril(k,x,y,60*abs(q(t*5+z)),'#ffffff') for x,y,z in((170,1180,0),(520,1120,1.2),(900,1200,2.1),(740,1560,.6),(260,1520,1.7))]; efekt(k,'POP!',540,560,300,'#ffe03a',p,-6)
def s10(k,t,L):  # hediye kutusu: karisi kupleri gorur
    b=.75; p=t-b; kam(k,1.04,540,1000); fon(k,'mut',f_mut); s=1.05; golge(k,300,1450,170); golge(k,800,1450,180); g=S(b-.1,b+.15,t)
    insan(k,'rad',810,1440,s,dict(yon=-1,yaw=.45,egim=4,I=dict(gul=1,goz=-.1,kas=.6,agiz=.15,mutlu=p>.4,bakis=(.8,.2)),sag=(210,140),sol=(130,170),elt=('acik','acik'),ela=(-100,-100)))
    f=lambda k:None; bx,by=545,1010
    k.dol([(bx-150,by-140),(bx+130,by-140),(bx+150,by-240*g-110),(bx-130,by-240*g-110)],'#c9466a',ham=True); k.cizgi([(bx-150,by-140),(bx+130,by-140),(bx+150,by-240*g-110),(bx-130,by-240*g-110),(bx-150,by-140)],13,.95,.95,ham=True)
    g>.2 and [kup_(k,bx-104+i*70,by-112-22*(i%2),.62,0,*(PEM if i%2 else ())) for i in range(4)]; kutu(k,bx-160,by-140,bx+140,by+20,'#e0506a','#a8324a',14); kutu(k,bx-34,by-140,bx+14,by+20,'#ffe03a',None,9)
    if g<.3: [k.cizgi([(bx-10,by-150),(bx-10+a*70,by-220),(bx-10+a*90,by-160),(bx-10,by-150)],24,.8,.8) or k.cizgi([(bx-10,by-150),(bx-10+a*70,by-220),(bx-10+a*90,by-160),(bx-10,by-150)],11,.8,.8,c='#ffe03a') for a in(-1,1)]
    insan(k,'jul',300,1440,s,dict(yaw=.45,egim=6*g,bas=3*q(t*9)*g,I=dict(sok=float(.0<p<.45),gul=1*(p>.3),kas=.3+.7*g,goz=.1+.7*g,agiz=.02+.5*g,mutlu=p>.8,bakis=(.8,.4)),sol=(-60,215),sag=(60,215-10*g),elt=('acik','isaret'),ela=(-150,175)))
    sargi(k,300+60*s,1440-780*s+(215-10*g)*s,172,1.5,KADRO['jul'],-1,1.3)
    p>0 and [piril(k,x,y,54*abs(q(t*6+z)),'#ffe03a') for x,y,z in((430,740,0),(660,700,1.),(560,620,2.))]; p>.3 and [kalp(k,x+14*q(t*4+i),y-120*(p-.3),.9*min(1,(p-.3)*4)) for i,(x,y) in enumerate(((440,400),(555,330),(670,400)))]
def kalp(k,x,y,s):
    if s<.05: return
    P=[(x,y+50*s),(x-56*s,y-4*s),(x-46*s,y-48*s),(x-14*s,y-48*s),(x,y-22*s),(x+14*s,y-48*s),(x+46*s,y-48*s),(x+56*s,y-4*s)]; k.dol(P,'#ff4a6a'); k.cizgi(P,11,kapali=True); k.cizgi([(x-34*s,y-28*s),(x-24*s,y-34*s)],9,.3,.3,c='#ffd0d8')
def s11(k,t,L):  # tek kup caya: tertemiz
    b=.62; p=t-b; kam(k,1.+.04*t/L,540,1000); fon(k,'z11',lambda z:isin(z,540,1000,'#2f7fd6','#4f9ae8',28,'#fff3b8',950)); masa(k,-40,1120,1560,2000); fincan(k,520,1550,2.5,t,1,1,p>.35); D=KADRO['jul']; c=k.c; y0=600+30*q(t*6)
    y=y0+150 if t<.3 else y0+150+(1130-y0-150)*min(1,((t-.3)/(b-.3)))**2; p<0 and kup_(k,530,y+40,1.25)
    X,Y=690,y0-60-200*S(b,b+.5,t); uzuv(k,(1220,80),(1060,240),(X+80,Y-40),[190,180,160,146,132],'#c9466a','#8f2a48'); c.save(); c.translate(X+80,Y-40); c.rotate(66); kutu(k,-80,-24,80,26,'#ffffff','#cdd8ea',12); c.restore(); elcik(k,(X+56,Y-30),52,'acik' if t>.3 else 'yumruk',D,1,3.0)
    if p>0:
        g=min(1,p/.3); [(k.c.save(),k.c.translate(520,1130),k.c.scale(1,.26),(lambda pp:(pp.setStyle(skia.Paint.kStroke_Style),pp.setStrokeWidth(12),k.c.drawCircle(0,0,60+200*((p*1.4+i*.5)%1),pp)))(k.boya('#ffe0b8',1-((p*1.4+i*.5)%1))),k.c.restore()) for i in(0,1)]
        [ (daire(k,520+a*(50+110*p),1090-(330*p-620*p*p)*h_,16,'#d98440',6)) for a,h_ in((-1.1,1.),(-.4,1.4),(.5,1.3),(1.2,.9)) if p<.55]; p>.4 and [kalp(k,520+a+18*q(t*4+i),820-160*(p-.4)-40*i,1.1*min(1,(p-.4)*4)) for i,a in enumerate((-130,10,150))]
    efekt(k,'PLOP!',300,420,190,'#ffffff',p,-8)
def s12(k,t,L):  # bugun kafe: herkes kup atar
    kam(k,1.04-.02*t/L,540,1000); fon(k,'kafe',f_kafe)
    for i,(ad,x) in enumerate((('kaf1',195),('kaf2',540),('kaf3',885))):
        z=(t*1.1+i*.33)%1; hy=1130-150*(1-S(.45,.6,z)); yv=1; insan(k,ad,x,1560,.98,dict(yaw=.15*q(t*3+i),bas=3*q(t*6+i),I=dict(gul=1,goz=-.4,mutlu=z>.62,kas=.4,agiz=.15,bakis=(.2,.7)),sol=(-120,300),sag=hed(x+30,900+20*q(t*6+i),x,1560,.98),ela=(None,20),elt=('yumruk','yumruk'))); 
    masa(k,-30,1110,1290,1900,'#fffdf5','#c0ad90')
    for i,x in enumerate((195,540,885)): z=(t*1.1+i*.33)%1; fincan(k,x-6,1300,.92,t+i,1,1,z>.6); y=960+190*S(.25,.5,z)**2; .02<z<.5 and kup_(k,x+16,y+40,.62,0,*(PEM if i==1 else ())); .5<z<.75 and [daire(k,x+a*(30+200*(z-.5)),1130-500*(z-.5)+1600*(z-.5)**2,11,'#d98440',5) for a in(-1,.1,1.)]
    etiket(k,540,330,'TODAY',None,120,min(1.06,yay(t,.05,2.6,8)),-3)
def karinca(k,x,y,s,t,i):
    c=k.c; c.save(); c.translate(x,y+3*abs(q(t*18+i))); c.scale(s,s); [k.cizgi([(a,0),(a+14*q(t*22+i+a),26),(a+22*q(t*22+i+a),44)],9,.9,.9,ham=True) for a in(-34,-4,26)]; [k.c.drawOval(skia.Rect(a-rw,-rh,a+rw,rh),k.boya('#5a2418')) for a,rw,rh in((40,30,22),(0,18,15),(-38,22,20))]; [k.cizgi([(a+rw*math.cos(z),rh*q(z)) for z in np.linspace(0,2*pi,18)],7,.95,.95,ham=True) for a,rw,rh in((40,30,22),(0,18,15),(-38,22,20))]; k.c.drawCircle(-44,-5,7,k.boya('#ffffff')); k.c.drawCircle(-46,-5,3,k.boya(k.mur)); [k.cizgi([(-50,-16),(-66,-38-6*q(t*14+i)),(-80,-36)],6,.8,.8,ham=True) for _ in(0,)]; [k.cizgi([(a,-14),(a+4,-34)],8,.9,.9,ham=True) for a in(-6,30)]; c.restore()
def s13(k,t,L):  # cocuk kuplerden kule yapar; karincalar tepedeki kupu goturur
    b=1.15; kam(k,1.02+.03*t/L,540,1000); fon(k,'oda',f_oda); BX=720; golge(k,BX,1500,290); RW=[5,5,4,4,3,3,2,2,1]; top=len(RW)
    for r_,m in enumerate(RW):
        for i in range(m):
            son=r_==top-1; dy=-260*(1-S(.15,.45,t)) if son else 0; (not son or .05<t<b) and kup_(k,BX-(m-1)*46+i*92-4,1500-r_*98+dy,.98,0,*(PEM if (i*2+r_)%3==0 else ()))
    X,Y,s=250,1490,1.42; p=t-b; golge(k,X,Y+8,190); insan(k,'kizs',X,Y,s,dict(yaw=.4 if p<0 else .15,bas=3*q(t*8) if p<0 else 7,I=dict(mutlu=p<0 and t>.5,gul=1 if p<.25 else -.5,sok=float(p>0),kas=.7+.3*(p>0),goz=.1+.8*(p>0),agiz=.45,bakis=(.8,-.4) if p<0 else (.5,1)),sol=(-190,-30) if p<0 else (-120,-20),sag=(200,-80) if p<0 else (120,-20),elt=('acik','acik'),ela=(180,180) if p<0 else (150,-150)))
    if p>0: x=820-330*p; [karinca(k,x-90+i*92,1690+(i%2)*10,1.15,t,i) for i in range(3)]; kup_(k,x+4,1652+5*q(t*18),1.25,4*q(t*12),*()); [karinca(k,x+290+i*150,1700,.95,t,i+3) for i in range(3)]
    p<0 and efekt(k,'TA-DAA!',540,290,190,'#ffffff',t-.42,-5); efekt(k,'HEY!',560,300,230,'#ffe03a',p-.15,-6)
D_=[2.0,2.2,1.9,2.35,2.95,2.3,2.45,1.95,1.9,2.4,2.2,2.2]; T0=np.r_[0,np.cumsum(D_)]; SB=[(f,float(a)) for f,a in zip((s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13),T0)]
sozsuz(float(T0[-1])+2.7)
if __name__=='__main__': calis(SB)
