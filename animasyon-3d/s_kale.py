import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','dron'); S.bas(); M.gok(20,150,.10,0); S.gunes(22,-60,3.8,(.98,.86,.72))
tm=M.malzeme('tas',(.13,.115,.095),(.40,.36,.30),1.2,.93,1.2,22); cim=M.malzeme('cim',(.050,.075,.018),(.16,.175,.055),.8,.95,.8,34); top=M.malzeme('toprak',(.13,.10,.07),(.28,.22,.15),1.4,.95,.7,30); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12); kir=M.malzeme('kiremit',(.30,.10,.06),(.48,.20,.12),4,.8,.6,14); bez=M.malzeme('cadir',(.36,.30,.20),(.58,.50,.36),3,.9,.4,18); amf=M.malzeme('amfora',(.30,.12,.06),(.52,.28,.14),6,.7,.3,20)
ates=bpy.data.materials.new('ates'); ates.use_nodes=True; n=ates.node_tree.nodes; n.remove(n['Principled BSDF']); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.45,.12,1); e.inputs[1].default_value=18; ates.node_tree.links.new(e.outputs[0],n['Material Output'].inputs[0])
zf=lambda x,y:(lambda q:.5*M.fbm(q,.02,4,.5,4)+.03*M.fbm(q,.9,3,.5,8))(np.stack([x,y,0*x],-1)); z1=lambda x,y:float(zf(np.float64(x),np.float64(y)))
gx,gy=np.meshgrid(np.linspace(-200,200,400),np.linspace(-200,300,500)); M.izgara('yer',np.stack([gx,gy,zf(gx,gy)-.05+.02*np.clip(np.abs(gx)-24,0,99)],-1),cim)
gx,gy=np.meshgrid(np.linspace(-23,23,300),np.linspace(-19,27,300)); M.izgara('avlu',np.stack([gx,gy,zf(gx,gy)-.03],-1),top)
r=np.random.default_rng(12)
# sur duvari + kuleler
for (x,y,a,b) in [(0,-20,48,1.4),(0,28,48,1.4),(-24,4,1.4,48),(24,4,1.4,48)]: S.kutu('sur',(a,b,4.2),tm,(x,y,2.0),(0,0,0),.05,int(abs(x+y))%7,60)
for x in(-24,24):
    for y in(-20,28): S.kutu('kule',(4,4,6.2),tm,(x,y,3.0),(0,0,0),.05,3,30)
S.kutu('kapi_bosluk',(4,1.6,3.2),M.malzeme('koyu',(.03,.025,.02),(.06,.05,.04),2,.9,.2,8),(0,-20,1.5),(0,0,0),.01,2,6)
# kislalar: uzun yapilar, kiremit catilar
def bina(x,y,a,b,h):
    S.kutu('bina',(a,b,h),tm,(x,y,h/2),(0,0,0),.04,int(x)%7,30); U,V=np.meshgrid(np.linspace(-1,1,40),np.linspace(-1,1,12))
    M.izgara('cati',np.stack([x+U*a/2*1.06,y+V*b/2*1.12,h+1.1*(1-np.abs(V))+.02*np.sin(U*90)],-1),kir)
for i in range(3): bina(-14,6+i*7,14,4.2,3.0)
bina(14,18,14,4.2,3.0); bina(13,7,10,6,3.6)
# cadirlar
def cadir(x,y,a):
    U,V=np.meshgrid(np.linspace(-1,1,10),np.linspace(-1,1,14)); ca,sa=math.cos(a),math.sin(a); X=U*1.1; Y=V*1.4; Z=1.6*(1-np.abs(U))
    M.izgara('cadir',np.stack([x+X*ca-Y*sa,y+X*sa+Y*ca,Z],-1),bez)
