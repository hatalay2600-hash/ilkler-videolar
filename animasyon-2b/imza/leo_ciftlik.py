"""LEO: ciftlik mekani ve konusan hayvanlar (cocuk cizgi roman). inek, tavuk, koyun, domuz, at, kuzu + f_ciftlik.
Hepsi: hayvan(k,x,yer_y,s,P,t)  P: yon(1 saga bakar,-1 sola), zip, ez, egik, I(goz,mutlu,agiz,gul,bakis,saskin)"""
from leo_minik import *
q=math.sin
def _bas(k,P):  # ortak govde donusumu
    c=k.c; ez=P.get('ez',1.); c.save(); c.translate(P['_x'],P['_y']-P.get('zip',0)); s=P['_s']; c.scale(s*P.get('yon',1)*(2-ez if ez<1 else 1),s*ez)
def bacak4(k,xs,ust,c1,c2,t,yu=0,toynak='#5a3a2a',w=(56,50),hz=3.):
    for i,x in enumerate(xs):
        d=40*yu*q(6.283*(t*hz+i*.5)); a=max(0,math.cos(6.283*(t*hz+i*.5)))*28*yu
        boru(k,[(x,ust),(x+d*.4,ust*.45),(x+d,-30-a)],w,c1,c2,13); T=[(x+d-34,-34-a),(x+d+34,-34-a),(x+d+38,-a),(x+d-38,-a)]; k.dol(T,toynak,ham=True); k.cizgi(T+[T[0]],12,.9,.9,ham=True)
def agizc(k,mx,my,I,w0=46):
    g,a=I.get('gul',.6),I.get('agiz',0.)
    if a>.06: w,h=w0+18*g,16+60*a; M=[(mx-w,my-8*g),(mx,my+4),(mx+w,my-8*g),(mx+w*.66,my+h*.7),(mx,my+h),(mx-w*.66,my+h*.7)]; mp=k.dol(M,'#8a1c3a'); k.kes(mp); k.dol([(mx-w,my+h*.6),(mx,my+h*.42),(mx+w,my+h*.6),(mx+w,my+h+20),(mx-w,my+h+20)],'#ff6f86'); k.bit(); k.cizgi(M,13,kapali=True)
    else: k.cizgi([(mx-w0,my-12*g+4),(mx,my+16*g),(mx+w0,my-12*g+4)],14,.4,.4)
def kirpik(k,x,y,r): [k.cizgi([(x+a*r*.6,y-r*.92),(x+a*r*.9,y-r*1.22)],9,.4,.2) for a in(-.2,.5)]
# ---------------- INEK ----------------
def inek(k,x,y,s,P,t=0):
    P=dict(P,_x=x,_y=y,_s=s); I=P.get('I',{}); _bas(k,P); c=k.c; K=('#fffaf0','#e4d6c4'); yu=P.get('yuru',0)
    w=q(t*3)*.6; k.cizgi([(-250,-380),(-320,-330+20*w),(-330+30*w,-220)],22,.9,.4); daire(k,-330+30*w,-210,26,'#3a2a2a',9)
    bacak4(k,(-200,-80),-250,K[1],koyu(K[1],.85),t,yu,w=(70,62))
    G=[(-280,-300),(-250,-430),(-100,-470),(120,-470),(250,-440),(290,-320),(250,-220),(80,-200),(-120,-200),(-260,-220)]; gp=k.dol(G,K[0]); k.kes(gp)
    for (a,b,r) in((-170,-400,70),(-40,-250,62),(130,-420,58),(-230,-260,40),(200,-280,46)): k.dol([(a+r*math.cos(z)*(1+.25*q(z*3)),b+r*math.sin(z)*.85) for z in np.linspace(0,6.28,9)[:-1]],'#3a2f3a')
    k.dol([(-300,-260),(320,-260),(320,-180),(-300,-180)],K[1],.7); k.nokta((-280,-300,300,-200),20,lambda x,y:.35,K[1],.8); k.bit(); k.cizgi(G,17,kapali=True)
    U=[(-40,-212),(60,-212),(70,-170),(10,-150),(-50,-170)]; k.dol(U,'#ffaec2'); k.cizgi(U,12,kapali=True); [k.cizgi([(a,-160),(a,-132)],14,.6,.6,c='#ff8aa8') for a in(-20,10,40)]
    bacak4(k,(100,220),-250,K[0],K[1],t+.25,yu,w=(70,62))
    k.cizgi([(220,-440),(300,-500)],120,.9,.9); k.cizgi([(222,-440),(300,-500)],92,.9,.9,c=K[0])
    c.translate(330,-560); c.rotate(P.get('egik',0)); hx=0
    for a in(-1,1): E=[(a*120,-60),(a*215,-96),(a*240,-50),(a*200,-10),(a*130,-20)]; k.dol(E,K[0]); k.kes(E); k.dol([(a*150,-60),(a*215,-70),(a*205,-34),(a*150,-34)],'#ffaec2'); k.bit(); k.cizgi(E,14,kapali=True)
    for a in(-1,1): Hn=[(a*70,-140),(a*92,-210),(a*130,-236),(a*118,-196),(a*104,-134)]; k.dol(Hn,'#fff0b8'); k.cizgi(Hn,13,kapali=True)
    H_=[(-150,-40),(-130,-140),(-50,-176),(50,-176),(130,-140),(150,-40),(130,60),(0,90),(-130,60)]; hp=k.dol(H_,K[0]); k.kes(hp); k.dol([(-40,-200),(40,-200),(70,-120),(30,-90),(-50,-110)],'#3a2f3a'); k.dol([(70,-200),(220,-200),(220,140),(60,140),(110,10)],K[1],.7); k.bit(); k.cizgi(H_,17,kapali=True)
    for a in(-1,1): k.cizgi([(a*26,-176),(a*16,-210),(a*34,-226)],12,.6,.3,c='#8a5230')
    for a in(-1,1): goz(k,a*62,-56,48,I,a); I.get('mutlu') or kirpik(k,a*62,-56,48)
    Mz=[(-128,40),(-110,-6),(0,-20),(110,-6),(128,40),(110,120),(0,146),(-110,120)]; k.dol(Mz,'#ffb8c8'); k.kes(Mz); k.dol([(30,-30),(160,-30),(160,160),(40,160),(70,60)],'#ff98b0',.8); k.bit(); k.cizgi(Mz,16,kapali=True)
    for a in(-1,1): c.save(); c.translate(a*52,26); c.scale(1,1.3); c.drawCircle(0,0,16,k.boya('#8a2a4a')); c.restore()
    agizc(k,0,84,I,44); [k.c.drawCircle(a*96,6,12,k.boya('#ff7f9a',.7)) for a in(-1,1)]
    c.restore()
    if P.get('zil',1): pass
