import bpy,sys,math,random
from mathutils import Vector
z,sp,ol=sys.argv[1],int(sys.argv[2]),float(sys.argv[3])
HNG=dict(ada='samoa',ofis='samoa',forum='sezar',tarla='sezar',salon='sezar',kapi='tokat',esagila='tokat',meydan='top',kule='top',demirci='top',lokanta='top',topsp='top')
CIK=f'/home/claude/{HNG[z]}/video/public/{z}.'+('png' if z=='topsp' else 'jpg')
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def M(ad,c,ro=.6,me=0,ns=8,var=.25,bump=.15,bs=60,c2=None,tr=0,al=1,em=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;t=m.node_tree;N=t.nodes;b=N.get('Principled BSDF') or N.new('ShaderNodeBsdfPrincipled')
    o=next((n for n in N if n.type=='OUTPUT_MATERIAL'),None) or N.new('ShaderNodeOutputMaterial');t.links.new(b.outputs[0],o.inputs[0])
    b.inputs['Metallic'].default_value=me;b.inputs['Roughness'].default_value=ro;b.inputs['Alpha'].default_value=al;b.inputs['Transmission Weight'].default_value=tr
    tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=ns;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.62;t.links.new(tc.outputs['Object'],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;c2=c2 or tuple(x*(1-var) for x in c);e[0].position=.32;e[1].position=.68;e[0].color=(*c2,1);e[1].color=(*c,1)
    t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    if em: t.links.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    if bump:
        k=N.new('ShaderNodeTexNoise');k.inputs['Scale'].default_value=bs;k.inputs['Detail'].default_value=6;t.links.new(tc.outputs['Object'],k.inputs['Vector']);u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02;t.links.new(k.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def mesh(ad,V,F,m,duz=True,bev=0):
    d=bpy.data.meshes.new(ad);d.from_pydata(V,[],F);d.update();o=bpy.data.objects.new(ad,d);S.collection.objects.link(o);d.materials.append(m)
    if duz: d.shade_smooth()
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE'
    return o
def kutu(x,y,zz,w,d,h,m,bev=.012):
    V=[(x+a*w/2,y+b*d/2,zz+c*h) for a in(-1,1) for b in(-1,1) for c in(0,1)]
    return mesh('k',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False,bev)
def torna(P,m,x=0,y=0,zz=0,n=128,a0=0,a1=2*math.pi,f=None,duz=True):
    tam=abs(a1-a0-2*math.pi)<1e-6;k=n if tam else n+1;V=[]
    for i in range(k):
        a=a0+(a1-a0)*i/n
        for r,h in P:
            q=r*(f(a,h) if f else 1);V.append((x+q*math.cos(a),y+q*math.sin(a),zz+h))
    L=len(P);F=[(i*L+j,((i+1)%k)*L+j,((i+1)%k)*L+j+1,i*L+j+1) for i in range(n) for j in range(L-1)]
    return mesh('t',V,F,m,duz)
def yum(P,k=6):
    # Catmull-Rom ile yumuşat
    Q=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for s in range(k):
            t=s/k;Q.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3)))
    return Q+[P[-1]]
