"""Don't Let the Fire Go Out, 1. bolum (yatay, Ingilizce). YON=yatay python3 film_ates1.py dene 0.5 1"""
from motor import *
ayar('ates1',['STICK','FIRE','NOBODY','RAIN','WHO','TIRED','RAIN','KEEP','LIGHTNING','ASLEEP','COLD','EYES','NIGHT','TOMORROW','SNORES','ROCKS','KENYA','MILLION','CUTS','CHIP','TURN','HAND','AXE','SAME','UPDATE'],dil='en')
def f_firtina(k,ax=1800,ay=440,sicak=1.):
    "firtinali gece ovasi; ates (ax,ay) cevresinde sicak halka"
    R(k,0,0,W,H,'#1d2f5c'); k.nokta((0,190,W,1240),26,lambda x,y:max(0,.44*(1-(y-190)/900)),'#101c40',.95)
    if sicak:
        for q,c_ in((760,'#2f3466'),(560,'#4f3c68'),(390,'#8f4c56'),(250,'#e0843c')): n=30; k.dol([(ax+(q if i%2 else q*.955)*math.cos(math.pi*i/n),ay+(q if i%2 else q*.955)*math.sin(math.pi*i/n)) for i in range(2*n)],c_,ham=True)
        k.nokta((ax-950,190,ax+950,ay+950),24,lambda x,y:(lambda d:max(0,.40*(1-abs(d-560)/420)))(math.hypot(x-ax,y-ay)),'#2a2450',.75)
    # bulutlar
    def bulut(x,y,w,h,c1,c2,sd):
        r=np.random.default_rng(sd); n=int(w/95); N=[(x-w/2+w*i/(n-1),y-h*.14-min(h*.55,95)*math.sin(math.pi*i/(n-1))*r.uniform(.7,1.1),max(44,h*.24)+(24+h*.14)*math.sin(math.pi*i/(n-1))*r.uniform(.8,1.2)) for i in range(n)]; T=skia.Path(); [T.addCircle(a,b,q) for a,b,q in N]; T.addRoundRect(skia.Rect(x-w/2,y-h*.30,x+w/2,y+max(30,h*.10)),20,20); p=k.boya(k.mur); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(24); k.c.drawPath(skia.Simplify(T),p); k.dol(T,c1)
        k.kes(T); k.dol([(x-w,y-h*.10),(x-w*.3,y-h*.34),(x,y-h*.12),(x+w*.3,y-h*.36),(x+w,y-h*.14),(x+w,y+h),(x-w,y+h)],c2); k.nokta((x-w/2-h,y-h,x+w/2+h,y+h*.3),20,lambda X,Y:.36*max(0,min(1,(Y-y+h*.55)/(h*.6))),'#0d1736',.8); [k.cizgi([(a-q*.6,b-q*.25),(a-q*.1,b-q*.72),(a+q*.45,b-q*.55)],11,.1,.1,c='#7f95cc') for a,b,q in N[1:-1:2]]; k.bit()
    bulut(560,430,1150,250,'#46588c','#2c3d6b',1); bulut(2330,520,760,230,'#3a4d80','#26365f',2); bulut(2150,330,720,170,'#46588c','#2c3d6b',4); bulut(1290,300,520,120,'#3a4d80','#26365f',5)
    # uzak daglar
    for P,c1,c2 in(([(-60,1010),(160,820),(330,900),(560,740),(760,900),(960,830),(1180,960),(1420,900),(1650,980),(1900,820),(2120,900),(2330,760),(2520,880),(W+80,800)],'#2c3f70','#1d2c54'),([(-60,1120),(300,1010),(620,1090),(1000,1030),(1420,1100),(1840,1020),(2240,1090),(W+80,1010)],'#22325c','#16224a')):
        Q=P+[(W+80,1300),(-60,1300)]; k.dol(Q,c1,ham=True); [k.dol([P[i],((P[i][0]+P[i+1][0])/2+20,(P[i][1]+P[i+1][1])/2+110),P[i+1]],c2,ham=True) for i in range(1,len(P)-1) if P[i][1]<P[i+1][1]]; k.cizgi(P,12,.7,.7,ham=True)
    # uzakta yagmur perdesi, ruzgarda egilen agaclar, post cadir
    r=np.random.default_rng(12)
    for x0,x1 in((60,720),(2080,2620)): [k.cizgi([(x,y),(x-34,y+110)],6,.2,.2,c='#7f95cc') for x,y in zip(r.uniform(x0,x1,46),r.uniform(580,960,46))]
    def agac(x,y,s,d):
        k.c.save(); k.c.translate(x,y); k.c.scale(s*d,s); D_=[[(0,10),(16,-150),(60,-300),(150,-420)],[(20,-170),(-40,-260),(-50,-340)],[(50,-280),(130,-320),(230,-330)],[(86,-340),(90,-430),(140,-520)],[(110,-370),(210,-410),(290,-400)],[(-30,-250),(-90,-290)]]
        [k.cizgi(p,w,1,.2,.1) for p,w in zip(D_,(66,34,30,28,26,18))]; [k.cizgi(p,w,1,.1,.1,c='#4a3350') for p,w in zip(D_,(44,16,14,12,10,6))]; k.cizgi([(8,-10),(26,-160),(66,-290)],10,.3,.1,c='#a8606a'); k.c.restore()
    agac(150,1225,1.15,1); agac(2560,1235,1.05,-1); agac(1395,1212,.62,1)
    C=[(250,1236,1),(262,1090),(330,960),(420,880),(560,836),(720,860),(800,950),(812,1070),(850,1236,1)]; k.dol(C,'#6a5a80'); k.kes(C); k.dol([(480,820),(900,820),(900,1260),(690,1260),(640,1020)],'#b8705a'); k.dol([(250,1260),(250,960),(330,960),(300,1110),(340,1260)],'#4a3f66'); k.dol([(380,1250),(400,1110),(500,1030),(620,1050),(690,1150),(700,1250)],'#1c1428'); k.nokta((250,820,860,1240),20,lambda X,Y:.34*max(0,1-abs(X-430)/260),'#33294e',.8); k.bit(); k.cizgi(C,17,.8,.8); k.cizgi([(380,1236),(400,1110),(500,1030),(620,1050),(690,1150),(700,1236)],13,.6,.6); [k.cizgi(p,9,.7,.1) for p in([(420,884),(450,950),(430,1010)],[(700,862),(690,930),(730,980)],[(290,1040),(330,1070)],[(760,1060),(790,1120)])]
    # zemin
    R(k,0,1200,W,H,'#3b4468'); G=[(ax-1150,1400),(ax-620,1262),(ax,1222),(ax+620,1262),(ax+1150,1400),(ax+700,1580),(ax,1640),(ax-700,1580)]
    if sicak: k.dol(G,'#8a5a4e'); k.dol([(ax+(x-ax)*.66,1420+(y-1420)*.66) for x,y in G],'#d98a4a'); k.nokta((ax-1150,1210,ax+1150,1660),24,lambda x,y:(lambda d:max(0,min(.44,(d-.30)*.75)))(math.hypot((x-ax)/1150,(y-1420)/215)),'#3b4468',.95)
    k.nokta((0,1480,W,H),24,lambda x,y:.42*max(0,(y-1500)/400),'#1a2246',.95); k.cizgi(egri([(0,1204),(500,1192),(1100,1210),(1800,1194),(W,1206)]),13,.8,.8,ham=True)
    r=np.random.default_rng(8)
    for i in range(30): # su birikintisi ve taslar
        x,y=r.uniform(0,W),r.uniform(1235,1660); s=.5+(y-1230)/360; w=r.uniform(26,64)*s; yk=math.hypot((x-ax)/1100,(y-1420)/260)<.8 and sicak
        if abs(x-1403)<330 and y>1470: continue
        P=[(x-w,y),(x-w*.8,y-w*.5),(x-w*.1,y-w*.72),(x+w*.75,y-w*.42),(x+w,y),(x,y+w*.12)]; k.dol(P,'#c98a62' if yk else '#6b7499',ham=True); k.dol([(x+w*.1,y-w*.68),(x+w*.75,y-w*.42),(x+w,y),(x,y+w*.12),(x+w*.2,y-w*.3)] if x>=ax or not yk else [(x-w,y),(x-w*.8,y-w*.5),(x-w*.1,y-w*.72),(x-w*.25,y-w*.2),(x-w*.1,y+w*.1)],'#7a4a42' if yk else '#434c74',ham=True); k.cizgi(P+[P[0]],9,.8,.8,ham=True)
    for x,y,w in((420,1330,190),(2330,1370,230),(2020,1600,260),(760,1610,240)): P=[(x-w,y),(x-w*.5,y-w*.12),(x+w*.3,y-w*.14),(x+w,y-w*.02),(x+w*.5,y+w*.12),(x-w*.4,y+w*.11)]; k.dol(P,'#7f9fd0'); k.cizgi(P,9,kapali=True); k.cizgi([(x-w*.5,y-w*.01),(x-w*.1,y-w*.03)],7,.1,.1,c='#e6f0ff'); k.cizgi([(x+w*.1,y+w*.04),(x+w*.5,y+w*.02)],7,.1,.1,c='#ffb04a')
def alev(k,x,y,s,t,ruz=0.):
    c=k.c; q=math.sin; c.save(); c.translate(x,y); c.scale(s,s); e=lambda P:[(px-ruz*((-py)/200)**1.4*44 if py<0 else px,py) for px,py in P]
    A=e([(-58,6),(-78,-50),(-52,-100+8*q(t*13)),(-44,-66),(-14,-196+20*q(t*11)),(16,-122),(38,-140+12*q(t*15+1)),(72,-56),(56,8),(0,26)]); k.dol(A,'#e0401d'); k.cizgi(A,15,kapali=True); k.dol(e([(-38,4),(-46,-46),(-18,-104+12*q(t*14)),(10,-122+12*q(t*12+2)),(38,-52),(38,6),(0,18)]),'#ff9a2e'); k.dol(e([(-20,4),(-22,-32),(0,-74+9*q(t*17)),(22,-28),(20,6)]),'#fff0a0')
    for i in range(6): p=(t*.9+i/6)%1; kx,ky=-ruz*p*170+30*q(i*2+t*3),-130-230*p; c.drawCircle(kx,ky,11*(1-p)+3,k.boya(k.mur)); c.drawCircle(kx,ky,8*(1-p)+1.5,k.boya('#ffd54a'))
    c.restore()
def mesale(t,ruz=0.,uz=150,al=1.):
    def f(k,u):
        x,y=map(float,u[0]); k.cizgi([(x-16,y+130),(x+4,y-40),(x+18,y-uz)],44,.9,.9,ham=True); k.cizgi([(x-16,y+126),(x+4,y-40),(x+18,y-uz+6)],27,.9,.9,ham=True,c='#8a5630'); k.cizgi([(x-8,y+110),(x+8,y-30)],6,.2,.2,c='#c98a58'); Q=[(x-12,y-uz+30),(x-16,y-uz-26),(x+44,y-uz-26),(x+42,y-uz+30)]; k.dol(Q,'#2a1a18'); k.cizgi(Q,9,kapali=True); alev(k,x+16,y-uz-22,al,t,ruz)
    return f
