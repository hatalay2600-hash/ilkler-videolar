"""Facebook gun 13 TR-1: Mandalina dalinda 10 markette 50 (kapisma). python3 film_mandalina.py dene 1 1"""
from motor import *
import insan as I
def _k(n,b,**a): I.KADRO[n]=dict(I.KADRO[b],**a)
_k('ciftci','kazici',sac='kasket',srenk='#5a3218',isik='#b87a45',biyik=1,kravat='#3a3a44',pant='#4a4a3c')
_k('halci','terzi1',sac='bere',srenk='#2a1c18',isik='#6b5548',sakal=1,pant='#2f4a6b')
_k('marketci','mudur',sac='kel',srenk='#3a2418',isik='#8a6a5a',biyik=1,gozluk=0,renk=('#d8dde6','#a8b0c0'))
_k('kasiyer','kadin',sac='topuz',srenk='#5a2c1c',isik='#b06a48',kazakr=('#c9281e','#8a1a14'))
_k('musteri','kadin',sac='dalga',srenk='#2a1a14',isik='#7a5a45',kazakr=('#7a3a8a','#4f2260'),pant='#2a2a3a')
_k('kahve1','genc27',sac='kabarik',srenk='#2a1c18',isik='#7a5a45',kazakr=('#4f8f5a','#2f6040'))
_k('kahve2','kazici',sac='kasket',srenk='#8f8f96',isik='#d8d8de',biyik=1,kravat='#2b5fa8')
_k('kahve3','genc27',sac='kisa',srenk='#6b3a1c',isik='#c98350',kazakr=('#3f62a8','#2b4680'))
TR=True
ayar('mandalina',['ON','ELLİ','FAHİŞ','KIRK','SEN'],dil='tr')
def B(s_,n=0): return [w[1] for w in A.KW if w[0].startswith(s_)][n]
TURUNC=('#ff8f1f','#d9650c')
def mand(k,x,y,r=26):
    k.c.drawCircle(x,y,r,k.boya(k.mur)); k.c.drawCircle(x,y,r-6,k.boya(TURUNC[0])); k.c.drawCircle(x-r*.3,y-r*.3,r*.25,k.boya('#ffc070'))
    k.dol([(x,y-r+4),(x+r*.8,y-r*1.2),(x+r*.3,y-r*.5)],'#3f9a3a');
def kasa(k,x,y,s=1.,dolu=True,curuk=0):
    w,h=150*s,80*s
    if dolu:
        r=np.random.default_rng(abs(int(x)))
        for i in range(7): mand(k,x-w*.75+i*w*.25,y-h-8*s+r.uniform(-6,6)*s,24*s)
        for i in range(curuk): k.c.drawCircle(x-w*.5+i*w*.5,y-h-4*s,20*s,k.boya('#5a6a2a'))
    kutu(k,x-w,y-h,x+w,y,'#c98a4a','#a86a30',8); [k.cizgi([(x-w,y-h+j*h/3),(x+w,y-h+j*h/3)],5,.7,.7,c='#7a4a22',ham=True) for j in (1,2)]
def fiyat(k,x,y,s,c='#ffffff',b=90,ac=-4):
    k.c.save(); k.c.translate(x,y); k.c.rotate(ac); w=len(s)*b*.36+34; kutu(k,-w,-b*.62,w,b*.62,c,None,9); k.yaz(s,0,b*.36,b,'#c9281e',0); k.c.restore()
def agac(k,x,y,s=1.,r=None):
    r=r or np.random.default_rng(abs(int(x*7+y))); k.dol([(x-18*s,y),(x-10*s,y-170*s),(x+10*s,y-170*s),(x+18*s,y)],'#7a4a22'); k.cizgi([(x-18*s,y),(x-10*s,y-170*s),(x+10*s,y-170*s),(x+18*s,y)],8,.9,.9,kapali=True)
    for dx,dy,rr in((-70,-220,100),(60,-230,105),(0,-300,110),(-40,-160,80),(70,-160,80)): k.c.drawCircle(x+dx*s,y+dy*s,rr*s+9,k.boya(k.mur)); k.c.drawCircle(x+dx*s,y+dy*s,rr*s,k.boya('#3f8a3a'))
    k.nokta((x-180*s,y-420*s,x+180*s,y-90*s),14,lambda a,b:.22,'#2c6a2a',.7)
    for i in range(int(9)): mand(k,x+r.uniform(-140,140)*s,y+r.uniform(-360,-140)*s,22*s)
