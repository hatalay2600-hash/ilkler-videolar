"""GERCEKCI MEKAN ARACI (Blender Cycles, kredi harcamaz). Isik, gok, doku ve ortak esyalar burada; sahne dosyasi bunu kullanir.
Arka plan BIR kere yuksek kalitede cizilir (PNG), videoda resim olarak kullanilir. Ornek: ornek_magara.py"""
import bpy,math,numpy as np
from mathutils import Vector
sc=None
def basla(w=1080,h=1920,isin=96,olcek=1.0):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.samples=isin; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    try: c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    except Exception: pass
    c.max_bounces=6; c.diffuse_bounces=4; c.sample_clamp_indirect=6; sc.render.resolution_x=int(w*olcek); sc.render.resolution_y=int(h*olcek)
    for v in('AgX','Filmic'):
        try: sc.view_settings.view_transform=v; break
        except Exception: pass
    for l in('AgX - Medium High Contrast','Medium High Contrast'):
        try: sc.view_settings.look=l; break
        except Exception: pass
    return sc
def gok(yukseklik=22,yon=200,guc=.35,gunes=1.0):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; b=n.get('Background') or n.new('ShaderNodeBackground'); s=n.new('ShaderNodeTexSky')
    tip=[i.identifier for i in s.bl_rna.properties['sky_type'].enum_items]; s.sky_type=next(t for t in('MULTIPLE_SCATTERING','NISHITA','SINGLE_SCATTERING') if t in tip)
    s.sun_elevation=math.radians(yukseklik); s.sun_rotation=math.radians(yon); s.sun_disc=True; s.sun_intensity=gunes; w.node_tree.links.new(s.outputs[0],b.inputs[0]); b.inputs[1].default_value=guc
def malzeme(ad,koyu,acik,olcek=3,puruz=.85,kabart=.5,ince=22,parlak=None,leke=None):
    "iki tonlu, girintili cikintili gercekci yuzey: tas, toprak, deri, ahsap, siva"
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; n=t.nodes; L=t.links.new; b=n['Principled BSDF']; g=n.new('ShaderNodeTexCoord')
    def gur(s,d=12,r=.6): q=n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=r; L(g.outputs['Object'],q.inputs['Vector']); return q.outputs[0]
    A=gur(olcek); B=gur(olcek*ince,8,.7)
    r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[1].position=.66; e[0].color=(*koyu,1); e[1].color=(*acik,1); L(A,r.inputs[0]); renk=r.outputs[0]
    x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='OVERLAY'; x.inputs[0].default_value=.55; L(renk,x.inputs[6]); L(B,x.inputs[7]); renk=x.outputs[2]
    L(renk,b.inputs['Base Color']); b.inputs['Roughness'].default_value=puruz
    if parlak: b.inputs['Specular IOR Level'].default_value=parlak
    k1=n.new('ShaderNodeBump'); k1.inputs['Strength'].default_value=kabart; k1.inputs['Distance'].default_value=.06/olcek; L(B,k1.inputs['Height'])
    k2=n.new('ShaderNodeBump'); k2.inputs['Strength'].default_value=kabart; k2.inputs['Distance'].default_value=.3/olcek; L(A,k2.inputs['Height']); L(k1.outputs[0],k2.inputs['Normal']); L(k2.outputs[0],b.inputs['Normal'])
    return m
def ag(ad,P,F,m,duz=True):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,p)) for p in P],[],F); me.materials.append(m)
    if duz: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(ad,me); sc.collection.objects.link(o); return o
def izgara(ad,P,m,kapali=False,duz=True):
    "P: [satir][sutun][3]"
    a,b,_=P.shape; F=[(i*b+j,i*b+(j+1)%b,(i+1)*b+(j+1)%b,(i+1)*b+j) for i in range(a-1) for j in range(b if kapali else b-1)]; return ag(ad,P.reshape(-1,3),F,m,duz)
