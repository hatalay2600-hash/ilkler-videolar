"""Facebook gun 14 EN-1: Canada car tariffs 25 -> 35% (kapisma, Halit kosede YOK). python3 film_tarife.py dene 1 1"""
from motor import *
import insan as I
from kapis_en import *
from yol_cizim import araba2, tabela, deniz, f_gunduz, cuval, belge
def _k(n,b,**a): I.KADRO[n]=dict(I.KADRO[b],**a)
_k('ithalatci','mudur',sac='yatik',srenk='#3a2418',isik='#8a6a5a',gozluk=1,biyik=0,renk=('#3a4a3a','#263226'))
_k('bayi','genc27',sac='kisa',srenk='#2a1c18',isik='#7a5a45',kazakr=('#e8a020','#b07810'),pant='#2a2a3a')
_k('alici','kadin',sac='dalga',srenk='#6b3a1c',isik='#c98350',kazakr=('#8a3a6a','#5f2248'),pant='#2a2a3a')
_k('fabrikaci','isci',sac='kasket',kasket=('#2f6fa8','#1f4f80','#143860'),srenk='#5a3218',isik='#b87a45',sakal=0,biyik=1)
ayar('tarife',['35','25','ZERO','THREE','MILLION','FLAG','AMERICA?'],dil='en',halit=False)
def B(s_,n=0): return [w[1] for w in A.KW if w[0].strip('.,?!:')==s_][n]
def akcaagac(k,x,y,s=1.,c='#d62a1e'):
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s)
    P=[(0,-100),(18,-60),(50,-72),(40,-30),(80,-40),(70,-10),(96,0),(30,30),(36,60),(6,50),(6,90),(-6,90),(-6,50),(-36,60),(-30,30),(-96,0),(-70,-10),(-80,-40),(-40,-30),(-50,-72),(-18,-60)]
    k.dol(P,c,ham=True); k.cizgi(P+[P[0]],6,.9,.9,ham=True); q.restore()
def bayrak_ca(k,x,y,s=1.,t=0):
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s); k.cizgi([(0,0),(0,-420)],12,.9,.9,c='#8a8a96',ham=True)
    w=lambda u:12*math.sin(t*4+u*3); P=[(0,-420),(300,-420+w(1)),(300,-250+w(1)),(0,-250)]
    k.dol(P,'#ffffff',ham=True); k.dol([(0,-420),(75,-420+w(.25)),(75,-250+w(.25)),(0,-250)],'#d62a1e',ham=True); k.dol([(225,-420+w(.75)),(300,-420+w(1)),(300,-250+w(1)),(225,-250+w(.75))],'#d62a1e',ham=True)
    akcaagac(k,150,-335+w(.5),.7); k.cizgi(P+[P[0]],8,.9,.9,ham=True); q.restore()
def bayrak_us(k,x,y,w=260,h=160):
    for i in range(7): R(k,x,y+i*h/7,x+w,y+(i+1)*h/7,'#c9281e' if i%2==0 else '#ffffff')
    R(k,x,y,x+w*.42,y+h*4/7,'#2b4a8a'); [k.c.drawCircle(x+14+c*22,y+12+r*18,4,k.boya('#ffffff')) for r in range(5) for c in range(5)]
    k.cizgi([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],7,.9,.9,ham=True)
def fiyat_etiketi(k,x,y,yazi,s=1.,ac=-6,c='#ffde3a'):
    q=k.c; q.save(); q.translate(x,y); q.rotate(ac); q.scale(s,s); P=[(-150,-60),(110,-60),(160,0),(110,60),(-150,60)]
    k.dol(P,c,ham=True); k.cizgi(P+[P[0]],9,.9,.9,ham=True); k.c.drawCircle(120,0,12,k.boya(k.mur)); k.yaz(yazi,-20,24,64,'#c9281e',0); q.restore()
