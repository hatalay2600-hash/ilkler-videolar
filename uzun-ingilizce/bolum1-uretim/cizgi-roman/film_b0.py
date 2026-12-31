"""Acilis (0-17 sn): uyuyakalan adam. YON=yatay"""
from bol_ortak import *
ayar('b0',['ASLEEP','DEAD','ONLY','MILES','NOBODY','HOW','LONG','CLOSE','EYES','FIRE','HIM'],dil='en'); A.HT=9
def a1(k,t,L): # basi duser, sopa elinden kayar
    kam(k,1.02+.05*t/L,1450,900); fon(k,'maga',f_mag,1,900,1250); k.c.drawRect(skia.Rect(-400,-400,W+400,2300),k.boya('#1a1a44',.45*S(.5,2.4,t))); u=S(0,.7,t); yakin(k,'tasiyan',1500,2230,1.75,e='uyku',yaw=.35,egim=5+7*u,bas=8+22*u+2*q(t*2.4),I=dict(kir=u>.35,agiz=.1+.5*(u>.6)*abs(q(t*2.6))),sol=(-140,378),sag=(120,200+160*u))
    z=t-.25
    if z<0: dal(k,1660,840,1740,1390,38)
    else: k.c.save(); k.c.translate(1720+60*z,1130+1500*z*z); k.c.rotate(260*z); dal(k,0,-240,40,240,38); k.c.restore()
    t>.7 and zz(k,1790,620,t,110); t>1.6 and efekt(k,'KHRRR',850,480,170,'#ffffff',t-1.6,-8)
def a2(k,t,L): u2(k,t,L)
def a3(k,t,L): # kilometrelerce karanlik, ucta sonmus ates
    z=2.5-1.45*S(0,1,t/L*.95); kam(k,z,1403,800); fon(k,'ova',f_ova); duman(k,1470,800,t,.35,5)
    for i,(ad,x) in enumerate((('siyahsac',1300),('atesdede',1360),('yagmur',1540),('cirak',1590),('tasiyan',1420))): golge(k,x,848,20); insan(k,ad,x,846+4*(i%2),.135,dict(yaw=.3,yon=1 if x<1450 else -1,bas=10,sol=(-120,380),sag=(120,380),I=dict(gul=-1)))
    ocak(k,1470,850,.16,t,0)
def a4(k,t,L): # kimse yakmayi bilmiyor
    mz(k,t/L,'#6a3f8a','#7d50a0'); [yakin(k,ad,x,y,s,yon=yn,e='saskin' if i==1 else 'merak',t=t,ph=i,yaw=.4*(1 if q(t*2.2+i*2)>0 else -1),bak=(.9*(1 if q(t*2.2+i*2)>0 else -1),0),**omuz(t+i)) for i,(ad,x,y,s,yn) in enumerate((('yagmur',800,2060,1.45,1),('atesdede',1440,2060,1.5,1),('cirak',2060,1960,1.6,1)))]; [efekt(k,'?',x,430+30*(i%2),190,'#ffe03a',t-.3-.35*i,(-8,6,10)[i]) for i,x in enumerate((800,1440,2060)) if t>.3+.35*i]
def salon(k):
    R(k,0,0,W,H,'#c9705a'); [R(k,x,190,x+60,1290,'#d47e66') for x in range(0,W,140)]; R(k,0,1290,W,H,'#8a5a40'); k.cizgi([(0,1290),(W,1290)],13,.9,.9,ham=True); kutu(k,560,520,1160,1290,'#e8dcd0','#b8a898',16); kutu(k,650,760,1070,1290,'#2a1a1c',None,14); kutu(k,520,470,1200,540,'#8a5a40','#5f3a28',14)
def a5(k,t,L): # hayal: somine basinda rahat uyku
    mz(k,t/L,'#2f3f7a','#3d4f90'); z=yay(t,.25,1.6,6); yakin(k,'tasiyan',800,2230,1.45,e='merak',t=t,bak=(.9,-.7),bas=-8,sol=(-140,378),sag=(60,60)); [daire(k,1010+70*i,700-70*i,(22+14*i)*min(1,z),'#ffffff',9) for i in(0,1)]
    if z>.03: 
        k.c.save(); k.c.translate(1820,790); k.c.scale(z,z); k.c.drawRoundRect(skia.Rect(-720,-540,720,500),230,230,k.boya(k.mur)); p=skia.Path(); p.addRoundRect(skia.Rect(-700,-520,700,480),212,212); k.c.save(); k.c.clipPath(p,True); k.c.scale(.62,.62); k.c.translate(-1480,-1010); salon(k); alev(k,860,1280,1.5,t); [dal(k,a,1286,b,1262,34) for a,b in((720,1000),(1000,730))]
        k.dol([(1330,1120),(1380,860),(1500,820),(2340,820),(2440,900),(2460,1330),(1330,1330)],'#4f8a8a'); k.cizgi([(1330,1120),(1380,860),(1500,820),(2340,820),(2440,900),(2460,1330),(1330,1330)],17,kapali=True); insan_bas_(k,'tasiyan',2130,960,1.25,dict(kir=True,gul=.6,agiz=.15+.3*abs(q(t*2.4))),-.2,-20); k.dol([(1390,1100),(1700,1040),(2060,1080),(2080,1250),(1400,1290)],'#f0c04a'); k.cizgi([(1390,1100),(1700,1040),(2060,1080),(2080,1250),(1400,1290)],16,kapali=True); zz(k,2240,800,t,100); k.c.restore(); k.c.restore()
def a6(k,t,L): # bu gece degil: yasli adam sopayla durter
    kam(k,1.12,1500,1000); fon(k,'magb',f_mag,0,1500,1250); d=abs(q(t*7)); oturan(k,'tasiyan',1180,1392,1.08,e='saskin' if t>.35 else 'uyku',t=0,I=dict(kir=t<.35),bas=20*(1-S(.3,.5,t))-6,bak=(.9,-.4)); kisi(k,'atesdede',1980,1388,1.0,-1,'kizgin',t,sag=(268-40*d,190),I=dict(agiz=.3+.4*abs(q(t*9))),on={1:lambda k,u:dal(k,float(u[0][0])-90,float(u[0][1])+20,float(u[0][0])+300,float(u[0][1])-30,22)}); t>.3 and efekt(k,'HEY!',1560,440,230,'#ff5c48',t-.3,-7)
def a7(k,t,L): u3(k,t,1.68)
_=bs
SB=[(a1,0),(a2,_('And now')),(a3,_('it was')),(a4,_('and nobody')),(a5,_('So how')),(a6,_('Tonight,')),(a7,_('Nobody is'))]
if __name__=='__main__': calis(SB)