def s1(k,t,L): # tek dal yaniyor: herkes ona bakiyor
    q=math.sin; kam(k,1.04-.04*t/L,1500,945); fon(k,'firtina',f_firtina); nf=.006*q(t*3)
    P=[('siyahsac',850,1360,.88,dict(yaw=.5,bas=-6+1.5*q(t*1.7),I=dict(goz=-.1,kas=.35,bakis=(.8,-.7),kir=kirp(t,1.5)),sol=(60,150),sag=(-50,170),dirsek=(1,-1))),
       ('atesdede',1160,1372,.90,dict(yaw=.45,egim=5,bas=-9+q(t*1.4),I=dict(goz=-.4,kas=.3,bakis=(.8,-.7),agiz=.10,kir=kirp(t,2.2)),sol=(-132,384),sag=(92,215),dirsek=(1,-1))),
       ('yagmur',2110,1368,.90,dict(yaw=-.45,bas=6-1.5*q(t*1.6),I=dict(goz=0,kas=.6,agiz=.18,bakis=(-.8,-.7),kir=kirp(t,.9)),sol=(-200,170),sag=(136,384),dirsek=(1,-1),elt=('acik','yumruk'),ela=(125,None))),
       ('cirak',2390,1378,1.0,dict(yaw=-.5,bas=8+2*q(t*2),I=dict(goz=.25,kas=.7,agiz=.30,bakis=(-.8,-.8),gul=.3,kir=kirp(t,1.8)),sol=(-120,190),sag=(-40,210),dirsek=(1,-1)))]
    for ad,x,y,s,p in P: golge(k,x,y,150*s,.5); insan(k,ad,x,y,s,p)
    golge(k,1580,1395,170,.5); insan(k,'tasiyan',1580,1395,.98,dict(yaw=.35,bas=-3+q(t*1.9),I=dict(kizgin=.25,goz=-.15,kas=.2,agiz=.12,bakis=(.8,-.6),kir=kirp(t,1.2)),sol=(-150,384),sag=(268,40+5*q(t*2.3)),dirsek=(1,1),ela=(None,180),aysol=(-84,0),aysag=(84,0)),{1:mesale(t,.35+.15*q(t*4))})

q=math.sin
def yildiz(k,n,sd,y1,a=1.):
    r=np.random.default_rng(sd); [k.c.drawCircle(r.uniform(0,W),r.uniform(0,y1),r.uniform(2,6),k.boya('#fff6d8',a)) for _ in range(n)]
def cam(k,x,y,s,kar=1,c_='#2f6b5c'):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); R(k,-14,-30,14,10,'#5a3520'); 
    for i in range(3): Y=-20-90*i; w=110-26*i; Q=[(-w,Y),(0,Y-150),(w,Y),(w*.5,Y-10),(0,Y+6),(-w*.5,Y-10)]; k.dol(Q,c_,ham=True); kar and k.dol([(-w*.45,Y-88),(0,Y-150),(w*.45,Y-88),(w*.2,Y-72),(0,Y-92),(-w*.2,Y-70)],'#ffffff',ham=True); k.cizgi(Q+[Q[0]],11,.8,.8,ham=True)
    c.restore()
D_=lambda ad:KADRO[ad]
def otur(b=1.,**p): return dict(dict(kalca=(-60*b,330*b),aysol=(150*b,0),aysag=(205*b,-4),diz=(-1,-1),etekb=-96,sol=(60,205),sag=(125,235),dirsek=(1,-1)),**p)
def yat(k,ad,x,y,s,yon=1,**p):
    "yerde yatan kisi, bas solda (yon=1)"
    c=k.c; c.save(); c.translate(x,y); c.scale(yon,1); golge(k,0,86*s,470*s,.35); c.rotate(-86); insan(k,ad,0,480*s,s,dict(dict(yaw=.55,aysol=(-30,0),aysag=(60,-16),sol=(-60,250),sag=(66,268),dirsek=(1,-1),I=dict(kir=True)),**p)); c.restore()
def yagmur_(k,t,n=90,sd=5,g=1.,hz=1700,x0=0,x1=None):
    r=np.random.default_rng(sd); x1=x1 or W+400
    for x,y,z in zip(r.uniform(x0,x1,n),r.uniform(0,1600,n),r.uniform(.6,1.25,n)): Y=170+(y+hz*z*t)%1600; X=x-(Y-170)*.30; k.cizgi([(X,Y),(X-30*z,Y+100*z)],9*z*g,.2,.6,c='#cfe0ff')
def zz(k,x,y,t,b=70,yon=1): [k.yaz('Z',x+yon*(56*i+10*q(t*3+i)),y-78*i-26*((t*.8+i*.3)%1),b*(.7+.3*i),'#ffffff',14,ac=-10+10*i) for i in range(3)]
def tas(k,x,y,w,c1='#8f8a9a',c2='#5c566c',ac=0,sd=0):
    r=np.random.default_rng(sd); c=k.c; c.save(); c.translate(x,y); c.rotate(ac); n=9; P=[(w*(1+r.uniform(-.14,.10))*math.cos(2*math.pi*i/n),w*.80*(1+r.uniform(-.14,.10))*math.sin(2*math.pi*i/n)) for i in range(n)]; k.dol(P,c1,ham=True); k.kes(yol(P)); k.dol([(w*.15,-w),(w*1.2,-w),(w*1.2,w),(-w*.5,w),(w*.1,w*.2)],c2,ham=True); k.dol([(-w*.7,-w*.35),(-w*.2,-w*.72),(w*.05,-w*.3),(-w*.35,-w*.05)],'#ffffff',.28,ham=True); k.bit(); k.cizgi(P+[P[0]],max(9,w*.11),.9,.9,ham=True); c.restore()
BA=[(0,-150),(40,-100),(70,-24),(80,46),(56,108),(0,128),(-56,108),(-80,46),(-70,-24),(-40,-100)]; BK=[(20,-112),(74,-104),(112,-40),(104,50),(70,104),(0,112),(-78,100),(-112,34),(-104,-54),(-50,-116)]
def balta(k,x,y,s,ac=0,u=1.,c1='#b9b2c6',c2='#7d7592'):
    "u=0 kaba tas, u=1 el baltasi"
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); P=[(a[0]*(1-u)+b[0]*u,a[1]*(1-u)+b[1]*u) for a,b in zip(BK,BA)]; k.dol(P,c1,ham=True); M_=[(p[0]*.42+6,p[1]*.46+4) for p in P]; u<.45 and (k.dol([P[1],P[2],P[3],P[4],P[5],(10,40),(30,-30)],c2,ham=True),k.dol([P[8],P[9],P[0],(0,-60),(-60,-20)],'#d9d3e4',ham=True),k.cizgi([(30,-30),(10,40),(0,104)],6,.6,.2))
    [k.dol([P[i],P[(i+1)%10],M_[(i+1)%10],M_[i]],(c2 if i in(1,2,3,4) else '#d9d3e4' if i in(7,8,9) else '#9a92ae'),ham=True) for i in range(10) if u>.12*i-.1]
    [k.cizgi([P[i],M_[i]],6,.7,.2) for i in range(10) if u>.12*i-.1]; k.cizgi(M_+[M_[0]],5,.6,.6,ham=True) if u>.5 else None; k.cizgi(P+[P[0]],14,.9,.9,ham=True); c.restore()
def bel(k,x,y,ac,kol,s,ad,tip='yumruk',ayna=1,w=96):
    "yakin plan buyuk el; kol: kolun geldigi nokta"
    kk=k.kal; k.kal=.62; T=D_(ad)['ten']; a=np.float64(kol); b=np.float64((x,y)); uzuv(k,a,(a+b)/2+(0,14),b,[w*s*1.25,w*s*1.2,w*s*1.0,w*s*.86,w*s*.62],T[0],T[1],mur=26,kivrim=False); k.kal=.55; elcik(k,(x,y),ac,tip,D_(ad),ayna,s); k.kal=kk
def dal(k,x0,y0,x1,y1,w=30): k.cizgi([(x0,y0),((x0+x1)/2,(y0+y1)/2-10),(x1,y1)],w+16,.9,.8); k.cizgi([(x0,y0),((x0+x1)/2,(y0+y1)/2-10),(x1,y1)],w,.9,.8,c='#8a5630'); k.cizgi([(x0*.8+x1*.2,y0*.8+y1*.2-6),(x0*.3+x1*.7,y0*.3+y1*.7-10)],6,.2,.2,c='#d09a68')
def ocak(k,x,y,s,t,g=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); [dal(k,a,20,b,-16) for a,b in((-130,100),(130,-100),(-40,70))]
    g>.05 and (c.save(),c.scale(1.35,1.35*g),alev(k,0,0,1.,t),c.restore())
    if g<=.05: [k.c.drawCircle(a,8,7,k.boya('#ff7a3a')) for a in(-50,10,60)]
    [tas(k,a,34+6*(i%2),38,sd=i) for i,a in enumerate((-160,-100,-36,34,100,162))]; c.restore()
def duman(k,x,y,t,s=1.,n=5):
    for i in range(n): p=(t*.35+i/n)%1; X,Y=x+40*s*q(p*5+i),y-430*s*p; w=(24+56*p)*s; k.c.drawCircle(X,Y,w+7,k.boya(k.mur,.75*(1-p))); k.c.drawCircle(X,Y,w,k.boya('#aeb6cc',.95*(1-p)))
