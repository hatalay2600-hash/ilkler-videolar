"""Leo & Biscuit: Biscuit'in dogum gunu, harfler kelime kurar (cocuk cizgi roman). YON=yatay python3 film_dogum.py dene 0.6 1"""
from leo_dogum import *
import json
S_=json.load(open(f'{YER}/dogum/satirlar.json'))
A.d='dogum'; A.KW=json.load(open(f'{YER}/dogum/kelime.json')); A.SURE=S_[-1]['son']+1.4; A.FIL=['','','']; A.FON={}; A.h={}; A.halit=False; A.HT=99; A.HX=0
A.sari={'CAKE','HAT','DRUM','STAR','BED','BISCUIT','BIRTHDAY'}
T=lambda i:S_[i]['bas']; E=lambda i:S_[i]['son']
def bul(m,bas=0): return next(i for i,s in enumerate(S_) if i>=bas and s['metin'].startswith(m))
gk=lambda k,x,y,w:golge(k,x,y,w,.28)
def kamA(k,z,cx,Y,ek):
    z=max(1.,z); h=1333.4/z; cx=min(max(cx,h),W-h); ek=min(max(ek,1690-z*(H-Y)),190+z*Y)
    k.c.translate(W/2,ek); k.c.scale(z,z); k.c.translate(-cx,-Y)
def ag(Ta,kim,g=.6):
    for s in S_:
        if s['bas']-.02<=Ta<=s['son'] and (s['kim']==kim or (s['kim']=='C' and kim not in('HA','Y'))): return g*(.35+.65*abs(q(Ta*11.3+len(kim))))
    return 0.
def adim(t,h=3.4,g=56): f=(t*h)%1; u=lambda p:(lambda z:(g*(1-4*z),0) if z<.5 else (g*(-1+4*(z-.5)),52*math.sin(math.pi*(z-.5)*2)))((f+p)%1); return u(0),u(.5)
KIM={'leo':'L','anne':'A','rosie':'R','sam':'S','toby':'T','hana':'H','daisy':'D','max':'M'}
def kisi(k,ad,x,y,s,t,Ta,**P):
    I=dict(gul=1,agiz=ag(Ta,KIM[ad]),kas=.6,bakis=P.pop('bak',(.5,0))); I.update(P.pop('I',{})); gk(k,x,y-10,150*s); minik(k,ad,x,y,s,dict(P,I=I),t)
leo=lambda k,x,y,s,t,Ta,**P: kisi(k,'leo',x,y,s,t,Ta,**P)
def kopek(k,x,y,s,t,Ta,sapkali=None,**P):
    gk(k,x,y-20,160*s); biscuit(k,x,y,s,P,t)
    sp=Ta>T(bul('Party hats'))+.4 if sapkali is None else sapkali
    if sp: sx=s*P.get('yon',1); z=P.get('zip',0); sapka(k,x+70*sx,y-z-400*s,.75*s,18*(1 if sx>0 else -1)+P.get('egik',0),'#7fe0ff','#ff5c8a')
def kon(k,t,n=26,y0=-80):
    for i in range(n):
        x=(i*263.7)%W; y=y0+((t*170+i*137)%1500); a=t*2+i; c=k.c; c.save(); c.translate(x+30*q(t*1.5+i),y); c.rotate(math.degrees(a)%360); k.dol([(-14,-8),(14,-8),(14,8),(-14,8)],('#ff5c8a','#ffe03a','#7fe0ff','#7ed957','#b57bff','#ff8a3c')[i%6],ham=True); c.restore()
def notalar(k,t,x,y,n=3):
    for i in range(n):
        u=((t*.8+i/n)%1); X=x+60*q(t*2+i*2)+i*60-60; Y=y-u*300
        if u<.9: c=k.c; c.save(); c.translate(X,Y); c.rotate(10*q(t*3+i)); k.c.drawCircle(0,0,22,k.boya(k.mur)); k.c.drawCircle(0,0,13,k.boya(('#ff5c8a','#3f9fff','#ffe03a')[i%3])); k.cizgi([(16,0),(16,-70),(46,-56)],10,.9,.9,ham=True); c.restore()
