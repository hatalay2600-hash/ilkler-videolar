"""python3 arka.py orman|atolye|cadde|sehir"""
import bpy,math,sys,numpy as np
M_=sys.argv[-1]; r=np.random.default_rng(5)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=True; sc.render.film_transparent=True
def mat(c,ro=.9,em=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    return m
class Ag:
    def __init__(s,m): s.P=[];s.F=[];s.m=m
    def kutu(s,x,y,z0,z1,w,d,a=0):
        c,q=math.cos(a),math.sin(a); n=len(s.P); s.P+=[(x+c*i*w/2-q*j*d/2,y+q*i*w/2+c*j*d/2,z) for i in(-1,1) for j in(-1,1) for z in(z0,z1)]; s.F+=[tuple(n+k for k in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    def cati(s,x,y,z,h,w,d,a=0,o=.25):
        c,q=math.cos(a),math.sin(a); n=len(s.P); t=lambda i,j,z_:(x+c*i-q*j,y+q*i+c*j,z_); W,D=w/2+o,d/2+o; s.P+=[t(-W,-D,z),t(W,-D,z),t(W,D,z),t(-W,D,z),t(-W*.75,-D*.2,z+h),t(W*.75,-D*.2,z+h),t(W*.75,D*.2,z+h),t(-W*.75,D*.2,z+h)]; s.F+=[tuple(n+k for k in f) for f in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7))]
    def koni(s,x,y,z0,z1,r0,r1,n=10):
        b=len(s.P); s.P+=[(x+R*math.cos(2*math.pi*i/n),y+R*math.sin(2*math.pi*i/n),z) for z,R in((z0,r0),(z1,r1)) for i in range(n)]; s.F+=[(b+i,b+(i+1)%n,b+n+(i+1)%n,b+n+i) for i in range(n)]+[tuple(b+n+i for i in range(n))]
    def top(s,x,y,z,R,n=8):
        b=len(s.P); m=5; s.P+=[(x+R*math.sin(math.pi*j/m)*math.cos(2*math.pi*i/n)*r.uniform(.88,1.1),y+R*math.sin(math.pi*j/m)*math.sin(2*math.pi*i/n)*r.uniform(.88,1.1),z+R*.9*math.cos(math.pi*j/m)) for j in range(m+1) for i in range(n)]; s.F+=[(b+j*n+i,b+(j+1)*n+i,b+(j+1)*n+(i+1)%n,b+j*n+(i+1)%n) for j in range(m) for i in range(n)]
    def bitir(s):
        me=bpy.data.meshes.new('a'); me.from_pydata(s.P,[],s.F); me.materials.append(s.m); o=bpy.data.objects.new('a',me); sc.collection.objects.link(o)

def isik(tip,yer,guc,renk_,boy=.3,rot=None):
    l=bpy.data.lights.new('l',tip); l.energy=guc; l.color=renk_; o=bpy.data.objects.new('l',l); o.location=yer; 
    if tip=='SUN': o.rotation_euler=rot; l.angle=.03
    else: l.shadow_soft_size=boy
    sc.collection.objects.link(o)
def duz(m,P,z): a=Ag(m); a.P=[(x,y,z) for x,y in P]; a.F=[tuple(range(len(P)))]; a.bitir()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.10,.16,.36,1); b.inputs[1].default_value=dict(orman=.55,atolye=.5,cadde=.6,sehir=.6)[M_]
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.data.clip_end=3000; c.location=(0,0,3.); c.rotation_euler=(math.radians(90),0,0); c.data.lens=24; c.data.shift_y=.085; sc.render.resolution_x,sc.render.resolution_y=3240,1000
def cati(ag,x,y,z,W,D,h):
    """kivrik uclu cati"""
    n=len(ag.P); N=16; P=[]
    for j,(t,zz) in enumerate(((1.,0),(.72,.30),(.42,.66),(.10,1.))):
        for i in range(N+1): u=-1+2*i/N; P.append((x+u*W/2*(.72+.28*t if j<3 else .72),y-D/2*t,z+h*zz+(abs(u)**5)*.75*t*t))
        for i in range(N+1): u=-1+2*i/N; P.append((x+u*W/2*(.72+.28*t if j<3 else .72),y+D/2*t,z+h*zz+(abs(u)**5)*.75*t*t))
    ag.P+=P; M=N+1
    for j in range(3):
        for q in(0,1): b0=n+(2*j+q)*M; b1=b0+2*M; ag.F+=[(b0+i,b0+i+1,b1+i+1,b1+i) for i in range(N)]
    b0=n+6*M; ag.F+=[(b0+i,b0+i+1,b0+M+i+1,b0+M+i) for i in range(N)]
