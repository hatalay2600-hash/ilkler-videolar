"""Leo & Friends: Sam, Hana, Daisy, Max tanitimi, sozsuz. YON=yatay python3 film_leo_arkadas.py dene 1,3 2"""
from leo_minik import *
import sys
A.SURE=17.4; A.KW=[]; A.FIL=['','','']; A.FON={}; A.h={}; A.halit=False; A.HT=9; A.HX=0; A.sari=set(); A.d='x'
q=math.sin; gk=lambda k,x,y,w:golge(k,x,y,w,.28)
def adi(k,s,x,y,c1,t,b=210):
    n=len(s)
    for i,h in enumerate(s):
        z=yay(t,.12+.07*i,2.6,8)
        if z>.05: k.yaz(h,x+(i-(n-1)/2)*b*.86,y-26*abs(q(t*5+i*.8)),b*min(1.1,z),c1,b*.2,ac=5*q(t*4+i))
def s1(k,t,L):   # Sam Biscuit'i kaldirir
    kam(k,1.10-.03*t/L,1250,960); fon(k,'park',f_park); u=S(.45,.95,t); z=t-.95; zz=12*math.exp(-3*max(0,z))*q(z*24) if z>0 else 0; b=6*q(t*6)*u
    gk(k,1330,1570,200); by=1560-(822+zz)*u
    minik(k,'sam',1330,1580,1.25,dict(don=b*.3,ez=1-.16*S(.1,.4,t)*(1-S(.45,.8,t)),sol=(-150-85*u,150-270*u),sag=(150+85*u,150-270*u),dirsek=(-1,1),yaw=.12*q(t*2),I=dict(gul=1,agiz=.15+.55*u,kas=.1+.6*u,bakis=(0,-.7*u))),t)
    biscuit(k,1330+b*3,by-10,.86,dict(egik=8*q(t*9),kulak=.9*u*abs(q(t*7)),yuru=.7*u,hiz=2.4,I=dict(saskin=u>.3 and t<1.5,mutlu=t>1.7,dil=1)),t) if u>.02 else biscuit(k,1330+430*(1-S(0,.4,t)),1640,.92,dict(I=dict(dil=1)),t)
    adi(k,'SAM',620,860,'#7ef06a',t,250); t>1. and [yildiz(k,1330+430*math.cos(a+t*2),470+110*q(a+t*2),40,'#ffe03a',t) for a in(0,2.1,4.2)]
def s2(k,t,L):   # Hana buyutecle bakar
    kam(k,1.20+.05*t/L,1400,1060); fon(k,'park',f_park); u=S(.5,.85,t); X,Y=1330,1580
    gk(k,X,Y-10,190); minik(k,'hana',X,Y,1.32,dict(don=4*q(t*3),bas=8*q(t*2.6),yaw=.15,sol=(-150,140),sag=(190-40*u,130-250*u),I=dict(gul=.8,agiz=.3+.25*abs(q(t*8)),kas=.7,bakis=(.5*q(t*4),0))),t)
    mx,my=X+230-128*u,Y-330-124*u; c=k.c; k.cizgi([(mx+70,my+110),(mx+140,my+250)],50,.9,.9,ham=True); k.cizgi([(mx+70,my+110),(mx+137,my+244)],28,.9,.9,ham=True,c='#ff8a3c'); daire(k,mx,my,150,'#dff6ff',20)
    if u>.5: k.c.save(); p=skia.Path(); p.addCircle(mx,my,138); c.clipPath(p,True); c.drawCircle(mx,my,140,k.boya('#fbd0a6')); goz(k,mx,my+4,112,dict(bakis=(.7*q(t*4),.3*q(t*3)),goz=.12 if 1.75<t<1.87 else 1),1); c.restore()
    k.cizgi([(mx-96,my-60),(mx-60,my-100)],16,.3,.3,c='#ffffff'); daire(k,mx,my,1,'#ffffff',1)
    adi(k,'HANA',2020,760,'#d9b8ff',t,190); [efekt(k,'?',x,y,150,c1,t-a,r) for x,y,c1,a,r in((720,760,'#ffe03a',.9,-12),(560,1060,'#ff8ab8',1.2,10))]