def soru(k,x,y,t,b=150): z=min(1.1,yay(t,0,2.5,6)); z>.05 and k.yaz('?',x,y+10*q(t*4),b*z,'#ffe03a',b*.2,ac=10*q(t*3))
def uyu(k,x,y,t): [k.yaz('Z',x+60*i,y-50*i-20*q(t*2+i),60+18*i,'#ffffff',12,ac=-10) for i in range(3)]
# ===== SAHNELER =====
def s_uyan(k,t,L,Ta):   # 0: Leo odaya kosar, eski minderde uyuyan Biscuit ziplar uyanir
    kamA(k,1.35-.1*t/L,1500,1560,1500); fon(k,'oda',f_oda); u=S(.9,1.2,t)
    Mi=[(1750,1600),(1780,1540),(2150,1540),(2180,1600)]; k.dol(Mi,'#c9b8d8'); k.cizgi(Mi,12,kapali=True); [k.cizgi([(1790+i*70,1560),(1810+i*70,1590)],7,.5,.5,c='#a897b8') for i in range(5)]
    kopek(k,1960,1590-180*math.sin(math.pi*min(1,max(0,(t-.9)/.5))),1.05,t,Ta,sapkali=False,poz='otur' if t<.9 else None,egik=-20*(1-u),ez=1-.08*(1-u),kulak=u,I=dict(goz=.08 if t<.9 else 1,saskin=u>0,dil=1.2*u))
    t<.9 and uyu(k,2100,1150,t); t>.9 and efekt(k,'BOING!',1960,1020,110,'#ffe03a',t-.9,6)
    X=900+500*S(0,.8,t); a1,a2=adim(t); leo(k,X,1590,1.15,t,Ta,yaw=.5,aysol=a1 if t<.8 else (0,0),aysag=a2 if t<.8 else (0,0),zip=abs(q(t*10))*40 if t<.8 else 50*S(.8,1.1,t)*(1-S(1.2,1.6,t)),sol=(-270,-170),sag=(270,-170),bak=(.9,0),I=dict(agiz=ag(Ta,'L'),gul=1))
    [yildiz(k,1150+200*i,760-50*i+20*q(t*4+i),40,('#ffe03a','#ff8ab8','#7fe0ff')[i],t*2+i) for i in range(3)]

KIDS=[('rosie',-1),('toby',1),('sam',-1),('hana',1),('daisy',-1),('max',1)]
def sapkali_mi(Ta): return Ta>T(bul('Party hats'))+.3
def cocuklar(k,t,Ta,xs,y=1620,s=.9,dans=0,bak=None,sapka_=None,ust=None):
    "alti arkadas; dans 0..1; sapka_ parti sapkasi"
    b=t*(132/60)*math.pi; sp=sapkali_mi(Ta) if sapka_ is None else sapka_
    for j,((ad,_),x) in enumerate(zip(KIDS,xs)):
        zz=abs(q(b+j)); sw=q(b+j); z=dans*60*zz
        P=dict(zip=z,don=dans*8*sw,sol=(-220,-120-60*sw*dans) if dans else (-150,140),sag=(220,-120+60*sw*dans) if dans else (150,140),bak=bak or ((1 if x<W/2 else -1)*.5,-.1),I=dict(mutlu=dans>0 and zz>.6))
        if ust: P.update(ust(j,ad))
        kisi(k,ad,x,y,s,t,Ta,**P)
        sp and sapka(k,x+10*s,y-P.get('zip',0)-640*s*KISI[ad]['boy'],.62*s,-10+6*sw,('#ff5c8a','#7fe0ff','#ffe03a','#7ed957','#b57bff','#ff8a3c')[j],'#ffffff')
def leo_sapka(k,x,y,s,Ta,zip=0): sapkali_mi(Ta) and sapka(k,x+10*s,y-zip-650*s,.62*s,-8,'#ff5c4a','#ffe03a')
def burst_fon(ad,c0,c1): return lambda k: isin(k,W/2,1000,c0,c1,28,'#ffffff',1300)
def kon_hafif(k,t): kon(k,t,14)
def zemin_halka(k,c1='#fff3b8',c2='#ff9fc4'):
    k.c.save(); k.c.translate(W/2,1640); k.c.scale(1,.22); [k.c.drawCircle(0,0,r_,k.boya(cc)) for r_,cc in((1500,k.mur),(1480,c2),(1200,c1),(900,c2))]; k.c.restore()
