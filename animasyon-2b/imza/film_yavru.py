from motor import *
ayar('yavru',['HASTA','YAVRU','YEDİ','NEDEN','DİŞLERİNDEN','HASTALANMIŞ','BIRAKMAMIŞLAR','ISITMIŞ','İYİLEŞİR','KURTULAMAMIŞ','AYIRMAMIŞ','KÖPEK','SEVGİSİ','İZİNİ']); BT=('#c9a06a','#93703f')
def ates(k,x,y,s,t,g=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); [k.cizgi([(a,18),(b,-20)],40,.9,.9,ham=True) or k.cizgi([(a,18),(b,-20)],22,.9,.9,c='#7a4a28',ham=True) for a,b in((-110,90),(110,-90))]
    if g>.05:
        c.scale(1,g); q=math.sin; A=[(-86,0),(-100,-70),(-60,-120+10*q(t*13)),(-54,-70),(-20,-210+22*q(t*11)),(24,-110),(56,-160+16*q(t*15+1)),(94,-70),(84,0),(0,20)]; k.dol(A,'#e0501d'); k.cizgi(A,12,kapali=True); k.dol([(-52,0),(-58,-60),(-24,-110+12*q(t*14)),(8,-130+14*q(t*12+2)),(40,-70),(52,0),(0,14)],'#ff9a2e'); k.dol([(-26,2),(-26,-40),(0,-80+10*q(t*17)),(26,-36),(26,2)],'#ffe27a')
        [k.c.drawCircle(-60+i*40+20*q(t*3+i),-160-((t*160+i*70)%260),7*(1-((t*160+i*70)%260)/260)+2,k.boya('#ffd54a')) for i in range(5)]
    [(k.dol([(a-34,30),(a-26,2),(a+8,-6),(a+34,10),(a+30,34),(a-10,40)],'#8f8a84'),k.cizgi([(a-34,30),(a-26,2),(a+8,-6),(a+34,10),(a+30,34),(a-10,40)],9,kapali=True)) for a in(-130,-66,0,66,130)]; c.restore()
def el_izi(k,x,y,s,c_,a=0): c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); [k.cizgi([(0,0),(math.sin(q)*L,-math.cos(q)*L)],15,1,.8,c=c_,ham=True) for q,L in((-.9,56),(-.32,82),(-.05,90),(.24,84),(.52,70))]; c.drawCircle(0,4,27,k.boya(c_)); c.restore()
def geyik(k,x,y,s,t,duz=None):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); q=math.sin(t*15); P='#b5703a'; Pg='#7d4a22'
    for a,f in((-86,q),(86,-q),(-110,-q),(110,q)): k.cizgi([(a,-120),(a+60*f,-60),(a+110*f,0)],38,.9,.6) ; k.cizgi([(a,-120),(a+60*f,-60),(a+106*f,-4)],20,.9,.6,c=P if a in(-110,110) else Pg)
    G=[(-150,-150),(-120,-216),(0,-206),(120,-226),(170,-180),(140,-116),(0,-100),(-120,-104)]; k.dol(G,P); k.kes(G); k.dol([(-160,-130),(180,-140),(180,-60),(-160,-60)],'#f0d6a8'); k.bit(); k.cizgi(G,13,kapali=True); B=[(120,-200),(160,-300),(200,-350),(270,-330),(290,-296),(240,-276),(210,-230),(170,-160)]; k.dol(B,P); k.cizgi(B,13,kapali=True); k.c.drawCircle(222,-322,9,k.boya(k.mur)); k.c.drawCircle(284,-308,10,k.boya(k.mur))
    [(k.cizgi(e,19,.8,.4),k.cizgi(e,8,.8,.4,c='#f0d6a8')) for e in ([(190,-346),(160,-430),(190,-500)],[(172,-420),(120,-450)],[(214,-350),(240,-430),(300,-480)],[(238,-424),(210,-490)])]; k.cizgi([(-150,-180),(-180,-200)],18,.8,.4); c.restore()
def cam(k,x,y,s,kar=1,c_='#2f6b5c'):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); R(k,-14,-30,14,10,'#5a3520'); 
    for i in range(3): Y=-20-90*i; w=110-26*i; Q=[(-w,Y),(0,Y-150),(w,Y),(w*.5,Y-10),(0,Y+6),(-w*.5,Y-10)]; k.dol(Q,c_,ham=True); kar and k.dol([(-w*.45,Y-88),(0,Y-150),(w*.45,Y-88),(w*.2,Y-72),(0,Y-92),(-w*.2,Y-70)],'#ffffff',ham=True); k.cizgi(Q+[Q[0]],11,.8,.8,ham=True)
    c.restore()
def yildiz(k,n,sd,y1,a=1.):
    r=np.random.default_rng(sd); [k.c.drawCircle(r.uniform(0,W),r.uniform(0,y1),r.uniform(2,6),k.boya('#fff6d8',a)) for _ in range(n)]
