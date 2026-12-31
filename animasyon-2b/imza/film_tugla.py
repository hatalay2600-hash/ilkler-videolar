"""EN (Avrupa): pencere vergisi. Ingiltere 1696-1851. Kaynak: UK Parliament, National Archives, Hansard 24 Feb 1848, Wikipedia Window tax; Crystal Palace Hyde Park 1851."""
from motor import *
q=math.sin; pi=math.pi
ayar('tugla',['BRICKING','EXPENSIVE','TAXED','DARK','1747','NINE','TENTH','TEN','COUNTED','BRICKS','GOODBYE','FEWER','DAMP','STUFFY','SICK','FIFTY-FIVE','DIED','1851','GLASS','COUNT','WINDOWS','WINDOW'],dil='en')
_K=('#fbd0ae','#e39c78','#c0705a')
KADRO.update(ing=dict(sac='yatik',srenk='#7a3f1c',isik='#c98350',ust='onluk',palto=('#4f7f5a','#33583c'),kravat='#fffdf5',pant='#d8bd84',pabuc='#1c1218',ten=('#f6c39a','#d98d66','#b5654a'),sis=1.06),
 vergici=dict(sac='kivir',srenk='#e8e4dc',isik='#ffffff',gozluk=1,sapka='ucgen',ust='onluk',palto=('#b8322a','#7d1f1a'),kravat='#fffdf5',pant='#3a3444',pabuc='#1c1218',ten=('#f9cfae','#e09a78','#bb6e55')),
 hanim=dict(sac='topuz',srenk='#d9a03a',isik='#fff0a0',kadin=1,ust='tunik',uzunluk=1,uzunkol=1,renk=('#4a78c0','#2f5290'),kusak='#fffdf5',cubbe='#fff4dc',pabuc='#3a2418',pant='#fffdf5',ten=('#fbd0b2','#e6a07e','#c4735c')),
 oglan18=dict(ufak=1,sac='dagin',srenk='#8a4a1e',isik='#d08a4a',cil=1,genc=1,ust='yelek',kravat='#c9281e',pant='#5a4a3c',pabuc='#1c1218',ten=_K,boy=.62,basb=1.42),
 komsu1=dict(sac='kel',srenk='#8f4a22',isik='#d08a4a',sakal=1,ust='yelek',kravat='#5a7a3a',pant='#5a4a3c',ten=('#f6c39a','#d98d66','#b5654a'),sis=1.18),
 komsu2=dict(sac='orgu',srenk='#2a1a14',isik='#7a5a4a',kadin=1,ust='tunik',uzunluk=1,uzunkol=1,renk=('#d9853a','#9a5a22'),kusak='#fffdf5',cubbe='#fffdf5',pabuc='#3a2418',pant='#fffdf5',ten=('#f7c9a2','#dc946c','#b5654a')),
 mimar=dict(sac='kivir',srenk='#c9a87a',isik='#f0dcb8',ust='onluk',palto=('#7a5aa8','#533a78'),kravat='#fffdf5',pant='#3a3444',pabuc='#1c1218',ten=(TEN,TENG,TENG2),sis=1.12),
 doktor=dict(sac='kisa',srenk='#5a3218',isik='#b87a45',sakal=1,biyik=1,sapka='silindir',ust='onluk',palto=('#3a4a6b','#26324a'),kravat='#c9281e',pant='#2a2a36',pabuc='#1c1218',ten=('#f6c39a','#d98d66','#b5654a'),sis=1.08),
 hasta=dict(sac='dagin',srenk='#3a2418',isik='#7a5a45',ust='tunik',uzunkol=1,uzunluk=1,renk=('#fffaf0','#c9d3e6'),pant='#000000',ten=('#cfe0a0','#9ab56a','#6f8a48')),
 bey51=dict(sac='kabarik',srenk='#a34a1e',isik='#ef9a52',biyik=1,sapka='silindir',ust='onluk',palto=('#2f7f86','#1c5459'),kravat='#ffd64a',pant='#5a4a3c',pabuc='#1c1218',ten=_K),
 bugunk=dict(sac='dalga',srenk='#8a2f1c',isik='#e8794a',kadin=1,ust='kazakk',kravat=None,pant='#2f4a6b',ten=('#fbd0b2','#e6a07e','#c4735c')),
 merakli=dict(sac='kabarik',srenk='#2a1c18',isik='#7a5a45',genc=1,gozluk=0,ust='kazak',kravat=None,pant='#4d5b78',ten=_K))
def hed(X,Y,x,y,s,b=1.): return ((X-x)/(s*b),(Y-(y-780*b*s))/(s*b))
def ortu(k,x0,y0,x1,y1,c='#c9623a',g='#a84a2a',n=1.,bh=34,bw=78,w=6):
    "tugla orgu, alttan n orani kadar dolar"
    R_=int(round((y1-y0)/bh)); bh=(y1-y0)/R_; tot=n*R_; k.kes([(x0,y0,1),(x1,y0,1),(x1,y1,1),(x0,y1,1)]); r=np.random.default_rng(int(x0+y0)%97)
    for i in range(R_):
        if i>=tot: break
        y=y1-(i+1)*bh; ucu=x0+(x1-x0)*min(1,tot-i); x=x0-(bw/2 if i%2 else 0)
        while x<ucu-4:
            cc=[c,g,koyu(c,1.0),koyu(c,.92)][int(r.integers(0,4))]; k.dol([(x,y),(min(ucu,x+bw),y),(min(ucu,x+bw),y+bh),(x,y+bh)],cc,ham=True); k.cizgi([(x,y),(min(ucu,x+bw),y),(min(ucu,x+bw),y+bh),(x,y+bh),(x,y)],w,.95,.95,ham=True,c='#5a2418'); x+=bw
    k.bit()
def pen(k,x,y,w,h,d=0.,isik_='#8fdcf5',cer=1,no=None,kir=0,wn=9):
    "surme pencere, d=tugla dolulugu"
    b=max(8,w*.08); cer and kutu(k,x-b,y-b,x+w+b,y+h+b,'#fffdf5','#d8dce8',wn); R(k,x,y,x+w,y+h,isik_); k.dol([(x+w*.1,y+h*.55),(x+w*.5,y),(x+w*.72,y),(x+w*.1,y+h*.86)],'#ffffff',.55,ham=True)
    [k.cizgi([(x+w*i/3,y),(x+w*i/3,y+h)],wn*.75,.95,.95,ham=True) for i in(1,2)]; [k.cizgi([(x,y+h*i/4),(x+w,y+h*i/4)],wn*(.75 if i!=2 else 1.2),.95,.95,ham=True) for i in(1,2,3)]
    d>0 and ortu(k,x,y,x+w,y+h,n=d,bh=max(13,h/11),bw=max(26,w/3.4),w=max(3,wn*.55)); k.cizgi([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],wn,.95,.95,ham=True)
    if no: k.yaz(str(no),x+w/2,y+h/2,min(w,h)*.8,'#ffffff',min(w,h)*.2)