def f_gece_sehir(k):
    [R(k,0,i*110,W,i*110+110,('#101a38','#15214a','#1b295a','#22326a','#2a3b78','#334584','#3c4f90','#46599a','#5063a2','#5a6caa','#6475b0','#6e7eb6')[i]) for i in range(12)]
    r=np.random.default_rng(3); x=-30
    while x<W: w=r.uniform(130,200); h=r.uniform(420,820); bina(k,x,1240,w,h,*[('#2a3a60','#22304f'),('#34446c','#2a385a')][r.integers(0,2)],r=r); x+=w+8
    R(k,0,1240,W,H,'#3a3f4c'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#2a2e38',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def havaifisek(k,x,y,t,c,r=130):
    u=(t%2.2)/2.2; a=max(0,1-u)*.9; rr=r*min(1,u*2.5)
    for i in range(14): an=i*2*math.pi/14; k.cizgi([(x+rr*.4*math.cos(an),y+rr*.4*math.sin(an)),(x+rr*math.cos(an),y+rr*math.sin(an))],7,.2,.2,c=c,ham=True) if a>.05 else None
def f_sinir(k):
    f_gunduz(k); R(k,0,1060,W,H,'#6a7080'); k.nokta((0,1060,W,H),18,lambda a,b:.3,'#4a5060',.8); k.cizgi([(0,1060),(W,1060)],10,.9,.9)
    [k.dol([(x,1300),(x+120,1300),(x+120,1322),(x,1322)],'#ffffff',ham=True) for x in range(20,W,240)]
    kutu(k,380,560,700,1060,'#d8dde6','#b8c0cc',10); kutu(k,330,520,750,580,'#2b4a8a',None,10); k.yaz('U.S. BORDER',540,565,40,'#ffffff',0)
def tasiyici(k,x,y,s=1.,t=0):
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s)
    kutu(k,-420,-60,260,-30,'#5a606e',None,8); kutu(k,-420,-260,260,-240,'#5a606e',None,8)
    for i,xx in enumerate((-300,-60,160)): araba2(k,xx,-60,.6,[('#ffffff','#b0b8c8'),('#c9281e','#8a1a14'),('#2f6fa8','#1f4f80')][i],t)
    for i,xx in enumerate((-260,20)): araba2(k,xx,-260,.6,[('#e8e0d0','#b0a890'),('#2a2a3a','#14141c')][i],t)
    kutu(k,260,-230,420,-20,'#c9281e','#8a1a14',10); kutu(k,300,-210,400,-130,'#cfe8f0',None,8)
    for wx in(-360,-200,340): daire(k,wx,-14,36,'#23232b',4); daire(k,wx,-14,16,'#c8c8d0',3)
    q.restore()
def f_fabrika_ca(k):
    R(k,0,0,W,H,'#dfe4ea'); k.nokta((0,0,W,1240),20,lambda x,y:.12,'#b8c0cc',.6)
    for x in range(0,W,180): k.dol([(x,260),(x+90,180),(x+180,260)],'#b8c0cc',ham=True); k.cizgi([(x,260),(x+90,180),(x+180,260)],8,.9,.9,ham=True)
    R(k,0,260,W,300,'#9aa4b2'); [kutu(k,x,360,x+120,520,'#bfe3f2',None,8) for x in range(60,W,200)]
    R(k,0,1060,W,H,'#8a909a'); k.nokta((0,1060,W,H),18,lambda a,b:.3,'#5a606a',.8); k.cizgi([(0,1060),(W,1060)],10,.9,.9)
    kutu(k,-20,1000,W+20,1060,'#3a3f4c',None,8); [k.c.drawCircle(x,1030,14,k.boya('#8a909a')) for x in range(20,W,80)]
