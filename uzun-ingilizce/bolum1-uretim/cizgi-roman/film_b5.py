"""Son parca: ates evin icinde (26.6 sn). YON=yatay"""
from bol_ortak import *
ayar('b5',['ASLEEP','COLD','HAND','HOUSE','STAY','WOOD','EVERYBODY','TROUBLE','GREEN','NOBODY','SWEAT'],dil='en'); A.HT=9
def yes(k,x,y,s,t,ter=0.): 
    tas(k,x,y,120*s,'#4fc09a','#2f8a70',sd=5); k.cizgi([(x-40*s,y-50*s),(x-6*s,y-72*s)],12*s,.2,.2,c='#d8fff0')
    for i in range(5 if ter else 0):
        z=(t*.5+i*.37)%1; X=x+(-74+i*37)*s; Y=y+(10+(i%2)*26)*s+max(0,z-.45)*230*s; b=min(1,z/.45)*s*.62; D=[(X,Y-34*b),(X+20*b,Y+4*b),(X+14*b,Y+22*b),(X,Y+28*b),(X-14*b,Y+22*b),(X-20*b,Y+4*b)]; k.dol(D,'#e8793a'); k.cizgi(D,5*s,kapali=True); k.c.drawCircle(X-6*b,Y+6*b,5*b,k.boya('#ffe0b0'))
def b1(k,t,L): # uyuyan adam
    kam(k,1.10+.08*t/L,1450,1040); fon(k,'c1',f_mag,1,1750,1250); ocak(k,1900,1360,1.,t,.7-.4*t/L); yat(k,'cirak' if 0 else 'uyuyan_' if 0 else UY,1230,1392,1.05,1); zz(k,1560,1080,t,70)
def b2(k,t,L): # bir gece, kamp sogur
    T=bs('and the whole')-bs('One bad'); kam(k,1.05,1450,1000); fon(k,'c2',f_mag,0,1750,1250); ocak(k,1450,1376,1.,t,.0); duman(k,1450,1240,t,1.2,4); [oturan(k,ad,x,1392,1.,yn,'uzgun',t,ph=i,sol=(60,150),sag=(-50,170),bak=(.7,.7)) for i,(ad,x,yn) in enumerate((('siyahsac',700,1),('atesdede',1080,1),(UY,1860,-1),('yagmur',2230,-1)))]; t>T and efekt(k,'BRRR',1450,470,170,'#cfe8ff',t-T,-4)
def b3(k,t,L): # elinde tutmuyorsun
    mz(k,t/L,'#24306a','#34428a'); bel(k,1400,1010,0,(1330,1900),3.6,'koylukadin','yumruk',1); [k.cizgi([(1400,1130),(1400,640)],w_,.9,.9,c=c_,ham=True) for w_,c_ in((90,None),(62,'#a8713f'))] if 0 else None; mesale_=None; k.cizgi([(1396,960),(1402,640)],84,.9,.9,ham=True); k.cizgi([(1396,960),(1402,640)],58,.9,.9,ham=True,c='#a8713f'); g=1-S(.7,1.5,t); g>.03 and alev(k,1402,660,1.9*g,t); t>1.2 and duman(k,1402,600,t,1.2,4); bel(k,1400,1010,0,(1330,1900),3.6,'koylukadin','yumruk',1)
def b4(k,t,L): # cevresine ev kurulur
    T=bs('and you stay.')-bs('You build'); mz(k,t/L,'#c98a5a','#dc9c6a',1450,950); R(k,0,1330,W,H,'#a8743f'); k.cizgi([(0,1330),(W,1330)],16,.9,.9,ham=True); X0,X1=880,2020
    ocak(k,1450,1326,1.35,t) if t<.35 else firin(k,1450,1330,1.35,t)
    r=[(X0,y) for y in range(1330,600,-91)]
    for i in range(9):
        z=yay(t,.15+.07*i); y=1330-i*78
        if z>.03: [kutu(k,x,y-78*min(1,z),x+110,y,'#e8cfa0','#c9a870',12) for x in(X0,X1-110)]
    z=yay(t,.85); z>.03 and (kutu(k,X0-60,600-300*(1-min(1,z)),1190,690-300*(1-min(1,z)),'#a8713f',None,16),kutu(k,1440,600-300*(1-min(1,z)),X1+60,690-300*(1-min(1,z)),'#a8713f',None,16)); t>1. and duman(k,1330,640,t,1.3,5)
    t>T and yer(k,t,'HOME',None,2230,470,130,5,T)
