from motor import *
DIL_=os.environ.get('DIL','tr'); TR=DIL_=='tr'
ayar('dikis' if TR else 'dikis_en',['1831,','PARİS.','TERZİLER','KIRIYOR.','PARA','PATENTİNİ',"SINGER'IN",'DAVA',"1854'TE",'PAY','ÖDÜYOR.','THIMONNIER','PARIS.','TAILORS','SMASH','SINGER','HOWE','ROYALTY','PAYS'],dil=DIL_)
def B(s_,n=0): return [w[1] for w in A.KW if w[0].startswith(s_)][n]
UNI='#2b4f8f'
def makine(k,x,y,s,t,tip='thimo',hiz=6.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); q=(math.sin(t*hiz*6.283)+1)/2
    # masa
    kutu(k,-260,-300,260,-260,'#a8703a','#7a4a22',10); [k.cizgi([(a,-262),(a*1.05,0)],22,.9,.9,c='#7a4a22') for a in(-230,230)]
    if tip=='thimo':
        k.cizgi([(-200,-300),(-200,-640),(150,-640),(150,-520)],34,.9,.9); k.cizgi([(-200,-300),(-200,-640),(150,-640),(150,-520)],20,.9,.9,c='#c9985a'); daire(k,-120,-470,70,'#c9985a',9); [k.cizgi([(-120,-470),(-120+60*math.cos(a+t*8),-470+60*math.sin(a+t*8))],7,.9,.9) for a in(0,2.1,4.2)]
        ny=-520+70*q; k.cizgi([(150,-520),(150,ny)],10,.9,.9); k.cizgi([(150,ny),(150,ny+40)],4,.9,.9,c='#d8d8de')
    else:
        G=egri([(-200,-300),(-210,-560),(-140,-640),(160,-640),(200,-600),(200,-500),(140,-480),(-120,-480),(-130,-300)],True); k.dol(G,'#1c1820'); k.kes(G); k.nokta((-220,-660,220,-300),12,lambda X,Y:.2,'#3a3448',.8); k.bit(); k.cizgi(G,13,kapali=True)
        [k.cizgi(egri([(-160+i*60,-600),(-120+i*60,-560),(-80+i*60,-600)]),8,.9,.9,c='#e8c23a') for i in range(4)]; daire(k,-230,-520,60,'#3a3448',8)
        ny=-480+60*q; k.cizgi([(160,-480),(160,ny)],10,.9,.9); k.cizgi([(160,ny),(160,ny+36)],4,.9,.9,c='#d8d8de')
    # kumas
    k.dol([(40,-300),(300,-300),(320,-286),(30,-286)],UNI,ham=True); k.cizgi([(40,-300),(300,-300)],7,.9,.9,ham=True); [k.cizgi([(60+i*28,-294),(76+i*28,-294)],4,.9,.9,c='#fff4e0',ham=True) for i in range(int(4+5*((t*.5)%1)))]
    c.restore()
def parca(k,x,y,t,n=9,s=1.):
    r=np.random.default_rng(int(x)); 
    for i in range(n): u=(t*1.4+i/n)%1; a=r.uniform(-2.8,-.3); v=r.uniform(200,420)*s; X=x+v*math.cos(a)*u; Y=y+v*math.sin(a)*u+500*u*u; P=[(X-14,Y-8),(X+16,Y-4),(X+8,Y+12),(X-12,Y+8)]; k.dol(P,['#c9985a','#7a4a22','#d8d8de'][i%3],ham=True); k.cizgi(P+[P[0]],5,.9,.9,ham=True)
def mesale(k,u):
    p,ac=u; k.c.save(); k.c.translate(*map(float,p)); k.c.rotate(ac+180); k.cizgi([(0,-40),(0,260)],20,.9,.9,c='#6b3f1f'); 
    for i,(c_,w_) in enumerate((('#e8401e',1),('#ffb03a',.6))): P=[(-50*w_,-40),(-30*w_,-150*w_),(0,-210*w_),(30*w_,-150*w_),(50*w_,-40)]; k.dol(P,c_); i==0 and k.cizgi(P,8,kapali=True)
    k.c.restore()