def f_magara(k,sonuk=0):
    A,B_,C_=('#a8603a','#7a3f26','#5a2c1a') if not sonuk else ('#4a5a78','#33405a','#232d42')
    R(k,0,0,W,H,A); k.nokta((0,0,W,1250),26,lambda x,y:max(0,min(.46,(math.hypot(x-640,y-1100)-430)/900)),C_,.95); r=np.random.default_rng(4)
    AG=[(60,1200),(40,800),(110,560),(250,430),(400,470),(470,640),(480,900),(500,1200)]; k.dol(AG,'#14254a'); k.kes(AG); yildiz(k,50,3,900); k.c.drawCircle(330,600,54,k.boya('#fff6d8')); k.c.drawCircle(352,588,46,k.boya('#14254a')); k.dol([(0,1000),(150,900),(300,980),(420,920),(560,1000),(560,1250),(0,1250)],'#dce8f5'); k.cizgi([(0,1000),(150,900),(300,980),(420,920),(560,1000)],9,.5,.5); cam(k,170,1040,.8,1,'#1f3f50'); cam(k,400,1060,.6,1,'#1f3f50'); k.bit(); k.cizgi(AG,18,.8,.8)
    for q in ([(0,0),(120,90),(260,40),(420,130),(620,60),(800,150),(960,70),(W,120),(W,0)],): k.dol(q,B_); k.cizgi(q[:-1],14,.6,.6)
    [(k.dol([(x-w,0),(x,h_),(x+w,0)],B_),k.cizgi([(x-w,40),(x,h_),(x+w,40)],11,.5,.5)) for x,w,h_ in((560,50,230),(700,36,170),(1010,60,280))]
    cc='#6b1f14' if not sonuk else '#1f2740'
    if 1:
        k.c.save(); k.c.translate(800,470); k.c.scale(.62,.62); [k.cizgi(q,20,.7,.3,c=cc) for q in ([(-150,0),(0,-34),(130,0)],[(-150,0),(-176,-60),(-226,-76)],[(-176,-60),(-150,-130),(-190,-170)],[(-150,-130),(-110,-160)],[(-120,10),(-150,110)],[(-90,6),(-80,110)],[(100,6),(90,110)],[(124,6),(160,104)])]; k.dol([(-150,-6),(0,-40),(130,-6),(110,34),(0,40),(-130,30)],cc); k.c.restore(); el_izi(k,640,700,.8,cc,-10); el_izi(k,960,640,.9,cc,12); el_izi(k,1010,810,.7,cc,-6)
        [k.cizgi([(690+i*62,860),(700+i*62,800),(720+i*62,770)],12,.8,.3,c=cc) or k.cizgi([(700+i*62,800),(676+i*62,780)],9,.8,.3,c=cc) for i in range(4)]
    R(k,0,1240,W,H,'#8a5434' if not sonuk else '#3a4660'); k.cizgi(egri([(0,1240),(300,1228),(700,1250),(W,1236)]),13,.8,.8,ham=True); k.nokta((0,1250,W,H),24,lambda x,y:.40*max(0,(y-1300)/620),C_); [(k.dol([(x-w,y),(x-w*.8,y-w*.5),(x,y-w*.7),(x+w*.8,y-w*.4),(x+w,y)],B_),k.cizgi([(x-w,y),(x-w*.8,y-w*.5),(x,y-w*.7),(x+w*.8,y-w*.4),(x+w,y)],11,.7,.7)) for x,y,w in((560,1246,40),(1030,1250,70),(930,1250,40))]
def yatak(k,x,y,w): Q=[(x-w/2,y),(x-w*.46,y-90),(x-w*.2,y-130),(x+w*.2,y-126),(x+w*.46,y-84),(x+w/2,y),(x+w*.3,y+36),(x-w*.3,y+36)]; k.dol(Q,'#9a7a56'); k.kes(Q); k.dol([(x+w*.1,y-200),(x+w,y-200),(x+w,y+100),(x-w*.1,y+100),(x+w*.2,y-40)],'#6b5238'); r=np.random.default_rng(6); [k.cizgi([(a,b),(a+7,b+22)],7,.8,.1,c='#d8b888' if i%3==0 else '#4a3826') for i,(a,b) in enumerate(zip(r.uniform(x-w/2,x+w/2,70),r.uniform(y-120,y+20,70)))]; k.bit(); k.cizgi(Q,14,kapali=True)
def f_kar(k,ak=0):
    R(k,0,0,W,H,'#9fd0ea' if not ak else '#8f9fd0'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.4*(1-y/850)),'#5a9ac8' if not ak else '#5a68a8',.9); [ (k.dol(q,c_,ham=False),k.cizgi(q[:-2],11,.6,.6)) for q,c_ in (([(-40,860),(160,620),(300,740),(470,540),(640,760),(820,600),(W+60,820),(W+60,1300),(-40,1300)],'#c3d4ea'),)]; [k.dol([(x-60,y+70),(x,y),(x+60,y+80),(x+20,y+60),(x-10,y+84)],'#ffffff') for x,y in((160,622),(470,542),(820,602))]
    for x,y,s in((60,1010,.9),(230,980,.7),(930,1000,.9),(1050,1040,1.1),(780,970,.6)): cam(k,x,y,s)
    for x,y,s in((560,1080,1.),): k.c.save(); k.c.translate(x,y); k.c.scale(s,s); Q=[(-130,0),(-20,-230),(10,-240),(120,0)]; k.dol(Q,'#a8794a',ham=True); k.dol([(10,-240),(120,0),(30,0)],'#75502e',ham=True); k.cizgi(Q+[Q[0]],12,.8,.8,ham=True); [k.cizgi([(0,-220),(a,-280)],10,.8,.5) for a in(-36,0,34)]; k.dol([(-30,0),(0,-110),(26,0)],'#2a1a14',ham=True); k.c.restore()
    R(k,0,1060,W,H,'#f4f9ff'); k.cizgi(egri([(0,1070),(260,1050),(560,1080),(840,1054),(W,1074)]),10,.6,.6,ham=True); k.nokta((0,1080,W,H),24,lambda x,y:.34*max(0,(y-1250)/650),'#b8cce6'); [k.cizgi([(x,y),(x+90,y-14),(x+180,y)],9,.1,.1,c='#a8c0de') for x,y in((80,1180),(480,1230),(800,1160),(620,1700),(860,1820),(420,1500))]