def f_mag(k,sicak=1,ax=1500,ay=1250,ay_=0):
    "genis magara ici; solda agiz ve gece"
    A,B_,C_=('#a45a3c','#74382a','#4a2220') if sicak else ('#48557e','#323d63','#1f2747'); R(k,0,0,W,H,A)
    if sicak:
        for w_,c_ in((1150,'#b8683f'),(820,'#cd8046'),(520,'#e39c54')): n=34; k.dol([(ax+w_*(1 if i%2 else .96)*math.cos(math.pi*i/n),ay-120+w_*.72*(1 if i%2 else .96)*math.sin(math.pi*i/n)) for i in range(2*n)],c_,ham=True)
    k.nokta((0,190,W,1280),25,lambda x,y:max(0,min(.46,(math.hypot(x-ax,(y-ay)*1.25)-700)/1500)),C_,.95)
    AG=[(300,1250),(270,900),(350,610),(520,480),(720,470),(880,590),(950,860),(930,1250)]; k.dol(AG,'#14224a'); k.kes(AG); yildiz(k,70,3,1000); k.c.drawCircle(760-ay_,640,58,k.boya('#fff6d8')); k.c.drawCircle(784-ay_,626,50,k.boya('#14224a')); H_=[(200,1080),(420,960),(620,1040),(800,940),(1000,1060),(1000,1300),(200,1300)]; k.dol(H_,'#24356b'); k.cizgi(H_[:5],10,.5,.5); k.bit(); k.cizgi(AG,20,.8,.8)
    T_=[(0,0),(0,330),(170,290),(330,400),(520,340),(760,380),(980,290),(1250,350),(1500,270),(1800,360),(2080,280),(2330,370),(2520,300),(W,390),(W,0)]; k.dol(T_,B_); k.cizgi(T_[1:-1],16,.6,.6); [(k.dol([(x-w,300),(x,h_),(x+w,300)],B_,ham=True),k.cizgi([(x-w,330),(x,h_),(x+w,330)],12,.6,.6,ham=True)) for x,w,h_ in((1120,50,520),(1960,60,560),(2230,38,480),(170,46,520))]
    for P in([(W+20,360),(2480,520),(2420,800),(2500,1040),(2440,1260),(W+20,1260)],): k.dol(P,B_); k.cizgi(P[:-1],16,.6,.6)
    [k.cizgi(p,9,.6,.1) for p in([(1300,520),(1340,600),(1320,680)],[(1840,640),(1900,700),(1890,790)],[(1080,760),(1050,860)],[(2260,700),(2300,820)])]
    R(k,0,1240,W,H,'#8f5238' if sicak else '#38446c'); G=[(ax-1000,1400),(ax-500,1290),(ax,1262),(ax+500,1290),(ax+1000,1400),(ax,1600)]; sicak and (k.dol(G,'#c97a44'),k.dol([(ax+(x-ax)*.6,1410+(y-1410)*.6) for x,y in G],'#e8a35a')); k.cizgi(egri([(0,1246),(600,1230),(1300,1252),(2000,1232),(W,1246)]),14,.8,.8,ham=True); k.nokta((0,1300,W,H),24,lambda x,y:min(.44,max(0,(math.hypot((x-ax)/1300,(y-1400)/300)-.55)*.6)),C_,.95); r=np.random.default_rng(4)
    for i in range(16): x,y=r.uniform(0,W),r.uniform(1270,1300) if i%2 else r.uniform(1590,1680); tas(k,x,y,r.uniform(16,38),B_ if sicak else '#5a678f',C_,sd=i)
def isikli(k,x,y,t): pass
def f_ova(k): # yukaridan, ucsuz bucaksiz karanlik ova
    R(k,0,0,W,H,'#1f2f58'); r=np.random.default_rng(3)
    for P,c_ in(([(0,300),(700,420),(1300,330),(2000,460),(W,360),(W,0),(0,0)],'#16224a'),([(0,1250),(500,1130),(1200,1300),(1900,1180),(W,1330),(W,H),(0,H)],'#273a6b'),([(1500,560),(2100,640),(2500,800),(2300,980),(1800,920),(1450,760)],'#273a6b'),([(100,560),(600,600),(760,780),(500,900),(120,820)],'#182650')): k.dol(P,c_)
    N=[(-60,1000),(420,960),(800,1060),(1160,980),(1560,1100),(2050,1040),(W+60,1160)]; k.cizgi(N,120,.7,.9); k.cizgi(N,94,.7,.9,c='#4f77b8'); k.cizgi([(x,y-14) for x,y in N],16,.2,.2,c='#a9c8f0')
    k.nokta((0,190,W,1700),26,lambda x,y:max(0,min(.46,(math.hypot(x-1403,y-780)-260)/1500)),'#0d1736',.95)
    for i in range(120):
        x,y=r.uniform(0,W),r.uniform(260,1680)
        if math.hypot(x-1403,(y-780)*1.3)<330 or abs(y-1040)<130: continue
        s=.35+(y/1700)*.65; k.dol([(x-34*s,y),(x,y-86*s),(x+34*s,y)],'#2f4f63' if i%3 else '#24405a',ham=True); k.dol([(x,y-86*s),(x+34*s,y),(x+4*s,y)],'#1a2f48',ham=True); k.cizgi([(x-34*s,y),(x,y-86*s),(x+34*s,y),(x-34*s,y)],7,.8,.8,ham=True)
def s2(k,t,L):
    z=2.7-1.62*S(0,1,t/L*.95); kam(k,z,1403,800); fon(k,'ova',f_ova)
    for w_,c_ in((250,'#4f3c68'),(170,'#a0545a'),(96,'#f0a04a')): n=26; k.dol([(1403+w_*(1 if i%2 else .93)*math.cos(math.pi*i/n),800+w_*.62*(1 if i%2 else .93)*math.sin(math.pi*i/n)) for i in range(2*n)],c_,ham=True)
    for i,(ad,x) in enumerate((('siyahsac',1290),('atesdede',1340),('tasiyan',1392),('yagmur',1446),('cirak',1494))): w=yuru(t+i*.2,90,1.6); golge(k,x,848,20); insan(k,ad,x,846+4*(i%2),.135,dict(**{a:w[a] for a in('aysol','aysag','kalca')},yaw=.5,sol=(-120,330),sag=(230,20) if i==2 else (120,320),dirsek=(1,1 if i==2 else -1)),{1:mesale(t,.6)} if i==2 else None)
def s3(k,t,L): # kimse yenisini yakamiyor
    kam(k,1.10+.05*t/L,1500,1000); fon(k,'mag0',f_mag,0); h=q(t*17)
    golge(k,1000,1372,150); insan(k,'atesdede',1000,1370,.88,dict(yaw=.4,bas=6*q(t*3),I=dict(kas=.8,gul=-.5,agiz=.1,bakis=(.8,.3)),sol=(-225,205+10*q(t*4)),sag=(225,205+10*q(t*4)),dirsek=(-1,1),elt=('acik','acik'),ela=(110,-110)))
    golge(k,1620,1400,210); insan(k,'cirak',1600,1390,1.12,otur(.74,yaw=.35,egim=12,bas=10,I=dict(kizgin=.7,goz=-.4,agiz=.25,gul=-.4,bakis=(.5,.9),ter=t),sol=(96+26*h,250),sag=(140-26*h,262)),{1:lambda k,u:(dal(k,float(u[0][0])-110,float(u[0][1])+34,float(u[0][0])+120,float(u[0][1])-24,20),dal(k,float(u[0][0])-30,float(u[0][1])-80,float(u[0][0])+20,float(u[0][1])+120,18))})
    golge(k,2150,1372,150); insan(k,'siyahsac',2150,1370,.88,dict(yon=-1,yaw=.45,bas=10,I=dict(kas=.4,gul=-.6,bakis=(.6,.8),kir=kirp(t,1.)),sol=(60,150),sag=(-50,170),dirsek=(1,-1))); t>1.2 and efekt(k,'NOPE',1660,560,150,'#ff5c48',t-1.2,-7)
def f_gok(k):
    R(k,0,0,W,H,'#223668'); k.nokta((0,190,W,1500),26,lambda x,y:max(0,.44*(1-(y-190)/900)),'#101c40',.95); R(k,0,1240,W,H,'#2c3f70')
def bulutlar(k,dx):
    for x,y,w,h_,sd in((500,520,1000,300,1),(1500,430,1200,280,2),(2450,560,900,300,3)): # iri kabarik bulut
        r=np.random.default_rng(sd); n=11; N=[(x+dx-w/2+w*i/(n-1),y-90*math.sin(math.pi*i/(n-1))*r.uniform(.7,1.1),76+60*math.sin(math.pi*i/(n-1))*r.uniform(.8,1.2)) for i in range(n)]
        [k.c.drawCircle(a,b,q_+12,k.boya(k.mur)) for a,b,q_ in N]; R(k,x+dx-w/2,y-20,x+dx+w/2,y+82,k.mur); [k.c.drawCircle(a,b,q_,k.boya('#53659c')) for a,b,q_ in N]; R(k,x+dx-w/2,y-20,x+dx+w/2,y+70,'#34467a'); [k.c.drawCircle(a,b+34,q_*.72,k.boya('#34467a')) for a,b,q_ in N]; [k.cizgi([(a-q_*.6,b-q_*.25),(a-q_*.1,b-q_*.72),(a+q_*.45,b-q_*.55)],12,.1,.1,c='#8fa3d8') for a,b,q_ in N[1:-1:2]]
def s4(k,t,L): # yagmur geliyor: herkes yukari bakar
    fon(k,'gok',f_gok); bulutlar(k,-340+420*t/L); yagmur_(k,t,26+int(60*t/L),7,1.3,1500)
    for ad,x,yon,s in(('siyahsac',760,1,1.35),('cirak',2330,-1,1.65),('tasiyan',1230,1,1.5),('yagmur',1800,-1,1.4)): insan(k,ad,x,2330 if ad!='cirak' else 2260,s,dict(yon=yon,yaw=.3,bas=-15+2*q(t*3+x),I=dict(goz=.3,kas=.9,agiz=.35,bakis=(.3,-1)),sol=(-140,385),sag=(140,385) if ad!='tasiyan' else (268,10),dirsek=(1,1 if ad=='tasiyan' else -1)),{1:mesale(t,.7)} if ad=='tasiyan' else None)
def s5(k,t,L): # kime verirsin: bizim elimizde mesale, karsida uzanan eller
    kam(k,1.12,1600,900); fon(k,'firtina',f_firtina); yagmur_(k,t,40,9,1.)
    for ad,x,y,s,ph in(('atesdede',800,1400,.98,0),('yagmur',1390,1440,1.06,1),('cirak',2380,1430,1.2,2)): u=S(.1,.6,t-.12*ph)*20+8*q(t*5+ph); yn=-1 if x>1900 else 1; golge(k,x,y,150); insan(k,ad,x,y,s,dict(yon=yn,yaw=.4,egim=4,I=dict(goz=.1,kas=.7,agiz=.2+.2*abs(q(t*6+ph)),bakis=(.8,-.1)),sol=(-140,340),sag=(290,110-u),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,-100)))
    x=1900+16*q(t*3); k.cizgi([(x-30,1500),(x+4,1100),(x+16,800)],112,.9,.9); k.cizgi([(x-30,1500),(x+4,1100),(x+16,806)],80,.9,.9,c='#8a5630'); k.cizgi([(x-20,1300),(x+6,900)],14,.2,.2,c='#c98a58'); Q=[(x-48,880),(x-54,760),(x+86,760),(x+80,880)]; k.dol(Q,'#2a1a18'); k.cizgi(Q,18,kapali=True); alev(k,x+16,790,2.5,t,.3); bel(k,x-10,1310,180,(x+170,1800),4.2,'tasiyan','yumruk',-1)
def s6(k,t,L): # kol yoruldu
    kam(k,1+.05*t/L,1500,900); isin(k,1700,760,'#3b4f9a','#4d63b4',30,'#7f95e0',1100); d=5*q(t*31)*S(1.6,2.2,t); u=S(1.7,2.9,t)
    insan(k,'tasiyan',1420,2290,1.75,dict(yaw=.3,bas=-4+8*u,egim=-3*u,I=dict(kizgin=.6*u,kas=.3,goz=-.1-.3*u,gul=-.7*u,agiz=.12+.35*u,bakis=(.8,-.6),ter=t),sol=(-150,380),sag=(272,-20+120*u+d),dirsek=(1,1),ela=(None,180)),{1:mesale(t,.3,al=.95)}); yagmur_(k,t,46,3,1.2)