# ---------------- TAVUK ----------------
def tavuk(k,x,y,s,P,t=0):
    P=dict(P,_x=x,_y=y,_s=s); I=P.get('I',{}); _bas(k,P); c=k.c; K=('#fffdf6','#e8dccb'); kn=P.get('kanat',0)
    for a in(-30,30): k.cizgi([(a,-70),(a+6,-20),(a+10,0)],14,.8,.8,c='#ff9f1c'); k.cizgi([(a-20,0),(a+10,0),(a+34,-6)],12,.8,.8,c='#ff9f1c')
    for i,(a,b) in enumerate(((-170,-260),(-200,-210),(-190,-160))): T=[(-90,-180),(a,b-20),(a-30,b+10),(-100,-140)]; k.dol(T,('#ff5c4a','#ffb03a','#3f9fff')[i]); k.cizgi(T,12,kapali=True)
    B=[(-130,-150),(-110,-230),(0,-250),(100,-220),(130,-130),(90,-60),(0,-40),(-100,-60)]; bp=k.dol(B,K[0]); k.kes(bp); k.dol([(20,-260),(160,-260),(160,-20),(0,-20),(60,-120)],K[1],.7); k.bit(); k.cizgi(B,15,kapali=True)
    c.save(); c.translate(-10,-140); c.rotate(-40*kn); Wg=[(-70,-20),(0,-50),(80,-20),(60,30),(-40,40)]; k.dol(Wg,K[1]); k.cizgi(Wg,13,kapali=True); [k.cizgi([(a,-10),(a+10,26)],7,.3,.3,c='#c9b8a2') for a in(-20,10,40)]; c.restore()
    c.translate(70,-250); c.rotate(P.get('egik',0))
    Kb=[(-50,-70),(-40,-110),(-14,-96),(0,-134),(24,-100),(46,-122),(56,-70)]; k.dol(Kb,'#ff4b3e'); k.cizgi(Kb,12,kapali=True)
    Hd=[(-80,0),(-70,-60),(0,-86),(70,-60),(84,0),(60,60),(0,76),(-60,60)]; hp=k.dol(Hd,K[0]); k.kes(hp); k.dol([(30,-100),(120,-100),(120,100),(20,100),(50,0)],K[1],.6); k.bit(); k.cizgi(Hd,14,kapali=True)
    goz(k,-6,-14,30,I,1); I.get('mutlu') or kirpik(k,-6,-14,30)
    a=I.get('agiz',0); Bk=[(48,-10),(118,6),(52,22)]; Bk2=[(52,22),(110,30+60*a),(48,40+30*a)]; k.dol(Bk,'#ffc928',ham=True); k.cizgi(Bk+[Bk[0]],11,.9,.9,ham=True)
    if a>.05: k.dol([(50,20),(108,26+50*a),(48,38+28*a)],'#8a1c3a',ham=True)
    k.dol(Bk2,'#ffb000',ham=True); k.cizgi(Bk2+[Bk2[0]],11,.9,.9,ham=True); W_=[(30,40),(54,50),(44,92),(24,76)]; k.dol(W_,'#ff4b3e'); k.cizgi(W_,10,kapali=True)
    c.drawCircle(-50,22,13,k.boya('#ff8f8a',.6)); c.restore()
def civciv(k,x,y,s,t=0,ac=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); [k.cizgi([(a,-20),(a,0)],9,.8,.8,c='#ff9f1c') for a in(-14,14)]; daire(k,0,-60,52,'#ffe03a',11); daire(k,22,-118,36,'#ffe03a',11); c.drawCircle(30,-124,8,k.boya(k.mur)); c.drawCircle(27,-127,3,k.boya('#ffffff')); k.dol([(52,-120),(74,-112),(52,-104)],'#ff9f1c',ham=True); c.restore()
# ---------------- MEKAN ----------------
def ahir(k,X,Y,w=620,h=560):
    "kirmizi ahir: on cephe, catı, beyaz X kapilar, samanlik penceresi"
    R_=[(X-w/2,Y),(X-w/2,Y-h),(X,Y-h-260),(X+w/2,Y-h),(X+w/2,Y)]; k.dol(R_,'#e8433a',ham=True); k.kes([(p[0],p[1],1) for p in R_]); [k.cizgi([(X-w/2,y),(X+w/2,y)],7,.9,.9,ham=True,c='#c22f2a') for y in range(int(Y-h-240),int(Y),46)]; k.dol([(X+w*.18,Y-h-300),(X+w,Y-h-300),(X+w,Y+10),(X+w*.18,Y+10)],'#b52a28',.55,ham=True); k.bit(); k.cizgi(R_+[R_[0]],18,.9,.9,ham=True)
    k.cizgi([(X-w/2-50,Y-h+30),(X,Y-h-300),(X+w/2+50,Y-h+30)],64,.95,.95,ham=True); k.cizgi([(X-w/2-46,Y-h+30),(X,Y-h-296),(X+w/2+46,Y-h+30)],40,.95,.95,ham=True,c='#fffaf0')
    D=[(X-170,Y),(X-170,Y-330),(X+170,Y-330),(X+170,Y)]; k.dol(D,'#c22f2a',ham=True); [k.cizgi(p,26,.9,.9,ham=True) for p in([(X-170,Y),(X-170,Y-330),(X+170,Y-330),(X+170,Y)],[(X,Y),(X,Y-330)],[(X-170,Y-330),(X,Y)],[(X,Y-330),(X-170,Y)],[(X,Y-330),(X+170,Y)],[(X+170,Y-330),(X,Y)])]
    [k.cizgi(p,13,.9,.9,ham=True,c='#fffaf0') for p in([(X-170,Y),(X-170,Y-330),(X+170,Y-330),(X+170,Y)],[(X,Y),(X,Y-330)],[(X-170,Y-330),(X,Y)],[(X,Y-330),(X-170,Y)],[(X,Y-330),(X+170,Y)],[(X+170,Y-330),(X,Y)])]
    Wd=[(X-90,Y-h-110),(X+90,Y-h-110),(X+90,Y-h+20),(X-90,Y-h+20)]; k.dol(Wd,'#5a2a1a',ham=True); [k.dol([(X-80+i*30,Y-h-20),(X-50+i*28,Y-h-60),(X-30+i*30,Y-h+16)],'#ffd84a') for i in range(5)]; k.cizgi(Wd+[Wd[0]],20,.9,.9,ham=True); k.cizgi(Wd+[Wd[0]],9,.9,.9,ham=True,c='#fffaf0')