def kapi(k,x,y,w,h,c='#2f5f8a'): kutu(k,x-14,y-h-40,x+w+14,y,'#fffdf5','#d8dce8',11); kutu(k,x,y-h,x+w,y,c,koyu(c,.7),11); [k.cizgi([(x+w*a,y-h*b),(x+w*(a+.32),y-h*b),(x+w*(a+.32),y-h*(b-.3)),(x+w*a,y-h*(b-.3)),(x+w*a,y-h*b)],6,.9,.9,ham=True) for a in(.12,.56) for b in(.9,.45)]; daire(k,x+w*.86,y-h*.48,9,'#f2c14a',3); k.dol([(x-26,y-h-40),(x+w/2,y-h-96),(x+w+26,y-h-40)],'#fffdf5',ham=True); k.cizgi([(x-26,y-h-40),(x+w/2,y-h-96),(x+w+26,y-h-40),(x-26,y-h-40)],11,.9,.9,ham=True)
def cephe(k,x0,x1,y0,y1=1240,c='#d9a878',g='#b88654',cat='#5a4a5a'):
    kutu(k,x0,y0,x1,y1,c,None,15); r=np.random.default_rng(int(x0)%50+3); [k.cizgi([(a,b),(a+46,b)],6,.7,.7,ham=True,c=g) for a,b in zip(r.uniform(x0+14,x1-70,int((x1-x0)*(y1-y0)/14000)),r.uniform(y0+40,y1-20,2000))]; k.nokta((x0+(x1-x0)*.6,y0,x1,y1),22,lambda x,y:.30*(x-x0-(x1-x0)*.6)/((x1-x0)*.4),g,.8); [kutu(k,x-20 if x==x0 else x-26,y,x+26 if x==x0 else x+20,y+44,'#fffdf5',None,6) for x in(x0,x1) for y in range(int(y0+60),int(y1-50),104)]
    Q=[(x0-40,y0),(x0+50,y0-150),(x1-50,y0-150),(x1+40,y0)]; k.dol(Q,cat,ham=True); [k.cizgi([(x0+30-i*14,y0-116+i*36),(x1-30+i*14,y0-116+i*36)],6,.9,.9,ham=True,c=koyu(cat,.6)) for i in range(3)]; k.cizgi(Q+[Q[0]],14,.95,.95,ham=True); kutu(k,x0-44,y0-6,x1+44,y0+28,'#fffdf5','#d8dce8',12); [(kutu(k,x,y0-260,x+74,y0-130,'#a8553a','#7a3a24',12),[kutu(k,x+8+30*j,y0-296,x+30+30*j,y0-256,'#d98a5a',None,7) for j in(0,1)]) for x in(x0+70,x1-150)]
def gok(k,a='#8fd8f0',n='#3f9fc8',z='#c8c0b0',zc='#948a78',bul=1):
    R(k,0,0,W,1240,a); k.nokta((0,0,W,800),24,lambda x,y:max(0,.4*(1-y/800)),n,.9); bul and [(k.dol([(x-150*s,y+40*s),(x-120*s,y-40*s),(x-30*s,y-80*s),(x+60*s,y-70*s),(x+150*s,y-10*s),(x+150*s,y+40*s)],'#ffffff'),k.cizgi([(x-150*s,y+40*s),(x-120*s,y-40*s),(x-30*s,y-80*s),(x+60*s,y-70*s),(x+150*s,y-10*s),(x+150*s,y+40*s)],10,kapali=True)) for x,y,s in((160,190,.8),(930,130,.7))]
    R(k,0,1240,W,H,z); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); r=np.random.default_rng(3)
    for i in range(9):
        y=1255+i*i*7+i*28; x=-60-r.uniform(0,80)
        while x<W: w=r.uniform(90,160)*(1+i*.12); h_=24+i*8; P=[(x+8,y+4),(x+w-10,y),(x+w-4,y+h_-4),(x+w*.5,y+h_),(x+4,y+h_-5)]; k.dol(P,[z,koyu(z,.94),koyu(z,.88)][int(r.integers(0,3))]); k.cizgi(P,6,kapali=True,c=zc); x+=w
def f_yatak(k,kar=0):   # yatak odasi
    d,dn,zm=[('#6fb0a0','#3f8272','#b8804a'),('#2a3350','#161c34','#4a3a4a')][kar]; R(k,0,0,W,1240,d); [ (k.dol([(x,y-20),(x+13,y),(x,y+20),(x-13,y)],dn,ham=True),k.cizgi([(x,y+22),(x,y+44)],5,.5,.5,c=dn)) for i,x in enumerate(range(40,1080,108)) for y in range(70+(i%2)*62,1020,124)]; kutu(k,-20,1030,1100,1244,('#fffdf5','#4a5270')[kar],None,13); [k.cizgi([(x,1060),(x+120,1060),(x+120,1210),(x,1210),(x,1060)],7,.9,.9,ham=True,c=('#c0b8a8','#2a3048')[kar]) for x in range(20,1080,160)]
    R(k,0,1240,W,H,zm); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.4,H)],9,.9,.9,ham=True,c=koyu(zm,.7)) for x in range(-300,1400,150)]
def yatak(k,x,y,s=1.,kar=0):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); a,b,e=[('#c9466a','#8f2a48','#8a5230'),('#5a3a5a','#3a2440','#3a2a34')][kar]; kutu(k,-30,-560,30,0,e,None,13); kutu(k,-6,-420,40,-60,e,None,13); kutu(k,20,-210,520,-60,a,b,14); k.dol([(20,-250),(180,-262),(190,-190),(20,-190)],('#ffffff','#8a90a8')[kar]); k.cizgi([(20,-250),(180,-262),(190,-190),(20,-190)],12,kapali=True); [k.cizgi([(a_,-200),(a_+16,-70)],8,.2,.2) for a_ in(260,350,440)]; kutu(k,500,-330,548,0,e,None,13); c.restore()
def mala(k,x,y,ac,s=1.): c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); k.cizgi([(0,40),(0,-40)],30,.95,.95,ham=True); k.cizgi([(0,40),(0,-40)],15,.95,.95,ham=True,c='#a8693a'); Q=[(0,-150),(44,-60),(-44,-60)]; k.dol(Q,'#c9d3dc',ham=True); k.cizgi(Q+[Q[0]],11,.95,.95,ham=True); c.restore()
def tek(k,x,y,s=1.,ac=0): c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); kutu(k,-66,-30,56,30,'#c9623a',None,12); k.dol([(-66,-30),(-46,-52),(76,-52),(56,-30)],'#e07f52',ham=True); k.dol([(56,-30),(76,-52),(76,8),(56,30)],'#8f3f24',ham=True); [k.cizgi(e,11,.95,.95,ham=True) for e in([(-66,-30),(-46,-52),(76,-52),(56,-30)],[(76,-52),(76,8),(56,30)])]; c.restore()
def para(k,x,y,r,a=0): c=k.c; c.save(); c.translate(x,y); c.scale(max(.15,abs(math.cos(a))),1); daire(k,0,0,r,'#ffcf3a',max(5,r*.12)); k.c.drawCircle(0,0,r*.66,k.boya('#e0a02a')); k.yaz('£',0,0,r*1.05,'#ffe98a',0) if r>20 else None; c.restore()
def fiyat(k,x,y,s1,s2,z,c='#ff5c48',ac=8):
    if z<.04: return
    cv=k.c; cv.save(); cv.translate(x,y); cv.rotate(ac); cv.scale(z,z); k.cizgi([(0,-190),(0,-90)],9,.9,.9,ham=True); P=[(0,-120),(150,-40),(150,150),(-150,150),(-150,-40)]; k.dol(P,c,ham=True); k.cizgi(P+[P[0]],15,.95,.95,ham=True); daire(k,0,-70,16,'#ffffff',6); b=min(110,230/en(s1,100)*100); k.yaz(s1,0,26 if s2 else 50,b,'#ffffff',b*.2); s2 and k.yaz(s2,0,112,min(48,250/en(s2,100)*100),k.mur); cv.restore()
