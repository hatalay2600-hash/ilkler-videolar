"""Sozsuz: verandada unutulan gazoz donuyor, cubuklu buz doguyor (Frank Epperson, 11 yasinda, Oakland 1905; Neptune Beach 1923)."""
from motor import *
import insan as EI
q=math.sin
_K=('#fbd0ae','#e39c78','#c0705a')
KADRO.update(frank=dict(ufak=1,sac='kasket',kasket=None,srenk='#8a4a1e',isik='#d08a4a',cil=1,genc=1,ust='yelek',kravat='#c9281e',pant='#4d5b78',pabuc='#3a2418',ten=_K,boy=.62,basb=1.42),
 anne05=dict(sac='topuz',srenk='#7a3f1c',isik='#c98350',kadin=1,ust='tunik',uzunluk=1,uzunkol=1,renk=('#4f7fb8','#345a88'),kusak='#fffdf5',cubbe='#fffdf5',pabuc='#3a2418',pant='#000000',ten=('#fbd0b2','#e6a07e','#c4735c')),
 frank23=dict(sac='yatik',srenk='#8a4a1e',isik='#d08a4a',genc=1,ust='yelek',kravat='#c9281e',pant='#4d5b78',pabuc='#2a1c18',ten=_K),
 kizA=dict(ufak=1,sac='orgu',srenk='#2a1a14',isik='#7a5a4a',genc=1,ust='onluk',palto=('#4f9a86','#2f6c5c'),kravat=None,pant='#e6dccb',pabuc='#4a2a1c',ten=('#f7c9a2','#dc946c','#b5654a'),boy=.58,basb=1.42),
 kizB=dict(ufak=1,sac='orgu',srenk='#d98a3a',isik='#ffd98a',cil=1,genc=1,ust='onluk',palto=('#8f5fb0','#653f80'),kravat=None,pant='#e6dccb',pabuc='#4a2a1c',ten=_K,boy=.62,basb=1.4),
 ogA=dict(ufak=1,sac='kabarik',srenk='#e0b040',isik='#fff0a0',genc=1,ust='kazak',kravat=None,pant='#5a4a3c',pabuc='#2a1c18',ten=('#ffd9b4','#f0ae84','#c9805c'),boy=.60,basb=1.42),
 ogB=dict(ufak=1,sac='kisa',srenk='#1f1614',isik='#6b5a78',genc=1,ust='yelek',kravat='#29437a',pant='#6b3a2a',pabuc='#2a1c18',ten=('#f6c39a','#d98d66','#b5654a'),boy=.64,basb=1.4),
 kiz27=dict(ufak=1,sac='orgu',srenk='#7a3f1c',isik='#d08a4a',cil=1,genc=1,ust='kazakk',kravat=None,pant='#ff8a5c',pabuc='#ffffff',ten=_K,boy=.62,basb=1.42))
KADRO['frank'].pop('kasket')
KIR,KIRG='#ff4b5c','#c9283c'
def hed(X,Y,x,y,s,b=.62): return ((X-x)/(s*b),(Y-(y-780*b*s))/(s*b))   # dunya noktasini el hedefine cevirir
def dny(f,x,y,s):                                                      # onde: govdenin onune dunya olcusuyle cizer
    def g(k,O): k.c.save(); k.c.scale(1/s,1/s); k.c.translate(-x,-y); f(k); k.c.restore()
    return g
def cubuk(k,a,b,w=20): k.cizgi([a,b],w+14,.95,.95,ham=True); k.cizgi([a,b],w,.95,.95,ham=True,c='#e8bd7a')
def bardak(k,x,y,s,t=0,don=0.,cb=(20,-330),sivi=.72,karis=0,renk=(KIR,KIRG)):
    "y: bardagin alti. don 0..1 buzlanma"
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); g=lambda v:62+30*v   # yari genislik
    dal=[(-g(sivi)+4+ (2*g(sivi)-8)*i/8,-220*sivi+(10*q(t*16+i*1.4) if karis else 0)*(1-don)-14*don*q(math.pi*i/8)) for i in range(9)]
    A=[(-60,-4),(60,-4)]+dal[::-1]; cb and cubuk(k,(cb[0]*.1,-70),cb); k.dol(A,renk[0],.93,ham=True); k.kes(yol(A)); k.dol([(26,-240),(120,-240),(120,10),(20,10)],renk[1],.8,ham=True)
    if don>0: k.dol([(-100,-260),(100,-260),(100,10),(-100,10)],'#ffd6e0',.42*don,ham=True); r=np.random.default_rng(4); [k.cizgi([(a,b),(a+e,b+f),(a+e*1.8,b+f*.4)],6,.2,.2,c='#ffffff') for a,b,e,f in zip(r.uniform(-70,40,9),r.uniform(-200,-20,9),r.uniform(-30,40,9),r.uniform(-30,30,9))][:0] if don<.5 else None
    [c.drawCircle(-44+88*((i*.37)%1),-10-((t*150+i*47)%(200*sivi)),6+i%3*3,k.boya('#ffffff',.75*(1-don))) for i in range(9)]; k.bit()
    G=[(-94,-232),(-62,2),(62,2),(94,-232)]; k.dol(G,'#dff4fb',.22,ham=True); k.cizgi(G,14,.9,.9,ham=True); k.c.save(); k.c.translate(0,-232); k.c.scale(1,.20); [k.c.drawCircle(0,0,r_,k.boya(cc)) for r_,cc in ()]; k.c.restore(); k.cizgi(egri([(-94,-232),(0,-216),(94,-232)]),9,.8,.8,ham=True); k.cizgi(egri([(-94,-232),(0,-250),(94,-232)]),9,.8,.8,ham=True); k.cizgi([(-68,-190),(-50,-40)],11,.3,.3,c='#ffffff')
    if don>.02:
        n=int(1+9*don); [(k.dol([(a-15,-236),(a+15,-236),(a+2,-236+L*don)],'#ffffff',ham=True),k.cizgi([(a-15,-236),(a+2,-236+L*don),(a+15,-236)],6,.8,.8,ham=True)) for a,L in list(zip((-80,-52,-20,12,44,74),(80,46,66,40,72,50)))[:n]]; [k.yaz('*',a,b,64*min(1,max(0,don*2-i*.15)),'#ffffff',7) for i,(a,b) in enumerate(((-84,-120),(76,-90),(-50,-20),(90,-190),(20,-60))) if don*2-i*.15>.1]
    c.restore()