def s7(k,t,L): # el degistirir
    kam(k,1.16,1560,960); fon(k,'firtina2',f_firtina,1560,560); u=S(.02,.42,t/L); v=S(.56,.9,t/L); g_=t/L<.52; yagmur_(k,t,70,4,1.1); al=mesale(t,.5)
    golge(k,1180,1410,170); golge(k,1890,1410,170)
    insan(k,'tasiyan',1180,1405,1.0,dict(yaw=.5,egim=1+4*u-6*v,I=dict(goz=-.2,kas=.5,gul=.5*v,bakis=(.9,-.1),agiz=.1),sol=(-150,380),sag=(268+62*u-85*v,40+20*u+90*v),dirsek=(1,1),ela=(None,180 if g_ else None)),{1:al} if g_ else None)
    insan(k,'yagmur',1890,1405,.98,dict(yon=-1,yaw=.5,egim=6*u-5*v,I=dict(goz=.1,kas=.7-.3*v,agiz=.25*(1-v),gul=.4*v,bakis=(.9,-.1)),sol=(-140,370),sag=(262+72*u-72*v,130-60*u-30*v),dirsek=(1,1),ela=(None,180)),None if g_ else {1:al})
def s8(k,t,L): # sirtini yagmura verir
    kam(k,1.10+.07*t/L,1450,1050); fon(k,'firtina3',f_firtina,1500,1000); golge(k,1430,1402,330); k.cizgi([(1740,1396),(1766,1180)],50,.9,.9); k.cizgi([(1740,1396),(1766,1186)],31,.9,.9,c='#8a5630'); alev(k,1770,1180,1.35,t,.05)
    insan(k,'yagmur',1330,1400,1.22,dict(kalca=(-20,190),etekb=-150,yaw=.55,egim=44,bas=-14+2*q(t*3),aysol=(-80,0),aysag=(110,0),diz=(-1,-1),I=dict(goz=-.4,kizgin=.3,gul=-.2,bakis=(.8,.7),kir=kirp(t,.8,2.2)),sol=(120,300),sag=(288,96),dirsek=(1,1),elt=('acik','acik'),ela=(-110,-75)))
    yagmur_(k,t,150,6,1.35,1900)
    for i in range(5):
        p=(t*2.2+i*.37)%1; u=i/4; x,y=1420-150*u,740+215*u
        for a in(-1.0,-.45,.15): X,Y=x+(24+70*p)*math.sin(a-.5),y-(24+70*p)*math.cos(a-.5); k.c.drawCircle(X,Y,15*(1-p)+4,k.boya(k.mur)); k.c.drawCircle(X,Y,11*(1-p)+1,k.boya('#cfe0ff'))
def f_safak(k):
    R(k,0,0,W,H,'#f2a26a'); [k.dol([(1900+w_*(1 if i%2 else .96)*math.cos(math.pi*i/30),1040+w_*(1 if i%2 else .96)*math.sin(math.pi*i/30)) for i in range(60)],c_,ham=True) for w_,c_ in((900,'#f7b878'),(620,'#ffce86'),(360,'#ffe3a0'))]; k.c.drawCircle(1900,1040,170,k.boya('#fff6d0')); k.nokta((0,190,W,900),25,lambda x,y:max(0,.42*(1-(y-190)/700)),'#c9567a',.9)
    for P,a,b in(([(-40,1010),(300,820),(520,930),(840,740),(1160,960),(1500,900),(1800,1010),(2200,860),(2480,960),(W+40,840)],'#b0608a','#8a4676'),([(-40,1130),(400,1040),(900,1120),(1400,1060),(2000,1130),(W+40,1050)],'#7a4478','#5c3064')): Q=P+[(W+40,1320),(-40,1320)]; k.dol(Q,a,ham=True); [k.dol([P[i],((P[i][0]+P[i+1][0])/2+20,(P[i][1]+P[i+1][1])/2+90),P[i+1]],b,ham=True) for i in range(1,len(P)-1) if P[i][1]<P[i+1][1]]; k.cizgi(P,13,.7,.7,ham=True)
    R(k,0,1220,W,H,'#a85a5c'); k.cizgi(egri([(0,1224),(700,1212),(1500,1230),(W,1218)]),14,.8,.8,ham=True); k.nokta((0,1300,W,H),24,lambda x,y:.44*max(0,(y-1400)/330),'#5c3064',.95); r=np.random.default_rng(2); [tas(k,r.uniform(0,W),r.uniform(1470,1660),r.uniform(14,34),'#c98078','#7a4468',sd=i) for i in range(22)]
def s9(k,t,L):
    kam(k,1.12,W/2,950,-26*t); fon(k,'safak',f_safak)
    for i,(ad,x,s) in enumerate((('siyahsac',330,.86),('cirak',720,.98),('atesdede',1090,.88),('yagmur',1470,.88),('tasiyan',1880,.96))): w=yuru(t+i*.23,120,1.15); X=x-130+150*t; Y=1392; golge(k,X,Y,120); insan(k,ad,X,Y,s,dict(**{a:w[a] for a in('aysol','aysag','kalca')},yaw=.55,egim=4,I=dict(goz=-.4,gul=.15,bakis=(.8,0),kir=kirp(t,.6+i*.3)),sol=(-105+75*q(t*7.2+i),372),sag=(115-75*q(t*7.2+i),368) if ad!='tasiyan' else (262,60),dirsek=(1,1 if ad=='tasiyan' else -1)),{1:mesale(t,.7)} if ad=='tasiyan' else None)
def s10(k,t,L): # atesi yasatmak
    kam(k,1.10+.05*t/L,1550,1050); fon(k,'mag1',f_mag,1); u=S(.2,.6,t/L); golge(k,1100,1385,200); insan(k,'yagmur',1100,1372,.98,otur(yaw=.5,I=dict(gul=.5,goz=-.4,bakis=(.8,.4)),sol=(60,205),sag=(250+60*u,190+40*u),dirsek=(1,1),etekb=-110),{1:lambda k,uu:dal(k,float(uu[0][0])-70,float(uu[0][1])-10,float(uu[0][0])+170,float(uu[0][1])+30,20)})
    ocak(k,1560,1330,1.25,t,1.+.12*u); golge(k,2070,1385,200); insan(k,'cirak',2060,1372,1.12,otur(.74,yon=-1,yaw=.5,I=dict(gul=.8,agiz=.2,goz=-.2,bakis=(.8,.4)),sol=(170,180+8*q(t*5)),sag=(215,200-8*q(t*5)),dirsek=(1,1),elt=('acik','acik'),ela=(-110,-110))); golge(k,2430,1360,140); insan(k,'atesdede',2430,1360,.86,dict(yon=-1,yaw=.5,bas=6,I=dict(gul=.4,goz=-.5,bakis=(.8,.5)),sol=(-130,370),sag=(205,128),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,-100)))
def s11(k,t,L): # yakamiyorlar: islak odunlara ufler
    kam(k,1.20,1650,1080); fon(k,'mag0',f_mag,0); golge(k,1360,1400,210); insan(k,'tasiyan',1340,1390,1.0,otur(yaw=.55,egim=26,bas=2,kalca=(-40,320),I=dict(goz=-.1,kizgin=.5,agiz=.45,gul=-.3,bakis=(.9,.6),ter=t),sol=(110,300),sag=(230,250),dirsek=(1,1))); ocak(k,1800,1350,1.2,t,0)
    [k.cizgi([(1560+60*((t*3+i*.33)%1)*2,1010+i*40),(1640+60*((t*3+i*.33)%1)*2,1030+i*40)],13,.1,.6,c='#dfe8ff') for i in range(3)]; golge(k,2170,1400,150); insan(k,'siyahsac',2170,1392,.98,dict(yon=-1,yaw=.4,bas=10,I=dict(gul=-.7,goz=-.6,kas=.2,bakis=(.7,.8)),sol=(60,150),sag=(-50,170),dirsek=(1,-1)))
def f_yildirim(k):
    R(k,0,0,W,H,'#2a2f66'); k.nokta((0,190,W,1240),26,lambda x,y:max(0,.46*(1-(y-190)/900)),'#141a44',.95); [k.dol([(1500+w_*(1 if i%2 else .95)*math.cos(math.pi*i/28),760+w_*(1 if i%2 else .95)*math.sin(math.pi*i/28)) for i in range(56)],c_,ham=True) for w_,c_ in((720,'#4a3f7c'),(500,'#8a4a72'),(300,'#e07a4a'))]
    R(k,0,1230,W,H,'#454a78'); G=[(700,1400),(1100,1270),(1500,1240),(1900,1270),(2300,1400),(1500,1570)]; k.dol(G,'#c07050'); k.cizgi(egri([(0,1236),(900,1222),(1800,1240),(W,1226)]),14,.8,.8,ham=True); k.nokta((0,1400,W,H),24,lambda x,y:.44*max(0,(y-1420)/280),'#1c2350',.95)
def simsek(k,x0,y0,x1,y1,w=46):
    r=np.random.default_rng(5); n=7; P=[(x0+(x1-x0)*i/n+(r.uniform(-90,90) if 0<i<n else 0),y0+(y1-y0)*i/n) for i in range(n+1)]; [k.cizgi(P,q_,1,.4,.2,c=c_,ham=True) for q_,c_ in((w+30,None),(w,'#ffe27a'),(w*.45,'#ffffff'))]; Q=[P[3],(P[3][0]+150,P[3][1]+80),(P[3][0]+190,P[3][1]+210)]; [k.cizgi(Q,q_,.9,.1,.1,c=c_,ham=True) for q_,c_ in((w*.6+22,None),(w*.6,'#ffe27a'))]
def yanan(k,x,y,s,t):
    k.c.save(); k.c.translate(x,y); k.c.scale(s,s); D__=[[(0,10),(10,-220),(-10,-430)],[(0,-300),(-120,-420),(-170,-560)],[(6,-260),(130,-400),(190,-560)],[(-10,-420),(40,-560),(30,-680)]]; [k.cizgi(p,w_,1,.3,.1) for p,w_ in zip(D__,(100,52,52,44))]; [k.cizgi(p,w_,1,.3,.1,c='#4a2c30') for p,w_ in zip(D__,(74,32,32,26))]; k.cizgi([(-14,-30),(-8,-200)],12,.3,.2,c='#e07a4a'); k.c.restore(); [alev(k,x+a*s,y+b*s,z*s,t+i*.31,.25) for i,(a,b,z) in enumerate(((-170,-540,1.1),(190,-540,1.15),(30,-660,1.35),(-60,-400,.9),(80,-360,.95)))]
