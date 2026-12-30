"""Sozsuz: calar saat yokken insan uyandiran kadin (knocker-upper, Londra 1931)."""
from motor import *
sozsuz(25.4); q=math.sin
PEN=[(190,560),(540,560),(890,560),(190,930),(540,930),(890,930)]
def pencere(k,x,y,isik=0.,ac=0.,w=108,h=150):
    kutu(k,x-w-16,y-h-16,x+w+16,y+h+16,'#f2e6cc','#cdb88f',13); R(k,x-w,y-h,x+w,y+h,'#1c2f55'); 
    if isik>0: k.dol([(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)],'#ffd95a',isik,ham=True)
    for a in(-1,1): k.dol([(x+a*w,y-h),(x+a*w*.35,y-h),(x+a*w*.6,y),(x+a*w*.86,y+h*.8),(x+a*w,y+h)],'#c9462c' if isik>.5 else '#5a3a5a')
    k.cizgi([(x,y-h),(x,y+h)],12,.9,.9,ham=True); k.cizgi([(x-w,y),(x+w,y)],12,.9,.9,ham=True); [k.cizgi(e,12,.9,.9,ham=True) for e in([(x-w,y-h),(x+w,y-h)],[(x-w,y+h),(x+w,y+h)],[(x-w,y-h),(x-w,y+h)],[(x+w,y-h),(x+w,y+h)])]
