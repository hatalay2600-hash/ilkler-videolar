import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','corap'); S.bas(); M.gok(20,150,.02,0)
tm=M.malzeme('tas',(.12,.10,.08),(.36,.31,.25),1.4,.93,1.3,22); tah=M.malzeme('tahta',(.12,.07,.035),(.30,.19,.10),3,.75,.8,14); bez=M.malzeme('bez',(.36,.30,.20),(.58,.50,.36),3,.9,.4,18); yun=M.malzeme('yun',(.40,.36,.30),(.62,.56,.46),12,.95,1.0,30); der=M.malzeme('deri',(.16,.08,.04),(.32,.18,.09),6,.6,.5,14); ket=M.malzeme('keten',(.62,.60,.54),(.80,.78,.72),8,.9,.4,20)
ates=bpy.data.materials.new('ates'); ates.use_nodes=True; n=ates.node_tree.nodes; n.remove(n['Principled BSDF']); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.45,.12,1); e.inputs[1].default_value=7; ates.node_tree.links.new(e.outputs[0],n['Material Output'].inputs[0])
S.kutu('zemin',(9,9,.1),M.malzeme('toprak',(.10,.08,.05),(.22,.17,.11),1.6,.95,.7,30),(0,0,-.05),(0,0,0),.01,2,40)
for (x,y,a,b) in[(0,3.6,9,.4),(-4.2,0,.4,9),(4.2,0,.4,9)]: S.kutu('duvar',(a,b,3.4),tm,(x,y,1.7),(0,0,0),.06,int(x+3)%7,60)
S.kutu('tavan',(9,9,.2),tah,(0,0,3.4),(0,0,0),.01,3,20); [S.kutu('kiris',(9,.2,.25),tah,(0,y,3.2),(0,0,0),.01,4,10) for y in(-2,0,2)]
for x in(-3.2,3.2): S.kutu('ranza',(1.2,2.4,.12),tah,(x,1.8,.7),(0,0,0),.01,5,10); S.kutu('ranza2',(1.2,2.4,.12),tah,(x,1.8,1.9),(0,0,0),.01,6,10); S.kutu('yatak',(1.1,2.2,.15),bez,(x,1.8,.82),(0,0,0),.04,7,10)
S.kutu('sira',(3.2,.45,.08),tah,(-.2,.22,.46),(0,0,0),.01,8,10); [S.kutu('ay',(.08,.4,.46),tah,(x,.22,.23),(0,0,0),.005,9,4) for x in(-1.6,1.2)]
S.kutu('ocak',(1.1,.8,.4),tm,(1.75,1.85,.2),(0,0,0),.04,3,16)
for j in range(5): M.boru([(1.75+.3*math.cos(j),1.8+.2*math.sin(j),.45),(1.75-.3*math.cos(j),1.8-.2*math.sin(j),.5)],.04,tah)
for j in range(5): M.boru([(1.75+.12*math.cos(j*1.3),1.8,.5),(1.75+.04*math.cos(j),1.82,.78+.1*(j%2))],.035,ates)
M.isik((1.75,1.7,.9),(0,0,0),260,.5,(1,.55,.25)); M.isik((-2,-2,2.6),(0,0,0),40,.6,(1,.75,.5))
o=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); o.data.energy=.25; o.data.color=(.6,.7,1); o.rotation_euler=(rad(60),0,rad(20)); M.sc.collection.objects.link(o)
for i in range(4): S.testi((-3.6+i*.3,-3.2,0),M.malzeme('amfora',(.30,.12,.06),(.52,.28,.14),6,.7,.3,20),s=.9)
S.kutu('kalkan',(.08,.9,1.2),M.malzeme('kalkan',(.40,.06,.04),(.55,.12,.07),3,.6,.3,10),(-4.0,-1.5,1.4),(0,0,0),.01,3,10)
def corap(p,a=0): 
    for j,d in enumerate((-.06,.06)): M.boru([p+[d,0,.10],p+[d,0,-.12],p+[d,-.10,-.16]],.035,yun)
def sandalet(p):
    for d in(-.07,.07): S.kutu('taban',(.10,.26,.02),der,tuple(p+[d,0,-.05]),(rad(70),0,0),.003,2,6); M.boru([p+[d-.05,0,0],p+[d+.05,0,0]],.008,der)
def kulot(p): U,V=np.meshgrid(np.linspace(-1,1,12),np.linspace(0,1,8)); M.izgara('kulot',np.stack([p[0]+U*.16,p[1]+.02*np.cos(U*2),p[2]-V*.22+.06*np.abs(U)*V],-1),ket)
def insanlar(t):
    U=dict(giysi='roma'); L=dict(a=dict(no=320,poz_='gosterir' if KAM!='ates' else 'ayak',f=ph(0,t),**U))
    for i in range(3): L[f'g{i}']=dict(no=321+i,poz_='gul',f=ph(i/3,t),**U)
    K.ekle(L)
    if KAM=='ates':
        e=K.koy('a',(.9,.0,0),155); d=np.array([math.sin(rad(25)),math.cos(rad(25))]); [M.boru([np.r_[np.array([.9,0])+d*u+np.array([-d[1],d[0]])*sg*.1,.10] for u in(.66,.95)],.078,yun) for sg in(-1,)]; 
        for g,(x,y,hy) in enumerate([(-1.6,-1.4,-30),(-1.0,-2.0,10)]): K.koy(f'g{g}',(x,y,0),hy)
    else:
        e=K.koy('a',(-.2,-.05,0),0); p=(e['L']+e['R'])/2+[0,-.05,.08]; {'corap':corap,'sandalet':sandalet,'kulot':kulot}[KAM](p)
        S.kutu('paket_acik',(.4,.3,.12),bez,(.45,-.55,.06),(0,0,.3),.03,3,8)
        for g,(x,y,hy) in enumerate([(-.95,.75,-35),(.85,.7,35),(.15,1.25,0)]): K.koy(f'g{g}',(x,y,0),hy)
if KAM=='ates': M.kamera((3.0,-1.75,1.3),(1.05,.8,.55),26)
else: M.kamera((.4,-4.7,1.45),(-.1,.1,1.1),26,odak=(-.2,0,1.1),f=4)
S.calistir(insanlar)