def f_bayi(k):
    R(k,0,0,W,H,'#f4f1ea'); k.nokta((0,0,W,1240),22,lambda x,y:.1,'#d8d0c0',.6)
    kutu(k,0,140,W,260,'#2f6fa8',None,10); k.yaz('AUTO DEALER',W/2,220,72,'#ffffff',24)
    for x in range(60,W,240): kutu(k,x,340,x+180,900,'#bfe3f2','#a8d4ea',8)
    [k.cizgi([(x,300),(x+60,260),(x+120,300)],5,.9,.9,c=c,ham=True) for x,c in zip(range(40,W,140),('#e8401e','#ffde3a','#2f6fa8','#5fd06a','#e8401e','#ffde3a','#2f6fa8','#5fd06a'))]
    R(k,0,1150,W,H,'#c8ccd4'); k.nokta((0,1150,W,H),18,lambda a,b:.25,'#a8acb8',.8); k.cizgi([(0,1150),(W,1150)],10,.9,.9)
def beyaz_saray(k,x,y,s=1.):
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s)
    kutu(k,-420,-300,420,0,'#f4f4f0','#dcdcd4',10); kutu(k,-160,-360,160,-300,'#f4f4f0',None,8); k.dol([(-180,-360),(0,-440),(180,-360)],'#f4f4f0',ham=True); k.cizgi([(-180,-360),(0,-440),(180,-360),(-180,-360)],10,.9,.9,ham=True)
    [kutu(k,xx-14,-300,xx+14,0,'#ffffff',None,6) for xx in range(-140,160,56)]
    [kutu(k,xx,-250,xx+50,-170,'#9fb8d0',None,6) for xx in (-390,-320,-250,220,290,350)]
    bayrak_us(k,-40,-600,110,66); k.cizgi([(-40,-600),(-40,-440)],6,.9,.9,ham=True); q.restore()
def kamyonet(k,x,y,s=1.,c=('#2f6fa8','#1f4f80'),t=0):
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s)
    G=[(-220,-20),(-220,-110),(0,-110),(20,-180),(140,-180),(190,-110),(230,-100),(236,-20)]
    k.dol(G,c[0],ham=True); k.cizgi(G+[G[0]],10,.9,.9,ham=True); k.dol([(36,-114),(50,-168),(130,-168),(170,-114)],'#cfe8f0',ham=True)
    for wx in(-140,150): daire(k,wx,-14,40,'#23232b',4); daire(k,wx,-14,18,'#c8c8d0',3); k.cizgi([(wx,-14),(wx+16*math.cos(t*12),-14+16*math.sin(t*12))],5,.9,.9,ham=True)
    for i in range(3): kutu(k,-200+i*66,-180,-150+i*66,-112,'#c8a070',None,6); akcaagac(k,-175+i*66,-146,.22)
    q.restore()
# ---------- sahneler ----------
def s1(k,t,L):  # yilbasi gecesi, araba fiyati
    kam(k,1.0+.05*t/L,cx=540,cy=900); fon(k,'gece',f_gece_sehir)
    havaifisek(k,260,360,t,'#ffde3a'); havaifisek(k,760,300,t+1.1,'#ff6a9a'); havaifisek(k,540,520,t+.5,'#7adfff',100)
    k.yaz('2027',540,700,170,'#ffde3a',30)
    araba2(k,540,1400,1.6,('#ffffff','#b0b8c8'),0)
    fiyat_etiketi(k,760,1060,'$'+str(34000+int(3000*min(1,t/L)))[:2]+','+str(34000+int(3000*min(1,t/L)))[2:],.9,-8)
def s2(k,t,L):  # 25 -> 35
    kam(k,1.0+.04*t/L,cx=540,cy=900); fon(k,'sinir',f_sinir)
    tasiyici(k,-200+600*min(1,t/L),1290,.9,t); bayrak_ca(k,120,1060,.6,t)
    tabela(k,780,760,'CANADIAN CARS','25%','35%',t/L,.62,'#c9281e')
def s3(k,t,L):  # kim oder
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'bayi',f_bayi); araba2(k,540,1140,1.3,('#c9281e','#8a1a14'))
    for i,(ad,x) in enumerate((('ithalatci',210),('bayi',540),('alici',870))):
        q=math.sin(t*5+i*2); golge(k,x,1440,110); insan(k,ad,x,1440,.42,dict(yon=(1,1,-1)[i],yaw=(.4,.3,-.4)[i],I=dict(sok=.5,agiz=.3+.2*q),sag=(260,-120+30*q),sol=(-120,190)))
    efekt(k,'WHO PAYS?',540,520,100,'#ffde3a',t,-4)
