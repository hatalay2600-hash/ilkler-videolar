"""Facebook gun 14 EN-2: Communist Control Act of 1954 is back (kapisma, Halit kosede YOK). python3 film_yasa.py dene 1 1"""
from motor import *
import insan as I
from kapis_en import *
from kalem import Kagit
from harita2 import harita_ciz
def _k(n,b,**a): I.KADRO[n]=dict(I.KADRO[b],**a)
_k('arsivci','kadin',sac='topuz',srenk='#8f8f96',isik='#d8d8de',gozluk=1,kazakr=('#6a5a8a','#4a3e64'),pant='#2a2a3a')
_k('sen54a','singer',sac='yatik',srenk='#2a1c18',isik='#6b5548',sakal=0,biyik=0,gozluk=0)
_k('sen54b','mudur',sac='kel',srenk='#8f8f96',isik='#d8d8de',gozluk=1,biyik=1,renk=('#4a3a2a','#32261a'))
_k('sen54c','mudur',sac='yatik',srenk='#c9c4ba',isik='#ffffff',gozluk=0,biyik=0,renk=('#3a3a3a','#242424'))
_k('casus','takimli',sac='kasket',kasket=('#3a3a44','#24242c','#16161c'),srenk='#2a1c18',isik='#6b5548',biyik=1)
_k('vatandas1','genc27',sac='kabarik',srenk='#5a3218',isik='#a87a55',kazakr=('#5fa85a','#3f7a3c'),pant='#2a2a3a')
_k('vatandas2','kadin',sac='dalga',srenk='#2a1c18',isik='#6b5548',kazakr=('#f2c14a','#c99a20'),pant='#2a2a3a')
ayar('yasa',['85','ZERO','SEVENTY','NO','ANYONE','MCCARTHY','BACK?'],dil='en',halit=False)
def B(s_,n=0): return [w[1] for w in A.KW if w[0].strip('.,?!:')==s_][n]
# ---------- cizimler ----------
def kitap(k,x,y,s=1.,acik=0,t=0,baslik='1954'):
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s)
    if acik<.5:
        kutu(k,-200,-140,200,140,'#6b2a1a','#4a1a10',14); kutu(k,-170,-110,170,110,'#8a3a22',None,10); k.yaz(baslik,0,30,80,'#f2c14a',0)
        kutu(k,170,-140,200,140,'#d8ccb0',None,6)
    else:
        kutu(k,-380,-220,0,220,'#f4ecd8',None,10); kutu(k,0,-220,380,220,'#f4ecd8',None,10); k.cizgi([(0,-220),(0,220)],10,.9,.9)
        k.yaz('COMMUNIST',-190,-120,48,'#1c1c28',0); k.yaz('CONTROL ACT',-190,-60,48,'#1c1c28',0); k.yaz('1954',-190,20,60,'#8a3a22',0)
        [k.cizgi([(40,-160+j*40),(340,-160+j*40)],6,.6,.6,c='#8a7a6a',ham=True) for j in range(9)]
    q.restore()
def toz(k,x,y,t,n=14):
    r=np.random.default_rng(5)
    for i in range(n):
        a=r.uniform(-2.6,-.5); v=r.uniform(120,320); u=(t*.8+i/n)%1
        k.c.drawCircle(x+math.cos(a)*v*u*1.4,y+math.sin(a)*v*u,r.uniform(14,34)*(1-u*.5),k.boya('#e8e0d0',.7*(1-u)))
