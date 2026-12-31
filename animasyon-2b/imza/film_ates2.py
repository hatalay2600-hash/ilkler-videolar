"""Don't Let the Fire Go Out, 1. bolum 2. parca (82-130 sn): ates soner, ilk kivilcim, Barnham. YON=yatay python3 film_ates2.py dene 0.5 1"""
import film_ates1 as F1
from film_ates1 import *
ayar('ates2',['ASLEEP','DEAD','ANGRY','YELLOW','HEAVY','EGGS','AGAIN','JUMPS','ORANGE','GONE','NOTHING','SMOKE','ENGLAND','BARNHAM','CLAY','AXES','STONE','BELONG','CARRIED','THOUSAND','LIGHTER','WET','WINDY','PAIN','LOSE'],dil='en'); A.HT=9
def pirit(k,x,y,s,ac=0):
    "piritin kup kup altin sarisi kristalleri"
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s)
    for a,b,w,r in((-62,34,58,-12),(58,40,54,14),(-10,-40,72,6),(14,54,50,-4)):
        c.save(); c.translate(a,b); c.rotate(r); U,S_,O=[(-w,-w*.5),(0,-w*.95),(w,-w*.5),(0,-w*.05)],[(w,-w*.5),(w,w*.55),(0,w),(0,-w*.05)],[(-w,-w*.5),(0,-w*.05),(0,w),(-w,w*.55)]; k.dol(O,'#e0ac34',ham=True); k.dol(S_,'#a87420',ham=True); k.dol(U,'#ffe58a',ham=True); [k.cizgi(P+[P[0]],11,.9,.9,ham=True) for P in(O,S_,U)]; [k.cizgi([(-w*.8,w*z),(-w*.2,w*(z+.26))],5,.3,.3,c='#fff2b8') for z in(-.1,.15)]; c.restore()
    c.restore()
def parilti(k,x,y,r,t): [k.cizgi([(x+r*math.cos(a),y+r*math.sin(a)),(x+(r+46+16*q(t*9+a))*math.cos(a),y+(r+46+16*q(t*9+a))*math.sin(a))],15,.7,.2,c='#fff6c0') for a in np.arange(0,6.28,.7)]
def kivilcim(k,x,y,s,t=0):
    n=8; [k.dol([(x+(s*(1. if i%2 else .42)+d)*math.cos(math.pi*i/n+t*3),y+(s*(1. if i%2 else .42)+d)*math.sin(math.pi*i/n+t*3)) for i in range(2*n)],c_,ham=True) for d,c_ in((9,k.mur),(0,'#ff8a2a'))]; k.c.drawCircle(x,y,s*.36,k.boya('#fff3a0'))
def ot(k,x,y,s,yanik=0.):
    r=np.random.default_rng(9); P=[(x-190*s,y),(x-150*s,y-70*s),(x,y-96*s),(x+150*s,y-70*s),(x+190*s,y),(x,y+26*s)]; k.dol(P,'#d8b45a'); k.kes(P); [k.cizgi([(x+a*190*s,y+20*s),(x+a*150*s+b*50*s,y-100*s)],7*s**.5,.3,.3,c='#a8802e') for a,b in zip(r.uniform(-1,1,40),r.uniform(-1,1,40))]; k.bit(); k.cizgi(P,13,kapali=True); [k.cizgi([(x+a*150*s,y-56*s),(x+a*210*s,y-(110+40*b)*s)],10,.8,.1,c='#8f6a20') for a,b in zip(np.linspace(-1,1,13),r.uniform(-.6,1,13))]
    yanik>0 and [k.dol([(x+(a+w_*(1 if i%2 else .6)*math.cos(math.pi*i/7))*s,y+(-66+w_*.55*(1 if i%2 else .6)*math.sin(math.pi*i/7))*s) for i in range(14)],c_,ham=True) for a,w_,c_ in((0,96*yanik,'#c23a1a'),(0,66*yanik,'#ff8a2a'),(0,34*yanik,'#fff3a0'))]
def cal(k,ad,x,y,s,h,yon=1,I=None,pr=1,**p):
    "oturup tas calan adam; h: 0 degdi, 1 kalkti"
    golge(k,x+40*yon,y+8,210*s); insan(k,ad,x,y,s,otur(yon=yon,yaw=.4,egim=10,bas=8,I=I or dict(kizgin=.9,gul=-.6,goz=-.3,bakis=(.6,.9)),sol=(178,262),sag=(232+30*h,196-96*h),**p),{0:lambda k,u:(pirit(k,float(u[0][0])+22,float(u[0][1])+2,.42) if pr else tas(k,float(u[0][0])+20,float(u[0][1]),44)),1:lambda k,u:tas(k,float(u[0][0])-8,float(u[0][1])+34,46,'#8f8a9a','#5c566c',sd=7)})
