import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','sil'); S.bas(); M.gok(30,110,.12,0); S.gunes(34,-62,5.8,(1,.86,.66))
kir=M.malzeme('kirec',(.62,.57,.48),(.90,.86,.77),.5,.88,.5,40); tozm=M.malzeme('tozlu',(.50,.42,.31),(.70,.60,.46),1.6,.97,.8,30); kum=M.malzeme('kum',(.33,.24,.14),(.55,.42,.27),.9,.97,.55,46)
km=bpy.data.materials.new('kirmizi'); km.use_nodes=True; b=km.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.26,.035,.02,1); b.inputs['Roughness'].default_value=.6
r=np.random.default_rng(5); zf=lambda x,y:.05*M.fbm(np.stack([x,y,0*x],-1),.5,4,.5,2)
gx,gy=np.meshgrid(np.linspace(-14,14,400),np.linspace(-8,40,500)); M.izgara('zemin',np.stack([gx,gy,zf(gx,gy)+.25*np.clip(gy-14,0,20)],-1),kum)
S.kutu('blok',(2.4,1.7,1.45),kir,(0,0,.72),(0,0,0),.03,3,70)
# on yuzun sag yarisi hala tozlu (sol yarisi silinmis)
o=S.kutu('toz',(1.25,.04,1.3),tozm,(.62,-.84,.72),(0,0,0),.01,4,20)
# kirmizi boyayla ekip adi: kartus + isaretler
def cizgi(p):
    if KAM=='yaz': M.boru([(x,-.858,z) for x,z in p],.007,km)
a=np.linspace(0,2*np.pi,40); cizgi([(-.62+.22*math.cos(t),.95+.42*math.sin(t)) for t in a])
for j,(x,z) in enumerate([(-.62,1.22),(-.62,.95),(-.62,.68)]): cizgi([(x-.11,z),(x+.11,z)]) if j!=1 else cizgi([(x-.1,z-.06),(x,z+.07),(x+.1,z-.06)])
for i in range(3): cizgi([(-.25+i*.09,1.25),(-.25+i*.09,.80)])
cizgi([(.0,1.15),(.08,1.25),(.16,1.15),(.24,1.25)]); cizgi([(.0,.90),(.24,.90),(.24,.76)])
S.testi((1.45,-1.1,0),M.malzeme('kil',(.22,.09,.045),(.42,.20,.10),6,.7,.3,20),s=.8); 
c=M.izgara('kap',np.array([[(R*math.cos(t)+1.2,R*math.sin(t)-1.55,z) for t in np.linspace(0,6.3,24)] for R,z in((.001,0),(.13,0),(.15,.12),(.13,.12),(.10,.10))]),M.malzeme('kap',(.20,.10,.05),(.35,.18,.09),5,.8,.3,10)); M.izgara('boya',np.array([[(R*math.cos(t)+1.2,R*math.sin(t)-1.55,.10) for t in np.linspace(0,6.3,24)] for R in(.001,.11)]),km)
for i in range(10): S.kutu('b',tuple(r.uniform([1,1,.8],[2.2,2,1.4])),kir,(r.choice([-1,1])*r.uniform(3.5,11),r.uniform(3,22),.5),(0,0,r.uniform(0,3)),.04,i+9,14)
M.taslar(500,lambda q:(lambda x,y:(x,y,float(zf(np.float64(x),np.float64(y)))))(q.uniform(-5,5),q.uniform(-3,6)),lambda q:.01+.05*q.random()**5,kir,3)
S.pus(.0018)
def firca(el,uzun=.30,yon=(.1,-.5,.8)):
    d=np.array(yon,float); d/=np.linalg.norm(d); M.boru([el,el+d*uzun],.012,M.malzeme('sap',(.2,.12,.06),(.35,.22,.12),5,.8,.3,8)); M.boru([el+d*uzun,el+d*(uzun+.06)],.02,km)
def insanlar(t):
    L=dict(a=dict(no=51,giysi='misir',poz_='diz',f=ph(0,t,1.)))
    for i in range(4): L[f'v{i}']=dict(no=60+i,giysi='misir',poz_='vur',f=ph(i/4,t,1.))
    K.ekle(L)
    if KAM=='sil': e=K.koy('a',(.45,-1.42,0),200)
    else: e=K.koy('a',(-1.55,-1.25,0),112); firca(e['R'])
    for i,(x,y,h) in enumerate([(-5,6,160),(-2.6,8,180),(3.8,7,200),(6.2,10,170)]): K.koy(f'v{i}',(x,y,float(zf(np.float64(x),np.float64(y)))),h)
if KAM=='sil': M.kamera((-1.1,-3.7,1.35),(.25,0,.8),30,odak=(.1,-.85,.8),f=2.6)
else: M.kamera((.6,-5.6,1.5),(-.7,0,.85),27,odak=(-.9,-.9,.9),f=3.5)
S.calistir(insanlar)
