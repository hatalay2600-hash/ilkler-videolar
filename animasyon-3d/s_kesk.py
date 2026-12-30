import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','keski'); S.bas(); M.gok(30,110,.12,0); S.gunes(30,-120 if KAM=='keski' else -40,5.8,(1,.85,.64))
kir=M.malzeme('kirec',(.50,.44,.34),(.88,.83,.72),.4,.92,.9,38); kum=M.malzeme('kum',(.33,.24,.14),(.55,.42,.27),.9,.97,.55,46); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12); ip=M.malzeme('ip',(.26,.18,.09),(.50,.38,.21),18,.85,.6,6)
bak=bpy.data.materials.new('bakir'); bak.use_nodes=True; b=bak.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.55,.25,.12,1); b.inputs['Metallic'].default_value=.9; b.inputs['Roughness'].default_value=.35
# kaya zemin: ortada kesilen blok, cevresinde hendek
def h(x,y):
    q=np.stack([x,y,0*x],-1); z=.05*M.fbm(q,.6,4,.5,2)+.012*M.fbm(q,4,3,.5,5)
    hend=(np.abs(x)<1.55)&(np.abs(y-1)<1.15)&~((np.abs(x)<1.25)&(np.abs(y-1)<.85)); z=z-.9*hend
    return z+1.6*np.clip((y-7)/1.2,0,1)+1.6*np.clip((y-13)/1.2,0,1)
gx,gy=np.meshgrid(np.linspace(-12,12,900),np.linspace(-6,30,1100)); M.izgara('kaya',np.stack([gx,gy,h(gx,gy)],-1),kir)
gx,gy=np.meshgrid(np.linspace(-6000,6000,200),np.linspace(29,6000,200)); M.izgara('uzak',np.stack([gx,gy,3.15+4*np.maximum(0,M.fbm(np.stack([gx,gy,0*gx],-1),.004,4,.5,6))],-1),kum)
gx,gy=np.meshgrid(np.linspace(-6000,6000,200),np.linspace(-6000,-5.9,200)); M.izgara('uzak2',np.stack([gx,gy,-.02+6*np.maximum(0,M.fbm(np.stack([gx,gy,0*gx],-1),.003,4,.5,9))*np.clip((-gy-60)/200,0,1)],-1),kum)
gx,gy=np.meshgrid(np.linspace(-6000,6000,120),np.linspace(-6000,6000,120)); M.izgara('uzak3',np.stack([gx,gy,-1.2+0*gx],-1),kum)
h1=lambda x,y:float(h(np.float64(x),np.float64(y))); r=np.random.default_rng(7)
for i in range(14): x=r.choice([-1,1])*r.uniform(3,10); y=r.uniform(3,24); S.kutu('b',tuple(r.uniform([1,1,.8],[1.9,2,1.3])),kir,(x,y,h1(x,y)+.5),(0,0,r.normal(0,.1)),.04,i,14)
M.taslar(700,lambda q:(lambda x,y:(x,y,h1(x,y)))(q.uniform(-4,4),q.uniform(-3,5)),lambda q:.008+.04*q.random()**5,kir,3)
if KAM=='manivela':
    S.kutu('kz',(1.7,3.6,.22),ah,(3.4,1.2,.12),(0,0,0),.02,30,12); [S.kutu('kr',(1.9,.18,.14),ah,(3.4,1.2+d,.3),(0,0,0),.015,31,8) for d in(-1.2,0,1.2)]
    for sg in(1,-1): M.boru([(3.4+sg*.7,2.9,.3),(3.4+sg*.65,4.0,.9),(3.4+sg*.65,9,.9)],.022,ip)
S.pus(.0016)
def insanlar(t):
    L={}
    if KAM=='keski':
        for i in range(3): L[f'v{i}']=dict(no=70+i,giysi='misir',poz_='vur',f=ph(i/3,t,1.))
        L['b']=dict(no=74,giysi='misir',poz_='buyur',f=ph(0,t,1.)); L['k']=dict(no=75,giysi='misir',poz_='karistir',f=ph(.3,t))
        K.ekle(L)
        for i,(x,y,hy) in enumerate([(-1.0,-.45,0),(0.15,-.42,0),(1.30,-.4,0)]):
            e=K.koy(f'v{i}',(x,y,h1(x,y)),hy+180); a=(e['L']+e['R'])/2; f=ph(i/3,t,1.); s=math.sin(2*math.pi*f)
            uc=np.array([x,y+.32,h1(x,y)-.05]); M.boru([a+(uc-a)*.15,uc],.011,bak)   # keski: elden tasa
            S.kutu('tokmak',(.075,.075,.14),ah,tuple(a+[0,0,.10]),(rad(20),0,0),.01,3,8)
            if s<-.55: # darbe ani: kiymiklar
                for j in range(9): d=np.array([r.normal(0,.5),r.uniform(-.9,-.2),r.uniform(.3,1)]); u=(-.55-s)/.45; p=uc+[0,0,.05]+d*(.15+.55*u); S.kutu('kiy',(.03,.025,.02),kir,tuple(p),tuple(r.uniform(0,3,3)),.005,j,4)
        K.koy('b',(-2.6,1.6,h1(-2.6,1.6)),240); K.koy('k',(-2.9,-1.4,h1(-2.9,-1.4)),60)
        for i,(x,y) in enumerate([(-5,9),(4.5,10.5),(-1,15)]): K.koy(f'v{i}',(x,y,h1(x,y)),180+i*20)
    else:
        for i in range(4): L[f'i{i}']=dict(no=80+i,giysi='misir',poz_='it',f=ph(i/8,t,1.))
        for i in range(4): L[f'c{i}']=dict(no=85+i,giysi='misir',poz_='cek',f=ph(i/4,t,1.),sol=1 if i%2 else -1)
        L['u']=dict(no=7,giysi='misir',poz_='buyur',f=ph(0,t,1.)); K.ekle(L)
        f=ph(0,t,1.); u=.5-.5*math.cos(2*math.pi*f); ab=1.0+1.0*u   # blok kizaga dogru kayar
        S.kutu('blok',(2.0,1.4,1.2),kir,(ab,1.0,.62+.15*u),(0,rad(-6+4*u),0),.03,3,40)
        for i,(x,y) in enumerate([(-1.6,.3),(-1.6,1.0),(-1.6,1.7),(-2.2,.65)]):
            e=K.koy(f'i{i}',(x,y,h1(x,y)),90); a=e['R']; M.boru([a+[-.25,0,.1],np.array([ab-.85,y,.12])],.03,ah)
        for i,(x,y) in enumerate([(4.4,5.0),(2.6,5.4),(4.4,6.2),(2.6,6.6)]): K.koy(f'c{i}',(x,y,h1(x,y)),180)
        K.koy('u',(5.6,.2,h1(5.6,.2)),240)
if KAM=='keski': M.kamera((2.6,2.9,1.55),(-.1,-.45,.35),27,odak=(.15,-.4,.4),f=4)
else: M.kamera((-5.2,-6.2,2.5),(1.4,1.3,.7),27)
S.calistir(insanlar)
