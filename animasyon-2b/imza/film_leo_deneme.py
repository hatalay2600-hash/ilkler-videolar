"""Leo cocuk tarzi, sozsuz 11 sn deneme. YON=yatay python3 film_leo_deneme.py dene 1,3 2"""
from leo_minik import *
A.SURE=11.; A.KW=[]; A.FIL=['','','']; A.FON={}; A.h={}; A.halit=False; A.HT=9; A.HX=0; A.sari=set(); A.d='x'
q=math.sin; YP=[.55,1.35,2.05]   # topun ziplama anlari
def adim(t,h=3.4,g=56): f=(t*h)%1; u=lambda p:(lambda z:(g*(1-4*z),0) if z<.5 else (g*(-1+4*(z-.5)),52*math.sin(math.pi*(z-.5)*2)))((f+p)%1); return u(0),u(.5)
gkutu=lambda k,x,y,w:golge(k,x,y,w,.28)
def s1(k,t,L):   # Leo topun pesinden kosar, Biscuit de onun
    X=-300+1500*min(t,1.75); kam(k,1.06,W/2,1000); fon(k,'oda',f_oda); dur=t>1.75; z=t-1.75; a1,a2=adim(t) if not dur else ((0,0),(0,0)); zp=abs(q(t*10.7))*40*(not dur)
    tx=250+1000*min(t,1.75)+(z*120 if dur else 0); ty=1420-abs(q(t*4.6))*420*(1-.45*min(1,t/3)); gkutu(k,tx+420,1450,90); top(k,tx+420,ty,92,t*300)
    gkutu(k,X-420,1520,170); biscuit(k,X-420-0*z,1540,1.12,dict(yuru=0 if dur else 1,zip=abs(q(t*12))*34*(not dur),kulak=.2+.6*abs(q(t*12))*(not dur),I=dict(bakis=(.7,-.2),dil=1+.3*q(t*14))),t)
    gkutu(k,X,1470,150); minik(k,'leo',X,1480,1.02,dict(yaw=.55,don=7*(not dur),aysol=a1,aysag=a2,zip=zp,ez=1-.12*math.exp(-z*9)*math.cos(z*22) if dur else 1,sol=(-190+50*q(t*10.7),20),sag=(200+40*q(t*10.7+1),-40),I=dict(gul=1,agiz=.55+.2*q(t*12),kas=.7,bakis=(.9,-.2))),t)
def s2(k,t,L):   # top Biscuit'in basina duser
    kam(k,1.35,1330,1260); fon(k,'oda',f_oda); u=t/.5; v=t-.5; vur=v>0
    gkutu(k,1330,1520,200); biscuit(k,1330,1540,1.35,dict(poz='otur',ez=1-(.22*math.exp(-v*7)*math.cos(v*26) if vur else 0),kulak=(1.1*math.exp(-v*2.2)*abs(math.cos(v*9)) if vur else 0),salla=0 if vur and v<.8 else 1,I=dict(saskin=1,goz=1,bakis=(0,-1) if not vur else (0,-.5),dil=0 if v<.9 else 1,mutlu=v>1.0)),t)
    tepe=1540-1.35*(296+112); ty=200+(tepe-82-200)*min(1,u)**2 if not vur else tepe-82-300*max(0,q(min(v*3.1,math.pi)))*(1-.0*v); tx=1384 if not vur else 1384+260*v; top(k,tx,ty,92,t*200)
    if vur: efekt(k,'BOING!',930,800,200,'#ffe03a',v,-9); [yildiz(k,1384+330*math.cos(a+v*2.4),860+110*math.sin(a+v*2.4),44,c1) for a,c1 in((0,'#ffe03a'),(2.1,'#ff8ab8'),(4.2,'#7fe0ff'))] if v<1.1 else 0
def s3(k,t,L):   # Leo gulmekten yikilir, anne gelir
    kam(k,1.22-.1*t/L,1250,1080); fon(k,'oda',f_oda); u=S(.45,1.0,t); gkutu(k,2500-680*u,1440,150); minik(k,'anne',2500-680*u,1450,1.02,dict(yaw=-.45,zip=abs(q(t*13))*24*(u<1),sol=(-150-60*u,90+30*q(t*7)),sag=(120,250),I=dict(gul=1,agiz=.35+.15*q(t*11),mutlu=t>1.5,bakis=(-.8,.3))),t)
    gkutu(k,1080,1470,160); minik(k,'leo',1080,1480,1.08,dict(don=5*q(t*8),bas=6*q(t*16),ez=1-.05*abs(q(t*16)),sol=(-60,90),sag=(60,80),dirsek=(1,-1),I=dict(mutlu=1,gul=1,agiz=.8+.2*q(t*16),kas=.8)),t); efekt(k,'HA HA!',1440,600,170,'#ff8ab8',t-.1,5)
def s4(k,t,L):   # hep birlikte dans
    kam(k,1.06+.03*q(t*2),W/2,1000); fon(k,'gun',lambda z:isin(z,W/2,1100,'#59c8ff','#8adcff',30,'#ffffff',1300)); b=t*7.4; z=abs(q(b)); k.c.save(); k.c.translate(W/2,1560); k.c.scale(1,.24); [k.c.drawCircle(0,0,r_,k.boya(c1)) for r_,c1 in((1260,k.mur),(1240,'#ffe08a'),(1040,'#ff9fc4'),(820,'#fff3b8'))]; k.c.restore()
    for ad,x,f,s in(('rosie',560,.0,.98),('leo',1330,.5,1.16),('toby',2110,1.,.98)): zz=abs(q(b+f)); sw=q(b+f); gkutu(k,x,1500,150-40*zz); minik(k,ad,x,1510,s,dict(zip=90*zz,ez=1-.14*(1-zz)**3,don=9*sw,bas=-6*sw,sol=(-235,-110-60*sw),sag=(235,-110+60*sw),aysol=(-26*zz,20*zz),aysag=(26*zz,20*zz),I=dict(mutlu=1,gul=1,agiz=.6+.3*zz,kas=.7)),t)
    gkutu(k,960,1585,140); biscuit(k,960,1600,.94,dict(poz='otur',egik=10*q(b),kulak=z,I=dict(mutlu=1,dil=1+z*.4)),t)
    [ (kalp(k,x+20*q(t*3+i),620-((t*170+i*210)%760)+200,.95,c1,12*q(t*4+i)) if i%2 else yildiz(k,x,620-((t*170+i*210)%760)+200,48,c1,q(t*3+i)*.4)) for i,(x,c1) in enumerate(((220,'#ff5c8a'),(860,'#ffe03a'),(1720,'#ff8a3c'),(2440,'#7ed957'),(1240,'#b57bff')))]
SB=[(s1,0),(s2,2.7),(s3,5.),(s4,7.4)]
if __name__=='__main__': calis(SB)