def s12(k,t,L):
    kam(k,1.05+.05*t/L,1500,900); fon(k,'yildirim',f_yildirim); t<.75 and simsek(k,1700,120,1520,640); yanan(k,1500,1340,1.05,t); t<.8 and efekt(k,'CRACK!',1000,370,180,'#ffe03a',t,-8)
    golge(k,820,1392,150); insan(k,'cirak',820,1390,1.1,dict(yaw=.45,egim=-10,I=dict(goz=.6,kas=1,agiz=.7,bakis=(.8,-.4)),sol=(-190,60),sag=(200,40),dirsek=(1,1),elt=('acik','acik'),ela=(150,-150),aysol=(-110,0),aysag=(50,0))); golge(k,2230,1392,160); insan(k,'tasiyan',2230,1390,1.0,dict(yon=-1,yaw=.45,egim=-8,I=dict(goz=.5,kas=1,agiz=.5,bakis=(.8,-.4)),sol=(-140,380),sag=(262,10),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,-160),aysol=(-110,0),aysag=(60,0)))
def s13(k,t,L): # kosarak tasir
    kam(k,1.03,1500,900); fon(k,'yildirim2',f_firtina,1650,600); yanan(k,620,1240,.42,t); w=yuru(t,190,2.5,1); X=1180+520*t; [k.cizgi([(X-300-i*90,640+i*150),(X-820-i*70,646+i*150)],15,.1,.6,c='#e6ecff') for i in range(4)]; golge(k,X,1400,170); insan(k,'tasiyan',X,1395,1.08,dict(**{a:w[a] for a in('aysol','aysag','kalca')},yaw=.6,egim=14,bas=-8,I=dict(gul=.8,agiz=.4,goz=0,kas=.5,bakis=(.8,0)),sol=(-150,180+40*q(t*15)),sag=(270,40),dirsek=(1,1)),{1:mesale(t,1.5)}); w=yuru(t+.2,170,2.7,1); golge(k,X-480,1396,130); insan(k,'cirak',X-480,1390,1.1,dict(**{a:w[a] for a in('aysol','aysag','kalca')},yaw=.6,egim=12,I=dict(gul=1,agiz=.6,goz=.2,kas=.6),sol=(-170,120),sag=(170,110),dirsek=(1,1),elt=('acik','acik'),ela=(140,-140)))
def s14(k,t,L): # nobetci uyur, ates soner
    kam(k,1.16+.05*t/L,1500,1080); g=1-S(.7,1.75,t); fon(k,'mag1' if g>.35 else 'mag0',f_mag,1 if g>.35 else 0); golge(k,1330,1392,210); u=S(.3,1.2,t); n=q(t*5)*(1-u)*6
    insan(k,'atesdede',1300,1380,1.05,otur(yaw=.4,egim=6+12*u,bas=4+24*u+n,etekb=-120,I=dict(goz=-.6-.25*u,kir=u>.6,agiz=.10+.25*(u>.8)*abs(q(t*2.4)),bakis=(.6,.6)),sol=(80,250),sag=(125,262)))
    ocak(k,1780,1340,1.25,t,max(0,g)); g<.2 and duman(k,1780,1270,t,1.1); u>.8 and zz(k,1590,690,t); yat(k,'cirak',2220,1330,.8,-1)
def s15(k,t,L): # soguk yemek
    kam(k,1+.04*t/L,1500,950); isin(k,1450,800,'#4a6fb0','#5c84c6',28,'#a9c8f0',1000); u=abs(q(t*7)); insan(k,'cirak',1420,2130,2.05,dict(yaw=.15,bas=5*q(t*9),I=dict(goz=-.5,kizgin=.6,gul=-1,agiz=.1+.5*u,bakis=(.3,.8),kir=kirp(t,.7)),sol=(-60,178),sag=(80,170),dirsek=(1,-1)),{1:lambda k,uu:(k.dol([(-70,-770),(30,-820),(150,-800),(190,-720),(110,-660),(-20,-670)],'#c0485a'),k.dol([(40,-815),(150,-800),(190,-720),(110,-660),(80,-740)],'#8f2c44'),k.cizgi([(-70,-770),(30,-820),(150,-800),(190,-720),(110,-660),(-20,-670)],12,kapali=True),k.cizgi([(-30,-750),(60,-770),(130,-740)],9,.2,.2,c='#ffd9d0'),k.cizgi([(180,-730),(290,-700)],44,.9,.9),k.cizgi([(184,-730),(284,-702)],26,.9,.9,c='#fff4e0'))} if 0 else None)
    et(k,1440,1046+14*q(t*9),1.5); [k.yaz('*',x,y+30*q(t*2+i),150,'#ffffff',18) for i,(x,y) in enumerate(((760,560),(2120,520),(2320,900),(640,900)))]
def et(k,x,y,s):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); [k.cizgi([(150*a,0),(270*a,-10)],50,.9,.9) for a in(1,)]; k.cizgi([(150,0),(266,-9)],30,.9,.9,c='#fff4e0'); [daire(k,276,-26+34*i,24,'#fff4e0',8) for i in(0,1)]; P=[(-170,10),(-120,-60),(0,-84),(120,-60),(170,0),(110,70),(-20,84),(-130,66)]; k.dol(P,'#c0485a'); k.kes(P); k.dol([(30,-90),(200,-90),(200,90),(0,90),(80,0)],'#8f2c44'); k.bit(); k.cizgi(P,14,kapali=True); k.cizgi([(-120,-10),(-20,-40),(80,-20)],11,.2,.2,c='#ffd9d0'); k.cizgi([(-90,34),(0,20),(70,40)],9,.2,.2,c='#ffd9d0'); c.restore()
def s16(k,t,L): # karanlikta gozler
    R(k,0,0,W,H,'#0f1634'); k.nokta((0,190,W,1700),28,lambda x,y:max(0,.34-.34*math.hypot(x-1400,y-1300)/1300),'#2c3a70',.9); r=np.random.default_rng(6)
    for i,(x,y,s) in enumerate(((560,480,1.1),(1010,390,.8),(1500,520,1.25),(1980,400,.9),(2350,560,1.15),(2480,900,.8),(420,850,.75),(1100,640,.6),(1850,790,.7))):
        ac=S(.08*i,.08*i+.2,t)*(0 if kirp(t,.7+.07*i) else 1); w_=62*s; [ (k.dol([(x+a*96*s-w_,y+a*8),(x+a*96*s,y-34*s*ac-4),(x+a*96*s+w_,y-a*8),(x+a*96*s,y+30*s*ac+4)],'#ffd23a' if i%2 else '#a8e05a'),k.dol([(x+a*96*s-9*s,y),(x+a*96*s,y-30*s*ac),(x+a*96*s+9*s,y),(x+a*96*s,y+26*s*ac)],k.mur)) for a in(-1,1)] if ac>.05 else None
    R(k,0,1330,W,H,'#1a2450'); k.cizgi([(0,1330),(W,1330)],12,.8,.8,ham=True); [insan(k,ad,x,1400,s,dict(yon=yn,yaw=.3,bas=3*q(t*20),I=dict(goz=.6,kas=1,agiz=.35,bakis=(b_,-.6)),sol=(20,220),sag=(-10,230),dirsek=(1,-1))) for ad,x,s,yn,b_ in(('yagmur',1170,.74,1,-.8),('atesdede',1620,.76,-1,-.8),('cirak',1400,.86,1,.8))]
def s17(k,t,L): # biri nobette, digerleri uyur
    kam(k,1.04+.06*t/L,1500,1050); fon(k,'mag2',f_mag,1,1560,1250,60*0); ocak(k,1560,1330,1.15,t,.95); golge(k,1120,1385,200); insan(k,'tasiyan',1100,1375,1.0,otur(yaw=.5,bas=3*q(t*2),I=dict(goz=-.55,kas=.1,gul=-.2,bakis=(.8,.4),kir=kirp(t,.8,1.0,2.3)),sag=(220,215),dirsek=(1,1)),{1:lambda k,u:dal(k,float(u[0][0])-30,float(u[0][1])-140,float(u[0][0])+130,float(u[0][1])+120,18)})
    n=5*q(t*2.2); yat(k,'atesdede',2130,1300+n*.4,.72,-1); yat(k,'cirak',2230,1440-n*.3,.82,-1); zz(k,2420,1080,t,54); zz(k,2440,1260,t+.5,46); yat(k,'siyahsac',560,1290+n*.3,.66,1)
def s18(k,t,L): # az az besle
    kam(k,1+.05*t/L,1450,950); isin(k,1450,900,'#7a2f2a','#96402f',30,'#e8803a',1050); u=S(.1,1.1,t); v=S(1.75,2.2,t)
    ocak(k,1420,1330,2.7,t,.95+.12*u); u2=min(1,u); x,y=2200-240*u2+200*v,620+330*u2-160*v; dal(k,x-250,y+70,x+90,y-30,34) if v<.05 else dal(k,x-520,y+200,x+240,y-60,120); bel(k,x+60,y-40,75,(2700,y-330),3.4,'siyahsac','yumruk',1)
    v>.1 and efekt(k,'TOO MUCH!',1500,430,140,'#ff5c48',t-1.8,-5)
def s19(k,t,L): # yarinin odunu
    kam(k,1.10,1600,1000); fon(k,'mag3',f_mag,1,2100,1250); ocak(k,2280,1330,.8,t,.6)
    for i,(x,y) in enumerate(((1500,1370),(1500,1315),(1500,1262),(1500,1210))): i<3 and dal(k,x-210+i*16,y,x+210-i*10,y-10+6*i,44)
    golge(k,1050,1395,170); u=S(.2,.8,t); insan(k,'siyahsac',1050,1390,1.0,dict(yaw=.5,egim=8*u,bas=4,I=dict(kizgin=.4,goz=-.3,agiz=.12,bakis=(.8,.8),kir=kirp(t,1.1)),sol=(-140,370),sag=(270,150+40*u+8*q(t*7)),dirsek=(1,1),elt=('yumruk','isaret'),ela=(None,-60))); golge(k,1950,1385,160); insan(k,'cirak',1960,1385,1.1,dict(yon=-1,yaw=.5,bas=6,egim=6*(1-u)-6*u,I=dict(goz=.1,kas=.8,gul=-.5*u,agiz=.15,bakis=(.8,.5)),sol=(-120,330),sag=(300-160*u,230+80*u),dirsek=(1,1 if u<.5 else -1),elt=('yumruk','acik'),ela=(None,-90)))
