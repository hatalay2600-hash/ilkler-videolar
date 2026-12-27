"""python3 arka.py sehir|park"""
import bpy,math,sys,numpy as np
M_=sys.argv[-1]; r=np.random.default_rng(5)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=True; sc.render.film_transparent=True
def mat(c,ro=.9):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro; return m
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
DU=[Ag(mat(c)) for c in((.78,.68,.50),(.70,.58,.42),(.82,.74,.60),(.66,.52,.40))]; CA=[Ag(mat(c)) for c in((.13,.17,.26),(.17,.20,.28),(.42,.16,.09),(.36,.15,.10))]; AG=[Ag(mat(c)) for c in((.10,.24,.05),(.16,.30,.06),(.30,.26,.05),(.40,.22,.04))]; PC=Ag(mat((.07,.09,.14),.2)); TS=Ag(mat((.80,.74,.62))); GV=Ag(mat((.17,.10,.06)))
g=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); g.data.energy=3.6; g.data.color=(1,.90,.74); g.data.angle=.02; g.rotation_euler=(math.radians(52),0,math.radians(-42)); sc.collection.objects.link(g)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.50,.66,.95,1); b.inputs[1].default_value=.75
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.data.clip_end=3000
def duz(m,P,z): 
    a=Ag(mat(m)); a.P=[(x,y,z) for x,y in P]; a.F=[tuple(range(len(P)))]; a.bitir()
if M_=='sehir':
    duz((.44,.42,.34),[(-900,-300),(900,-300),(900,1800),(-900,1800)],0)
    nehir=lambda x:250+60*math.sin(x/170)+.18*x
    X=np.linspace(-900,900,90); duz((.10,.26,.36),[(x,nehir(x)-17) for x in X]+[(x,nehir(x)+17) for x in X[::-1]],.12)
    px,py,pr=0,78,52; th=np.linspace(0,2*math.pi,50)[:-1]; duz((.20,.36,.08),[(px+pr*1.15*math.cos(a),py+pr*.85*math.sin(a)) for a in th],.12); duz((.74,.64,.44),[(px+17*math.cos(a),py+13*math.sin(a)) for a in th],.2); [duz((.74,.64,.44),q,.18) for q in ([(px-60,py-2),(px+60,py-2),(px+60,py+2),(px-60,py+2)],[(px-2,py-46),(px+2,py-46),(px+2,py+46),(px-2,py+46)])]
    for _ in range(420):
        a=r.uniform(0,6.3); q=math.sqrt(r.uniform(.12,.98)); x,y=px+pr*1.15*q*math.cos(a),py+pr*.85*q*math.sin(a)
        if abs(x-px)<4 or abs(y-py)<4: continue
        AG[r.choice(4,p=[.45,.3,.15,.1])].top(x,y,2.4,r.uniform(1.8,3.2))
    for gy in np.arange(-60,1100,19):
        for gx in np.arange(-640,640,21):
            x=gx+r.uniform(-1.5,1.5)+6*math.sin(gy/60); y=gy+5*math.sin(gx/80)
            if ((x-px)/(pr*1.15+8))**2+((y-py)/(pr*.85+8))**2<1 or abs(y-nehir(x))<27 or (gx%126<20) : continue
            a=.15*math.sin(gx/150+gy/190); h=r.uniform(6,10.5); 
            if r.random()<.05: AG[0].top(x,y,2,5); AG[1].top(x+4,y+3,2,4); continue
            i,j=r.integers(4),r.choice(4,p=[.4,.3,.15,.15]); W,D=r.uniform(12,17),r.uniform(10,14); DU[i].kutu(x,y,0,h,W,D,a); CA[j].cati(x,y,h,r.uniform(2.6,4),W,D,a); DU[3].kutu(x+3,y,h,h+5,1,1.6,a); DU[3].kutu(x-3.5,y+1,h,h+4.6,1,1.4,a)
            for k in(-1,0,1):
                for zz in(1.6,4.4,7.2):
                    if zz+1.7<h: PC.kutu(x+k*W*.28,y-D/2-.05,zz,zz+1.7,1.1,.2,a)
    for x,y,h in((-120,215,34),(150,330,40),(-40,420,30),(60,600,40)): TS.kutu(x-6,y,0,h*.7,7,9); TS.kutu(x+6,y,0,h*.7,7,9); TS.kutu(x,y+10,0,h*.5,16,24); CA[0].cati(x,y+10,h*.5,6,16,24); [CA[0].koni(x+k,y,h*.7,h,4.6,.1,4) for k in(-6,6)]
    for x in(-210,-70,80,230): TS.kutu(x,nehir(x),1.,3.4,8,46)
    c.location=(0,-72,150); c.rotation_euler=(math.radians(52),0,0); c.data.lens=26; sc.render.resolution_x,sc.render.resolution_y=1500,2500
else:
    duz((.26,.42,.12),[(-200,8),(200,8),(200,500),(-200,500)],0); duz((.74,.62,.42),[(-200,8),(200,8),(200,27),(-200,27)],.02)
    for x in np.arange(-86,86,8.6):
        h=r.uniform(9.5,13); i=r.integers(4); DU[i].kutu(x,74,0,h,8.4,9); CA[r.choice([0,1])].cati(x,74,h,3.2,8.4,9); DU[3].kutu(x+2.6,72,h,h+5,1,1.5)
        for k in(-1,0,1):
            for zz in(1.4,4.6,7.6): zz+2<h and PC.kutu(x+k*2.5,69.4,zz,zz+2.,1.2,.3); zz+2<h and TS.kutu(x+k*2.5,69.5,zz-.2,zz,1.7,.6)
    # yuvarlak sutunlu yapi
    kx,ky=17,52; TS.koni(kx,ky,0,.8,7.6,7.6,30); [TS.koni(kx+6.4*math.cos(a),ky+6.4*math.sin(a),.8,6.8,.42,.36,10) for a in np.linspace(0,2*math.pi,15)[:-1]]; DU[0].koni(kx,ky,.8,7,4.6,4.6,24); TS.koni(kx,ky,6.8,7.8,7.2,7.2,30); CA[0].koni(kx,ky,7.8,9.6,6.4,5.,30); CA[0].koni(kx,ky,9.6,11.2,5.,2.4,30); CA[0].koni(kx,ky,11.2,11.8,2.4,.1,30)
    for x in np.arange(-80,82,6.2):
        if abs(x-17)<11: continue
        y=r.uniform(40,60); h=r.uniform(3,4.2); GV.koni(x,y,0,h,.32,.24); k=r.choice(4,p=[.35,.3,.2,.15]); [AG[k if r.random()<.75 else r.integers(3)].top(x+1.9*math.sin(a_)*math.cos(b_)*u_,y+1.6*math.cos(a_)*u_,h+1.6+1.7*math.sin(a_)*math.sin(b_)*u_,r.uniform(.34,.62),9) for a_,b_,u_ in zip(np.arccos(r.uniform(-1,1,150)),r.uniform(0,6.3,150),r.uniform(.6,1.05,150))]
    for x in np.arange(-80,82,3.4): TS.koni(x,30,0,1.1,.13,.13,8)
    TS.kutu(0,30,1.05,1.25,170,.35)
    c.location=(0,0,3.); c.rotation_euler=(math.radians(90),0,0); c.data.lens=24; c.data.shift_y=.085; sc.render.resolution_x,sc.render.resolution_y=3240,1000
for a in DU+CA+AG+[PC,TS,GV]: 
    if a.P: a.bitir()
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=f'/home/claude/parasut/{M_}.png'; bpy.ops.render.render(write_still=True); print('BITTI')