def s4(k,t,L):  # kanadada uretilen
    kam(k,1.0+.05*t/L,cx=540,cy=900,dx=-30*min(1,t/L)); fon(k,'fabca',f_fabrika_ca)
    for i in range(4): xx=(-200+i*330+t*110)%1400-200; araba2(k,xx,1020,.7,[('#ffffff','#b0b8c8'),('#c9281e','#8a1a14'),('#2f6fa8','#1f4f80'),('#5fd06a','#3a9a4a')][i],0)
    for i,x in enumerate((260,820)):
        q=math.sin(t*4+i); golge(k,x,1440,110); insan(k,'fabrikaci',x,1440,.44,dict(yon=1 if i==0 else -1,yaw=.4 if i==0 else -.4,I=dict(gul=.5),sag=(200,-60+40*q),sol=(160,-40-30*q)))
    bayrak_ca(k,540,620,.45,t); etiket(k,540,180,'ONTARIO, CANADA',None,56,1,-2,'#ffffff')
def s5(k,t,L):  # toyota honda ucte iki
    kam(k,1.0+.05*t/L,cx=540,cy=900); R(k,0,0,W,H,'#1f2a44'); k.nokta((0,0,W,H),22,lambda x,y:.2,'#2a3a5a',.8)
    u=min(1,t/.9); cx,cy,r=540,560,230; k.c.drawCircle(cx,cy,r+10,k.boya(k.mur)); k.c.drawCircle(cx,cy,r,k.boya('#8a90a0'))
    P=[(cx,cy)]+[(cx+r*math.cos(-math.pi/2+a),cy+r*math.sin(-math.pi/2+a)) for a in np.linspace(0,2*math.pi*.75*u,40)]; k.dol(P,'#e8401e',ham=True)
    k.yaz('3/4',cx-60,cy+40,110,'#ffffff',26)
    R(k,0,1150,W,H,'#3a3f4c'); k.nokta((0,1150,W,H),18,lambda a,b:.3,'#2a2e38',.8)
    araba2(k,300,1300,1.05,('#ffffff','#b0b8c8'),t); araba2(k,790,1300,1.05,('#c9281e','#8a1a14'),t,yon=-1)
    etiket(k,300,1000,'RAV4',None,70,1,-4,'#ffde60'); etiket(k,790,1000,'CR-V',None,70,1,4,'#c8f0c0')
def s6(k,t,L):  # burada uret, vergi sifir
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'fabca',f_fabrika_ca)
    bayrak_us(k,700,300,300,180); etiket(k,840,500,'OHIO',None,60,1,-3,'#ffffff')
    q=math.sin(t*4); golge(k,380,1440,140); insan(k,'kirmizi',380,1440,.52,dict(yaw=.5,I=dict(gul=1,agiz=.4+.2*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela('BUILD HERE')))
    t>.8 and fiyat_etiketi(k,800,1150,'0%',1.1,-6,'#c8f0c0')
def s7(k,t,L):  # ithalatci oder, fatura asagi iner
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'sinir',f_sinir)
    X=[(200,'ithalatci'),(540,'bayi'),(880,'alici')]
    for i,(x,ad) in enumerate(X): golge(k,x,1440,110); insan(k,ad,x,1440,.42,dict(yaw=.4 if i<2 else -.4,yon=1 if i<2 else -1,I=dict(sok=.8,agiz=.3) if i==2 else dict(gul=.4),sag=(240,-80),sol=(-120,190)))
    u=min(1,t/L*1.3); x=200+680*u; y=1020-80*math.sin(u*math.pi*2)
    q=k.c; q.save(); q.translate(x,y); q.rotate(10*math.sin(t*6)); kutu(k,-80,-100,80,100,'#fffdf5',None,8); k.yaz('BILL',0,-40,40,'#c9281e',0); k.yaz('+35%',0,40,44,'#1c1c28',0); q.restore()