def kar(k,t,n=46,hz=1.): r=np.random.default_rng(9); [ (k.c.drawCircle((x+hz*160*t*(.6+z)+30*math.sin(t*2+x))%(W+40)-20,(y+230*t*(.6+z))%(H+40)-20,5+9*z,k.boya('#ffffff',.92))) for x,y,z in zip(r.uniform(0,W,n),r.uniform(0,H,n),r.uniform(0,1,n))]
def f_ocak(k):
    R(k,0,0,W,H,'#f2b86a'); k.nokta((0,0,W,700),24,lambda x,y:max(0,.4*(1-y/700)),'#d98a3a',.9); [ (k.dol(q,c_),k.cizgi(q[:-2],12,.6,.6)) for q,c_ in (([(-20,500),(200,430),(420,520),(700,400),(900,470),(1100,420),(1100,1400),(-20,1400)],'#c9763f'),([(-20,820),(260,760),(560,860),(860,740),(1100,800),(1100,1400),(-20,1400)],'#a8552a'))]; r=np.random.default_rng(2); [k.cizgi([(x,y),(x+r.uniform(40,120),y+r.uniform(-10,20))],8,.2,.2,c='#7a3a1c') for x,y in zip(r.uniform(0,1000,26),r.uniform(540,1200,26))]
    R(k,0,1230,W,H,'#c98f58'); k.cizgi([(0,1230),(W,1230)],12,.9,.9,ham=True); k.nokta((0,1240,W,H),24,lambda x,y:.4*max(0,(y-1340)/580),'#8a5a30'); [(k.dol([(x-w,y),(x-w*.7,y-w*.7),(x+w*.2,y-w*.9),(x+w,y-w*.3),(x+w*.9,y)],'#8f8a84'),k.cizgi([(x-w,y),(x-w*.7,y-w*.7),(x+w*.2,y-w*.9),(x+w,y-w*.3),(x+w*.9,y)],10,kapali=True)) for x,y,w in((90,1240,60),(1000,1250,80),(880,1236,40))]
    k.cizgi([(120,1230),(180,760)],24,.9,.9,ham=True); k.cizgi([(240,1230),(190,760)],24,.9,.9,ham=True); k.cizgi([(120,1230),(180,760)],12,.9,.9,ham=True,c='#a87840'); k.cizgi([(240,1230),(190,760)],12,.9,.9,ham=True,c='#a87840')
def f_ev(k):
    R(k,0,0,W,1240,'#ffd98a'); [R(k,x,0,x+50,1240,'#ffe6b0') for x in range(0,1100,120)]; kutu(k,120,330,440,760,'#bfe6f5','#8fc8de',16); k.cizgi([(280,330),(280,760)],11,.9,.9,ham=True); k.cizgi([(120,545),(440,545)],11,.9,.9,ham=True); k.dol([(100,310),(190,310),(150,560),(100,800)],'#c9462c',ham=True); k.dol([(460,310),(370,310),(410,560),(460,800)],'#c9462c',ham=True); kutu(k,680,330,960,560,'#fffdf5',None,14); k.c.save(); k.c.translate(820,500); k.c.scale(.55,.55); k.c.restore(); yavru_bas(k,820,450,.8,1,.2,.5); R(k,0,1240,W,H,'#b97a45'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True); k.nokta((0,1240,W,H),24,lambda x,y:.38*max(0,(y-1340)/580),'#7a4d26')
    kutu(k,330,880,1060,1280,'#3f8f8a','#2a6460',14); kutu(k,290,960,400,1330,'#4fa8a2','#2f7a74',14); kutu(k,990,960,W+40,1330,'#4fa8a2','#2f7a74',14); k.cizgi([(700,900),(700,1130)],9,.8,.8); kutu(k,400,1120,990,1230,'#57b5ae','#36867f',12)
EL_=dict(sol=(-22,238),sag=(26,246),dirsek=(1,-1))
def tas_adam(k,ad,x,y,s,P): insan(k,ad,x,y,s,P)
def grup(k,t,I1,I2,I3,p1={},p2={},p3={},x=(300,560,880)):
    q=math.sin; insan(k,'avci',x[0],1400,.86,dict(yaw=.45,bas=8,I=I1,**EL_)|p1); insan(k,'oglan',x[2],1370,.98,dict(yon=-1,yaw=.45,bas=10,I=I3,**EL_)|p3); insan(k,'ana',x[1],1395,.84,dict(yaw=.3,bas=8,I=I2,**EL_)|p2)
UZ=lambda t,*b:dict(uz=1,kas=.35,goz=-.75,bakis=(.5,.95),gul=-.7,kir=kirp(t,*b))
def s1(k,t,L):
    kam(k,1.02+.07*t/L,650,1050); fon(k,'mag',f_magara); ates(k,960,1300,.0+.001,t) if 0 else None; ates(k,120,1330,.75,t); grup(k,t,UZ(t,1.,3.4),UZ(t,1.6,3.),UZ(t,.7,2.6),x=(390,640,930)); yatak(k,650,1390,860); yavru(k,690,1360,.98,'yat',t,battaniye=BT,goz=.35 if not kirp(t,1.9,3.2) else 0,uzgun=1,bak=(0,.3)); etiket(k,560,260,'14.000 YIL ÖNCE',None,70,min(1.08,yay(t,.1,2.6,8)))
