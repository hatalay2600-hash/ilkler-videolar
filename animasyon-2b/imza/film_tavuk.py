"""Facebook gun 14 TR-2: Tavuk ureticisi - sanayici - Bakanlik kapismasi (Halit kosede YOK). python3 film_tavuk.py dene 1 1"""
from motor import *
import insan as I
from kapis import fiyat, el_para, tl40, elde
from yol_cizim import tabela, araba2, cuval
def _k(n,b,**a): I.KADRO[n]=dict(I.KADRO[b],**a)
_k('yetistirici','kazici',sac='kasket',kasket=('#6b8a3a','#4f6a28','#3a5020'),srenk='#5a4030',isik='#a88a70',biyik=1,sakal=1,ust='yelek',kravat='#3a5020',pant='#4a4a3c')
_k('sanayici','mudur',sac='yatik',srenk='#2a1c18',isik='#6b5548',biyik=0,gozluk=0,renk=('#1f2a3a','#141c28'))
_k('bakanlik','kadin',sac='topuz',srenk='#4a2a18',isik='#9a6a48',kazakr=('#2f3a5a','#1f2840'),pant='#1f2840')
_k('musteri','kadin',sac='dalga',srenk='#b0703a',isik='#e0a870',kazakr=('#d8603a','#a8401e'),pant='#2a2a3a')
ayar('tavuk',['10','118','76','52','50','1,1','TAVUĞU','SEN'],dil='tr',halit=False)
def B(s_,n=0): return [w[1] for w in A.KW if w[0].strip('.,?!:')==s_][n]
# ---------- cizimler ----------
def tavuk(k,x,y,s=1.,t=0,yon=1):
    q=k.c; q.save(); q.translate(x,y+4*math.sin(t*9+x)); q.scale(s*yon,s)
    for lx in(-14,14): k.cizgi([(lx,20),(lx,60)],7,.9,.9,c='#e8a020',ham=True); k.cizgi([(lx-14,60),(lx+14,60)],6,.9,.9,c='#e8a020',ham=True)
    P=[(-70,0),(-60,-40),(-20,-56),(30,-50),(56,-86),(80,-96),(96,-80),(90,-50),(70,-10),(40,22),(-30,26)]
    k.dol(P,'#ffffff'); k.cizgi(P,9,kapali=True)
    k.dol([(76,-100),(84,-122),(92,-104),(100,-120),(104,-96)],'#d62a1e',ham=True); k.dol([(96,-78),(124,-72),(96,-66)],'#f2a020',ham=True)
    k.c.drawCircle(84,-82,6,k.boya(k.mur)); k.dol([(-70,-10),(-100,-50),(-96,-14)],'#f0f0f0',ham=True); k.cizgi([(-20,-20),(20,-10)],6,.6,.6,c='#c8c8d0',ham=True)
    q.restore()
def paket(k,x,y,s=1.,yazi='BÜTÜN'):
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s); kutu(k,-80,-50,80,50,'#f2d2a0',None,12); k.dol([(-60,-10),(-40,-40),(30,-40),(60,-10),(40,30),(-40,30)],'#e8b880',ham=True)
    kutu(k,-80,10,80,50,'#2f6fa8',None,8); k.yaz(yazi,0,42,26,'#ffffff',0); q.restore()
def f_kumes_dis(k):
    [R(k,0,i*110,W,i*110+110,('#a8d8f0','#b2dcf0','#bce0f0','#c6e4f0','#d0e8f0','#daecf0','#e4f0f0','#eef4f0')[i]) for i in range(8)]
    for i,(yb,c) in enumerate(((930,'#9ab870'),(980,'#86a85e'))):
        P=[(0,yb)]+[(x,yb-60-40*math.sin(x/190+i*2)) for x in range(0,W+60,60)]+[(W,yb+60),(0,yb+60)]; k.dol(P,c,ham=True)
    kutu(k,60,560,1020,1200,'#c97a4a','#a85f36',10); k.dol([(30,580),(540,330),(1050,580)],'#7a3a22'); k.cizgi([(30,580),(540,330),(1050,580),(30,580)],12,.9,.9)
    [kutu(k,x,650,x+120,740,'#3a2a20',None,6) for x in (120,300,660,840)]
    kutu(k,440,780,640,1200,'#8a5a30',None,8); k.yaz('KÜMES',540,520,70,'#ffffff',22)
    R(k,0,1200,W,H,'#b89a6a'); k.nokta((0,1200,W,H),18,lambda a,b:.3,'#8a7048',.8); k.cizgi([(0,1200),(W,1200)],10,.9,.9)