def harf_yer(n,i,ar=330): return W/2+(i-(n-1)/2)*ar
def harf_dizisi(k,t,Ta,kel,ilk,s=1.05,y=1600,sarki=None):
    "kel harfleri kendi satir zamaninda yukaridan zipzip iner; konusan harf zipler ve agzi acilir. sarki: hecelenen satirin indeksi"
    n=len(kel)
    for i,h in enumerate(kel):
        a=T(ilk+i); u=S(a-.35,a,Ta); x=harf_yer(n,i)
        if Ta<a-.35: continue
        dus=y-900*(1-u)**2; konus=a<=Ta<=E(ilk+i)+.1; zz=0
        if sarki is not None:
            a2=T(sarki); d=(E(sarki)-a2)*.55/n; konus=konus or (a2+i*d<=Ta<a2+(i+1)*d); zz=60*abs(q((Ta-a2)*7)) if a2<=Ta<=E(sarki) else 0
        e=math.exp(-max(0,Ta-a)*7)*(Ta>=a); harf(k,h,x,dus-(80 if konus else 0)*abs(q((Ta-a)*8))-zz,s,dict(ez=1-.22*e,kol=1 if konus else 0,I=dict(agiz=.7*abs(q(Ta*12)) if konus else 0,mutlu=not konus and Ta>a+.6,saskin=u<1)),t)
        u<1 and None; e>.3 and efekt(k,'BOING!',x,y-560,70,'#ffffff',Ta-a,-6)
def s_halit1(k,t,L,Ta):   # Leo Biscuit'i salona getirir, arkadaslar "surprise" der gibi zipler
    kamA(k,1.05+.05*t/L,1000+500*S(0,L,t),1620,1460); fon(k,'salon',f_salon); a1,a2=adim(t,2.6,44)
    cocuklar(k,t,Ta,[1500,1800,2100,2400,1250,2600],dans=S(.8,1.4,t)*.6); hediye(k,500,1640,300,240)
    X=300+700*S(0,2.4,t); kopek(k,X-300,1640,.95,t,Ta,sapkali=False,yuru=1,zip=abs(q(t*10))*20,I=dict(bakis=(.8,-.2),saskin=t>1.2,dil=1))
    leo(k,X,1620,1.0,t,Ta,yaw=.6,aysol=a1,aysag=a2,zip=abs(q(t*7.8))*16,sol=(-160,60),sag=(240,-150),bak=(.9,-.1))
    t>1.2 and kon(k,t-1.2,18); t>1.1 and efekt(k,'YAY!',1800,760,120,'#ff5c8a',t-1.1,-6)
def s_harf_kutu(k,t,L,Ta):   # oyuncak kutusundaki harf bloklari uyanir, kafalarini cikarir
    kamA(k,1.4,1450,1640,1560); fon(k,'salon',f_salon); X=1250
    for i,h in enumerate('CAKES'):
        u=S(.2+i*.15,.6+i*.15,t); x=X-400+i*200; harf(k,h,x,1560-190*u+14*q(t*5+i),.62,dict(I=dict(saskin=u<1,mutlu=u>=1),kol=u),t)
    kutu(k,X-520,1380,X+520,1700,'#ff8a3c','#e0662a',16); k.dol([(X-540,1370),(X+540,1370),(X+540,1430),(X-540,1430)],'#ffe03a',ham=True); k.cizgi([(X-540,1370),(X+540,1370),(X+540,1430),(X-540,1430),(X-540,1370)],14,.9,.9,ham=True); k.yaz('ABC',X,1560,110,'#ffffff',20)
    leo(k,2150,1640,1.0,t,Ta,yaw=-.5,sol=(-230,-60),sag=(150,140),bak=(-.9,0),I=dict(saskin=1,agiz=ag(Ta,'L')))
def s_soru(k,t,L,Ta):   # merak sorusu: buyuk mavi hediye kutusu, Biscuit koklar
    kamA(k,1.7+.1*t/L,700,1640,1620); fon(k,'salon',f_salon); b=q(t*3)
    hediye(k,650,1640,420,340,'#3f9fff','#ffe03a',0,t); kopek(k,1080,1660,1.1,t,Ta,sapkali=False,yon=-1,egik=10*b,kulak=.4,I=dict(bakis=(-.6,.1),saskin=1))
    soru(k,650,1050,t-.3,170); soru(k,430,1150,t-1,110)
def s_ara(k,t,L,Ta):   # muzik girisi: genis salon, herkes el sallar
    kamA(k,1.0,W/2,1620,1440); fon(k,'salon',f_salon); sw=q(t*7)
    cocuklar(k,t,Ta,[500,780,1700,1980,2260,2520],ust=lambda j,ad:dict(sag=(230,-250+40*q(t*7+j)),sol=(-150,140)))
    leo(k,1100,1630,1.0,t,Ta,sol=(-230,-150),sag=(230,-150),zip=30*abs(q(t*5)),I=dict(mutlu=1)); kopek(k,1400,1660,.9,t,Ta,sapkali=False,poz='otur',salla=1,I=dict(mutlu=1)); hediye(k,220,1700,260,200)
