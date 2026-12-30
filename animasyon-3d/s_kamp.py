import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','ekmek'); S.bas(); M.gok(18 if KAM=='bira' else 32,100,.12,0); S.gunes(18 if KAM=='bira' else 34,-70,5.0 if KAM=='bira' else 5.8,(1,.78,.55) if KAM=='bira' else (1,.86,.66))
kum=M.malzeme('kum',(.33,.24,.14),(.55,.42,.27),.9,.97,.55,46); ker=M.malzeme('kerpic',(.30,.20,.12),(.52,.38,.24),1.2,.95,.9,26); kil=M.malzeme('kil',(.22,.09,.045),(.42,.20,.10),6,.7,.3,20); ekm=M.malzeme('ekmek',(.36,.20,.08),(.62,.40,.18),8,.8,.6,14); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12)
r=np.random.default_rng(21); zf=lambda x,y:.06*M.fbm(np.stack([x,y,0*x],-1),.4,4,.5,2); z1=lambda x,y:float(zf(np.float64(x),np.float64(y)))
gx,gy=np.meshgrid(np.linspace(-30,30,500),np.linspace(-10,60,600)); M.izgara('zemin',np.stack([gx,gy,zf(gx,gy)],-1),kum)
gx,gy=np.meshgrid(np.linspace(-6000,6000,150),np.linspace(59,6000,150)); M.izgara('uzak',np.stack([gx,gy,.05+5*np.maximum(0,M.fbm(np.stack([gx,gy,0*gx],-1),.003,4,.5,6))],-1),kum)
# firin evleri: kerpic duvarlar, yuvarlak firinlar, raflarda ekmek, testi yigini
for i,(x,y,a) in enumerate([(-6,9,10),(5,11,-8),(-1,16,0),(10,19,-15)]): S.kutu('ev',(5.5,3.6,2.6),ker,(x,y,1.3),(0,0,rad(a)),.06,i+3,24); S.kutu('dam',(5.9,4.0,.18),ah,(x,y,2.65),(0,0,rad(a)),.02,i+9,10)
for i,(x,y) in enumerate([(-2.6,5.4),(-4.2,6.0),(3.0,6.6)]):
    a=np.linspace(0,2*np.pi,30); M.izgara('firin',np.array([[(x+R*math.cos(t),y+R*math.sin(t),z) for t in a] for R,z in((.75,0),(.78,.5),(.6,1.0),(.25,1.25),(.05,1.3))]),ker,True)
    if KAM=='bira': M.isik((x,y,1.6),(x,y,0),300,1.2,(1,.55,.25))
masa=S.kutu('masa',(3.2,.9,.08),ah,(0,2.0,.85),(0,0,0),.01,4,10); [S.kutu('ayak',(.08,.08,.85),ah,(x,2.0+y,.42),(0,0,0),.005,5,4) for x in(-1.5,1.5) for y in(-.35,.35)]
for i in range(9): o=M.izgara('ek',np.array([[(R*math.cos(t),R*math.sin(t),z) for t in np.linspace(0,6.3,18)] for R,z in((.001,.0),(.14,.01),(.15,.07),(.09,.12),(.001,.13))]),ekm,True); o.location=(-1.3+i*.32,2.0+r.uniform(-.25,.25),.89)
for i in range(7): S.testi((-1.4+i*.45,2.3,.89),kil,s=.65)
for i in range(30): S.testi((r.uniform(4,8),r.uniform(1,4),0),kil,(0,0,r.uniform(0,6)),r.uniform(.7,.9))
M.taslar(300,lambda q:(lambda x,y:(x,y,z1(x,y)))(q.uniform(-8,8),q.uniform(-4,8)),lambda q:.01+.05*q.random()**5,ker,3)
S.pus(.0014,(1,.92,.80) if KAM=='bira' else (1,.95,.88))
def insanlar(t):
    L=dict(v1=dict(no=120,giysi='misir',poz_='uzat',f=ph(0,t)),v2=dict(no=121,giysi='misir',poz_='uzat',f=ph(.5,t)))
    for i in range(6): L[f'd{i}']=dict(no=125+i,giysi='misir',poz_='dur',f=ph(i/6,t))
    for i in range(6): L[f'o{i}']=dict(no=135+i,giysi='misir',poz_='otur',f=ph(i/6,t))
    for i in range(3): L[f'y{i}']=dict(no=145+i,giysi='misir',poz_='ye',f=ph(i/3,t))
    K.ekle(L)
    e=K.koy('v1',(-.6,2.9,0),180); M.izgara('e1',np.array([[(e['R'][0]+R*math.cos(q),e['R'][1]+R*math.sin(q),e['R'][2]+z) for q in np.linspace(0,6.3,18)] for R,z in((.001,-.03),(.14,-.02),(.10,.04),(.001,.05))]),ekm,True)
    e=K.koy('v2',(.9,2.9,0),180); S.testi(tuple((e['L']+e['R'])/2-[0,0,.18]),kil,s=.7)
    for i in range(12): x=-.4+.25*math.sin(i*1.7); y=1.0-i*.85; K.koy(f'd{i%6}',(x,y,z1(x,y)),180+8*math.sin(i*2.1),1+.04*math.sin(i*3))
    rr=np.random.default_rng(5)
    for i in range(16):
        x=(-1.8-(i%4)*1.0+rr.uniform(-.3,.3))*(1 if i<8 else -1)+(0 if i<8 else 1.0); y=-1.0-(i//4%2)*1.3+rr.uniform(-.3,.3); e=K.koy(f'o{i%6}',(x,y,z1(x,y)),rr.uniform(-40,40)+(90 if i<8 else -90))
        if i%2: S.testi(tuple(e['R']-[0,0,.12]),kil,(rad(-40),0,0),.55)
        else: M.izgara('e2',np.array([[(e['R'][0]+R*math.cos(q),e['R'][1]+R*math.sin(q),e['R'][2]+z) for q in np.linspace(0,6.3,14)] for R,z in((.001,-.03),(.1,-.02),(.07,.03),(.001,.04))]),ekm,True)
    for i in range(2): K.koy(f'y{i}',(5.0+i*1.1,-1.8,0),-60)
if KAM=='ekmek': M.kamera((5.6,-5.8,2.2),(-.6,.6,.9),27)
else: M.kamera((4.6,-6.2,1.3),(1.4,-1.6,.5),28,odak=(1.6,-1.8,.5),f=4)
S.calistir(insanlar)