def balya(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); B=[(-150,0),(-160,-150),(150,-150),(160,0)]; k.dol(B,'#ffd35c'); k.kes(B); [k.cizgi([(-170,-30-i*30+8*q(i)),(170,-26-i*30)],7,.2,.2,c='#e0a830') for i in range(5)]; k.dol([(60,-170),(180,-170),(180,10),(60,10)],'#e8b23a',.7); k.bit(); k.cizgi(B,15,kapali=True); [k.cizgi([(a,-150),(a+4,0)],14,.9,.9,c='#c9822a') for a in(-70,70)]; [k.cizgi([(-150+i*30,-150),(-140+i*30,-176)],7,.3,.2,c='#e0a830') for i in range(10)]; c.restore()
def cit(k,x0,x1,y,h=170,c1='#c98350'):
    for x in range(int(x0),int(x1),170): D_=[(x,y),(x,y-h),(x+26,y-h-30),(x+52,y-h),(x+52,y)]; k.dol(D_,c1,ham=True); k.dol([(x+34,y-h-10),(x+52,y-h),(x+52,y),(x+34,y)],koyu(c1,.8),ham=True); k.cizgi(D_+[D_[0]],12,.9,.9,ham=True)
    for yy in(y-h*.78,y-h*.35): k.dol([(x0,yy-22),(x1,yy-22),(x1,yy+22),(x0,yy+22)],c1,ham=True); k.dol([(x0,yy+6),(x1,yy+6),(x1,yy+22),(x0,yy+22)],koyu(c1,.82),ham=True); [k.cizgi([(x0,v),(x1,v)],11,.9,.9,ham=True) for v in(yy-22,yy+22)]
def silo(k,x,y):
    S_=[(x-110,y),(x-110,y-640),(x+110,y-640),(x+110,y)]; k.dol(S_,'#b9d3e6',ham=True); k.kes([(p[0],p[1],1) for p in S_]); [k.cizgi([(x-120,v),(x+120,v)],8,.9,.9,ham=True,c='#8fb0cc') for v in range(int(y-600),int(y),80)]; k.dol([(x+30,y-700),(x+130,y-700),(x+130,y),(x+30,y)],'#8fb0cc',.6,ham=True); k.bit(); k.cizgi(S_+[S_[0]],16,.9,.9,ham=True)
    D=[(x-130,y-640),(x-110,y-720),(x,y-770),(x+110,y-720),(x+130,y-640)]; k.dol(D,'#ff5c4a'); k.cizgi(D,15,kapali=True)
def degirmen(k,x,y,t,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s)
    T=[(-80,0),(-44,-520),(44,-520),(80,0)]; k.dol(T,'#fffaf0',ham=True); k.dol([(10,-520),(44,-520),(80,0),(20,0)],'#e4d8ea',ham=True); k.cizgi(T+[T[0]],14,.9,.9,ham=True); D=[(-34,0),(-34,-110),(34,-110),(34,0)]; k.dol(D,'#3f9fff',ham=True); k.cizgi(D,12,.9,.9,ham=True)
    a0=t*1.1
    for i in range(4):
        a=a0+i*1.5708; ca,sa=math.cos(a),math.sin(a); f=lambda r,w:(r*ca-w*sa,-520+r*sa+w*ca); P_=[f(40,-14),f(300,-14),f(300,-74),f(80,-74),f(40,-14)]
        k.dol(P_,('#ffe03a','#ff8ab8','#7fe0ff','#7ed957')[i],ham=True); [k.cizgi([f(r,-14),f(r,-74)],7,.9,.9,ham=True) for r in(150,225)]; k.cizgi([f(80,-44),f(300,-44)],7,.9,.9,ham=True); k.cizgi(P_,12,.9,.9,ham=True); k.cizgi([f(0,0),f(300,0)],16,.9,.9,ham=True)
    daire(k,0,-520,38,'#ff5c4a',11); c.restore()
def f_ciftlik(k):
    "gunesli ciftlik avlusu: tepeler, kirmizi ahir, silo, renkli degirmen, cit, saman balyalari, toprak avlu, camur birikintisi"
    R(k,0,0,W,1240,'#74d3ff'); k.nokta((0,0,W,900),30,lambda x,y:max(0,.45*(1-y/900)),'#3aaef0',.8)
    X,Y=W*.08,250; [k.dol([(X+190*math.cos(a-.10),Y+190*math.sin(a-.10)),(X+290*math.cos(a),Y+290*math.sin(a)),(X+190*math.cos(a+.10),Y+190*math.sin(a+.10))],'#fff08a',ham=True) for a in np.arange(0,6.2,.52)]; daire(k,X,Y,150,'#ffe03a',16); [k.c.drawCircle(X+a*55,Y-10,14,k.boya(k.mur)) for a in(-1,1)]; k.cizgi([(X-60,Y+40),(X,Y+76),(X+60,Y+40)],14,.4,.4)
    bulut(k,W*.30,230,1.2); bulut(k,W*.55,150,.9); bulut(k,W*.93,260,1.3)
    for P_,c1 in(([(-60,1240),(-60,820),(420,700),(900,820),(1300,980),(1600,1240)],'#b5e57a'),([(800,1240),(1200,900),(1700,760),(2200,820),(W+80,700),(W+80,1240)],'#9edd68')): k.dol(P_,c1); k.cizgi(P_,15,.8,.8)
    for i,(x0,y0) in enumerate(((300,820),(560,760),(1900,800))): [k.cizgi([(x0+j*60-80,y0+40+j*14),(x0+j*60+80,y0+20+j*14)],8,.2,.2,c='#7fbf4a') for j in range(3)]
    degirmen(k,W*.50,1060,0,.8); silo(k,W*.90,1240); ahir(k,W*.73,1240)
    agac(k,W*.20,1150,.75,'#5fce5a',0,1); agac(k,W*.985,1180,.9,'#4fbf58',0,1)
    R(k,0,1240,W,H,'#9edc62'); k.cizgi([(0,1240),(W,1240)],14,.9,.9,ham=True); k.nokta((0,1260,W,H),30,lambda x,y:.34*max(0,(y-1300)/600),'#6cbf44',.9)
    P_=[(-60,1560),(400,1420),(1300,1360),(2000,1390),(W+60,1330),(W+60,1720),(2000,1700),(1300,1760),(500,1820),(-60,1860)]; k.dol(P_,'#f2c98a'); k.cizgi(P_,15,kapali=True); r=np.random.default_rng(7); [k.c.drawCircle(float(r.uniform(100,2560)),float(r.uniform(1450,1720)),float(r.uniform(5,12)),k.boya('#d9a560')) for _ in range(60)]
    k.c.save(); k.c.translate(W*.86,1560); k.c.scale(1,.26); [k.c.drawCircle(0,0,r_,k.boya(c1)) for r_,c1 in((300,k.mur),(282,'#9a6a40'),(200,'#b5845a'))]; k.c.restore()
    cit(k,-20,W*.52,1250); cit(k,W*.95,W+60,1250)
    balya(k,W*.565,1300,1.); balya(k,W*.60,1150,.8); balya(k,W*.53,1150,.8)
    for i in range(30): x,y=float(r.uniform(20,W-20)),float(r.choice([r.uniform(1270,1380),r.uniform(1800,1900)])); [k.cizgi([(x+a*5,y),(x+a*16,y-26)],8,.4,.1,c='#4f9a34') for a in(-1,0,1)]
    for i in range(12): cicek(k,80+i*220+r.uniform(-40,40),1880 if i%2 else 1330,('#ff7fb8','#ffffff','#b57bff','#ff8a3c')[i%4])