def buz(k,x,y,s,ac=0,c0=(KIR,KIRG),er=0.,isir=0,cub=1):
    "cubuklu buz; (x,y) cubugu tutan elin yeri"
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); cub and cubuk(k,(0,30),(0,-120),22)
    if er<1:
        z=1-.35*er; P=[(-78,-86),(-58*z,-86-232*z),(-30*z,-86-262*z),(30*z,-86-262*z),(58*z,-86-232*z),(78,-86)]; P=P if not isir else P[:3]+[(-6,-330),(6,-292),(34,-300),(40,-262),(66,-258)]+[P[5]]
        k.dol(P,c0[0],ham=True); k.kes(yol(P)); k.dol([(20,-360),(110,-360),(110,-70),(34,-70)],c0[1],ham=True); k.cizgi([(-34,-280),(-48,-130)],17,.3,.3,c='#ffd0d8'); [k.cizgi(p_,7,.3,.3,c='#ffb0bc') for p_ in([(0,-250),(16,-210),(4,-180)],[(30,-150),(44,-120)])]; k.bit(); k.cizgi(P+[P[0]],14,.95,.95,ham=True)
    c.restore()
def soguk(k,x,y,s,t): [k.cizgi(egri([(x+i*56*s,y-20*s+8*q(t*4+i)),(x+(i*56+18)*s,y-60*s),(x+(i*56-10)*s,y-104*s+8*q(t*4+i))]),13*s,.1,.1,c='#ffffff') for i in(-1,0,1)]
def damla(k,x,y,r,c='#7fd4ff'): P=[(x,y-r*1.7),(x+r,y),(x,y+r),(x-r,y)]; k.dol(P,c); k.cizgi(P,7,kapali=True)
def f_ver(k,g=1):   # veranda: g=1 gece, 0 sabah
    gk,nk,ev,evg,zm,zmc=[('#8fdcf0','#4fb8d8','#f7d58a','#d9ab58','#c98350','#8a5230'),('#26356f','#141d47','#6b76ae','#4d5890','#5a4a78','#3a2f58')][g]
    R(k,0,0,W,1240,gk); k.nokta((0,0,560,900),24,lambda x,y:max(0,.4*(1-y/900)),nk,.9)
    if g: k.c.drawCircle(190,300,96,k.boya('#fff3b8')); k.c.drawCircle(160,280,18,k.boya('#e8d58a')); r=np.random.default_rng(2); [k.c.drawCircle(float(a),float(b),float(z),k.boya('#ffffff')) for a,b,z in zip(r.uniform(0,540,22),r.uniform(40,620,22),r.uniform(3,6,22))]
    else: k.c.drawCircle(190,330,110,k.boya('#fff3b8'))
    for x0,y0,w,h,cc in((-60,800,230,440,('#e87a5a','#4a5590')[g]),(150,860,210,380,('#6fc9a0','#3f4a80')[g]),(340,820,240,420,('#f0a0b0','#525d98')[g])):
        kutu(k,x0,y0,x0+w,y0+h,cc,koyu(cc,.78),11); T_=[(x0-24,y0),(x0+w/2,y0-120),(x0+w+24,y0)]; k.dol(T_,('#8a3518','#2c3566')[g],ham=True); k.cizgi(T_+[T_[0]],11,.9,.9,ham=True); [kutu(k,x0+a,y0+70,x0+a+50,y0+140,('#fff6d8','#ffd95a')[g],None,9) for a in(40,w-90)]
    R(k,560,0,W,1240,ev); [k.cizgi([(560,y),(W,y)],7,.95,.95,ham=True,c=evg) for y in range(60,1240,58)]; k.nokta((560,0,W,700),24,lambda x,y:max(0,.34*(1-y/700)),evg,.9); R(k,0,0,W,150,('#a0441f','#33305e')[g]); [k.cizgi([(x,0),(x,150)],7,.9,.9,ham=True,c=('#74301a','#231f48')[g]) for x in range(40,1080,90)]; k.cizgi([(0,150),(W,150)],13,.95,.95,ham=True)
    kutu(k,540,150,610,1244,('#fffdf5','#a8b0d8')[g],('#d8dce4','#7a84b4')[g],13)
    kutu(k,700,430,1010,1244,('#3f7f6a','#38406e')[g],('#2f5f50','#2a3058')[g],14); kutu(k,745,490,965,790,('#cfeef8','#ffd95a')[g],None,12); k.cizgi([(855,490),(855,790)],10,.9,.9,ham=True); k.cizgi([(745,640),(965,640)],10,.9,.9,ham=True); k.c.drawCircle(735,900,18,k.boya(k.mur)); k.c.drawCircle(735,900,10,k.boya('#f2c14a'))
    kork=('#fffdf5','#a8b0d8')[g]; [kutu(k,x,1010,x+30,1240,kork,None,9) for x in range(16,540,84)]; kutu(k,-20,970,560,1016,kork,None,12)
    R(k,0,1240,W,H,zm); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.3,H)],9,.9,.9,ham=True,c=zmc) for x in range(-300,1400,140)]; r=np.random.default_rng(6); [k.cizgi([(a,b),(a+36,b+4)],7,.3,.3,c=zmc) for a,b in zip(r.uniform(0,W,16),r.uniform(1290,1890,16))]