def s2(k,t,L):
    t1=bs('mezarda')-bs("Almanya'da"); kam(k,1.05,640,900); fon(k,'ocak',f_ocak); u=S(t1-.1,t1+.2,t); q=math.sin(t*7)*(1-u); insan(k,'kazici',930,1400,.84,dict(yon=-1,yaw=.4,bas=12*u,I=dict(kas=.8*u,goz=-.6+.9*u,agiz=.4*u,bakis=(.7,.8),kir=kirp(t,.8)),sol=(-110,310),sag=(140,40+0*u) if u>.5 else (120,300),dirsek=(1,1 if u>.5 else -1),ela=(None,180 if u>.5 else None)),{1:lambda k,u_:(k.cizgi([(float(u_[0][0]),float(u_[0][1])-30),(float(u_[0][0]),float(u_[0][1])-80)],12,.9,.9),daire(k,float(u_[0][0]),float(u_[0][1])-130,46,'#ffe27a',10))} if u>.5 else None)
    X=430; insan(k,'kazici',X,1420,.94,dict(yaw=.5,egim=14+12*q,kalca=(-10,24),I=dict(kizgin=.4*(1-u),kas=.9*u,goz=-.6+1.1*u,agiz=.1+.5*u,bakis=(.7,.8)),sol=(40,230+60*q),sag=(170,280+60*q),dirsek=(1,-1)),{1:lambda k,u_:(k.cizgi([(float(u_[0][0])-150,float(u_[0][1])-110),(float(u_[0][0])+110,float(u_[0][1])+150)],28,.9,.9,ham=True),k.cizgi([(float(u_[0][0])-150,float(u_[0][1])-110),(float(u_[0][0])+110,float(u_[0][1])+150)],14,.9,.9,c='#a87840',ham=True),k.dol([(float(u_[0][0])+80,float(u_[0][1])+130),(float(u_[0][0])+150,float(u_[0][1])+90),(float(u_[0][0])+190,float(u_[0][1])+220),(float(u_[0][0])+90,float(u_[0][1])+200)],'#8f9aa0'),k.cizgi([(float(u_[0][0])+80,float(u_[0][1])+130),(float(u_[0][0])+150,float(u_[0][1])+90),(float(u_[0][0])+190,float(u_[0][1])+220),(float(u_[0][0])+90,float(u_[0][1])+200)],11,kapali=True))})
    Q=[(430,1420),(520,1380),(760,1372),(900,1420),(800,1480),(540,1486)]; k.dol(Q,'#7a2f1c'); k.cizgi(Q,13,kapali=True); u>0 and [k.cizgi([(660+a*90,1360-20*abs(a)),(660+a*150,1290-50*(1-abs(a)*.6))],15,.6,.1,c='#ffe03a') for a in(-1,-.5,0,.5,1)]
    etiket(k,560,250,'ALMANYA','1914',96,min(1.08,yay(t,.1,2.6,8))); efekt(k,'HEY!',250,560,120,'#ffe03a',t-t1,-9)
def cerceve(k,x,y,r,z,ic,c_):
    if z<=.03: return
    c=k.c; c.save(); c.translate(x,y); c.scale(z,z); c.drawCircle(8,10,r+18,k.boya(k.mur)); c.drawCircle(0,0,r+16,k.boya(k.mur)); c.drawCircle(0,0,r+5,k.boya('#ffde60')); c.drawCircle(0,0,r-8,k.boya(k.mur)); p=skia.Path(); p.addCircle(0,0,r-14); k.kes(p); R(k,-r,-r,r,r,c_); k.nokta((-r,-r,r,r),22,lambda a,b:.32*max(0,(b+r*.4)/r),'#120d14',.25); ic(); k.bit(); c.restore()
def s3(k,t,L):
    kam(k,1+.04*t/L); fon(k,'z3',lambda q:isin(q,560,760,'#7a2f1c','#9a4226',30,'#f2b86a',1000)); b=bs('Bir'); Z=[min(1.06,yay(t,bs(w)-b-.1,2.6,7)) for w in('kadın,','adam','köpekleri.')]
    cerceve(k,300,480,220,Z[0],lambda:insan(k,'ana',0,870,.98,dict(yaw=.2,I=dict(gul=.7,goz=-.5,kir=kirp(t,1.4)))),'#e8a05a'); cerceve(k,790,520,220,Z[1],lambda:insan(k,'avci',0,880,.98,dict(yaw=-.2,I=dict(gul=.7,goz=-.5,kir=kirp(t,1.9)))),'#5fa8a0'); cerceve(k,590,1010,250,Z[2],lambda:yavru_bas(k,0,30,1.75,1 if not kirp(t,2.3) else 0,.2+.2*math.sin(t*5),.9,6*math.sin(t*4)),'#8fd0ea')
def kalp(k,x,y,s,c_='#ff5a6a'): P=[(0,40),(-44,0),(-40,-34),(-14,-40),(0,-18,1),(14,-40),(40,-34),(44,0)]; k.c.save(); k.c.translate(x,y); k.c.scale(s,s); k.dol(P,c_); k.cizgi(P,9,kapali=True); k.c.restore()
def s4(k,t,L):
    kam(k,1+.06*t/L,640,900); fon(k,'kar',f_kar); kar(k,t); golge(k,670,1400,260); yavru(k,660,1400,1.75,'otur',t,goz=1 if not kirp(t,.9) else 0,dil=1,kulak=.15+.15*math.sin(t*6),egik=6*math.sin(t*4),bak=(0,0)); [kalp(k,x+16*math.sin(t*4+i),y-((t*130+i*90)%300),.9) for i,(x,y) in enumerate(((330,900),(980,1000),(250,1080)))]; etiket(k,540,250,'7 AYLIK',None,110,min(1.08,yay(t,bs('yedi')-bs('Köpek daha')-.1,2.6,8)))