def fbm(P,f=1.,okt=5,k=.5,tohum=0,sirt=False):
    "puruzsuz rastgele alan; P (...,3)"
    q=np.random.default_rng(tohum); T=q.random((32,32,32))*2-1; s=0; a=1; X=P*f+tohum*7.3
    for _ in range(okt):
        i=np.floor(X).astype(int); u=X-i; u=u*u*(3-2*u); v=0
        for dx in(0,1):
            for dy in(0,1):
                for dz in(0,1): v=v+T[(i[...,0]+dx)%32,(i[...,1]+dy)%32,(i[...,2]+dz)%32]*np.where(dx,u[...,0],1-u[...,0])*np.where(dy,u[...,1],1-u[...,1])*np.where(dz,u[...,2],1-u[...,2])
        s=s+a*((.6-2*np.abs(v)) if sirt else v); a*=k; X=X*2.03+5.1
    return s
def boru(yol,r,m,ad='ip',incel=0):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=2; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(yol)-1)
    for i,p in enumerate(yol): s.points[i].co=(*map(float,p),1); s.points[i].radius=1-incel*i/(len(yol)-1)
    c.materials.append(m); o=bpy.data.objects.new(ad,c); sc.collection.objects.link(o); return o
def saplar(yollar,r,m,ad='saman'):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=1
    for y in yollar:
        s=c.splines.new('POLY'); s.points.add(len(y)-1)
        for i,p in enumerate(y): s.points[i].co=(*map(float,p),1); s.points[i].radius=1-.75*i/(len(y)-1)
    c.materials.append(m); o=bpy.data.objects.new(ad,c); sc.collection.objects.link(o); return o
def taslar(n,yer,boy,m,tohum=0):
    "yer(rng)->(x,y,z); farkli 7 tas bicimi dagitir"
    q=np.random.default_rng(tohum); K=[]
    for k in range(7):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; V=np.array([v.co[:] for v in o.data.vertices]); V*=(1+.34*fbm(V,1.1,4,.5,k+3))[:,None]; V=np.sign(V)*np.abs(V)**.86
        o.data.vertices.foreach_set('co',V.ravel()); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(m); K.append(o.data); bpy.data.objects.remove(o)
    for i in range(n):
        o=bpy.data.objects.new('tas',K[i%7]); s=boy(q); o.location=yer(q); o.scale=(s*q.uniform(.8,1.5),s*q.uniform(.8,1.2),s*q.uniform(.45,.85)); o.rotation_euler=(q.normal(0,.2),q.normal(0,.2),q.uniform(0,6.3)); sc.collection.objects.link(o)
def isik(yer,hedef,guc,boy=1,renk=(1,1,1)):
    l=bpy.data.lights.new('i','AREA'); l.energy=guc; l.size=boy; l.color=renk; o=bpy.data.objects.new('i',l); o.location=yer; o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); return o
def kamera(yer,hedef,mm=35,odak=None,f=2.8):
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.location=yer; c.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); c.data.lens=mm; c.data.sensor_fit='VERTICAL' if sc.render.resolution_y>sc.render.resolution_x else 'HORIZONTAL'; c.data.clip_start=.01
    if odak: c.data.dof.use_dof=True; c.data.dof.focus_distance=(Vector(odak)-Vector(yer)).length; c.data.dof.aperture_fstop=f
    return c