def s_sarki1(k,t,L,Ta):   # Letters letters: Leo soyler, harfler etrafinda ziplar
    kamA(k,1.4,1330,1620,1560); fon(k,'b1',burst_fon('b1','#ffd84a','#ffb03a')); zemin_halka(k); b=t*(132/60)*math.pi
    for i,h in enumerate('ABCDEHKMRSTU'): a=i/12*6.283+t*.7; harf(k,h,1330+720*math.cos(a),1380+260*math.sin(a)-60*abs(q(b+i)),.34,dict(I=dict(mutlu=1)),t)
    leo(k,1330,1640,1.2,t,Ta,zip=60*abs(q(b)),don=6*q(b),sol=(-260,-160),sag=(260,-160),I=dict(agiz=ag(Ta,'L'))); notalar(k,t,1750,900)
def s_sarki2(k,t,L,Ta):
    kamA(k,1.0,W/2,1620,1440); fon(k,'salon',f_salon); b=t*(132/60)*math.pi
    cocuklar(k,t,Ta,[330,610,890,1770,2050,2330],s=.82,dans=1); leo(k,1330,1630,1.05,t,Ta,zip=60*abs(q(b)),sol=(-235,-110-60*q(b)),sag=(235,-110+60*q(b)),don=8*q(b),I=dict(mutlu=1))
    for i,h in enumerate('ABC'): harf(k,h,1130+i*200,1200-80*abs(q(b+i)),.35,dict(I=dict(mutlu=1,agiz=ag(Ta,'C',.4))),t)
    kon(k,t,16)
def s_kelime(kel,ilk,sarki,renk):
    def f(k,t,L,Ta):
        kamA(k,1.05+.15*t/L,W/2,1620,1480); fon(k,'h'+kel,burst_fon('h'+kel,*renk)); zemin_halka(k)
        harf_dizisi(k,t,Ta,kel,ilk,1.0,1620,sarki)
        leo(k,300,1640,.95,t,Ta,yaw=.5,sol=(-150,140),sag=(220,-200+40*q(t*5)),bak=(.9,-.2),I=dict(agiz=ag(Ta,'L'),saskin=Ta<T(ilk)+.4)); kopek(k,2420,1660,.9,t,Ta,poz='otur',yon=-1,kulak=.5+.4*abs(q(t*6)),I=dict(bakis=(-.8,-.2),mutlu=1))
    return f
def s_poof(Ta,a): return S(a,a+.45,Ta)
def poof_ciz(k,x,y,u,r=420):
    if 0<u<1: [yildiz(k,x+r*u*math.cos(i*.785),y+r*.7*u*math.sin(i*.785),40*(1-u)+6,('#ffe03a','#ff8ab8','#7fe0ff')[i%3],i) for i in range(8)]; efekt(k,'POOF!',x,y-300,120,'#ffffff',u*.8,-5)
def s_pasta_ol(k,t,L,Ta):   # Cake! harfler pastaya donusur, masada
    kamA(k,1.2,W/2,1500,1420); fon(k,'masa',f_masa); a=T(bul('Cake! A yummy'))-.1; u=s_poof(Ta,a)
    if u<.5:
        for i,h in enumerate('CAKE'): harf(k,h,harf_yer(4,i,260)+(W/2-harf_yer(4,i,260))*u*2,1060,.7*(1-u*1.6),dict(I=dict(mutlu=1)),t)
    else: z=min(1.08,yay(Ta,a+.2,2.2,6)); pasta(k,W/2,1090,.95*z,t,3,0)
    poof_ciz(k,W/2,900,u)
    cocuklar(k,t,Ta,[420,650,880,1790,2020,2250],y=1700,s=.85,dans=.6*S(a+.4,a+.9,Ta),sapka_=False)
def s_mum(k,t,L,Ta):   # Anne mumlari dikip sayar
    kamA(k,1.6,1250,1500,1500); fon(k,'masa',f_masa); n=1+min(2,int(max(0,(Ta-T(bul('Candles on top')))*1.4)))
    pasta(k,W/2,1090,.95,t,n,1)
    kisi(k,'anne',1900,1700,.82,t,Ta,yaw=-.5,sol=(-270,-170),sag=(160,140),bak=(-.8,.2)); k.yaz(str(n),1550,700,130,'#ff5c8a',22)