if M_=='orman':
    duz(mat((.20,.24,.30)),[(-300,8),(300,8),(300,600),(-300,600)],0); isik('SUN',(0,0,0),1.1,(.55,.70,1.),rot=(math.radians(50),0,math.radians(36))); isik('POINT',(-6,33,2.2),5200,(1.,.50,.18),1.)
    BM=[Ag(mat(q,.6)) for q in((.12,.24,.07),(.17,.30,.09),(.09,.18,.07))]; YP=[Ag(mat(q)) for q in((.07,.17,.05),(.10,.22,.07))]; HL=Ag(mat((.05,.09,.03)))
    for _ in range(230):
        y=r.uniform(38,86); x=r.uniform(-1.15,1.15)*y*.72; k=r.integers(3); R=r.uniform(.13,.24); eg=r.normal(0,.03); H_=r.uniform(17,30)
        if abs(x+13)<8 and y<62: continue
        z=0
        while z<H_: l=r.uniform(.9,1.3); BM[k].koni(x+eg*z,y,z,z+l-.05,R,R*.97,7); HL.koni(x+eg*z,y,z+l-.05,z+l+.02,R*1.15,R*1.15,7); z+=l
        for _ in range(16):
            zz=r.uniform(H_*.45,H_); a=r.uniform(0,6.3); L_=r.uniform(.8,2.); n=len(YP[k%2].P); q=np.array([x+eg*zz,y,zz]); d=np.array([math.cos(a),math.sin(a)*.4,-.35]); s_=np.array([0,0,.13]); YP[k%2].P+=[tuple(q),tuple(q+d*L_*.5+s_),tuple(q+d*L_),tuple(q+d*L_*.5-s_)]; YP[k%2].F.append((n,n+1,n+2,n+3))
    K1,K2,PN=Ag(mat((.30,.19,.10))),Ag(mat((.36,.28,.15))),Ag(mat((1.,.60,.22),.5,4.)); K1.kutu(-13,52,0,.6,12.5,9); K2.kutu(-13,52,.6,4.6,11,7.6); [K1.kutu(-13+q,48.1,.6,4.7,.4,.4) for q in(-5.4,-1.8,1.8,5.4)]; PN.kutu(-9.4,48.1,1.8,3.7,2.4,.15); PN.kutu(-16.6,48.1,1.8,3.7,2.4,.15); [K1.kutu(q+e_,48.,1.7,3.8,.12,.1) for q in(-9.4,-16.6) for e_ in(-1.2,-.4,.4,1.2)]; K1.kutu(-13,48.1,.6,3.6,2.,.15); CT=Ag(mat((.34,.26,.13))); cati(CT,-13,52,4.5,16.5,13,4.2); KY=Ag(mat((.75,.80,.90))); cati(KY,-13,52.2,4.75,15.,12.,4.15)
    TA=Ag(mat((.22,.23,.27))); [TA.top(r.uniform(-70,70),r.uniform(33,40),.1,r.uniform(.4,1.2),7) for _ in range(38)]
    KR=Ag(mat((.80,.86,.96))); [KR.top(r.uniform(-80,80),r.uniform(30,64),-.75,r.uniform(1.0,2.2),12) for _ in range(120)]
if M_=='atolye':
    DV,AH,KG,RF=Ag(mat((.42,.30,.18))),Ag(mat((.17,.09,.05))),Ag(mat((.92,.74,.46),.9,.5)),Ag(mat((.24,.13,.07)))
    duz(mat((.26,.17,.10)),[(-300,8),(300,8),(300,60),(-300,60)],0); DV.kutu(0,46,0,30,300,1); [AH.kutu(x,45.2,0,30,1.1,1.) for x in np.arange(-72,73,12)]; AH.kutu(0,45.2,14.2,15.3,300,1.2); AH.kutu(0,45.2,0,1.,300,1.)
    for x in(-54,-18,18,54):
        KG.kutu(x,45.3,5,12.4,9,.3); [AH.kutu(x+q,45.,4.8,12.6,.3,.4) for q in(-4.6,-2.3,0,2.3,4.6)]; [AH.kutu(x,45.,z,z+.3,9.5,.4) for z in(4.8,7.3,9.8,12.4)]
    KA=[Ag(mat(q,.35)) for q in((.12,.32,.36),(.62,.56,.44),(.42,.12,.08),(.18,.20,.34),(.50,.36,.12))]
    for x in(-36,0,36):
        for z in(3.2,6.4,9.6): RF.kutu(x,43.6,z,z+.35,10.6,2.6); [(KA[r.integers(5)].koni(x+q,43.4,z+.35,z+.35+h_*.7,.35+.25*r.random(),.72,12),KA[r.integers(5)].koni(x+q,43.4,z+.35+h_*.7,z+.35+h_,.72,.34,12)) for q in np.arange(-4.4,4.5,1.75) for h_ in(r.uniform(1.2,2.2),)]
        RF.kutu(x-5.4,43.6,0,12,.4,2.7); RF.kutu(x+5.4,43.6,0,12,.4,2.7)
    isik('POINT',(-14,30,9),5200,(1.,.62,.30),1.); isik('POINT',(24,30,9),5200,(1.,.62,.30),1.); isik('SUN',(0,0,0),.5,(.7,.8,1.),rot=(math.radians(60),0,0.3))
