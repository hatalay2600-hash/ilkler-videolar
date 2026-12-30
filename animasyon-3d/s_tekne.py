import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','dron'); S.bas(); M.gok(28,120,.13,0); S.gunes(30,-55,5.6,(1,.86,.66))
kir=M.malzeme('kirec',(.55,.50,.40),(.88,.83,.72),.5,.9,.6,38); kum=M.malzeme('kum',(.33,.24,.14),(.55,.42,.27),.9,.97,.55,46); cam=M.malzeme('camur',(.14,.10,.06),(.28,.21,.13),1.3,.9,.6,30)
ah=M.malzeme('tahta',(.16,.09,.045),(.36,.22,.11),3,.7,.8,14); ip=M.malzeme('ip',(.26,.18,.09),(.50,.38,.21),18,.85,.6,6); yap=M.malzeme('yaprak',(.04,.07,.02),(.14,.20,.06),4,.8,.4,10); gov=M.malzeme('govde',(.12,.09,.06),(.25,.19,.12),8,.9,.9,8)
su=bpy.data.materials.new('su'); su.use_nodes=True; nt=su.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.06,.09,.07,1); b.inputs['Roughness'].default_value=.06; b.inputs['Specular IOR Level'].default_value=.6
x=nt.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=2.2; x.inputs['Detail'].default_value=6; bm=nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=.25; nt.links.new(x.outputs[0],bm.inputs['Height']); nt.links.new(bm.outputs[0],b.inputs['Normal'])
gx,gy=np.meshgrid(np.linspace(-6000,6000,60),np.linspace(-60,6000,60)); M.izgara('su',np.stack([gx,gy,0*gx],-1),su)
# kiyi (sol): camur + kum + palmiye; uzakta Giza piramidi
kx=lambda y:-9-1.5*np.sin(y*.08)
gx,gy=np.meshgrid(np.linspace(-90,0,500),np.linspace(-30,260,700)); d=gx-kx(gy); Z=np.where(d<0,.25+.5*np.clip(-d/6,0,1)+.15*M.fbm(np.stack([gx,gy,0*gx],-1),.3,4,.5,3),.25-.95*np.clip(d/1.5,0,1)); M.izgara('kiyi',np.stack([gx,gy,Z],-1),kum)
gx,gy=np.meshgrid(np.linspace(-14,0,200),np.linspace(-30,260,500)); d=gx-kx(gy); M.izgara('camur',np.stack([gx,gy,np.where(d<-.3,.27,-.25+.5*np.clip(-d*1.6,0,1))-.01],-1),cam)
r=np.random.default_rng(11)
def palmiye(x,y,h):
    z0=.3; tp=np.array([x+r.normal(0,.6),y+r.normal(0,.6),z0+h]); M.boru([np.array([x,y,z0])+(tp-[x,y,z0])*u+[0,0,0] for u in np.linspace(0,1,8)],.16,gov)
    for a in np.linspace(0,2*np.pi,11,endpoint=False):
        a+=r.normal(0,.2); L=r.uniform(2.2,3.2); pts=[tp+[math.cos(a)*L*u,math.sin(a)*L*u,.6*u-1.5*u*u] for u in np.linspace(0,1,7)]; M.boru(pts,.10,yap)
for i in range(26): y=r.uniform(-10,140); palmiye(kx(y)-r.uniform(3,16),y,r.uniform(5,9))
YP,HP=520,110
for kn in range(4):
    a=rad(45+90*kn+20); bb=a+rad(90); Rb=150/math.sqrt(2); A=np.array([math.cos(a),math.sin(a)])*Rb; Bk=np.array([math.cos(bb),math.sin(bb)])*Rb; U,V=np.meshgrid(np.linspace(0,1,80),np.linspace(0,1,80)); M.izgara('pir',np.stack([(A[0]*(1-U)+Bk[0]*U)*(1-V)-60,(A[1]*(1-U)+Bk[1]*U)*(1-V)+YP,HP*V],-1),M.malzeme('pb',(.58,.53,.45),(.80,.76,.68),1,.8,.3,20))
