"""Donmuş göl manzarası (Blender). python3 arka.py gun|aksam -> gun.png / aksam.png (gökyüzü şeffaf)"""
import bpy,math,random,sys,numpy as np
AKSAM=False; r=np.random.default_rng(5)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=14; sc.render.film_transparent=True
try: sc.cycles.use_denoising=True
except Exception: pass
sc.render.resolution_x,sc.render.resolution_y=3240,1000
def mat(ad,c,ro=.8,em=0,gurultu=None):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    if gurultu:
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=gurultu[1]; t.inputs['Detail'].default_value=8
        k=n.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].position=.38; k.color_ramp.elements[1].position=.62; k.color_ramp.elements[0].color=(*gurultu[0],1); k.color_ramp.elements[1].color=(*c,1)
        g=n.new('ShaderNodeTexCoord'); L=m.node_tree.links; L.new(g.outputs['Object'],t.inputs['Vector']); L.new(t.outputs[0],k.inputs[0]); L.new(k.outputs[0],b.inputs['Base Color'])
    return m
kar=mat('kar',(.20,.34,.09),.9,0,((.11,.22,.06),.22)); tas=mat('tas',(.42,.38,.31),.95,0,((.30,.27,.22),.9)); ign=mat('ign',(.05,.15,.045),.9,0,((.022,.075,.03),3)); ign2=mat('ign2',(.10,.23,.06),.9,0,((.05,.13,.04),3)); govde=mat('gov',(.12,.075,.05)); kaya=mat('kaya',(.23,.22,.22),.9,0,((.11,.11,.12),1.2))
def ag(ad,P,F,M,idx=None,duz=False):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,p)) for p in P],[],F)
    for m in M: me.materials.append(m)
    if idx is not None: me.polygons.foreach_set('material_index',idx)
    if duz: me.polygons.foreach_set('use_smooth',[True]*len(F))
    return me
def koy(ad,me): o=bpy.data.objects.new(ad,me); sc.collection.objects.link(o); return o
def agac(t):
    q=np.random.default_rng(t); P=[];F=[];I=[]
    def kon(z0,z1,R,n,m,tirtik):
        b=len(P); P.append((0,0,z1))
        for i in range(n):
            a=2*math.pi*i/n; rr=R*(1+tirtik*(q.random()-.5))*(1 if i%2 else .74); P.append((rr*math.cos(a),rr*math.sin(a),z0-(0 if i%2==0 else .048)*(1+q.random())))
        for i in range(n): F.append((b,b+1+i,b+1+(i+1)%n)); I.append(m)
    for z in(0,.3):
        for a in range(6): P.append((.018*math.cos(a*math.pi/3),.018*math.sin(a*math.pi/3),z))
    for i in range(6): F.append((i,(i+1)%6,6+(i+1)%6,6+i)); I.append(2)
    N=13
    for j in range(N):
        u=j/(N-1); z=.10+.80*u; R=.20*(1-u)**.85+.018; kon(z,z+.17*(1-u*.4),R,22,0,.5)
        if q.random()<.9: kon(z+.022,z+.175*(1-u*.4),R*.80,22,1,.8)
    return ag('agac%d'%t,P,F,[ign,ign2,govde],I)
A=[agac(i) for i in range(6)]
kiyi=lambda x:46+5*np.sin(x*.045)+3*np.sin(x*.11+1)
def yuk(x,y):
    s=0
    for f,a,p in((.012,16,0),(.031,7,1.7),(.07,2.6,4.1),(.19,.8,2.2),(.5,.22,.4)): s=s+a*(np.sin(x*f+p*3+1.3*np.sin(y*f*.7+p))*np.cos(y*f*.9+p*2)+.35)
    d=(y-kiyi(x))/60; dp=np.maximum(d,0)
    return np.where(d>0,np.maximum(0,s*np.clip(d,0,1)**1.3)*.30+dp**1.5*3.2+.5*np.clip(d*18,0,1),-1.)