def f_oda(k):
    R(k,0,0,W,1290,'#34458a'); [R(k,x,190,x+70,1290,'#3d5098') for x in range(0,W,150)]; k.nokta((0,190,W,1000),24,lambda x,y:max(0,.42*(1-(y-190)/800)),'#1c2858',.9); R(k,0,1290,W,H,'#6b4a5c'); R(k,0,1262,W,1300,'#e8dcf0'); k.cizgi([(0,1262),(W,1262)],10,.9,.9,ham=True); k.cizgi([(0,1300),(W,1300)],13,.9,.9,ham=True)
    kutu(k,500,300,880,760,'#14224a',None,18); k.c.save(); k.c.clipRect(skia.Rect(510,310,870,750)); [k.c.drawCircle(x,y,4,k.boya('#fff6d8')) for x,y in((560,380),(640,520),(830,420),(600,640),(800,690),(700,350))]; k.c.drawCircle(760,470,56,k.boya('#fff6d8')); k.c.drawCircle(786,456,48,k.boya('#14224a')); k.c.restore(); k.cizgi([(690,300),(690,760)],13,.9,.9,ham=True); k.cizgi([(500,530),(880,530)],13,.9,.9,ham=True)
    for x in(470,870): k.dol([(x-40,270),(x+50,270),(x+70,800),(x-60,800)],'#c9566a',ham=True); k.cizgi([(x-40,270),(x+50,270),(x+70,800),(x-60,800),(x-40,270)],12,.9,.9,ham=True); [k.cizgi([(x+a,290),(x+a*1.5,790)],7,.4,.4) for a in(-16,18)]
    kutu(k,2330,1010,2560,1290,'#8a5a40','#5f3a2a',13); kutu(k,2360,900,2530,1006,'#1c1c28',None,11); k.yaz('3:07',2446,955,56,'#ff5c48'); kutu(k,1500,330,1780,560,'#fff4e0',None,13); k.dol([(1520,540),(1600,420),(1660,500),(1710,440),(1762,540)],'#5fa8a0',ham=True)
def s20(k,t,L): # bugun: uyuyamayan
    kam(k,1.04+.05*t/L,1560,1000); fon(k,'oda',f_oda); kutu(k,860,860,2260,1290,'#8a5230','#5f3520',16); [ (k.dol([(x-190,1030),(x+190,1020),(x+210,1190),(x-200,1200)],'#fffdf5'),k.cizgi([(x-190,1030),(x+190,1020),(x+210,1190),(x-200,1200)],13,kapali=True)) for x in(1110,1560,2010)]
    n=abs(q(t*2.6)); [insan_bas_(k,ad,x,1040,1.15,I,yw,rot) for ad,x,I,yw,rot in(('isci',1110,dict(kir=True,agiz=.25+.6*n),.3,10),('genc27',1560,dict(goz=.5,kizgin=.8,kas=-.1,gul=-.8,bakis=(.8*q(t*2.4),0),kir=kirp(t,1.5)),0,0),('kadin',2010,dict(kir=True,agiz=.2+.5*(1-n)),-.3,-10))]
    Q=[(800,1210-8*n),(1100,1165-10*n),(1560,1190),(2020,1160-10*(1-n)),(2320,1210),(2350,1500),(1560,1540),(780,1500)]; k.dol(Q,'#e0a23a'); k.kes(Q); [k.dol([(x,1100),(x+90,1100),(x+60,1600),(x-30,1600)],'#c27a24',ham=True) for x in range(760,2400,210)]; k.bit(); k.cizgi(Q,17,kapali=True); zz(k,2110,700,t+.6,90,1); efekt(k,'KHRRR',1130,470,120,'#ffffff',t-.5,-8) if t>.5 else None
def insan_bas_(k,ad,x,y,s,I,yaw,rot=0):
    from insan import sac_arka,bas; c=k.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*.42,s*.42); c.translate(-562,-820); kk=k.kal; k.kal=1.4; sac_arka(k,D_(ad)); bas(k,D_(ad),I,yaw); k.kal=kk; c.restore()
def s21(k,t,L): # nobetcinin bakisi
    kam(k,1.16+.05*t/L,1400,1060); fon(k,'mag2',f_mag,1,1560,1250,0); n=5*q(t*2.4); yat(k,'atesdede',2000,1300+n*.4,.72,-1); yat(k,'cirak',2040,1420,.82,-1); zz(k,2090,1090,t,64); ocak(k,1420,1390,.9,t,.8); insan(k,'tasiyan',1010,1400,1.12,otur(yaw=.45,bas=5,I=dict(goz=-.75,kizgin=1,gul=-1,agiz=.05,bakis=(1,.2),kir=kirp(t,1.1,2.)),sol=(60,205),sag=(125,235)))
    a=S(.6,.9,t); a>.05 and (balon(k,1560,620,330*a,165*a,1190,760,['MUST BE','NICE.'],78) if a>.9 else balon(k,1560,620,330*a,165*a,1190,760,[],78))
def f_bozkir(k):
    R(k,0,0,W,H,'#7fc4d8'); k.nokta((0,190,W,800),25,lambda x,y:max(0,.40*(1-(y-190)/600)),'#3f8fb0',.9); k.c.drawCircle(2200,440,110,k.boya('#fff0b0'))
    for P,a,b in(([(-40,1000),(260,760),(620,900),(1000,700),(1400,930),(1840,780),(2300,920),(W+40,760)],'#d99a62','#b5703f'),([(-40,1130),(500,1040),(1100,1120),(1800,1030),(W+40,1110)],'#c4793f','#9a5628')): Q=P+[(W+40,1300),(-40,1300)]; k.dol(Q,a,ham=True); [k.dol([P[i],((P[i][0]+P[i+1][0])/2+20,(P[i][1]+P[i+1][1])/2+100),P[i+1]],b,ham=True) for i in range(1,len(P)-1) if P[i][1]<P[i+1][1]]; k.cizgi(P,13,.7,.7,ham=True)
    R(k,0,1220,W,H,'#e0a860'); k.cizgi(egri([(0,1226),(900,1212),(1900,1230),(W,1216)]),14,.8,.8,ham=True); k.nokta((0,1350,W,H),24,lambda x,y:.42*max(0,(y-1400)/300),'#a8622c',.95); r=np.random.default_rng(12); [tas(k,x,y,w_,'#b8a08a','#7d6654',sd=i) for i,(x,y,w_) in enumerate(((330,1290,90),(480,1330,50),(2380,1290,110),(2560,1330,60),(1180,1250,40),(1900,1260,46)))]; [tas(k,r.uniform(0,W),r.uniform(1470,1670),r.uniform(12,34),'#cdb090','#8a6a50',sd=i) for i in range(24)]
def s22(k,t,L):
    kam(k,1.06+.03*t/L,1500,950); fon(k,'bozkir',f_bozkir); golge(k,1050,1392,160); golge(k,1520,1392,160); golge(k,1900,1385,120); b_=.9*q(t*4); insan(k,'tasiyan',1050,1388,1.0,dict(yaw=.35*q(t*4),bas=5,I=dict(kas=.8,goz=0,gul=-.4,agiz=.12,bakis=(b_,.5)),sol=(-225,205),sag=(225,205),dirsek=(-1,1),elt=('acik','acik'),ela=(110,-110))); insan(k,'yagmur',1520,1388,.96,dict(yaw=-.35,bas=8,I=dict(kas=.7,goz=0,gul=-.3,bakis=(-.6,.7),kir=kirp(t,.8)),sol=(-225,205),sag=(225,205),dirsek=(-1,1),elt=('acik','acik'),ela=(110,-110))); insan(k,'cirak',1900,1385,1.08,dict(yaw=-.4,bas=10*q(t*5),I=dict(kas=.5,goz=.1,bakis=(-.6,.6)),sol=(-130,380),sag=(30,62),dirsek=(1,-1)))
def s23(k,t,L):
    u=min(1,(t/.13)**2); y=760-900*(1-u); kam(k,1+.05*t/L,1450,900); isin(k,1450,900,'#d9602b','#ef7f3a',28,'#ffe27a',1000); golge(k,1450,1260,560*u); tas(k,1450,y+130,430,'#a59cb5','#6b6280',sd=3); u>=1 and ([tas(k,1450+a*(620+120*min(1,t*3)),1150-b*min(1,t*3),w_,'#a59cb5','#6b6280',sd=i) for i,(a,b,w_) in enumerate(((-1,120,70),(1,180,80),(-1.25,10,44),(1.3,30,50)))],efekt(k,'BOOM!',2130,470,200,'#ffe03a',t-.13,9))
def f_harita(k):
    from topo import kara
    R(k,0,0,W,H,'#3f8fb8'); k.nokta((0,190,W,1700),28,lambda x,y:.20+.14*q(x*.004)*q(y*.005),'#2c74a0',.7); [k.cizgi([(0,y),(W,y)],4,.9,.9,c='#6fb4d4',ham=True) for y in range(240,1700,240)]; [k.cizgi([(x,190),(x,1700)],4,.9,.9,c='#6fb4d4',ham=True) for x in range(100,W,260)]
    P=lambda lo,la:(1450+(lo-22)*21.5,900-(la-3)*21.5)
    for ad,hal in kara():
        yl=skia.Path(); ok=0
        for h_ in hal:
            Q=[P(*p) for p in h_]
            if max(x for x,_ in Q)<-300 or min(x for x,_ in Q)>W+300 or max(y for _,y in Q)<0 or min(y for _,y in Q)>1900: continue
            yl.addPath(yol(Q)); ok=1
        if not ok: continue
        ke=ad=='Kenya'; k.c.drawPath(yl,k.boya('#d9462c' if ke else '#e8c27a')); p=k.boya(k.mur if ke else '#8a5a30'); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(13 if ke else 5); p.setStrokeJoin(skia.Paint.kRound_Join); A.ken=yl if ke else A.__dict__.get('ken'); k.c.drawPath(yl,p)
    A.ken and k.c.drawPath(A.ken,(lambda p:(p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(15),p)[-1])(k.boya(k.mur)))
def s24(k,t,L):
    x,y=1450+(37.9-22)*21.5,900-(0.4-3)*21.5; u_=S(.1,.95,t/L); z=1+1.0*u_; kam(k,z,x-40,y-30,-330*u_); fon(k,'harita',f_harita); etiket(k,x+270/z**.3,y-190/z**.4,'KENYA',None,120/z**.75,yay(t,.15),-3); u=yay(t,.3); k.cizgi([(x+130/z,y-130/z**.4),(x+30,y-24)],16/z**.5,.9,.4); daire(k,x+6,y-6,26*min(1.1,u)/z**.4+1,'#ffe03a',7)