def f_ev(k,ak=0):
    D,Dg,T_=[('#3a4a86','#2a3566','#4a5a9a'),('#c9623a','#a0441f','#d97a50')][ak]; R(k,0,0,W,1240,D); r=np.random.default_rng(2)
    for y in range(0,1240,44):
        for x in range(-60+(y//44%2)*55,W,110): r.random()<.42 and R(k,x+4,y+4,x+104,y+40,[Dg,T_][r.integers(0,2)])
    k.nokta((0,0,W,700),24,lambda x,y:max(0,.40*(1-y/700)),'#1c2450' if ak==0 else '#8a3518',.9); R(k,0,250,W,300,'#e8dcc0' if ak else '#8fa0c8'); [k.cizgi([(0,y),(W,y)],11,.9,.9,ham=True) for y in(250,300)]
    [pencere(k,x,y,0) for x,y in PEN]
    R(k,0,1240,W,H,'#4f5a80' if ak==0 else '#c9b08a'); k.cizgi([(0,1240),(W,1240)],13,.9,.9,ham=True); r=np.random.default_rng(5)
    for i in range(9):
        y=1262+i*i*8+i*26; x=-80
        while x<W: w=r.uniform(100,170)*(1+i*.12); h=26+i*9; k.dol([(x+8,y+3),(x+w-10,y),(x+w-4,y+h-4),(x+w*.5,y+h),(x+4,y+h-5)],(['#5f6c96','#66739c','#57648c'] if ak==0 else ['#d8bd96','#cfae82','#e0c8a4'])[r.integers(0,3)]); k.cizgi([(x+6,y+h-4),(x+w*.5,y+h),(x+w-4,y+h-4)],6,.4,.4); x+=w+6
def f_gok(k):   # catilar ve ay
    R(k,0,0,W,H,'#26356f'); k.nokta((0,0,W,1000),24,lambda x,y:max(0,.40*(1-y/1000)),'#141d47',.9); k.c.drawCircle(250,330,130,k.boya('#fff3b8')); k.c.drawCircle(205,300,26,k.boya('#e8d58a')); k.c.drawCircle(290,380,18,k.boya('#e8d58a')); r=np.random.default_rng(1); [k.c.drawCircle(float(x),float(y),float(z),k.boya('#ffffff')) for x,y,z in zip(r.uniform(0,W,40),r.uniform(0,700,40),r.uniform(2,6,40))]
def f_oda(k,yeni=0):
    A_,B_=('#4a5a9a','#3f4d88') if not yeni else ('#6fc9c0','#5ab5ac'); R(k,0,0,W,1300,A_); [R(k,x,0,x+60,1300,B_) for x in range(0,W,120)]; k.nokta((0,0,W,900),24,lambda x,y:max(0,.4*(1-y/900)),'#26356f' if not yeni else '#2f8f86',.9); R(k,0,1300,W,H,'#7a4a34' if not yeni else '#d9a066'); k.cizgi([(0,1300),(W,1300)],13,.9,.9,ham=True); [k.cizgi([(540+(x-540)*.7,1300),(540+(x-540)*1.8,H)],8,.9,.9,ham=True,c='#5a3322' if not yeni else '#a87040') for x in range(-300,1400,170)]
    pencere(k,270,470,0,w=170,h=230)
    if not yeni: kutu(k,800,330,980,560,'#e8c87a','#b8944a',13); k.dol([(830,360),(950,360),(950,530),(830,530)],'#8fb0a0',ham=True); k.dol([(850,520),(890,440),(935,520)],'#5a7a5a',ham=True)
    else: kutu(k,740,280,1000,600,'#ffffff','#d8e4e8',12); k.dol([(770,560),(830,430),(880,500),(930,400),(980,560)],'#ff8a5c'); k.c.drawCircle(830,370,34,k.boya('#ffe03a'))
def bezelye(k,x,y,r=20): daire(k,x,y,r,'#7ed957',7); k.c.drawCircle(x-r*.3,y-r*.3,r*.25,k.boya('#ffffff'))
def tup(k,a,b,w=34):
    a,b=np.float64(a),np.float64(b); d=(b-a)/np.hypot(*(b-a)); n=np.array([-d[1],d[0]])*w/2; P=[a-n*.7,b-n*1.15,b+n*1.15,a+n*.7]; k.dol(P,'#c98350',ham=True); k.dol([a+n*.1,b+n*.1,b+n*1.15,a+n*.7],'#8a5230',ham=True); k.cizgi(P+[P[0]],12,.9,.9,ham=True); [k.cizgi([a+(b-a)*u-n*1.0,a+(b-a)*u+n*1.0],8,.8,.8,ham=True) for u in(.25,.5,.75)]
def puf(k,x,y,t,s=1.):
    if 0<t<.5: u=t/.5; [daire(k,x+(40+130*u)*math.cos(a)*s,y+(40+130*u)*math.sin(a)*s,(34-26*u)*s,'#ffffff',8*s) for a in(-1.4,-.9,-.4,.1)]
def zzz(k,x,y,t): [k.yaz('Z',x+60*i+14*q(t*3+i),y-90*i-30*((t*.8)%1),70+30*i,'#ffffff',16,ac=-10+10*i) for i in range(3)]
def yatak(k,ad,t,kalk=0.,I=None,yorgan=('#c9462c','#8a2718'),yaw=-.2,sallan=0):
    kutu(k,900,760,1060,1500,'#8a5230','#5f3520',15); kutu(k,-20,1180,900,1330,'#8a5230','#5f3520',14); k.dol([(560,1010),(900,980),(930,1130),(900,1190),(560,1190)],'#fffdf5'); k.cizgi([(560,1010),(900,980),(930,1130),(900,1190),(560,1190)],13,kapali=True)
    c=k.c; c.save(); X,Y=720,1190
    if kalk<.05: c.translate(760,1080); c.rotate(68); c.translate(-760,-1080); insan_bas(k,ad,760,1130,.62,I or {},yaw,sallan)
    c.restore()
    if kalk>=.05: c.save(); c.clipRect(skia.Rect(0,0,W,1200)); insan(k,ad,640,1560-40*kalk,.98,dict(I=I or {},yaw=yaw,sallan=sallan,sol=(-190,40-90*kalk),sag=(190,40-90*kalk),elt=('acik','acik'),ela=(180,180),dirsek=(-1,1))); c.restore()
    n=8*q(t*2.4)*(kalk<.05); Q=[(-60,1090-n),(150,1050-n),(420,1040-n),(600,1070-n*.6),(700,1130),(720,1300),(640,1420),(300,1450),(-60,1430)]; k.dol(Q,yorgan[0]); k.kes(Q); [k.dol([(x,1000),(x+70,1000),(x+30,1500),(x-40,1500)],yorgan[1],.6,ham=True) for x in range(-20,760,170)]; k.dol([(480,1030),(640,1060),(740,1140),(740,1230),(620,1150),(470,1120)],'#fff3d6'); k.bit(); k.cizgi(Q,15,kapali=True); kutu(k,-20,1420,140,1560,'#8a5230','#5f3520',12); kutu(k,780,1420,900,1560,'#8a5230','#5f3520',12)
def insan_bas(k,ad,x,y,s,I,yaw,sallan=0): c=k.c; c.save(); c.translate(x,y); c.scale(s*.36,s*.36); c.translate(-562,-820); kk=k.kal; k.kal=1.6; D=KADRO[ad]; EI.sac_arka(k,D); EI.bas(k,D,I,yaw); D.get('sapka') and EI.sapka(k,D['sapka'],yaw,dict(sallan=sallan)); k.kal=kk; c.restore()
import insan as EI
def uyan(k,x,y,s,on=None,**p): insan(k,'uyandiran',x,y,s,p,on)
def agiz(x,y,s,yaw=0): return (x+yaw*26*s,y-1000*s)   # kafanin agzi (yaklasik)
def s1(k,t,L):   # gizlice nisan alir, PFFT
    kam(k,1.12-.06*t/L,420,1100); fon(k,'ev',f_ev); f=.95; sis=S(.35,.85,t)*(t<f); golge(k,330,1460,170); X,Y,s=330,1450,1.02; uyan(k,X,Y,s,yaw=.55,egim=-3-5*sis+9*(t>f)*math.exp(-6*max(0,t-f)),I=dict(goz=-.2,kas=.5,bakis=(.8,-.8),agiz=.02,kizgin=.4),sol=(130,-104),sag=(228,-178),dirsek=(1,1),on={1:lambda k,u:tup(k,(26,-803),(420,-1110))}); mx,my=X+26*s,Y-803*s; uc=(X+420*s,Y-1110*s)
    if sis>0: [ (k.c.drawCircle(X+a,Y-815*s,16+22*sis,k.boya('#f08a72',.9))) for a in(-52,66)]
    etiket(k,760,1640,'LONDON','1931',84,min(1.06,yay(t,.02,2.6,8)))
    if t>f: u=min(1,(t-f)/.5); puf(k,*uc,t-f,1.); bezelye(k,uc[0]+(960-uc[0])*u,uc[1]+(420-uc[1])*u-60*q(math.pi*u),22); efekt(k,'PFFT!',760,1000,170,'#7ed957',t-f,-8)
def s2(k,t,L):   # cama TOK, bezelye burna, adam firlar
    a,b=.22,.62; kam(k,1.05,600,950); fon(k,'oda',f_oda); kal=min(1.1,yay(t,b+.04,2.4,7)) if t>b else 0; yatak(k,'uykucu',t,kal,dict(kir=1,agiz=.35+.2*q(t*6),gul=0) if t<b else dict(kas=1,goz=.7,agiz=.8,sok=1),yaw=-.15,sallan=q(t*9)*.6)
    if t<b: zzz(k,500,900,t)
    if t<a: bezelye(k,-40+200*t/a,250+150*t/a,20)
    elif t<b: u=(t-a)/(b-a); bezelye(k,200+540*u,420+640*u-260*q(math.pi*u),20)
    elif t<b+.6: u=(t-b)/.6; bezelye(k,740-420*u,1040+420*u*u-300*q(math.pi*u),20)
    a<t<b+.1 and efekt(k,'TOK!',420,240,150,'#ffe03a',t-a,-7); efekt(k,'AAH!',620,330,190,'#ff8a5c',t-b-.05,6)
def s3(k,t,L):   # camdan el sallar, para atar
    kam(k,1.03,540,960); fon(k,'ev',f_ev); pencere(k,540,560,1,w=230,h=290); k.kes([(310,270,1),(770,270,1),(770,850,1),(310,850,1)]); insan(k,'uykucu',540,1330,.92,dict(yaw=.0,I=dict(mutlu=t>.5,goz=-.7,gul=.8,agiz=.15,bakis=(-.2,.9)),sag=(170+30*q(t*13),-60),sol=(-60,250),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,180+16*q(t*13)))); k.bit(); kutu(k,270,846,810,900,'#f2e6cc','#cdb88f',13)
    g=.55; X=560; golge(k,X,1770,170); u=min(1,max(0,(t-g)/.55)); uyan(k,X,1960,1.05,yaw=.1,I=dict(gul=.9*(t>g+.5),goz=-.1,kas=.4,bakis=(.1,-.9),mutlu=t>g+.8),sag=(230,-40),sol=(-150,300),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,180))
    if t>g and u<1: daire(k,660+135*u,860+150*u*u-160*q(math.pi*u),34,'#f2c14a',10); 
    if u>=1: daire(k,795,1010,38,'#f2c14a',10); k.yaz('6d',795,1012,32,'#8a5a10'); efekt(k,'CLINK!',250,1190,120,'#ffe03a',t-g-.55,-8)