def cekic(k,u): p,ac=u; k.c.save(); k.c.translate(*map(float,p)); k.c.rotate(ac+180); k.cizgi([(0,-30),(0,240)],18,.9,.9,c='#8a5a30'); k.dol([(-70,-30),(70,-30),(70,-90),(-70,-90)],'#6a6f7c',ham=True); k.cizgi([(-70,-30),(70,-30),(70,-90),(-70,-90),(-70,-30)],8,.9,.9,ham=True); k.c.restore()
def kagit(k,u,yazi='PATENT'): p,ac=u; k.c.save(); k.c.translate(*map(float,p)); k.c.rotate(-8); kutu(k,-20,-180,220,140,'#fff4e0',None,9); [k.cizgi([(10,-120+j*40),(190,-120+j*40)],6,.6,.6,c='#8a7a6a',ham=True) for j in range(5)]; daire(k,160,90,34,'#c9281e',7); k.c.restore()
def kese(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); P=egri([(-90,0),(-110,-90),(-40,-150),(-60,-190),(60,-190),(40,-150),(110,-90),(90,0)],True); k.dol(P,'#c9a24a'); k.cizgi(P,11,kapali=True); k.cizgi([(-50,-160),(50,-160)],10,.9,.9,c='#7a4a22'); k.yaz('$',0,-60,110,'#7a4a22',0); c.restore()
def para(k,x,y,r=26): daire(k,x,y,r,'#f2c14a',7); k.yaz('$',x,y+r*.4,r*1.3,'#a8781e',0)
def f_atolye(k,kaos=0):
    R(k,0,0,W,1240,'#d9b27a'); R(k,0,0,W,240,'#8a5a30'); [R(k,x,0,x+40,240,'#6b3f1f') for x in range(40,W,180)]; k.cizgi([(0,240),(W,240)],12,.9,.9,ham=True); k.nokta((0,240,W,1240),22,lambda x,y:.18,'#a8803a',.8)
    for x in(110,540,970): kutu(k,x-120,330,x+120,700,'#bfe6f6',None,12); k.cizgi([(x,330),(x,700)],10,.9,.9,ham=True); k.cizgi([(x-120,515),(x+120,515)],10,.9,.9,ham=True)
    for i in range(6): x=60+i*190; [k.cizgi([(x+j*24,780),(x+j*24,900)],18,.9,.9,c=['#2b4f8f','#c9281e','#fff4e0'][j%3]) for j in range(3)]; k.cizgi([(x-20,780),(x+80,780)],8,.9,.9,ham=True)
    R(k,0,1240,W,H,'#9a6a3e'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True); [k.cizgi([(W/2+(i-9)*120,1240),(W/2+(i-9)*300,H)],7,.8,.8,c='#7a4a22',ham=True) for i in range(19)]
def f_dukkan(k):
    R(k,0,0,W,1240,'#f0e0c0'); R(k,0,0,W,220,'#2f5f50'); k.yaz('ELIAS HOWE',540,150,96,'#f2c14a',16); k.cizgi([(0,220),(W,220)],12,.9,.9,ham=True); k.nokta((0,220,W,1240),22,lambda x,y:.15,'#c9a874',.8)
    for x in(200,880): kutu(k,x-140,320,x+140,760,'#bfe6f6',None,12)
    for j in range(3): kutu(k,420,330+j*140,660,330+j*140+20,'#a8703a','#7a4a22',8)
    R(k,0,1240,W,H,'#b98f5c'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True)
    for i in range(8):
        for j in range(-6,12): f=lambda X,Y:540+(X-540)*(1+(Y-1240)/520); y0,y1=1240+85*i,1325+85*i; (i+j)%2==0 and k.dol([(f(j*140-140,y0),y0),(f(j*140,y0),y0),(f(j*140,y1),y1),(f(j*140-140,y1),y1)],'#a87a48',ham=True)