def f_tepe(k,g0='#b9c4d8',g1='#8797bb',dag='#7484a8',dag2='#56658c',yer='#a29aa8',yer2='#6a6480',gun=None):
    "kayalik tepe; renkler gunun saatine gore"
    R(k,0,0,W,H,g0); k.nokta((0,190,W,900),25,lambda x,y:max(0,.42*(1-(y-190)/700)),g1,.9); gun and (k.c.drawCircle(gun[0],gun[1],gun[2],k.boya(gun[3])))
    for x,y,w in((420,420,300),(1500,360,380),(2300,480,320)): k.c.drawRoundRect(skia.Rect(x-w,y-36,x+w,y+36),36,36,k.boya('#ffffff',.55)); k.c.drawRoundRect(skia.Rect(x-w*.5,y-80,x+w*.6,y+20),50,50,k.boya('#ffffff',.55))
    for P,a,b in(([(-40,980),(260,760),(520,880),(820,640),(1180,900),(1540,740),(1900,900),(2280,680),(W+40,880)],dag,dag2),([(-40,1130),(420,1010),(1000,1110),(1600,1000),(2200,1100),(W+40,1020)],yer2,koyu(yer2,.8))): Q=P+[(W+40,1300),(-40,1300)]; k.dol(Q,a,ham=True); [k.dol([P[i],((P[i][0]+P[i+1][0])/2+20,(P[i][1]+P[i+1][1])/2+100),P[i+1]],b,ham=True) for i in range(1,len(P)-1) if P[i][1]<P[i+1][1]]; k.cizgi(P,13,.7,.7,ham=True)
    R(k,0,1230,W,H,yer); k.cizgi(egri([(0,1236),(800,1222),(1800,1242),(W,1226)]),14,.8,.8,ham=True); k.nokta((0,1380,W,H),24,lambda x,y:.42*max(0,(y-1420)/280),yer2,.95); r=np.random.default_rng(21)
    [tas(k,x,y,w,yer,yer2,sd=i) for i,(x,y,w) in enumerate(((300,1230,120),(470,1300,60),(2250,1220,150),(2470,1290,90),(2030,1290,50),(900,1240,40)))]; [tas(k,r.uniform(0,W),r.uniform(1480,1680),r.uniform(12,34),yer,yer2,sd=i) for i in range(20)]; [k.cizgi([(x+a*16,y),(x+a*44,y-70-10*abs(a))],9,.9,.1,c=koyu(yer2,.75)) for x,y in((640,1290),(1980,1320),(2560,1360),(130,1360)) for a in(-1.4,-.5,.4,1.3)]
# --- sahneler
def u1(k,t,L): # nobetci uyuyakalir
    g=1-.75*S(.6,2.4,t); kam(k,1.03+.05*t/L,1450,900); fon(k,'maga',f_mag,1,900,1250); g<.99 and R(k,0,0,W,1900,'#1a1a44') if 0 else k.c.drawRect(skia.Rect(-400,-400,W+400,2300),k.boya('#1a1a44',.62*(1-g))); u=S(.5,1.7,t); n=6*q(t*4)*(1-u); insan(k,'tasiyan',1500,2230,1.75,dict(yaw=.35,egim=4+7*u,bas=2+26*u+n,I=dict(goz=-.45-.4*u,kir=u>.72,gul=-.2,agiz=.08+.5*(u>.8)*abs(q(t*2.6)),bakis=(.5,.7)),sol=(-140,378),sag=(120+0*u,200+150*u)),{1:lambda k,uu:dal(k,float(uu[0][0])-20,float(uu[0][1])-190,float(uu[0][0])+60,float(uu[0][1])+150,22)} if t<1.55 else None)
    if t>=1.55: z=t-1.55; k.c.save(); k.c.translate(1790+60*z,1180+1500*z*z); k.c.rotate(260*z); dal(k,0,-240,40,240,38); k.c.restore()
    u>.8 and zz(k,1790,620,t,100)
def u2(k,t,L): # ates oldu: hepsi basinda
    kam(k,1.10+.06*t/L,1480,1050); fon(k,'magb',f_mag,0,1500,1250); [(golge(k,x,1372,140),insan(k,ad,x,1368,s,dict(yon=yn,yaw=.35,egim=5,bas=12,I=dict(gul=-1,goz=-.2,kas=.9,bakis=(.5,1)),sol=(-130,380),sag=(130,380) if ad!='yagmur' else (60,60)))) for ad,x,s,yn in(('atesdede',980,.92,1),('yagmur',1960,.92,-1),('cirak',2270,1.08,-1))]; ocak(k,1490,1345,1.7,t,0); duman(k,1490,1270,t,1.4,6)
def u3(k,t,L): # kimse konusmuyor
    kam(k,1.06+.03*t/L,1450,980); fon(k,'tepe1',f_tepe,'#c8d0e0','#93a2c4'); golge(k,900,1398,220); insan(k,'tasiyan',880,1392,1.05,otur(yaw=.4,egim=16,bas=16,I=dict(gul=-1,goz=-.45,kas=1,bakis=(.9*(1 if q(t*4)>0 else .2),.4),kir=kirp(t,.9)),sol=(90,240),sag=(135,250)))
    for i,(ad,x,s) in enumerate((('siyahsac',1640,.92),('atesdede',1960,.94),('yagmur',2260,.92))): golge(k,x,1390,140); insan(k,ad,x,1386,s,dict(yaw=.6,bas=-7+2*q(t*2+i),I=dict(gul=-.8,goz=-.75,kizgin=.5,bakis=(.9,-.3)),sol=(60,150),sag=(-50,170)))
    golge(k,1360,1396,110); insan(k,'cirak',1370,1392,1.05,dict(yaw=.6*(1-2*S(.7,.9,t)),bas=-4,I=dict(gul=-.5,goz=-.4,kas=.3,bakis=(.8 if t<.8 else -.8,.2)),sol=(-120,380),sag=(120,380))); t>.4 and [k.yaz('.',1090+60*i,560,150,'#ffffff',30) for i in range(1+int(min(2,(t-.4)*4)))]