def s4(k,t,L):   # sokak boyu TOK TOK, isiklar yanar
    kam(k,1.03,540,1000); fon(k,'ev',f_ev); T=[.25,.55,.85,1.15,1.45]; sira=[3,0,4,1,5]
    for tt,i in zip(T,sira):
        if t>tt: x,y=PEN[i]; pencere(k,x,y,1); insan_bas(k,('uykucu','romali2','kadin','huysuz','cocuk')[i%5],x,y+66,.52,dict(kas=.8,goz=.3,agiz=.25,bakis=(0,.8)),0); efekt(k,'TOK!',x+(40 if x<700 else -60),y-150,92,('#ffe03a','#7ed957','#ff8a5c')[i%3],t-tt,-8+4*(i%4))
    X=-60+1100*t/L; w=yuru(t,120,2.2); golge(k,X,1650,150); uyan(k,X,1640,.88,yaw=.6,I=dict(gul=.7,goz=-.3,kas=.3,bakis=(.7,-.5)),sag=(120,120),sol=(-90,230),dirsek=(1,1),on={1:lambda k,u:tup(k,u[0]+np.array([-60,190]),u[0]+np.array([70,-300]))},**{z:w[z] for z in('aysol','aysag','kalca')})
def s5(k,t,L):   # tek uyanmayan: uzun sopa SCRRR
    kam(k,1.06,560,960); fon(k,'ev',f_ev); x,y=540,560; [pencere(k,*PEN[i],1) for i in(0,2,3,4,5)]; pencere(k,x,y,0); zzz(k,610,480,t); X=300; dx=34*q(t*24)*(t>.4); golge(k,X,1500,170); uyan(k,X,1490,1.0,yaw=.45,egim=-3,I=dict(kizgin=.7,kas=.3,goz=-.2,agiz=.02,bakis=(.5,-.9)),sol=(176+dx*.7,180),sag=(204+dx*.8,60),dirsek=(1,1)); a,b=np.float64((X+40,1430)),np.float64((x-10+dx,y+110)); n=(b-a)/np.hypot(*(b-a)); k.cizgi([a,b],30,.9,.9,ham=True); k.cizgi([a,b],14,.9,.9,ham=True,c='#e0b070'); [k.cizgi([b,b+np.array([z*26,-70])],9,.8,.4) for z in(-1.6,-.5,.5,1.6)]; [elcik(k,a+(b-a)*z,190,'yumruk',KADRO['uyandiran'],1,1.1) for z in(.71,.86)]; efekt(k,'SCRRR!',740,1130,170,'#ffe03a',t-.45,-10)