def sandik(k,x0,x1,y0,y1,yz='APPLES'):
    kutu(k,x0,y0,x1,y1,'#d99a55','#a86a30',15); [k.cizgi([(x0,y),(x1,y)],10,.95,.95,ham=True) for y in np.linspace(y0,y1,5)[1:-1]]; kutu(k,x0-16,y0-26,x1+16,y0+8,'#e8b06a',None,12); yz and (kutu(k,(x0+x1)/2-130,(y0+y1)/2-52,(x0+x1)/2+130,(y0+y1)/2+48,'#fff4dc',None,9),k.yaz(yz,(x0+x1)/2,(y0+y1)/2,50,'#c9281e'))
def karistir(k,t,ad,x=520,y=1470,s=1.62,renk=(KIR,KIRG),mut=1):
    a=t*17; bx,by=x+40,1240; tx,ty=bx+40*math.cos(a),by-392+10*q(a); f=lambda k:(sandik(k,300,790,by+26,y+60),bardak(k,bx,by,1.18,t,0,((tx-bx)/1.18,(ty-by)/1.18),.74,1,renk))
    golge(k,x+25,y+56,300); insan(k,ad,x,y,s,dict(yaw=.12,bas=5*q(a*.5),egim=2*q(a*.5),I=dict(gul=1,mutlu=(t%1.3)>.85,agiz=.35+.15*q(t*9),kas=.4,bakis=(.1,.7)),sag=hed(tx+18,ty+14,x,y,s),sol=hed(bx-120,by-150,x,y,s),elt=('acik','yumruk'),ela=(-80,None),onde=dny(f,x,y,s)))
    r=np.random.default_rng(int(t*9)); [daire(k,bx+r.uniform(-120,120),by-300-r.uniform(0,150),r.uniform(9,18),renk[0],6) for _ in range(5)]
def s1(k,t,L):
    kam(k,1.10-.06*t/L,540,1050); fon(k,'ver',f_ver,1); karistir(k,t,'frank'); etiket(k,540,1700,'OAKLAND','1905',104,1,-3); efekt(k,'FIZZZ!',850,300,125,'#ffe03a',t-.25,8)
def s2(k,t,L):   # anne yakasindan ceker, bardak disarida kalir
    kam(k,1.03,540,1000); fon(k,'ver',f_ver,1); kutu(k,700,430,1010,1244,'#ffd95a','#ffb84a',14); [k.dol([(700,1244),(1010,1244),(1000-0,1420),(420,1420)],'#ffe9a0',.35,ham=True)]
    sandik(k,70,390,1216,1470,None); bardak(k,230,1190,1.0,t,0,(34,-330)); u=S(.25,.55,t); v=S(.95,1.7,t); X=500+40*u+330*v; Y=1500; aX=880+240*v; golge(k,aX,1440,150); golge(k,X,Y+10,180)
    insan(k,'anne05',aX,1440,1.02,dict(yon=-1,yaw=.35,egim=-6*v,bas=-3,I=dict(kizgin=.5,kas=.2,goz=-.2,agiz=.35*(t%.4<.2)*(t<1.),bakis=(.6,.5)),sag=(210-40*v,60+10*q(t*30)*(v>0)*(v<1)),sol=(-120,250),elt=('yumruk','yumruk')))
    insan(k,'frank',X,Y,1.30,dict(yaw=-.5,egim=16*u*(1-.4*v),bas=-10*u,I=dict(uzgun=1,kas=1,goz=.6,agiz=.5,gul=-.6,bakis=(-.9,.1),ter=t),sol=(-300,30+16*q(t*16)),sag=(-170+60*u,60+16*q(t*16+1)),elt=('acik','acik'),ela=(90,90),aysol=(-60-50*v,0,-10*v),aysag=(60-60*v,0,-10*v))); v>.05 and [k.cizgi([(X-200-60*i,Y-6+18*i),(X-120-30*i,Y-6+18*i)],12,.1,.5,c='#ffffff') for i in range(3)]
    EK.balon(k,640,300,230,110,850,560,['BED!'],100) if t>.12 else None
def f_ay(k):
    R(k,0,0,W,H,'#1f3a7a'); k.nokta((0,0,W,1100),24,lambda x,y:max(0,.42*(1-y/1100)),'#101c4a',.9); r=np.random.default_rng(9); [k.c.drawCircle(float(a),float(b),float(z),k.boya('#ffffff')) for a,b,z in zip(r.uniform(0,W,40),r.uniform(0,900,40),r.uniform(3,7,40))]
    for x0,w,h in((-40,260,300),(200,220,240),(620,240,280),(840,300,340)): kutu(k,x0,1240-h,x0+w,1250,'#33467f','#26356a',12); T_=[(x0-20,1240-h),(x0+w/2,1140-h),(x0+w+20,1240-h)]; k.dol(T_,'#1c2856',ham=True); k.cizgi(T_+[T_[0]],11,.9,.9,ham=True); kutu(k,x0+w*.3,1300-h,x0+w*.3+56,1370-h,'#ffd95a',None,9)