def u4(k,t,L): # kizgin kizgin tas vurur
    kam(k,1.10+.10*t/L,1450,1080); fon(k,'tepe2',f_tepe,'#dfe6ee','#9fb4cc','#8a9ab4','#6a7a98','#b5a896','#7d7264'); h=abs(q(t*5.2)) if t>1.0 else 1; cal(k,'tasiyan',1430,1395,1.22,h,pr=0); [tas(k,x,1385,w,sd=i) for i,(x,w) in enumerate(((1010,54),(1090,38),(1900,60),(1985,36)))]
    if t>1.: j=int((t-1.)*5.2/math.pi+.0); z=((t-1.)*5.2/math.pi)%1; efekt(k,('TOK!','TAK!','TOK!')[j%3],(2050,980,2080)[j%3],(620,520,560)[j%3],170,('#ffe03a','#ffffff','#ff9a3a')[j%3],z*.6,(8,-9,5)[j%3])
def u5(k,t,L): # sari ve agir
    kam(k,1+.05*t/L,1450,950); isin(k,1480,820,'#6a4a9a','#7c5cb0',30,'#d0b0f5',1050); d=70*S(.9,1.25,t)+8*q(t*24)*S(1.2,1.3,t); parilti(k,1480,700+d,330,t); bel(k,1480,1130+d,180,(1760,1900),5.0,'tasiyan','acik',-1); pirit(k,1480,790+d,2.1,3*q(t*2))
def u6(k,t,L): # curuk yumurta kokusu
    kam(k,1+.05*t/L,1450,950); isin(k,1450,800,'#8aa83a','#9cba4a',28,'#e0f08a',1050); u=S(.5,.9,t); insan(k,'tasiyan',1300,2230,1.8,dict(yaw=.3,bas=6-16*u,egim=-5*u,I=dict(goz=-.5-.2*u,kizgin=.6*u,kas=.4,gul=-1*u,agiz=.05+.25*u,bakis=(.9,.6)),sol=(-140,378),sag=(205-0*u,40+90*u)),{1:lambda k,uu:pirit(k,float(uu[0][0])+10,float(uu[0][1])-76,.72)})
    for i in range(3): X=1700+i*85; P=[(X+34*q(z*.03+t*6+i),900-z) for z in range(0,330,24)]; P=P[::3]; k.cizgi(P,34,.8,.5); k.cizgi(P,17,.8,.5,c='#d4f04a')
    z=yay(t,1.05); z>.03 and (daire(k,2080,900,24*z,'#ffffff',9),daire(k,2140,800,40*z,'#ffffff',10),k.c.save(),k.c.translate(2230,540),k.c.scale(z,z),k.c.drawOval(skia.Rect(-300,-210,300,210),k.boya(k.mur)),k.c.drawOval(skia.Rect(-284,-194,284,194),k.boya('#ffffff')),yumurta(k,0,10),k.c.restore())
def yumurta(k,x,y):
    P=[(x,y-130),(x+78,y-70),(x+112,y+30),(x+70,y+120),(x,y+142),(x-70,y+120),(x-112,y+30),(x-78,y-70)]; k.dol(P,'#e6ecb0'); k.kes(P); k.dol([(x+20,y-160),(x+160,y-160),(x+160,y+170),(x-20,y+170),(x+56,y+40)],'#b4c06a'); [k.c.drawCircle(x+a,y+b,9,k.boya('#8a9a3a')) for a,b in((-50,40),(-20,86),(30,70),(-60,-10))]; k.bit(); k.cizgi(P,14,kapali=True); k.cizgi([(x-60,y-84),(x-24,y-36),(x+4,y-78),(x+34,y-30),(x+70,y-74)],11,.6,.6,ham=True); [k.cizgi([(x+a,y-20),(x+a+22,y-60),(x+a,y-100),(x+a+18,y-140)],14,.3,.2,c='#7a9a2a') for a in(-190,170)]

def eller(k,h,py=0): # yakin plan: sol elde pirit, sag elde cakmaktasi
    bel(k,1130,1130,-100,(420,1760),3.7,'tasiyan','yumruk',1); pirit(k,1330,1000+py,1.55,-8); x,y=1660+230*h,760-250*h; tas(k,x-70,y+110,150,'#8f8a9a','#5c566c',sd=7); bel(k,x+70,y+10,60,(2720,-40),3.5,'tasiyan','yumruk',1)
def u7(k,t,L): # bir daha vurur
    kam(k,1+.04*t/L,1450,950); isin(k,1500,900,'#2f3f7a','#3d4f90',30,'#90a0e0',1050); h=S(0,.35,t)*(1-S(.62,.78,t)); eller(k,h); t>.76 and efekt(k,'CLACK!',2120,430,190,'#ffe03a',t-.76,7)
def u8(k,t,L): # icinden bir sey firlar
    kam(k,1.03+.03*t/L,1450,950); isin(k,1500,900,'#2f3f7a','#3d4f90',30,'#90a0e0',1050); h=.55*S(.0,.4,t); eller(k,h); u=min(1,t/1.25)
    for j in range(16): v=u-.022*j; v>0 and (k.c.drawCircle(1500-640*v,880-1000*v+560*v*v,(16-j)*2.1,k.boya('#ff8a2a' if j%2 else '#ffd54a',.8*(1-j/16))))
    X,Y=1500-640*u,880-1000*u+560*u*u; kivilcim(k,X,Y,74,t); [k.cizgi([(1500+70*math.cos(a),890+70*math.sin(a)),(1500+(100+190*min(1,t*4))*math.cos(a),890+(100+190*min(1,t*4))*math.sin(a))],16*max(0,1-t*1.6),.7,.1,c='#ffe27a') for a in np.arange(-2.7,.2,.45) if t<.6]