nx,ny=420,170; X,Y=np.meshgrid(np.linspace(-190,190,nx),np.linspace(38,260,ny)); Z=yuk(X,Y)
koy('arazi',ag('arazi',np.stack([X,Y,Z],-1).reshape(-1,3),[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],[kar],None,True))
for yy,hh,s in((420,62,3),(600,150,9)):
    x=np.linspace(-620,620,300); q=np.random.default_rng(s); n=len(x); h=sum(hh*a*np.abs(np.sin(x*f+q.random()*9)) for f,a in((.006,.55),(.014,.3),(.04,.12),(.11,.06))); rows=14; P=[]
    for j in range(rows):
        u=j/(rows-1); P+=[(xx,yy+u*70+8*math.sin(i*.9+j*2),hz*u*(1+.10*math.sin(i*1.7+j*3)*(u<1))) for i,(xx,hz) in enumerate(zip(x,h))]
    m=mat('dag%d'%s,(.62,.68,.72),.8,0,((.20,.28,.26),.030)); koy('dag',ag('dag',P,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(rows-1) for i in range(n-1)],[m],None,True))
k=0
while k<900:
    y=48+abs(r.normal(0,1))*52; x=r.uniform(-1,1)*(60+y*.75); z=float(yuk(np.float64(x),np.float64(y)))
    if z<.35 or math.sin(x*.06+4)*math.cos(y*.05)<-.35: continue
    if AKSAM and y<66 and abs(x)<56: k+=1; continue
    o=koy('a',A[r.integers(6)]); h=r.uniform(3.8,8.2)*(1 if y>60 else .8); w=h*r.uniform(.85,1.1); o.scale=(w,w,h); o.location=(x,y,z-.2); o.rotation_euler=(r.normal(0,.02),r.normal(0,.02),r.uniform(0,6.3)); k+=1
for i in range(170):
    x=r.uniform(-75,75); y=float(kiyi(x)+r.uniform(-2,3)); q=np.random.default_rng(i)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=(x,y,-.1)); o=bpy.context.object
    for v in o.data.vertices: v.co=v.co*(1+q.normal(0,.13))
    s=r.uniform(.15,1.); o.scale=(s*1.4,s,s*.8); o.data.materials.append(kaya); o.data.materials.append(tas)
    for p in o.data.polygons:
        if p.normal.z>.55: p.material_index=1
if AKSAM:
    duvar=mat('d',(.30,.16,.09)); isik=mat('i',(1.,.62,.22),.5,9)
    def kutu(m,loc,sc_): bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=sc_; o.data.materials.append(m)
    for x,y in((-46,55),(-33,59),(-15,56),(4,61),(17,55),(31,60),(48,56)):
        z=max(.3,float(yuk(np.float64(x),np.float64(y)))); kutu(duvar,(x,y,z+1.3),(5,5,3.2))
        o=koy('cati',ag('c',[(-3.1,-3.1,0),(3.1,-3.1,0),(3.1,3.1,0),(-3.1,3.1,0),(-3.1,0,2.9),(3.1,0,2.9)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],[kar])); o.location=(x,y,z+2.9)
        for dx in(-1.3,1.3): kutu(isik,(x+dx,y-2.55,z+1.5),(1.1,.12,1.2))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
b.inputs[0].default_value=(.12,.15,.32,1) if AKSAM else (.42,.60,.95,1); b.inputs[1].default_value=.8 if AKSAM else .85
g=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); g.data.energy=1.1 if AKSAM else 4.2; g.data.color=(.75,.55,.75) if AKSAM else (1.,.83,.62); g.data.angle=.02; g.rotation_euler=(math.radians(52),0,math.radians(-58)); sc.collection.objects.link(g)
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.location=(0,0,3.2); c.rotation_euler=(math.radians(90),0,0); c.data.lens=24; c.data.shift_y=.085; c.data.clip_end=2000
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath='/home/claude/kayik/'+('sabah' if AKSAM else 'yaz')+'.png'
bpy.ops.render.render(write_still=True); print('BITTI')