# tekne: govde + guverte + blok
def tekne(cx,cy,yon,uz=11.,en=3.0,blok=True):
    U,V=np.meshgrid(np.linspace(-1,1,60),np.linspace(-1,1,30)); X=V*en/2*(1-U**6)**.5; Y=U*uz/2; Z=-.55*(1-V**2)*(1-U**4)+.55+.9*U**8; ca,sa=math.cos(rad(yon)),math.sin(rad(yon))
    P=np.stack([cx+X*ca-Y*sa,cy+X*sa+Y*ca,Z],-1); M.izgara('tekne',P,ah); P2=P.copy(); P2[...,2]=np.minimum(P[...,2],.5)+.02; M.izgara('guverte',P2[:,4:-4][:,::1]*1,ah)
    if blok: S.kutu('blok',(1.9,2.6,1.5),kir,(cx,cy,1.3),(0,0,rad(yon)),.03,5,40)
    return (cx,cy,ca,sa)
T1=tekne(0,0,0); print('TEKNE',flush=True); T2=tekne(3.5,21,6); T3=tekne(-1.5,38,-3)
S.pus(.0014,(1,.95,.88))
CR=[(sg*1.15,y) for y in(-4.0,-3.0,-2.0,2.0,3.0,4.0) for sg in(1,-1)]
def insanlar(t):
    L={}
    for i in range(4): L[f'k{i}']=dict(no=90+i,giysi='misir',poz_='kurek',f=ph(i*.03,t,1.))
    for i in range(6): L[f'b{i}']=dict(no=100+i,giysi='koylu' if i%2 else 'misir',poz_=['bak','sepet','isaret','buyur','sepet','bak'][i],f=ph(i/6,t,1.),renk=[(.5,.4,.25),(.4,.3,.2),(.6,.5,.35)][i%3])
    L['m']=dict(no=110,giysi='misir',poz_='diz',f=ph(0,t,1.)); L['d']=dict(no=111,giysi='misir',poz_='buyur',f=ph(.5,t,1.)); K.ekle(L)
    for n,(cx,cy,ca,sa) in enumerate((T1,T2,T3)):
        f=ph(n*.2,t,1.); s=math.cos(2*math.pi*f)
        for i,(x,y) in enumerate(CR):
            if n and i%2: continue
            p=(cx+x*ca-y*sa,cy+x*sa+y*ca,.52); e=K.koy(f'k{(i+n)%4}',p,(90 if x<0 else -90)+(180 if True else 0)+0,1.)
            sg=1 if x>0 else -1; el=(e['L']+e['R'])/2; M.boru([el+[-sg*.2,0,.05],el+[sg*1.3,-.4-.8*s,-.45],el+[sg*2.9,-.9-1.6*s,-1.0]],.022,ah)
        if n==0: K.koy('d',(cx,cy+4.9,.55),180)
    if KAM=='merer': e=K.koy('m',(.0,-3.4,.52),15); a=e['R']; S.kutu('papirus',(.34,.03,.24),M.malzeme('pap',(.60,.50,.32),(.78,.68,.48),3,.9,.3,20),tuple(e['L']+[.12,.05,-.02]),(rad(70),0,rad(20)),.004,2,8); M.boru([a,a+[.05,.05,.18]],.006,ah)
    for i in range(34): y=r.uniform(-8,26) if True else 0; y=-8+i*1.0+r.uniform(-.3,.3); x=kx(y)-r.uniform(1.2,4.5); K.koy(f'b{i%6}',(x,y,.27+.5*np.clip((kx(y)-x)/6,0,1)),r.uniform(-120,-60))
if KAM=='dron': M.kamera((15,-19,15),(-1.5,16,0),28)
else: M.kamera((1.3,-8.6,2.7),(-.2,-2.6,1.0),30,odak=(0,-3.4,.9),f=4)
S.calistir(insanlar,gizle=('pir','uzak','su'))