def u9(k,t,L): # kucuk, turuncu, yok
    kam(k,1,1450,950); isin(k,1700,700,'#1f2b5c','#28366e',30,'#5a6ab0',1050); u=min(1,t/1.45); X,Y=1250+980*u,520+230*q(u*3.1)*-1+560*u*u; yan=t<1.5; insan(k,'tasiyan',1240,2250,1.8,dict(yaw=.2+.3*u,bas=-8+18*u,I=dict(goz=.5,kas=1,agiz=.3+.2*(t>1.5),gul=.2-.8*(t>1.5),bakis=(.5+.5*u,-.8+1.7*u),kir=kirp(t,1.62)),sol=(-140,378),sag=(140,378)))
    if yan: [k.c.drawCircle(1250+980*v,520-230*q(v*3.1)+560*v*v,(12-j)*2.4,k.boya('#ff8a2a',.6*(1-j/12))) for j in range(12) for v in(u-.02*j,) if v>0]; kivilcim(k,X,Y,64*(1-.45*u),t)
    else: z=t-1.5; [k.c.drawCircle(2230+a*90*min(1,z*3),850-50*z-b*20,(64-16*i)*max(.35,1-z*.7),k.boya('#aeb6cc',.8)) for i,(a,b) in enumerate(((-1,0),(0,1.6),(1,.4)))]; efekt(k,'PFFT',2230,640,130,'#cfd8f0',z,6)
def u10(k,t,L): # kuru ot uzerinde
    kam(k,1.10+.08*t/L,1500,1080); fon(k,'tepe3',f_tepe,'#f6d9a0','#e0a860','#c08a62','#9a6848','#d0a878','#94704c',(2140,420,90,'#fff4c8')); h=abs(q(t*5)); ot(k,1700,1400,1.1); cal(k,'tasiyan',1360,1395,1.2,h,I=dict(kizgin=.4,goz=-.2,gul=-.1,agiz=.12,bakis=(.8,.9))); golge(k,2230,1395,120); insan(k,'cirak',2230,1390,1.08,dict(yon=-1,yaw=.5,egim=8,bas=10,I=dict(goz=.3,kas=.8,agiz=.15,bakis=(.8,.8),kir=kirp(t,1.2)),sol=(-120,380),sag=(120,380)))
    z=(t*5/math.pi)%1; z<.35 and [kivilcim(k,1590+a*200*z,1190+190*z-b*60*z,20*(1-z*2),t) for a,b in((.4,1),(1,.4),(-.3,1.3))]
PN=[('SABAH','#f7d9b0','#e8b078','#c98a68'),('OGLE','#8fd0ea','#5fb0d4','#7a9a86'),('AKSAM','#f08a5a','#c9566a','#8a4a72'),('GECE','#1d2f5c','#101c40','#2c3f70')]
def u11(k,t,L): # dort kare: hep bastan
    R(k,0,0,W,H,'#f3e3c0'); k.nokta((0,190,W,1700),26,lambda x,y:.22,'#d9b878',.8); T=[0,bs('Again.',0)-bs('Nothing.',0),bs('Nothing.',1)-bs('Nothing.',0),bs('Again.',1)-bs('Nothing.',0)]; xs=[(470,980),(1005,1515),(1540,2050),(2075,2585)]
    for i,((a,b),(nm,c0,c1,c2)) in enumerate(zip(xs,PN)):
        z=t-T[i]
        if z<=0: continue
        g=min(1,z*5); dy=(1-g)*300; k.c.save(); k.c.clipRect(skia.Rect(a,230+dy,b,1430+dy)); k.c.translate(0,dy); R(k,a,230,b,1430,c0); k.nokta((a,230,b,900),22,lambda x,y:max(0,.42*(1-(y-230)/600)),c1,.9); m=(a+b)/2; i<3 and k.c.drawCircle(a+120+110*i,430-30*(i==1)+90*(i==2),58,k.boya('#fff3c0')); i==3 and (k.c.drawCircle(b-130,400,52,k.boya('#fff6d8')),k.c.drawCircle(b-108,386,46,k.boya(c0)),[k.c.drawCircle(a+60+97*j%430,300+61*j%260,4,k.boya('#ffffff')) for j in range(9)])
        P=[(a-20,1050),(a+130,900),(a+290,1010),(a+420,880),(b+20,1000)]; k.dol(P+[(b+20,1300),(a-20,1300)],c2,ham=True); k.cizgi(P,11,.6,.6,ham=True); R(k,a,1200,b,1430,koyu(c2,.72)); k.cizgi([(a,1200),(b,1200)],11,.9,.9,ham=True)
        h=abs(q(z*6.5+i)) if z<.95 or i==3 else 1; yor=i/3; ot(k,m+130,1385,.62); cal(k,'tasiyan',m-70,1370,.80,h,I=dict(kizgin=.9-.5*yor,goz=-.2-.4*yor,gul=-.5-.4*yor,agiz=.1+.2*yor,bakis=(.8,.9),ter=z if i else None)); z>.12 and i in(0,2) and efekt(k,'NOTHING',m,640,82,'#ffffff',z-.12,-6); i in(1,3) and efekt(k,'AGAIN',m,640,92,'#ffe03a',z,5); k.c.restore(); k.cizgi([(a,230+dy),(b,230+dy),(b,1430+dy),(a,1430+dy),(a,230+dy)],20,.9,.9,ham=True)
def u12(k,t,L): # duman
    kam(k,1+.08*t/L,1450,950); isin(k,1500,1000,'#3a2350','#4a2f64',30,'#e0803a',1000); ot(k,1500,1330,2.6,.5+.5*min(1,t*1.6)); alev(k,1500,1170,.9*S(.35,.7,t)+.01,t); duman(k,1500,1080,t+1,1.7,7); insan(k,'tasiyan',760,2050,1.7,dict(yaw=.5,egim=16,bas=6,I=dict(goz=.5,kas=1,agiz=.4,gul=.6,bakis=(.9,.6)),sol=(-120,378),sag=(130,378)))