for i in range(10): cadir(4+(i%5)*3.0,-12+(i//5)*4.2,rad(r.uniform(-8,8)))
# ates yerleri
ATES=[(-4,-6),(5,-3),(-9,-12)]
for (x,y) in ATES:
    for j in range(7): q=j/7*2*math.pi; S.kutu('tas',(.25,.2,.15),tm,(x+.55*math.cos(q),y+.55*math.sin(q),.05),(0,0,q),.03,j,6)
    for j in range(5): M.boru([(x+.3*math.cos(j),y+.3*math.sin(j),.05),(x-.3*math.cos(j),y-.3*math.sin(j),.15)],.04,ah)
    for j in range(4): u=np.linspace(0,1,8); M.boru([(x+.1*math.cos(j*1.6)*(1-v),y+.1*math.sin(j*1.6)*(1-v),.1+.55*v) for v in u],.06,ates,incel=1) if 'incel' in M.boru.__code__.co_varnames else M.boru([(x,y,.1),(x+.05*math.cos(j),y,.5)],.05,ates)
    M.isik((x,y,.6),(x,y,0),120,.4,(1,.55,.25))
for i in range(14): S.testi((10+r.uniform(-2,2),-16+r.uniform(-1.5,1.5),0),amf,(0,0,r.uniform(0,6)),.9)
for i in range(3): c=(-16+i*3.5,-15); S.kutu('araba',(1.4,2.2,.6),ah,(c[0],c[1],.8),(0,0,rad(r.uniform(-20,20))),.02,i,10); [M.boru([(c[0]+sg*.8,c[1]+dy+.4*math.cos(t),.42+.4*math.sin(t)) for t in np.linspace(0,6.3,20)],.035,ah) for sg in(1,-1) for dy in(-.5,.5)]
for i in range(6): S.kutu('odun',(1.2,.2,.2),ah,(-20,-8+i*.22,.1+(i%3)*.2),(0,0,0),.02,i,5)
S.pus(.003,(.88,.92,.98))
def insanlar(t):
    U=dict(giysi='roma',esya=['migfer']); L={}
    for i in range(6): L[f'o{i}']=dict(no=270+i,poz_='otur',f=ph(i/6,t),giysi='roma')
    for i in range(4): L[f'y{i}']=dict(no=280+i,poz_='yuru',f=ph(i/4,t),**U); L[f'd{i}']=dict(no=285+i,poz_='dur',f=ph(i/4,t),**U)
    L['n']=dict(no=290,poz_='mizrak',f=ph(0,t),giysi='roma',esya=['migfer','mizrak']); L['u']=dict(no=291,poz_='uzat',f=ph(0,t),giysi='koylu',renk=(.36,.28,.18),sakal=True); L['kr']=dict(no=292,poz_='karistir',f=ph(.3,t),**U)
    K.ekle(L)
    for j,(x,y) in enumerate(ATES):
        for k in range(5): q=k/5*2*math.pi+j; K.koy(f'o{(k+j)%6}',(x+1.25*math.cos(q),y+1.25*math.sin(q),z1(x,y)),math.degrees(q)+90-0)
    for i in range(10): u=(i/10+t*.12)%1; x=-6+u*12; y=-1+(i%3)*.7; K.koy(f'y{i%4}',(x,y,0),-90)
    for i in range(8): K.koy(f'd{i%4}',(r.uniform(-18,18),r.uniform(-14,22),0),r.uniform(0,360))
    K.koy('kr',(10.6,-14.0,0),20)
    if KAM=='ulak': e=K.koy('u',(.55,-23.2,z1(.55,-23.2)),-70); S.kutu('paket',(.34,.26,.22),bez,tuple((e['L']+e['R'])/2+[0,0,.02]),(0,0,.3),.03,3,8); M.boru([tuple((e['L']+e['R'])/2+[-.17,0,.02]),tuple((e['L']+e['R'])/2+[.17,0,.02])],.012,ah); K.koy('n',(-.55,-22.8,z1(-.55,-22.8)),70); K.koy('n',(-2.6,-21.6,z1(-2.6,-21.6)),10)
    else:
        for x in(-2.4,2.4): K.koy('n',(x,-18.6,0),180)
if KAM=='dron': M.kamera((16,-34,26),(-1,0,0),26)
else: M.kamera((2.6,-28.2,1.75),(-.1,-22.6,1.35),32,odak=(0,-23,1.2),f=4)
S.calistir(insanlar)