def s_sapka_ol(k,t,L,Ta):   # Party hats: sapkalar herkesin basina konar
    kamA(k,1.0,W/2,1620,1440); fon(k,'salon',f_salon); b=t*(132/60)*math.pi; a=T(bul('Party hats'))
    u=s_poof(Ta,a-.1); poof_ciz(k,W/2,1000,u)
    if Ta<a+.3: [harf(k,h,harf_yer(3,i,260)+(W/2-harf_yer(3,i,260))*u,1300,.6*(1-u),dict(I=dict(mutlu=1)),t) for i,h in enumerate('HAT')]
    cocuklar(k,t,Ta,[330,610,890,1770,2050,2330],s=.82,dans=.8); leo(k,1330,1630,1.05,t,Ta,zip=50*abs(q(b)),sol=(-235,-120),sag=(235,-120),I=dict(mutlu=1)); leo_sapka(k,1330,1630,1.05,Ta,50*abs(q(b)))
    kopek(k,1600,1660,.9,t,Ta,poz='otur',I=dict(mutlu=1)); Ta>a+.3 and kon(k,Ta-a,16)
def s_sapka_gag(k,t,L,Ta):   # Biscuit'in sapkasi burnuna kayar, Toby guler
    kamA(k,1.6,1250,1660,1600); fon(k,'salon',f_salon); v=S(.2,.7,t)
    gk(k,1100,1640,170); biscuit(k,1100,1660,1.15,dict(poz='otur',egik=-8*v,I=dict(goz=.3 if v>.5 else 1,saskin=v>.5,dil=0)),t)
    sapka(k,1100+70-40*v,1660-520+190*v,.8,18+150*v,'#7fe0ff','#ff5c8a')
    kisi(k,'toby',1650,1680,1.0,t,Ta,yaw=-.4,sol=(-120,-40),sag=(120,-40),zip=20*abs(q(t*8)),bak=(-.9,0),I=dict(mutlu=t>1.2,gul=1)); t>1.2 and efekt(k,'HA HA!',1700,880,100,'#ffe03a',t-1.2,6)
def s_davul(k,t,L,Ta):   # D-R-U-M -> davul; Sam calar ve soyler
    kamA(k,1.35,1300,1660,1540); fon(k,'salon',f_salon); a=T(bul('D-R-U-M'))-.3; u=s_poof(Ta,a); poof_ciz(k,1150,1250,u)
    if u<.6: [harf(k,h,harf_yer(4,i,240)-180+(1150-harf_yer(4,i,240)+180)*u,1660,.75*(1-u*1.4),dict(I=dict(mutlu=1)),t) for i,h in enumerate('DRUM')]
    else:
        v=abs(q(t*8)); davul(k,1150,1660,1.0,t,v); kisi(k,'sam',1550,1680,1.05,t,Ta,yaw=-.4,sol=(-250,-60-60*v),sag=(-60,-100+60*v),bak=(-.7,.2)); efekt(k,'BOOM!',1150,1050,110,'#ff5c4a',(t*2)%1,-6)
    leo_sapka(k,0,0,0,0) if False else None
def s_davul_koro(k,t,L,Ta):
    kamA(k,1.0,W/2,1620,1440); fon(k,'salon',f_salon); b=t*(132/60)*math.pi; v=abs(q(b))
    davul(k,1330,1640,.8,t,v); cocuklar(k,t,Ta,[330,610,890,1770,2050,2330],s=.82,dans=1); kisi(k,'sam',1100,1640,.9,t,Ta,sol=(-150,-60-40*v),sag=(150,-60+40*v),I=dict(mutlu=1)); notalar(k,t,1330,900,4)
def s_davul_gag(k,t,L,Ta):   # Max kuru espri, Biscuit "AWOO" diye ulur
    kamA(k,1.6,1300,1660,1600); fon(k,'salon',f_salon); kopek(k,1000,1660,1.1,t,Ta,poz='otur',egik=-25*S(.9,1.2,t),I=dict(goz=.2 if t>1 else 1,mutlu=t>1,dil=0)); t>1 and efekt(k,'AWOOO!',900,900,110,'#7fe0ff',t-1,-8)
    kisi(k,'max',1650,1680,1.05,t,Ta,yaw=-.3,sol=(-110,120),sag=(110,120),bak=(-.8,0),I=dict(gul=.3,kas=.2))