def f_kumes_ic(k):
    R(k,0,0,W,H,'#e8d8b4'); k.nokta((0,0,W,1100),20,lambda x,y:.12,'#cdb88a',.6)
    for x in range(-40,W,200): k.cizgi([(x,0),(540,700)],8,.6,.6,c='#b89a6a',ham=True)
    [kutu(k,x,200,x+140,300,'#fff3c0',None,8) for x in (100,470,840)]
    R(k,0,1100,W,H,'#c9a86a'); k.nokta((0,1100,W,H),14,lambda a,b:.35,'#a8884a',.9); k.cizgi([(0,1100),(W,1100)],10,.9,.9)
    for x in range(120,W,300): k.cizgi([(x,900),(x,1090)],6,.9,.9,ham=True); daire(k,x,1090,40,'#e04a2a',5)
def f_raf(k):
    R(k,0,0,W,H,'#f4ead8'); k.nokta((0,0,W,1240),22,lambda x,y:.12,'#d9c8a8',.6)
    kutu(k,0,100,W,210,'#2f8f4a',None,9); k.yaz('MARKET',W/2,185,86,'#ffffff',28)
    for j,y in enumerate((500,760,1020)):
        kutu(k,40,y,1040,y+26,'#9aa0b0',None,6)
        for i in range(7): paket(k,110+i*142,y-50,.78,('BÜTÜN','KANAT','FİLETO')[j])
    kutu(k,40,260,1040,300,'#dfe8f0',None,8); k.yaz('SOĞUK REYON',540,292,34,'#2f6fa8',0)
    R(k,0,1240,W,H,'#d8d0c0'); k.nokta((0,1240,W,H),18,lambda a,b:.25,'#b8ac94',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_ofis2(k):
    R(k,0,0,W,H,'#dfe6ee'); k.nokta((0,0,W,1240),22,lambda x,y:.12,'#b8c4d2',.6)
    kutu(k,80,240,1000,700,'#bfe3f2',None,12)
    for x in range(120,980,160): kutu(k,x,480,x+120,700,'#8a94a8',None,5); [kutu(k,x+14,500+j*44,x+34,520+j*44,'#ffd86a',None,0) for j in range(4)]
    k.cizgi([(540,240),(540,700)],10,.9,.9,ham=True); kutu(k,760,760,980,900,'#fffdf5',None,8); k.yaz('ENTEGRE',870,850,44,'#1f2a3a',0)
    R(k,0,1240,W,H,'#6a5040'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#4a3428',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_bakanlik(k):
    R(k,0,0,W,H,'#ece4d4'); k.nokta((0,0,W,1240),22,lambda x,y:.1,'#d2c6ac',.6)
    for x in range(80,W,240): kutu(k,x,180,x+90,1240,'#f6f0e4','#e0d6c0',8)
    k.c.drawCircle(540,330,110,k.boya('#c9281e')); k.c.drawCircle(540,330,96,k.boya('#e8e0d0')); k.yaz('T.C.',540,350,60,'#c9281e',0)
    R(k,0,1240,W,H,'#8a6a4a'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#6a4a30',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_yol(k):
    [R(k,0,i*110,W,i*110+110,('#a8d8f0','#b8e0f2','#c8e8f4','#d8eef4','#e4f2f4','#eef6f2')[i]) for i in range(6)]
    for i,(yb,c) in enumerate(((920,'#9ab870'),(960,'#86a85e'))):
        P=[(0,yb)]+[(x,yb-60-50*math.sin(x/170+i)) for x in range(0,W+60,60)]+[(W,yb+60),(0,yb+60)]; k.dol(P,c,ham=True)
    kutu(k,20,760,300,1000,'#c97a4a',None,8); k.dol([(0,770),(160,660),(320,770)],'#7a3a22'); k.yaz('KÜMES',160,900,40,'#ffffff',14)
    kutu(k,780,720,1060,1000,'#f4ead8',None,8); kutu(k,770,700,1070,770,'#2f8f4a',None,8); k.yaz('MARKET',920,752,40,'#ffffff',0)
    R(k,0,1000,W,H,'#6a7080'); k.nokta((0,1000,W,H),18,lambda a,b:.3,'#4a5060',.8); k.cizgi([(0,1000),(W,1000)],10,.9,.9)
    [k.dol([(x,1230),(x+120,1230),(x+120,1250),(x,1250)],'#ffffff',ham=True) for x in range(20,W,240)]
def sutun(k,x,taban,h,c,etk,deger):
    kutu(k,x-80,taban-h,x+80,taban,c,None,10); k.yaz(deger,x,taban-h-24,60,'#1c1c28',0); k.yaz(etk,x,taban+60,44,'#1c1c28',0)
def pasta(k,cx,cy,r,oran,u,c='#e8401e'):
    k.c.drawCircle(cx,cy,r+10,k.boya(k.mur)); k.c.drawCircle(cx,cy,r,k.boya('#5fa85a'))
    P=[(cx,cy)]+[(cx+r*math.cos(-math.pi/2+a),cy+r*math.sin(-math.pi/2+a)) for a in np.linspace(0,2*math.pi*oran*u,8)]; k.dol(P,c,ham=True)
def el_tavuk(k): tavuk(k,0,-60,.7)
def el_tabela_tr(yazi,c='#fffdf5',ayna=False,b=84):
    def f(k):
        ayna and k.c.scale(-1,1); w=max(170,len(yazi)*b*.36); k.cizgi([(0,0),(0,-330)],16,.9,.9,c='#8a5a30'); kutu(k,-w,-560,w,-330,c,None,12); k.yaz(yazi,0,-415,b,'#c9281e',0)
    return f
# ---------- sahneler ----------
def s1(k,t,L):  # uretim durdu
    kam(k,1.0+.05*t/L,cx=540,cy=900); fon(k,'kdis',f_kumes_dis)
    a=min(1,t/1.2); kutu(k,440,780,440+200*a,1200,'#5a3a20',None,6)
    q=k.c; q.save(); q.translate(540,880); q.rotate(-6); kutu(k,-230,-60,230,60,'#ffde3a',None,10); k.yaz('ÜRETİM DURDU',0,22,56,'#c9281e',0); q.restore()
    for i,x in enumerate((180,300,780,900)): tavuk(k,x,1290,.7,t+i,1 if i<2 else -1)
    golge(k,700,1430,110); insan(k,'yetistirici',700,1430,.44,dict(yon=-1,yaw=-.4,I=dict(kizgin=.6,agiz=.2),sag=(230,-160+20*math.sin(t*5)),sol=(-120,190)))
def s2(k,t,L):  # raf dolu
    kam(k,1.0+.06*t/L,cx=540,cy=800); fon(k,'raf',f_raf)
    golge(k,540,1430,120); insan(k,'musteri',540,1430,.48,dict(yaw=.2*math.sin(t*2),I=dict(gul=.5),sag=(260,-250+30*math.sin(t*4)),sol=(-130,190)))
def s3(k,t,L):  # yetistirici: 10 lira
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'kic',f_kumes_ic)
    for i in range(9): tavuk(k,90+i*115,1180+(i%2)*60,.6,t+i,1 if i%2 else -1)
    q=math.sin(t*4); golge(k,540,1440,130); insan(k,'yetistirici',540,1440,.5,dict(yaw=.2,I=dict(kir=.5,agiz=.3+.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela_tr('10 ₺ / KG')))
    yil='2025' if t<L*.45 else '2027'; kutu(k,790,420,1000,640,'#fffdf5',None,10); kutu(k,790,420,1000,480,'#c9281e',None,10); k.yaz(yil,895,600,70,'#1c1c28',0)
def s4(k,t,L):  # fileto neden pahalandi
    u=min(1,t/L); kam(k,1.0+.12*u,cx=540,cy=1000); fon(k,'raf',f_raf)
    fiyat(k,540,820,'FİLETO '+str(int(150+180*u))+' ₺',c='#ffde3a',b=80,ac=-5)
    golge(k,540,1430,130); insan(k,'musteri',540,1430,.5,dict(yaw=.1,I=dict(sok=1,agiz=.7),sag=(120,-320),sol=(-120,190)))
    efekt(k,'?',860,560,160,'#1c1c28',t,4)
def s5(k,t,L):  # sanayici: 7 -> 11
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'ofis2',f_ofis2)
    tabela(k,300,1120,'YETİŞTİRME BEDELİ','7 ₺','11 ₺',t/L,.62,'#1f2a3a')
    q=math.sin(t*4); golge(k,780,1440,130); insan(k,'sanayici',780,1440,.5,dict(yon=-1,yaw=-.4,I=dict(gul=.7,agiz=.3+.3*q),sag=(260,-250+30*q),sol=(-130,190)))
    t>L*.6 and efekt(k,'%50 ZAM!',760,560,80,'#2f8f4a',t,-5)
def s6(k,t,L):  # bakanlik: %1,1
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'bakan',f_bakanlik)
    pasta(k,320,760,200,.011,min(1,t/.8)); z=1+.1*math.sin(t*5); k.c.save(); k.c.translate(380,430); k.c.scale(z,z); k.cizgi([(60,-100),(-30,70)],12,.9,.9,c='#c9281e',ham=True); k.dol([(-60,40),(-10,40),(-40,100)],'#c9281e',ham=True); k.c.restore(); k.yaz('%1,1',320,1040,70,'#c9281e',18)
    kutu(k,560,1180,980,1260,'#8a5a30',None,8)
    q=math.sin(t*4); golge(k,780,1440,130); insan(k,'bakanlik',780,1440,.5,dict(yon=-1,yaw=-.4,I=dict(gul=.4,agiz=.3+.3*q),sag=(300,-140),sol=(-130,190)))
    etiket(k,780,560,'RAFLAR DOLU',None,62,1,-3,'#c8f0c0')
def s7(k,t,L):  # 52 76 118
    kam(k,1.0+.06*t/L,cx=540,cy=900); R(k,0,0,W,H,'#2f4a3a'); k.nokta((0,0,W,H),22,lambda x,y:.2,'#22382a',.8); kutu(k,60,300,1020,1230,'#ffffff',None,12)
    k.yaz('2025 → 2027 ZAM',540,380,52,'#1c1c28',0)
    for i,(x,v,e) in enumerate(((220,52,'BÜTÜN'),(540,76,'KANAT'),(860,118,'FİLETO'))):
        u=min(1,max(0,(t-i*.9)/.7)); h=640*v/118*u; sutun(k,x,1120,h,('#f2c14a','#e8801e','#e8401e')[i],e,f'%{v}' if u>.9 else '')
    t>3.2 and tavuk(k,230,560,.8,t,1)
def s8(k,t,L):  # zam yetistiriciye gitmemis
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'kic',f_kumes_ic)
    for i in range(5):
        u=(t*.7+i*.2)%1; tl40(k,-100+1300*u,700+80*math.sin(u*6+i),.45,ac=15*math.sin(t*4+i))
    q=math.sin(t*3); golge(k,540,1440,130); insan(k,'yetistirici',540,1440,.5,dict(yaw=.1,I=dict(kir=.9,agiz=.2),sag=(180,-60+20*q),sol=(160,-60-20*q)))
    kutu(k,470,1180,610,1240,'#5a3a20',None,8); k.yaz('0',540,1232,50,'#ffde3a',0)
