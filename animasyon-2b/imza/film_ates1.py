"""Don't Let the Fire Go Out, 1. bolum (yatay, Ingilizce). YON=yatay python3 film_ates1.py dene 0.5 1"""
from motor import *
ayar('ates1',['STICK','BURNING','ONLY','FIRE','NOBODY','RAIN','WHO'],dil='en')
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
SB=[(s1,0)]
if __name__=='__main__': calis(SB)