def s_yildiz(k,t,L,Ta):   # S-T-A-R -> yildizlar tavana ucar; Hana soyler
    kamA(k,1.1,W/2,1620,1460); fon(k,'salon',f_salon); a=T(bul('S-T-A-R'))-.3; u=s_poof(Ta,a); poof_ciz(k,W/2,1300,u)
    if u<.6: [harf(k,h,harf_yer(4,i,280)+(W/2-harf_yer(4,i,280))*u,1600,.8*(1-u*1.4),dict(I=dict(mutlu=1)),t) for i,h in enumerate('STAR')]
    for i in range(9):
        p=S(a+.3+i*.08,a+1.3+i*.08,Ta); x=400+i*230; y0=380+60*(i%3); y=1500-(1500-y0)*p
        if p>0: k.cizgi([(x,0),(x,y-50)],6,.4,.4); yildiz(k,x,y,60,('#ffe03a','#ff8ab8','#7fe0ff')[i%3],t+i)
    kisi(k,'hana',1330,1680,1.05,t,Ta,sol=(-250,-200),sag=(250,-200),bak=(0,-.6),zip=30*abs(q(t*4)))
def s_yildiz_koro(k,t,L,Ta):
    kamA(k,1.0,W/2,1620,1440); fon(k,'salon',f_salon); b=t*(132/60)*math.pi
    for i in range(9): x=400+i*230; y0=380+60*(i%3); k.cizgi([(x,0),(x,y0-50)],6,.4,.4); yildiz(k,x,y0+10*q(t*2+i),60*(1+.1*q(t*5+i)),('#ffe03a','#ff8ab8','#7fe0ff')[i%3],t+i)
    cocuklar(k,t,Ta,[330,610,890,1770,2050,2330],s=.82,dans=.7,bak=(0,-.6)); leo(k,1330,1630,1.05,t,Ta,zip=40*abs(q(b)),sol=(-235,-200),sag=(235,-200),bak=(0,-.6)); leo_sapka(k,1330,1630,1.05,Ta,40*abs(q(b)))
def s_anne_pasta(k,t,L,Ta):   # Anne pastayi masaya koyar, mumlar yanar
    kamA(k,1.3,1300,1620,1500); fon(k,'masa',f_masa); pasta(k,W/2,1090,.95,t,3,1)
    kisi(k,'anne',900,1700,.82,t,Ta,yaw=.4,sol=(-150,140),sag=(260,-250),bak=(.8,0)); kopek(k,1800,1700,1.0,t,Ta,zip=40*abs(q(t*6)),kulak=abs(q(t*6)),I=dict(mutlu=1,dil=1.3))
def s_dogum_sarki(v):
    def f(k,t,L,Ta):
        b=t*(132/60)*math.pi
        if v in(0,2):
            kamA(k,(1.0,0,1.25)[v],W/2 if v==0 else 1250,1700,(1440,0,1560)[v]); fon(k,'masa',f_masa); pasta(k,W/2,1090,.95,t,3,1)
            if v==0: cocuklar(k,t,Ta,[330,590,850,1810,2070,2330],y=1720,s=.8,dans=1)
            leo(k,1100 if v==2 else 1330,1720,1.0 if v==2 else .9,t,Ta,zip=40*abs(q(b)),sol=(-230,-150),sag=(230,-150),I=dict(mutlu=ag(Ta,'L')<.05)); leo_sapka(k,1100 if v==2 else 1330,1720,1.0 if v==2 else .9,Ta,40*abs(q(b)))
            kopek(k,1620 if v==2 else 1560,1740,.95,t,Ta,poz='otur',kulak=abs(q(b)),I=dict(mutlu=1,dil=1.3))
        else:
            kamA(k,1.15,W/2,1620,1500); fon(k,'bd',burst_fon('bd','#ff9fc4','#ff7fb0')); zemin_halka(k,'#fff3b8','#7fe0ff')
            cocuklar(k,t,Ta,[360,640,920,1740,2020,2300],s=.82,dans=1); kopek(k,1330,1640,1.15,t,Ta,zip=60*abs(q(b)),egik=12*q(b),kulak=abs(q(b)),I=dict(mutlu=1,dil=1.4)); [kalp(k,500+i*560,600+30*q(t*3+i),1.2,('#ff5c8a','#ffffff')[i%2]) for i in range(4)]
        kon(k,t,18)
    return f