def s8(k,t,L):  # USMCA: yalniz amerikan olmayan parca
    kam(k,1.0+.05*t/L,cx=540,cy=900); R(k,0,0,W,H,'#e8eef4'); k.nokta((0,0,W,H),22,lambda x,y:.12,'#c0ccd8',.6)
    araba2(k,540,900,2.2,('#c8ccd8','#a0a8b8'),0)
    P=[(260,560,'US',True),(540,520,'US',True),(820,600,'US',True),(300,1080,'NON-US',False),(780,1090,'US',True)]
    for i,(x,y,s,ok) in enumerate(P):
        z=min(1,max(0,(t-.3*i)/.3));
        if z<=0: continue
        k.c.save(); k.c.translate(x,y); k.c.scale(z,z); kutu(k,-110 if ok else -150,-50,110 if ok else 150,50,'#c8f0c0' if ok else '#ffd0c8',None,9); k.yaz(s if ok else 'NON-US $',-20 if ok else 0,18,44,'#2f6f3a' if ok else '#c9281e',0); ok and k.cizgi([(30,0),(48,20),(80,-24)],9,.9,.9,c='#2f6f3a',ham=True); k.c.restore()
    R(k,0,1200,W,H,'#b8c0cc'); k.nokta((0,1200,W,H),18,lambda a,b:.25,'#98a0ac',.8); etiket(k,540,300,'TAX ONLY ON NON-US PARTS',None,52,1,-2,'#ffde60')
def s9(k,t,L):  # 1 milyon amerikan isci
    kam(k,1.0+.05*t/L,cx=540,cy=900); fon(k,'sehir',f_sehir)
    for j,yy in enumerate((1180,1320,1460)):
        for i in range(6 if j<2 else 4):
            x=90+i*(180 if j<2 else 240)+(60 if j==1 else 0); q=math.sin(t*4+i+j)
            insan(k,['fabrikaci','iscien','kirmizi','mavi'][(i+j)%4],x,yy,.26+.05*j,dict(yaw=.2*((i%3)-1),I=dict(kir=.4,agiz=.2),sag=(160,-200+30*q) if (i+j)%2 else (-60,160),sol=(-120,160)))
    n=int(1_000_000*min(1,t/1.5)); k.yaz(f'{n:,}',540,380,130,'#c9281e',30); k.yaz('U.S. WORKERS',540,480,64,'#ffffff',18)
def s10(k,t,L):  # beyaz saray
    kam(k,1.0+.05*t/L,cx=540,cy=900); f_gunduz(k); R(k,0,1060,W,H,'#6fae5a'); k.nokta((0,1060,W,H),18,lambda a,b:.2,'#4f8a40',.8)
    R(k,0,1060,W,H,'#c8c0b0'); k.nokta((0,1060,W,H),18,lambda a,b:.25,'#a89f8c',.8)
    beyaz_saray(k,540,1060,1.0)
    z=min(1,t/.5); k.c.save(); k.c.translate(540,440); k.c.scale(z,z); P=[(-330,-110),(330,-110),(330,90),(60,90),(0,170),(-20,90),(-330,90)]; k.dol(P,'#ffffff',ham=True); k.cizgi(P+[P[0]],10,.9,.9,ham=True); k.yaz('"RIPPING US OFF!"',0,16,60,'#c9281e',0); k.c.restore()