def s6(k,t,L):   # kova SPLASH
    a=.55; kam(k,1.03,540,960); fon(k,'ev',f_ev); [pencere(k,*PEN[i],1) for i in(3,5)]; pencere(k,540,520,1,w=230,h=270); k.kes([(310,250,1),(770,250,1),(770,790,1),(310,790,1)]); insan(k,'huysuz',540,1290,.94,dict(yaw=-.1,I=dict(kizgin=1,goz=-.3,agiz=.4,bakis=(-.1,.9)),sol=(-110,80),sag=(110,80),dirsek=(1,-1))); k.bit()
    v=S(a-.2,a,t); c=k.c; c.save(); c.translate(540,800-30*v); c.rotate(150*v); K_=[(-110,-90),(110,-90),(84,100),(-84,100)]; k.dol(K_,'#8fa0b4',ham=True); k.dol([(30,-90),(110,-90),(84,100),(20,100)],'#5f7088',ham=True); k.cizgi(K_+[K_[0]],14,.9,.9,ham=True); [k.cizgi([(-104,y),(104,y)],8,.8,.8,ham=True) for y in(-40,50)]; c.restore()
    X=560; isl=t>a+.32; uyan(k,X,1960,1.05,yaw=0,I=dict(kas=1,goz=.4,agiz=.5,bakis=(0,-.9),sok=1) if not isl else dict(kir=(int(t*4)%2==0),goz=-.6,kas=-.1,agiz=.02,gul=-.8,bakis=(0,.3)),sol=(-190,30) if not isl else (-150,330),sag=(190,30) if not isl else (150,330),elt=('acik','acik') if not isl else ('yumruk','yumruk'),ela=(180,180) if not isl else (None,None),dirsek=(-1,1) if not isl else (1,-1))
    if a<t<a+.75: u=(t-a)/.35; y1=840+520*min(1,u); w=1-S(.55,.75,t-a); P=[(450,800),(630,800),(680,y1-120),(760,y1+60),(640,y1+20),(560,y1+110),(480,y1+20),(360,y1+70),(410,y1-130)]; k.dol(P,'#7fd4ff',.9*w+.05); k.cizgi(P,14,kapali=True); [k.cizgi([(490+i*50,840),(480+i*56,y1-60)],9,.3,.3,c='#ffffff') for i in range(3)]
    if isl: r=np.random.default_rng(int(t*10)); [(k.dol([(x,y-26),(x+13,y),(x,y+16),(x-13,y)],'#7fd4ff'),k.cizgi([(x,y-26),(x+13,y),(x,y+16),(x-13,y)],7,kapali=True)) for x,y in zip(r.uniform(330,800,9),r.uniform(1000,1700,9))]; k.c.save(); k.c.translate(X,1800); k.c.scale(1,.2); k.c.drawCircle(0,0,330,k.boya('#7fd4ff',.8)); k.c.restore()
    efekt(k,'SPLASH!',540,1180,200,'#7fe0ff',t-a-.12,-6) if t<a+1.0 else None
