"""Londra sokagi: python3 arka.py gun|gece|bugun"""
import bpy,math,sys,numpy as np
M_=sys.argv[-1]; r=np.random.default_rng(12)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.render.film_transparent=True; sc.cycles.use_denoising=True; sc.render.resolution_x,sc.render.resolution_y=3240,1000
def mat(c,ro=.85,em=0,tugla=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree.nodes; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    if tugla:
        t=n.new('ShaderNodeTexBrick'); t.inputs['Scale'].default_value=1.; t.inputs['Color1'].default_value=(*c,1); t.inputs['Color2'].default_value=(*[q*.72 for q in c],1); t.inputs['Mortar'].default_value=(*[q*.45 for q in c],1); t.inputs['Brick Width'].default_value=.55; t.inputs['Row Height'].default_value=.22; t.inputs['Mortar Size'].default_value=.018
        g=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(math.radians(90),0,0); L=m.node_tree.links; L.new(g.outputs['Object'],mp.inputs['Vector']); L.new(mp.outputs[0],t.inputs['Vector']); L.new(t.outputs[0],b.inputs['Base Color'])
    return m
def kutu(m,x0,x1,y0,y1,z0,z1):
    P=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; me=bpy.data.meshes.new('k'); me.from_pydata(P,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(m); o=bpy.data.objects.new('k',me); sc.collection.objects.link(o); return o
def kon(m,x,y,z0,z1,r0,r1,n=12):
    P=[(x+R*math.cos(2*math.pi*i/n),y+R*math.sin(2*math.pi*i/n),z) for z,R in((z0,r0),(z1,r1)) for i in range(n)]; me=bpy.data.meshes.new('s'); me.from_pydata(P,[],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]); me.materials.append(m); o=bpy.data.objects.new('s',me); sc.collection.objects.link(o)
TG=[mat(c,.9,0,1) for c in((.36,.15,.09),(.42,.24,.14),(.28,.13,.10),(.46,.33,.20),(.33,.19,.15))]; TAS=mat((.62,.57,.48)); KOYU=mat((.05,.055,.07)); CATI=mat((.10,.105,.13)); YOL=mat((.33,.32,.31)); CAMK=mat((.06,.08,.12),.15); DM=mat((.03,.05,.045),.4)
gece=M_=='gece'; ISIK=mat((1.,.62,.24),.5,5.5 if gece else 1.6); DK=[mat(c) for c in((.10,.18,.14),(.30,.07,.07),(.07,.11,.24),(.24,.16,.08))]
kutu(YOL,-200,200,20,400,-.6,0); kutu(TAS,-200,200,38.2,44,0,.22)
x=-78
while x<78:
    w=r.uniform(6.2,9.4); h=r.uniform(8.8,12.2); y=42+r.uniform(-.3,.5); t=TG[r.integers(5)]; kutu(t,x,x+w-.05,y,y+9,0,h); kutu(TAS,x-.1,x+w+.05,y-.35,y+.1,h-.55,h+.05); kutu(TAS,x,x+w-.05,y-.18,y+.1,3.25,3.6); kutu(CATI,x+.2,x+w-.2,y+.8,y+8,h,h+1.4)
    for cx in(x+1,x+w-1.4): kutu(t,cx-.45,cx+.45,y+2,y+3,h,h+2.6); [kon(TG[1],cx+d,y+2.5,h+2.6,h+3.2,.16,.13,8) for d in(-.22,.22)]
    n=int(w//2.1); nk=int((h-4.1)//2.5)
    for k in range(nk):
        for i in range(n):
            a=x+(i+.5)*w/n; z=4.35+k*2.5; l=r.random()<(.52 if gece else .10 if M_=='gun' else .04); kutu(TAS,a-.62,a+.62,y-.12,y+.05,z-.12,z+1.78); kutu(ISIK if l else CAMK,a-.46,a+.46,y-.17,y,z,z+1.6); kutu(TAS,a-.03,a+.03,y-.2,y,z,z+1.6); kutu(TAS,a-.46,a+.46,y-.2,y,z+.78,z+.84)
    d=DK[r.integers(4)]; kutu(d,x+.2,x+w-.25,y-.3,y+.1,.0,3.2); l=ISIK if r.random()<(.8 if gece else .35) else CAMK; kutu(l,x+.6,x+w*.60,y-.36,y,.75,2.55); [kutu(d,q-.05,q+.05,y-.40,y,.75,2.55) for q in np.linspace(x+.6,x+w*.6,4)]; kutu(KOYU,x+w*.70,x+w*.88,y-.36,y,.1,2.5); kutu(TAS,x+w*.67,x+w*.91,y-.38,y,2.5,2.72)
    if M_!='bugun' or r.random()<.6: kutu(d,x+.4,x+w-.45,y-1.3,y-.2,2.75,2.86)
    x+=w
# saat kulesi (genel bir kule)
kx,ky=30,205; TS=mat((.50,.42,.29)); kutu(TS,kx-6,kx+6,ky,ky+12,0,58); [kutu(mat((.42,.35,.24)),kx+q-.5,kx+q+.5,ky-.6,ky,0,58) for q in(-5.5,-2.7,0,2.7,5.5)]; kutu(TS,kx-7,kx+7,ky-1,ky+13,58,71); kon(mat((.95,.88,.66),.5,2.2 if gece else .4),kx,ky-1.1,0,.1,0.1,.1)
o=bpy.data.objects.new('kadran',bpy.data.meshes.new('kd')); P=[(kx+4.9*math.cos(a),ky-1.25,64.5+4.9*math.sin(a)) for a in np.linspace(0,2*math.pi,41)[:-1]]; o.data.from_pydata(P,[],[tuple(range(40))]); o.data.materials.append(mat((.96,.90,.70),.5,2.4 if gece else .5)); sc.collection.objects.link(o)
for a,l,g in((1.9,4.1,.30),(.35,2.8,.42)): u=np.array([math.cos(a),0,math.sin(a)]); v=np.array([-math.sin(a),0,math.cos(a)])*g; c=np.array([kx,ky-1.5,64.5]); o=bpy.data.objects.new('i',bpy.data.meshes.new('i')); o.data.from_pydata([tuple(c-v),tuple(c+v),tuple(c+u*l+v*.5),tuple(c+u*l-v*.5)],[],[(0,1,2,3)]); o.data.materials.append(KOYU); sc.collection.objects.link(o)
kon(CATI,kx,ky+6,71,80,8.6,5,4); kutu(TS,kx-3.4,kx+3.4,ky+2.6,ky+9.4,79,84); kon(CATI,kx,ky+6,84,97,4.6,.1,4)
if M_!='bugun':
    for lx in range(-70,75,14): kon(DM,lx,37.5,0,.5,.28,.2); kon(DM,lx,37.5,.5,3.5,.09,.06); kon(ISIK,lx,37.5,3.5,4.15,.16,.28,6); kon(DM,lx,37.5,4.15,4.45,.32,.04,6)
else:
    YS=mat((.10,.26,.08))
    for lx in range(-66,75,17):
        kon(mat((.16,.10,.06)),lx,38,0,2.4,.16,.12)
        for q in range(9): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r.uniform(.8,1.3),location=(lx+r.normal(0,.8),38+r.normal(0,.5),3.4+r.normal(0,.7))); bpy.context.object.data.materials.append(YS)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
b.inputs[0].default_value=dict(gun=(.62,.62,.66,1),gece=(.10,.12,.24,1),bugun=(.45,.62,.95,1))[M_]; b.inputs[1].default_value=dict(gun=.9,gece=.55,bugun=.8)[M_]
g=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); g.data.energy=dict(gun=1.6,gece=.35,bugun=4.)[M_]; g.data.color=dict(gun=(1,.9,.76),gece=(.5,.6,1),bugun=(1,.93,.8))[M_]; g.data.angle=.03; g.rotation_euler=(math.radians(48),0,math.radians(-34)); sc.collection.objects.link(g)
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.location=(0,0,3.2); c.rotation_euler=(math.radians(90),0,0); c.data.lens=24; c.data.shift_y=.085; c.data.clip_end=2000
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=f'/home/claude/lamba/{M_}.png'; bpy.ops.render.render(write_still=True); print('BITTI')