# ---------------- ORDEK ----------------
def ordek(k,x,y,s,P,t=0):
    "yuzerken P['yuz']=1: ayaklar yok, altinda dalga"
    P=dict(P,_x=x,_y=y,_s=s); I=P.get('I',{}); _bas(k,P); c=k.c; K=('#fffdf6','#e2d8ca'); yz=P.get('yuz',0)
    if not yz:
        for a,f in((-26,0),(30,.5)): d=10*P.get('yuru',0)*q(t*9+f*6.28); k.cizgi([(a,-60),(a+d,-14)],13,.8,.8,c='#ff9f1c'); F=[(a+d-30,-4),(a+d+40,-6),(a+d+20,-20),(a+d,-16)]; k.dol(F,'#ff9f1c'); k.cizgi(F,10,kapali=True)
    B=[(-150,-110),(-170,-170),(-120,-200),(40,-200),(120,-170),(140,-100),(80,-50),(-80,-50)]; bp=k.dol(B,K[0]); k.kes(bp); k.dol([(0,-220),(180,-220),(180,-30),(-40,-30),(60,-100)],K[1],.7); k.bit(); k.cizgi(B,15,kapali=True)
    T_=[(-150,-130),(-210,-200),(-180,-150)]; k.dol(T_,K[0]); k.cizgi(T_,12,kapali=True)
    kn=P.get('kanat',0); c.save(); c.translate(-30,-130); c.rotate(-35*kn); Wg=[(-80,-10),(0,-40),(70,-10),(40,30),(-50,30)]; k.dol(Wg,K[1]); k.cizgi(Wg,12,kapali=True); c.restore()
    c.translate(80,-250+8*q(t*3)); c.rotate(P.get('egik',0))
    k.dol([(-40,40),(40,40),(50,110),(-40,110)],K[0]); 
    Hd=[(-74,0),(-64,-56),(0,-80),(64,-56),(78,0),(56,58),(0,72),(-56,58)]; hp=k.dol(Hd,K[0]); k.kes(hp); k.dol([(30,-100),(120,-100),(120,100),(20,100),(50,0)],K[1],.55); k.bit(); k.cizgi(Hd,14,kapali=True)
    k.cizgi([(-10,-78),(-20,-110),(4,-118)],10,.6,.3)
    goz(k,-4,-14,30,I,1); I.get('mutlu') or kirpik(k,-4,-14,30)
    a=I.get('agiz',0); Bk=[(40,4),(130,14),(134,30),(44,30)]; k.dol(Bk,'#ffb000'); k.cizgi(Bk,11,kapali=True)
    Bk2=[(44,30),(126,36+50*a),(42,50+30*a)]; a>.05 and k.dol([(44,30),(124,34+44*a),(44,48+28*a)],'#8a1c3a',ham=True); k.dol(Bk2,'#ffa000'); k.cizgi(Bk2,11,kapali=True)
    c.drawCircle(-46,24,12,k.boya('#ff8f8a',.6)); c.restore()
    if yz:
        for i in range(3): k.cizgi([(x+(-180+i*120+20*q(t*3+i))*s,y-46*s),(x+(-120+i*120+20*q(t*3+i))*s,y-58*s),(x+(-60+i*120+20*q(t*3+i))*s,y-46*s)],12,.5,.5,c='#ffffff')
# ---------------- KOYUN / KUZU ----------------
YUN=('#fffaf0','#e9dfcf')
def _yun(k,cx,cy,rx,ry,n=11,ofs=0):
    P_=[]
    for i in range(n*3):
        z=6.283*i/(n*3); b=1+.13*abs(q(z*n/2+ofs)); P_.append((cx+rx*b*math.cos(z),cy+ry*b*math.sin(z)))
    p=k.dol(P_,YUN[0],ham=True); k.kes(p); k.dol([(cx+rx*.2,cy-ry*1.4),(cx+rx*1.5,cy-ry*1.4),(cx+rx*1.5,cy+ry*1.4),(cx-rx*.5,cy+ry*1.4),(cx+rx*.5,cy)],YUN[1],.75)
    for j in range(7): k.cizgi([(cx-rx*.6+j*rx*.2,cy-ry*.3+18*q(j)),(cx-rx*.5+j*rx*.2,cy-ry*.45+18*q(j)),(cx-rx*.4+j*rx*.2,cy-ry*.3+18*q(j))],8,.3,.3,c='#d9ccb8')
    k.bit(); k.cizgi(P_+[P_[0]],15,.9,.9,ham=True)
