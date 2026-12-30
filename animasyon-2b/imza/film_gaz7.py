"""Imam Gazali 7: Makasidu'l-Felasife. Kaynak: el-Munkiz (karanlikta atis, sarraf, kiyi benzetmeleri)."""
from gaz7_mekan import *
ayar('gaz7',['KARANLIKTA','ÖĞRENMEDEN','İTİRAZ','YOK','KİTAP','YIL','SARRAFI','KORKMADAN','ALTINI','KIYIDA','MAKSATLARI','SAKLIYOR','KAVGAYA','SAHİBİNDEN'])
for q in A.KW: # uzun ad ekrana iki parca
    pass
_i=[i for i,q in enumerate(A.KW) if q[0].startswith('Makâsıdü')][0]; _w=A.KW[_i]; T_MAK=_w[1]; A.KW[_i:_i+1]=[["Makâsıdü'l",_w[1],_w[1]+.62],['Felâsife',_w[1]+.66,_w[2]]]; A.sari|={'FELÂSİFE',"MAKÂSIDÜ'L"}
b=bs; Z=math.sin
def okcu_(k,x,y,z,g,I,isikli=0):
    hx,hy=x+z*306,y-z*782+z*6; lx,ly=x-z*(20+44*g),y-z*770+z*22; yay_(k,hx,hy,-5,z,max(0,hx-66*z-lx)/z)
    insan(k,'okcu',x,y,z,dict(yaw=.45,aysol=(-92,0),aysag=(92,0),I=I,sol=(-20-44*g,22),sag=(306,6),dirsek=(1,1),ela=(None,-95))); return hx,hy,lx,ly
def okcu_el(k,hx,hy,lx,ly,z): elcik(k,(lx-6,ly),-90,'yumruk',KADRO['okcu'],1,1.07*z); elcik(k,(hx-26*z,hy),-95,'yumruk',KADRO['okcu'],-1,1.07*z)
def s1(k,t,L):
    kam(k,1.03+.02*t/L,540,900); fon(k,'gece',f_gece_avlu); q=Z(t*3); a=b('ok')+.05
    hedef(k,150,1090,.66); [ok(k,x,y,c_,150,.8) for x,y,c_ in((300,1222,62),(812,1000,24),(1010,1236,70))]
    golge(k,372,1452,170); golge(k,690,1440,170); isik(k,190,880,520,1.)
    insan(k,'gazali',372,1450,.95,dict(yaw=.42,egim=2,bas=2*Z(t*2),I=dict(kas=.75,goz=-.35,bakis=(.9,-.1),agiz=.02,kir=kirp(t,1.15)),sol=(-190,60),sag=(120,310),dirsek=(-1,-1),ela=(180,None))); fener(k,184,814,.95,4*q)
    g=S(.1,.9,t)*(1-S(a,a+.06,t)); H_=okcu_(k,690,1440,.92,g,dict(kizgin=.7*(t<a+.1),goz=-.2,bakis=(.5,-.8),agiz=.02 if t<a+.1 else .2,kas=.5*(t>a+.1))); u=max(0,t-a)/.22
    if t<a: ok(k,H_[0]+44,H_[1]-8,-3,H_[0]+44-H_[2],1.)
    elif u<1.4: ok(k,H_[0]+60+900*u,H_[1]-10-60*u,-4,260); 
    okcu_el(k,*H_,.92); efekt(k,'VIIZT!',760,330,140,'#ffe03a',t-a,-8)
def s2(k,t,L):
    kam(k,1.9+.10*t/L,430,690,dx=140,dy=70); fon(k,'gece',f_gece_avlu); isik(k,250,900,640,1.1); m=.10+.10*abs(Z(t*11)); insan(k,'gazali',470,1520,1.12,dict(yaw=.15+.2*Z(t*1.5),bas=3*Z(t*2),I=dict(kas=.35,goz=-.35,bakis=(.2,0),agiz=m,kir=kirp(t,.7)),sol=(-190,60),sag=(262,30+10*Z(t*4)),dirsek=(-1,1),elt=('yumruk','isaret'),ela=(180,180))); fener(k,246,768,1.1,5*Z(t*3))