def f_avr(k):
    from topo import kara
    R(k,0,0,W,H,'#4f86a8'); k.nokta((0,190,W,1700),28,lambda x,y:.20+.14*q(x*.005)*q(y*.004),'#386a8c',.7); r=np.random.default_rng(3); [k.cizgi([(x,y),(x+30,y-12),(x+60,y)],6,.3,.3,c='#9cc4da') for x,y in zip(r.uniform(0,W,60),r.uniform(200,1680,60))]
    P=lambda lo,la:(1450+(lo-0.74)*58,900-(math.log(math.tan(math.pi/4+math.radians(la)/2))-math.log(math.tan(math.pi/4+math.radians(52.36)/2)))*58*57.3); sn=[]
    for ad,hal in kara():
        for h_ in hal:
            Q=[P(lo,max(-60,min(80,la))) for lo,la in h_]
            if max(x for x,_ in Q)<-200 or min(x for x,_ in Q)>W+200 or max(y for _,y in Q)<0 or min(y for _,y in Q)>1900: continue
            sn.append((ad,Q))
    for uk in(0,1):
        for ad,Q in sn:
            if (ad=='United Kingdom')!=bool(uk): continue
            k.dol(Q,'#c9d98a' if uk else '#a9a68a',ham=True); k.cizgi(Q+[Q[0]],14 if uk else 7,.9,.9,ham=True,c=None if uk else '#5f5c48')
def u13(k,t,L): # Barnham, Ingiltere
    u=S(.05,.75,t/L); z=1+1.5*u; kam(k,z,1450,900,-40*u,30*u); fon(k,'avr',f_avr); g=yay(t,bs('Barnham,')-bs('In England,')-.15); [k.yaz('ENGLAND',1290,940,64,'#33401a',0)] if u>.5 and 0 else None
    k.c.save(); k.c.translate(1450,900); s_=1/z*min(1,1.2*t+.3); k.c.scale(s_,s_); y=-14*abs(q(t*4)); P=[(0,y),(-70,y-120),(-70,y-190),(0,y-250),(70,y-190),(70,y-120)]; k.dol(P,'#e0453a'); k.cizgi(P,16,kapali=True); daire(k,0,y-166,34,'#ffffff',9); k.c.restore(); g>.03 and etiket(k,1450+500/z,900-520/z,'BARNHAM','SUFFOLK, ENGLAND',112/z,g,-3)
def f_kazi(k):
    R(k,0,0,W,H,'#9fd4e8'); k.nokta((0,190,W,700),25,lambda x,y:max(0,.36*(1-(y-190)/500)),'#5fa8c8',.9)
    for x,s in((120,1.5),(420,1.2),(700,1.35),(1000,1.1),(1300,1.3),(1620,1.15),(1930,1.4),(2230,1.2),(2540,1.5)): Y=800; k.cizgi([(x,Y+60),(x+6,Y-160*s)],52,.8,.6); k.cizgi([(x,Y+60),(x+6,Y-160*s)],32,.8,.6,c='#7a5238'); [k.c.drawCircle(x+a*s,Y-(190+b)*s,(92-abs(a)*.3)*s+(12 if j==0 else 0),k.boya(k.mur if j==0 else '#4f9a4a')) for j in(0,1) for a,b in((-80,0),(80,10),(0,70),(0,-10))]; [k.c.drawCircle(x+a*s-18,Y-(204+b)*s,40*s,k.boya('#76bd62')) for a,b in((-70,10),(0,80))]
    R(k,0,850,W,H,'#b98a4c'); k.cizgi([(0,850),(W,850)],13,.8,.8,ham=True); A_,B_,C_=[(260,1010),(2500,1010),(W+60,1250),(100,1250)],None,None; k.dol([(0,930),(W,930),(W,H),(0,H)],'#cf9f5e',ham=True); k.dol([(420,1020),(2360,1020),(2560,1500),(240,1500)],'#8a5f34',ham=True); k.dol([(420,1020),(2360,1020),(2380,1080),(400,1080)],'#5f3f24',ham=True); k.dol([(420,1020),(400,1080),(200,1560),(240,1500)],'#5f3f24',ham=True); k.cizgi([(420,1020),(2360,1020),(2560,1500),(240,1500),(420,1020)],14,.9,.9,ham=True); k.nokta((300,1090,2500,1490),24,lambda x,y:.12+.22*max(0,(y-1100)/400),'#5f3f24',.8)
    for x in(420,1060,1720,2360): k.cizgi([(x,1030),(x,930)],16,.9,.9); k.cizgi([(x,1024),(x,936)],8,.9,.9,c='#f0d9b0')
    k.cizgi([(420,950),(2360,950)],7,.9,.9,ham=True,c='#fffdf5'); R(k,0,1500,W,H,'#cf9f5e'); k.cizgi([(0,1504),(W,1498)],13,.8,.8,ham=True); r=np.random.default_rng(3); [tas(k,r.uniform(350,2450),r.uniform(1130,1460),r.uniform(10,22),'#b98f62','#7a5534',sd=i) for i in range(18)]