def f_bahce(k):
    R(k,0,0,W,H,'#8fd3ef'); k.nokta((0,0,W,700),22,lambda x,y:.18,'#5fb0d8',.6); k.c.drawCircle(860,260,90,k.boya('#fff3b8'))
    for i,(c,y0) in enumerate((('#7fae5a',640),('#5f9a48',760))): P=[(0,y0)]+[(x,y0-60*math.sin(x/240+i*2)) for x in range(0,W+60,60)]+[(W,H),(0,H)]; k.dol(P,c,ham=True); k.cizgi(P[:-2],8,.9,.9,ham=True)
    for j,(yy,s) in enumerate(((820,.5),(940,.7),(1100,.9))):
        for i in range(6 if j==0 else 5): agac(k,60+i*(W/(5 if j==0 else 4.2))+j*40,yy,s)
    R(k,0,1240,W,H,'#9a6a3a'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#6b4520',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
    [mand(k,80+i*97,1700+((i*37)%60),18) for i in range(11)]
def f_market(k):
    R(k,0,0,W,H,'#f4ead8'); k.nokta((0,0,W,1240),22,lambda x,y:.12,'#d9c8a8',.6)
    kutu(k,0,120,W,230,'#c9281e',None,9); k.yaz('MARKET',W/2,205,90,'#ffffff',30)
    for j,y in enumerate((520,800,1080)):
        kutu(k,30,y-20,W-30,y+14,'#b0b8c8',None,8)
        for i in range(5):
            x=130+i*205
            if j==1 and i in(2,): continue
            for q in range(4):
                c=['#ff8f1f','#e8401e','#ffde3a','#5fd06a','#a85ad8'][(i+j)%5]; k.c.drawCircle(x-60+q*40,y-50,28,k.boya(k.mur)); k.c.drawCircle(x-60+q*40,y-50,22,k.boya(c))
    R(k,0,1240,W,H,'#e0e4ea'); [k.cizgi([(x,1240),(x+(x-W/2)*.8,H)],6,.6,.6,c='#b8bec8',ham=True) for x in range(0,W+1,120)]; k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_kahve(k):
    R(k,0,0,W,H,'#e8c890'); k.nokta((0,0,W,1240),20,lambda x,y:.2,'#c9a060',.7)
    for x in(40,880): kutu(k,x,300,x+160,760,'#bfe3f2','#9fcbe0',9)
    kutu(k,300,230,780,560,'#2a2a3a',None,12); kutu(k,330,260,750,530,'#1f3a6b',None,6)
    kutu(k,330,440,750,530,'#c9281e',None,6); k.yaz('SON DAKİKA',540,505,52,'#ffffff',14)
    k.yaz('DÜNYADA BÖYLE',540,350,56,'#ffffff',14); k.yaz('BİR ŞEY YOK!',540,420,64,'#ffde3a',14)
    for x in(140,540,940): kutu(k,x-120,1100,x+120,1130,'#8a5a30',None,8); k.cizgi([(x,1130),(x,1240)],14,.9,.9,c='#6b3f1f')
    for x in(80,200,480,600,880,1000): k.dol([(x-14,1080),(x+14,1080),(x+10,1100),(x-10,1100)],'#c9281e'); k.cizgi([(x-14,1080),(x+14,1080),(x+10,1100),(x-10,1100),(x-14,1080)],5,.9,.9)
    R(k,0,1240,W,H,'#a86a3a'); [k.cizgi([(0,y),(W,y)],5,.5,.5,c='#7a4a22',ham=True) for y in range(1300,H,90)]; k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def f_hal(k):
    R(k,0,0,W,H,'#d8e4ea'); k.nokta((0,0,W,700),20,lambda x,y:.15,'#a8bcc8',.6)
    k.dol([(0,200),(W/2,60),(W,200),(W,260),(0,260)],'#8a96a8',ham=True); k.cizgi([(0,200),(W/2,60),(W,200)],10,.9,.9,ham=True)
    [ (k.cizgi([(x,260),(x,1240)],18,.9,.9,c='#6a7488')) for x in(60,540,1020)]
    kutu(k,80,320,520,420,'#2f6f3a',None,8); k.yaz('MEYVE HALİ',300,395,60,'#ffffff',14)
    for j in range(3):
        for i in range(4): kasa(k,140+i*230,1180-j*95,.7)
    R(k,0,1240,W,H,'#9aa0aa'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#6a707a',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def kamyon(k,x,y,s=1.,yuk=True):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s)
    kutu(k,-420,-330,120,-60,'#e8e0d0','#c8c0b0',10)
    if yuk: [kasa(k,-330+i*150,-75,.42) for i in range(4)]
    kutu(k,120,-260,330,-60,'#3f62a8','#2b4680',10); kutu(k,160,-235,300,-150,'#bfe3f2',None,7)
    for xx in(-300,-40,230): k.c.drawCircle(xx,-50,62,k.boya(k.mur)); k.c.drawCircle(xx,-50,46,k.boya('#3a3a44')); k.c.drawCircle(xx,-50,18,k.boya('#c8c8d0'))
    c.restore()
def f_yol(k):
    R(k,0,0,W,H,'#8fd3ef'); k.c.drawCircle(200,240,80,k.boya('#fff3b8'))
    P=[(0,700)]+[(x,700-50*math.sin(x/300)) for x in range(0,W+60,60)]+[(W,H),(0,H)]; k.dol(P,'#7fae5a',ham=True); k.cizgi(P[:-2],8,.9,.9,ham=True)
    for i in range(7): agac(k,40+i*170,860,.38)
    k.dol([(420,760),(660,760),(W+200,H),(-200,H)],'#5a5e70',ham=True); k.cizgi([(420,760),(-200,H)],10,.9,.9); k.cizgi([(660,760),(W+200,H)],10,.9,.9)
    [k.dol([(536-4*(y-760)/30,y),(544+4*(y-760)/30,y),(546+5*(y-760)/30,y+40+(y-760)*.12),(534-5*(y-760)/30,y+40+(y-760)*.12)],'#ffffff',ham=True) for y in range(780,H,200)]
def f_kasa(k):
    R(k,0,0,W,H,'#f4ead8'); k.nokta((0,0,W,1240),22,lambda x,y:.12,'#d9c8a8',.6)
    for j,y in enumerate((420,700)):
        kutu(k,30,y-20,W-30,y+14,'#b0b8c8',None,8)
        [ (k.c.drawCircle(80+i*70,y-46,26,k.boya(k.mur)),k.c.drawCircle(80+i*70,y-46,20,k.boya(['#ff8f1f','#5fd06a','#ffde3a','#e8401e'][(i+j)%4]))) for i in range(14)]
    kutu(k,80,1000,1000,1180,'#5a6a88','#46546e',10); kutu(k,600,880,820,1000,'#2a2a3a',None,8); kutu(k,620,895,800,960,'#5fd06a',None,5)
    R(k,0,1240,W,H,'#e0e4ea'); [k.cizgi([(x,1240),(x+(x-W/2)*.8,H)],6,.6,.6,c='#b8bec8',ham=True) for x in range(0,W+1,120)]; k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def tl40(k,x,y,s=1.,ac=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s)
    for i,(dx,dy) in enumerate(((0,0),(14,-10))): kutu(k,-120+dx,-60+dy,120+dx,60+dy,'#bfe0b0','#9cc890',8); k.c.drawCircle(dx,dy,34,k.boya('#7fae5a')); k.yaz('20',dx-80,dy+16,40,'#2f6f3a',0)
    c.restore()
# ---------------- sahneler ----------------
def elde(f): return {1:lambda kk,u: (kk.c.save(),kk.c.translate(*map(float,u[0])),f(kk),kk.c.restore())}
def el_mand(k): mand(k,0,0,60)
def el_kasa(k): kasa(k,0,120,1.5)
def el_cay(k): k.dol([(-34,-70),(34,-70),(24,40),(-24,40)],'#c9281e'); k.cizgi([(-34,-70),(34,-70),(24,40),(-24,40),(-34,-70)],10,.9,.9); k.dol([(-50,40),(50,40),(50,58),(-50,58)],'#e8e0d0')
def el_para(k): tl40(k,40,0,1.6,0)
def el_para_a(k): k.c.scale(-1,1); tl40(k,-40,0,1.6,0)
def el_fis(k): kutu(k,-70,-160,90,120,'#fffdf5',None,10); [k.cizgi([(-40,-110+j*50),(60,-110+j*50)],8,.6,.6,c='#8a7a6a',ham=True) for j in range(5)]
def s1(k,t,L):  # dalinda 10
    kam(k,1.04-.04*t/L,cx=640,cy=1100); fon(k,'bahce',f_bahce)
    agac(k,880,1450,1.45,np.random.default_rng(5))
    a=(math.sin(t*3)+1)/2; golge(k,600,1440,170)
    insan(k,'ciftci',600,1440,.56,dict(yaw=.35,I=dict(gul=.5),sag=(250,-330+40*a),sol=(-120,160)),on=elde(el_mand))
    kasa(k,560,1440,.9); fiyat(k,520,1200,'10 ₺',b=100)
    etiket(k,540,250,'DALINDA',None,76)
def s2(k,t,L):  # markette 50
    kam(k,1.0+.05*t/L,cx=600,cy=1000); fon(k,'market',f_market)
    kasa(k,850,1240,.9); fiyat(k,850,800,'50 ₺',b=120,ac=5)
    golge(k,500,1440,170); insan(k,'musteri',500,1440,.56,dict(yaw=.45,I=dict(sok=1,agiz=.8),sag=(170,30),sol=(-130,220)),on=elde(el_mand))
    efekt(k,'NE?!',560,620,130,'#e8401e',t,-8)
    etiket(k,540,330,'MARKETTE',None,76)
def s3(k,t,L):  # bakan bile dayanamadi
    kam(k,1.0+.04*t/L,cx=560,cy=800); fon(k,'kahve',f_kahve)
    q=math.sin(t*6)
    golge(k,460,1440,150); insan(k,'kahve1',460,1440,.5,dict(yaw=.3,I=dict(kizgin=.6,agiz=.4+.3*q),sag=(200,-330+20*q),sol=(-130,200)))
    golge(k,760,1440,150); insan(k,'kahve2',760,1440,.5,dict(yon=-1,yaw=-.4,I=dict(sok=.8),sag=(140,40),sol=(-130,200)),on=elde(el_cay))
    golge(k,960,1440,130); insan(k,'kahve3',960,1440,.44,dict(yon=-1,yaw=-.5,I=dict(gul=.6),sag=(140,40),sol=(-130,200)),on=elde(el_cay))
def s4(k,t,L):  # aradaki 40 kim cebe
    kam(k,1); fon(k,'isin',lambda q:isin(q,W/2,760,'#ff8f1f','#ffab4a',28,'#ffe0a0',950))
    v=math.sin(t*3); k.yaz('40 ₺',W/2,560,130,'#ffffff',36)
    golge(k,330,1440,150); insan(k,'halci',330+10*v,1440,.5,dict(yaw=.5,I=dict(kizgin=.7,kas=.8),sag=(300,-80),sol=(-130,200)),on=elde(el_para))
    golge(k,780,1440,150); insan(k,'marketci',780+10*v,1440,.5,dict(yon=-1,yaw=-.5,I=dict(kizgin=.7,kas=.8),sag=(300,-80),sol=(-130,200)))
    efekt(k,'?',W/2,380,170,'#ffffff',t,4)
def s5(k,t,L,T0=0):  # halci
    kam(k,1.02,cx=600,cy=1000); fon(k,'hal',f_hal)
    a=(math.sin(t*4)+1)/2; golge(k,640,1440,170)
    insan(k,'halci',640,1440,.55,dict(yaw=.45,I=dict(kas=.6,agiz=.3),sag=(180,40-30*a),sol=(-110,190)),on=elde(el_kasa))
    kelimeler=[('TOPLAMA',B('toplama')),('NAKLİYE',B('nakliye')),('KASA',B('kasa')),('FİRE',B('fire'))]
    for i,(s_,t0) in enumerate(kelimeler):
        z=yay(t+T0-t0,0,.25,1) if t+T0>=t0 else 0
        z>.05 and etiket(k,330+(i%2)*420,520+(i//2)*150,s_,None,64,z,(-4,4)[i%2],('#ffde60','#bfe3f2','#ffd0e0','#c8f0c0')[i])
    if t+T0>=B('fire'): kasa(k,930,1440,.7,True,curuk=3)
def s6(k,t,L):  # nakliye
    kam(k,1.0+.04*t/L,cx=540,cy=1100); fon(k,'yol',f_yol)
    y=1000+260*t/L; kamyon(k,560,y,.55+.25*t/L)
    etiket(k,540,330,'NAKLİYE',None,70)
def s7(k,t,L):  # market masraflari
    kam(k,1.0,cx=600,cy=1000); fon(k,'kasa',f_kasa)
    q=abs(math.sin(t*6)); golge(k,820,1440,160); insan(k,'marketci',820,1440,.52,dict(yon=-1,yaw=-.4,I=dict(kas=.6,agiz=.3+.4*q),sag=(230,-320),sol=(-130,200)))
    golge(k,520,1440,140); insan(k,'kasiyer',520,1440,.46,dict(yaw=.3,I=dict(gul=.3),sag=(220,40+20*math.sin(t*8)),sol=(-130,200)),on=elde(el_mand))
    for i,(s_,w_) in enumerate((('KİRA','kira'),('ELEKTRİK','elektrik'),('MAAŞ','maaş'))):
        t0=B(w_); tt=t+B('Market')
        if tt>=t0: etiket(k,330+i*190,420+i*150,s_,None,62,yay(tt-t0,0,.25,1),(-5,3,-2)[i],('#ffde60','#bfe3f2','#ffd0e0')[i])
def s8(k,t,L):  # ciftci zararina
    kam(k,1.03-.03*t/L,cx=640,cy=1100); fon(k,'bahce',f_bahce)
    golge(k,470,1440,160); insan(k,'ciftci',470,1440,.52,dict(yaw=.35,I=dict(kir=1),sag=(270,0),sol=(-130,200)),on=elde(el_kasa))
    golge(k,880,1440,160); insan(k,'halci',880,1440,.52,dict(yon=-1,yaw=-.35,I=dict(gul=.6),sag=(250,20),sol=(-130,200)),on=elde(el_para_a))
    fiyat(k,660,820,'HALDE 2-5 ₺',b=80)
def s9(k,t,L):  # herkes hakli
    kam(k,1); fon(k,'isin2',lambda q:isin(q,W/2,820,'#1f3a6b','#2b4f8a',26,'#8fb0e0',950))
    for i,(x,ad) in enumerate(((330,'ciftci'),(620,'halci'),(900,'marketci'))):
        q=math.sin(t*5+i*2); golge(k,x,1440,130)
        insan(k,ad,x,1440,.44,dict(yaw=(.4,0,-.4)[i],yon=(1,1,-1)[i],I=dict(kizgin=.5,agiz=.3+.3*q),sag=(180,-150+30*q),sol=(-130,200)),on=elde(el_fis))
    efekt(k,'HERKES HAKLI!',W/2,380,96,'#ffde3a',t,-4)
def s10(k,t,L):  # senin masrafini hesaplayan yok
    kam(k,1.0+.05*t/L,cx=660,cy=1000); fon(k,'kasa',f_kasa)
    golge(k,520,1440,140); insan(k,'kasiyer',520,1440,.46,dict(yaw=.3,I=dict(gul=.5),sag=(220,40+20*math.sin(t*8)),sol=(-130,200)))
    n=min(1,t/L); kutu(k,680,1000,760,1000+420*n,'#fffdf5',None,7); [k.cizgi([(695,1030+j*36),(745,1030+j*36)],5,.6,.6,c='#8a7a6a',ham=True) for j in range(int(11*n))]
    golge(k,880,1440,160); insan(k,'musteri',880,1440,.52,dict(yon=-1,yaw=-.4,I=dict(kir=.8,sok=.4),sag=(150,-330),sol=(-130,200)))
def s11(k,t,L):  # 40 lirayi sen oduyorsun
    kam(k,1.08-.06*t/L,cx=680,cy=1050); fon(k,'kasa',f_kasa)
    golge(k,500,1440,140); insan(k,'kasiyer',500,1440,.46,dict(yaw=.3,I=dict(gul=.7),sag=(250,-20),sol=(-130,200)))
    golge(k,860,1440,160); insan(k,'musteri',860,1440,.52,dict(yon=-1,yaw=-.4,I=dict(kir=.6),sag=(290,-40),sol=(-130,200)),on=elde(el_para_a))
    fiyat(k,660,820,'-40 ₺',b=110,ac=-6)
def s12(k,t,L):  # sence 40 lira kimin cebine
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'isin3',lambda q:isin(q,W/2,760,'#2f6f3a','#3f8a4a',26,'#c8f0c0',950))
    for i,(x,ad) in enumerate(((470,'ciftci'),(700,'halci'),(930,'marketci'))):
        q=math.sin(t*4+i*2); golge(k,x,1440,110); insan(k,ad,x,1440,.38,dict(yaw=(.4,0,-.4)[i],yon=(1,1,-1)[i],I=dict(sok=.6,agiz=.3),sag=(240,-160+40*q),sol=(-130,200)))
    tl40(k,W/2,720+20*math.sin(t*3),1.1,ac=6*math.sin(t*2)); efekt(k,'?',W/2,400,170,'#ffffff',t,4)
def s5a(k,t,L): s5(k,t,L,B('Halci'))
def s5b(k,t,L): s5(k,t,L,B('kasa'))
SB=[(s1,0),(s2,B('markette')),(s3,B('Bakan')),(s4,B('Peki')),(s5a,B('Halci')),(s6,B('nakliye')),(s5b,B('kasa')),(s7,B('Market')),(s8,B('Çiftçi')),(s9,B('Herkesin')),(s10,B('Bir')),(s11,B('kırk',1)),(s12,B('Sence'))]
if __name__=='__main__': calis(SB)