def itiraz(k,x,y,s,t,**p): q=Z(t*13); P=dict(yaw=-.45,egim=-6-2*q,I=dict(kizgin=1,goz=.1,agiz=.45+.35*abs(q),bakis=(-.8,.4)),sol=(-215,40+46*q),sag=(140,300),dirsek=(-1,-1),elt=('isaret','yumruk')); P.update(p); insan(k,'itirazci',x,y,s,P)
def s3(k,t,L):
    kam(k,1.02+.05*t/L,600,900); fon(k,'z3',lambda q:isin(q,470,900,'#23306e','#2f4088',30,'#8fa8ff',950)); golge(k,760,1440,180); golge(k,400,1430,150); rahle_masa(k,250,560,1150,1424); kitap(k,404,1040,190,230,'#6a3f8a',ac=2*Z(t*13)); r=np.random.default_rng(int(t*8)); [k.cizgi([(330+i*36,900-r.uniform(0,20)),(322+i*36,876-r.uniform(0,30))],7,.1,.1,c='#c8c0e0') for i in range(5)]
    itiraz(k,780,1440,.98,t); t>.35 and balon(k,560,420,min(290,290*yay(t,.35,2,9)),130,700,680,['YANLIŞ! HEPSİ!'],56); t2=b('ona')-b('Bir'); etiket(k,404,1200,'KAPAĞINI AÇMADI',None,42,min(1.06,yay(t,t2,2.6,8)),-3)
def s4(k,t,L):
    kam(k,1.07-.05*t/L,560,860); fon(k,'z4',lambda q:isin(q,560,760,'#8a2a55','#a63a68',30,'#ffd98a',950)); u=min(1.04,yay(t,.05,1.6,7))
    k.c.save(); k.c.translate(0,900*(1-u)); [(golge(k,x,1300,120),insan(k,ad,x,1300,.80,dict(yon=1,yaw=y,I=dict(goz=-.45,gul=.25,bakis=(-.6,0),kir=kirp(t,c_)),sol=(-60,250),sag=(60,250),dirsek=(1,-1)),{} )) for ad,x,y,c_ in(('filozof',690,-.35,.9),('filozof2',930,-.45,1.3))]; [kitap(k,x,968,150,190,c_,ac=-3) for x,c_ in((690,'#2f6a8a'),(930,'#3f7a5a'))]; k.c.restore()
    golge(k,330,1470,190); insan(k,'gazali',330,1480,1.04,dict(yaw=.45,egim=4,I=dict(kizgin=.45,goz=-.35,agiz=.05+.1*abs(Z(t*10)),bakis=(.9,-.1),kir=kirp(t,1.6)),sol=(-120,310),sag=(120,310),dirsek=(1,-1))); etiket(k,790,330,'FİLOZOFLAR',None,62,min(1.06,yay(t,.4,2.6,8)),-3)
def s5(k,t,L):
    kam(k,1.03+.05*t/L,560,900); fon(k,'z5',lambda q:isin(q,600,860,'#e0a02a','#f2bd4a',30,'#fff6c8',1000)); rahle_masa(k,-60,1140,1240,1990); acik(k,600,1140,1.75,yazi=0,c='#2f4a86'); x,y=700+26*Z(t*5),1000+14*Z(t*10); elcik(k,(x+60,y-150),30,'yumruk',KADRO['gazali'],-1,2.1); kalem(k,x,y,32,1.5); uzuv(k,(1180,560),(1010,700),(x+80,y-190),[150,140,120,110,100],'#2f4a86','#1d2f5a',kivrim=False)
    [efekt(k,'?',x_,y_,b_,'#c9281e',t-a,r) for x_,y_,b_,a,r in((230,430,300,.1,-14),(560,300,240,.45,6),(860,420,200,.8,14))]