def s3(k,t,L):   # gece: ay gecer, termometre iner, donar
    kam(k,1.0+.07*t/L,540,1200); fon(k,'ay',f_ay); u=t/L; mx,my=120+840*u,520-300*q(math.pi*u); k.c.drawCircle(mx,my,92,k.boya('#fff3b8')); k.c.drawCircle(mx-26,my-20,18,k.boya('#e8d58a')); R(k,0,1440,W,H,'#5a4a78'); [k.cizgi([(0,y),(W,y)],9,.95,.95,ham=True,c='#3a2f58') for y in(1560,1700,1860)]; k.cizgi([(0,1440),(W,1440)],14,.95,.95,ham=True)
    sandik(k,150,760,1440,1800,'APPLES'); d=S(.5,1.9,t); bardak(k,455,1412,2.35,t,d,(26,-330)); [k.cizgi(egri([(-200+((t*700+i*430)%1500),y),(-60+((t*700+i*430)%1500),y-34),(80+((t*700+i*430)%1500),y+10),(150+((t*700+i*430)%1500),y-30)]),15,.1,.1,c='#c8ecff') for i,y in enumerate((700,960,1130))]
    z=1-S(.2,1.7,t); kutu(k,850,760,960,1330,'#fffdf5','#d8dce4',13); k.dol([(893,800),(917,800),(917,1240),(893,1240)],'#dfe6ee',ham=True); h=1240-400*z*.95-18; k.dol([(893,h),(917,h),(917,1250),(893,1250)],'#e0342c',ham=True); daire(k,905,1262,36,'#e0342c',9); [k.cizgi([(926,820+i*60),(946,820+i*60)],7,.9,.9,ham=True) for i in range(8)]; k.yaz('32°',905,1366,52,'#ffffff',12) if 0 else None
    efekt(k,'BRRR...',330,330,150,'#a8e4ff',t-.3,-6) if t<1.4 else efekt(k,'KRRRK!',540,340,190,'#ffffff',t-1.4,-7)
def s4(k,t,L):   # sabah: kocaman gozler, donmus bardak
    kam(k,1.0+.10*t/L,540,900); fon(k,'z4',lambda z:isin(z,540,820,'#f2a23a','#f7ba52',28,'#fff6c8',950)); u=min(1.08,yay(t,.1,2.2,7)); insan(k,'frank',540,2010+420*(1-min(1,u)),2.55,dict(yaw=.05*q(t*8),I=dict(sok=1,kas=1,goz=.9 if t>.3 else -.2,agiz=.6*(t>.3),bakis=(0,.8)),sol=(-260,330),sag=(260,330))); sandik(k,170,910,1640,2000,None); bardak(k,540,1614,1.95,t,1,(30,-330)); soguk(k,540,1080,1.4,t); efekt(k,'?!',930,260,210,'#ffffff',t-.35,10)
def s5(k,t,L):   # cekistirir, savurur
    kam(k,1.03,540,960); fon(k,'versa',f_ver,0); b=1.15; X,Y,s=520,1500,1.55; golge(k,X,Y+14,230)
    if t<b:
        a=q(t*22); hy=1010+36*a; f=lambda k:(k.c.save(),k.c.translate(560,hy+400+10*a),bardak(k,0,0,1.15,t,1,(0,-340)),k.c.restore()); f(k); insan(k,'frank',X,Y,s,dict(yaw=.2,egim=-4+7*a,kalca=(0,16+12*a),aysol=(-150,0),aysag=(160,0),diz=(1,-1),bas=4*a,I=dict(kizgin=.9,goz=-.5,kas=.2,agiz=.3+.1*a,ter=t,bakis=(.2,.7)),sol=hed(548,hy+6,X,Y,s),sag=hed(576,hy+40,X,Y,s),onde=dny(f,X,Y,s))); efekt(k,'HNNGH!',560,330,170,'#ff8a5c',t-.05,-6)
    else:
        t-=b; Y=1620; an=t*1000; p=(X,520); k.c.save(); k.c.translate(*p); [k.cizgi([(330*math.cos(z),110*q(z)) for z in np.linspace(math.radians(an-150*(j+1)/2),math.radians(an-40),14)],16-4*j,.05,.4,c='#ffffff') for j in range(2)]; k.c.restore(); z=math.radians(an); onu=q(z)>0
        def ob(k): k.c.save(); k.c.translate(*p); k.c.rotate(math.degrees(math.atan2(110*q(z),330*math.cos(z)))-90); k.c.translate(0,380*(.55+.45*abs(math.cos(z)))); bardak(k,0,0,1.0,t,1,(0,-370)); k.c.restore()
        not onu and ob(k); insan(k,'frank',X,Y,s,dict(yaw=.35*math.cos(z),egim=6*math.cos(z),kalca=(0,12),aysol=(-110,0),aysag=(110,0),I=dict(sok=1,kas=1,goz=.6,agiz=.6,bakis=(math.cos(z),-.6),ter=t),sol=hed(p[0]-26,p[1]+10,X,Y,s),sag=hed(p[0]+20,p[1]-6,X,Y,s))); onu and ob(k); efekt(k,'WHOOSH!',560,1720,160,'#a8e4ff',t,-5)