def s_hapsir(k,t,L,Ta):   # Now you are one: Biscuit ufler, hapsirir, mumlar soner
    kamA(k,1.35,1330,1660,1600); fon(k,'masa',f_masa); hs=T(bul('Now you are one'))+1.2; v=Ta-hs
    pasta(k,W/2,1090,.95,t,3,1 if v<0 else 0)
    gk(k,1750,1690,170); biscuit(k,1750,1700,1.1,dict(poz='otur',yon=-1,egik=-10 if v<0 else 14,ez=1-.15*math.exp(-max(0,v)*6)*(v>0),I=dict(goz=.2 if -.5<v<.2 else 1,mutlu=v>.6,dil=0 if v<.6 else 1.2)),t); sapka(k,1750-80,1700-460,.8,-18,'#7fe0ff','#ff5c8a')
    0<v<1.4 and efekt(k,'ACHOO!',1500,760,130,'#ffffff',v,8); v>.5 and kon(k,v-.5,20)
    kisi(k,'leo',900,1720,1.0,t,Ta,yaw=.4,sol=(-230,-200*(v>0)),sag=(230,-200*(v>0)),I=dict(agiz=ag(Ta,'L'),saskin=0<v<.8,mutlu=v>.8))
def s_kutu(k,t,L,Ta):   # Daisy kutuyu gosterir; Leo "Open it"; Biscuit kurdeleyi ceker, kapak firlar
    kamA(k,1.35,900,1660,1560); fon(k,'salon',f_salon); ac=T(bul('Open it'))+.6; u=S(ac,ac+.5,Ta)
    hediye(k,650,1660,420,340,'#3f9fff','#ffe03a',u,t); kopek(k,1050,1680,1.0,t,Ta,yon=-1,egik=-15*S(ac-.6,ac,Ta)*(1-u),I=dict(saskin=u>0,dil=1))
    kisi(k,'daisy',1450,1680,.95,t,Ta,yaw=-.4,sol=(-260,-150),sag=(150,140),bak=(-.9,0)); leo(k,1800,1680,1.0,t,Ta,yaw=-.5,sol=(-230,-150),sag=(230,-150),bak=(-.9,0),I=dict(saskin=u>0))
    u>0 and efekt(k,'POP!',650,980,110,'#ffe03a',Ta-ac,-6)
def s_bed_harf(k,t,L,Ta):   # B-E-D kutudan ziplar
    kamA(k,1.2,1100,1660,1520); fon(k,'salon',f_salon); hediye(k,650,1660,420,340,'#3f9fff','#ffe03a',1,t)
    ilk=bul('B!')
    for i,h in enumerate('BED'):
        a=T(ilk+i); p=S(a-.4,a,Ta)
        if p<=0: continue
        x=650+(900+i*300-650)*p; y=1660-300-600*math.sin(math.pi*p)*(p<1)+300*p; konus=a<=Ta<=E(ilk+i)+.1
        harf(k,h,x,y,1.05,dict(kol=1 if konus else 0,I=dict(agiz=.7*abs(q(Ta*12)) if konus else 0,mutlu=not konus)),t)
    kopek(k,500,1700,.95,t,Ta,poz='otur',I=dict(saskin=1,bakis=(.8,-.3)))
def s_yatak(k,t,L,Ta):   # BED -> Biscuit'e yatak (aksam kosesi)
    kamA(k,1.05,W/2,1700,1450); fon(k,'kose',f_kose); a=T(bul('B-E-D'))+1.0; u=s_poof(Ta,a)
    if u<.5: [harf(k,h,harf_yer(3,i,300)+(W/2-harf_yer(3,i,300))*u*2,1640,.8*(1-u*1.6),dict(I=dict(mutlu=1)),t) for i,h in enumerate('BED')]
    else: yatak(k,W/2,1700,1.2*min(1.06,yay(Ta,a+.2,2,6)))
    poof_ciz(k,W/2,1400,u); kopek(k,2050,1720,1.0,t,Ta,zip=50*abs(q(t*7))*(u>.5),kulak=abs(q(t*7)),I=dict(mutlu=u>.5,saskin=u<.5,dil=1.3))
    leo(k,650,1700,1.0,t,Ta,yaw=.4,sol=(-230,-200),sag=(230,-200),zip=40*abs(q(t*5))*(u>.5),I=dict(mutlu=ag(Ta,'L')<.05))