KR_=('#a87a5a','#7a523c','#e8c8a8')
def ilkin(k,x,y,s,t,yon=1,el1=(150,-170),el2=(60,-120),bak=(.4,.5),agz=0,kas=0,bas=0,dik=0):
    "3,3 milyon yil onceki alet yapan: insan degil, maymunsu, comelmis"
    F_,G_,YZ=KR_; c=k.c; c.save(); c.translate(x,y); c.scale(s*yon,s); T_=(F_,G_)
    uzuv(k,(70,-330),((70+el2[0])/2+40,(-330+el2[1])/2+40),el2,[92,84,70,62,50],G_,koyu(G_,.8),kivrim=False); uzuv(k,(20,-90),(190,-230),(150,-20),[130,120,96,80,60],G_,koyu(G_,.8),kivrim=False); k.dol([(110,-30),(150,-50),(240,-26),(250,0),(110,0)],YZ); k.cizgi([(110,-30),(150,-50),(240,-26),(250,0),(110,0)],12,kapali=True)
    B_=[(-120,-20),(-168,-140),(-140,-290),(-60,-400),(40,-420),(110,-360),(120,-220),(90,-60),(20,-6)]; k.dol(B_,F_); k.kes(B_); k.dol([(30,-440),(160,-440),(160,20),(20,20),(70,-120),(80,-260)],G_); k.dol([(20,-340),(100,-330),(100,-120),(40,-90),(10,-200)],YZ,.55); k.bit(); k.cizgi(B_,15,kapali=True); r=np.random.default_rng(3); [k.cizgi([(a,b),(a-8,b+26)],8,.8,.1,c=koyu(G_,.85)) for a,b in zip(r.uniform(-140,10,26),r.uniform(-370,-60,26))]
    uzuv(k,(-60,-90),(110,-190),(40,-20),[140,130,104,86,64],F_,G_,kivrim=False); k.dol([(0,-30),(40,-52),(130,-28),(140,0),(0,0)],YZ); k.cizgi([(0,-30),(40,-52),(130,-28),(140,0),(0,0)],12,kapali=True)
    c.save(); c.translate(60,-470); c.rotate(bas); H_=[(-110,20),(-120,-70),(-60,-150),(30,-160),(100,-110),(120,-30),(90,60),(0,110),(-80,80)]; [ (k.dol([(a-30,-40),(a,-66),(a+30,-34),(a+20,22),(a-14,26)],YZ),k.cizgi([(a-30,-40),(a,-66),(a+30,-34),(a+20,22),(a-14,26)],11,kapali=True)) for a in(-116,)]; k.dol(H_,F_); k.cizgi(H_,15,kapali=True); [k.cizgi([(-60+i*34,-120),(-50+i*36,-188+8*(i%2))],16,1,.1,c=G_) for i in range(4)]
    Z_=[(-30,-60),(40,-86),(108,-50),(150,20),(146,80),(80,112),(0,96),(-36,30)]; k.dol(Z_,YZ); k.kes(Z_); k.dol([(90,-80),(170,-40),(170,120),(70,130),(120,60)],'#c9a07c'); k.bit(); k.cizgi(Z_,12,kapali=True); k.cizgi([(-26,-50-22*kas),(20,-76-22*kas),(70,-66-22*kas),(114,-44-14*kas)],26,.5,.5,c=G_); k.cizgi([(-26,-60-22*kas),(20,-88-22*kas),(70,-78-22*kas),(114,-54-14*kas)],8,.4,.4)
    for a in(14,82): k.c.drawCircle(a,-24,25,k.boya(k.mur)); k.c.drawCircle(a,-24,18,k.boya('#fff4d8')); k.c.drawCircle(a+bak[0]*9,-24+bak[1]*9,10,k.boya('#5a2c14')); k.c.drawCircle(a+bak[0]*9-4,-28+bak[1]*9,4,k.boya('#ffffff'))
    [k.c.drawCircle(a,28,7,k.boya(k.mur)) for a in(78,106)]; (k.dol([(20,58),(130,56),(110,60+50*agz),(50,64+50*agz)],'#5a1a1c'),k.cizgi([(20,58),(130,56),(110,60+50*agz),(50,64+50*agz)],10,kapali=True)) if agz>.1 else k.cizgi([(14,64),(70,74),(136,58)],11,.2,.2); c.restore()
    uzuv(k,(-50,-340),((-50+el1[0])/2-10,(-340+el1[1])/2+70),el1,[112,100,82,72,56],F_,G_,kivrim=False); [ (k.dol([(a-34,b-20),(a+10,b-32),(a+44,b-6),(a+30,b+30),(a-20,b+30)],YZ),k.cizgi([(a-34,b-20),(a+10,b-32),(a+44,b-6),(a+30,b+30),(a-20,b+30)],12,kapali=True)) for a,b in(el1,)]; c.restore()
def vur(t,hz=1.9): p=(t*hz)%1; return (1-S(0,.62,p)) if p<.62 else S(.62,1,p)*0 if p<.68 else S(.68,1,p)
def s25(k,t,L):
    kam(k,1.30+.05*t/L,1500,1080); fon(k,'bozkir2',f_bozkir); golge(k,1420,1392,300); h=abs(q(t*6)); e=(230,-210-190*h); ilkin(k,1400,1390,1.15,t,1,(190,-215-170*h),(200,-130),(.7,.8),.2*(1-h),.2); X=lambda p:(1400+p[0]*1.15,1390+p[1]*1.15); tas(k,1690,1300,120,'#a59cb5','#6b6280',sd=4); x,y=X((215,-215-170*h)); tas(k,x+20,y+26,54,'#8f7d70','#5c4c44',sd=7); h<.25 and [k.cizgi([(1690+a*50,1180),(1690+a*150,1100-abs(b)*30)],15,.7,.1,c='#ffe03a') for a,b in((-1,1),(-.4,2),(.3,2),(1,1))]
    [ilkin(k,2280,1330,.72,t+1,-1,(120,-150),(80,-90),(.8,.2),0,.5)]
def s26(k,t,L): # 3,3 milyon yil sayaci, yakin plan
    kam(k,1+.05*t/L,1450,950); isin(k,1500,980,'#8a4a2c','#a35c36',28,'#e8a860',1000); h=abs(q(t*6)); tas(k,1500,1240,330,'#a59cb5','#6b6280',sd=4); y=700-250*h; kk=k.kal; k.kal=.8; uzuv(k,(2620,260),(2200,y-160),(1660,y-60),[300,280,240,210,170],KR_[0],KR_[1],mur=22,kivrim=False); tas(k,1520,y+100,190,'#8f7d70','#5c4c44',sd=7); P=[(1560,y-130),(1720,y-120),(1740,y+40),(1640,y+110),(1540,y+70)]; k.dol(P,KR_[2]); k.cizgi(P,22,kapali=True); [k.cizgi([(1560+0*i,y-60+i*56),(1660,y-50+i*56)],14,.3,.3) for i in range(3)]; k.kal=kk; h<.3 and [k.cizgi([(1500+a*120,960),(1500+a*330,860-abs(b)*70)],22,.7,.1,c='#ffe03a') for a,b in((-1,1),(-.5,2),(1,1))]
    v=min(3300000,int(3300000*S(0,1.1,t)))//1000*1000; etiket(k,790,440,f'{v:,}','YEARS AGO',150,yay(t,.02),-3)
def s27(k,t,L):
    kam(k,1.55+.08*t/L,1440,960); fon(k,'bozkir2',f_bozkir); u=S(.4,.7,t); ilkin(k,1400,1420,1.25,t,1,(150,-120),(200,-130),(1.,0) if u<.5 else (.2,-.1),.35*u,1*u,-6*u+4*q(t*3)); t>.55 and efekt(k,'?',1880,620,260,'#ffe03a',t-.55,8)
def s28(k,t,L): # sirada bos yer
    kam(k,1.02+.04*t/L,1450,950); R(k,0,0,W,H,'#f0c98a'); k.nokta((0,190,W,1300),27,lambda x,y:max(0,.40*(1-(y-190)/1000)),'#d98a4a',.8); R(k,0,1240,W,H,'#b5703f'); k.cizgi([(0,1240),(W,1240)],14,.9,.9,ham=True); k.nokta((0,1300,W,H),24,lambda x,y:.40*max(0,(y-1380)/300),'#7a4424',.9); golge(k,900,1392,220); ilkin(k,860,1388,1.0,t,1,(150,-150+20*q(t*4)),(150,-100),(1,-.3),0,.6)
    X=1720; k.c.save(); k.c.translate(X,1388); k.c.scale(1.05,1.05); r=[(-150,-20),(-150,-400),(-190,-640),(-120,-760),(-110,-900),(0,-990),(110,-900),(120,-760),(190,-640),(150,-400),(150,-20)]; Q=egri(r,n=90); L_=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; [k.cizgi(Q[(L_>=a)&(L_<a+58)],20,.9,.9,ham=True) for a in np.arange((t*60)%100-100,L_[-1],100) if ((L_>=a)&(L_<a+58)).sum()>2]; k.c.restore(); k.yaz('?',X,950,330,'#fffdf5',46,ac=4*q(t*3)); etiket(k,2240,520,'YOU','NOT YET',130,yay(t,.7),5)
def s29(k,t,L): # tas kirilir
    kam(k,1+.05*t/L,1450,950); isin(k,1450,900,'#2f7f86','#3d969c',28,'#a9e0dc',1000); v=S(1.30,1.55,t); h=0 if t>1.3 else abs(q(t*2.4+.4)); tas(k,1330-70*v,1010,300,'#b0a6c0','#736a8a',sd=4); f_=[(1560+260*v,860+130*v),(1660+300*v,930+140*v),(1640+300*v,1130+150*v),(1540+250*v,1180+140*v),(1500+250*v,1000+130*v)]; (k.dol(f_,'#d9d3e4',ham=True),k.dol([f_[1],f_[2],f_[3],f_[4]],'#9a92ae',ham=True),k.cizgi(f_+[f_[0]],16,.9,.9,ham=True)) if v>0 else None; y=560-260*h+130*v*(1-v); tas(k,1590,y+120,140,'#8f7d70','#5c4c44',sd=7); bel(k,1690,y+20,40,(2500,150),3.3,'tasiyan','yumruk',1); v>0 and (efekt(k,'CRACK!',800,470,190,'#ffe03a',t-1.3,-9),[k.cizgi([(1540+60*math.cos(a),800+60*math.sin(a)),(1540+(120+140*v)*math.cos(a),800+(120+140*v)*math.sin(a))],18*(1.2-v),.7,.1,c='#ffffff') for a in np.arange(-2.8,.4,.5) if v<.85])
def s30(k,t,L): # kirik kenar keser
    kam(k,1+.05*t/L,1450,950); isin(k,1450,950,'#9a3b4a','#b34c58',28,'#f0a0a0',1000); u=S(.1,.95,t/L); x=760+1250*u; P=[(420,1010),(900,930),(1500,960),(2100,920),(2480,1010),(2440,1290),(1500,1330),(480,1290)]; k.dol(P,'#c98a52'); k.kes(P); k.dol([(300,1200),(2600,1180),(2600,1400),(300,1400)],'#a0683a'); r=np.random.default_rng(2); [k.cizgi([(a,b),(a+14,b+34)],9,.8,.1,c='#8a5630') for a,b in zip(r.uniform(450,2450,90),r.uniform(950,1300,90))]; k.bit(); k.cizgi(P,20,kapali=True); d=70*min(1,u*3); k.dol([(700,1080),(x*.5+350,1080-d*.6),(x,1090),(x*.5+350,1100+d*.6)],'#5a1f28'); k.cizgi([(700,1080),(x*.5+350,1080-d*.6),(x,1090)],15,.2,.6); k.cizgi([(700,1080),(x*.5+350,1100+d*.6),(x,1090)],15,.2,.6)
    f_=[(x,1096),(x-40,900),(x+70,760),(x+190,800),(x+150,960)]; k.dol(f_,'#d9d3e4',ham=True); k.dol([f_[0],f_[2],f_[3],f_[4]],'#9a92ae',ham=True); k.cizgi(f_+[f_[0]],16,.9,.9,ham=True); bel(k,x+190,700,30,(x+720,150),3.3,'tasiyan','yumruk',1); efekt(k,'SNIP',900,520,170,'#ffffff',t-.35,-8) if t>.35 else None