def f_fab(k):
    R(k,0,0,W,1240,'#ffb35a'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.4*(1-y/900)),'#e0603f',.9); k.c.drawCircle(820,520,190,k.boya('#fff3b8'))
    for x,h in((110,300),(300,220),(880,340)): R(k,x-44,h,x+44,900,'#a0441f'); R(k,x+10,h,x+44,900,'#74301a'); k.cizgi([(x-44,h),(x-44,900)],12,.9,.9,ham=True); k.cizgi([(x+44,h),(x+44,900)],12,.9,.9,ham=True); kutu(k,x-58,h-30,x+58,h+16,'#74301a',None,11)
    kutu(k,-20,760,1100,1244,'#c9562c','#9a3f1f',14); [kutu(k,x,830,x+110,960,'#ffe27a','#e0b040',10) for x in range(40,1040,150) if not 380<x<640]; kutu(k,390,860,690,1244,'#5a2f22',None,14); kutu(k,330,780,750,858,'#fff4e0',None,12); k.yaz('FACTORY',540,820,64,k.mur); R(k,0,1240,W,H,'#d8b48a'); k.cizgi([(0,1240),(W,1240)],13,.9,.9,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.4,H)],8,.8,.8,ham=True,c='#b08a5c') for x in range(-300,1400,150)]
def s7(k,t,L):   # herkes ise yetisir
    kam(k,1.03,540,960); fon(k,'fab',f_fab); [ [daire(k,x+34*j+20*q(t*2+j),250-h_-80*j-((t*90)%80),34+14*j,'#fff4e0',9) for j in range(3)] for x,h_ in((110,-20),(880,-60))]
    for i,(ad,y,v,x0,s) in enumerate((('isci',1430,560,-250,.70),('kadin',1480,600,-520,.72),('isci2',1540,640,-60,.76),('uykucu',1640,700,-420,.84),('baska',1700,680,-820,.86))): X=x0+v*t; w=yuru(t+i*.17,150,2.7,1); golge(k,X,y,120); insan(k,ad,X,y,s,dict(yaw=.6,egim=9,I=dict(gul=.6,goz=.0,agiz=.25,kas=.4),sag=(150*q(t*17+i),170),sol=(-150*q(t*17+i),170),dirsek=(1,1),**{z:w[z] for z in('aysol','aysag','kalca')}))
    efekt(k,'TOOOT!',620,170,190,'#ffe03a',t-.15,-5)