def s11(k,t,L):  # sag: isciyi koruyoruz
    kam(k,1.0+.05*t/L,cx=540,cy=1000); R(k,0,0,W/2+120,H,'#c9281e'); R(k,W/2+120,0,W,H,'#8a1a14'); k.nokta((0,0,W,H),22,lambda x,y:.22,'#6a1010',.6)
    R(k,0,1250,W,H,'#5a2a2a'); k.nokta((0,1250,W,H),18,lambda a,b:.3,'#3a1a1a',.8)
    q=math.sin(t*4); golge(k,420,1440,150); insan(k,'kirmizi',420,1440,.56,dict(yaw=.4,I=dict(gul=.8,agiz=.4+.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela('PROTECT WORKERS')))
    golge(k,820,1440,110); insan(k,'fabrikaci',820,1440,.44,dict(yon=-1,yaw=-.4,I=dict(gul=.6),sag=(200,-280+30*q),sol=(-120,190)))
def el_tabela_bayrak(k):
    k.c.scale(-1,1); k.cizgi([(0,0),(0,-330)],16,.9,.9,c='#8a5a30'); kutu(k,-220,-600,220,-330,'#fffdf5',None,12); bayrak_us(k,-200,-580,140,90); k.yaz('TAX',70,-420,110,'#c9281e',0); k.yaz('with a flag',0,-350,40,'#1c1c28',0)
def s12(k,t,L):  # sol: bayrakli vergi
    kam(k,1.0+.05*t/L,cx=540,cy=1000); R(k,0,0,W/2-120,H,'#1f4590'); R(k,W/2-120,0,W,H,'#2f5fb8'); k.nokta((0,0,W,H),22,lambda x,y:.22,'#163570',.6)
    R(k,0,1250,W,H,'#1f2a4a'); k.nokta((0,1250,W,H),18,lambda a,b:.3,'#141c34',.8)
    q=math.sin(t*4); golge(k,640,1440,150); insan(k,'mavi',640,1440,.56,dict(yon=-1,yaw=-.4,I=dict(kizgin=.5,agiz=.4+.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela_bayrak))
    golge(k,250,1440,110); insan(k,'alici',250,1440,.44,dict(yaw=.4,I=dict(sok=.6),sag=(180,-60),sol=(-120,190)),on=elde(lambda kk:fiyat_etiketi(kk,60,0,'+$',.55,-5)))
def s13(k,t,L):  # ikisi de kanada parcali kamyonet suruyor
    kam(k,1.0,cx=540,cy=900); f_gunduz(k); R(k,0,1000,W,H,'#6a7080'); k.nokta((0,1000,W,H),18,lambda a,b:.3,'#4a5060',.8); k.cizgi([(0,1000),(W,1000)],10,.9,.9)
    [k.dol([(x-(t*300)%240,1230),(x+120-(t*300)%240,1230),(x+120-(t*300)%240,1252),(x-(t*300)%240,1252)],'#ffffff',ham=True) for x in range(0,W+240,240)]
    kamyonet(k,300,1160,1.1,('#c9281e','#8a1a14'),t); kamyonet(k,780,1400,1.1,('#2f5fb8','#1f4590'),t)
    etiket(k,300,820,'RIGHT',None,60,1,-4,'#ffd0c8'); etiket(k,780,1060,'LEFT',None,60,1,4,'#bfe3f2'); akcaagac(k,540,520,1.3+.08*math.sin(t*5))
def s14(k,t,L):  # amerikan arabasina daha fazla oder misin
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'bayi',f_bayi)
    araba2(k,280,1140,.95,('#ffffff','#b0b8c8')); araba2(k,800,1140,.95,('#c9281e','#8a1a14'),yon=-1)
    fiyat_etiketi(k,280,860,'MADE IN USA',.7,-5,'#c8f0c0'); fiyat_etiketi(k,800,860,'IMPORTED',.7,5,'#ffd0c8')
    q=math.sin(t*3); golge(k,540,1440,130); insan(k,'alici',540,1440,.5,dict(yaw=.1*q,I=dict(bakis=(.6*q,-.3),kas=.6,agiz=.2),sag=(80,-300+20*q),sol=(-130,190)))
    efekt(k,'?',540,500,200,'#1c1c28',t,4)
SB=[(s1,0),(s2,B('Tariffs')),(s3,B('So')),(s4,B('Start')),(s5,B('Toyota')),(s6,B('One')),(s7,B('The')),(s8,B('Cars')),(s9,B("Canada's",1)),(s10,B('The',1)),(s11,B('The',2)),(s12,B('The',3)),(s13,B('And')),(s14,B('Would'))]
if __name__=='__main__': calis(SB)