def boru(pts,r,m):
    c=bpy.data.curves.new('b','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=8;c.use_fill_caps=True;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*p,1);s.points[i].radius=r[i] if isinstance(r,(list,tuple)) else r
    s.use_smooth=True;o=bpy.data.objects.new('b',c);S.collection.objects.link(o);c.materials.append(m);return o
def isik(tip,yer,hedef,g,renk=(1,1,1),boy=1):
    l=bpy.data.lights.new('l',tip);l.energy=g;l.color=renk
    if tip=='AREA': l.size=boy
    if tip=='SUN': l.angle=boy
    o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=yer;o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
def dunya(c,g):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes.get('Background');b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=g;return w
def kamera(yer,hedef,W,H,lens=50,orto=0,sy=0,dof=0):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=yer;o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler();c.lens=lens;c.shift_y=sy;c.sensor_fit='HORIZONTAL'
    if orto: c.type='ORTHO';c.ortho_scale=orto
    if dof: c.dof.use_dof=True;c.dof.focus_distance=dof;c.dof.aperture_fstop=2.0
    r=S.render;r.engine='CYCLES';r.resolution_x=int(W*ol);r.resolution_y=int(H*ol);S.cycles.samples=sp;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.05;S.cycles.use_denoising=True;S.cycles.max_bounces=7
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast';S.view_settings.exposure=-.35;r.image_settings.file_format='JPEG';r.image_settings.quality=94;r.filepath=CIK
bronz=M('bronz',(.72,.42,.13),.24,1,5,.35,.06,45);altin=M('altin',(.95,.62,.20),.2,1,6,.2,.04,60)
mermer=M('mermer',(.80,.73,.62),.32,0,2.2,.1,.05,40,(.56,.51,.44));tas=M('tas',(.70,.64,.53),.8,0,3,.22,.35,30)
su=M('su',(.75,.90,.97),.03,0,4,.05,.12,9,tr=.85)
UP=yum([(0,0),(.20,0),(.215,.03),(.13,.075),(.12,.10),(.26,.20),(.40,.40),(.455,.62),(.43,.82),(.31,.98),(.225,1.05),(.215,1.12),(.27,1.17),(.275,1.20),(.2,1.21)])
def urn(x,y,zz,s=1):
    torna([(r*s,h*s) for r,h in UP],bronz,x,y,zz)
    for h in(.40,.62,.82,1.05): 
        r=min(UP,key=lambda p:abs(p[1]-h) if p[0]>.12 else 9)[0]*s;torna([(r+.016*s*math.cos(a*math.pi/6),h*s+.016*s*math.sin(a*math.pi/6)) for a in range(13)],altin,x,y,zz)
    torna([(q*s,h*s) for q,h in yum([(.285,1.20),(.28,1.225),(.16,1.29),(.05,1.325),(0,1.33)])],altin,x,y,zz)
    # kulplar
    for k in(-1,1): boru([(x+k*(.30+.21*math.sin(t*math.pi/14))*s,y,zz+(1.02-.40*t/14)*s) for t in range(15)],.026*s,altin)
    # kabartma yapraklar
    for i in range(26):
        a=i*2*math.pi/26;boru([(x+(r)*s*math.cos(a),y+r*s*math.sin(a),zz+h*s) for r,h in((.285,.225),(.345,.29),(.385,.35))],[.006*s,.019*s,.003*s],altin)
    # musluk
    boru([(x,y-.36*s,zz+.33*s),(x,y-.47*s,zz+.34*s),(x,y-.54*s,zz+.325*s),(x,y-.565*s,zz+.27*s)],[.04*s,.036*s,.033*s,.036*s],altin);boru([(x,y-.46*s,zz+.34*s),(x,y-.46*s,zz+.44*s)],.016*s,altin);boru([(x-.06*s,y-.46*s,zz+.44*s),(x+.06*s,y-.46*s,zz+.44*s)],.02*s,altin)
def kaide(x,y,w,h):
    kutu(x,y,0,w*1.18,w*1.18,.10,mermer);kutu(x,y,.10,w,w,h-.2,mermer);kutu(x,y,h-.10,w*1.16,w*1.16,.10,mermer);kutu(x,y-w*.502,.22,w*.72,.02,h-.45,mermer,.008)
def tekne(x,y,zz,s=1):
    torna([(r*s,h*s) for r,h in yum([(0,.02),(.13,.0),(.16,.03),(.09,.09),(.10,.14),(.30,.24),(.37,.34),(.385,.36),(.36,.365),(.29,.27),(.12,.19),(0,.18)])],mermer,x,y,zz)
    torna([(0,.31*s),(.325*s,.31*s)],su,x,y,zz)
def sutun(x,y,r,h):
    kutu(x,y,0,r*2.7,r*2.7,.14,mermer);torna(yum([(r*1.3,.14),(r*1.32,.19),(r*1.1,.24),(r*1.2,.29),(r*1.02,.34)]),mermer,x,y)
    torna([(r*(1-.14*i/20),.34+(h-.74)*i/20) for i in range(21)],mermer,x,y,n=240,f=lambda a,_:1-.075*abs(math.sin(a*10))**.6)
    torna(yum([(r*.88,h-.42),(r*.95,h-.36),(r*1.25,h-.20),(r*1.3,h-.16)]),mermer,x,y);kutu(x,y,h-.17,r*2.9,r*2.9,.17,mermer)