def gazali_masa(k,t,I,yaw=0,x=640,s=1.0,**p): P=dict(yaw=yaw,I=I,sol=(-130,300),sag=(130,300),dirsek=(1,-1)); P.update(p); insan(k,'gazali',x,1500,s,P)
def yigin(k,x,y,n,sd=0,w=210): r=np.random.default_rng(sd); [ (kutu(k,x-w/2+dx,y-(i+1)*44,x+w/2+dx,y-i*44,KR_[(i+sd)%6],koyu(KR_[(i+sd)%6],.65),9),R(k,x-w/2+dx+12,y-(i+1)*44+12,x-w/2+dx+34,y-i*44-10,'#ffd98a')) for i,dx in enumerate(r.uniform(-16,16,n))]
def s6(k,t,L):
    a=b('açıyor.')-b('Oturup'); kam(k,1.03+.06*S(a-.1,a+.4,t),620,950); fon(k,'oda',f_oda); o=S(a-.15,a+.12,t); gazali_masa(k,t,dict(kas=.3+.5*o,goz=-.4+.4*o,bakis=(0,.8),agiz=.02+.12*o,kir=kirp(t,.8)),0,sol=(-150,250-60*Z(math.pi*o)),sag=(150,250-90*Z(math.pi*o)),bas=2); rahle_masa(k,330,1000,1160); yigin(k,900,1162,7,2,190); yigin(k,436,1162,3,4,170)
    if o<.5: kitap(k,650,1110,300,120,'#6a3f8a',kl=.05)
    else: acik(k,655,1120,.95,(t*1.1)%1.4,t=t)
    d=t-a; 0<d<.8 and [k.c.drawCircle(655+sg*(120+260*d+60*i),1080-60*i-120*d,max(3,(46-10*i)*(1-d/.8)),k.boya('#fff3d0',.9*(1-d/.8))) for sg in(-1,1) for i in range(3)]; efekt(k,'FOŞ!',560,330,170,'#ffffff',d,-7)
def s7(k,t,L):
    kam(k,1.02,560,900); fon(k,'oda2',f_oda,2); x,y=800,1420; golge(k,x,1436,160); kutu(k,x-120,y-190,x+120,y,'#8a5530','#5f3a1c',12); kutu(k,x-140,y-560,x+140,y-190,'#a8693a','#7a4526',13); M_=[(x-140,y-230),(x,y-262),(x+140,y-230),(x+140,y-180),(x,y-160),(x-140,y-180)]; k.dol(M_,'#c9281e'); k.cizgi(M_,12,kapali=True)
    p=k.boya('#ffffff',.9); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(11); p.setPathEffect(skia.DashPathEffect.Make([30,20],-t*60)); q=skia.Path(); q.addCircle(x,y-560,84); q.addPath(yol(egri([(x-110,y-200),(x-126,y-400),(x-50,y-462),(x+50,y-462),(x+126,y-400),(x+110,y-200)]),False)); k.c.drawPath(q,p); etiket(k,x-10,560,'HOCA YOK',None,70,min(1.06,yay(t,.15,2.6,8)),-3)
    golge(k,420,1440,160); insan(k,'gazali',410,1440,.92,dict(yaw=.45,I=dict(goz=-.3,kas=.5,bakis=(.9,0),kir=kirp(t,.7)),sol=(-120,310),sag=(170,120),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,-150)))
def s8(k,t,L):
    kam(k,1.12-.10*S(0,L,t),560,900); fon(k,'oda',f_oda); kutu(k,330,930,790,1262,'#8a5530','#5f3a1c',13); insan(k,'gazali',560,1300,.80,dict(yaw=.3*Z(t*2.4),I=dict(goz=-.3,kas=.3,agiz=.1+.2*abs(Z(t*11)),bakis=(0,.5)),sol=(-190,60+30*Z(t*4)),sag=(190,60-30*Z(t*4)),dirsek=(-1,1),elt=('acik','acik'),ela=(130,-130))); kutu(k,350,1040,770,1262,'#a8693a','#7a4526',13); [kutu(k,372+i*100,1070,452+i*100,1236,'#c98a4a',None,8) for i in range(4)]
    CC=['#8fb04a','#c9562c','#2f7f86','#d99a2b','#7a3f8a','#4a6aa8']; 
    for r_ in range(7):
        s=.52+.115*r_; y=1210+r_*92+r_*r_*3; n=9-int(r_*.6); w=1240/n
        for j in range(n): i=r_*11+j; tepeden_talebe(k,-60+w*(j+.5+.5*(r_%2)),y,s,CC[(i*5+r_)%6],i,t)
    etiket(k,560,300,'300 TALEBE',None,96,min(1.06,yay(t,b('yüz')-b('Üç'),2.6,8)),-3)
def s9(k,t,L):
    kam(k,1.03,560,900); fon(k,'oda1',f_oda,1); w=yuru(t,120,1.5); x=300+150*t; [(golge(k,px,1392,110),insan(k,'talebe' if i else 'itirazci',px,1392,.72,dict(yaw=-.4,I=dict(kas=.7,goz=0,agiz=.15,bakis=(-.8,0),kir=kirp(t,.5+i*.4)),sol=(-120,310),sag=(120,310)))) for i,px in((1,960),)]
    golge(k,x,1450,170); insan(k,'gazali',x,1450,.98,dict(aysol=w['aysol'],aysag=w['aysag'],kalca=w['kalca'],yaw=.25,bas=8,I=dict(goz=-.65,bakis=(.3,1),gul=.2,kir=kirp(t,1.1)),sol=(-20,190),sag=(110,190),dirsek=(1,-1))); by=1450-770*.98+186+w['kalca'][1]; acik(k,x+44,by+30,.56,(t*.9)%1.5,c='#2f6a8a'); efekt(k,'HOCAM?',830,520,80,'#ffffff',t-.4,6)