def s5(k,t,L):
    kam(k,1+.10*t/L,640,850); fon(k,'z5',lambda q:isin(q,650,850,'#4a1f86','#6632ad',30,'#ffb0d0',950)); e=S(.5,.8,t)*14-S(1.8,2.1,t)*28; yavru(k,650,1420,1.95,'otur',t*.3,goz=1 if not kirp(t,1.3,2.8) else 0,egik=e,kulak=.35*S(.5,.7,t),bak=(.3*math.sin(t),-.5),salla=.4); [efekt(k,'?',x,y,b,'#ffe03a',t-a,r) for x,y,b,a,r in((230,400,260,.05,-14),(920,330,210,.4,12),(170,820,160,.8,-20))]
def f_vet(k): f_lab(k,0)
def s6(k,t,L):
    kam(k,1.04+.04*t/L,640,900); fon(k,'lab',f_lab); insan(k,'vet',890,1420,.92,dict(yon=-1,yaw=.45,bas=6,I=dict(kas=.3+.5*S(.7,.9,t),goz=-.4+.3*S(.7,.9,t),bakis=(.7,.3),agiz=.25*S(.7,.9,t),kir=kirp(t,.5,1.7)),sag=(190,110),sol=(-110,320),dirsek=(1,1),ela=(None,175))); tezgah(k,60,760,1130,1440)
    z=min(1.05,yay(t,.1,2.2,7)); c=k.c; c.save(); c.translate(440,690); c.scale(z,z); k.cizgi([(210,210),(330,330)],56,.9,.9,ham=True); k.cizgi([(210,210),(326,326)],32,.9,.9,ham=True,c='#c9462c'); c.drawCircle(0,0,318,k.boya(k.mur)); c.drawCircle(0,0,302,k.boya('#e8d8a0')); c.drawCircle(0,0,280,k.boya(k.mur)); p=skia.Path(); p.addCircle(0,0,270); k.kes(p); R(k,-300,-300,300,300,'#2f7f86'); k.nokta((-280,-280,280,280),26,lambda a,b:.3*max(0,(b+100)/300),'#174048')
    D_=[(-120,-190),(-40,-214),(60,-206),(130,-170),(140,-60),(110,30),(150,190),(110,230),(60,120),(0,70),(-60,120),(-104,230),(-150,190),(-116,30),(-146,-60)]; k.dol(D_,'#fff8e6'); k.kes(D_); k.dol([(40,-240),(200,-240),(200,260),(60,260),(80,20)],'#d8c8a0'); k.bit(); k.cizgi(D_,15,kapali=True); a=.5+.5*math.sin(t*9); [k.cizgi([(-128,y),(0,y+16),(128,y)],17,.3,.3,c='#c9281e') for y in(-120,-84,-48)][:0]; [k.cizgi([(-124+4*i,-120+38*i),(0,-104+38*i),(126-4*i,-120+38*i)],15*S(.5+.2*i,.8+.2*i,t)+.1,.3,.3,c='#c9281e') for i in range(3)]; k.cizgi([(-190,-70),(-150,-190),(-60,-240)],20,.1,.1,c='#ffffff'); k.bit(); c.restore(); efekt(k,'İŞTE!',800,290,150,'#ffe03a',t-.75,8)
def s7(k,t,L):
    t1=bs('ağır')-bs('Yavru,'); kam(k,1.03+.05*t/L,640,1000); fon(k,'kar1',f_kar,1); u=S(t1,t1+.35,t); 
    if u<1: k.c.save(); k.c.translate(690,1400); k.c.rotate(-10*u); k.c.translate(-690,-1400+60*u); golge(k,690,1400,220); yavru(k,690,1400,1.35,'ayak',t,yuru=.6*(1-S(t1-.7,t1-.2,t)),titre=S(.6,t1,t),goz=.9-.4*S(.6,t1,t),uzgun=S(.5,t1,t),basy=40*S(.6,t1,t),salla=1-S(.5,1.,t),kulak=0,bak=(-.2,.6)); k.c.restore()
    else: golge(k,700,1410,300); yavru(k,700,1410,1.45,'yat',t,goz=.3 if not kirp(t,t1+.9) else 0,uzgun=1,bak=(0,.4)); [(lambda X,Y:(k.cizgi([(X-18,Y),(X+18,Y)],9,.6,.6,c='#ffe03a'),k.cizgi([(X,Y-18),(X,Y+18)],9,.6,.6,c='#ffe03a')))(510+130*math.cos(t*4+i*2.1),1120+34*math.sin(t*4+i*2.1)) for i in range(3)]
    kar(k,t,60,1.6); efekt(k,'PAT...',640,330,130,'#bfeaff',t-t1-.2,-6)