def s8(k,t,L):   # kendisi gun dogunca uyur
    kam(k,1.05-.0*t,600,980); fon(k,'oda',f_oda); pencere(k,270,470,1,w=170,h=230); k.c.drawCircle(270,560,70,k.boya('#fff8d8')); yatak(k,'uyandiran',t,0,dict(kir=1,gul=.8,agiz=.1+.1*q(t*5)),('#3f8f86','#2a665f'),yaw=-.1); zzz(k,520,880,t); tup(k,(960,1500),(1010,930),30); efekt(k,'YAWN...',560,300,130,'#ffffff',t-.15,-4) if t<1.1 else None
def saat(k,x,y,s,t,cal=1):
    c=k.c; c.save(); c.translate(x+cal*8*q(t*60),y); c.rotate(cal*7*q(t*47)); c.scale(s,s); [ (c.save(),c.translate(a*92,-150),c.rotate(a*32),c.drawCircle(0,0,62,k.boya(k.mur)),c.drawCircle(0,0,49,k.boya('#f2c14a')),c.restore()) for a in(-1,1)]; k.cizgi([(-46,-196),(0,-236),(46,-196)],18,.9,.9); [k.cizgi([(a*80,120),(a*120,176)],30,.9,.9,ham=True) for a in(-1,1)]; daire(k,0,0,160,'#ff4b3e',16); daire(k,0,0,120,'#fffdf5',11); [k.cizgi([(98*math.cos(a),98*math.sin(a)),(82*math.cos(a),82*math.sin(a))],9,.9,.9,ham=True) for a in np.linspace(0,6.283,13)[:-1]]; k.cizgi([(0,0),(0,-74)],13,.9,.7,ham=True); k.cizgi([(0,0),(-46,40)],16,.9,.7,ham=True); c.drawCircle(0,0,12,k.boya(k.mur)); c.restore()
def f_vit(k):
    R(k,0,0,W,1240,'#7d2f55'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.4*(1-y/900)),'#4f1838',.9); kutu(k,300,300,1100,1120,'#f2c14a','#c9902a',16); R(k,340,340,1100,1080,'#8fdcf0'); isin(k,740,760,'#5fc3d6','#7fd4e4',22) if 0 else None; [k.dol([(x,340),(x+90,340),(x-160,1080),(x-250,1080)],'#c4f0fa',.7,ham=True) for x in(620,860,1100)]; R(k,340,960,1100,1080,'#8a5230'); k.cizgi([(340,960),(1100,960)],12,.9,.9,ham=True)
    for i in range(7): x=260+i*130; k.dol([(x,200),(x+130,200),(x+130,300),(x+65,336),(x,300)],['#c9281e','#fff4e0'][i%2],ham=True); k.cizgi([(x,200),(x,300),(x+65,336),(x+130,300),(x+130,200)],10,.8,.8,ham=True)
    R(k,0,1240,W,H,'#8f9ab8'); k.cizgi([(0,1240),(W,1240)],13,.9,.9,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.4,H)],8,.8,.8,ham=True,c='#66708f') for x in range(-300,1400,150)]
def s9(k,t,L):   # vitrinde calar saat
    kam(k,1.03+.05*t/L,600,960); fon(k,'vit',f_vit); a=.75; saat(k,760,790,1.05,t,float(t>a)); etiket(k,900,430,'NEW!',None,80,1,6,'#ff8ab8'); X=280; golge(k,X,1560,170); u=S(a,a+.25,t); uyan(k,X,1560,1.06,yaw=.55,egim=-5*u,I=dict(goz=-.3+1.1*u,kas=.2+.8*u,agiz=.02+.75*u,bakis=(.9,-.1),sok=u),sol=(-90+0*u,290),sag=(190,210+30*u),dirsek=(1,1),on={1:lambda k,z:tup(k,z[0]+np.array([-60-40*u,150]),z[0]+np.array([110+60*u,-330+560*u]))}); efekt(k,'RRRING!',640,1690,180,'#ffe03a',t-a,-6); t>a and [k.cizgi([(760+230*math.cos(z),770+230*math.sin(z)),(760+290*math.cos(z),770+290*math.sin(z))],16,.3,.3) for z in(-.5,0,.5,3.6,3.14,2.7)]
