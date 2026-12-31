"""Ingilizce kapisma videolari icin ortak cizimler (ABD mekanlari)."""
from kapis import *
def _k(n,b,**a): I.KADRO[n]=dict(I.KADRO[b],**a)
_k('mavi','genc27',sac='kabarik',srenk='#2a1c18',isik='#7a5a45',gozluk=1,kazakr=('#2f5fb8','#1f4590'))
_k('kirmizi','kazici',sac='kasket',kasket=('#c9281e','#8a1a14','#5a1010'),srenk='#8a4b22',isik='#d08a4a',sakal=1,biyik=1,kravat='#5a1010')
_k('amca','mudur',sac='kel',srenk='#a9a49c',isik='#ffffff',biyik=1,gozluk=1,renk=('#6b4a34','#432c1e'))
_k('yegen','genc27',sac='dagin',srenk='#5a3218',isik='#c98350',kazakr=('#4f8f5a','#2f6040'))
_k('teyze','kadin',sac='topuz',srenk='#b9b4aa',isik='#ffffff',kazakr=('#c9281e','#8a1a14'))
_k('kuzen','kadin',sac='dalga',srenk='#d9a83a',isik='#fff0b0',kazakr=('#7a3a8a','#4f2260'))
_k('senator','mudur',sac='yatik',srenk='#8f8f96',isik='#d8d8de',gozluk=0,biyik=0,renk=('#1f2a44','#141c30'))
_k('protestocu','kadin',sac='orgu',srenk='#5a2c1c',isik='#b06a48',kazakr=('#2f8f86','#1d5f5c'))
_k('takimli','mudur',sac='yatik',srenk='#2a1c18',isik='#7a5a45',gozluk=0,biyik=0,renk=('#2a2a3a','#1a1a26'))
_k('doktor','vet',sac='kisa',kadin=0,srenk='#3a2418',isik='#8a6a5a',gozluk=1)
_k('milyarder','singer',sac='yatik',srenk='#c9c4ba',isik='#ffffff',sakal=0,biyik=1)
_k('iscien','isci',sac='kasket',srenk='#6b3a1c',isik='#c98350',sakal=1)
def bina(k,x,y,w,h,c,g,pen='#ffd86a',r=None):
    r=r or np.random.default_rng(int(abs(x))+7); kutu(k,x,y-h,x+w,y,c,g,9)
    [kutu(k,x+16+i*44,y-h+24+j*60,x+36+i*44,y-h+56+j*60,pen if r.random()<.55 else '#1a2148',None,4) for i in range(int((w-24)//44)) for j in range(int((h-40)//60))]
def f_sehir(k):
    R(k,0,0,W,H,'#9fd3f0'); k.nokta((0,0,W,800),22,lambda x,y:.18,'#6fb8e0',.6)
    r=np.random.default_rng(2); x=-30
    while x<W: w=r.uniform(130,210); h=r.uniform(420,820); bina(k,x,1240,w,h,*[('#4a6a9a','#36507a'),('#6a7aa0','#50608a'),('#3a5a8a','#2a4570')][r.integers(0,3)],r=r); x+=w+8
    R(k,0,1240,W,H,'#6a7080'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#4a5060',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
    [k.dol([(x,1330),(x+120,1330),(x+120,1350),(x,1350)],'#ffffff',ham=True) for x in range(20,W,240)]
def f_kirsal(k):
    R(k,0,0,W,H,'#ffd9a0'); k.c.drawCircle(820,330,110,k.boya('#fff3b8'))
    P=[(0,760)]+[(x,760-70*math.sin(x/260)) for x in range(0,W+60,60)]+[(W,H),(0,H)]; k.dol(P,'#c9a84a',ham=True); k.cizgi(P[:-2],8,.9,.9,ham=True)
    kutu(k,600,620,980,980,'#c9281e','#9a1a14',10); k.dol([(580,620),(790,470),(1000,620)],'#8a1a14'); k.cizgi([(580,620),(790,470),(1000,620),(580,620)],10,.9,.9,ham=True); kutu(k,720,780,860,980,'#fffdf5',None,8); k.cizgi([(720,780),(860,980)],8,.9,.9); k.cizgi([(860,780),(720,980)],8,.9,.9)
    kutu(k,140,560,260,980,'#b0b8c8','#8a96a8',10); k.dol([(140,560),(200,500),(260,560)],'#8a96a8')
    [k.cizgi([(x,1000),(x,1240)],10,.9,.9,c='#8a5a30') for x in range(0,W,120)]; k.cizgi([(0,1060),(W,1060)],10,.9,.9,c='#8a5a30'); k.cizgi([(0,1160),(W,1160)],10,.9,.9,c='#8a5a30')
    R(k,0,1240,W,H,'#9a7a3a'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#6b5020',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def hindi(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s)
    k.dol(egri([(-150,0),(-130,-110),(0,-150),(130,-110),(150,0)],True),'#b8682a'); k.cizgi(egri([(-150,0),(-130,-110),(0,-150),(130,-110),(150,0),(-150,0)]),10,.9,.9)
    for a in(-1,1): k.cizgi([(a*110,-60),(a*190,-110)],26,.9,.9,c='#c98a4a'); k.c.drawCircle(a*195,-115,22,k.boya('#fffdf5'))
    k.dol([(-190,0),(190,0),(160,40),(-160,40)],'#ffffff'); k.cizgi([(-190,0),(190,0),(160,40),(-160,40),(-190,0)],8,.9,.9); c.restore()
def f_sofra(k):
    R(k,0,0,W,H,'#e8c8a0'); [k.cizgi([(x,0),(x,1240)],5,.3,.3,c='#d0a878',ham=True) for x in range(0,W,70)]
    kutu(k,320,200,760,560,'#4a6a3a',None,12); kutu(k,350,230,730,530,'#ffd9a0',None,6); k.c.drawCircle(540,330,40,k.boya('#fff3b8')); k.dol([(350,530),(470,400),(560,470),(640,380),(730,530)],'#7fae5a',ham=True)
    for x in(80,1000): k.cizgi([(x,200),(x,700)],12,.9,.9,c='#8a5a30'); k.dol([(x-60,180),(x+60,180),(x+40,240),(x-40,240)],'#ffde60')
    R(k,0,1240,W,H,'#a86a3a'); [k.cizgi([(0,y),(W,y)],5,.5,.5,c='#7a4a22',ham=True) for y in range(1300,H,90)]; k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def masa_on(k):
    kutu(k,80,1150,1000,1240,'#fffdf5','#e8e0d0',10); kutu(k,120,1240,1000-40,1300,'#8a5a30',None,8)
    hindi(k,540,1150,.9); [ (k.c.drawCircle(x,1135,30,k.boya(k.mur)),k.c.drawCircle(x,1135,24,k.boya('#ffffff'))) for x in(220,330,750,860)]
def capitol(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s)
    kutu(k,-420,-260,420,0,'#f4f4f0','#d8d8d0',10); [kutu(k,-380+i*76,-240,-350+i*76,0,'#ffffff',None,5) for i in range(11)]
    kutu(k,-200,-360,200,-260,'#f4f4f0',None,9); k.dol(egri([(-170,-360),(-150,-520),(0,-600),(150,-520),(170,-360)],True),'#f4f4f0'); k.cizgi(egri([(-170,-360),(-150,-520),(0,-600),(150,-520),(170,-360)]),10,.9,.9)
    kutu(k,-30,-680,30,-600,'#f4f4f0',None,7); k.dol([(0,-720),(-14,-680),(14,-680)],'#c8c0a0'); c.restore()
def f_dc(k):
    R(k,0,0,W,H,'#9fd3f0'); k.nokta((0,0,W,900),22,lambda x,y:.18,'#6fb8e0',.6); capitol(k,540,1100,1.1)
    R(k,0,1240,W,H,'#d8d0b8'); k.nokta((0,1240,W,H),18,lambda a,b:.25,'#b0a890',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
    k.cizgi([(0,1100),(W,1100)],0,0,0) if False else None
def cek(k,x,y,s,yazi='IOU',ac=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); kutu(k,-260,-110,260,110,'#e8f4e0',None,10); k.yaz('PAY TO: YOU',-60,-50,34,'#1c1c28',0); k.yaz(yazi,0,40,70,'#2f6f3a',0); k.cizgi([(-220,80),(220,80)],5,.6,.6,c='#1c1c28',ham=True); c.restore()
def dolar(k,x,y,s=1.,ac=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); kutu(k,-120,-55,120,55,'#bfe0b0','#9cc890',8); k.c.drawCircle(0,0,32,k.boya('#7fae5a')); k.yaz('$',0,16,46,'#2f6f3a',0); c.restore()
def kese(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); P=egri([(-90,0),(-110,-90),(-40,-150),(-60,-190),(60,-190),(40,-150),(110,-90),(90,0)],True); k.dol(P,'#c9a24a'); k.cizgi(P,11,kapali=True); k.yaz('$',0,-60,110,'#7a4a22',0); c.restore()
def skor(k,a,b):
    kutu(k,240,240,840,520,'#1c1c28',None,12); k.yaz('RIGHT',390,320,52,'#ff6a5a',0); k.yaz('LEFT',690,320,52,'#6ab0ff',0); k.yaz(str(a),390,480,140,'#ffde3a',0); k.yaz(str(b),690,480,140,'#ffde3a',0); k.cizgi([(540,280),(540,500)],6,.6,.6,c='#5a5a6a',ham=True)
def el_tabela(yazi,c='#fffdf5',ayna=False):
    def f(k):
        ayna and k.c.scale(-1,1); w=max(210,len(yazi)*44); k.cizgi([(0,0),(0,-330)],16,.9,.9,c='#8a5a30'); kutu(k,-w,-600,w,-330,c,None,12); k.yaz(yazi,0,-420,100,'#c9281e',0)
    return f
def el_form(k): kutu(k,-80,-190,110,80,'#fffdf5',None,10); k.yaz('1040',15,-130,46,'#1c1c28',0); [k.cizgi([(-50,-80+j*36),(80,-80+j*36)],6,.6,.6,c='#8a7a6a',ham=True) for j in range(4)]
def el_form_a(k): k.c.scale(-1,1); el_form(k)
def el_kart(k): kutu(k,-110,-70,110,70,'#ffde3a','#e0b020',9); kutu(k,-110,-40,110,-10,'#1c1c28',None,0)
def el_dolar(k): dolar(k,40,0,1.4)
def el_dolar_a(k): k.c.scale(-1,1); dolar(k,-40,0,1.4)