def koyun(k,x,y,s,P,t=0,kuzu=False):
    P=dict(P,_x=x,_y=y,_s=s); I=P.get('I',{}); _bas(k,P); c=k.c; YZ=('#5b4d55','#43373e') if not kuzu else ('#f2d8c4','#ddb9a0')
    bacak4(k,(-110,-40,60,130) if not kuzu else (-80,-30,40,90),-120,YZ[0],YZ[1],t,P.get('yuru',0),toynak='#2e2428',w=(40,36))
    ry=130 if not kuzu else 100; rx=220 if not kuzu else 160; _yun(k,0,-200 if not kuzu else -170,rx,ry,12,t*0 if True else 0)
    c.translate(rx*.95,-300 if not kuzu else -270); c.rotate(P.get('egik',0)); hs=1. if not kuzu else 1.15; c.scale(hs,hs)
    for a in(-1,1): E=[(a*70,-40),(a*150,-50),(a*170,-20),(a*130,6),(a*80,0)]; k.dol(E,YZ[0]); k.kes(E); k.dol([(a*96,-36),(a*150,-34),(a*140,-10),(a*96,-10)],'#ffb8c8'); k.bit(); k.cizgi(E,13,kapali=True)
    H_=[(-100,-20),(-84,-110),(0,-140),(84,-110),(100,-20),(80,70),(0,100),(-80,70)]; hp=k.dol(H_,YZ[0]); k.kes(hp); k.dol([(50,-160),(160,-160),(160,140),(40,140),(80,0)],YZ[1],.7); k.bit(); k.cizgi(H_,15,kapali=True)
    _yun(k,0,-120,96,52,8)
    if kuzu: daire(k,70,-150,26,'#ff7fb8',9); [k.dol([(70,-150),(70+a*70,-186),(70+a*70,-114)],'#ff7fb8') or k.cizgi([(70,-150),(70+a*70,-186),(70+a*70,-114),(70,-150)],10,.9,.9) for a in(-1,1)]
    for a in(-1,1): goz(k,a*44,-30,36,I,a); I.get('mutlu') or kirpik(k,a*44,-30,36)
    N=[(-22,30),(0,20),(22,30),(10,46),(-10,46)]; k.dol(N,'#2e2428' if not kuzu else '#e07a8a'); k.cizgi(N,9,kapali=True); agizc(k,0,62,I,30)
    [c.drawCircle(a*70,30,16,k.boya('#ff8f8a',.55)) for a in(-1,1)]; c.restore()
kuzu=lambda k,x,y,s,P,t=0: koyun(k,x,y,s,P,t,True)
# ---------------- DOMUZ ----------------
def domuz(k,x,y,s,P,t=0):
    P=dict(P,_x=x,_y=y,_s=s); I=P.get('I',{}); _bas(k,P); c=k.c; K=('#ffb3c6','#f08aa6'); cm=P.get('camur',0)
    w=q(t*5); kv=[(-230+20*math.cos(z*2+w)*z/6,-230-40*math.sin(z*2)*z/6) for z in np.linspace(0,6,14)]; kv=[(-200-20*z,-240+30*math.sin(z*1.4+w)) for z in np.linspace(0,3,12)]
    k.cizgi([(-210,-230),(-260,-280),(-300,-240),(-270,-200),(-250,-250),(-290,-300+10*w)],16,.9,.3); k.cizgi([(-210,-230),(-260,-280),(-300,-240),(-270,-200),(-250,-250),(-290,-300+10*w)],8,.9,.3,c=K[0])
    bacak4(k,(-140,-60),-140,K[1],koyu(K[1],.85),t,P.get('yuru',0),toynak='#a85a6a',w=(58,52))
    G=[(-230,-200),(-200,-340),(-40,-380),(120,-370),(230,-300),(240,-180),(180,-110),(-120,-100),(-220,-130)]; gp=k.dol(G,K[0]); k.kes(gp); k.dol([(-260,-180),(280,-180),(280,-80),(-260,-80)],K[1],.7)
    if cm: r=np.random.default_rng(2); [k.dol([(a+b*math.cos(z),bb+b*.7*math.sin(z)) for z in np.linspace(0,6.28,8)[:-1]],'#9a6a40',cm) for a,bb,b in((-150,-300,60),(40,-200,70),(160,-320,46),(-60,-160,50),(150,-150,44))]
    k.bit(); k.cizgi(G,17,kapali=True)
    bacak4(k,(60,150),-140,K[0],K[1],t+.3,P.get('yuru',0),toynak='#a85a6a',w=(58,52))
    c.translate(250,-330); c.rotate(P.get('egik',0))
    for a in(-1,1): E=[(a*60,-90),(a*110,-190),(a*150,-80)]; k.dol(E,K[0]); k.kes(E); k.dol([(a*86,-110),(a*114,-160),(a*130,-96)],K[1]); k.bit(); k.cizgi(E,14,kapali=True)
    H_=[(-150,-10),(-130,-110),(0,-150),(130,-110),(150,-10),(120,90),(0,120),(-120,90)]; hp=k.dol(H_,K[0]); k.kes(hp); k.dol([(60,-170),(200,-170),(200,160),(40,160),(100,0)],K[1],.7)
    if cm: k.dol([(-140,-120),(-40,-150),(-60,-60),(-150,-40)],'#9a6a40',cm)
    k.bit(); k.cizgi(H_,17,kapali=True)
    for a in(-1,1): goz(k,a*60,-50,44,I,a)
    Sn=[(-70,30),(-60,-6),(0,-14),(60,-6),(70,30),(56,66),(0,74),(-56,66)]; k.dol(Sn,'#ff9ab4'); k.cizgi(Sn,15,kapali=True); [ (c.save(),c.translate(a*24,30),c.scale(.8,1.2),c.drawCircle(0,0,13,k.boya('#b0425e')),c.restore()) for a in(-1,1)]
    agizc(k,0,96,I,40); [c.drawCircle(a*104,40,16,k.boya('#ff6f8f',.6)) for a in(-1,1)]; c.restore()