def derinlik(yol):
    "her noktanin kameraya uzakligi (metre), tam cozunurluk: hareketli.py bununla resme gercek kamera hareketi verir"
    m=bpy.data.materials.new('derin'); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); e=n.new('ShaderNodeEmission'); k=n.new('ShaderNodeCameraData'); L=m.node_tree.links.new; L(k.outputs['View Z Depth'],e.inputs[1]); L(e.outputs[0],n['Material Output'].inputs[0])
    v=sc.view_layers[0]; c=sc.camera.data; R=sc.render; eski=(c.dof.use_dof,sc.cycles.samples,sc.cycles.use_denoising,sc.cycles.pixel_filter_type,sc.cycles.filter_width,sc.world); gizli=[o for o in sc.objects if o.type=='MESH' and any(q.material and any(d.type=='VOLUME_PRINCIPLED' for d in q.material.node_tree.nodes) for q in o.material_slots)]
    for o in gizli: o.hide_render=True
    v.material_override=m; c.dof.use_dof=False; sc.cycles.samples=1; sc.cycles.use_denoising=False; sc.cycles.filter_width=.01; sc.cycles.sample_clamp_direct=0; w=bpy.data.worlds.new('bos'); w.use_nodes=True; g=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); g.inputs[0].default_value=(1,1,1,1); g.inputs[1].default_value=400; sc.world=w; isk=[o for o in sc.objects if o.type=='LIGHT' and not o.hide_render]
    for o in isk: o.hide_render=True
    R.image_settings.file_format='OPEN_EXR'; R.image_settings.color_mode='RGB'; R.image_settings.color_depth='32'; R.filepath=yol+'.exr'; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(yol+'.exr'); h,w_=im.size[1],im.size[0]; D=np.array(im.pixels[:],np.float32).reshape(h,w_,-1)[::-1,:,0]; np.save(yol,np.clip(D,.05,400))
    v.material_override=None; c.dof.use_dof,sc.cycles.samples,sc.cycles.use_denoising,sc.cycles.pixel_filter_type,sc.cycles.filter_width,sc.world=eski; R.image_settings.file_format='PNG'; R.image_settings.color_depth='8'
    for o in gizli+isk: o.hide_render=False
def ciz(yol,seffaf=False,derinlik=False):
    import os
    bpy.context.view_layer.update()
    if derinlik: globals()['derinlik'](yol.rsplit('.',1)[0]+'.npy')
    if os.environ.get('YALNIZ_DERINLIK'): return
    sc.render.film_transparent=seffaf; sc.render.image_settings.file_format='PNG'; sc.render.filepath=yol; bpy.ops.render.render(write_still=True); print('BITTI',yol)
def magara(kaya,toprak,yan=2.45,agiz=.13,uzun=9,tohum=0):
    "tup biciminde magara + zemin; donen z(x,y) zemin yuksekligi"
    a=np.linspace(0,2*np.pi,260,endpoint=False); y=np.linspace(-3,uzun,230); Y,A=np.meshgrid(y,a,indexing='ij'); R=yan-agiz*np.clip(Y,0,uzun); P=np.stack([R*1.05*np.cos(A),Y,1.35+R*np.sin(A)*.98],-1)
    n=.62*fbm(P,.55,5,.52,2+tohum)+.34*fbm(P,1.2,5,.5,5+tohum,True); P=P+np.stack([np.cos(A),0*A,np.sin(A)],-1)*n[...,None]; P[...,1]+=.35*fbm(P,.8,4,.5,9); izgara('magara',P,kaya,True)
    zem=lambda x,y:.05*fbm(np.stack([x,y,0*x],-1),.9,5,.5,4)+.012*fbm(np.stack([x,y,0*x],-1),7,3,.5,8)+.05*np.maximum(0,np.abs(x)-.9)**2
    gx,gy=np.meshgrid(np.linspace(-3.4,3.4,420),np.linspace(-3,uzun+7,900)); izgara('zemin',np.stack([gx,gy,zem(gx,gy)],-1),toprak); return lambda x,y:float(zem(np.float64(x),np.float64(y)))
def nokta(yer,guc,boy=.1,renk=(1,.45,.13)):
    l=bpy.data.lights.new('n','POINT'); l.energy=guc; l.shadow_soft_size=boy; l.color=renk; o=bpy.data.objects.new('n',l); o.location=yer; sc.collection.objects.link(o); return o
def cevir(prof,m,n=96,ad='kap',bozuk=.006,tohum=1):
    "torna: prof=[(r,z)...] canak comlek"
    a=np.linspace(0,2*np.pi,n,endpoint=False); R,Z=np.array(prof).T; P=np.stack([R[:,None]*np.cos(a),R[:,None]*np.sin(a),np.repeat(Z[:,None],n,1)],-1); q=fbm(P,9,4,.5,tohum); P[...,:2]*=(1+q*bozuk/np.maximum(R,.03)[:,None])[...,None]; return izgara(ad,P,m,True)