def f_vitrin(k):
    R(k,0,0,W,1240,'#8a2f3a'); k.nokta((0,0,W,1240),22,lambda x,y:.2,'#5a1f28',.8); R(k,0,0,W,200,'#f2c14a'); k.yaz('SINGER & CO.',540,140,90,'#7d1f3a',0); k.cizgi([(0,200),(W,200)],12,.9,.9,ham=True)
    for j in range(3):
        kutu(k,60,420+j*230,1020,450+j*230,'#a8703a','#7a4a22',9)
        for i in range(5): makine(k,150+i*195,420+j*230,.26,0,'singer')
    k.cizgi([(540,200),(540,300)],8,.9,.9); daire(k,540,320,40,'#f2c14a',8)
    R(k,0,1240,W,H,'#5a3a28'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True); [k.cizgi([(W/2+(i-9)*120,1240),(W/2+(i-9)*300,H)],7,.8,.8,c='#3f2818',ham=True) for i in range(19)]
def f_gemi(k):
    R(k,0,0,W,H,'#9fc8e8'); k.nokta((0,0,W,800),22,lambda x,y:max(0,.4*(1-y/800)),'#6f9fcf',.9); R(k,0,800,W,H,'#3f7fb0'); k.nokta((0,800,W,H),16,lambda x,y:.3,'#2f5f8f',.8)
    r=np.random.default_rng(3); [k.cizgi([(x,y),(x+60,y-10),(x+120,y)],7,.8,.8,c='#bfe6f6',ham=True) for x,y in zip(r.uniform(0,W,40),r.uniform(820,1900,40))]
    k.dol([(-50,1250),(1130,1150),(1130,1600),(-50,1700)],'#7a4a28',ham=True); k.cizgi([(-50,1250),(1130,1150)],12,.9,.9,ham=True); [k.cizgi([(x,1250-x*.09),(x,1150)],10,.9,.9,c='#5a3418') for x in range(40,1100,140)]; k.cizgi([(-50,1170),(1130,1070)],14,.9,.9,c='#5a3418')
    k.cizgi([(800,1180),(800,200)],26,.9,.9,c='#5a3418'); Y=[(560,260),(1040,240),(1060,1000),(540,1020)]; k.dol(Y,'#fff4e0',ham=True); k.cizgi(Y+[Y[0]],12,.9,.9,ham=True)