def s3(k,t,L):   # Daisy kaydiraktan bas asagi
    kam(k,1.02,1420,925); fon(k,'park',f_park); X=W*.80; Q=egri([np.float64(p) for p in((X-70,740),(X-200,850),(X-330,1050),(X-480,1190),(X-620,1210))]); u=min(1,max(0,(t-.2)/.85))**1.5; v=t-1.05
    if v<0: i=min(len(Q)-1,int(u*(len(Q)-1))); x,y=Q[i]; r=-28-70*u
    else: x=X-620-430*min(1,v/.7); y=1210+(1540-1210)*min(1,v/.7)-300*q(math.pi*min(1,v/.7)); r=-98-262*S(0,.7,v)
    yer=S(.70,.95,v) if v>.7 else 0; gk(k,x,1560,150) if v>0 else 0
    c=k.c; c.save(); c.translate(float(x),float(y)-10); oy=-190*(1-S(.5,.7,v)); c.translate(0,oy); c.rotate(r if v<.7 else 0); c.translate(0,-oy); z=v-.7
    minik(k,'daisy',0,20,.98,dict(ez=1-.2*math.exp(-6*z)*math.cos(z*22) if z>0 else 1,sol=(-230,-120-30*q(t*9)),sag=(230,-120+30*q(t*9)),aysol=(-30,30) if z<0 else (0,0),aysag=(40,50) if z<0 else (0,0),I=dict(gul=1,agiz=.9 if z<0 else .5,kas=.9,mutlu=z>.35)),t); c.restore()
    efekt(k,'WHEEE!',1150,640,190,'#ffe03a',t-.3,-8) if t<1.6 else 0; t>1.55 and adi(k,'DAISY',1720,640,'#7ff5e6',t-1.55,190); z>0 and [k.cizgi([(x+a*150,1570),(x+a*(210+90*min(1,z*4)),1560-30*min(1,z*4))],13,.8,.1) for a in(-1,1) if z<.35]
def s4(k,t,L):   # Max'in basina top duser, kili kipirdamaz
    kam(k,1.18+.07*S(1.2,L,t),1330,1060); fon(k,'park',f_park); X,Y=1330,1580; v=t-.6; gk(k,X,Y-10,190)
    minik(k,'max',X,Y,1.22,dict(ez=1-(.14*math.exp(-9*v)*math.cos(v*26) if v>0 else 0),sol=(-120,190),sag=(120,190) if t<1.45 else (185,40),bas=0,I=dict(gul=.25 if t<1.9 else .8,bakis=(0,0) if t<1.1 else (.5,0) if t<1.4 else (0,0),goz=.1 if .60<t<.75 else 1)),t)
    ty0=Y-1.22*(162+170+300+240)+60; r_=92; tx=X if v<0 else X+430*v; ty=(ty0-r_)-900*(1-min(1,t/.6)**2) if v<0 else ty0-r_-1500*v+2300*v*v; top(k,tx,ty,r_,t*260) if ty<2000 else 0
    0<v<.7 and efekt(k,'BONK!',820,640,190,'#ff8ab8',v,-8); adi(k,'MAX',760,1010,'#8fd0ff',t-.9,220) if t>.9 else 0; t>1.5 and efekt(k,'OK.',1960,900,190,'#ffffff',t-1.5,6)
def s5(k,t,L):   # yedisi birden
    kam(k,1.0+.05*S(0,1,t),W/2,1010); fon(k,'park',f_park); B=t*7.4; L_=(('sam',320),('hana',660),('rosie',985),('leo',1335),('toby',1690),('daisy',2020),('max',2350)); r=np.random.default_rng(6)
    for i in range(44): x=float(r.uniform(0,W)); y=(float(r.uniform(0,1900))+t*float(r.uniform(260,420)))%1900-100; c1=('#ff5c8a','#ffe03a','#3f9fff','#ff8a3c','#b57bff')[i%5]; a=t*5+i; k.dol([(x-20*math.cos(a),y-12),(x+20*math.cos(a),y-8),(x+18*math.cos(a),y+14),(x-18*math.cos(a),y+10)],c1,ham=True); k.cizgi([(x-20*math.cos(a),y-12),(x+20*math.cos(a),y-8),(x+18*math.cos(a),y+14),(x-18*math.cos(a),y+10),(x-20*math.cos(a),y-12)],6,.9,.9,ham=True)
    for i,(ad,x) in enumerate(L_):
        f=.45*i; zz=abs(q(B+f)); sw=q(B+f); mx=ad=='max'; h=(26 if mx else 95)*zz; gk(k,x,1560,140-36*zz*(not mx)); P=dict(zip=h,ez=1-.13*(1-zz)**3,don=(3 if mx else 9)*sw,bas=-6*sw,sol=(-225,-110-60*sw),sag=(225,-110+60*sw),aysol=(-24*zz,18*zz),aysag=(24*zz,18*zz),I=dict(mutlu=not mx,gul=1,agiz=.55+.3*zz if not mx else 0,kas=.7))
        if mx: P.update(sol=(-120,190),sag=(190,-60+50*sw))
        minik(k,ad,x,1570+(26 if i%2 else 0),1.02 if ad!='leo' else 1.14,P,t+i)
    gk(k,1335,1700,120); biscuit(k,1335,1712,.80,dict(poz='otur',egik=12*q(B),kulak=abs(q(B)),I=dict(mutlu=1,dil=1.2)),t); s='FRIENDS!'; [k.yaz(h,W/2+(i-3.5)*200,520-46*abs(q(B-.4*i)),230*min(1.1,yay(t,.1+.06*i,2.6,8)),('#ff6f91','#ffe03a','#7ef06a','#8fd0ff','#ffb04a','#d9b8ff','#7ff5e6','#ffffff')[i],46,ac=6*q(B+i)) for i,h in enumerate(s) if yay(t,.1+.06*i,2.6,8)>.05]
SB=[(s1,0),(s2,2.9),(s3,5.8),(s4,8.8),(s5,11.8)]
if __name__=='__main__': calis(SB)