B=lambda s,z,n=0:bs(s,n)-bs(z)
def isikh(k,P,a=.5): k.dol(P,'#fff6b8',a,ham=True)
def s1(k,t,L):   # yatak odasinda pencereyi orer
    kam(k,1.07-.04*t/L,560,950); fon(k,'yt',f_yatak); n=min(.86,.30+.17*t+.02*q(t*8)); x0,y0,w,h=410,330,330,600; pen(k,x0,y0,w,h,n,wn=12); isikh(k,[(x0,y0),(x0+w,y0),(x0+w+150,1500),(x0+100,1500)],.34*(1-n)); [k.dol([(a,250),(a+b*120,250),(a+b*70,560),(a+b*20,980),(a,980)],'#e8b03a',ham=True) or k.cizgi([(a,250),(a+b*120,250),(a+b*70,560),(a+b*20,980),(a,980),(a,250)],12,.9,.9,ham=True) for a,b in((330,1),(824,-1))] if 0 else None
    yatak(k,40,1440,.72); X,Y,s=850,1450,1.03; golge(k,X,Y+8,170); per=.72; u=(t/per)%1; hx=x0+60+230*((t/per//1)%2)*.6+90; ty=y0+h*(1-n); v=S(.1,.5,u)-S(.72,1,u); X_=690+(hx+30-690)*v; Y_=1130+(ty-1130)*v
    f=lambda k,z:u<.68 and tek(k,float(z[0][0])-20,float(z[0][1])-6,.8,10); [tek(k,960+a*0,1470-52*i,.9,(-4,3,-2)[i]) for i,a in enumerate((0,0,0))]
    insan(k,'ing',X,Y,s,dict(yaw=-.45,egim=-7*v,bas=-3,I=dict(gul=.35,goz=-.35,kas=.2,agiz=.05,bakis=(-.8,-.3),kir=kirp(t,1.3,2.6),ter=t if t>1.2 else 0),sol=hed(X_,Y_,X,Y,s),sag=(120,200+20*q(t*9)),elt=('acik','yumruk')),{0:f,1:lambda k,z:mala(k,float(z[0][0])+4,float(z[0][1])-10,-20,.95)})
def s2(k,t,L):   # cam saglam: tin; sonra fiyat etiketi
    e=B("It's expensive.","It isn't"); kam(k,1.02+.04*t/L,560,850); fon(k,'z2',lambda z:isin(z,560,800,'#e0862a','#f2a040',28,'#fff6c8',950)); pen(k,330,330,470,800,0,wn=16); p=t-.42; X=870-60*S(.15,.4,t); c=k.c; uzuv(k,(1220,1180),(1110,1000),(X+90,880),[160,150,136,124,112],'#4f7f5a','#33583c') if t<e else None
    if t<e: c.save(); c.translate(X+80,872); c.rotate(118); kutu(k,-64,-22,64,24,'#ffffff','#cdd8ea',11); c.restore(); elcik(k,(X+60,860),112,'isaret',KADRO['ing'],1,2.6); efekt(k,'TING!',560,270,150,'#ffffff',p,-6); 0<p<.7 and [k.cizgi([(690+math.cos(a)*50,800+q(a)*50),(690+math.cos(a)*110,800+q(a)*110)],14,.3,.3,c='#ffffff') for a in np.linspace(0,2*pi,8)[:-1]]
    else: p=t-e; fiyat(k,565,700,'£££','WINDOW',1.75*min(1.1,yay(p,.02,2.4,7)),'#e0342c',8+7*math.exp(-3*p)*q(p*14)); [para(k,565+math.cos(a)*(330+20*q(t*5)),720+q(a)*(420),44,t*6+i) for i,a in enumerate(np.linspace(.4,6.6,8)[:-1]) if p>.15]
def s3(k,t,L):   # kral damgalar: TAX
    kam(k,1.03,560,900); fon(k,'s3',lambda z:(gok(z),cephe(z,330,1000,560))); g=bs('taxed')-bs('England'); d=t-g; P=[(400+i*200,640+j*240) for j in(0,1) for i in(0,1,2)]
    for i,(x,y) in enumerate(P): pen(k,x,y,126,176,0)
    kapi(k,600,1240,120,130) if 0 else None
    for i,(x,y) in enumerate(P):
        z=min(1.1,yay(t,g+.09*i-.05,2.6,9)); z>.05 and (k.c.save(),k.c.translate(x+63,y+88),k.c.rotate(-12),k.c.scale(z,z),kutu(k,-88,-42,88,42,'#ffffff',None,10),k.cizgi([(-78,-32),(78,-32),(78,32),(-78,32),(-78,-32)],7,.95,.95,ham=True,c='#d3291f'),k.yaz('TAX',0,0,70,'#d3291f'),k.c.restore())
    i=max(0,min(5,int((t-g+.05)/.09))) if d>-.1 else 0; hx,hy=(P[i][0]+63,P[i][1]+60) if d<.55 else (1000,300); u=S(g-.35,g-.02,t); hx=1150+(hx-1150)*u; hy=250+(hy-250)*u; c=k.c; uzuv(k,(1250,100),(hx+230,hy-250),(hx+70,hy-110),[180,170,150,136,124],'#8d2a6b','#5f1848'); c.save(); c.translate(hx+60,hy-96); c.rotate(38); kutu(k,-80,-30,80,30,'#fffdf5','#d8dce8',12); [c.drawCircle(a,0,8,k.boya(k.mur)) for a in(-50,-10,30)]; c.restore(); elcik(k,(hx+44,hy-80),30,'yumruk',KADRO['ing'],1,2.3); kutu(k,hx-30,hy-40,hx+34,hy+20,'#a8693a','#744322',11)
    etiket(k,330,300,'ENGLAND','1696',92,min(1.06,yay(t,.05,2.6,8)),-4)
def goz2(k,x,y,s,t,bx=0,kir=0):
    for a in(-1,1):
        if kir: k.cizgi([(x+a*44*s-34*s,y),(x+a*44*s+34*s,y)],12*s,.4,.4,c='#ffffff'); continue
        k.c.save(); k.c.translate(x+a*44*s,y); k.c.scale(1,1.15); k.c.drawCircle(0,0,36*s,k.boya('#ffffff')); k.c.drawCircle(bx*12*s,4*s,17*s,k.boya('#120d14')); k.c.restore()
def s4(k,t,L):   # karanlikta gozler, sonra mum
    fon(k,'kr',lambda z:(R(z,0,0,W,H,'#0e1022'),z.nokta((0,0,W,H),30,lambda x,y:.12,'#232a4a',.9))); g=1.05; m=S(g,g+.12,t); kam(k,1.+.04*t/L,560,900)
    if m>0: k.c.save(); R(k,0,0,W,H,'#241a2a'); [k.c.drawCircle(560,1010,r_,k.boya(cc,a)) for r_,cc,a in((760+20*q(t*13),'#5a3420',.55),(560+18*q(t*11),'#8a5224',.6),(380+14*q(t*17),'#c98030',.55))]; k.c.restore(); insan(k,'ing',330,1500,1.0,dict(yaw=.4,I=dict(uzgun=1,kas=.7,goz=0,agiz=.05,bakis=(.8,.2),kir=kirp(t,1.7)),sol=(-120,300),sag=(110,300))); insan(k,'hanim',800,1500,.96,dict(yon=-1,yaw=.4,I=dict(uzgun=1,kas=.7,goz=0,bakis=(.8,.1)),sol=(-110,300),sag=(120,300))); insan(k,'oglan18',565,1540,1.02,dict(yaw=.1*q(t*4),I=dict(goz=.3,kas=.7,agiz=.1,bakis=(0,-.4)),sol=(-120,310),sag=(130,60)),{1:lambda k,z:mum(k,float(z[0][0]),float(z[0][1])-20,1.0,t)})
    else: [goz2(k,x,y,s,t,q(t*4+i),kirp(t,.35+.2*i,.8)) for i,(x,y,s) in enumerate(((345,620,1.15),(800,640,1.05),(570,980,.85)))]
    efekt(k,'?',900,320,240,'#ffe03a',t-.3,10)
def mum(k,x,y,s,t): c=k.c; c.save(); c.translate(x,y); c.scale(s,s); kutu(k,-20,-110,20,10,'#fff6dc','#d8c8a0',9); P=[(0,-210+8*q(t*17)),(24,-150),(0,-116),(-24,-150)]; k.dol(P,'#ff9a2a'); k.cizgi(P,9,kapali=True); k.dol([(0,-180),(11,-146),(0,-124),(-11,-146)],'#fff3a0'); c.restore()
def dokuz(k,x0=390,y0=560,n=9,t=9,no=0,kd=0):
    for i in range(9):
        z=1.; x,y=x0+(i%3)*196,y0+(i//3)*200; pen(k,x,y,112,146,0,'#8fdcf5' if not kd else '#ffb0a0')
        if no and t>no*(i)*.12+.1: k.yaz(str(i+1),x+56,y+72,100*min(1.1,yay(t,no*i*.12+.1,2.6,9)),'#ffffff',22)
def f_ev9(k): gok(k); [kutu(k,x,700,x+260,1244,c_,koyu(c_,.8),12) for x,c_ in((-60,'#a8c08a'),(1010,'#e0a08a'))]; cephe(k,340,980,500)
def s5(k,t,L):   # dokuz pencere ucuz
    kam(k,1.03+.02*t/L,660,880); fon(k,'ev9',f_ev9); g=bs('nine')-bs('In'); dokuz(k,394,560,9,t-g,1); etiket(k,320,270,'1747',None,130,min(1.08,yay(t,.2,2.6,8)),-5); golge(k,175,1262,110); a=bs('cheap.')-bs('In'); insan(k,'ing',175,1255,.64,dict(yaw=-.2,bas=3*q(t*7)*(t>a),I=dict(gul=1,mutlu=t>a+.2,goz=-.4,kas=.3,agiz=.2*(t>a)),sol=(-150,300) if t<a else (-190,30),sag=(150,300),elt=('yumruk','yumruk'))); t>a and (fiyat(k,790,330,'2s','A YEAR',1.0*min(1.1,yay(t,a,2.4,8)),'#3fa860',-8))
def s6(k,t,L):   # onuncu acilir: hepsi oder
    a=bs('tenth,')-bs('Open'); b=bs('paid')-bs('Open'); kam(k,1.05,660,860,dx=8*q(t*60)*(b<t<b+.3)); fon(k,'ev9',f_ev9); r=t>b; dokuz(k,394,560,9,9,0,r); u=S(a-.15,a+.05,t); kutu(k,596,330,724,500,'#fffdf5','#d8dce8',11); k.dol([(570,332),(660,262),(750,332)],'#5a4a5a',ham=True); k.cizgi([(570,332),(660,262),(750,332),(570,332)],12,.95,.95,ham=True); R(k,610,344,710,486,'#2a2438'); u>0 and pen(k,610,344,100,142,0,'#8fdcf5' if not r else '#ffb0a0',0); u<1 and [kutu(k,610+x*50*(1-u)+x*0,344,660+x*50*(1-u)+0,486,'#7a4a2a',None,8) for x in(0,1)] if u<.98 else None
    a<t and k.yaz('10',660,414,(110 if not r else 90)*min(1.12,yay(t,a,2.6,9)),'#ffe03a',24)
    if r:
        for i in range(9): x,y=450+(i%3)*196,633+(i//3)*200; k.yaz('£',x,y,120*min(1.15,yay(t,b+.05*i,2.6,9)),'#ff4a3c',24)
        [para(k,(450+(i%3)*196)+(((i*37)%7)-3)*90*(t-b-.03*i),633+(i//3)*200-520*(t-b-.03*i)+900*(t-b-.03*i)**2,34,t*9+i) for i in range(12) if 0<t-b-.03*i<1.3 and i<9]
    golge(k,175,1262,110); insan(k,'ing',175,1255,.64,dict(yaw=.3,I=dict(sok=float(r),gul=.6*(not r),kas=.4+.6*r,goz=.9*r-.2,agiz=.7*r,bakis=(.6,-.8),ter=t if r else 0),sol=(-150,300) if not r else (-60,-40),sag=(150,300) if not r else (60,-40),elt=('yumruk','yumruk') if not r else ('acik','acik'),ela=(None,None) if not r else (150,-150))); efekt(k,'KA-CHING!',745,1320,104,'#ffe03a',t-b-.05,-5)
def defter(k,x,y,ac=0,s=1.): c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); kutu(k,-80,-100,80,60,'#7a3f2a',None,12); kutu(k,-68,-90,68,48,'#fff8ea','#e0d3b8',8); [k.cizgi([(-52+i*22,-70+j*40),(-52+i*22,-44+j*40)],7,.8,.8) for j in range(3) for i in range(4)]; [k.cizgi([(-60,-44+j*40),(22,-70+j*40)],7,.8,.8,c='#d3291f') for j in range(3)]; c.restore()
def s7(k,t,L):   # memur evin etrafinda sayar
    kam(k,1.04,600,900); fon(k,'s7',lambda z:(gok(z,'#a8dcc8','#5fa890'),cephe(z,-60,760,470,1240,'#e0b8a0','#c08a6a','#4a5a78'))); 
    for i in range(6): x,y=40+(i%3)*240,560+(i//3)*250; pen(k,x,y,140,186,0,'#ffe9a0'); 
    pt=B('counted.','So a'); w=yuru(t,110*(t<pt),1.5); X=760+130*min(1,t/pt); Y=1450; 
    # evdekiler saklanir
    dd=60*S(.5,.8,t)*(1-S(1.4,1.7,t)); k.kes([(280,560,1),(420,560,1),(420,746,1),(280,746,1)]); insan(k,'hanim',350,1140+dd*2,.50,dict(yaw=.3,I=dict(kas=1,goz=.6,bakis=(.8,.5),agiz=.1),sol=(-110,300),sag=(110,300))); k.bit(); [k.cizgi(e,8,.9,.9,ham=True) for e in([(326,560),(326,746)],[(374,560),(374,746)],[(280,653),(420,653)])]
    golge(k,X,Y+8,170); insan(k,'vergici',X,Y,1.0,dict(yon=-1,yaw=.4,bas=3*q(t*8),egim=3,I=dict(kizgin=.4,goz=-.5,agiz=.12+.2*abs(q(t*10)),gul=.3,bakis=(.8,-.5),kir=kirp(t,1.1)),sag=(200,-60+40*q(t*9)),sol=(-20,190),elt=('yumruk','isaret'),ela=(None,-160),**{z:w[z] for z in('aysol','aysag','kalca')}),{0:lambda k,z:defter(k,float(z[0][0])-10,float(z[0][1])-60,-8,.95)})
    n=int(max(0,t-.2)/.27); [efekt(k,str(i+1),110+(i%3)*240,650+(i//3)*250,150,'#ffe03a',t-.2-.27*i,6*(-1)**i) for i in range(min(6,n+1)) if i!=1 or t>.2]
def s8(k,t,L):   # sokakta herkes tugla kapar
    kam(k,1.05,560,950); fon(k,'s8',lambda z:(gok(z,'#ffd98a','#f0a050'),cephe(z,-120,420,560,1240,'#c8b8d8','#9a86b0','#5a3a4a'),cephe(z,560,1160,480,1240,'#e8c890','#c0985a','#3a5a6a'),[pen(z,x,y,96,140,d) for x,y,d in((20,640,1),(210,640,0),(20,880,.5),(620,570,1),(800,570,1),(970,570,.4),(620,800,0),(800,800,1),(970,800,0))])); k.dol([(470,1410),(560,1180),(700,1110),(850,1180),(930,1410)],'#a84a2a',ham=True); r=np.random.default_rng(7); [tek(k,float(a),float(b),.8,float(e)) for a,b,e in sorted(zip(r.uniform(520,880,26),1400-np.abs(r.uniform(0,250,26))*(1-0),r.uniform(-14,14,26)),key=lambda z:z[1]) if abs(a-700)<250*(b-1120)/290+40]
    for i,(ad,x0,y,s,yo) in enumerate((('komsu2',300,1330,.74,1),('komsu1',960,1350,.76,-1),('oglan18',480,1470,1.0,1),('ing',870,1490,.92,-1))):
        h=abs(q(t*13+i*1.3)); Y=y-26*h; golge(k,x0,y+8,120*s); insan(k,ad,x0,Y,s,dict(yon=yo,yaw=.5,egim=10*h,I=dict(kas=.8,goz=.3,agiz=.3+.2*h,bakis=(.7,.5),ter=t+i,kizgin=.4),sol=(100,190-70*h),sag=(160,190-70*h),elt=('acik','acik')),{1:lambda k,z:[tek(k,float(z[0][0])-30,float(z[0][1])-30-50*j,.95,3*(-1)**j) for j in range(2+i%2)]})
    efekt(k,'BRICKS!',560,300,190,'#ff8a5c',t-.55,-6)
def s9(k,t,L):   # yatak odasi penceresi orulur, kadin el sallar
    kam(k,1.02+.05*t/L,560,820); fon(k,'s9',lambda z:(R(z,0,0,W,H,'#d9a878'),[z.cizgi([(a,b),(a+60,b)],7,.7,.7,ham=True,c='#b88654') for a in range(-20,1080,140) for b in range(40+(a//140%2)*40,1900,96)],z.nokta((0,0,W,H),26,lambda x,y:.2*x/W,'#a87440',.8))); u=S(.12,.75,t); x0,y0,w,h=330,360,480,800; b=30; kutu(k,x0-b,y0-b,x0+w+b,y0+h+b,'#fffdf5','#d8dce8',17); R(k,x0,y0,x0+w,y0+h,'#7a5a8a'); k.kes([(x0,y0,1),(x0+w,y0,1),(x0+w,y0+h,1),(x0,y0+h,1)]); insan(k,'hanim',570,1900,1.32,dict(yaw=.1,bas=3*q(t*9),I=dict(uzgun=1,kas=.6,goz=.1,agiz=.1,bakis=(0,0)),sol=(-150,300),sag=(150+20*q(t*16),-20),elt=('yumruk','acik'),ela=(None,180+16*q(t*16)))); k.bit(); ortu(k,x0,y0,x0+w,y0+h,n=u,bh=72,bw=150,w=11); k.cizgi([(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h),(x0,y0)],16,.95,.95,ham=True); kutu(k,x0-54,y0+h+24,x0+w+54,y0+h+76,'#fffdf5','#d8dce8',15); efekt(k,'THUNK!',560,250,150,'#ffffff',t-.72,-6)
def s10(k,t,L):   # merdiven karanlikta: duser
    b=.42; kr=S(b-.05,b+.05,t); kam(k,1.04,560,950); fon(k,'s10',lambda z:(R(z,0,0,W,H,'#e8c07a'),z.nokta((0,0,W,H),26,lambda x,y:.2,'#c9924a',.8),[kutu(z,980-i*110,420+i*120,1200,560+i*120+700,'#a8693a',None,11) for i in range(9)],[z.cizgi([(980-i*110,420+i*120),(1000-i*110,180+i*120)],14,.9,.9,ham=True) for i in range(9)],z.cizgi([(1100,60),(40,1220)],36,.95,.95,ham=True),z.cizgi([(1100,60),(40,1220)],18,.95,.95,ham=True,c='#7a4322'))); pen(k,200,260,220,330,kr*1.,wn=12); p=t-b
    if p<0: insan(k,'komsu1',760+90*(-p),660+0*p,.72,dict(yon=-1,yaw=.4,I=dict(gul=.6,goz=-.4,bakis=(.7,.3)),sol=(-120,300),sag=(140,280),aysol=(-60,-60),aysag=(50,0)))
    else: k.dol([(0,0),(W,0),(W,H),(0,H)],'#0c0e22',.72,ham=True); v=min(1,p/.75); c=k.c; x,y=760-330*v,650+640*v-120*abs(q(v*3*pi)); c.save(); c.translate(x,y-300); c.rotate(-380*v); c.translate(0,300); insan(k,'komsu1',0,0,.72,dict(yaw=.2,I=dict(sok=1,kas=1,goz=1,agiz=1),sol=(-240,20),sag=(240,20),elt=('acik','acik'),aysol=(-150,-60),aysag=(140,-90))); c.restore(); [efekt(k,s_,x_,y_,b_,'#ffffff',p-z,a) for s_,x_,y_,b_,z,a in(('BUMP!',740,460,110,.12,-8),('BUMP!',560,760,120,.34,7),('BUMP!',700,1130,150,.58,-6))]
def f_insaat(k): gok(k,'#bfe4f0','#6fb0c8','#c9a878','#957048'); [kutu(k,x,820,x+240,1244,c_,koyu(c_,.8),12) for x,c_ in((-80,'#d8b0a0'),(860,'#a8b8d0'))]
def s11(k,t,L):   # yeni ev: tek minik pencere
    kam(k,1.03+.02*t/L,600,900); fon(k,'s11',lambda z:(f_insaat(z),cephe(z,440,990,540,1240,'#e8c890','#c0985a','#7a3a3a'))); fw=B('fewer','Even'); [ (k.cizgi([(x,300),(x,1240)],18,.9,.9,ham=True,c=k.mur),k.cizgi([(x,300),(x,1240)],8,.9,.9,ham=True,c='#c98f50')) for x in(400,1030)] ; kutu(k,380,980,1060,1006,'#c98f50',None,9) if t<fw else None
    z=min(1.1,yay(t,fw-.05,2.6,8)); pc=[(500,630),(670,630),(840,630),(500,850),(840,850)]
    for i,(x,y) in enumerate(pc):
        if i!=1: u=1-S(fw-.1+.08*i,fw+.1+.08*i,t); u>.02 and (k.c.save(),k.c.translate(x+55,y+70),k.c.scale(u,u),k.c.translate(-x-55,-y-70),pen(k,x,y,110,140,0),k.c.restore()); u<.98 and k.cizgi([(x+10,y+20),(x+100,y+120)],1,.1,.1)
        else: pen(k,x+34*0+z*18,y+z*24,110-z*36,140-z*48,0,'#ffe9a0')
    kapi(k,650,1240,120,220); golge(k,950,1470,170); insan(k,'mimar',945,1460,.90,dict(yon=-1,yaw=.3,bas=3*q(t*6),I=dict(gul=1,mutlu=t>fw+.4,kas=.4,goz=-.3,agiz=.2+.15*abs(q(t*9)),bakis=(.5,-.6)),sag=(170,40+16*q(t*7)),sol=(-60,230),elt=('yumruk','acik'),ela=(None,170)),{0:lambda k,z_:(k.c.save(),k.c.translate(float(z_[0][0]),float(z_[0][1])),k.c.rotate(24),kutu(k,-24,-150,24,120,'#cfe4ff','#8fb0e0',11),k.c.restore())}); t>fw and (piril_(k,743,700,70*abs(q(t*6))),) ; efekt(k,'TA-DAA!',700,340,140,'#ffffff',t-fw-.25,-5)
def piril_(k,x,y,r):
    if r<4: return
    P=[(x+(r if i%2==0 else r*.25)*math.cos(pi*i/4-pi/2),y+(r if i%2==0 else r*.25)*q(pi*i/4-pi/2)) for i in range(8)]; k.dol(P,'#fff6a0',ham=True); k.cizgi(P+[P[0]],max(4,r*.14),.95,.95,ham=True)
def f_kuf(k):
    f_yatak(k,1); ortu(k,420,340,740,860,'#8f4a3a','#6b3428',1,60,110,8); k.cizgi([(420,340),(740,340),(740,860),(420,860),(420,340)],15,.95,.95,ham=True); r=np.random.default_rng(2)
    for _ in range(26): x,y=r.choice([r.uniform(0,380),r.uniform(780,1080)]),r.uniform(60,1000); z=r.uniform(16,56); k.dol([(x+z*math.cos(a)*r.uniform(.6,1.2),y+z*q(a)*r.uniform(.6,1.2)) for a in np.linspace(0,2*pi,9)[:-1]],'#5f8a4a',.75)
    for x in(120,300,840,1000): k.dol([(x-46,1010),(x-30,960),(x,944),(x+30,960),(x+46,1010)],'#c9463a'); k.cizgi([(x-46,1010),(x-30,960),(x,944),(x+30,960),(x+46,1010)],9,kapali=True); kutu(k,x-14,1008,x+14,1046,'#f0e0c0',None,7); [k.c.drawCircle(x+a,980+b,7,k.boya('#ffffff')) for a,b in((-18,6),(6,-16),(22,10))]
def s12(k,t,L):   # karanlik, rutubetli, havasiz
    kam(k,1.03+.03*t/L,600,950); fon(k,'kuf',f_kuf); [k.c.drawCircle(640,1090,r_,k.boya('#ffb040',a)) for r_,a in((430+16*q(t*13),.16),(270+12*q(t*17),.22))]; d=B('damp','Rooms'); st=B('stuffy,','Rooms')
    if t>d-.1:
        for i,x in enumerate((180,500,700,900)): z=((t-d)*1.3+i*.27)%1; y=130+780*z*z; P=[(x,y-40),(x+20,y),(x,y+20),(x-20,y)]; k.dol(P,'#7fc8ff'); k.cizgi(P,8,kapali=True)
    X=(470,850); insan(k,'komsu2',470,1440,.90,dict(yaw=.35,I=dict(uzgun=1,kas=.6,goz=-.2,bakis=(.7,.4),kizgin=.2,gul=-.5),sol=(-100,300),sag=(60,-20 if t>st else 200),elt=('yumruk','acik'),ela=(None,170 if t>st else None))); insan(k,'komsu1',880,1440,.90,dict(yon=-1,yaw=.35,I=dict(uzgun=1,kas=.6,goz=-.3,bakis=(.7,.4),gul=-.6,agiz=.05),sol=(-110,300),sag=(70,-20 if t>st else 220),elt=('yumruk','acik'),ela=(None,170 if t>st else None))); masa_(k,540,790,1180); mum(k,660,1172,1.25,t)
    if t>st-.05: [k.cizgi(egri([(200+i*180+18*q(t*4+i+j),1000-j*70-60*((t-st)%1)) for j in range(5)]),24,.1,.1) or k.cizgi(egri([(200+i*180+18*q(t*4+i+j),1000-j*70-60*((t-st)%1)) for j in range(5)]),12,.1,.1,c='#a8d04a') for i in range(5)]; efekt(k,'PHEW...',640,280,140,'#b8d94a',t-st,-6)
    t<d and efekt(k,'DARK?',640,250,1,'#ffffff',-1); t>d and t<st and efekt(k,'DRIP DRIP',640,280,120,'#7fc8ff',t-d,-5)
def masa_(k,x0,x1,y): [kutu(k,a,y+30,a+30,y+270,'#5a3420',None,11) for a in(x0+20,x1-50)]; kutu(k,x0,y,x1,y+36,'#7a4a2a',None,13)
def s13(k,t,L):   # doktor ve hasta
    kam(k,1.03,600,950); fon(k,'kuf13',lambda z:(f_yatak(z,1),ortu(z,640,300,900,720,'#8f4a3a','#6b3428',1,56,100,8),z.cizgi([(640,300),(900,300),(900,720),(640,720),(640,300)],14,.95,.95,ham=True))); a=.85; ac=S(a-.25,a,t)*(t<a)+0; ap=t-a
    c=k.c; yatak(k,60,1500,1.02,1); k.c.save(); k.c.clipRect(skia.Rect(-200,0,1300,1470)); insan(k,'hasta',330,1720,.92,dict(yaw=.2,egim=-10*ac+18*(ap>0)*math.exp(-4*max(0,ap)),I=dict(uzgun=1,kas=.5,goz=-.5 if ap<0 else -.95,agiz=.6*ac+.8*(0<ap<.35)+.05,gul=-.7,ter=t),sol=(-130,290),sag=(120,290))); k.c.restore(); k.dol([(60,1330),(300,1290),(600,1320),(640,1500),(60,1500)],'#7a4a7a'); k.cizgi([(60,1330),(300,1290),(600,1320),(640,1500)],14,.9,.9)
    sc=B('sick.','and doctors'); golge(k,850,1470,170); insan(k,'doktor',850,1460,.98,dict(yon=-1,yaw=.4 if t<1.4 else -.2,egim=-4*(0<ap<.5),I=dict(kizgin=.5,kas=.4,goz=-.2,agiz=.15+.25*abs(q(t*10)),bakis=(.7,.3) if t<1.4 else (0,-.7)),sag=(170,250) if t<1.3 else (110,-70),sol=(-130,300),elt=('yumruk','isaret'),ela=(None,-110 if t<1.3 else 180)))
    0<ap<.9 and [daire(k,400+(130+(i*83)%290)*min(1,ap*3)*math.cos(z_),930+(130+(i*83)%290)*min(1,ap*3)*q(z_),(12,18,9,15)[i%4],'#c8f08a',4) for i,z_ in enumerate(np.linspace(-.6,.5,14))]; efekt(k,'ACHOO!',330,640,140,'#c8f08a',ap,-8)
def sarmasik(k,u,P=(420,300,760,1000)):
    x0,y0,x1,y1=P; r=np.random.default_rng(4)
    for i in range(5): xs=x0-60+i*(x1-x0+120)/4; n=int(16*min(1,u*1.2)); pts=[(xs+40*q(j*.8+i*2),y1+60-j*(y1-y0+160)/15) for j in range(max(2,n))]; len(pts)>2 and (k.cizgi(egri(pts,n=5),15,.9,.4,c='#2f5a34'),[(k.dol([(x,y-26),(x+26,y),(x,y+22),(x-26,y)],['#4f9a4a','#3f7f42','#6fb85a'][(i+j)%3]),k.cizgi([(x,y-26),(x+26,y),(x,y+22),(x-26,y)],7,kapali=True)) for j,(x,y) in enumerate(pts) for x,y in((x+(30 if j%2 else -30),y),)])
def s14(k,t,L):   # yillar akar 1696->1851, sarmasik sarar
    kam(k,1.+.05*t/L,590,800); fon(k,'s14',lambda z:(R(z,0,0,W,H,'#e0b8a0'),[z.cizgi([(a,b),(a+60,b)],7,.7,.7,ham=True,c='#c08a6a') for a in range(-20,1080,140) for b in range(40+(a//140%2)*40,1900,96)],z.nokta((0,0,W,H),26,lambda x,y:.22*x/W,'#a8705a',.8),kutu(z,390,470,790,1130,'#fffdf5','#d8dce8',16),ortu(z,420,500,760,1100,n=1,bh=60,bw=120,w=9),z.cizgi([(420,500),(760,500),(760,1100),(420,1100),(420,500)],15,.95,.95,ham=True))); u=S(.1,B('years.','It still')+.1,t); sarmasik(k,u,(420,480,760,1100)); y=int(1696+155*u); kutu(k,300,180,880,390,'#fff8ea','#e0d3b8',17); R(k,308,188,872,236,'#d3291f'); k.cizgi([(300,238),(880,238)],10,.95,.95,ham=True); [daire(k,x,184,17,'#c9d3dc',6) for x in(420,590,760)]; k.yaz(str(y),590,316,150,k.mur); g=yay(t,B('hundred','It still'),2.6,8); g>.05 and (k.c.save(),k.c.translate(600,800),k.c.rotate(-7),k.c.scale(min(1.1,g),min(1.1,g)),k.yaz('155',0,0,330,'#ffe03a',64),k.yaz('YEARS',0,190,140,'#ffffff',34),k.c.restore())
def s15(k,t,L):   # vergi olur: tuglalar disari firlar
    a=B('died','The tax')+.1; p=t-a; kam(k,1.03,600,880,dx=9*q(t*60)*(0<p<.25)); fon(k,'s15',lambda z:(gok(z),cephe(z,300,1000,360,1240,'#e8c890','#c0985a','#5a4a5a'))); x0,y0,w,h=470,470,340,560; b=24; kutu(k,x0-b,y0-b,x0+w+b,y0+h+b,'#fffdf5','#d8dce8',15); R(k,x0,y0,x0+w,y0+h,'#fff3a0' if p>0 else '#5a3a5a'); k.kes([(x0,y0,1),(x0+w,y0,1),(x0+w,y0+h,1),(x0,y0+h,1)]); p>0 and insan(k,'bey51',640,1560,1.12,dict(yaw=.1,bas=4*q(t*8),I=dict(gul=1,mutlu=p>.6,kas=.8,goz=.4,agiz=.7),sol=(-150,-30),sag=(150,-30),elt=('acik','acik'),ela=(180,180))); k.bit()
    if p<=0: ortu(k,x0,y0,x0+w,y0+h,n=1,bh=56,bw=112,w=9)
    else: r=np.random.default_rng(5); [tek(k,640+math.cos(z_)*v*p,750+q(z_)*v*p+1300*p*p,1.,500*p*(-1)**i) for i,(z_,v) in enumerate(zip(r.uniform(0,6.28,20),r.uniform(420,1100,20))) if p<1.2]
    k.cizgi([(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h),(x0,y0)],14,.95,.95,ham=True); [k.cizgi([(640+math.cos(z_)*400,750+q(z_)*420),(640+math.cos(z_)*(470+30*q(t*8)),750+q(z_)*(500+30*q(t*8)))],22,.3,.3,c='#fff3a0') for z_ in np.linspace(0,6.28,15)[:-1]] if p>0 else None
    etiket(k,300,250,'1851',None,120,min(1.08,yay(t,bs('1851.')-bs('The tax'),2.6,8)),-5); efekt(k,'BOOM!',760,1290,190,'#ffe03a',p,6)
def f_kristal(k):
    gok(k,'#aee4f7','#6fb8d8','#d8c8a0','#a8946a',0); [k.dol([(x-90,1240),(x-120,1100),(x-60,980),(x+40,960),(x+110,1060),(x+90,1240)],'#5fa85a') or k.cizgi([(x-90,1240),(x-120,1100),(x-60,980),(x+40,960),(x+110,1060),(x+90,1240)],11,.8,.8) for x in(20,1080)]
    for i,(x0,x1,y) in enumerate(((-80,1160,970),(20,1060,820),(140,940,680))):
        kutu(k,x0,y,x1,1244 if i==0 else y+160,'#d8f4ff','#a8d8ee',14); [k.cizgi([(x,y),(x,1244 if i==0 else y+150)],7,.95,.95,ham=True,c='#3f7fa8') for x in np.arange(x0+40,x1,40)]; [k.cizgi([(x0,b),(x1,b)],7,.95,.95,ham=True,c='#3f7fa8') for b in range(y+44,1244 if i==0 else y+150,52)]; R(k,x0-10,y-8,x1+10,y+14,'#4f9ac0'); k.cizgi([(x0-10,y-8),(x1+10,y-8),(x1+10,y+14),(x0-10,y+14),(x0-10,y-8)],8,.95,.95,ham=True)
    A=[(360,1244),(360,600)]+[(540-180*math.cos(a),600-210*q(a)) for a in np.linspace(0,pi,24)]+[(720,600),(720,1244)]; k.dol(A,'#e8faff',ham=True); k.kes(yol(A)); [k.cizgi([(540,600),(540-320*math.cos(a),600-320*q(a))],8,.95,.95,ham=True,c='#3f7fa8') for a in np.linspace(0,pi,13)]; [k.cizgi([(540-r_*math.cos(a),600-r_*1.16*q(a)) for a in np.linspace(0,pi,24)],7,.95,.95,ham=True,c='#3f7fa8') for r_ in(60,120)]; [k.cizgi([(x,600),(x,1244)],8,.95,.95,ham=True,c='#3f7fa8') for x in range(400,720,40)]; [k.cizgi([(360,b),(720,b)],8,.95,.95,ham=True,c='#3f7fa8') for b in range(600,1240,60)]; k.bit(); k.cizgi(A,17,.95,.95,ham=True); k.dol([(470,1244),(470,1090),(540,1050),(610,1090),(610,1244)],'#2f5a78',ham=True); k.cizgi([(470,1244),(470,1090),(540,1050),(610,1090),(610,1244)],12,.95,.95,ham=True)
    [(k.cizgi([(x,y),(x,y-110)],9,.95,.95,ham=True),k.dol([(x,y-110),(x+70,y-94),(x,y-70)],c_,ham=True),k.cizgi([(x,y-110),(x+70,y-94),(x,y-70)],8,.95,.95,ham=True)) for x,y,c_ in((60,820,'#d3291f'),(190,680,'#ffd64a'),(540,392,'#d3291f'),(860,680,'#ffd64a'),(1000,820,'#d3291f'))]
def s16(k,t,L):   # Crystal Palace, kalabalik
    kam(k,1.02+.07*t/L,540,820); fon(k,'kri',f_kristal); [piril_(k,x,y,70*abs(q(t*4+z))) for x,y,z in((250,800,0),(480,420,1.),(700,640,2.),(860,980,.5),(140,1020,1.6),(600,900,2.6))]; r=np.random.default_rng(5)
    for i in range(9):
        x=60+i*122+18*q(t*2+i); y=1420+(i%2)*90+8*abs(q(t*7+i)); c1=['#3a4a6b','#8d2a6b','#2f7f86','#7a3f2a','#4f7f5a'][i%5]; P=[(x-90,y+520),(x-86,y+130),(x-34,y+84),(x+34,y+84),(x+86,y+130),(x+90,y+520)]; k.dol(P,c1); k.cizgi(P,13)
        if i%3!=1: daire(k,x,y+30,56,['#8a4a1e','#2a1c18','#c98a2e'][i%3],12); H_=[(x-52,y+4),(x-48,y-130),(x+48,y-130),(x+52,y+4)]; k.dol(H_,'#1c1820',ham=True); k.dol([(x-52,y-24),(x+52,y-24),(x+52,y+2),(x-52,y+2)],'#a8324a',ham=True); k.cizgi(H_+[H_[0]],12,.95,.95,ham=True); k.dol([(x-88,y),(x,y-14),(x+88,y),(x,y+20)],'#1c1820'); k.cizgi([(x-88,y),(x,y-14),(x+88,y),(x,y+20)],10,kapali=True)
        else: Q=[(x-66,y+60),(x-74,y-20),(x-30,y-76),(x+30,y-76),(x+74,y-20),(x+66,y+60),(x,y+84)]; k.dol(Q,'#ffd98a'); k.cizgi(Q,13,kapali=True); k.cizgi([(x-68,y+10),(x,y+26),(x+68,y+10)],18,.8,.8,c='#e0506a')
    etiket(k,300,220,'LONDON','1851',88,min(1.06,yay(t,B('London','That same')-.3,2.6,8)),-4); efekt(k,'OOOH!',800,330,130,'#ffffff',t-B('palace','That same')-.1,8)
def f_bugun(k):
    gok(k,'#8fd0f0','#4f9ac8','#b8b8c0','#8a8a94'); cephe(k,-160,330,560,1240,'#c86a4a','#9a4a30','#4a4a5a'); cephe(k,360,1140,430,1240,'#d8a070','#b07a48','#4a4a5a'); [pen(k,x,y,118,170,d) for x,y,d in((20,650,0),(180,650,1),(20,910,1),(440,540,0),(640,540,1),(840,540,0),(440,800,1),(640,800,0),(840,800,1))]; kapi(k,640,1240,120,200,'#c9281e') if 0 else None
def s17(k,t,L):   # bugunku sokak, orulu pencereler
    kam(k,1.02+.03*t/L,640,850); fon(k,'bug',f_bugun); a=B('bricks','Some of'); 
    for i,(x,y) in enumerate(((699,625),(499,885))):
        z=S(a-.1+.16*i,a+.1+.16*i,t); P=[(x+(105+4*q(t*8))*math.cos(w),y+(128)*q(w)) for w in np.linspace(-1.2,-1.2+2*pi*z,40)]; z>.05 and (k.cizgi(P,30,.9,.9,ham=True),k.cizgi(P,17,.9,.9,ham=True,c='#ffe03a'))
    golge(k,935,1470,150); insan(k,'bugunk',935,1460,.86,dict(yon=-1,yaw=.1,bas=-5,I=dict(kas=.9,goz=.3,agiz=.2,sok=.3,bakis=(.3,-.9),kir=kirp(t,.7)),sol=(-120,300),sag=(120,-40),elt=('yumruk','acik'),ela=(None,170))); etiket(k,310,270,'TODAY',None,104,min(1.06,yay(t,.05,2.6,8)),-4)
def f_cit(k): gok(k,'#ffc98a','#f0925a','#9ac07a','#6f9a52'); cephe(k,300,1000,420,1240,'#e8c890','#c0985a','#7a3a3a'); [pen(k,x,y,118,160,d) for x,y,d in((380,520,0),(590,520,1),(800,520,0),(380,770,1),(800,770,1))]
def s18(k,t,L):   # citin ustunden durbunle sayar; komsu bakar
    kam(k,1.03+.03*t/L,620,880); fon(k,'cit',f_cit); x0,y0=590,770; pen(k,x0,y0,118,160,0,'#ffe9a0'); k.kes([(x0,y0,1),(x0+118,y0,1),(x0+118,y0+160,1),(x0,y0+160,1)]); insan(k,'komsu1',649,1250,.42,dict(yaw=0,I=dict(kizgin=1,goz=-.2,agiz=.05,gul=-.8,bakis=(0,.9)),sol=(-120,300),sag=(120,300))); k.bit(); k.cizgi([(x0,y0+80),(x0+118,y0+80)],9,.9,.9,ham=True)
    X,Y,s=760,2150-60*min(1,yay(t,.0,2,7)),1.12; insan(k,'merakli',X,Y,s,dict(yaw=-.1,bas=5*q(t*4),I=dict(gul=1,goz=0,kas=.7,agiz=.2),sol=(-60,-120),sag=(60,-120))); hx,hy=X+6+22*q(t*4)*0,Y-780*s-128*s; [ (daire(k,hx+a*46,hy,48,'#2a2a34',12),daire(k,hx+a*46,hy,32,'#8fdcf5',5),k.cizgi([(hx+a*46-14,hy-6),(hx+a*46-2,hy-18)],7,.3,.3,c='#ffffff')) for a in(-1,1)]
    for x in range(-40,1120,74): P=[(x,H),(x,1500+16*q(x)),(x+37,1456+16*q(x)),(x+74,1500+16*q(x)),(x+74,H)]; k.dol(P,'#4f9a4a'); 
    r=np.random.default_rng(3); [k.dol([(x,y-18),(x+18,y),(x,y+16),(x-18,y)],['#6fb85a','#3f7f42'][i%2]) for i,(x,y) in enumerate(zip(r.uniform(0,W,90),r.uniform(1500,1900,90)))]; k.cizgi(egri([(x,1490+22*abs(q(x*.043))) for x in range(-20,1120,38)]),14,.9,.9)
    [efekt(k,str(i+1)+('...' if i==2 else ''),x,y,130,'#ffffff',t-.15-.32*i,-6) for i,(x,y) in enumerate(((440,440),(660,440),(880,440)))]
SB=[(s1,0),(s2,bs("It isn't")),(s3,bs('England')),(s4,bs('So how')),(s5,bs('In')),(s6,bs('Open')),(s7,bs('So a')),(s8,bs('People')),(s9,bs('Goodbye,')),(s10,bs('Goodbye,',1)),(s11,bs('Even')),(s12,bs('Rooms')),(s13,bs('and doctors')),(s14,bs('It still')),(s15,bs('The tax')),(s16,bs('That same')),(s17,bs('Some of')),(s18,bs('Go'))]; SB=[(f,max(0,a-.06)) for f,a in SB]
if __name__=='__main__': calis(SB)