def f_sokak(k):
    R(k,0,0,W,H,'#9fd3ea'); k.nokta((0,0,W,700),22,lambda x,y:max(0,.4*(1-y/700)),'#5fa6d0',.9)
    for x0,x1,y,c_ in((-60,300,380,'#b5603a'),(300,760,300,'#d9c2a0'),(760,1140,420,'#8a4a3a')): kutu(k,x0,y,x1,1240,c_,None,12); [kutu(k,x0+30+i*110,y+60+j*170,x0+100+i*110,y+170+j*170,'#3a3a4a',None,8) for i in range(int((x1-x0-40)//110)) for j in range(int((900-y)//170))]
    kutu(k,320,620,740,1240,'#2f2a3a',None,12); kutu(k,340,760,720,1130,'#bfe6f6',None,10); k.dol([(320,620),(740,620),(740,720),(320,720)],'#c9281e',ham=True); k.cizgi([(320,620),(740,620),(740,720),(320,720),(320,620)],12,.9,.9,ham=True); k.yaz('SINGER',530,700,74,'#f2c14a',14)
    R(k,0,1240,W,H,'#a8a0a0'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True); [k.cizgi([(x,1240),(x-80,H)],7,.8,.8,c='#7a7272',ham=True) for x in range(0,W+200,160)]
def f_mahkeme(k):
    R(k,0,0,W,1240,'#6b3f2a'); k.nokta((0,0,W,1240),22,lambda x,y:.2,'#4a2a18',.8); [kutu(k,x,120,x+140,1100,'#7a4a30','#5a3420',10) for x in(40,900)]
    kutu(k,280,560,800,900,'#8a5a30','#5f3a1c',12); daire(k,540,300,120,'#f2c14a',10); k.yaz('USA',540,330,60,'#7a4a22',0)
    R(k,0,1240,W,H,'#5a3a28'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True); [k.cizgi([(0,1240+i*90),(W,1240+i*90)],6,.6,.6,c='#3f2818',ham=True) for i in range(8)]
def f_fabrika(k):
    R(k,0,0,W,1240,'#c9c2b0'); [k.cizgi([(x,0),(x,1240)],22,.9,.9,c='#8a8478') for x in range(60,W,240)]; [kutu(k,x+30,120,x+190,520,'#bfe6f6',None,10) for x in range(0,W,240)]; k.nokta((0,0,W,1240),22,lambda x,y:.15,'#9a9280',.8)
    R(k,0,1240,W,H,'#8a8478'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True)
def sec(i): return i
def s1(k,t,L):
    kam(k,1.06-.06*t/L,cx=540,cy=1000); fon(k,'atolye',f_atolye)
    for j,(x,y,s_) in enumerate(((150,1080,.42),(420,1080,.42),(690,1080,.42),(960,1080,.42),(330,1380,.6),(820,1380,.6))):
        makine(k,x,y,s_,t+j*.13,'thimo'); golge(k,x-200*s_,y+20*s_,120*s_/.5); insan(k,['dikisci','terzi3','dikisci2','terzi1','dikisci2','terzi3'][j],x-200*s_,y+20*s_,.3*s_/.5,dict(yaw=.5,I=dict(kas=.3,bakis=(.5,.3)),sag=(240,170+30*math.sin(t*6+j)),sol=(180,190),dirsek=(1,1)))
    etiket(k,540,250,'1831 · PARİS' if TR else '1831 · PARIS',None,84)
def tasma(k,t,L,kir=0):
    for j in range(7):
        x=-80+j*180+(80*t/L if not kir else 0); a=math.sin(t*7+j); ad=['terzi1','terzi2','terzi3','terzi1','terzi2','terzi3','terzi1'][j]; s_=.30+.04*(j%2); y=1430-(j%2)*60
        golge(k,x,y,140*s_/.3); P=dict(aysol=(-50+60*a,-30*max(0,a)),aysag=(50-60*a,-30*max(0,-a)),egim=10,yaw=.3,I=dict(kizgin=.9,kas=.9,agiz=.5),sag=(200,-140+60*a),sol=(-150,280),dirsek=(1,1))
        insan(k,ad,x,y,s_,P,on={1:mesale if j%2 else cekic})
def s2(k,t,L):
    kam(k,1.0,cx=540,cy=1000); fon(k,'atolye',f_atolye); [makine(k,x,1060,.5,t,'thimo') for x in(180,540,900)]
    tasma(k,t,L); efekt(k,'HAYIR!' if TR else 'NO!',760,520,120,'#ff5c48',t,-6)
def s3(k,t,L):
    kam(k,1.08,cx=540,cy=1100,dx=8*math.sin(t*30)*(t<.3)); fon(k,'atolye2',f_atolye,1)
    for j,x in enumerate((200,560,920)):
        k.c.save(); k.c.translate(x,1150); k.c.rotate(-18+j*16); makine(k,0,0,.55,0,'thimo'); k.c.restore(); parca(k,x,950,t+j*.3)
    for j,(x,yo) in enumerate(((330,1),(760,-1))): a=max(0,math.sin(t*8+j)); golge(k,x,1430,140); insan(k,['terzi2','terzi3'][j],x,1430,.32,dict(yon=yo,yaw=.3,I=dict(kizgin=1,kas=1),sag=(220,-200+300*a),sol=(150,-150+300*a),dirsek=(1,1),egim=8),on={1:cekic})
    efekt(k,'KRAŞ!' if TR else 'CRASH!',540,520,170,'#ffe03a',t,-8)
def s4(k,t,L):
    kam(k,1.0+.05*t/L); fon(k,'isin',lambda q:isin(q,W/2,850,'#2f5f8f','#3f7fb0',30,'#bfe6f6',950))
    golge(k,320,1430,150); insan(k,'howe',320,1430,.42,dict(yaw=.5,I=dict(kas=.5,bakis=(.6,0)),sag=(150,180),sol=(-150,180),dirsek=(1,-1)))
    golge(k,780,1430,160); insan(k,'singer',780,1430,.42,dict(yaw=-.5,yon=-1,I=dict(kas=.5,bakis=(-.6,0)),sag=(150,180),sol=(-150,180),dirsek=(1,-1)))
    for i in range(3): para(k,540+60*math.sin(t*3+i*2),700+i*90+20*math.cos(t*3+i),34)
    efekt(k,'?',540,500,220,'#ffe03a',t,-4)
def s5(k,t,L):
    kam(k,1.04-.04*t/L); fon(k,'dukkan',f_dukkan); makine(k,760,1300,.62,t,'howe')
    golge(k,450,1440,160); insan(k,'howe',450,1440,.42,dict(yaw=.4,I=dict(gul=.6,agiz=.2),sag=(230,-40),sol=(-150,300),dirsek=(1,1)),on={1:kagit})
    etiket(k,540,420,'1846 · BOSTON',None,80)
def s6(k,t,L):
    kam(k,1.0); fon(k,'dukkan',f_dukkan); makine(k,640,1300,.52,t,'howe')
    golge(k,440,1440,150); insan(k,'howe',440,1440,.40,dict(yaw=.5,I=dict(kas=.6,goz=.1),sag=(260,120),sol=(-120,300),dirsek=(1,1),elt=('yumruk','isaret')))
    for j,(x,ad) in enumerate(((840,'dikisci2'),(990,'terzi2'))): a=math.sin(t*5+j); golge(k,x,1440,130); insan(k,ad,x,1440,.36,dict(yon=-1,yaw=-.4,bas=12*a,I=dict(kas=-.3,agiz=.1),sag=(150,180),sol=(-150,180),dirsek=(1,-1)))
    efekt(k,'HAYIR' if TR else 'NOPE',820,520,110,'#ffffff',t,-6)
def s7(k,t,L):
    kam(k,1.0+.05*t/L); fon(k,'gemi',f_gemi)
    golge(k,480,1320,150); insan(k,'howe',480,1320,.38,dict(yaw=.3,egim=4,I=dict(uzgun=.8,goz=-.3),sag=(160,170),sol=(-150,200),dirsek=(1,-1)))
    kutu(k,580,1230,720,1320,'#7a4a28','#5a3418',9); k.cizgi([(620,1230),(620,1200),(680,1200),(680,1230)],8,.9,.9,ham=True)
    etiket(k,540,300,'İNGİLTERE ↔ ABD' if TR else 'ENGLAND ↔ USA',None,72)
def s8(k,t,L):
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'sokak',f_sokak)
    for j,x in enumerate((420,620)): makine(k,x,1120,.32,t,'singer')
    x0=470+40*t; a=math.sin(t*7); golge(k,x0,1440,120); insan(k,'dikisci',x0,1440,.30,dict(yon=1,yaw=.4,I=dict(gul=.6),sag=(70,210),sol=(-70,210),dirsek=(1,-1),**{q:v for q,v in yuru(t).items() if q!='f'}))
    makine(k,x0+10,1330,.18,0,'singer')
    golge(k,860,1440,120); insan(k,'dikisci2',860,1440,.30,dict(yon=1,yaw=.4,I=dict(gul=.5),sag=(250,40),sol=(-150,240),dirsek=(1,1)))
    golge(k,1010,1440,120); insan(k,'terzi2',1010,1440,.30,dict(yon=-1,yaw=-.4,I=dict(gul=.8,agiz=.3),sag=(250,30),sol=(-150,240),dirsek=(1,1)))
    v=(t*1.5)%1; para(k,925+20*v,1180-40*math.sin(v*math.pi),18)
def s9(k,t,L):
    kam(k,1.15-.06*t/L,cx=540,cy=1150); fon(k,'sokak',f_sokak); makine(k,530,1110,.42,t,'singer')
    k.c.save(); k.c.translate(840,700); daire(k,0,0,150,'#fff4e0',12); k.cizgi([(-110,0),(110,0)],10,.9,.9,c='#2b4f8f'); [k.cizgi([(-100+i*40,-12),(-80+i*40,12)],8,.9,.9,c='#c9281e') for i in range(6)]; k.c.restore(); k.cizgi([(640,980),(740,820)],8,.8,.8)
    golge(k,440,1440,150); insan(k,'howe',440,1440,.42,dict(yaw=.6,I=dict(sok=1,kas=.8),sag=(250,-80),sol=(-120,300),dirsek=(1,1),elt=('yumruk','isaret')))
    efekt(k,'BENİM!' if TR else 'MINE!',300,520,130,'#ff5c48',t,-6)
def s10(k,t,L):
    kam(k,1.0+.04*t/L); fon(k,'mahkeme',f_mahkeme); u=t*3
    insan(k,'hakim',540,1010,.34,dict(yaw=0,I=dict(kas=.4),sag=(220,-60+120*max(0,math.sin(u*2))),sol=(-150,200),dirsek=(1,1)),on={1:lambda k,u_:(k.c.save(),k.c.translate(*map(float,u_[0])),k.c.rotate(u_[1]+180),k.cizgi([(0,0),(0,150)],14,.9,.9,c='#6b3f1f'),k.dol([(-50,-10),(50,-10),(50,-60),(-50,-60)],'#6b3f1f',ham=True),k.c.restore())})
    kutu(k,280,860,800,1000,'#8a5a30','#5f3a1c',12)
    golge(k,420,1440,150); insan(k,'howe',420,1440,.40,dict(yaw=.5,I=dict(kas=.7),sag=(260,40),sol=(-120,300),dirsek=(1,1),elt=('yumruk','isaret')))
    golge(k,850,1440,160); insan(k,'singer',850,1440,.40,dict(yaw=-.5,yon=-1,I=dict(kizgin=.6,kas=.6),sag=(150,180),sol=(-150,180),dirsek=(1,-1)))
    efekt(k,'TAK!' if TR else 'BANG!',540,480,140,'#ffe03a',t,-6) if (t%1)<.5 else None
    etiket(k,540,250,'1854',None,110)
def s11(k,t,L):
    kam(k,1.0); fon(k,'fabrika',f_fabrika); u=t*.35
    k.cizgi([(-50,1180),(1130,1180)],40,.9,.9,c='#3a3448')
    for j in range(5): x=((j*.25+u)%1.25)*1100-120; makine(k,x,1160,.32,t,'singer')
    kutu(k,820,1260,1040,1440,'#7a4a28','#5a3418',10); k.yaz('HOWE',930,1240,52,'#ffffff',12)
    for j in range(5): v=((u*4+j/5)%1); para(k,900+20*math.sin(j),900+330*v,22)
    golge(k,450,1440,150); insan(k,'howe',450,1440,.40,dict(yaw=.5,I=dict(gul=.9,agiz=.3),sag=(250,40),sol=(-150,300),dirsek=(1,1)))
def s12(k,t,L):
    kam(k,1.0+.04*t/L); fon(k,'vitrin',f_vitrin); makine(k,560,1290,.5,t,'singer'); u=min(1,t/L*1.6)
    golge(k,860,1440,160); insan(k,'singer',860,1440,.42,dict(yaw=-.4,yon=-1,I=dict(kas=-.2,agiz=.2,uzgun=.3),sag=(250,40),sol=(-150,300),dirsek=(1,1)))
    kese(k,780-220*u,1070,.6)
    golge(k,450,1440,150); insan(k,'howe',450,1440,.40,dict(yaw=.5,I=dict(gul=.8,agiz=.3),sag=(250,150),sol=(230,190),dirsek=(1,1),elt=('acik','acik')))
def s13(k,t,L):
    kam(k,1.0+.05*t/L); fon(k,'atolye3',f_atolye,1)
    for x in(200,880): k.c.save(); k.c.translate(x,1250); k.c.rotate(70 if x<540 else -60); makine(k,0,0,.4,0,'thimo'); k.c.restore()
    makine(k,560,1220,.5,t,'thimo')
    golge(k,440,1440,150); insan(k,'thimo',440,1440,.40,dict(yaw=.5,I=dict(gul=.4,goz=-.2),sag=(250,120),sol=(-120,300),dirsek=(1,1)))
    for j,(x,ad) in enumerate(((840,'dikisci'),(990,'dikisci2'))): a=math.sin(t*9+j); golge(k,x,1440,120); insan(k,ad,x,1440,.33,dict(yon=-1,yaw=-.4,I=dict(gul=.9,agiz=.3),sag=(60,120+20*a),sol=(-20,120-20*a),dirsek=(1,-1),elt=('acik','acik')))
    efekt(k,'ALKIŞ!' if TR else 'BRAVO!',820,520,120,'#ffe03a',t,-6)
def s14(k,t,L):
    kam(k,1.0+.04*t/L); fon(k,'isin2',lambda q:isin(q,W/2,850,'#c9281e','#e04a34',30,'#ffd98a',950))
    makine(k,730,980,.5,t,'singer'); kutu(k,610,990,850,1060,'#fff4e0',None,9); k.yaz('?',730,1050,70,'#c9281e',0)
    for x,ad,yo in((480,'thimo',1),(730,'howe',1),(960,'singer',-1)): golge(k,x,1330,110); insan(k,ad,x,1330,.27,dict(yon=yo,yaw=.3*yo,I=dict(kas=.3),sag=(210,-130),sol=(-150,180),dirsek=(1,-1)))
    for x,s_ in((480,'THIMONNIER'),(730,'HOWE'),(960,'SINGER')): k.yaz(s_,x,1400,30,'#ffffff',10)
if TR: SB=[(s1,0),(s2,B('Bir')),(s3,B('makinelerin')),(s4,B('Peki')),(s5,B('1846')),(s6,B('Ama')),(s7,B('Şansını')),(s8,B('Döndüğünde')),(s9,B('içinde')),(s10,B('Howe',2)),(s12,B('Yani')),(s11,B('parasının')),(s13,B('Bence')),(s14,B('Sence'))]
else: SB=[(s1,0),(s2,B('One')),(s3,B('and')),(s4,B('So')),(s5,B('In')),(s6,B('But')),(s7,B('He')),(s8,B('When')),(s9,B('and',2)),(s10,B('Howe',2)),(s12,B('So',1)),(s11,B('pays')),(s13,[w[1] for w in A.KW if w[0]=='I'][0]),(s14,B('Whose'))]
if __name__=='__main__':
    if sys.argv[1]=='orta': sys.argv=[sys.argv[0],'dene',','.join(str(round((SB[i][1]+(SB[i+1][1] if i+1<len(SB) else A.SURE))/2,2)) for i in range(len(SB))),'7']
    calis(SB)
