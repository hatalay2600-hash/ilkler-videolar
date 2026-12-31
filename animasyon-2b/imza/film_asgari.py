"""Facebook gun 13 TR-2: Asgari ucret 36.521 - TUIK mi ENAG mi (kapisma). python3 film_asgari.py dene 1 1"""
from kapis import *
def _k(n,b,**a): I.KADRO[n]=dict(I.KADRO[b],**a)
_k('isci13','isci',sac='kasket',srenk='#3a2418',isik='#8a6a5a',biyik=1)
_k('kahve1','genc27',sac='kabarik',srenk='#2a1c18',isik='#7a5a45',kazakr=('#4f8f5a','#2f6040'))
_k('kahve2','kazici',sac='kasket',srenk='#8f8f96',isik='#d8d8de',biyik=1,kravat='#2b5fa8')
_k('baba13','genc27',sac='kisa',srenk='#3a2418',isik='#8a5a38',biyik=1,kazakr=('#8a6a45','#5c4a30'))
_k('anne13','kadin',sac='topuz',srenk='#5a2c1c',isik='#b06a48',kazakr=('#2f8f86','#1d5f5c'))
_k('ogul13','cocuk',sac='dagin',srenk='#5a3218',isik='#c98350',kazakr=('#e0a030','#a87a20'))
_k('ekonomist','bilimci',sac='dalga',srenk='#2a1a14',isik='#7a5a45',gozluk=1)
_k('istatist','mudur',sac='yatik',srenk='#3a2418',isik='#8a6a5a',gozluk=1,biyik=0,renk=('#2a3a5a','#1c2a44'))
_k('pazarci','terzi1',sac='bere',srenk='#2a1c18',isik='#6b5548',sakal=1)
_k('alici','kadin',sac='dalga',srenk='#8a2f1c',isik='#e8794a',kazakr=('#7a3a8a','#4f2260'))
ayar('asgari',['36','%30','KARDEŞİM!','TÜİK\'E','ENAG\'A','KIRK','MUTFAK','39','SEN'],dil='tr')
def B(s_,n=0): return [w[1] for w in A.KW if w[0].strip('.,?!:')==s_][n]
def bar(k,x,y0,w,h,c,ust,alt):
    kutu(k,x-w/2,y0-h,x+w/2,y0,c,None,10); k.yaz(ust,x,y0-h-30,72,'#ffffff',22); k.yaz(alt,x,y0+80,56,'#ffffff',16)