def f_mevsim(k,i):
    g,n_=[('#7fcbe8','#3f9ac8'),('#f0a860','#c9562c'),('#b8c8e8','#7f8fc8')][i]; R(k,0,0,W,1300,'#c98a4a'); k.nokta((0,0,W,1200),24,lambda x,y:max(0,.4*(1-y/1000)),'#8a5530',.8); raf(k,0,W,(150,1290),i+3); zemin_tas(k,1290,'#a86a3a','#8f562c','#6b3f1f'); P=kemer(k,600,800,220,1080,'#7a4526',None,14); P=kemer(k,600,700,280,1050,g,None,11); k.kes(yol(P)); k.nokta((250,280,950,700),22,lambda x,y:max(0,.4*(1-(y-280)/420)),n_,.9); daire(k,440,520,56,'#fff3b8' if i<2 else '#ffffff',8); k.dol([(250,1050),(250,900),(420,840),(620,900),(800,830),(950,900),(950,1050)],['#6fae4a','#d98a3a','#f4f8ff'][i],ham=True); k.cizgi([(250,900),(420,840),(620,900),(800,830),(950,900)],10,.8,.8,ham=True); k.cizgi([(790,1050),(780,860),(800,740)],46,.9,.5); k.cizgi([(790,1050),(780,860),(800,740)],26,.9,.4,c='#7a4526'); [k.cizgi(q,16,.8,.2) for q in ([(786,850),(720,770),(690,700)],[(792,800),(860,740),(890,670)])]
    if i<2: [k.c.drawCircle(x,y,q+8,k.boya(k.mur)) for x,y,q in((700,690,60),(790,630,76),(880,680,60),(790,720,60))]; [k.c.drawCircle(x,y,q,k.boya(['#4f9a3a','#e0602a'][i])) for x,y,q in((700,690,60),(790,630,76),(880,680,60),(790,720,60))]
    k.bit(); k.cizgi(P,13,.9,.9,ham=True)
def s10(k,t,L):
    t2,t3=.62,b('bir')*0+A.KW[47][1]-A.KW[44][1]; i=0 if t<t2 else 1 if t<t3 else 2; kam(k,1.03+.02*t/L,620,900); fon(k,f'mv{i}',f_mevsim,i); r=np.random.default_rng(3)
    if i==1: [k.dol([(x,y),(x+22,y-14),(x+40,y),(x+20,y+12)],'#e0602a') for x,y in [(300+(p*620+60*Z(t*3+j))%620,320+((q*700+t*330)%700)) for j,(p,q) in enumerate(r.uniform(0,1,(12,2)))]]
    if i==2: [k.c.drawCircle(300+(p*620)%620,320+((q*700+t*260)%700),9,k.boya('#ffffff')) for p,q in r.uniform(0,1,(26,2))]
    d=i==2; insan(k,'gazali',640,1530,1.02,dict(yaw=.1 if not d else -.2,bas=5 if not d else -5,I=dict(goz=-.6 if not d else -.45,bakis=(.1,1) if not d else (-.6,-.8),kas=.1+.3*d,kir=kirp(t,.4,1.5,2.4)),sol=(-120,290),sag=(120,290) if not d else (40,48),dirsek=(1,-1 if not d else -1),ela=(None,None if not d else 170))); rahle_masa(k,330,980,1190); acik(k,650,1150,.9,(t*1.6)%1.3 if not d else 0); yigin(k,900,1192,[2,5,8][i],5,170); takvim(k,820,330,['1.','2.','3.'][i],'YIL',min(1.08,yay(t,[0,t2,t3][i],2.4,8)))