def u14(k,t,L): # kazi alani
    kam(k,1.08,1500,950); fon(k,'kazi',f_kazi); h=q(t*8); golge(k,1000,1392,200); insan(k,'kazici',980,1385,1.02,otur(yaw=.5,egim=22,bas=8,I=dict(goz=-.3,gul=.3,bakis=(.8,1)),sol=(90,270),sag=(230+34*h,284)),{1:lambda k,u:(k.cizgi([(float(u[0][0])-20,float(u[0][1])-50),(float(u[0][0])+30,float(u[0][1])+56)],30,.9,.9),k.cizgi([(float(u[0][0])-18,float(u[0][1])-46),(float(u[0][0])+26,float(u[0][1])+46)],15,.9,.9,c='#d99a3a'),k.dol([(float(u[0][0])+8,float(u[0][1])+56),(float(u[0][0])+52,float(u[0][1])+44),(float(u[0][0])+74,float(u[0][1])+100),(float(u[0][0])+20,float(u[0][1])+110)],'#3a2c24',ham=True))})
    golge(k,1900,1385,150); u=S(.35,.7,t); insan(k,'vet',1900,1380,.98,dict(yon=-1,yaw=.4,egim=3,I=dict(goz=.4*u,kas=.9*u,gul=.7*u,agiz=.35*u,bakis=(.8,.2)),sol=(-130,378),sag=(215,150-90*u)),{1:lambda k,uu:balta(k,float(uu[0][0]),float(uu[0][1])-78,.6,0,1.)}); [balta(k,x,1420,.42,80,1.) for x in(1420,2240)]; u>.5 and parilti(k,1690,810,95,t)
def u15(k,t,L): # yanmis kil, catlak baltalar
    kam(k,1+.04*t/L,1450,950); isin(k,1450,900,'#3a7a8a','#48909f',28,'#a0e0e8',1050); P=[(560,1240),(2440,1240),(2520,1330),(480,1330)]; k.dol(P,'#b98a52',ham=True); k.cizgi(P+[P[0]],16,.9,.9,ham=True); a=yay(t,.02); T2=bs('cracked')-bs('burnt'); b=yay(t,T2); c=k.c
    if a>.02: c.save(); c.translate(980,1050); c.scale(a,a); Q=[(-230,150),(-260,20),(-180,-110),(-20,-160),(170,-120),(250,10),(220,150)]; k.dol(Q,'#d0562e'); k.kes(Q); k.dol([(20,-200),(300,-200),(300,200),(-60,200),(60,20)],'#8f3420'); k.nokta((-260,-160,260,160),20,lambda x,y:.30,'#5a1f18',.8); k.bit(); k.cizgi(Q,17,kapali=True); [k.cizgi(p,10,.7,.2) for p in([(-60,-150),(-30,-60),(-90,20),(-50,140)],[(120,-120),(90,-20),(150,60)],[(-200,-20),(-120,10)])]; c.restore(); etiket(k,980,700,'BURNT CLAY',None,92,a,-4)
    if b>.02:
        for i,x in enumerate((1700,2080)): c.save(); c.translate(x,1056); c.scale(b,b); balta(k,0,0,1.45,-8+16*i,1.); k.cizgi([(-10,-170),(20,-70),(-30,10),(26,90),(0,180)],17,.6,.3); k.cizgi([(20,-70),(80,-40)],11,.7,.1); c.restore()
        etiket(k,1890,640,'CRACKED AXES',None,92,b,3)
def u16(k,t,L): # iki minik sari tas
    kam(k,1+.05*t/L,1450,950); isin(k,1500,880,'#c9562e','#dc6a3c',30,'#ffd08a',1050); u=yay(t,.15); bel(k,1480,1330,180,(1700,1950),5.6,'bugun','acik',-1); [ (pirit(k,x,y,.62*max(.05,yay(t,.15+.3*i)),10-20*i),parilti(k,x,y,105,t+i)) for i,(x,y) in enumerate(((1370,1010),(1600,990)))]
    X=1500+260*(1-S(.7,1.4,t)); Y=960-160*(1-S(.7,1.4,t)); p=k.boya('#e8f6ff',.22); k.c.drawCircle(X,Y,360,p); p=k.boya(k.mur); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(64); k.c.drawCircle(X,Y,380,p); p=k.boya('#c9d2e0'); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(36); k.c.drawCircle(X,Y,380,p); k.cizgi([(X+280,Y+280),(X+560,Y+560)],110,.9,.9); k.cizgi([(X+284,Y+284),(X+550,Y+550)],78,.9,.9,c='#7a4a2a'); k.cizgi([(X-260,Y-130),(X-190,Y-230),(X-90,Y-290)],26,.3,.3,c='#ffffff')