def f_arsiv(k):
    R(k,0,0,W,H,'#5a4636'); k.nokta((0,0,W,1240),22,lambda x,y:.18,'#463428',.8)
    for j,y in enumerate((260,560,860)):
        kutu(k,30,y,1050,y+30,'#8a5a30',None,6)
        r=np.random.default_rng(j); x=50
        while x<1020: w=r.uniform(30,60); h=r.uniform(150,240); kutu(k,x,y-h,x+w,y,[('#6b2a1a'),('#2f4a6b'),('#3a5a3a'),('#8a6a2a')][r.integers(0,4)],None,4); x+=w+6
    R(k,0,1240,W,H,'#7a5a3a'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#5a3e24',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_depo(k):
    R(k,0,0,W,H,'#3a3f4a'); k.nokta((0,0,W,1240),22,lambda x,y:.2,'#2a2e36',.8)
    for x in range(60,W,260): kutu(k,x,200,x+200,1240,'#5a606e','#4a505c',8); [kutu(k,x+20,260+j*190,x+180,420+j*190,'#c8a070',None,6) for j in range(5)]
    R(k,0,1240,W,H,'#2a2e36'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#1c1f26',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def masa2(k,y=1200): kutu(k,80,y,1000,y+50,'#8a5a30','#6b4420',10); kutu(k,130,y+50,170,y+260,'#6b4420',None,8); kutu(k,910,y+50,950,y+260,'#6b4420',None,8)
def f_sira(k):
    R(k,0,0,W,H,'#d8dce4'); [k.cizgi([(0,300+j*90),(W,300+j*90)],5,.6,.6,c='#8a90a0',ham=True) for j in range(10)]
    R(k,0,1240,W,H,'#6a7080'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#4a5060',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_senato54(k):
    R(k,0,0,W,H,'#e8d2a8'); k.nokta((0,0,W,H),22,lambda x,y:.18,'#c9ad7a',.8)
    for x in range(40,W,200): kutu(k,x,120,x+60,900,'#f2e4c4','#dcc8a0',6)
    kutu(k,240,200,840,480,'#3a2a1a',None,12); k.yaz('SENATE VOTE',540,270,52,'#f2e4c4',0)
    for j,y in enumerate((1000,1120)): kutu(k,20,y,1060,y+50,'#8a5a30','#6b4420',8)
    R(k,0,1240,W,H,'#8a6a4a'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#6a4a30',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def sepya(k,a=.18): R(k,0,0,W,H,'#a8783a') if False else k.c.drawRect(skia.Rect(0,0,W,H),k.boya('#a8783a',a))
def f_kasaba(k):
    [R(k,0,i*110,W,i*110+110,('#9fd3f0','#a9d8f1','#b3ddf2','#bde2f3','#c7e7f4','#d1ecf5','#dbf0f6','#e4f4f7')[i]) for i in range(8)]
    r=np.random.default_rng(8); x=-20
    while x<W: w=r.uniform(170,240); h=r.uniform(260,420); bina(k,x,1100,w,h,*[('#d8a878','#c08a5a'),('#c8ccd8','#aab0c0'),('#e8c8a0','#d0a878')][r.integers(0,3)],r=r); x+=w+14
    R(k,0,1100,W,H,'#b8bcc8'); k.nokta((0,1100,W,H),18,lambda a,b:.25,'#989cac',.8); k.cizgi([(0,1100),(W,1100)],10,.9,.9)
def parsomen(k,x,y,s=1.,ac=0):
    q=k.c; q.save(); q.translate(x,y); q.rotate(ac); q.scale(s,s); kutu(k,-220,-150,220,150,'#f4e4c0',None,8)
    daire(k,-220,0,40,'#d8c090',6); daire(k,220,0,40,'#d8c090',6); k.yaz('We the People',0,-50,52,'#4a2a18',0); [k.cizgi([(-170,10+j*34),(170,10+j*34)],5,.5,.5,c='#8a6a4a',ham=True) for j in range(4)]; q.restore()
def el_tabela2(yazi,c='#fffdf5',ayna=False,b=70):
    def f(k):
        ayna and k.c.scale(-1,1); w=max(170,len(yazi)*b*.36); k.cizgi([(0,0),(0,-330)],16,.9,.9,c='#8a5a30'); kutu(k,-w,-560,w,-330,c,None,12); k.yaz(yazi,0,-415,b,'#c9281e',0)
    return f
# ---------- sahneler ----------
def s1(k,t,L):  # tozlu kitabi ufluyor
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'arsiv',f_arsiv); masa2(k)
    kitap(k,540,1100,1.0,0,t); toz(k,560,1000,t)
    golge(k,860,1440,120); insan(k,'arsivci',860,1440,.46,dict(yon=-1,yaw=-.4,I=dict(agiz=.6,kas=.3),sag=(240,-160+20*math.sin(t*4)),sol=(-130,190)))
def s2(k,t,L):  # kitap aciliyor
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'arsiv',f_arsiv)
    kitap(k,540,980,1.2,1,t)
    z=min(1,max(0,(t-.6)/.3)); z>0 and (k.c.save(),k.c.translate(700,1080),k.c.rotate(-10),k.c.scale(z,z),k.cizgi([(-230,-60),(230,-60),(230,60),(-230,60),(-230,-60)],12,.9,.9,c='#c9281e',ham=True),k.yaz('PARTY: ILLEGAL',0,20,48,'#c9281e',0),k.c.restore())
def s3(k,t,L):  # kime karsi kullanilabilir: sira
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'sira',f_sira)
    for i,(ad,x) in enumerate((('vatandas1',180),('protestocu',420),('takimli',660),('vatandas2',900))):
        q=math.sin(t*3+i); golge(k,x,1440,100); insan(k,ad,x,1440,.42,dict(yaw=.15*q,I=dict(sok=.5,bakis=(.5*q,0)),sag=(140,-40),sol=(-120,190)))
    efekt(k,'WHO?',540,300,110,'#c9281e',t,-4)
def s4(k,t,L):  # 1954 senato 85-0
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'sen54',f_senato54)
    n=int(85*min(1,t/1.8)); k.yaz(f'YES {n}',400,420,70,'#5fd06a',0); k.yaz('NO 0',700,420,70,'#ff6a4a',0)
    for i,(ad,x) in enumerate((('sen54a',200),('sen54b',440),('sen54c',680),('senator',900))):
        q=math.sin(t*4+i); golge(k,x,1440,100); insan(k,ad,x,1440,.42,dict(yaw=.1,I=dict(gul=.4),sag=(60,-330+20*q),sol=(-120,190)))
    sepya(k); etiket(k,540,620,'AUGUST 1954',None,60,1,-3,'#f2e4c4')