def s9(k,t,L):  # fark kumesle raf arasinda
    kam(k,1.0+.05*t/L,cx=540,cy=900); fon(k,'yol',f_yol)
    u=min(1,t/L); x=200+560*u; araba2(k,x,1120,.9,('#ffffff','#b0b8c8'),t*2)
    cuval(k,540,1000-20*math.sin(t*4),.6,'?'); etiket(k,540,560,'FARK NEREDE?',None,66,1,-3,'#ffde60')
def s10(k,t,L):  # zam yaptim / almadim
    kam(k,1.02,cx=540,cy=1000); fon(k,'ofis2',f_ofis2)
    q=math.sin(t*7)
    golge(k,300,1440,130); insan(k,'sanayici',300,1440,.5,dict(yaw=.5,I=dict(kizgin=.6,agiz=.5+.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela_tr('%50 ZAM')))
    golge(k,780,1440,130); insan(k,'yetistirici',780,1440,.5,dict(yon=-1,yaw=-.5,I=dict(kizgin=.9,agiz=.5-.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela_tr('ALMADIM','#ffd0e0',True)))
def s11(k,t,L):  # ikisi de ayni tavugu satiyor: halat cekme
    kam(k,1.02,cx=540,cy=1000); fon(k,'kdis',f_kumes_dis)
    d=30*math.sin(t*5)
    golge(k,270+d,1440,130); insan(k,'sanayici',270+d,1440,.5,dict(yaw=.5,I=dict(kizgin=.7,agiz=.4),sag=(300,-40),sol=(280,-20)))
    golge(k,810+d,1440,130); insan(k,'yetistirici',810+d,1440,.5,dict(yon=-1,yaw=-.5,I=dict(kizgin=.7,agiz=.4),sag=(300,-40),sol=(280,-20)))
    tavuk(k,540+d,1140,1.1,t)
def s12(k,t,L):  # sen kime inanirsin
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'yol',f_yol)
    golge(k,540,1430,120); insan(k,'musteri',540,1430,.48,dict(yaw=.2*math.sin(t*3),I=dict(kas=.6,bakis=(.5*math.sin(t*3),-.2),agiz=.2),sag=(80,-300),sol=(-130,190)))
    etiket(k,250,620,'YETİŞTİRİCİ?',None,52,1,-5,'#c8f0c0'); etiket(k,830,620,'SANAYİCİ?',None,52,1,5,'#bfe3f2')
    efekt(k,'?',540,430,170,'#1c1c28',t,4)
SB=[(s1,0),(s2,B('ama')),(s3,B('Yetiştirici')),(s4,B('Peki')),(s5,B('Sanayici')),(s6,B('Bakanlık')),(s7,B('Ama')),(s8,B('Yani')),(s9,B('Fark')),(s10,B('Bir')),(s11,B('İkisi')),(s12,B('Sen'))]
if __name__=='__main__': calis(SB)