# ---------------- AT ----------------
def at(k,x,y,s,P,t=0):
    P=dict(P,_x=x,_y=y,_s=s); I=P.get('I',{}); _bas(k,P); c=k.c; K=('#c98350','#a5652f'); Y='#5a3216'; yu=P.get('yuru',0); hz=P.get('hiz',3.)
    w=q(t*4); k.cizgi([(-250,-470),(-320,-400+20*w),(-330+20*w,-280)],60,.9,.5,c=Y); k.cizgi([(-250,-470),(-320,-400+20*w),(-330+20*w,-280)],16,.9,.2,c='#7a4a26')
    bacak4(k,(-200,-110),-380,K[1],koyu(K[1],.85),t,yu,toynak='#3a2a20',w=(74,62),hz=hz)
    G=[(-270,-420),(-230,-540),(-60,-570),(140,-570),(260,-520),(280,-400),(220,-330),(-200,-330),(-270,-360)]; gp=k.dol(G,K[0]); k.kes(gp); k.dol([(-300,-400),(300,-400),(300,-300),(-300,-300)],K[1],.7); k.bit(); k.cizgi(G,17,kapali=True)
    if P.get('eyer',1): E=[(-90,-570),(70,-570),(60,-470),(-80,-470)]; k.dol(E,'#ff4b3e'); k.cizgi(E,13,kapali=True); k.cizgi([(-80,-500),(60,-500)],10,.9,.9,c='#ffe03a')
    bacak4(k,(110,210),-380,K[0],K[1],t+.25,yu,toynak='#3a2a20',w=(74,62),hz=hz)
    Nk=[(160,-520),(230,-700),(300,-760),(360,-700),(300,-500)]; k.dol(Nk,K[0]); k.cizgi(Nk,16,kapali=True)
    for i in range(6): a=200+i*24; k.dol([(a-40,-690+i*34),(a-10,-730+i*34),(a+20,-680+i*34),(a-14,-650+i*34)],Y); 
    c.translate(330,-800); c.rotate(P.get('egik',0))
    for a in(-1,1): E=[(a*40,-110),(a*70,-200),(a*100,-100)]; k.dol(E,K[0]); k.cizgi(E,13,kapali=True)
    H_=[(-110,-40),(-90,-130),(0,-160),(90,-130),(120,-30),(130,110),(80,200),(0,220),(-80,200),(-120,110)]; hp=k.dol(H_,K[0]); k.kes(hp); k.dol([(50,-180),(200,-180),(200,240),(40,240),(90,40)],K[1],.7); k.dol([(-10,-170),(30,-150),(10,-40),(-20,-60)],'#fffaf0'); k.bit(); k.cizgi(H_,17,kapali=True)
    k.dol([(-60,-170),(-20,-210),(30,-200),(60,-160),(10,-130)],Y); k.cizgi([(-40,-170),(0,-200),(40,-180)],10,.3,.3,c='#7a4a26')
    for a in(-1,1): goz(k,a*52,-60,40,I,a); I.get('mutlu') or kirpik(k,a*52,-60,40)
    Mz=[(-96,110),(-80,60),(0,46),(80,60),(96,110),(80,190),(0,214),(-80,190)]; k.dol(Mz,'#e8b98a'); k.cizgi(Mz,15,kapali=True); [ (c.save(),c.translate(a*36,100),c.scale(.8,1.2),c.drawCircle(0,0,12,k.boya('#5a3216')),c.restore()) for a in(-1,1)]
    agizc(k,0,160,I,40); c.restore()
def yumurta(k,x,y,s=1.,ac=0): c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); E=[(0,-60),(40,-30),(46,20),(0,50),(-46,20),(-40,-30)]; k.dol(E,'#fff3dc'); k.cizgi(E,10,kapali=True); k.cizgi([(-20,-30),(-8,-42)],7,.3,.3,c='#ffffff'); c.restore()
def burst(k,c0='#ffd84a',c1='#ffb03a',cx=None,cy=1000,n=28):
    cx=W/2 if cx is None else cx; isin(k,cx,cy,c0,c1,n,'#ffffff',1300)
# ---------------- EK MEKANLAR (her hayvanin kendi kosesi) ----------------
def _gok(k,ust='#74d3ff',alt='#3aaef0',gunes=None):
    R(k,0,0,W,1240,ust); k.nokta((0,0,W,900),30,lambda x,y:max(0,.45*(1-y/900)),alt,.8)
    if gunes: X,Y=gunes; [k.dol([(X+150*math.cos(a-.1),Y+150*math.sin(a-.1)),(X+230*math.cos(a),Y+230*math.sin(a)),(X+150*math.cos(a+.1),Y+150*math.sin(a+.1))],'#fff08a',ham=True) for a in np.arange(0,6.2,.52)]; daire(k,X,Y,120,'#ffe03a',15)
def _tepe(k,P_,c1): k.dol(P_,c1); k.cizgi(P_,15,.8,.8)
def _cim(k,y0,c0='#9edc62',c1='#6cbf44',tohum=1,cicekli=1):
    R(k,0,y0,W,H,c0); k.cizgi([(0,y0),(W,y0)],14,.9,.9,ham=True); k.nokta((0,y0+20,W,H),30,lambda x,y:.34*max(0,(y-y0-60)/600),c1,.9); r=np.random.default_rng(tohum)
    for i in range(36): x,y=float(r.uniform(20,W-20)),float(r.uniform(y0+30,H-20)); [k.cizgi([(x+a*5,y),(x+a*16,y-26)],8,.4,.1,c='#4f9a34') for a in(-1,0,1)]
    for i in range(14*cicekli): cicek(k,float(r.uniform(40,W-40)),float(r.uniform(y0+60,H-30)),('#ff7fb8','#ffffff','#b57bff','#ff8a3c','#ffe03a')[i%5])
def f_mera(k):
    "inegin merasi: genis yesil alan, uzakta ahir cati ucu, yalak, cicekli cimen"
    _gok(k,gunes=(W*.85,260)); bulut(k,W*.2,220,1.1); bulut(k,W*.55,300,.8)
    _tepe(k,[(-60,1240),(-60,860),(600,740),(1300,880),(1800,1240)],'#b5e57a'); _tepe(k,[(1000,1240),(1600,820),(2300,760),(W+60,880),(W+60,1240)],'#a5df6e')
    k.dol([(1720,930),(1720,820),(1830,740),(1940,820),(1940,930)],'#e8433a',ham=True); k.cizgi([(1720,930),(1720,820),(1830,740),(1940,820),(1940,930)],13,.9,.9,ham=True)
    agac(k,W*.10,1230,1.05,'#4fbf58',0,1); agac(k,W*.62,1050,.5,'#7ed957')
    _cim(k,1240,tohum=3); cit(k,-20,W+60,1260,150,'#fffaf0')
    T=[(1850,1520),(1880,1400),(2350,1400),(2380,1520)]; k.dol(T,'#b9773f',ham=True); k.dol([(1880,1400),(2350,1400),(2330,1430),(1900,1430)],'#7fd4ff',ham=True); k.cizgi(T+[T[0]],15,.9,.9,ham=True); [k.cizgi([(x,1520),(x,1580)],18,.9,.9,c='#8f5426') for x in(1900,2330)]
    for i in range(8): x=1960+i*50; k.cizgi([(x,1400),(x+12,1350),(x+24,1400)],9,.5,.5,c='#5fce5a')
    k.c.save(); k.c.translate(W*.43,1010); k.c.scale(.32,.32); kumes(k,0,0); k.c.restore(); balya(k,W*.50,1290,.7); balya(k,W*.54,1290,.7); balya(k,W*.52,1180,.7)
    k.c.save(); k.c.translate(1500,1050); k.c.scale(.28,.28); k.c.restore()