def s6(k,t,L):   # caydanlik, buhar, POP
    b=1.25; kam(k,1.02,540,960); fon(k,'z6',lambda z:isin(z,540,900,'#1f8f86','#2ba89c',28,'#d8fff4',950)); T_=_K; p=t-b
    c=k.c; c.save(); c.translate(860-40*S(0,.3,t),470+8*q(t*6)); c.rotate(-24*S(.05,.35,t)*(1-S(b,b+.3,t))); GV=[(-150,120),(-170,20),(-110,-90),(110,-90),(170,20),(150,120)]; k.dol([(-150,30),(-260,-40),(-290,-90),(-240,-96),(-130,-30)],'#5f7088',ham=True); k.cizgi([(-150,30),(-260,-40),(-290,-90),(-240,-96),(-130,-30)],13,.9,.9,ham=True); k.dol(GV,'#8fa0b4'); k.kes(GV); k.dol([(40,-120),(200,-120),(200,140),(60,140)],'#5f7088',ham=True); k.bit(); k.cizgi(GV,15,kapali=True); k.cizgi(egri([(-90,-90),(-60,-210),(60,-210),(90,-90)]),30,.9,.9,ham=True); k.cizgi(egri([(-90,-90),(-60,-210),(60,-210),(90,-90)]),14,.9,.9,ham=True,c='#3a2418'); daire(k,0,-104,22,'#3a2418',7); k.cizgi([(-110,-30),(-126,40)],16,.3,.3,c='#ffffff'); c.restore()
    uzuv(k,(1200,150),(1090,190),(880-40*S(0,.3,t),262),[150,140,126,112,104],'#4f7fb8','#345a88'); c.save(); c.translate(870-40*S(0,.3,t),268); c.rotate(80); c.scale(2.1,2.1); elcik(k,(0,0),0,'yumruk',KADRO['anne05'],1); c.restore()
    by=760; bx=470; sal=8*q(t*30)*(t<b); su=S(.3,.45,t)*(1-S(b,b+.15,t))
    if su>0: P=[(552,400),(604,400),(590,560),(560,740),(486,740),(520,560)]; k.dol(P,'#8fdcf5',.9*su); k.cizgi(P[:1]+P[5:6]+P[4:5],11,.4,.3); k.cizgi(P[1:4],11,.4,.3); [damla(k,bx+a*(150+60*((t*3+i*.3)%1)),by+40+200*((t*3+i*.3)%1),16) for i in range(3) for a in(-1,1)]
    u=max(0,p)/.75; y2=by+240+520*S(.0,.55,p) if p>0 else by+240
    if p<=0: pass
    # bardak bas asagi, buz icinden kayar
    GX=-230*S(0,.3,p); c.save(); c.translate(bx+sal+GX,by); c.rotate(-20*S(0,.3,p)); c.rotate(180+(8*q(p*20)*math.exp(-5*p) if p>0 else 0)); bardak(k,0,0,1.75,t,1 if p<0 else .0,None if p>0 else (0,-330),.74 if p<0 else 0.001) ; c.restore()
    if p>0: buz(k,bx+20,by+270+700*S(0,.4,p)-0*u,1.65,180+0*p) if p<.0 else (lambda v:buz(k,bx+30+230*v,1010+520*v-150*q(v*3.14),1.75+.35*v,180-168*S(0,1,v)))(min(1,p/.45))
    for a,yz in((-1,640),(1,640)): pass
    X=bx-190+sal+GX; uzuv(k,(-120,1180),(60,1090),(X,by+60),[170,150,130,112,104],'#ffffff','#b9c9da'); c.save(); c.translate(X+30,by+40); c.rotate(-110); c.scale(2.2,2.2); elcik(k,(0,0),0,'acik',KADRO['frank'],-1); c.restore()
    [daire(k,bx+a*(120+90*z)+20*q(t*5+i),by-140-260*z,30+34*z,'#ffffff',8) for i in range(4) for a,z in(((-1,1)[i%2],((t*.8+i*.25)%1)),) if t>.35 and t<b+.4]; efekt(k,'PSSSHH',300,250,140,'#ffffff',t-.35,-8) if t<b else efekt(k,'POP!',560,1700,240,'#ffe03a',p-.02,-8)
def s7(k,t,L):   # yalar, dili yapisir
    b=1.05; kam(k,1.02,540,900); fon(k,'z7',lambda z:isin(z,540,900,'#7a3fb8','#9054d0',28,'#ffe27a',950)); X,Y,s=430,2130,2.75; yap=t>b; g=S(b,b+.35,t)*(1-S(L-.45,L-.35,t)); a=q(t*9)
    agz=(520,672); px=800+90*g; py=1010; pop=lambda k,u:(k.c.save(),k.c.scale(1/s,1/s),k.c.translate(-X,-Y),buz(k,px,py-20,1.35,6),k.c.restore())
    insan(k,'frank',X,Y,s,dict(yaw=.35,bas=(-3+5*a) if not yap else -6*g+2*q(t*30)*g,I=dict(mutlu=(not yap and t>.45),gul=.9*(not yap),sok=float(yap),kas=.5+.5*yap,goz=-.1+.9*yap,agiz=.30 if not yap else .42,bakis=(.8,.2)),sol=(-200,330),sag=hed(px,py,X,Y,s)),{1:pop})
    tx,ty=px-58,py-300+(26*a if not yap else 10*q(t*34)*g); P=[(agz[0]-34,agz[1]-6),((agz[0]+tx)/2,(agz[1]+ty)/2-18-14*g),(tx+6,ty-24),(tx+18,ty+18),((agz[0]+tx)/2,(agz[1]+ty)/2+34-20*g),(agz[0]-20,agz[1]+36)]; k.dol(P,'#ef7f86'); k.cizgi(P,11,kapali=True); k.cizgi([(agz[0]+14,agz[1]+14),(tx-12,ty+2)],7,.2,.2,c='#c0505c')
    not yap and [k.cizgi([(830+210*math.cos(z),760+220*q(z)),(830+270*math.cos(z),760+280*q(z))],14,.3,.3,c='#ffe03a') for z in(-1.9,-1.4,-.9,-.4)]
    efekt(k,'SLURP!',540,1700,190,'#ff8ab8',t-.15,6) if not yap else efekt(k,'STUCK!',540,1700,220,'#a8e4ff',t-b,-6)