def b5(k,t,L): # odun atar
    kam(k,1.10+.06*t/L,1500,1040); fon(k,'evn',f_ev,1); firin(k,1700,1335,1.15,t,1+.3*S(1.2,1.6,t)); u=S(.8,1.3,t); oturan(k,'koylukadin',1220,1392,1.1,1,'duz' if t<1.5 else 'mutlu',t,sag=(230+60*u,150+50*u),bak=(.9,.5),on={1:lambda k,uu:t<1.3 and dal(k,float(uu[0][0])-70,float(uu[0][1])+16,float(uu[0][0])+190,float(uu[0][1])-16,34)}); yat(k,'koyluoglan',800,1210,.72,1) if 0 else None; k.nokta((1000,700,2400,1500),25,lambda x,y:max(0,.36-.42*math.hypot(x-1700,y-1220)/620),'#ff9a3a',.6)
def oda_uyku(k,t,z=0,kadin=1):
    fon(k,'evn',f_ev,1); firin(k,1700,1335,1.15,t,1.); yat(k,'koyluoglan',760,1050,.72,1); yat(k,'koyludede',2245,1425,.70,-1); kadin and yat(k,'koylukadin',1120,1410,.95,1); [zz(k,x,y,t+i*.6,46) for i,(x,y) in enumerate(((1000,870),(1440,1160),(2230,1190)))]; k.nokta((1000,700,2400,1500),25,lambda x,y:max(0,.34-.42*math.hypot(x-1700,y-1220)/620),'#ff9a3a',.6)
def b6(k,t,L): kam(k,1.03+.05*t/L,1450,980); oda_uyku(k,t); kedi(k,1960,1400,.52,-1,t,goz=0)
def b7(k,t,L): # kimsenin basi dertte degil: ayni ates, uyuyan yuz
    mz(k,t/L,'#3a3270','#4a4088'); k.c.save(); k.c.translate(1450,930); k.c.rotate(-8); insan(k,'koylukadin',0,1540+6*q(t*1.6),2.15,dict(yaw=.12,I=dict(goz=-.6,kir=1,gul=.8,agiz=0))); k.c.restore(); zz(k,1900,620,t,90); alev(k,640,820,1.1,t) if 0 else None
def b8(k,t,L): u=S(0,1,t/L); kam(k,1.25+.75*u,1560+220*u,1120+110*u); oda_uyku(k,t); yes(k,1930,1350,.72,t); u>.4 and parilti(k,1930,1330,120,t)
def b9(k,t,L): # kimse fark etmez; terler
    T=bs("It's starting")-bs('Nobody notices.'); mz(k,t/L,'#a83a1a','#c04c26',1450,950); [alev(k,x,1500,2.0,t+i*.4) for i,x in enumerate((620,2280))]; tas(k,1450,1450,520,'#6f6676','#4a4256',sd=8) if 0 else None; yes(k,1450,1000,3.1,t,1. if t>T-.2 else 0); t>T and k.nokta((0,190,W,1690),26,lambda x,y:.12*min(1,(t-T)*1.2)*max(0,math.hypot(x-1450,y-950)/900),'#ffe03a',.7)
UY='tasiyan'
_=bs
SB=[(b1,0),(b2,_('One bad')),(b3,_("You don't")),(b4,_('You build')),(b5,_('A woman')),(b6,_('For the first')),(b7,_('and nobody')),(b8,_("There's a")),(b9,_('Nobody notices.'))]
if __name__=='__main__': calis(SB)