def s11(k,t,L):
    t2=b('sarrafı')-b('Neden'); g=t>t2-.25; kam(k,1.02+.05*t/L,600,900); fon(k,'oda1',f_oda,1); golge(k,420,1440,170); golge(k,810,1440,170); insan(k,'itirazci',860,1440,.96,dict(yaw=-.45,egim=-3,I=dict(kizgin=.7*(not g),kas=.5*g,goz=0,agiz=(.25+.3*abs(Z(t*12)))*(not g)+.05,bakis=(-.8,0)),sol=(-205,130+10*Z(t*6)) if not g else (-60,250),sag=(120,310),dirsek=(-1,-1) if not g else (1,-1),elt=('isaret','yumruk')))
    insan(k,'gazali',420,1440,.98,dict(yaw=.42,I=dict(gul=.35,goz=-.45,agiz=.02 if not g else .1+.15*abs(Z(t*11)),bakis=(.8,0),kir=kirp(t,1.,2.6)),sol=(-110,310) if not g else (-70,220),sag=(96,190) if not g else (190,20+14*Z(t*4)),dirsek=(1,-1 if not g else 1),elt=('yumruk','isaret' if g else 'yumruk'),ela=(None,180 if g else None)))
    if not g: kitap(k,470,930,150,190,'#6a3f8a',ac=-6); t>.1 and balon(k,650,350,min(330,330*yay(t,.1,2,9)),130,790,640,['BU KİTABA NEDEN','DOKUNUYORSUN?'],50)
    else: kitap(k,356,960,150,190,'#6a3f8a',ac=6); [akce(k,560+i*110,430-40*Z(math.pi*((t*1.2+i*.33)%1)),44,t*6+i) for i in range(4)]
def s12(k,t,L):
    t2=b('elini')-b('Usta'); t3=b('korkmadan')-b('Usta'); u=S(t2,t2+.7,t); kam(k,1.05-.02*t/L,600,900); fon(k,'carsi',f_carsi); golge(k,470,1440,170); golge(k,880,1430,150)
    insan(k,'kalpazan',900,1430,.90,dict(yaw=-.45,egim=3,bas=3*Z(t*5),I=dict(kas=.3+.6*u,goz=-.3+.5*u,bakis=(-.9,.2) if t>.8 else (.8,0),agiz=.02+.2*u,ter=t if t>t2 else 0,kir=kirp(t,.6)),sol=(-40,170),sag=(60,170),dirsek=(1,-1)))
    kutu(k,560,1366,820,1450,'#8a5530','#5f3a1c',12); kese(k,690,1372,1.08,0)
    insan(k,'sarraf',470,1440,1.0,dict(yaw=.35,egim=12*u,bas=-4,I=dict(gul=.5*(t>t3),goz=-.45,kas=.2,bakis=(.8,.6*(1-(t>t3))),agiz=.03,kir=kirp(t,1.,2.7)),sol=(-120,310),sag=(190-40*u,40+345*u+10*Z(t*16)*(u>.95)),dirsek=(1,1 if u<.55 else -1),elt=('yumruk','acik'),ela=(None,-10)))
    [akce(k,x,y,34,0,s_) for x,y,s_ in((620,1034,1),(770,1030,0),(735,1040,1))]; kese(k,690,1372,1.08,1); efekt(k,'ŞIKIR!',800,420,120,'#ffe03a',t-t2-.55,7); etiket(k,330,330,'SARRAF',None,72,min(1.06,yay(t,.15,2.6,8)),-3) if t<t3 else etiket(k,430,330,'KORKMADAN',None,72,min(1.06,yay(t,t3,2.6,8)),-3)