def u17(k,t,L): # buraya ait degil
    kam(k,1+.05*t/L,1450,950); R(k,0,0,W,H,'#7d8a96'); r=np.random.default_rng(14); k.nokta((0,190,W,1700),25,lambda x,y:.30,'#56626e',.9); [tas(k,x+r.uniform(-20,20),y+r.uniform(-20,20),r.uniform(92,128),['#c8ced6','#b4bcc6','#d6dade'][int(r.integers(3))],'#828c98',sd=int(x+y)) for y in range(280,1720,215) for x in range(60+(y//215%2)*110,2700,225)]
    pirit(k,1500,860,1.25,4*q(t*5)); parilti(k,1500,860,225,t); z=yay(t,.5); z>.03 and etiket(k,1500,1210,'NOT FROM HERE',None,118,z,-4)
def u18(k,t,L): # biri tasiyip getirdi
    kam(k,1.10,1450,980); fon(k,'tepe4',f_tepe,'#bfe3d0','#7fbf9f','#6aa880','#4a8a64','#a9b878','#6f8a4c',(700,440,80,'#fff8d0')); X=1000+430*t; w=yuru(t,150,1.35); golge(k,X,1400,150); insan(k,'tasiyan',X,1394,1.12,dict(**{a:w[a] for a in('aysol','aysag','kalca')},yaw=.55,egim=6,I=dict(gul=.5,goz=-.2,bakis=(.9,.1),kir=kirp(t,.7)),sol=(-105+75*q(t*8.4),372),sag=(238,70+8*q(t*8))),{1:lambda k,u:pirit(k,float(u[0][0])+4,float(u[0][1])-62,.55)}); X2=X-420; w=yuru(t+.3,120,1.5); golge(k,X2,1396,110); insan(k,'cirak',X2,1390,1.08,dict(**{a:w[a] for a in('aysol','aysag','kalca')},yaw=.55,egim=6,I=dict(gul=.7,agiz=.2,goz=.1,bakis=(.9,-.2)),sol=(-100-70*q(t*9.4),372),sag=(110+70*q(t*9.4),368)))
def f_golet(k): # 400 bin yil once: agaclikta golet kiyisi
    R(k,0,0,W,H,'#f4c98a'); k.nokta((0,190,W,800),25,lambda x,y:max(0,.40*(1-(y-190)/600)),'#d98a5a',.9); k.c.drawCircle(1500,560,150,k.boya('#fff2c0'))
    for sat,(Y,s0,c0,c1) in enumerate(((900,1.0,'#a8a868','#c4c080'),(1060,1.35,'#5f8a52','#82ad66'))):
        for i in range(12): x=-60+i*250+90*sat; (900<x<2100 and sat) or (k.cizgi([(x,Y+60),(x+8,Y-170*s0)],46*s0,.8,.6),k.cizgi([(x,Y+60),(x+8,Y-170*s0)],28*s0,.8,.6,c='#6f4a34'),[k.c.drawCircle(x+a*s0,Y-(200+b)*s0,84*s0+(12 if j==0 else 0),k.boya(k.mur if j==0 else c0)) for j in(0,1) for a,b in((-70,0),(70,8),(0,70))],k.c.drawCircle(x-24,Y-260*s0,38*s0,k.boya(c1)))
    R(k,0,1080,W,H,'#9ab05e'); k.cizgi(egri([(0,1086),(900,1074),(1800,1090),(W,1078)]),13,.8,.8,ham=True); P=[(1000,1140),(1500,1108),(2150,1130),(2420,1190),(2050,1250),(1400,1256),(960,1210)]; k.dol(P,'#7fb8d0'); k.cizgi(P,14,kapali=True); [k.cizgi([(x,y),(x+150,y-4)],11,.1,.1,c='#fff2d0') for x,y in((1300,1150),(1750,1180),(1450,1215),(2050,1160))]; [k.cizgi([(x+a*10,1150),(x+a*26,1010-12*abs(a))],10,.9,.2,c='#4a6e30') for x in(980,1060,2380,2450) for a in(-1.5,-.5,.5,1.5)]
    k.nokta((0,1380,W,H),24,lambda x,y:.42*max(0,(y-1420)/280),'#5f7a38',.95); r=np.random.default_rng(6); [tas(k,r.uniform(0,W),r.uniform(1480,1670),r.uniform(12,32),'#c4bca0','#8a8468',sd=i) for i in range(18)]
def u19(k,t,L): # 400 bin yil
    kam(k,1.03+.05*t/L,1500,1000); fon(k,'golet',f_golet); golge(k,1080,1395,200); insan(k,'yagmur',1080,1388,.92,otur(yaw=.5,I=dict(gul=.6,goz=-.2,bakis=(.8,.3)),sol=(110,215),sag=(210,210),etekb=-110)); ocak(k,1480,1375,.95,t); golge(k,1890,1395,200); insan(k,'atesdede',1890,1388,.92,otur(yon=-1,yaw=.5,I=dict(gul=.4,goz=-.4,bakis=(.8,.3),kir=kirp(t,1.3)),sol=(110,215),sag=(210,200),etekb=-110)); golge(k,2270,1385,130); insan(k,'ilkusta',2270,1380,.9,dict(yon=-1,yaw=.4,I=dict(gul=.5,goz=-.2),sol=(-130,378),sag=(210,110)),{1:lambda k,u:balta(k,float(u[0][0]),float(u[0][1])-78,.6,0,1.)})
    v=int(400000*S(0,1.3,t))//1000*1000; etiket(k,1480,430,f'{v:,}'+('+' if v>=400000 else ''),'YEARS AGO',140,yay(t,.02),-2)
def u20(k,t,L): # cakmakli adam
    kam(k,1+.04*t/L,1450,950); isin(k,1500,780,'#d9408a','#ea5a9c',30,'#ffd0e0',1050); on=S(bs('lighter.')-bs('somebody was')-.12,bs('lighter.')-bs('somebody was')+.08,t); h=abs(q(t*7))*(1-on) if t>.5 else .7; al=lambda k,u:pirit(k,float(u[0][0])+6,float(u[0][1])-60,.62)
    insan(k,'tasiyan',1330,2230,1.75,dict(yaw=.3,bas=-6+3*q(t*3),I=dict(goz=-.35,kas=.4,gul=.9,agiz=.1+.2*on,bakis=(.9,-.1),kir=kirp(t,.6)),sol=(70,215),sag=(235,60)),{1:al}); insan(k,'cirak',2230,2150,1.75,dict(yon=-1,yaw=.4,bas=4,I=dict(goz=.4*on,kas=.9*on,gul=.6,agiz=.4*on,bakis=(.8,.1)),sol=(-120,378),sag=(205,130)),{1:lambda k,u:dal(k,float(u[0][0])-10,float(u[0][1])+80,float(u[0][0])+80,float(u[0][1])-150,16)}); on>.05 and (alev(k,1770,700,1.25*on,t,.1),efekt(k,'CLICK!',2030,400,150,'#ffe03a',t-2.0 if t>2.0 else .02,6))
def u21(k,t,L): # artik yakabiliyorsun
    kam(k,1.08+.04*t/L,1480,1000); fon(k,'magc',f_mag,1,1480,1250); s_=min(1.25,yay(t,.1)); ocak(k,1480,1350,1.55,t,max(.06,s_)); z_=lambda i:26*abs(q(t*8+i))
    for i,(ad,x,s,yn) in enumerate((('siyahsac',740,.90,1),('atesdede',1110,.90,1),('cirak',1820,1.08,-1),('yagmur',2120,.90,-1),('ilkusta',2430,.92,-1))): golge(k,x,1385,130); insan(k,ad,x,1382-z_(i),s,dict(yon=yn,yaw=.35,bas=-4,I=dict(gul=1,agiz=.6+.2*q(t*9+i),goz=.2,kas=.8,bakis=(.7,.2)),sol=(-168,-80-20*q(t*8+i)),sag=(176,-80+20*q(t*8+i)),elt=('acik','acik'),ela=(170,-170)))
def u22(k,t,L): # islak ve ruzgarli
    kam(k,1.10+.05*t/L,1450,1050); fon(k,'firta',f_firtina,400,500,0); h=abs(q(t*6)); golge(k,1420,1396,240); w=yaprak=None; insan(k,'tasiyan',1420,1392,1.15,otur(yaw=.4,egim=18+3*q(t*7),bas=8,I=dict(kizgin=1,goz=-.55,gul=-1,agiz=.25,bakis=(.8,.9)),sol=(178,262),sag=(232+30*h,196-96*h)),{0:lambda k,u:pirit(k,float(u[0][0])+22,float(u[0][1])+2,.42),1:lambda k,u:tas(k,float(u[0][0])-8,float(u[0][1])+34,46,sd=7)}); ot(k,1770,1400,.9); yagmur_(k,t,150,8,1.3,1900)
    for i in range(6): p=(t*.8+i*.17)%1; X=2700-2600*p; Y=520+i*130+70*q(p*9+i); k.cizgi([(X,Y),(X+240,Y-26),(X+430,Y+10)],13,.1,.6,c='#cfe0ff')
    for i in range(5): p=(t*1.1+i*.21)%1; k.c.save(); k.c.translate(2600-2500*p,650+i*150+90*q(p*11+i)); k.c.rotate(700*p); k.dol([(-34,0),(0,-18),(38,0),(0,18)],'#b58a4a'); k.cizgi([(-34,0),(0,-18),(38,0),(0,18)],8,kapali=True); k.c.restore()
def u23(k,t,L): # basparmak
    kam(k,1+.04*t/L,1450,950); T=bs('pain.')-bs('and making')-.05; v=t>T; isin(k,1450,900,'#c9281e' if v else '#4a5a9a','#e0453a' if v else '#5a6cb0',30,'#ffb03a' if v else '#a0b0f0',1050)
    if not v: h=S(0,.4,t)*(1-S(T-.16,T,t)); eller(k,h)
    else: z=t-T; insan(k,'tasiyan',1450,2240,1.85,dict(yaw=.1,bas=-8+5*q(t*22),I=dict(goz=.3,kir=q(t*9)>0,kizgin=1,gul=-1,agiz=1.,kas=.3),sol=(-60,150),sag=(120,120+14*q(t*24)))); efekt(k,'OW!',2150,520,300,'#ffe03a',z,9); [k.yaz('*',820+i*110,520-70*(i%2)+20*q(t*8+i),150,'#ffd64a',22) for i in range(3)]
def u24(k,t,L): # o yuzden atesi yine korurlar
    kam(k,1.10+.12*t/L,1480,1080); fon(k,'firtb',f_firtina,1480,1050); yagmur_(k,t,60,12,1.1)
    for ad,x,yn,s in(('siyahsac',1000,1,.92),('atesdede',1980,-1,.94)): golge(k,x,1390,130); insan(k,ad,x,1384,s,dict(yon=yn,yaw=.5,egim=10,bas=8,I=dict(gul=.2,goz=-.2,kas=.6,bakis=(.8,.7)),sol=(-120,378),sag=(265,150),elt=('yumruk','acik'),ela=(None,-90)))
    k.cizgi([(1470,1396),(1480,1240)],46,.9,.9); k.cizgi([(1470,1396),(1480,1246)],28,.9,.9,c='#8a5630'); alev(k,1482,1236,1.25+.08*q(t*6),t,.05)
    for ad,x,yn,s in(('yagmur',1210,1,1.0),('cirak',1760,-1,1.15)): golge(k,x,1400,200); insan(k,ad,x,1396,s,otur(.74 if ad=='cirak' else 1.,yon=yn,yaw=.5,egim=12,bas=8,I=dict(gul=.3,goz=-.1,kas=.7,bakis=(.8,.5),kir=kirp(t,.8)),sol=(130,180),sag=(215,150),elt=('acik','acik'),ela=(-110,-100)))
_=bs
SB=[(u1,0),(u2,_('The fire')),(u3,_('Nobody is')),(u4,_('So he')),(u5,_('One of')),(u6,_('and smells')),(u7,_('He hits')),(u8,_('Something')),(u9,_('Small,')),(u10,_('He does')),(u11,_('Nothing.')),(u12,_('Smoke.')),(u13,_('In England,')),(u14,_('archaeologists')),(u15,_('burnt')),(u16,_('and two')),(u17,_("It doesn't")),(u18,_('Somebody carried')),(u19,_('More than')),(u20,_('somebody was')),(u21,_('So now')),(u22,_("But it's")),(u23,_('and making')),(u24,_('You still'))]
if __name__=='__main__': calis(SB)