def s5(k,t,L):  # 70 yil rafta
    kam(k,1.0+.08*t/L,cx=540,cy=700); fon(k,'depo',f_depo)
    yil=1954+int(72*min(1,t/L)); q=k.c; q.save(); q.translate(540,760); kitap(k,0,0,.6,0,t); q.restore()
    [k.cizgi([(300,300),(300+40*math.cos(a),300+40*math.sin(a))],3,.5,.5,c='#e8e0d0',ham=True) for a in np.linspace(0,math.pi/2,6)]
    kutu(k,380,1000,700,1180,'#fffdf5',None,10); kutu(k,380,1000,700,1060,'#c9281e',None,10); k.yaz(str(yil),540,1150,80,'#1c1c28',0)
    toz(k,540,660,t*.4,8)
def s6(k,t,L):  # kuba haritasi + memo
    kam(k,1.0+.1*t/L,cx=540,cy=900)
    if 'kuba' not in A.FON: q=Kagit(2); A._PK=harita_ciz(q,-80.0,20.2,28.6); A.FON['kuba']=q.y.makeImageSnapshot()
    k.c.drawImageRect(A.FON['kuba'],skia.Rect(0,0,W,H)); P=A._PK
    fx,fy=P(-81.6,27.6); cx,cy=P(-79.0,21.8); cy=min(cy,1250); etiket(k,fx,fy,'FLORIDA',None,52,1,-2,'#ffffff'); z=1+.12*max(0,math.sin(t*4)); k.c.save(); k.c.translate(cx,cy); k.c.scale(z,z); etiket(k,0,0,'CUBA',None,60,1,3,'#ffd0c8'); k.c.restore()
    u=min(1,t/1.2); x=-300+620*u
    
    q=k.c; q.save(); q.translate(x,700+14*math.sin(t*2)); q.rotate(-4+3*math.sin(t*1.5)); q.scale(.75,.75); kutu(k,-300,-220,300,220,'#fffdf5',None,10); k.yaz('MEMORANDUM',0,-140,56,'#1c1c28',0); k.yaz('TO: ATTORNEY GENERAL',0,-70,36,'#4a5060',0)
    [k.cizgi([(-240,-20+j*44),(240,-20+j*44)],6,.6,.6,c='#8a7a6a',ham=True) for j in range(4)]; k.yaz('ENFORCE: 1954 ACT',0,180,40,'#c9281e',0); q.restore()
def s7(k,t,L):  # destekciler: dusman hukumet icerde
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'kasaba',f_kasaba)
    golge(k,300,1440,130); insan(k,'kirmizi',300,1440,.5,dict(yaw=.5,I=dict(kizgin=.5,agiz=.4+.2*math.sin(t*5)),sag=(300,-200),sol=(-130,190)))
    x=820+10*math.sin(t*2); golge(k,x,1440,110); insan(k,'casus',x,1440,.46,dict(yon=-1,yaw=-.5,I=dict(bakis=(.8,0),kas=.6),sag=(120,-180),sol=(140,-170)))
    kutu(k,x-130,1040,x+30,1210,'#f4f0e4',None,6); k.yaz('NEWS',x-50,1090,34,'#1c1c28',0); [k.cizgi([(x-110,1120+j*24),(x+10,1120+j*24)],4,.5,.5,c='#8a8a90',ham=True) for j in range(3)]
    etiket(k,540,560,'FOR DECADES',None,60,1,-3,'#ffd0c8')