def s8(k,t,L):
    A_=[0,bs('bekçilik')-bs('Avlanamaz,'),bs('ayağa')-bs('Avlanamaz,')]; R(k,0,0,W,H,'#fffdf5'); Ys=[(40,440),(462,862),(884,1300)]; T=['AVLANAMAZ','BEKLEYEMEZ','KALKAMAZ']
    for i,((y0,y1),t0) in enumerate(zip(Ys,A_)):
        u=S(t0-.08,t0+.18,t); 
        if u<=0: continue
        dx=(1-u)*(1200 if i%2 else -1200); k.c.save(); k.c.translate(dx,0); Q=[(40,y0+10),(W-40,y0-8),(W-40,y1-8),(40,y1+8)]; k.kes(yol(Q)); tt=t-t0
        if i==0: R(k,0,y0-20,W,y1+20,'#9fd0ea'); R(k,0,y1-90,W,y1+30,'#f4f9ff'); [cam(k,x,y1-80,.7) for x in(150,900)]; geyik(k,-150+900*tt,y1-40,.86,t); yavru(k,240,y1-20,.62,'yat',t,goz=.4,uzgun=1,yon=-1)
        elif i==1: R(k,0,y0-20,W,y1+20,'#1c2447'); yildiz(k,40,5,y1); R(k,0,y1-80,W,y1+30,'#5a6a9a'); [cam(k,x,y1-60,.9,0,'#0f1a2c') for x in(780,960)]; [(k.c.drawCircle(860+a,y1-170,13,k.boya('#ffe03a')),k.c.drawCircle(860+a,y1-170,5,k.boya(k.mur))) for a in(-24,24)] if int(t*5)%7 else None; yavru(k,330,y1-24,.80,'yat',t,goz=0,uzgun=1); k.yaz('Z z',520,y0+130+8*math.sin(t*4),80,'#bfeaff',12)
        else: R(k,0,y0-20,W,y1+20,'#b8562f'); k.nokta((0,y0,W,y1),24,lambda a,b:.25,'#8a3518'); R(k,0,y1-70,W,y1+30,'#8a5434'); z=abs(math.sin(tt*3.2))*(1-S(1.,1.3,tt)); yavru(k,640,y1-24,1.0,'yat',t,goz=.6,uzgun=1,kalk=z,titre=1)
        k.bit(); k.cizgi(Q+[Q[0]],15,.9,.9,ham=True); k.c.restore(); v=S(t0+.35,t0+.5,t); v>0 and [k.cizgi([(840,y0+90 if e>0 else y0+270),(840+170*v,(y0+90+180*v) if e>0 else (y0+270-180*v))],w_,.7,.5,c=c_,ham=True) for w_,c_ in((50,None),(30,'#d3291f')) for e in(1,-1)]
    R(k,0,1318,W,H,'#d9b98a'); k.cizgi([(0,1318),(W,1318)],14,.9,.9,ham=True); k.nokta((0,1320,W,H),24,lambda x,y:.35*max(0,(y-1400)/520),'#a87a45')
def s9(k,t,L):
    kam(k,1.05,640,950); fon(k,'kar1',f_kar,1); w=yuru(t,110,1.4); w2=yuru(t+.3,110,1.5); X=590+28*t; Y=1430; golge(k,X,Y,160); golge(k,X+270,Y-30,110); insan(k,'ana',X-250,Y-50,.84,dict(**{q:w2[q] for q in('aysol','aysag','kalca')},yaw=.5,egim=6,I=dict(kizgin=.3,goz=-.6,bakis=(.8,.1),kir=kirp(t,.7)),sol=(-110,300),sag=(120,280))); v=yuru(t+.15,100,1.8); insan(k,'oglan',X+290,Y-30,.96,dict(**{q:v[q] for q in('aysol','aysag','kalca')},yaw=.5,egim=8,I=dict(goz=-.4,bakis=(-.8,.2)),sol=(-110,280),sag=(110,280)))
    insan(k,'avci',X,Y,1.0,dict(**{q:w[q] for q in('aysol','aysag','kalca')},yaw=.45,egim=5,bas=6,I=dict(kizgin=.35,goz=-.55,bakis=(.7,.6),kir=kirp(t,1.)),sol=(-60,170),sag=(150,180),dirsek=(1,-1),kolon=(0,0))); zy=w['kalca'][1]; yavru(k,X+70,Y-560+zy,.92,'yat',t,yon=-1,battaniye=BT,goz=.5,uzgun=1,bak=(0,-.6),egik=6); 
    D=KADRO['avci']; [(uzuv(k,(X+a,Y-690+zy),(X+a*1.5+30,Y-560+zy),(X+b_,Y-536+zy),[76,74,66,62,54],*D['ten'][:2],kivrim=False),elcik(k,(X+b_,Y-536+zy),e_,'yumruk',D,s_,1.2)) for a,b_,e_,s_ in((-104,60,-90,1),)]; kar(k,t,80,3.)
def s10(k,t,L):
    b0=bs('Haftalarca'); t2=bs('ısıtmış,')-b0; t3=bs('su')-b0; kam(k,1.10,660,1080); fon(k,'mag',f_magara); ates(k,140,1330,.8+.25*S(t2-.2,t2+.2,t),t); q=math.sin(t*9); A1=t<t2-.1; A3=t>t3-.12
    p2=dict(sag=(120+34*q*A1,300),sol=(-120,300)) ; insan(k,'avci',400,1400,.84,dict(yaw=.45,bas=10,I=dict(goz=-.7,bakis=(.6,.9),gul=.2,kir=kirp(t,1.2,3.)),**EL_)); insan(k,'oglan',985,1375,.96,dict(yon=-1,yaw=.5,bas=12,I=dict(goz=-.5,kas=.3,bakis=(.6,.8),gul=.3*A3),**EL_)); insan(k,'ana',700,1405,.88,dict(yaw=-.25,bas=8,I=dict(goz=-.7,bakis=(-.3,.95),gul=.45,kir=kirp(t,.9,2.6)),sol=(-150,330) ,sag=(130,330)))
    yatak(k,680,1400,860); yavru(k,760,1366,1.08,'yat',t,battaniye=BT if t>t2-.05 else None,goz=.55 if not kirp(t,1.5,2.9) else 0,uzgun=.6,kalk=.35*A3,dil=(.5+.5*math.sin(t*14))*A3,bak=(0,.2)); TN=KADRO['ana']
    if A1: x=790+90*q; uzuv(k,(786,985),(905,1090),(x+20,1210),[70,68,60,56,48],*TN['ten'][:2],kivrim=False); Q=[(x-60,1196),(x+50,1190),(x+70,1240),(x+20,1262),(x-50,1256)]; k.dol(Q,'#e8d3a0'); k.cizgi(Q,11,kapali=True); elcik(k,(x+16,1186),10,'yumruk',TN,1,1.15); [k.cizgi([(x-90+i*30,1150-12*i),(x-80+i*30,1120-12*i)],9,.5,.1,c='#ffffff') for i in range(3)]
    elif A3: x,y=580,1330; [k.dol(P_,c_) or k.cizgi(P_,12,kapali=True) for P_,c_ in(([(x-110,y-20),(x+90,y-30),(x+70,y+40),(x,y+66),(x-80,y+44)],'#f0d6b8'),)] if 0 else None; P_=[(x-110,y-20),(x+90,y-30),(x+70,y+40),(x,y+66),(x-80,y+44)]; k.dol(P_,'#f0d6b8'); k.cizgi(P_,12,kapali=True); [k.cizgi([(x-6,y+60),(x-86+i*40,y-18)],7,.7,.4) for i in range(5)]; k.c.save(); k.c.translate(x-8,y-26); k.c.scale(1,.24); daire(k,0,0,100,'#6fc3e0',9); k.c.restore(); elcik(k,(x-120,y+30),-70,'yumruk',TN,1,1.2)
    for s_,a,t0,y in(('SİLDİLER',0,.9,300),('ISITTILAR',1,t2,300),('SU VERDİLER',2,t3,300)): n=[t2,t3,99][a]; t0-.05<t<n-.05 and etiket(k,620,y,s_,None,82,min(1.08,yay(t,t0-.05,2.6,8)),-3,['#bfeaff','#ffb347','#8fdcf5'][a])