def duman(kutu,yogun=6,alev=False,t=0,renk=(.55,.5,.46),r0=.10,acil=.30,hiz=.55,tohum=0):
    "hacimli (volumetric) duman ya da alev; kutu=(x,y,z0,z1,yaricap). t saniye"
    x,y,z0,z1,R=kutu; bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,(z0+z1)/2)); o=bpy.context.object; o.scale=(2*R,2*R,z1-z0); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    m=bpy.data.materials.new('duman'); m.use_nodes=True; T=m.node_tree; n=T.nodes; L=T.links.new; n.remove(n['Principled BSDF']); out=n['Material Output']; v=n.new('ShaderNodeVolumePrincipled'); L(v.outputs[0],out.inputs['Volume'])
    g=n.new('ShaderNodeNewGeometry'); s=n.new('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],s.inputs[0])
    def mt(op,a,b=0,c=0,kis=False):
        q=n.new('ShaderNodeMath'); q.operation=op; q.use_clamp=kis
        for i,e in enumerate((a,b,c)):
            if i<len(q.inputs):
                if isinstance(e,(int,float)): q.inputs[i].default_value=e
                else: L(e,q.inputs[i])
        return q.outputs[0]
    h=mt('SUBTRACT',s.outputs[2],z0)
    def gur(ol,hz,det,ek=0):
        c=n.new('ShaderNodeCombineXYZ'); L(s.outputs[0],c.inputs[0]); L(s.outputs[1],c.inputs[1]); L(mt('SUBTRACT',mt('MULTIPLY',s.outputs[2],.62),t*hz),c.inputs[2]); q=n.new('ShaderNodeTexNoise'); q.noise_dimensions='4D'; q.inputs['Scale'].default_value=ol; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=.58; q.inputs['W'].default_value=t*.35+ek+tohum; L(c.outputs[0],q.inputs['Vector']); return q.outputs[0]
    sal=mt('MULTIPLY',mt('SUBTRACT',gur(1.1 if not alev else 3.,hiz*.5,2,7),.5),mt('MULTIPLY',h,1.5 if not alev else .9)); sal2=mt('MULTIPLY',mt('SUBTRACT',gur(1.3 if not alev else 3.4,hiz*.5,2,31),.5),mt('MULTIPLY',h,1.2 if not alev else .7))
    dx=mt('ADD',mt('SUBTRACT',s.outputs[0],x),sal); dy=mt('ADD',mt('SUBTRACT',s.outputs[1],y),sal2); d=mt('SQRT',mt('ADD',mt('MULTIPLY',dx,dx),mt('MULTIPLY',dy,dy)))
    if alev: gen=mt('MULTIPLY',mt('SUBTRACT',1,mt('DIVIDE',h,z1-z0)),r0)
    else: gen=mt('ADD',r0,mt('MULTIPLY',h,acil))
    ic=mt('SUBTRACT',1,mt('DIVIDE',d,mt('MAXIMUM',gen,.004)),0,True); q=gur(4.2 if not alev else 8,hiz,6)
    if alev:
        yg=mt('MULTIPLY',mt('SUBTRACT',mt('ADD',ic,mt('MULTIPLY',q,.9)),.72,0),3.2,0,True); yg=mt('MULTIPLY',yg,mt('GREATER_THAN',ic,.001)); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(1,.10,.008,1); e[1].color=(1,.62,.20,1); e[1].position=.85; w=e.new(.4); w.color=(1,.27,.03,1); L(yg,r.inputs[0]); L(r.outputs[0],v.inputs['Emission Color']); L(mt('MULTIPLY',yg,yogun),v.inputs['Emission Strength']); v.inputs['Density'].default_value=0
    else:
        kes=mt('MULTIPLY',mt('SUBTRACT',q,.44),3.4,0,True); alt=mt('MULTIPLY',h,3.,0,True); ust=mt('SUBTRACT',1,mt('POWER',mt('DIVIDE',h,z1-z0),2.2),0,True); L(mt('MULTIPLY',mt('MULTIPLY',mt('MULTIPLY',mt('POWER',ic,.8),kes),mt('MULTIPLY',alt,ust)),yogun),v.inputs['Density']); v.inputs['Color'].default_value=(*renk,1); v.inputs['Anisotropy'].default_value=.35
    o.data.materials.clear(); o.data.materials.append(m); return o