def f_dere(k):
    R(k,0,0,W,H,'#a9dcc8'); k.nokta((0,190,W,800),25,lambda x,y:max(0,.40*(1-(y-190)/600)),'#5fb09a',.9); r=np.random.default_rng(5)
    for P,a,b in(([(-40,960),(300,700),(700,880),(1120,640),(1560,900),(2000,720),(W+40,900)],'#6fae8a','#4a8a6a'),([(-40,1090),(500,980),(1100,1080),(1900,980),(W+40,1080)],'#4f9464','#35704a')): Q=P+[(W+40,1300),(-40,1300)]; k.dol(Q,a,ham=True); [k.dol([P[i],((P[i][0]+P[i+1][0])/2+20,(P[i][1]+P[i+1][1])/2+100),P[i+1]],b,ham=True) for i in range(1,len(P)-1) if P[i][1]<P[i+1][1]]; k.cizgi(P,13,.7,.7,ham=True)
    for x,y,s in((220,1160,1.5),(2380,1170,1.7),(2060,1130,1.1),(560,1130,1.)): cam(k,x,y,s,0,'#2f7550')
    N=[(-60,1190),(700,1170),(1500,1200),(W+60,1176)]; k.cizgi(N,150,.9,.9); k.cizgi(N,124,.9,.9,c='#5fa8d8'); [k.cizgi([(x,1180+a),(x+130,1174+a)],12,.1,.1,c='#dff2ff') for x,a in((300,-10),(900,14),(1300,-20),(1750,20),(2300,0))]; R(k,0,1250,W,H,'#c9b48a'); k.cizgi(egri([(0,1254),(800,1240),(1700,1262),(W,1246)]),14,.8,.8,ham=True); k.nokta((0,1380,W,H),24,lambda x,y:.42*max(0,(y-1420)/280),'#8f7650',.95); [tas(k,r.uniform(0,W),r.uniform(1300,1680),r.uniform(18,54),'#a9a2b5','#6f6782',sd=i) for i in range(34)]
def s31(k,t,L):
    kam(k,1.02+.08*t/L,1450,860); fon(k,'dere',f_dere); golge(k,1420,1392,190); u=S(.3,.9,t); insan(k,'ilkusta',1400,1388,1.12,dict(yaw=.35,bas=8,I=dict(goz=-.2,kas=.5*S(1.6,2,t),bakis=(.6,.6),agiz=.08,kir=kirp(t,1.1,2.6)),sol=(-150,370),sag=(215,150-40*u+5*q(t*3)),dirsek=(1,1),ela=(None,180)),{1:lambda k,uu:balta(k,float(uu[0][0])+6,float(uu[0][1])-88,.72,14*q(t*2),0.)}); golge(k,2130,1385,160); insan(k,'siyahsac',2130,1382,.92,dict(yon=-1,yaw=.4,I=dict(goz=-.4,kas=.2,bakis=(.8,0),kir=kirp(t,1.8)),sol=(60,150),sag=(-50,170),dirsek=(1,-1)))
def s32(k,t,L):
    kam(k,1+.06*t/L,1450,900); isin(k,1450,800,'#e0a02a','#f2bc4a',30,'#fff0b0',1050); insan(k,'ilkusta',1330,2230,1.85,dict(yaw=.3,bas=-5,I=dict(goz=.3,kas=.9,gul=.7,agiz=.25,bakis=(.9,-.2)),sol=(-150,370),sag=(268,70),dirsek=(1,1),ela=(None,180)),{1:lambda k,u:balta(k,float(u[0][0])+6,float(u[0][1])-90,.78,10*q(t*3),0.)}); x=2020; [k.cizgi([(x+190*math.cos(a),560+190*math.sin(a)),(x+(240+20*q(t*8))*math.cos(a),560+(240+20*q(t*8))*math.sin(a))],16,.7,.2) for a in np.arange(-2.6,.3,.45)]
def s33(k,t,L): # chip, turn
    kam(k,1+.04*t/L,1450,950); isin(k,1450,900,'#4f63b0','#6076c6',30,'#b0c0f5',1050); B=A.__dict__.setdefault('chip',[bs('Chip,',0),bs('turn.',0),bs('Chip,',1),bs('turn.',1)]); T=t+bs('Chip,',0); T0=B
    rot=-40*S(T0[1],T0[1]+.35,T)-40*S(T0[3],T0[3]+.35,T); u=.40*S(T0[0]+.05,T0[0]+.2,T)+.5*S(T0[2]+.05,T0[2]+.2,T); balta(k,1380,900,2.6,30+rot,u); bel(k,1200,1290,175,(760,1800),3.8,'ilkusta','yumruk',1)
    h=1
    for a in(T0[0],T0[2]): h=min(h,min(1,abs(T-a-.08)/.22))
    x,y=1720+170*h,560-190*h; tas(k,x,y+90,120,'#8f7d70','#5c4c44',sd=7); bel(k,x+100,y,40,(2650,60),3.2,'ilkusta','yumruk',1)
    for a,sg in((T0[0],0),(T0[2],1)):
        z=T-a-.08
        if 0<z<.6: [k.dol([(1640+520*z*c1+0,700+620*z*z-300*z*c2),(1690+520*z*c1,690+620*z*z-300*z*c2),(1670+520*z*c1,750+620*z*z-300*z*c2)],'#d9d3e4',ham=True) or k.cizgi([(1640+520*z*c1,700+620*z*z-300*z*c2),(1690+520*z*c1,690+620*z*z-300*z*c2),(1670+520*z*c1,750+620*z*z-300*z*c2),(1640+520*z*c1,700+620*z*z-300*z*c2)],10,.9,.9,ham=True) for c1,c2 in((.6,1),(1.3,1.6),(-.4,1.4))]; efekt(k,'CHIP!',760,460+0*sg,170,'#ffe03a',z,-8 if not sg else 6)
def s34(k,t,L): # avuca oturur
    kam(k,1+.05*t/L,1450,950); isin(k,1450,850,'#3f8f7a','#50a58e',30,'#b0f0d8',1050); u=S(.05,.5,t); balta(k,1470,900-300*(1-u),2.7,0,1.); bel(k,1440,1330+200*(1-u),180,(1700,1900),5.2,'ilkusta','yumruk',-1); z=S(1.4,1.7,t); z>0 and ([k.cizgi([(1470+a*70,440-abs(a)*0),(1470+a*170,360-60*(1-abs(a)))],20*z,.7,.1,c='#ffffff') for a in(-1,-.3,.4,1)])
def s35(k,t,L):
    kam(k,1,1450,950); isin(k,1450,830,'#c9281e','#e0453a',30,'#ffb03a',1050); s=min(1.08,yay(t,0,3,7)); balta(k,1450,860,3.3*max(.05,s),6*q(t*2),1.); etiket(k,2180,560,'HAND AXE',None,120,yay(t,.15),6); 
def s36(k,t,L): # nesilden nesile ayni balta
    kam(k,1.06,1450,980); fon(k,'dere2',f_dere); u=t/L; KI=('ilkusta','siyahsac','atesdede','yagmur','tasiyan','cirak'); HZ=430
    for i in range(12):
        x=2500-HZ*t*1.0+i*470-500; 
        if not -250<x<W+250: continue
        ad=KI[i%6]; s=.80 if ad!='cirak' else .98; golge(k,x,1392,110); h=8*q(t*7+i); insan(k,ad,x,1388,s,dict(yaw=.2,I=dict(gul=.7,goz=-.3,bakis=(.5,-.4),agiz=.2*abs(q(t*4+i))),sol=(-150,370),sag=(200,60+h),dirsek=(1,-1),ela=(None,180)),{1:lambda k,uu:balta(k,float(uu[0][0])+4,float(uu[0][1])-84,.66,0,1.)})
    v=int(1000000*min(1,u*1.12))//5000*5000; etiket(k,1450,378,f'{v:,}'+('+' if v>=1000000 else ''),'YEARS, SAME AXE',104,yay(t,.05),-2)
def s37(k,t,L): # ayni sekil; guncelleme isteyen yok
    kam(k,1+.04*t/L,1450,950); isin(k,1450,900,'#5a3f8a','#6d50a3',30,'#c0a0f0',1050); U=bs('Nobody',0) if 0 else 1.15; [ (balta(k,x,820,1.55,0,1.),k.yaz(s_,x,1130,84,'#ffffff',16)) for x,s_ in((600,'v1.0'),(970,'v1.0'),(1340,'v1.0')) if t>.12*(x>700)+.12*(x>1200)]
    z=yay(t,U,2.4,6)
    if z>.03: c=k.c; c.save(); c.translate(1950,880); c.rotate(4); c.scale(z,z); c.drawRoundRect(skia.Rect(-290,-520,290,520),70,70,k.boya(k.mur)); c.drawRoundRect(skia.Rect(-270,-500,270,500),54,54,k.boya('#2a3350')); c.drawRoundRect(skia.Rect(-246,-460,246,460),34,34,k.boya('#eaf0ff')); balta(k,0,-240,1.05,0,1.); k.yaz('UPDATE?',0,-10,84,'#120d14'); b=S(U+.9,U+1.1,t); c.drawRoundRect(skia.Rect(-200,80,200,200),30,30,k.boya('#b9c4d8')); k.yaz('YES',0,140,70,'#8290a8'); g_=1+.08*q(t*20)*(b>0)*(t<U+1.4); c.scale(g_,g_); c.drawRoundRect(skia.Rect(-206,234,206,370),34,34,k.boya(k.mur)); c.drawRoundRect(skia.Rect(-196,244,196,360),28,28,k.boya('#e0453a')); k.yaz('NO',0,302,84,'#ffffff'); c.restore(); bel(k,2330+400*(1-b)-26*b*(t<U+1.35),1196,92,(2900+400*(1-b),1330),3.0,'ilkusta','isaret',1)
_=bs
SB=[(s1,0),(s2,_("It's the")),(s3,_('and nobody')),(s4,_('Rain is')),(s5,_('Who do')),(s6,_("You don't")),(s7,_('You hold')),(s8,_('She bends')),(s9,_("That's how")),(s10,_('We could')),(s11,_("We couldn't")),(s12,_('Lightning')),(s13,_('we carried')),(s14,_('and if')),(s15,_('Cold food,')),(s16,_('and eyes')),(s17,_('So somebody')),(s18,_('Feed it')),(s19,_('because tomorrow')),(s20,_("If you've")),(s21,_('you know')),(s22,_('What did')),(s23,_('Rocks.')),(s24,_('In Kenya,')),(s25,_('somebody was')),(s26,_('three point')),(s27,_('Whoever')),(s28,_('People like')),(s29,_('The idea')),(s30,_('and the broken')),(s31,_('Much later,')),(s32,_('what if')),(s33,_('Chip,')),(s34,_('Until')),(s35,_('The hand')),(s36,_('We liked')),(s37,_('Same shape.'))]
if __name__=='__main__': calis(SB)