def s11(k,t,L):
    t1=bs('sonra')-bs('Bir ara'); kam(k,1.03,640,950); fon(k,'kar',f_kar); u=S(t1-.1,t1+.4,t); h=abs(math.sin(t*6.2)); 
    insan(k,'oglan',930-40*u,1400-60*h*(1-u),1.02,dict(yon=-1,yaw=.45,bas=14*u,I=dict(gul=1,agiz=.55,goz=0,kas=.6) if u<.5 else dict(kas=.6,goz=-.2,gul=-.6,agiz=.12,bakis=(.7,.8)),sag=(180,-60+30*h) if u<.5 else (26,150),sol=(-180,-40+30*h) if u<.5 else (-22,160),dirsek=(-1,1) if u<.5 else (1,-1),elt=('acik','acik') if u<.5 else ('yumruk','yumruk'),ela=(180,180) if u<.5 else (None,None)))
    if u<.5: hy=130*abs(math.sin(t*6.2+1)); golge(k,520,1420,190*(1-hy/400)); yavru(k,520,1410-hy,1.25,'ayak',t,yuru=1,hiz=3,dil=1,goz=1,kulak=.5*h,yon=-1,bak=(.3,-.3)); [kalp(k,x,y-((t*150+i*110)%260),.8) for i,(x,y) in enumerate(((330,900),(720,860)))]; efekt(k,'HAV HAV!',420,330,140,'#ffe03a',t-.3,-7)
    else: golge(k,520,1420,270); yavru(k,520,1410,1.3,'yat',t,yon=-1,goz=.3,uzgun=1); efekt(k,'EYVAH...',560,330,130,'#bfeaff',t-t1-.2,-4)
    kar(k,t,40)
def s12(k,t,L):
    fon(k,'z12',lambda q:isin(q,640,760,'#1f3f6b','#2c5488',28,'#8fb8e8',1000)); k.c.save(); kam(k,1+.05*t/L)
    for i,(x,y,r) in enumerate(((290,470,200),(780,560,215),(500,1010,235))): cerceve(k,x,y,r,min(1.06,yay(t,.02+.32*i,2.6,8)),lambda:yavru_bas(k,0,30,1.45,[.6,.4,.15][i],0,0,[0,-8,-14][i],1,(0,.4)),['#8fb8e8','#6f8fc8','#54689a'][i]); efekt(k,f'{i+1}.',x-r*.82,y-r*.72,120,'#ffe03a',t-.12-.32*i,-8)
    k.c.restore()
def s13(k,t,L):
    kam(k,1.08-.05*t/L,650,1050); fon(k,'mag_s',f_magara,1); ates(k,150,1330,.7,t,.35); P=dict(kas=.4,goz=-.85,kir=True,gul=-.8); insan(k,'avci',420,1400,.86,dict(yaw=.3,bas=16,I=P,**EL_)); insan(k,'ana',660,1395,.84,dict(yaw=.25,bas=14,I=P,**EL_)); insan(k,'oglan',900,1375,.98,dict(yon=-1,yaw=.4,bas=20,I=P,**EL_)); yatak(k,660,1400,840); Q=[(520,1290),(620,1262),(760,1268),(850,1300),(820,1340),(560,1346)]; k.dol(Q,BT[0]); k.dol([(700,1264),(850,1300),(820,1340),(680,1344)],BT[1]); k.cizgi(Q,12,kapali=True); k.c.drawRect(skia.Rect(-100,-100,W+100,H+100),k.boya('#1c2f5a',.28)); kar(k,t*.5,26)