def f_mah(k):
    R(k,0,0,W,1240,'#8fdcf0'); k.nokta((0,0,W,800),24,lambda x,y:max(0,.38*(1-y/800)),'#4fb8d8',.9); k.c.drawCircle(860,260,100,k.boya('#fff3b8'))
    for x0,y0,w,cc in((-70,640,330,'#e87a5a'),(260,560,300,'#f7d58a'),(560,650,290,'#8f9ad8'),(850,580,320,'#6fc9a0')):
        kutu(k,x0,y0,x0+w,1244,cc,koyu(cc,.8),13); T_=[(x0-26,y0),(x0+w/2,y0-170),(x0+w+26,y0)]; k.dol(T_,'#8a3518',ham=True); k.cizgi(T_+[T_[0]],13,.9,.9,ham=True); [kutu(k,x0+a,y0+b,x0+a+72,y0+b+110,'#fff6d8','#d8cba0',10) for a in(46,w-118) for b in(60,)]; kutu(k,x0+w/2-50,y0+290,x0+w/2+50,1244,'#5a3a2a',None,11); kutu(k,x0+20,y0+230,x0+w-20,y0+262,'#fffdf5',None,10); [kutu(k,x0+a,y0+262,x0+a+22,1244,'#fffdf5',None,8) for a in(26,w-48)]
    R(k,0,1240,W,H,'#d8bd96'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.3,H)],8,.9,.9,ham=True,c='#b08a5c') for x in range(-300,1400,190)]; [k.cizgi([(0,y),(W,y)],8,.95,.95,ham=True,c='#b08a5c') for y in(1330,1460,1640,1860)]
RK=((KIR,KIRG),('#ffb52e','#d98a12'),('#6fd64a','#3f9f2a'),('#8f6fe8','#6446b8'),('#3fb8ff','#1f80c8'))
def s8(k,t,L):   # mahallenin cocuklari
    kam(k,1.04-.03*t/L,540,1000); fon(k,'mah',f_mah)
    for i,(ad,x,y,s) in enumerate((('kizA',165,1300,.95),('ogB',930,1300,.93),('ogA',310,1500,1.08),('kizB',800,1510,1.06),('frank',545,1720,1.30))):
        z=max(0,q(t*11+i*1.3)); Y=y-54*z; u=min(1.05,yay(t,.05*i)); golge(k,x,y+10,150*s*.8,.45-.2*z); a=q(t*9+i); X=x+(1-u)*(-700 if x<540 else 700); hx,hy=X+185*s*(1 if i%2 else -1),Y-540*s+16*a; sg=i%2; h=hed(hx,hy,X,Y,s,KADRO[ad]['boy']); P=dict(yaw=.35*(1 if sg else -1),bas=4*a,I=dict(mutlu=(int(t*3+i)%2==0),gul=1,agiz=.45,kas=.6,bakis=(.5*(1 if sg else -1),.2)),sol=h if not sg else (-190,40-90*z),sag=h if sg else (190,40-90*z),elt=('yumruk','acik') if not sg else ('acik','yumruk'),ela=(None,180) if not sg else (180,None),aysol=(-50,-30*z),aysag=(50,-20*z)); insan(k,ad,X,Y,s,P,{sg:lambda k,u_,i=i,ad=ad:buz(k,float(u_[0][0]),float(u_[0][1])-16,.60,10*(1 if sg else -1),RK[i])})
    efekt(k,'YUMMM!',540,250,210,'#ffe03a',t-.25,-5)
def f_plaj(k):
    R(k,0,0,W,1240,'#7fd0f0'); k.nokta((0,0,W,800),24,lambda x,y:max(0,.38*(1-y/800)),'#3fa0d0',.9); k.dol([(0,860),(W,860),(W,1010),(0,1010)],'#2f8fc0',ham=True); [k.cizgi([(x,y),(x+50,y-8),(x+100,y)],8,.1,.1,c='#ffffff') for x,y in((40,900),(420,930),(800,890),(620,970))]; k.cizgi([(0,860),(W,860)],10,.9,.9,ham=True)
    # agac hiz treni
    Q=egri([(420,820),(560,560),(700,470),(820,640),(930,700),(1010,520),(1120,440)]); [k.cizgi([(float(a),float(b)),(float(a),990)],9,.9,.9,ham=True,c='#8a5230') for a,b in Q[::7]]; [k.cizgi([(500,y),(1100,y)],7,.9,.9,ham=True,c='#8a5230') for y in(760,880)]; k.cizgi(Q,30,.95,.95,ham=True); k.cizgi(Q,14,.95,.95,ham=True,c='#f2c14a')
    R(k,0,1000,W,H,'#f7dc9a'); k.cizgi([(0,1000),(W,1000)],12,.95,.95,ham=True); r=np.random.default_rng(3); [k.c.drawCircle(float(a),float(b),5,k.boya('#d9b060')) for a,b in zip(r.uniform(0,W,90),r.uniform(1020,1900,90))]