def kumes(k,X,Y):
    "tavuk kumesi: ahsap ev, rampa, yumurta folyeleri"
    Bd=[(X-330,Y),(X-330,Y-420),(X+330,Y-420),(X+330,Y)]; k.dol(Bd,'#ffcf7a',ham=True); k.kes([(p[0],p[1],1) for p in Bd]); [k.cizgi([(x,Y-420),(x,Y)],7,.9,.9,ham=True,c='#e8a94a') for x in range(int(X-300),int(X+330),60)]; k.dol([(X+120,Y-440),(X+340,Y-440),(X+340,Y),(X+120,Y)],'#e8a94a',.6,ham=True); k.bit(); k.cizgi(Bd+[Bd[0]],16,.9,.9,ham=True)
    Rf=[(X-400,Y-400),(X,Y-640),(X+400,Y-400)]; k.dol(Rf,'#3f9fff',ham=True); k.cizgi(Rf+[Rf[0]],18,.9,.9,ham=True); [k.cizgi([(X-400+i*80,Y-400-i*48),(X+400-i*80,Y-400-i*48)],7,.9,.9,ham=True,c='#2a78d0') for i in range(1,5)]
    for i in range(3): x=X-220+i*170; Nb=[(x-70,Y-300),(x+70,Y-300),(x+70,Y-170),(x-70,Y-170)]; k.dol(Nb,'#5a2a1a',ham=True); k.dol([(x-66,Y-200),(x-30,Y-226),(x+30,Y-220),(x+66,Y-200),(x+66,Y-170),(x-66,Y-170)],'#ffd35c',ham=True); k.cizgi(Nb+[Nb[0]],14,.9,.9,ham=True)
    D=[(X-90,Y),(X-90,Y-130),(X+90,Y-130),(X+90,Y)]; k.dol(D,'#5a2a1a',ham=True); k.cizgi(D+[D[0]],14,.9,.9,ham=True)
    Rm=[(X-60,Y),(X+60,Y),(X+260,Y+130),(X+140,Y+130)]; k.dol(Rm,'#c98350',ham=True); k.cizgi(Rm+[Rm[0]],12,.9,.9,ham=True); [k.cizgi([(X-20+i*50+i*28,Y+i*30),(X+90+i*50+i*28,Y+i*30)],7,.9,.9,ham=True) for i in range(1,4)]
def f_kumes(k):
    _gok(k,gunes=(W*.12,240)); bulut(k,W*.42,200,1.2); bulut(k,W*.86,280,1.)
    _tepe(k,[(-60,1240),(-60,900),(500,800),(1100,900),(1500,1240)],'#b5e57a'); _tepe(k,[(1100,1240),(1700,860),(2400,800),(W+60,900),(W+60,1240)],'#9edd68')
    agac(k,W*.94,1220,1.0,'#5fce5a',0,1); kumes(k,W*.60,1250)
    R(k,0,1240,W,H,'#f2c98a'); k.cizgi([(0,1240),(W,1240)],14,.9,.9,ham=True); r=np.random.default_rng(9)
    for i in range(110): x,y=float(r.uniform(0,W)),float(r.uniform(1270,H)); a=float(r.uniform(-.6,.6)); k.cizgi([(x,y),(x+40*math.cos(a),y+40*math.sin(a))],7,.3,.3,c='#ffd35c')
    cit(k,-20,W*.30,1260,130,'#c98350'); balya(k,W*.18,1330,.9); [k.c.drawCircle(float(r.uniform(400,2200)),float(r.uniform(1500,1800)),7,k.boya('#e0a830')) for _ in range(50)]
