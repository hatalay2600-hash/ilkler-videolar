import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','sira'); S.bas(); M.gok(30,110,.13,0); S.gunes(32,-60,5.8,(1,.86,.66))
kum=M.malzeme('kum',(.33,.24,.14),(.55,.42,.27),.9,.97,.55,46); kir=M.malzeme('kirec',(.55,.50,.40),(.88,.83,.72),.5,.9,.6,38); cek=M.malzeme('cekirdek',(.30,.25,.18),(.55,.47,.36),.8,.95,.9,26); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12); ip=M.malzeme('ip',(.26,.18,.09),(.50,.38,.21),18,.85,.6,6); yes=M.malzeme('tarla',(.05,.09,.02),(.16,.22,.06),2,.9,.5,20)
su=bpy.data.materials.new('su'); su.use_nodes=True; b=su.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.05,.08,.07,1); b.inputs['Roughness'].default_value=.08
# basamakli piramit: her kat 1.4 yuksek, 1.6 iceri; alt katlar beyaz kaplamali
N=20; S0=60.
def kat(i): return S0-1.6*2*i
for i in range(N):
    w=kat(i); S.kutu('kat',(w,w,1.4),kir if i<6 else cek,(0,60,.7+1.4*i),(0,0,0),.05,i,40)
gx,gy=np.meshgrid(np.linspace(-400,400,300),np.linspace(-300,500,300)); q=np.stack([gx,gy,0*gx],-1); Z=.08*M.fbm(q,.05,4,.5,1)-6*np.clip((-gy-80)/30,0,1); M.izgara('zemin',np.stack([gx,gy,Z],-1),kum)
gx,gy=np.meshgrid(np.linspace(-700,700,500),np.linspace(-900,-100,400)); ry=-300+70*np.sin(gx/140)+25*np.sin(gx/37); d=np.abs(gy-ry); M.izgara('tarla',np.stack([gx,gy,-5.6+.5*M.fbm(np.stack([gx,gy,0*gx],-1),.02,4,.5,8)-4*np.clip((32-d)/6,0,1)],-1),yes)
gx,gy=np.meshgrid(np.linspace(-700,700,30),np.linspace(-900,-100,30)); M.izgara('nil',np.stack([gx,gy,-6.6+0*gx],-1),su)
r=np.random.default_rng(41); pal=M.malzeme('palm',(.03,.06,.015),(.10,.16,.05),3,.9,.4,10)
for i in range(260):
    x=r.uniform(-500,500); y=-300+70*math.sin(x/140)+25*math.sin(x/37)+r.choice([-1,1])*r.uniform(34,70); S.kutu('agac',(r.uniform(4,9),r.uniform(4,9),r.uniform(3,6)),pal,(x,y,-4),(0,0,r.uniform(0,3)),.6,i%9,6)
r=np.random.default_rng(41)
if KAM=='sira':
    S.kutu('kz',(1.7,3.6,.22),ah,(0,20,.12),(0,0,0),.02,30,12); S.kutu('blok',(1.6,2.4,1.3),kir,(0,20,.88),(0,0,0),.03,5,40)
    for i in range(12): S.kutu('b',tuple(r.uniform([1,1,.8],[1.8,2.2,1.3])),kir if i%2 else cek,(r.uniform(-16,16),r.uniform(8,26),.5),(0,0,r.uniform(0,3)),.04,i+9,14)
    M.boru([(.6,18.2,.4),(.6,16.5,.9),(.6,-12,.9)],.022,ip)
else:
    TZ=1.4*14; w=kat(14)/2; S.kutu('kz',(1.6,3.2,.2),ah,(1.6,60-w+1.2,TZ+.1),(0,0,0),.02,30,12); S.kutu('blok',(1.5,2.0,1.3),kir,(1.6,60-w+1.3,TZ+.85),(0,0,0),.03,5,40); S.kutu('yerli',(1.5,2.0,1.3),kir,(-.1,60-w+1.3,TZ+.65),(0,0,0),.03,6,40)
S.pus(.0012)
def insanlar(t):
    if KAM=='sira':
        L={f'd{i}':dict(no=160+i,giysi='misir',poz_='dur',f=ph(i/10,t)) for i in range(10)}; L['u']=dict(no=7,giysi='misir',poz_='buyur',f=ph(0,t)); K.ekle(L)
        for i in range(40): K.koy(f'd{(i*7)%10}',(1.2+.06*math.sin(i*2.3),16.5-i*.75,0),-90+6*math.sin(i*1.7),1+.04*math.sin(i*3.1))
        K.koy('u',(-1.0,17.5,0),-60)
    else:
        L={f'k{i}':dict(no=170+i,giysi='misir',poz_='kaldir',f=ph(i/8,t)) for i in range(8)}; K.ekle(L); TZ=1.4*14; w=kat(14)/2
        for i,(x,y) in enumerate([(-1.6,-1.0),(-.6,-1.3),(.6,-1.2),(1.6,-1.4),(2.7,-1.1),(3.6,-.7),(-2.6,-.6),(4.5,-.3)]): K.koy(f'k{i}',(x,60-w+y,TZ+.01) if y>-1.25 else (x,60-w+y,TZ+.01),0+r.uniform(-20,20))
        for i in range(10): yy=r.uniform(0,1); K.koy(f'k{i%8}',(r.uniform(-25,25),60-kat(4)/2-.6,1.4*4),0)
if KAM=='sira': M.kamera((-2.6,-3.0,1.45),(1.2,11,1.15),30)
else: TZ=1.4*14; w=kat(14)/2; M.kamera((3.0,60-w-9,TZ+6.5),(.8,60-w+4,TZ+1.6),24)
S.calistir(insanlar,gizle=('pir','uzak','tarla','nil'))