def s13(k,t,L):
    t2=b('altını')-b('Sahteyi'); kam(k,1.02+.04*t/L,600,900); fon(k,'z13',lambda q:isin(q,620,820,'#1c5546','#2f7f6a',30,'#ffe27a',1000)); rahle_masa(k,60,1140,1180,1990); r=np.random.default_rng(2)
    for i in range(7): u=S(.04+.12*i,.34+.12*i,t); x=600+(-330)*u+r.uniform(-60,60); y=1120-170*Z(math.pi*u)+r.uniform(-20,40)-0; akce(k,x,y,56,u*9,1)
    for i in range(8): u=S(t2+.05+.08*i,t2+.38+.08*i,t); x=600+(300)*u+(i%4-1.5)*56*u; y=1130-240*Z(math.pi*u)-(i//4)*64*u; akce(k,x,y,60,u*9,0)
    a=t>t2; elcik(k,((330+30*Z(t*14)) if not a else 860,880 if not a else 800),0,'acik',KADRO['sarraf'],1 if not a else -1,2.6); uzuv(k,(-60 if not a else 1160,560),(150 if not a else 1010,640),((330+30*Z(t*14)) if not a else 860,860 if not a else 780),[170,160,140,120,110],'#2f7f6a','#1c5546',kivrim=False)
    t<t2 and efekt(k,'SAHTE!',430,420,150,'#d8dde4',t-.1,-8); efekt(k,'ALTIN!',700,400,180,'#ffe03a',t-t2-.1,6)
def s14(k,t,L):
    kam(k,1.03,560,900); fon(k,'nehir',f_nehir); q=Z(t*7); x=770+60*Z(t*1.4); k.c.save(); k.c.clipRect(skia.Rect(0,0,W,1200)); insan(k,'talebe',x,1640+10*q,.80,dict(yaw=-.2,I=dict(mutlu=1,gul=1,agiz=.35),sol=(-210,60+70*q),sag=(210,60-70*q),dirsek=(-1,1),elt=('acik','acik'))); k.c.restore(); P=[(x-260,1100),(x-160,1078+8*q),(x,1096),(x+160,1076-8*q),(x+300,1100),(x+300,1300),(x-260,1300)]; k.dol(P,'#2f9ab8'); k.cizgi(P[:5],12,.3,.3,c='#ffffff'); [k.cizgi([(x+a*150,1066),(x+a*(200+30*abs(q)),1000)],13,.2,.2,c='#ffffff') for a in(-1,1)]
    golge(k,380,1440,150); insan(k,'itirazci',370,1440,.94,dict(yaw=.4,egim=-8+2*Z(t*20),aysag=(96,-16+8*Z(t*9)),I=dict(kas=.9,goz=.2,agiz=.3,bakis=(.8,.8),ter=t+.1),sol=(-150,90),sag=(60,120),dirsek=(-1,-1),elt=('acik','acik'),ela=(150,-150))); efekt(k,'ŞAP ŞUP!',760,560,110,'#ffffff',t-.3,6)
def s15(k,t,L):
    kam(k,1.03+.04*t/L,620,930); fon(k,'oda',f_oda); u=S(.45,.7,t); insan(k,'gazali',640,1500,1.02,dict(yaw=.1,bas=-3,I=dict(gul=.7*u,goz=-.4,agiz=.02+.2*u,kas=.4*u,bakis=(0,.6*(1-u)),kir=kirp(t,.3)),sol=(-150,250),sag=(150,250-150*u),dirsek=(1,-1 if u<.5 else 1),ela=(None,None if u<.5 else 180))); rahle_masa(k,330,980,1160); yigin(k,900,1162,8,2,180)
    acik(k,640,1120,.9) if u<.5 else kitap(k,640,1096,330,110,'#2f4a86',kl=.05); u<.5 and kalem(k,790+8*Z(t*20),1090,28,1.); efekt(k,'BİTTİ!',560,330,170,'#ffe03a',t-.6,-7)
def s16(k,t,L):
    t2=b('yani')-T_MAK; fon(k,'z16',lambda q:isin(q,600,760,'#16306a','#23448c',32,'#ffd64a',1000)); z=min(1.05,yay(t,.02,1.6,6)); k.c.save(); k.c.translate(610,790); k.c.scale(z*(1+.03*t/L),z*(1+.03*t/L)); kitap(k,0,0,620,820,'#1f7a5a',["MAKÂSIDÜ'L",'FELÂSİFE'],ac=-3+1.2*Z(t*1.6),b=78); k.c.restore()
    r=np.random.default_rng(1); [k.dol([(x,y-s_),(x+s_*.25,y-s_*.25),(x+s_,y),(x+s_*.25,y+s_*.25),(x,y+s_),(x-s_*.25,y+s_*.25),(x-s_,y),(x-s_*.25,y-s_*.25)],'#fff3b8',ham=True) for x,y,s_ in [(p*1080,q*1200+60,26*(.5+.5*Z(t*5+i*2))+4) for i,(p,q) in enumerate(r.uniform(0,1,(14,2)))]]; etiket(k,600,270,'FİLOZOFLARIN','MAKSATLARI',78,min(1.06,yay(t,t2,2.6,8)),-3)
def s17(k,t,L):
    t2=b('Sadece')-b('İçinde'); kam(k,1.04+.03*t/L,600,900); fon(k,'oda2',f_oda,2); g=t<t2
    if g: golge(k,690,1440,170); insan(k,'itirazci',690,1440,1.,dict(yaw=.05,bas=6+3*Z(t*8),I=dict(kizgin=.2,kas=.8,goz=.3,bakis=(.8*Z(t*9),.9),agiz=.25),sol=(-120,150),sag=(120,150),dirsek=(1,-1))); acik(k,690,960,.92,(t*3)%1.,c='#1f7a5a'); efekt(k,'YOK!',600,320,190,'#ff8a5c',t-(b('yok.',1)-b('İçinde')),-7)
    else:
        q=t-t2; golge(k,380,1440,160); insan(k,'gazali',390,1440,.94,dict(yaw=.35,I=dict(gul=.3,goz=-.4,agiz=.08+.16*abs(Z(t*11)),bakis=(.8,0),kir=kirp(q,.9)),sol=(-110,310),sag=(190,120+10*Z(t*4)),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,-120)))
        k.c.save(); k.c.translate(1000*(1-min(1.03,yay(q,0,1.6,8))),0); acik(k,800,1230,1.0,c='#1f7a5a'); rahle_masa(k,580,1060,1290,1450); insan(k,'filozof',800,1330,.66,dict(yaw=-.2,I=dict(goz=-.4,agiz=.1+.2*abs(Z(t*9+1)),bakis=(-.4,0)),sol=(-170,40),sag=(170,40+14*Z(t*5)),dirsek=(-1,1),elt=('acik','acik'),ela=(150,-150))); acik(k,800,1230,1.0,c='#1f7a5a'); k.c.restore(); q>.3 and balon(k,700,430,min(300,300*yay(q,.3,2,9)),130,790,600,['BİZ ŞUNU','DİYORUZ:'],56)