def donme(k,x,y,r,t):
    [k.cizgi([(x,y),(x+a*r*.7,1000)],20,.9,.9,ham=True) for a in(-1,1)]; [k.cizgi([(x,y),(x+r*math.cos(z+t*.7),y+r*q(z+t*.7))],9,.9,.9,ham=True) for z in np.linspace(0,6.283,9)[:-1]]; P=[(x+r*math.cos(z),y+r*q(z)) for z in np.linspace(0,6.283,50)]; k.cizgi(P,24,.95,.95,ham=True); k.cizgi(P,10,.95,.95,ham=True,c='#ff8ab8')
    for i,z in enumerate(np.linspace(0,6.283,9)[:-1]): a,b=x+r*math.cos(z+t*.7),y+r*q(z+t*.7); kutu(k,a-34,b,a+34,b+48,RK[i%5][0],None,9)
def s9(k,t,L):   # 1923: tezgah, kalabalik
    kam(k,1.02+.04*t/L,540,1000); fon(k,'plaj',f_plaj); donme(k,240,560,230,t); X=560; insan(k,'frank23',X,1500,1.0,dict(yaw=.3*q(t*4),bas=3*q(t*8),I=dict(gul=1,agiz=.4+.15*q(t*9),kas=.6,goz=.0,mutlu=(int(t*2.4)%3==2)),sol=(-190,60+70*q(t*10)),sag=(190,60-70*q(t*10))),{0:lambda k,u:buz(k,float(u[0][0]),float(u[0][1])-14,.62,-8,RK[int(t*3)%5]),1:lambda k,u:buz(k,float(u[0][0]),float(u[0][1])-14,.62,8,RK[(int(t*3)+2)%5])})
    [kutu(k,x-16,330,x+16,1330,'#fffdf5','#d8dce4',11) for x in(210,910)]; [(k.dol([(170+i*100,300),(270+i*100,300),(290+i*108-0*i,430) if 0 else (270+i*100,430),(170+i*100,430)],['#e0342c','#fffdf5'][i%2],ham=True)) for i in range(8)]; [k.dol([(170+i*100,428),(270+i*100,428),(220+i*100,480)],['#e0342c','#fffdf5'][i%2]) for i in range(8)]; k.cizgi([(170,300),(970,300),(970,430)],14,.9,.9,ham=True); k.cizgi([(170,300),(170,430)],14,.9,.9,ham=True); [k.cizgi(egri([(170+i*100,430),(220+i*100,484),(270+i*100,430)]),10,.6,.6) for i in range(8)]; k.cizgi([(170,430),(970,430)],8,.9,.9,ham=True)
    kutu(k,170,1240,950,1500,'#3fb8a8','#2a8478',15); kutu(k,150,1206,970,1250,'#fffdf5',None,13); kutu(k,300,1276,820,1420,'#fffdf5',None,12); k.yaz('ICE 5¢',560,1348,118,'#e0342c')
    r=np.random.default_rng(5); TN=[('#fbd0ae','#e39c78','#c0705a'),('#f6c39a','#d98d66','#b5654a'),('#ffd9b4','#f0ae84','#c9805c')]
    for i in range(6):
        x=70+i*190; y=1690+(i%2)*60+14*q(t*10+i*2); g=['#34466f','#8f5fb0','#e0b040','#4f9a86','#d9433a','#5b7f9c'][i]
        kalkan_kol(k,x+74,y+90,270+26*q(t*9+i),8*q(t*7+i),TN[i%3],g,koyu(g,.7),.9)
        B=[(x-125,y+420),(x-120,y+140),(x-46,y+86),(x+46,y+86),(x+120,y+140),(x+125,y+420)]; k.dol(B,g); k.cizgi(B,14); c1=['#3a2418','#c98a2e','#7a3f1c','#1f1614','#9a4a22','#d9a03a'][i]
        if i%2: K_=[(x-104,y+20),(x-60,y-60),(x,y-84),(x+60,y-60),(x+104,y+20),(x,y+44)]; Hk=[(x-66,y+60),(x-74,y-10),(x+74,y-10),(x+66,y+60),(x,y+98)]; k.dol(Hk,c1); k.cizgi(Hk,14,kapali=True); k.dol([(x-130,y+10),(x,y-22),(x+130,y+10),(x,y+44)],'#f2dc9a'); k.cizgi([(x-130,y+10),(x,y-22),(x+130,y+10),(x,y+44)],13,kapali=True); U=[(x-74,y+4),(x-62,y-86),(x+62,y-86),(x+74,y+4)]; k.dol(U,'#f2dc9a',ham=True); k.cizgi(U,13,.9,.9,ham=True); k.dol([(x-72,y-8),(x-70,y-34),(x+70,y-34),(x+72,y-8)],'#c9281e',ham=True)
        else: K_=[(x-76,y+50),(x-86,y-36),(x-50,y-100),(x,y-118),(x+52,y-100),(x+86,y-34),(x+76,y+50),(x,y+90)]; k.dol(K_,c1); k.kes(K_); k.dol([(x+24,y-130),(x+110,y-130),(x+110,y+110),(x+12,y+110),(x+48,y)],koyu(c1,.66)); k.bit(); k.cizgi(K_,14,kapali=True)
    etiket(k,560,240,'1923','NEPTUNE BEACH',86,min(1.06,yay(t,.05,2.6,8)),-3)