def s14(k,t,L):
    kam(k,1+.05*t/L,600,800); fon(k,'gok',lambda q:(R(q,0,0,W,H,'#101c3f'),q.nokta((0,0,W,1400),26,lambda x,y:max(0,.4*(1-math.hypot(x-600,y-700)/800)),'#2c4a92',.9),yildiz(q,130,8,1300),q.dol([(-20,1330),(250,1260),(560,1320),(860,1250),(1100,1310),(1100,1960),(-20,1960)],'#c3d4ea'),q.cizgi([(-20,1330),(250,1260),(560,1320),(860,1250),(1100,1310)],13,.6,.6),[cam(q,x,y,s,1,'#1f3f50') for x,y,s in((960,1300,1.2),(1040,1330,.9),(620,1320,.7))]))
    F_=[[(300,520),(300,640),(230,720),(300,640),(370,720),(300,640),(300,820),(240,980),(300,820),(360,980)],[(560,480),(560,620),(490,700),(560,620),(640,690),(560,620),(560,820),(500,990),(560,820),(620,990)],[(720,800),(790,740),(840,790),(780,830),(720,800)],[(840,790),(980,800),(1010,730)],[(860,800),(850,900)],[(970,800),(985,900)]]
    n=0
    for i,P_ in enumerate(F_):
        t0=[.1,.35,.7,.8,.9,1.0][i]; u=S(t0,t0+.7,t); m=u*(len(P_)-1)
        for j in range(len(P_)-1):
            v=min(1,max(0,m-j)); a,b=P_[j],P_[j+1]; v>0 and k.cizgi([a,(a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v)],9,.9,.9,c='#8fb8ff',ham=True)
        [ (lambda r_:(k.dol([(x,y-r_),(x+r_*.25,y-r_*.25),(x+r_,y),(x+r_*.25,y+r_*.25),(x,y+r_),(x-r_*.25,y+r_*.25),(x-r_,y),(x-r_*.25,y-r_*.25)],'#fff6c8',ham=True)))(22+5*math.sin(t*6+x)) for j,(x,y) in enumerate(P_) if m>=j-.05 and u>0]
    p=k.boya('#8fb8ff'); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(8); [k.c.drawCircle(x,y,52,p) for x,y,t0 in((300,470,.1),(560,430,.35)) if t>t0]
def s15(k,t,L):
    kam(k,1.0+.06*t/L,680,950); fon(k,'ev',f_ev); insan(k,'bugun',780,1440,1.28,dict(yaw=-.35,bas=-10,egim=-4,I=dict(gul=1,mutlu=t>.7,agiz=.25,goz=-.3,bakis=(-.8,.3)),sol=(-170,230),sag=(120,260),dirsek=(1,-1))); yavru(k,540,1290,1.25,'otur',t,dil=1,goz=1 if not kirp(t,.8) else 0,kulak=.2,egik=9,bak=(.5,-.3)); D=KADRO['bugun']; uzuv(k,(700,960),(600,1130),(430,1110),[84,80,70,66,58],'#d99a2b','#a06a18',kivrim=False); elcik(k,(430,1110),80,'acik',D,1,1.2); [kalp(k,x+14*math.sin(t*4+i),y-((t*140+i*80)%280),1.) for i,(x,y) in enumerate(((330,800),(600,700),(1000,820)))]
def pati(k,x,y,s,a,c_='#8fa8cc'): c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); k.dol([(-26,20),(-20,-6),(0,-16),(20,-6),(26,20),(0,28)],c_); [c.drawOval(skia.Rect(u-9,v-13,u+9,v+13),k.boya(c_)) for u,v in((-30,-16),(-11,-36),(11,-36),(30,-16))]; c.restore()
def taban(k,x,y,s,a,ay,c_='#8fa8cc'): c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s*ay,s); k.dol([(-24,-50),(8,-66),(30,-40),(20,10),(22,56),(0,74),(-20,56),(-14,6)],c_); c.restore()
def s16(k,t,L):
    kam(k,1.02+.03*t/L); fon(k,'zz',lambda q:(R(q,0,0,W,H,'#f4f9ff'),q.nokta((0,0,W,H),26,lambda x,y:.30*max(0,1-math.hypot(x-600,y-700)/900),'#c3d8f0'),[q.cizgi([(x,y),(x+110,y-18),(x+220,y)],10,.1,.1,c='#b8cce6') for x,y in((60,260),(700,180),(820,700),(120,900),(760,1300),(560,1760))])); n=0
    for i in range(9):
        t0=.05+.13*i; y=1420-150*i; x=560+60*math.sin(i*.6); u=S(t0,t0+.08,t); u>0 and (taban(k,x+(46 if i%2 else -46),y,.95*u+.01,6,1 if i%2 else -1),pati(k,x+230+(24 if i%2 else -24),y-30,.95*u+.01,4),pati(k,x+230+(30 if i%2 else -18),y-104,.85*u+.01,4))
    [taban(k,-30+300+(34 if i%2 else -34),1330-170*i,.7*S(.2+.13*i,.28+.13*i,t)+.01,8,1 if i%2 else -1) for i in range(7) if t>.2+.13*i]
    u=yay(t,1.05,1.6,6); u>.02 and yavru(k,905,W*0+1330+520*(1-u),1.15,'otur',t,dil=1,goz=1 if not kirp(t,1.9) else 0,egik=7*math.sin(t*4),kulak=.3)
_n=[('On',s1),("Almanya'da",s2),('Bir',s3),('Köpek daha',s4),('Peki',s5),('Cevap',s6),('Yavru,',s7),('Avlanamaz,',s8),('Ama onu',s9),('Haftalarca',s10),('Bir ara',s11),('İki',s12),('Yavru kurtulamamış.',s13),('Onlar',s14),('Bence',s15),('Biz',s16)]
SB=[(f,max(0,(bs(w,1) if w=='Bir' and 0 else [q[1] for q in A.KW if q[0]=='Bir'][0] if w=='Bir' else bs(w))-.06)) for w,f in _n]; SB[0]=(s1,0)
if __name__=='__main__': calis(SB)