def s18(k,t,L):
    t2=b('sonraki')-b('İtirazı'); kam(k,1.03,600,900); fon(k,'oda1',f_oda,1); golge(k,560,1440,190); u=S(t2,t2+.5,t); q=2.5*Z(t*28)*(t<t2+.4)
    insan(k,'gazali',560,1440,1.04,dict(yaw=.3-.5*(t>1.6),I=dict(gul=.75,goz=-.5,kas=.3,bakis=(.8,.1) if t<1.6 else (0,0),kir=kirp(t,1.9),agiz=.02),sol=(-200,30),sag=(200-60*u,130+160*u),dirsek=(-1,1 if u<.4 else -1),elt=('isaret','yumruk'),ela=(180,None)))
    x,y=760+150*u*0,980; [k.cizgi([(850+i*44,900-30*Z(t*5+i)),(860+i*44,820-40*Z(t*5+i))],15,.1,.1,c='#ff8a2a') for i in range(3)] if t>t2 else None; kitap(k,860,1040+q,240,310,'#c9281e',['TEHÂ','FÜT'],ac=5+q,b=62); k.cizgi([(738,1100+q),(860,1140+q),(990,1090+q)],30,.9,.9); k.cizgi([(738,1100+q),(860,1140+q),(990,1090+q)],16,.9,.9,c='#d8a050'); daire(k,862,1150+q,34,'#ffd64a',9); elcik(k,(752,1130),-60,'yumruk',KADRO['gazali'],-1,1.2) if u<.2 else None; efekt(k,'ŞŞŞT!',400,340,130,'#ffffff',t-t2,-7)