def s8(k,t,L):  # isim yok: herkese uzanabilir
    kam(k,1.0+.05*t/L,cx=540,cy=900); fon(k,'kasaba',f_kasaba)
    for i,(ad,x) in enumerate((('vatandas1',160),('vatandas2',380),('protestocu',700),('takimli',920))):
        golge(k,x,1440,90); insan(k,ad,x,1440,.36,dict(yaw=.3*((i%2)*2-1),I=dict(sok=.5),sag=(160,-80),sol=(-120,190)))
    q=k.c; q.save(); q.translate(540,620); kutu(k,-280,-200,280,200,'#fffdf5',None,10); k.yaz('NAMES:',-120,-100,56,'#1c1c28',0); k.cizgi([(0,-110),(230,-110)],7,.9,.9,ham=True); k.yaz('_____',0,30,70,'#8a8a90',0); q.restore()
    gx=540+200*math.sin(t*2); daire(k,gx,660,80,None,14) if False else (k.c.drawCircle(gx,660,80,k.boya('#bfe3f2',.5)),k.cizgi([(gx+56,716),(gx+140,800)],22,.9,.9,ham=True))
def s9(k,t,L):  # sag: ulusal guvenlik
    kam(k,1.0+.05*t/L,cx=540,cy=1000); R(k,0,0,W,H,'#c9281e'); k.nokta((0,0,W,H),22,lambda x,y:.22,'#8a1a14',.6); R(k,0,1250,W,H,'#5a2a2a'); k.nokta((0,1250,W,H),18,lambda a,b:.3,'#3a1a1a',.8)
    q=math.sin(t*4); golge(k,540,1440,150); insan(k,'kirmizi',540,1440,.56,dict(yaw=.2,I=dict(gul=.5,agiz=.4+.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela2('SECURITY')))
def s10(k,t,L):  # sol: McCarthy 2
    kam(k,1.0+.05*t/L,cx=540,cy=1000); R(k,0,0,W,H,'#2f5fb8'); k.nokta((0,0,W,H),22,lambda x,y:.22,'#1f4590',.6); R(k,0,1250,W,H,'#1f2a4a'); k.nokta((0,1250,W,H),18,lambda a,b:.3,'#141c34',.8)
    q=math.sin(t*4); golge(k,540,1440,150); insan(k,'mavi',540,1440,.56,dict(yon=-1,yaw=-.2,I=dict(kizgin=.6,agiz=.4+.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela2('McCARTHY 2','#fffdf5',True)))
def s11(k,t,L):  # ikisi de ayni anayasayi
    kam(k,1.02,cx=540,cy=1000); R(k,0,0,W/2,H,'#c9281e'); R(k,W/2,0,W,H,'#2f5fb8'); R(k,0,1250,W,H,'#3a2a3a'); k.cizgi([(W/2,0),(W/2,1250)],12,.9,.9)
    d=24*math.sin(t*5)
    golge(k,260+d,1440,130); insan(k,'kirmizi',260+d,1440,.5,dict(yaw=.5,I=dict(kizgin=.6,agiz=.4),sag=(300,-140),sol=(280,-110)))
    golge(k,820+d,1440,130); insan(k,'mavi',820+d,1440,.5,dict(yon=-1,yaw=-.5,I=dict(kizgin=.6,agiz=.4),sag=(300,-140),sol=(280,-110)))
    parsomen(k,540+d,1060,.8,3*math.sin(t*5))
def s12(k,t,L):  # geri getirir misin
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'sira',f_sira); masa2(k)
    kitap(k,540,1100,1.0,0,t)
    etiket(k,280,700,'BRING IT BACK',None,52,1,-5,'#ffd0c8'); etiket(k,800,700,'KEEP IT SHELVED',None,52,1,5,'#bfe3f2'); efekt(k,'?',540,480,180,'#ffffff',t,4)
SB=[(s1,0),(s2,B("It's")),(s3,B('So')),(s4,B('Back')),(s5,B('Then')),(s6,B('Now')),(s7,B('Supporters')),(s8,B('Critics')),(s9,B('The')),(s10,B('The',1)),(s11,B('And')),(s12,B('Would'))]
if __name__=='__main__': calis(SB)