def s10(k,t,L):   # bugun: telefon, erteleme
    kam(k,1.04,560,960); fon(k,'oda2',f_oda,1); pencere(k,270,470,.9,w=170,h=230); etiket(k,560,190,'TODAY',None,92,min(1.06,yay(t,.02,2.6,8)),-3); V=[.95,1.95]; sus=any(v<t<v+.42 for v in V); yatak(k,'genc27',t,0,dict(kir=1,agiz=.1,gul=0,kizgin=.4*(not sus)),('#3f6fd6','#2a4fa0'),yaw=-.15)
    x,y=300,1000; c=k.c; kutu(k,130,1090,470,1130,'#c98350',None,12); c.save(); c.translate(x+(0 if sus else 12*q(t*70)),y); c.rotate(0 if sus else 6*q(t*60)); kutu(k,-66,-112,66,92,'#1c1c2a',None,12); kutu(k,-52,-94,52,74,'#ff5c4a' if not sus else '#3a3a50',None,2); k.yaz('6:00',0,-34,40,'#ffffff'); not sus and k.yaz('((!))',0,30,36,'#ffe03a'); c.restore(); kutu(k,150,1130,450,1560,'#e0a868','#b57c40',14)
    d=min([abs(t-v) if t<v else max(0,t-v-.3) for v in V]); u=1-S(0,.22,d); a,b=np.float64((730,1170)),np.float64((330+230*(1-u),930+190*(1-u))); u>.02 and (uzuv(k,a,(560,1000),b,[92,88,74,68,62],'#d99a2b','#a06a18'),elcik(k,b,110,'acik',KADRO['genc27'],1,1.5))
    not sus and efekt(k,'RRRING!',640,640,170,'#ffe03a',.4,-6); sus and efekt(k,'SNOOZE',640,640,150,'#8fd0ff',.4,4)
def s11(k,t,L):   # eski usul geri doner
    b=1.25
    if t<b: kam(k,1.05,600,950); fon(k,'oda2',f_oda,1); pencere(k,270,470,.9,w=170,h=230); kal=min(1.1,yay(t,.38,2.4,7)) if t>.38 else 0; yatak(k,'genc27',t,kal,dict(kir=1) if t<.38 else dict(kas=1,goz=.7,agiz=.8,sok=1),('#3f6fd6','#2a4fa0'),yaw=-.15); u=t/.34; t<.34 and bezelye(k,200+540*u,420+640*u-260*q(math.pi*u),20); efekt(k,'TOK!',430,240,170,'#ffe03a',t,-7) if t<.45 else efekt(k,'AAH!',620,330,190,'#ff8a5c',t-.42,6)
    else:
        t-=b; kam(k,1.05,540,900); fon(k,'son',lambda z:isin(z,540,860,'#2f7fd6','#4f9ae8',30,'#fff3b8',950)); insan(k,'uyandiran',500,2560,2.05,dict(yaw=.25,I=dict(gul=.9,goz=-.2,kas=.5,bakis=(.5,-.1),mutlu=t>.55),sol=(-140,330),sag=(172,60),dirsek=(1,1)),{1:lambda k,z:tup(k,z[0]+np.array([-50,260]),z[0]+np.array([60,-330]))}); [yildiz5(k,x,y,46*min(1,yay(t,.5+.1*i)),c1) for i,(x,y,c1) in enumerate(((170,420,'#ffe03a'),(330,250,'#ff8ab8'),(800,330,'#7ed957')))]
        u=min(1,max(0,(t-1.15)/.62)); t>1.1 and efekt(k,'PFFT!',300,1500,190,'#7ed957',t-1.1,-8); u>0 and bezelye(k,940-400*u,690+270*u,26+1250*u**2.6)
def yildiz5(k,x,y,r,c1):
    if r>4: P=[(x+(r if i%2==0 else r*.5)*q(math.pi*i/5),y-(r if i%2==0 else r*.5)*math.cos(math.pi*i/5)) for i in range(10)]; k.dol(P,c1,ham=True); k.cizgi(P+[P[0]],10,.9,.9,ham=True)
D_=[2.3,1.9,1.9,2.3,1.9,2.2,2.2,1.9,2.4,2.7]; T0=np.r_[0,np.cumsum(D_)]; SB=[(f,float(a)) for f,a in zip((s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11),T0)]; A.SURE=float(T0[-1])+3.1
if __name__=='__main__': calis(SB)