def s19(k,t,L):
    kam(k,1.02+.02*Z(t*2)*0,600,900); fon(k,'z19',lambda q:isin(q,600,900,'#c9562c','#e0743c',30,'#ffe27a',1000)); takvim(k,820,330,'3.','GÜN',min(1.08,yay(t,b('üçüncü')-b('Bana'),2.4,8))); a=t*9; r=np.random.default_rng(int(t*9))
    B=[(610+250*math.cos(i*.7+.3*Z(a+i)),1010+190*math.sin(i*.7+.3*Z(a+i)),120+26*Z(a+i*2)) for i in range(9)]+[(610,1010,220)]; [k.c.drawCircle(x,y,q+13,k.boya(k.mur)) for x,y,q in B]; [k.c.drawCircle(x,y,q,k.boya('#fff3dc')) for x,y,q in B]; [k.cizgi([(x-q*.5,y),(x-q*.1,y+q*.3),(x+q*.4,y+q*.1)],12,.1,.1,c='#d8b890') for x,y,q in B[:9]]
    k.c.save(); k.c.translate(430+16*Z(a*1.3),860+14*Z(a)); k.c.rotate(-24+8*Z(a)); k.c.scale(.30,.30); k.c.translate(-562,-800); bas(k,KADRO['itirazci'],dict(kizgin=1,agiz=.7,goz=.3),-.2); sapka(k,'bork',0,{},KADRO['itirazci']); k.c.restore(); k.c.save(); k.c.translate(800+14*Z(a*1.1+1),930+12*Z(a+2)); k.c.rotate(20+8*Z(a+1)); k.c.scale(.30,.30); k.c.translate(-562,-800); bas(k,KADRO['filozof2'],dict(kizgin=.6,agiz=.5,goz=.6,kas=.4),.2); sapka(k,'sarik',0,{},KADRO['filozof2']); k.c.restore()
    [elcik(k,(610+330*math.cos(p+a*.12),1000+270*math.sin(p+a*.12)),math.degrees(p+a*.12)-90,'yumruk',KADRO[ad],1,1.5) for p,ad in((.3,'itirazci'),(1.7,'filozof2'),(3.0,'itirazci'),(4.4,'filozof2'))]; [kitap(k,610+410*math.cos(p-a*.10),980+400*math.sin(p-a*.10),110,140,c_,ac=t*200+p*50) for p,c_ in((.8,'#2f6a8a'),(2.6,'#8a2a3a'),(5.2,'#3f7a5a'))]; efekt(k,'GÜM! PAT!',330,340,92,'#ffe03a',(t%1.4),-9)
def s20(k,t,L):
    kam(k,1.03+.05*t/L,600,900); fon(k,'oda',f_oda); golge(k,370,1440,150); golge(k,850,1440,150); m=abs(Z(t*10)); insan(k,'itirazci',370,1440,.96,dict(yaw=.45,egim=7,I=dict(kas=.6,goz=-.1,gul=.2,bakis=(.8,0),agiz=.03,kir=kirp(t,.9)),sol=(-110,310),sag=(196,70),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,-130)))
    insan(k,'filozof',850,1440,.94,dict(yaw=-.45,I=dict(goz=-.4,gul=.4,agiz=.1+.25*m,bakis=(-.8,0),kir=kirp(t,1.4)),sol=(-190,120+12*Z(t*4)),sag=(120,310),dirsek=(-1,-1),elt=('acik','yumruk'),ela=(120,None))); kitap(k,610,1350,190,120,'#1f7a5a',kl=.05); t>.15 and balon(k,650,430,min(300,300*yay(t,.15,2,9)),130,800,640,['AÇIKLAYAYIM...'],54)
def s21(k,t,L):
    kam(k,1.05-.02*t/L,560,900); fon(k,'gece',f_gece_avlu); isik(k,330,860,760,1.25); hedef(k,890,1080,1.0); v=t>.35; golge(k,560,1440,170); golge(k,250,1452,150)
    insan(k,'gazali',290,1450,.92,dict(yaw=.42,I=dict(gul=.8,goz=-.35,bakis=(.8,0),kir=kirp(t,.9)),sol=(-120,310),sag=(170,-20),dirsek=(1,1),ela=(None,180))); fener(k,290+.92*158,1450-.92*800-10,1.0,4*Z(t*3)); insan(k,'okcu',610,1440,.90,dict(yaw=.35,I=dict(gul=1,agiz=.35,kas=.7,goz=.1,bakis=(.8,0)),sol=(-250,-170),sag=(250,-170) if v else (250,10),dirsek=(-1,1),ela=(180,180))); u=min(1,t/.35); ok(k,300+590*u if u<1 else 890,1076,0,105,1.); efekt(k,'TAM İSABET!',640,300,130,'#ffe03a',t-.35,-6)
KI=lambda i:A.KW[i][1]
SB=[(s1,0),(s2,b('Gazali')),(s3,b('Bir')),(s4,b('Kendisi')),(s5,b('Peki')),(s6,b('Oturup')),(s7,b('Başında')),(s8,b('Üç')),(s9,b('boş')),(s10,b('İki')),(s11,b('Neden')),(s12,b('Usta')),(s13,b('Sahteyi')),(s14,b('Yüzme')),(s15,b('Sonunda')),(s16,T_MAK),(s17,b('İçinde')),(s18,b('İtirazı')),(s19,b('Bana')),(s20,b('Karşı')),(s21,b('sahibinden')+.45)]; SB=[(f,max(0,a-.06)) for f,a in SB]
A.HT=17.6/A.SURE
if __name__=='__main__': calis(SB)