def f_bugun(k):
    R(k,0,0,W,1240,'#ffc46a'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.4*(1-y/900)),'#ff8a5c',.9); k.c.drawCircle(800,360,170,k.boya('#fff3b8'))
    for x0,w,y0,cc in((-40,200,560,'#5fb8c8'),(150,180,420,'#e87a8a'),(330,210,640,'#8f7fd8'),(560,190,500,'#4f9a86'),(760,180,680,'#f2a23a'),(930,220,540,'#5f7fd0')): kutu(k,x0,y0,x0+w,1244,cc,koyu(cc,.78),12); [kutu(k,x0+24+a*56,y0+40+b*92,x0+58+a*56,y0+92+b*92,'#fff6d8',None,7) for a in range(int((w-30)//56)) for b in range(int((1130-y0)//92))]
    R(k,0,1240,W,H,'#b8c0cc'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.3,H)],8,.9,.9,ham=True,c='#8f98a8') for x in range(-300,1400,190)]; [k.cizgi([(0,y),(W,y)],8,.95,.95,ham=True,c='#8f98a8') for y in(1350,1520,1740)]
def s10(k,t,L):   # bugun: erir, duser
    b=1.0; kam(k,1.03,540,1000); fon(k,'bug',f_bugun); X,Y,s=500,1560,1.62; golge(k,X,Y+14,240); d=S(b,b+.32,t)**2; hx,hy=X+225,Y-640; uz=t>b+.25; et=min(1,t/b); insan(k,'kiz27',X,Y,s,dict(yaw=.4,bas=4*q(t*8)*(not uz)+8*uz,I=dict(mutlu=(not uz and t<.7),gul=1 if not uz else -.9,uzgun=float(uz),kas=.8,goz=.2 if t<.7 else .8,agiz=.4 if not uz else .25,bakis=(.8,.1) if not uz else (.4,1),sok=float(b<t<b+.3)),sag=hed(hx,hy,X,Y,s),sol=(-160,300)),{1:lambda k,u:buz(k,float(u[0][0]),float(u[0][1])-10,.80,4,er=.45*et if t<b else 1.)})
    if t<b: [damla(k,hx+60*(i%2)-30,hy-60+520*((t*1.5+i*.33)%1),15,KIR) for i in range(3)]
    elif t<b+.32: buz(k,hx+16,hy-10+(Y+130-hy)*d,1.28,30*d,er=.45,cub=0)
    if t>=b+.32: z=min(1,(t-b-.32)/.2); P=[(hx-170*z,Y+20),(hx-90*z,Y-24),(hx+20,Y-44),(hx+120*z,Y-20),(hx+190*z,Y+16),(hx+90*z,Y+54),(hx-80*z,Y+52)]; k.dol(P,KIR); k.cizgi(P,14,kapali=True); k.cizgi([(hx-70,Y-4),(hx-10,Y-18)],12,.2,.2,c='#ffd0d8')
    etiket(k,330,300,'TODAY',None,100,min(1.06,yay(t,.03,2.6,8)),-4) if t<b+.3 else efekt(k,'PLOP!',540,230,200,KIR,t-b-.32,-6)
def s11(k,t,L):   # fikir: yeniden karistirir (basa baglanir)
    b=.8; kam(k,1.02+.02*t/L,540,1000)
    if t<b: fon(k,'z11',lambda z:isin(z,540,760,'#2f7fd6','#4f9ae8',28,'#fff3b8',950)); u=min(1.1,yay(t,.12)); insan(k,'kiz27',560,2110,2.5,dict(yaw=.1,I=dict(gul=1*u,goz=.5,kas=1,agiz=.3*u,bakis=(0,-.8)),sol=(-220,330),sag=(165,-70)),{1:lambda k,z:cubuk(k,(float(z[0][0]),float(z[0][1])+20),(float(z[0][0])+10,float(z[0][1])-170),18)}); u>.05 and (k.c.save(),k.c.translate(200,300),k.c.scale(u*.95,u*.95),daire(k,0,0,110,'#ffe03a',15),kutu(k,-46,96,46,170,'#aab4c4',None,11),k.cizgi([(-34,10),(-14,-24),(6,14),(28,-24)],10,.8,.8,ham=True),[k.cizgi([(150*math.cos(z),150*q(z)),(200*math.cos(z),200*q(z))],16,.3,.3,c='#ffffff') for z in(-3.0,-2.4,-1.57,-.8,-.1)],k.c.restore())
    else: t-=b; fon(k,'bug',f_bugun); karistir(k,t,'kiz27',renk=RK[1]); efekt(k,'FIZZZ!',850,300,125,'#ffe03a',t-.12,8)
D_=[1.9,1.8,2.4,1.6,2.2,2.2,2.3,1.9,2.4,2.2]; T0=np.r_[0,np.cumsum(D_)]; SB=[(f,float(a)) for f,a in zip((s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11),T0)]
sozsuz(float(T0[-1])+2.3)
if __name__=='__main__': calis(SB)