def f_fabrika(k):
    R(k,0,0,W,H,'#c8d4e0'); k.nokta((0,0,W,1240),20,lambda x,y:.15,'#98a8b8',.6)
    for x in range(-40,W,260): kutu(k,x,180,x+220,520,'#bfe3f2','#9fcbe0',9)
    for x in(120,520,920): kutu(k,x-140,880,x+140,1150,'#6a7488','#545e70',10); k.c.drawCircle(x,960,50,k.boya('#3a3f4c')); kutu(k,x-120,1150,x+120,1240,'#46505e',None,8)
    kutu(k,700,250,1000,600,'#fffdf5',None,10); k.yaz('OCAK',850,330,60,'#c9281e',0); k.yaz('1',850,520,170,'#1c1c28',0)
    R(k,0,1240,W,H,'#8a909a'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#5a606a',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_mutfak(k):
    R(k,0,0,W,H,'#f2e0c0'); [k.cizgi([(x,0),(x,1240)],4,.3,.3,c='#d8c098',ham=True) for x in range(0,W,60)]
    kutu(k,60,260,420,600,'#bfe3f2','#9fcbe0',10); kutu(k,600,300,1020,520,'#c98a4a','#a86a30',9); kutu(k,600,620,1020,900,'#c98a4a','#a86a30',9)
    for x in(680,800,920): k.c.drawCircle(x,560,26,k.boya('#c0c0c8'))
    R(k,0,1240,W,H,'#c8a070'); [k.cizgi([(0,y),(W,y)],5,.5,.5,c='#9a7a4a',ham=True) for y in range(1300,H,90)]; k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_pazar(k):
    R(k,0,0,W,H,'#8fd3ef'); k.nokta((0,0,W,700),22,lambda x,y:.18,'#5fb0d8',.6)
    for x in range(-60,W,240): kutu(k,x,520,x+230,700,'#c9281e' if (x//240)%2 else '#ffffff',None,8)
    for x in range(-60,W,240):
        kutu(k,x+10,1000,x+220,1150,'#a86a3a',None,8)
        for i in range(5): c=['#ff8f1f','#e8401e','#5fd06a','#ffde3a','#a85ad8'][(i+x//240)%5]; k.c.drawCircle(x+40+i*38,980,24,k.boya(k.mur)); k.c.drawCircle(x+40+i*38,980,18,k.boya(c))
        fiyat(k,x+115,900,['85 ₺','60 ₺','120 ₺','45 ₺','95 ₺'][(x//240+1)%5],b=46,ac=-3)
    R(k,0,1240,W,H,'#9aa0aa'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#6a707a',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def el_bordro(k): kutu(k,-90,-200,110,100,'#fffdf5',None,10); k.yaz('BORDRO',10,-140,40,'#1c1c28',0); k.yaz('36.521',10,-50,52,'#2f6f3a',0); [k.cizgi([(-60,0+j*30),(80,0+j*30)],6,.6,.6,c='#8a7a6a',ham=True) for j in range(3)]
def el_cuzdan(k): kutu(k,-100,-60,100,70,'#6b3f1f',None,10); kutu(k,-80,-90,60,-50,'#bfe0b0',None,6)
def el_poset(k): k.dol([(-70,-20),(70,-20),(85,170),(-85,170)],'#fffdf5'); k.cizgi([(-70,-20),(70,-20),(85,170),(-85,170),(-70,-20)],9,.9,.9); [k.c.drawCircle(-40+i*40,-30,24,k.boya(c)) for i,c in enumerate(('#e8401e','#5fd06a','#ff8f1f'))]
def f_kahve2(k):
    f_kahve(k); kutu(k,240,215,840,575,'#e8c890',None,0); kutu(k,300,230,780,560,'#2a2a3a',None,12); kutu(k,330,260,750,530,'#1f3a6b',None,6); kutu(k,330,440,750,530,'#c9281e',None,6); k.yaz('SON DAKİKA',540,505,52,'#ffffff',14)
    k.yaz('ASGARİ ÜCRET',540,350,56,'#ffffff',14); k.yaz('36.521 ₺',540,420,64,'#ffde3a',14)
# ---- sahneler ----
def s1(k,t,L):  # yarindan itibaren
    kam(k,1.04-.04*t/L,cx=640,cy=900); fon(k,'fabrika',f_fabrika)
    golge(k,560,1440,170); insan(k,'isci13',560,1440,.56,dict(yaw=.35,I=dict(gul=.5),sag=(180,-60),sol=(-130,200)))
    etiket(k,540,250,'1 OCAK 2027',None,72)
def s2(k,t,L):  # 36.521 bordro
    kam(k,1.1-.05*t/L,cx=620,cy=1000); fon(k,'fabrika',f_fabrika)
    golge(k,600,1440,170); insan(k,'isci13',600,1440,.6,dict(yaw=.4,I=dict(gul=.9,agiz=.4),sag=(200,-150),sol=(-130,200)),on=elde(el_bordro))
    fiyat(k,540,700,'36.521 ₺',b=110,ac=-4)
def kahve(k,t,vur=False,kavga=False):
    q=math.sin(t*6); a=(math.sin(t*7)+1)/2
    golge(k,430,1440,160); insan(k,'kahve1',430,1440,.52,dict(yaw=.4,I=dict(gul=.8 if not kavga else 0,kizgin=.7 if kavga else 0,agiz=.4+.3*q),sag=(250,-120+30*q) if kavga else (150,40),sol=(-130,200)),on=None if kavga else elde(el_cay))
    golge(k,800,1440,160)
    if vur: P=dict(yon=-1,yaw=-.4,I=dict(kizgin=1,kas=1,agiz=.8),sag=(200,-260+300*a),sol=(-130,200))
    else: P=dict(yon=-1,yaw=-.4,I=dict(kizgin=.7,agiz=.4+.3*math.sin(t*6+2)),sag=(250,-120-30*q) if kavga else (150,40),sol=(-130,200))
    insan(k,'kahve2',800,1440,.52,P)
    kutu(k,480,1180,760,1210,'#8a5a30',None,8); k.cizgi([(620,1210),(620,1440)],16,.9,.9,c='#6b3f1f')
    for x in(540,700): j=(-30*a if vur and a>.8 else 0); el_cay2(k,x,1176+j)
def el_cay2(k,x,y): k.c.save(); k.c.translate(x,y); k.c.scale(.45,.45); el_cay(k); k.c.restore()
def s3(k,t,L): kam(k,1.02,cx=620,cy=900); fon(k,'kahve',f_kahve2); kahve(k,t); etiket(k,540,700,'%30 ZAM',None,90,1,-4,'#c8f0c0')
def s4(k,t,L):
    kam(k,1.03,cx=620,cy=900); fon(k,'kahve',f_kahve2); kahve(k,t,vur=True)
    a=(math.sin(t*7)+1)/2; a>.85 and efekt(k,'BAM!',640,800,150,'#e8401e',t,-8)
def s5(k,t,L):  # terazi
    kam(k,1); fon(k,'isin',lambda q:isin(q,W/2,760,'#7a3a8a','#9a5aaa',26,'#e0b0f0',950))
    e=10*math.sin(t*2.5); k.c.save(); k.c.translate(540,900); k.c.rotate(e)
    k.cizgi([(-360,0),(360,0)],18,.9,.9);
    for sx,lab,c in((-300,'MAAŞ','#5fd06a'),(300,'FİYAT','#e8401e')): k.cizgi([(sx,0),(sx,160)],8,.9,.9); kutu(k,sx-120,160,sx+120,260,c,None,10); k.yaz(lab,sx,232,58,'#ffffff',16)
    k.c.restore(); k.dol([(510,900),(570,900),(600,1300),(480,1300)],'#8a6a45'); k.cizgi([(510,900),(570,900),(600,1300),(480,1300),(510,900)],10,.9,.9)
    efekt(k,'?',540,420,180,'#ffffff',t,4)
def grafik(k,t,T0,enag=False,cizgi_=False):
    R(k,0,0,W,H,'#f4ead8'); k.nokta((0,0,W,H),22,lambda x,y:.12,'#d9c8a8',.6)
    kutu(k,60,330,790,1250,'#ffffff',None,10); k.cizgi([(110,1150),(740,1150)],10,.9,.9)
    u=min(1,(t)/.8); bar(k,210,1150,150,520*u,'#5fd06a','%30','ZAM'); bar(k,420,1150,150,520*u,'#3f62a8','%30','TÜİK')
    if enag: v=min(1,max(0,(t+T0-B("ENAG'a"))/.8)); v>0 and bar(k,630,1150,150,772*v,'#e8401e','%44,5','ENAG')
    if cizgi_: k.cizgi([(120,1150-520),(500,1150-520)],8,.9,.9,c='#1c1c28')
def s6(k,t,L):
    kam(k,1.0+.06*t/L,cx=480,cy=900); grafik(k,t,B("TÜİK'e"))
    golge(k,910,1440,150); insan(k,'istatist',910,1440,.5,dict(yon=-1,yaw=-.4,I=dict(gul=.4,agiz=.3),sag=(250,-260+40*math.sin(t*4)),sol=(-130,200)))
def s7(k,t,L):
    kam(k,1.0+.06*t/L,cx=480,cy=900); grafik(k,t+1,B('Yani'),cizgi_=True)
    golge(k,910,1440,150); insan(k,'isci13',910,1440,.5,dict(yon=-1,yaw=-.4,I=dict(agiz=.2),sag=(220,-120),sol=(-220,-120)))
    efekt(k,'BAŞA BAŞ',540,270,96,'#1c1c28',t,-3)
def s8(k,t,L):
    kam(k,1.0+.06*t/L,cx=480,cy=900); grafik(k,t+1,B("ENAG'a"),enag=True)
    golge(k,910,1440,150); insan(k,'ekonomist',910,1440,.5,dict(yon=-1,yaw=-.4,I=dict(kizgin=.4,agiz=.5),sag=(260,-300+40*math.sin(t*4)),sol=(-130,200)))
def s9(k,t,L):  # cuzdan eriyor
    kam(k,1.08-.06*t/L,cx=620,cy=1000); fon(k,'fabrika',f_fabrika)
    golge(k,620,1440,170); insan(k,'isci13',620,1440,.58,dict(yaw=.4,I=dict(kir=1),sag=(190,-60),sol=(-130,200)),on=elde(el_cuzdan))
    for i in range(4):
        v=((t*.8+i/4)%1); x=760+i*40; y=900+v*420; s_=1-.7*v; tl40(k,x,y,.3*s_,ac=20*i)
    etiket(k,540,300,'HER AY BİRAZ DAHA',None,60)
def aile(k,t,sayan=True):
    golge(k,800,1440,160); insan(k,'anne13',800,1440,.5,dict(yon=-1,yaw=-.4,I=dict(kir=.4),sag=(180,40),sol=(-130,200)),on=elde(el_poset))
    golge(k,520,1440,160); insan(k,'baba13',520,1440,.52,dict(yaw=.4,I=dict(kir=.6,agiz=.3),sag=(200,-60+15*math.sin(t*6)),sol=(-130,200)),on=elde(el_para) if sayan else None)
    golge(k,980,1440,90); insan(k,'ogul13',980,1440,.42,dict(yon=-1,yaw=-.5,I=dict(gul=.4),sag=(150,40),sol=(-130,200)))
def s10(k,t,L):
    kam(k,1.02,cx=640,cy=950); fon(k,'mutfak',f_mutfak); aile(k,t); etiket(k,540,250,'TÜRK-İŞ · KASIM',None,64)
def s11(k,t,L):
    kam(k,1.06-.04*t/L,cx=640,cy=950); fon(k,'mutfak',f_mutfak); aile(k,t,False)
    kutu(k,440,300,880,760,'#fffdf5',None,10); k.yaz('MUTFAK',660,380,60,'#1c1c28',0); [k.cizgi([(490,440+j*45),(830,440+j*45)],6,.6,.6,c='#8a7a6a',ham=True) for j in range(4)]; k.yaz('39.508 ₺',660,720,80,'#c9281e',0)
def s12(k,t,L):  # yaris
    kam(k,1.0+.06*min(1,t/L),cx=540,cy=900); fon(k,'isin2',lambda q:isin(q,W/2,820,'#1f3a6b','#2b4f8a',26,'#8fb0e0',950))
    u=min(1,t/.9); bar(k,340,1150,200,560*u,'#5fd06a','36.521','MAAŞ'); bar(k,660,1150,200,606*u,'#e8401e','39.508','MUTFAK')
    q=math.sin(t*3.2); golge(k,900,1440,110); insan(k,'kahve1',900,1440,.38,dict(yon=-1,yaw=-.4,I=dict(kir=.6,agiz=.25+.15*q),sag=(-60+30*q,-330),sol=(-120,190+20*q)))
    efekt(k,'-2.987 ₺',520,330+12*math.sin(t*2.5),110,'#ffde3a',t,-4)
def s13(k,t,L): kam(k,1.02,cx=620,cy=900); fon(k,'kahve',f_kahve2); kahve(k,t,kavga=True); etiket(k,320,620,'TÜİK',None,70,1,-5,'#bfe3f2'); etiket(k,800,620,'ENAG',None,70,1,5,'#ffd0e0')
def s14(k,t,L):  # pazar
    kam(k,1.04-.04*t/L,cx=620,cy=950); fon(k,'pazar',f_pazar)
    golge(k,560,1440,170); insan(k,'isci13',560,1440,.56,dict(yaw=.4,I=dict(sok=1,agiz=.7),sag=(150,40),sol=(-130,200)),on=elde(el_poset))
    golge(k,880,1440,150); insan(k,'pazarci',880,1440,.5,dict(yon=-1,yaw=-.4,I=dict(gul=.8,agiz=.4),sag=(240,-180),sol=(-130,200)))
def s15(k,t,L):
    kam(k,1.08-.05*t/L,cx=620,cy=950); fon(k,'pazar',f_pazar)
    golge(k,620,1440,170); insan(k,'alici',620,1440,.56,dict(yaw=.4,I=dict(kizgin=.3,agiz=.3),sag=(200,-200),sol=(-130,200)),on=elde(el_poset))
    efekt(k,'NE?!',780,620,150,'#e8401e',t,4)
def s16(k,t,L):
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'isin3',lambda q:isin(q,W/2,760,'#6b2a1a','#8a3a22',26,'#e08a5a',950))
    q=math.sin(t*4)
    golge(k,360,1440,150); insan(k,'kahve1',360,1440,.5,dict(yaw=.5,I=dict(kizgin=.5,agiz=.3+.3*q),sag=(200,-200+40*q),sol=(-130,200)),on=elde(el_tabela_tr('TÜİK %30','#bfe3f2')))
    golge(k,900,1440,150); insan(k,'kahve2',900,1440,.5,dict(yon=-1,yaw=-.5,I=dict(kizgin=.5,agiz=.3-.3*q),sag=(200,-200-40*q),sol=(-130,200)),on=elde(el_tabela_tr('ENAG %44,5','#ffd0e0',True)))
    efekt(k,'?',W/2,400,170,'#ffffff',t,4)
def el_tabela_tr(yazi,c,ayna=False):
    def f(k):
        ayna and k.c.scale(-1,1); w=max(170,len(yazi)*30); k.cizgi([(0,0),(0,-330)],16,.9,.9,c='#8a5a30'); kutu(k,-w,-560,w,-330,c,None,12); k.yaz(yazi,0,-415,66,'#c9281e',0)
    return f
SB=[(s1,0),(s2,B('36')),(s3,B('Biri')),(s4,B('Öteki')),(s5,B('Peki')),(s6,B("TÜİK'e")),(s7,B('Yani')),(s8,B("ENAG'a")),(s9,B('O')),(s10,B('Bir')),(s11,B('mutfak')),(s12,B('Yani',1)),(s13,B('Biri',1)),(s14,B('Ben')),(s15,B('ikisini')),(s16,B('Sen'))]
if __name__=='__main__': calis(SB)