if M_=='cadde':
    duz(mat((.24,.23,.27)),[(-300,8),(300,8),(300,600),(-300,600)],0); isik('SUN',(0,0,0),.8,(.6,.72,1.),rot=(math.radians(52),0,math.radians(-34)))
    DV=[Ag(mat(q)) for q in((.46,.32,.20),(.40,.12,.09),(.34,.26,.20))]; DR=Ag(mat((.45,.06,.04))); CT=[Ag(mat(q)) for q in((.08,.16,.15),(.12,.13,.17),(.09,.17,.10))]; PN=Ag(mat((1.,.62,.24),.5,3.4)); KG=Ag(mat((.13,.06,.04))); FN=Ag(mat((1.,.10,.04),.5,5.)); AL=Ag(mat((.85,.58,.16),.4))
    x=-80
    while x<80:
        w_=r.uniform(9,13); h=r.uniform(4.4,5.2); k=r.integers(3); i=r.integers(3); kat=2 if r.random()<.7 else 1; cx=x+w_/2; z=0
        for q in range(kat):
            W_=w_-.6-q*1.6; DV[i].kutu(cx,51,z,z+h,W_,8); [DR.kutu(cx+u*W_/2*.96,46.8,z,z+h,.5,.5) for u in(-1,-.34,.34,1)]
            for u in(-.66,0,.66): PN.kutu(cx+u*W_/2,46.95,z+.8,z+h-.9,W_*.24,.12); [KG.kutu(cx+u*W_/2+v*W_*.06,46.85,z+.7,z+h-.8,.09,.1) for v in(-2,-1,0,1,2)]; [KG.kutu(cx+u*W_/2,46.85,z+t_,z+t_+.09,W_*.25,.1) for t_ in(1.6,2.5,h-.9)]
            cati(CT[k],cx,50.6,z+h,W_+4.2,12.6,2.6); [(FN.koni(cx+u*W_/2,44.6,z+h-1.5,z+h-1.1,.25,.55,10),FN.koni(cx+u*W_/2,44.6,z+h-1.1,z+h-.6,.55,.55,10),FN.koni(cx+u*W_/2,44.6,z+h-.6,z+h-.2,.55,.25,10),AL.koni(cx+u*W_/2,44.6,z+h-.22,z+h-.05,.3,.3,10)) for u in(-.8,-.27,.27,.8)]; z+=h+1.5
        isik('POINT',(cx,42,4.),900,(1.,.45,.20),.6); x+=w_
    TS=Ag(mat((.38,.37,.40))); TS.kutu(0,44,0,.35,300,3)
if M_=='sehir':
    duz(mat((.02,.05,.10),.10),[(-900,8),(900,8),(900,900),(-900,900)],-.4); isik('SUN',(0,0,0),.5,(.5,.62,1.),rot=(math.radians(52),0,math.radians(30)))
    G=[Ag(mat(q,.35)) for q in((.05,.07,.13),(.07,.08,.15),(.04,.08,.14),(.09,.08,.14))]; P1=[Ag(mat(q,.5,2.6)) for q in((1.,.78,.44),(.70,.88,1.),(1.,.60,.30))]; KZ=Ag(mat((1.,.12,.08),.5,8.))
    for _ in range(120):
        y=r.uniform(190,360); x=r.uniform(-1.05,1.05)*y*.76; h=.62*(r.gamma(3.,9)+10)*(1.5 if r.random()<.15 else 1); W_=r.uniform(8,16); k=r.integers(4); G[k].kutu(x,y,0,h,W_,W_)
        if r.random()<.4: G[k].kutu(x,y,h,h+r.uniform(3,9),W_*.6,W_*.6)
        if h>40: G[k].koni(x,y,h,h+13,.5,.1,5); KZ.top(x,y,h+13,.6,6)
        for z in np.arange(2,h-1.6,2.9):
            for q in np.arange(-W_/2+1.1,W_/2-.6,1.9): r.random()<.30 and P1[r.integers(3)].kutu(x+q,y-W_/2-.05,z,z+1.5,1.1,.1)
    KP,KI=Ag(mat((.10,.12,.18))),Ag(mat((1.,.80,.45),.5,5.)); KP.kutu(0,120,5.,6.2,900,6); [KP.kutu(x,120,-1,5.,3,5) for x in range(-220,221,28)]; [KI.kutu(x,116.8,7.0,7.6,.6,.3) for x in range(-220,221,7)]
    RH=Ag(mat((.12,.13,.17))); RH.kutu(0,27,-.5,.0,300,34); [KP.kutu(x,43.,0,1.5,.16,.16) for x in np.arange(-80,80,2.2)]; KP.kutu(0,43.,1.4,1.6,200,.2)
for a in list(globals().values()):
    for b_ in (a if isinstance(a,list) else [a]):
        if isinstance(b_,Ag) and b_.P and not getattr(b_,'ok',0): b_.ok=1; b_.bitir()
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=f'/home/claude/fisek/{M_}.png'; bpy.ops.render.render(write_still=True); print('BITTI')