def f_gol(k):
    "ordek golu: su, sazlar, nilufer, kucuk iskele"
    _gok(k,gunes=(W*.80,230)); bulut(k,W*.25,250,1.2); bulut(k,W*.60,170,.8)
    _tepe(k,[(-60,1240),(-60,880),(700,780),(1400,900),(1900,1240)],'#a5df6e'); _tepe(k,[(1300,1240),(1900,880),(W+60,820),(W+60,1240)],'#b5e57a'); agac(k,W*.07,1200,.95,'#4fbf58'); agac(k,W*.97,1190,.85,'#5fce5a',0,1)
    R(k,0,1240,W,H,'#9edc62'); k.cizgi([(0,1240),(W,1240)],14,.9,.9,ham=True)
    P_=[(60,1400),(400,1300),(1000,1270),(1600,1300),(1880,1460),(1840,1760),(1300,1890),(500,1890),(60,1720)]; k.dol(P_,'#3fb8f0'); k.kes(P_); k.dol([(0,1600),(W,1560),(W,1920),(0,1920)],'#2a9ad8',.7); [k.cizgi([(300+i*230+30*q(i),1360+(i%4)*110),(420+i*230+30*q(i),1360+(i%4)*110)],9,.4,.4,c='#bff0ff') for i in range(10)]; k.bit(); k.cizgi(P_,16,kapali=True)
    for x,y in((480,1500),(900,1760),(1500,1780),(1250,1400)): k.c.save(); k.c.translate(x,y); k.c.scale(1,.5); k.dol([(-60,0),(-40,-50),(40,-50),(60,0),(40,50),(-40,50)],'#5fce5a'); k.cizgi([(-60,0),(-40,-50),(40,-50),(60,0),(40,50),(-40,50),(-60,0)],12,.9,.9); k.c.restore()
    cicek(k,900,1770,'#ff7fb8'); cicek(k,1250,1410,'#ffffff'); [cicek(k,x,y,'#ff8a3c') for x,y in((2100,1800),(2350,1700),(2550,1850),(2000,1300),(2600,1400))]; balya(k,2450,1400,.7)
    for x in list(range(40,360,40))+list(range(1820,1980,40)): h=160+60*q(x); k.cizgi([(x,1420+(x%3)*30),(x+8,1420+(x%3)*30-h)],10,.3,.2,c='#3f9a34'); (x//40)%3==0 and k.dol([(x-6,1420-h),(x+22,1420-h),(x+20,1420-h+70),(x-4,1420-h+70)],'#8a5230')
    D=[(1560,1480),(1960,1480),(1960,1530),(1560,1530)]; [k.cizgi([(x,1530),(x,1640)],22,.9,.9,c='#8f5426') for x in(1600,1760)]; k.dol(D,'#c98350',ham=True); [k.cizgi([(x,1480),(x,1530)],7,.9,.9,ham=True) for x in range(1620,1960,60)]; k.cizgi(D+[D[0]],12,.9,.9,ham=True)
def f_otlak(k):
    "koyun tepesi: dalgali tepeler, tas duvar, uzak koyunlar"
    _gok(k,'#8adcff','#4ab6f2',(W*.5,200)); [bulut(k,x,y,s_) for x,y,s_ in((W*.15,280,1.),(W*.75,220,1.3),(W*.95,380,.7))]
    _tepe(k,[(-60,1240),(-60,760),(500,640),(1100,760),(1500,1240)],'#c6ec8c'); _tepe(k,[(900,1240),(1500,700),(2100,620),(W+60,760),(W+60,1240)],'#b5e57a')
    for x,y in((520,700),(640,690),(1950,690),(2100,676)): _yun(k,x,y,40,24,7); k.c.drawCircle(x+38,y-10,14,k.boya('#5b4d55'))
    _cim(k,1150,'#a8e26e','#76c84c',5); r=np.random.default_rng(5)
    x=0
    while x<W: w=float(r.uniform(90,150)); [ (k.dol([(x,1230-j*60),(x+w,1230-j*60),(x+w-4,1176-j*60),(x+4,1176-j*60)],('#c9c3cf','#b5afbd','#d8d2dc')[(int(x)+j)%3],ham=True),k.cizgi([(x,1230-j*60),(x+w,1230-j*60),(x+w-4,1176-j*60),(x+4,1176-j*60),(x,1230-j*60)],10,.9,.9,ham=True)) for j in range(2)]; x+=w
    agac(k,W*.88,1180,.9,'#4fbf58'); agac(k,W*.05,1170,.8,'#5fce5a',0,1)
    H_=[(1240,1150),(1240,1010),(1330,940),(1420,1010),(1420,1150)]; k.dol(H_,'#fff3d6',ham=True); k.cizgi(H_+[H_[0]],12,.9,.9,ham=True); k.dol([(1220,1015),(1330,920),(1440,1015)],'#ff8a3c',ham=True); k.cizgi([(1220,1015),(1330,920),(1440,1015),(1220,1015)],12,.9,.9,ham=True); R(k,1300,1070,1360,1150,'#8a5230')
    [cicek(k,x,1250,c1) for x,c1 in((300,'#ff7fb8'),(420,'#ffe03a'),(1900,'#b57bff'),(2050,'#ffffff'),(2500,'#ff8a3c'))]
def f_agil(k):
    "domuz agili: ahsap agil, buyuk camur havuzu, yemlik"
    _gok(k,gunes=(W*.15,230)); bulut(k,W*.5,220,1.2); bulut(k,W*.85,300,.9)
    _tepe(k,[(-60,1240),(-60,900),(800,800),(1500,1000),(1800,1240)],'#a5df6e'); _tepe(k,[(1200,1240),(1900,860),(W+60,840),(W+60,1240)],'#9edd68')
    ahir(k,W*.86,1240,480,420)
    R(k,0,1240,W,H,'#d9a868'); k.cizgi([(0,1240),(W,1240)],14,.9,.9,ham=True); r=np.random.default_rng(11); [k.c.drawCircle(float(r.uniform(0,W)),float(r.uniform(1260,H)),float(r.uniform(5,12)),k.boya('#b8854a')) for _ in range(80)]
    k.c.save(); k.c.translate(W*.46,1640); k.c.scale(1,.30); [k.c.drawCircle(0,0,r_,k.boya(c1)) for r_,c1 in((900,k.mur),(880,'#8a5a32'),(700,'#9a6a40'),(420,'#a8784c'))]; k.c.restore()
    [k.c.drawCircle(W*.46+float(r.uniform(-700,700)),1640+float(r.uniform(-200,200)),float(r.uniform(14,30)),k.boya('#7a4a26',.7)) for _ in range(14)]
    cit(k,-20,W*.70,1270,150,'#c98350')
    T=[(2050,1560),(2080,1460),(2480,1460),(2510,1560)]; k.dol(T,'#b9773f',ham=True); k.dol([(2080,1460),(2480,1460),(2460,1490),(2100,1490)],'#ffb03a',ham=True); k.cizgi(T+[T[0]],15,.9,.9,ham=True)
def f_patika(k):
    "atin tepe patikasi: kivrimli yol, uzakta ciftlik, renkli tarlalar"
    _gok(k,'#7fd4ff','#46b2ee',(W*.88,260)); bulut(k,W*.3,200,1.3); bulut(k,W*.62,290,.9)
    for i,(c1,y0) in enumerate((('#ffe08a',820),('#b5e57a',860),('#ffc2d8',900),('#c6ec8c',940))): k.dol([(i*700-200,1240),(i*700-100,y0),(i*700+500,y0-40),(i*700+900,1240)],c1); k.cizgi([(i*700-200,1240),(i*700-100,y0),(i*700+500,y0-40),(i*700+900,1240)],13,.8,.8); [k.cizgi([(i*700-60+j*90,y0+40+j*20),(i*700+400+j*40,y0+20+j*20)],7,.2,.2,c=koyu(c1,.85)) for j in range(4)]
    k.c.save(); k.c.translate(W*.17,1000); k.c.scale(.42,.42); ahir(k,0,0); k.c.restore(); k.c.save(); k.c.translate(W*.235,1000); k.c.scale(.42,.42); silo(k,0,0); k.c.restore()
    _cim(k,1240,tohum=8)
    P_=[(1100,1240),(1500,1240),(1900,1500),(2300,1920),(500,1920),(900,1500)]; k.dol(P_,'#f2c98a'); k.cizgi(P_,14,kapali=True); r=np.random.default_rng(12); [k.c.drawCircle(float(r.uniform(800,2000)),float(r.uniform(1300,1900)),float(r.uniform(5,10)),k.boya('#d9a560')) for _ in range(40)]
    cit(k,-20,W*.35,1260,140,'#fffaf0'); cit(k,W*.66,W+60,1260,140,'#fffaf0'); agac(k,W*.04,1260,1.,'#5fce5a',0,1); agac(k,W*.96,1260,1.05,'#4fbf58')