def s_uyku(k,t,L,Ta):   # Sweet dreams: Biscuit yatagina girer, esner, uyur; arkadaslar fisildar
    kamA(k,1.12,W/2,1700,1480); fon(k,'kose',f_kose); yatak(k,W/2,1700,1.2); p=S(0,.8,t)
    gk(k,W/2,1650,150); biscuit(k,W/2+(300-300*p),1650-200*math.sin(math.pi*p),1.0,dict(poz='otur' if p>=1 else None,egik=20*S(1.2,2,t),I=dict(goz=.08 if t>1.4 else 1,mutlu=t<1.4)),t); sapka(k,W/2+(300-300*p)+70,1650-200*math.sin(math.pi*p)-400,.7,18+20*S(1.2,2,t),'#7fe0ff','#ff5c8a')
    t>1.4 and uyu(k,W/2+150,1250,t); cocuklar(k,t,Ta,[260,520,2150,2410,780,2660],y=1740,s=.78,bak=(0,.2),ust=lambda j,ad:dict(I=dict(mutlu=1)))
def s_kapanis(k,t,L,Ta):   # Halit kapanis: kamera geri cekilir, herkes usulca el sallar, Biscuit uyuyor
    kamA(k,1.15-.15*S(0,L,t),W/2,1700,1460); fon(k,'kose',f_kose); yatak(k,W/2,1700,1.2)
    gk(k,W/2,1650,150); biscuit(k,W/2,1650,1.0,dict(poz='otur',egik=20,I=dict(goz=.08)),t); sapka(k,W/2+70,1250,.7,38,'#7fe0ff','#ff5c8a'); uyu(k,W/2+150,1250,t)
    cocuklar(k,t,Ta,[260,520,2150,2410,780,2660],y=1740,s=.78,ust=lambda j,ad:dict(sag=(220,-220+40*q(t*4+j)),sol=(-150,140),I=dict(mutlu=1)))
    leo(k,1950,1720,.95,t,Ta,sol=(-150,140),sag=(230,-230+40*q(t*4)),I=dict(mutlu=1)); leo_sapka(k,1950,1720,.95,Ta)
    kisi(k,'anne',1050,1720,.8,t,Ta,sol=(-150,140),sag=(150,140),bak=(-.5,.2),I=dict(mutlu=1))
Lr=[]; ek=lambda f,a: Lr.append((f,a))
ek(s_uyan,0); ek(s_halit1,T(1)); ek(s_harf_kutu,5.2); ek(s_soru,7.9); ek(s_ara,E(1)+.1)
ek(s_sarki1,T(2)-.2); ek(s_sarki2,T(3)-.15)
i=bul('C!'); ek(s_kelime('CAKE',i,bul('C-A-K-E'),('#ffd84a','#ffb03a')),T(i)-.45); ek(s_pasta_ol,T(bul('Cake! A yummy'))-.3); ek(s_mum,T(bul('Candles on top'))-.2)
i=bul('H!'); ek(s_kelime('HAT',i,bul('H-A-T'),('#ff9fc4','#ff7fb0')),T(i)-.45); ek(s_sapka_ol,T(bul('Party hats'))-.3); ek(s_sapka_gag,T(bul('Oops!'))-.2)
i=bul('D!'); ek(s_kelime('DRUM',i,None,('#c6ec8c','#9edd68')),T(i)-.45); ek(s_davul,T(bul('D-R-U-M'))-.45); ek(s_davul_koro,T(bul('Music fills'))-.15); ek(s_davul_gag,T(bul('I think Biscuit'))-.2)
i=bul('S!'); ek(s_kelime('STAR',i,None,('#7fd4ff','#4ab6f2')),T(i)-.45); ek(s_yildiz,T(bul('S-T-A-R'))-.45); ek(s_yildiz_koro,T(bul('Twinkle'))-.15)
ek(s_anne_pasta,T(bul("Now, let's sing"))-.2); ek(s_dogum_sarki(0),T(bul('Happy, happy'))-.1); ek(s_dogum_sarki(1),T(bul('Biscuit, Biscuit, woof'))-.05); ek(s_dogum_sarki(2),T(bul('Make a wish'))-.05); ek(s_hapsir,T(bul('Now you are one'))-.05)
ek(s_kutu,T(bul('Look! The big'))-.2); ek(s_bed_harf,T(bul('B!'))-.5); ek(s_yatak,T(bul('B-E-D'))-.2); ek(s_uyku,T(bul('Sweet dreams'))-.2); ek(s_kapanis,T(bul('What a sweet',30))-.2)
Lr.sort(key=lambda x:x[1])
SB=[((lambda f,a:lambda k,t,L:f(k,t,L,a+t))(f,a),a) for f,a in Lr]
if __name__=='__main__': calis(SB)
