import bpy, bmesh, math, random, sys, os
import numpy as np
from mathutils import Vector, Matrix, noise
from math import sin,cos,pi,radians as rad
random.seed(7); R=random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection
# ---------- malzeme
def mat(ad,col,rough=.6,metal=0,em=None,ems=0,nz=0,nsc=8,bump=0,bsc=30,col2=None,sheen=0,sss=0,trans=0,wave=None):
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; b=N.get('Principled BSDF')
    if b is None:
        N.clear(); b=N.new('ShaderNodeBsdfPrincipled'); o=N.new('ShaderNodeOutputMaterial'); L.new(b.outputs[0],o.inputs[0])
    c=(*col,1); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=ems
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.3,.12,.05)
    tc=N.new('ShaderNodeTexCoord')
    if nz or col2:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=nsc; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.62
        mp=N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs['Vector'])
        if wave: mp.inputs['Scale'].default_value=wave
        r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.68
        c2=col2 or tuple(x*(1-nz) for x in col); r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=c
        L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    if bump:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bsc; n.inputs['Detail'].default_value=8
        mp=N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs['Vector'])
        if wave: mp.inputs['Scale'].default_value=wave
        u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.05
        L.new(n.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal'])
    return m
WOOD=mat('ahsap',(.42,.2,.075),.55,nsc=5,col2=(.17,.07,.025),bump=.5,bsc=10,wave=(1,1,7))
WOODX=mat('ahsapx',(.36,.13,.045),.5,nsc=5,col2=(.14,.045,.016),bump=.5,bsc=10,wave=(.8,8,8))
MASA=mat('masa',(.13,.055,.025),.38,nsc=2.2,col2=(.045,.018,.01),bump=.25,bsc=5,wave=(.35,5,5))
SAND=mat('kum',(.78,.52,.26),.95,nsc=2.5,col2=(.55,.33,.15),bump=.5,bsc=22)
SANDS=mat('kumtasi',(.93,.76,.47),.9,nsc=3,col2=(.74,.54,.3),bump=.6,bsc=14)
MARB=mat('mermer',(.88,.83,.74),.55,nsc=3,col2=(.62,.55,.46),bump=.35,bsc=14)
ROCK=mat('kaya',(.17,.19,.24),.92,nsc=2.2,col2=(.06,.07,.1),bump=.9,bsc=7)
STONE=mat('tas',(.36,.37,.43),.85,nsc=5,col2=(.19,.2,.26),bump=.8,bsc=16)
ROOF=mat('cati',(.12,.16,.36),.55,nsc=9,col2=(.05,.07,.2),bump=.6,bsc=18)
WIN=mat('pencere',(1,.6,.2),em=(1,.4,.07),ems=3.2)
GOLD=mat('altin',(1,.64,.2),.24,1,bump=.08,bsc=20)
CURT=mat('perde',(.62,.02,.03),.78,sheen=.6,nsc=4,col2=(.4,.01,.02),bump=.12,bsc=60)
LEATH=mat('deri',(.33,.035,.03),.45,nsc=6,col2=(.16,.012,.014),bump=.5,bsc=50)
BLACK=mat('siyah',(.015,.016,.022),.4,.4)
LAMP=mat('fener',(1,.75,.4),em=(1,.45,.1),ems=4.5)
SKIN=mat('ten',(.86,.58,.43),.5,sss=.12)
COAT=mat('palto',(.035,.05,.11),.8,sheen=.4)
DRESS=mat('elbise',(.8,.35,.02),.6,sheen=.5)
HAIR=mat('sac',(.035,.015,.008),.35)
PALM=mat('palmiye',(.13,.3,.06),.6,nz=.5)
GRASS=mat('yosun',(.1,.17,.07),.95,nz=.5,bump=.5)
MOON=mat('ay',(1,.9,.68),em=(1,.72,.34),ems=.62,nsc=1.6,col2=(.6,.5,.35))
SPARK=mat('kivilcim',(1,.7,.3),em=(1,.5,.12),ems=9)
WAX=mat('mum',(.93,.82,.62),.4,sss=.5)
FLAME=mat('alev',(1,.6,.2),em=(1,.42,.07),ems=9)
def add(ad,v,f,m,smooth=True,loc=(0,0,0),rot=(0,0,0),sc=1,par=None):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(x) for x in v],[],f); me.update()
    o=bpy.data.objects.new(ad,me); C.objects.link(o); me.materials.append(m)
    if smooth: me.shade_smooth()
    o.location=loc; o.rotation_euler=rot; o.scale=(sc,)*3 if not hasattr(sc,'__len__') else sc
    if par: o.parent=par
    return o
def emp(loc=(0,0,0),rot=(0,0,0),sc=1):
    e=bpy.data.objects.new('g',None); C.objects.link(e); e.location=loc; e.rotation_euler=rot; e.scale=(sc,)*3; return e
def mod(o,t,**k):
    m=o.modifiers.new(t,t)
    for a,b in k.items(): setattr(m,a,b)
    return m
def box(x,y,z,sx,sy,sz,m,rot=(0,0,0),bev=.03,par=None):
    v=[(a*sx/2,b*sy/2,c*sz/2) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=add('kutu',v,f,m,False,(x,y,z),rot,par=par)
    if bev: mod(o,'BEVEL',width=bev,segments=2)
    return o
def lathe(prof,m,loc=(0,0,0),rot=(0,0,0),n=40,sc=1,par=None,smooth=True,rf=None):
    v=[];f=[]
    for r,z in prof:
        for i in range(n):
            a=2*pi*i/n; q=r*(rf(a,z) if rf else 1); v.append((q*cos(a),q*sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): a=j*n+i;b=j*n+(i+1)%n; f.append((a,b,b+n,a+n))
    f.append(tuple(range(n))[::-1]); f.append(tuple((len(prof)-1)*n+i for i in range(n)))
    o=add('torna',v,f,m,smooth,loc,rot,sc,par)
    if smooth:
        try: o.data.set_sharp_from_angle(angle=rad(40))
        except Exception: pass
    return o
def sph(r,m,loc,sc=(1,1,1),rot=(0,0,0),par=None,n=20):
    return lathe([(max(.0005,r*sin(pi*i/n)),-r*cos(pi*i/n)) for i in range(n+1)],m,loc,rot,n=28,sc=sc,par=par)
def tube(pts,rs,m,par=None,n=12):
    v=[];f=[];P=[Vector(p) for p in pts]
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=d.orthogonal().normalized() if i==0 else (a-d*a.dot(d)).normalized(); b=d.cross(a); r=rs[i] if hasattr(rs,'__len__') else rs
        for k in range(n): t=2*pi*k/n; v.append(p+(a*cos(t)+b*sin(t))*r)
    for i in range(len(P)-1):
        for k in range(n): q=i*n+k;w=i*n+(k+1)%n; f.append((q,w,w+n,q+n))
    f.append(tuple(range(n))[::-1]); f.append(tuple((len(P)-1)*n+k for k in range(n)))
    return add('boru',v,f,m,True,par=par)
def grid(nx,ny,fn,m,smooth=True,**k):
    v=[fn(i/(nx-1),j/(ny-1)) for j in range(ny) for i in range(nx)]
    f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    return add('izgara',v,f,m,smooth,**k)
def nz(x,y,z=0,o=5): return noise.fractal(Vector((x,y,z)),1.0,2.0,o)
def light(t,loc,e,col,size=1,tgt=None,**k):
    d=bpy.data.lights.new('i',t); d.energy=e; d.color=col
    if t=='AREA': d.size=size
    elif t!='SUN': d.shadow_soft_size=size
    for a,b in k.items(): setattr(d,a,b)
    o=bpy.data.objects.new('i',d); C.objects.link(o); o.location=loc
    if tgt is not None: o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
# ---------- kitap
PW,PD=6.2,4.6   # sayfa genisligi, yari derinligi
def zs(x):
    u=min(abs(x)/PW,1); return .34+.5*sin(pi*u**.55)*(1-.25*u)
from PIL import Image, ImageDraw, ImageFilter
def sayfa_doku():
    W,H=2400,1800; im=Image.new('RGB',(W,H),(236,214,172)); d=ImageDraw.Draw(im); r=random.Random(3)
    for s in(0,1):
        x0=130+s*1200; x1=x0+940
        for y in range(120,1690,34):
            x=x0+(60 if r.random()<.12 else 0); e=x1 if r.random()>.14 else x0+r.randint(300,800)
            while x<e:
                w=r.randint(18,84); 
                # okunmayan satir izi
                d.rounded_rectangle((x,y,min(x+w,e),y+9),4,fill=(96,70,48)); x+=w+13
    im=im.filter(ImageFilter.GaussianBlur(1.6)); a=np.asarray(im).astype(np.float32); g=np.random.default_rng(1)
    n=np.asarray(Image.fromarray((g.random((30,40))*255).astype('uint8')).resize((W,H),3)).astype(np.float32)/255
    a*=(.86+.18*n)[...,None]; im=Image.fromarray(a.clip(0,255).astype('uint8')); im.save('/home/claude/sayfa/sayfa.png')
sayfa_doku()
PAGE=mat('sayfa',(.9,.8,.62),.8); t=PAGE.node_tree; ti=t.nodes.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load('/home/claude/sayfa/sayfa.png'); t.links.new(ti.outputs[0],[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Base Color'])
EDGE=mat('kenar',(.86,.74,.54),.85,nsc=6,col2=(.5,.36,.2),bump=.6,bsc=6,wave=(.4,.4,22))
def kitap(g=None):
    nx=121; o=grid(nx,24,lambda u,v:((u*2-1)*PW,(v*2-1)*PD,zs((u*2-1)*PW)),PAGE,par=g)
    uv=o.data.uv_layers.new(name='uv')
    for l in o.data.loops:
        c=o.data.vertices[l.vertex_index].co; uv.data[l.index].uv=((c.x/PW+1)/2,(c.y/PD+1)/2)
    for s in(-1,1): grid(nx,2,lambda u,v,s=s:((u*2-1)*PW,s*PD,.12+(zs((u*2-1)*PW)-.12)*v),EDGE,par=g)
    for s in(-1,1): grid(2,24,lambda u,v,s=s:(s*PW,(v*2-1)*PD,.12+(zs(PW)-.12)*u),EDGE,par=g)
    box(0,0,.05,PW*2+.5,PD*2+.5,.12,LEATH,bev=.05,par=g)
    for sx in(-1,1):
        for sy in(-1,1): box(sx*(PW+.02),sy*(PD+.02),.06,.7,.7,.17,GOLD,bev=.05,par=g)
    # kalkan sayfalar
    for k,(s,h) in enumerate(((-1,1.0),(1,.8),(1,1.5))):
        grid(30,12,lambda u,v,s=s,h=h:(s*u*PW*.97,(v*2-1)*PD*.985,zs(u*PW)+h*.22*sin(pi*u*.9)*u+h*.28*u**3),mat('sy%d'%k,(.92,.82,.63),.8),par=g) if 0 else None
    # ayrac
    grid(6,40,lambda u,v:(.35+u*.45+.12*sin(v*5),-PD-.0-v*1.6+.05,(.37 if v<.02 else max(.03,.36-v*1.1))+.02*sin(v*9)),CURT,par=g)
# ---------- tarih
def truva(g):
    b=WOODX
    v=[];f=[]
    def ring(cx,cz,ry,rz,n=16): return [(cx,ry*cos(2*pi*i/n)*(1),cz+rz*sin(2*pi*i/n)) for i in range(n)]
    # govde tahtalari
    secs=[(-1.15,2.0,.3,.34),(-1.0,2.0,.52,.58),(-.5,1.95,.6,.64),(.2,1.95,.58,.62),(.8,2.05,.58,.68),(1.08,2.12,.42,.56),(1.2,2.15,.2,.3)]
    n=14
    for i in range(n):  # her tahta ayri
        a0=2*pi*i/n+.02;a1=2*pi*(i+1)/n-.02; vv=[]
        for s in secs:
            for a in(a0,a1): vv.append((s[0],s[2]*cos(a),s[1]+s[3]*sin(a)))
        ff=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(len(secs)-1)]
        o=add('tahta',vv,ff,b,False,par=g); mod(o,'SOLIDIFY',thickness=.07,offset=0); mod(o,'BEVEL',width=.015,segments=2)
    sph(1,mat('ic',(.05,.02,.01)),(0,0,1.98),(1.08,.5,.55),par=g)
    for x in(-.62,.28,.85): lathe([(.62,-.05),(.66,-.05),(.66,.05),(.62,.05)],WOOD,(x,0,2.0),(0,pi/2,0),sc=(1.05,.96,1),par=g)
    for x,s in((-.8,1),(.8,-1)):
        for y in(-.36,.36):
            tube([(x,y,1.75),(x+.08*s,y,1.1),(x-.02*s,y,.55)],[.2,.13,.1],b,g,4)
            box(x,y,.5,.28,.24,.16,WOOD,par=g)
    # boyun, bas
    P=[(.85,0,2.35),(1.2,0,2.85),(1.42,0,3.35),(1.5,0,3.7)]
    tube(P,[.5,.38,.3,.25],b,g,8)
    tube([(1.38,0,3.72),(1.75,0,3.55),(2.12,0,3.2),(2.25,0,3.06)],[.25,.24,.17,.14],b,g,8)
    for y in(-.12,.12): tube([(1.38,y,3.88),(1.36,y*1.2,4.02),(1.4,y*1.3,4.17)],[.075,.06,.01],WOOD,g,8)
    for y in(-1,1): sph(.05,GOLD,(1.72,y*.215,3.66),par=g)
    for i in range(11):  # yele
        u=i/10; x=.62+.68*u**.9; z=2.75+1.2*u; box(x,0,z,.32,.09,.13,WOOD,(0,-.75,0),.02,g)
    tube([(-1.1,0,2.25),(-1.45,0,2.2),(-1.6,0,1.7),(-1.55,0,1.25)],[.09,.15,.13,.03],WOOD,g,8)
    box(0,0,.36,2.9,1.25,.16,WOODX,par=g)
    for x in(-1.05,1.05):
        for y in(-.72,.72):
            lathe([(.05,-.07),(.34,-.07),(.36,-.04),(.36,.04),(.34,.07),(.05,.07)],WOOD,(x,y,.32),(pi/2,0,0),par=g); lathe([(.09,-.1),(.09,.1)],GOLD,(x,y,.32),(pi/2,0,0),par=g)
def piramit(x,y,z,w,g):
    n=17
    for i in range(n):
        s=w*(1-i/n); h=w*(.95 if w>3 else .8)/n; k=max(1,int(s/.34)); box(x,y,z+h*(i+.5),s,s,h*.97,SANDS,bev=.02,par=g)
def sutun(x,y,z,h,g,rot=(0,0,0),kirik=False):
    e=emp((x,y,z),rot); e.parent=g
    box(0,0,.06,.62,.62,.12,MARB,par=e); fl=lambda a,zz:1-.07*abs(sin(a*8))
    if kirik:
        o=lathe([(.25,.1),(.24,h*.5),(.235,h)],MARB,n=64,rf=fl,par=e)
        for v in o.data.vertices:
            if v.co.z>h*.9: v.co.z+=.35*nz(v.co.x*4,v.co.y*4,3)+.25*v.co.x
    else:
        lathe([(.25,.1),(.24,h*.5),(.21,h)],MARB,n=64,rf=fl,par=e); lathe([(.22,h),(.31,h+.1),(.31,h+.14)],MARB,par=e); box(0,0,h+.2,.66,.66,.13,MARB,par=e)
def palmiye(x,y,z,h,g):
    P=[(x+.25*(i/8)**2,y,z+h*i/8) for i in range(9)]; tube(P,[.11-.05*i/8 for i in range(9)],WOOD,g,8); T=Vector(P[-1])
    for k in range(11):
        a=2*pi*k/11+R.random()*.3; L_=1.0+.25*R.random(); d=Vector((cos(a),sin(a),0)); q=Vector((-sin(a),cos(a),0))
        grid(3,12,lambda u,v,d=d,q=q,L_=L_:tuple(T+d*(L_*v)+Vector((0,0,.42*sin(v*2.2)-.85*v*v))+q*((u-.5)*.26*sin(pi*min(1,v*.95+.05)))+Vector((0,0,-abs(u-.5)*.14))),PALM,par=g)
def tarih():
    g=emp((-3.55,.15,0))
    def tz(x,y):
        r=math.hypot(x/2.75,y/3.1); k=max(0,1-r**2.6); return k*(.42+.28*nz(x*.55,y*.55,1)+.09*sin(x*3+2.2*nz(x,y)))+(-.08 if r>.97 else 0)
    def fn(u,v):
        x=(u*2-1)*2.8;y=(v*2-1)*3.2; return (x,y,zs(x-3.55)+tz(x,y)-.02)
    grid(110,120,fn,SAND,par=g); H=lambda x,y:zs(x-3.55)+tz(x,y)
    piramit(.12,2.3,H(.12,2.3)-.2,4.1,g); piramit(-2.2,2.7,H(-2.2,2.7)-.2,2.3,g)
    t=emp((.45,-1.15,H(.45,-1.15)-.06),(0,0,rad(200)),.8); t.parent=g; truva(t)
    sutun(-2.1,-.55,H(-2.1,-.55)-.05,2.0,g); sutun(-1.75,-1.5,H(-1.75,-1.5)-.05,1.0,g,kirik=True)
    for k in range(3): lathe([(.23,0),(.23,.42)],MARB,(-1.35+.1*k,-2.25+.35*k,H(-1.2,-2.1)+.18),(pi/2,0,.5+k*.8),n=48,rf=lambda a,z:1-.07*abs(sin(a*8)),par=g) if k<2 else None
    palmiye(1.95,.5,H(1.95,.5)-.05,1.75,g); palmiye(-2.35,.55,H(-2.35,.55)-.05,1.5,g)
    for k in range(40):
        x=R.uniform(-2.3,2.3);y=R.uniform(-2.7,2.4); r=R.uniform(.03,.1); sph(r,SANDS,(x,y,H(x,y)),(1,1.2,.7),par=g,n=6)
# ---------- kitap dunyasi: sato
def kule(x,y,z,r,h,g,cati=True):
    lathe([(r*1.12,0),(r*1.02,.3),(r,.5),(r,h),(r*1.2,h+.14),(r*1.2,h+.34)],STONE,(x,y,z),par=g,n=36)
    for k in range(10):
        a=2*pi*k/10; box(x+r*1.12*cos(a),y+r*1.12*sin(a),z+h+.42,.13,.13,.18,STONE,(0,0,a),.01,g)
    if cati: lathe([(r*1.12,0),(r*.62,.55),(r*.26,1.15),(.012,1.95*max(.8,r/.4))],ROOF,(x,y,z+h+.32),par=g,n=28); lathe([(.012,0),(.012,.35)],GOLD,(x,y,z+h+.3+1.93*max(.8,r/.4)),par=g,n=6); grid(6,4,lambda u,v:(x+u*.38,y+.05*sin(u*6),z+h+.62+1.93*max(.8,r/.4)-v*.2*(1-u*.6)-.0),CURT,par=g)
    for zz,a in((h*.8,-1.9),(h*.52,-1.25),(h*.8,-1.1),(h*.3,-1.75)):
        e=emp((x+(r+.0)*cos(a),y+(r+.0)*sin(a),z+zz),(0,0,a)); e.parent=g; box(0,0,0,.05,.11,.24,WIN,bev=0,par=e); lathe([(.055,-.025),(.055,.025)],WIN,(0,0,.12),(0,pi/2,0),n=16,par=e); box(0,0,-.15,.09,.17,.04,STONE,bev=.01,par=e)
def sato():
    g=emp((.15,2.3,.3))
    def hz(x,y):
        r=math.hypot(x/2.5,y/2.1); k=max(0,1-r); return (2.15*(1-math.exp(-k*3.1))/(1-math.exp(-3.1))*(1+.0)+.95*k*nz(x*1.3,y*1.3,4)*(1-k*.8) - (.2 if r>=1 else 0))
    o=grid(110,100,lambda u,v:((u*2-1)*2.6,(v*2-1)*2.2,hz((u*2-1)*2.6,(v*2-1)*2.2)),ROCK,par=g)
    z=1.62
    kule(0,.35,z+.2,.46,2.55,g); kule(-.85,.0,z-.1,.34,1.85,g); kule(.9,.1,z-.05,.36,2.2,g); kule(-.42,-.55,z-.15,.24,1.1,g); kule(.5,-.55,z-.15,.24,1.15,g); kule(1.42,.45,z-.75,.27,1.5,g); kule(-1.4,.35,z-.7,.27,1.35,g)
    box(0,-.35,z+.5,1.5,.5,1.3,STONE,par=g); box(-.45,.15,z+.55,1.1,.7,1.5,STONE,par=g); box(.5,.2,z+.6,1.1,.7,1.6,STONE,par=g)
    for i in range(8): box(-.62+i*.18,-.6,z+1.22,.1,.1,.16,STONE,bev=.01,par=g)
    box(.03,-.615,z+.2,.34,.06,.55,WOODX,bev=.01,par=g); lathe([(.17,-.03),(.17,.03)],WOODX,(.03,-.615,z+.47),(pi/2,0,0),par=g)
    for x in(-.33,.38): box(x,-.62,z+.75,.1,.04,.24,WIN,bev=0,par=g)
    # patika
    for i in range(26):
        u=i/25; x=.03+.75*sin(u*5.2)*u**.7; y=-.62-1.35*u; box(x,y,hz(x,y)+.02,.3,.12,.07,STONE,(0,0,R.uniform(-.3,.3)),.02,g)
    for k in range(26):
        x=R.uniform(-2,2);y=R.uniform(-1.7,.2)
        if abs(x)<.6: continue
        h=R.uniform(.35,.65); zz=hz(x,y)
        if zz<.15: continue
        for j in range(3): lathe([(h*.3*(1-j*.22),0),(.01,h*.55)],PINE,(x,y,zz+h*(.12+j*.27)),par=g,n=9)
PINE=mat('cam',(.03,.085,.06),.9,nz=.5,bump=.6,bsc=30)
# ---------- drama
def perde(x0,x1,z0,z1,y,g,yon):
    def fn(u,v):
        zz=z0+(z1-z0)*v; ac=1-.52*math.exp(-((v-.36)/.24)**2)*1.0
        if v<.36: ac=.48+.2*((.36-v)/.36)
        xx=x0+(x1-x0)*u*ac if yon>0 else x1-(x1-x0)*u*ac
        return (xx,y+.13*sin(u*26+1.2*sin(v*3))*(.6+.4*u),zz)
    o=grid(140,50,fn,CURT,par=g); mod(o,'SOLIDIFY',thickness=.03)
    zz=z0+(z1-z0)*.36; w=(x1-x0)*.48; cx=x0+w/2 if yon>0 else x1-w/2
    pts=[(cx+w*.56*cos(a),y-.0+.24*sin(a),zz+.03) for a in np.linspace(0,2*pi,24)]; tube(pts,.045,GOLD,g,8)
    lathe([(.02,0),(.09,-.04),(.05,-.1),(.1,-.34)],GOLD,(cx+(w*.4 if yon>0 else -w*.4),y-.24,zz),par=g)
def maske(loc,rot,sc,mutlu,g):
    n=90; V={};v=[];f=[]
    def p(u,w):
        x=(u*2-1);y=(w*2-1); r=math.hypot(x,y)
        # kareyi diske tasi
        m=max(abs(x),abs(y)); k=(m/r if r>1e-6 else 1); x*=k;y*=k
        ww=.78*(1-.18*max(0,-y)**1.5) ; X=x*ww; Y=y*1.02
        r2=min(1,x*x+y*y); z=.52*math.sqrt(max(0,1-r2*.97))
        z+=.2*math.exp(-((X/.1)**2+((Y+.02)/.24)**2))+.05*math.exp(-((X/.16)**2+((Y+.2)/.1)**2))
        for s in(-1,1):
            z+=.08*math.exp(-(((X-s*.36)/.16)**2+((Y+.22-(.05 if mutlu else -.02))/.15)**2)); bY=.42+(.05-.25*(abs(X)-.3)**2*4 if mutlu else .16-.42*abs(X)); z+=.085*math.exp(-((Y-bY)/.05)**2)*math.exp(-(((X-s*.32)/.2)**2))
        return X,Y,z
    P=[[p(i/n,j/n) for i in range(n+1)] for j in range(n+1)]
    for j in range(n+1):
        for i in range(n+1): v.append(P[j][i])
    def delik(X,Y):
        for s in(-1,1):
            xx=(X-s*.31)/.17; yy=(Y-.2-(.07*(1-xx*xx) if mutlu else -.05*(xx*s)))/.075
            if xx*xx+yy*yy<1: return True
        c=(-.42+.95*X*X) if mutlu else (-.4-.95*X*X); wd=.36 if mutlu else .32
        h=.11*math.sqrt(max(0,1-(X/wd)**2)); return abs(X)<wd and abs(Y-c)<h
    for j in range(n):
        for i in range(n):
            a=j*(n+1)+i; q=[a,a+1,a+n+2,a+n+1]; X=sum(v[t][0] for t in q)/4;Y=sum(v[t][1] for t in q)/4
            if not delik(X,Y): f.append(tuple(q))
    o=add('maske',v,f,GOLD,True,loc,rot,sc,g); mod(o,'SMOOTH',factor=.5,iterations=3); mod(o,'SOLIDIFY',thickness=.06); mod(o,'SUBSURF',levels=1,render_levels=1)
    return o
def kisi(x,y,z,rz,g,kadin):
    e=emp((x,y,z),(0,0,rz),1.0); e.parent=g   # onu -y
    if kadin:
        lathe([(.42,0),(.4,.05),(.29,.45),(.2,.8),(.13,1.02),(.125,1.1),(.165,1.3),(.15,1.42),(.06,1.5)],DRESS,par=e,n=72,rf=lambda a,zz:1+.09*sin(a*11)*max(0,1-zz/1.0),sc=(1,.82,1))
        for s in(-1,1): tube([(s*.16,0,1.42),(s*.23,-.02,1.2),(s*.17,-.17,1.05),(s*.03,-.2,1.12)],[.05,.045,.036,.035],SKIN,e); 
        lathe([(.05,1.45),(.045,1.6)],SKIN,par=e); sph(.135,SKIN,(0,-.01,1.72),(.88,.95,1.12),par=e); sph(.155,HAIR,(0,.035,1.76),(.95,.95,1.08),par=e)
        tube([(0,.1,1.8),(0,.16,1.6),(.02,.17,1.35),(.03,.14,1.12)],[.13,.14,.11,.03],HAIR,e)
    else:
        for s in(-1,1): tube([(s*.09,0,.03),(s*.09,0,.5),(s*.08,0,.9)],[.07,.085,.1],BLACK,e); sph(.09,BLACK,(s*.09,-.06,.05),(.8,1.5,.6),par=e)
        lathe([(.27,.5),(.24,.8),(.2,1.1),(.25,1.4),(.24,1.5),(.08,1.58)],COAT,par=e,n=40,sc=(1,.68,1))
        for s in(-1,1): tube([(s*.23,0,1.5),(s*.31,.02,1.2),(s*.28,-.04,.92)],[.085,.075,.06],COAT,e); sph(.055,SKIN,(s*.28,-.05,.85),par=e)
        lathe([(.06,1.5),(.055,1.68)],SKIN,par=e); sph(.145,SKIN,(0,-.01,1.8),(.88,.95,1.12),par=e); sph(.155,HAIR,(0,.03,1.83),(.93,.95,1.05),par=e); lathe([(.12,1.5),(.1,1.6)],COAT,par=e)
        lathe([(.29,0),(.29,.025),(.165,.035),(.16,.17),(.13,.2),(.02,.19)],BLACK,(0,.0,1.9),(rad(6),0,0),par=e)
def drama():
    g=emp((3.6,.1,0)); z=.78
    lathe([(2.45,0),(2.45,.34),(2.36,.4),(2.36,.46)],WOOD,(0,.1,z-.42),par=g,n=80,sc=(1.02,1.08,1)); 
    for k in range(17):
        x=-2.24+k*.28; hw=math.sqrt(max(0,2.33**2-x*x))*1.07; box(x,.1,z+.05,.265,hw*2,.05,WOODY,bev=.008,par=g)
    lathe([(2.47,0),(2.5,.03),(2.5,.08),(2.47,.11)],GOLD,(0,.1,z-.1),par=g,n=80,sc=(1.02,1.08,1))
    for k in range(13):
        a=-pi/2+(k-6)*.2; sph(.06,LAMP,(2.52*cos(a),.1+2.66*sin(a),z-.02),par=g,n=8)
    y=1.15; zt=z+4.1
    for s in(-1,1):
        lathe([(.19,0),(.19,.18),(.13,.26),(.115,2),(.115,3.75),(.17,3.9),(.2,4.0)],GOLD,(s*2.1,y,z+.05),par=g,rf=lambda a,zz:1-.05*abs(sin(a*7)))
    perde(-2.05,-.1,z+.08,zt,y+.16,g,1); perde(.1,2.05,z+.08,zt,y+.16,g,-1)
    grid(80,30,lambda u,v:((u*2-1)*2.05,y+.75+.06*sin(u*50),z+.08+v*4.0),BACK,par=g)
    for s in range(4):
        x0=-2.05+s*1.025; o=grid(40,16,lambda u,v,x0=x0:(x0+u*1.025,y-.05-.13*sin(v*7)*sin(pi*u)-.08*sin(pi*u),zt+.05-v*(.34+.5*sin(pi*u))),CURT,par=g); mod(o,'SOLIDIFY',thickness=.03)
        tube([(x0+u*1.025,y-.1-.1*sin(pi*u),zt+.05-(.34+.5*sin(pi*u))) for u in np.linspace(0,1,20)],.035,GOLD,g,6)
    box(0,y,zt+.14,4.7,.42,.24,GOLD,bev=.06,par=g)
    for s in(-1,1): sph(.17,GOLD,(s*2.2,y,zt+.42),par=g)
    maske((-.42,y-.28,zt+.62),(pi/2-.12,.24,.12),.62,True,g); maske((.46,y-.42,zt+.45),(pi/2-.12,-.26,-.12),.58,False,g)
    # sokak feneri + bank
    f=emp((.12,.35,z+.07)); f.parent=g
    lathe([(.17,0),(.17,.08),(.09,.2),(.05,.32),(.04,2.05),(.07,2.1),(.04,2.18)],BLACK,par=f); lathe([(.09,2.18),(.17,2.5)],LAMP,par=f,n=6,smooth=False); lathe([(.21,2.5),(.05,2.68),(.015,2.8)],BLACK,par=f,n=6,smooth=False)
    kisi(-.78,-.55,z+.07,rad(38),g,True); kisi(.95,-.5,z+.07,rad(-62),g,False)
    for k in range(34):  # gul yapraklari
        a=R.random()*6.28; r=2.1*math.sqrt(R.random()); sph(.05,CURT,(r*cos(a),r*sin(a)-.2,z+.09),(1,.7,.2),(0,0,a),g,5)
    return g,z
WOODY=mat('sahne',(.5,.25,.1),.4,nsc=5,col2=(.27,.12,.045),bump=.3,bsc=8,wave=(6,.6,6))
BACK=mat('fon',(.02,.035,.12),.95)
# ---------- ortam
def ucusan(n=9):
    for k in range(n):
        x=R.uniform(-5.6,5.6); y=R.uniform(.5,3.2); z=R.uniform(4.6,7.4)
        x=(-5.4,-4.3,-3.0,-6.3,6.4,5.6,-5.2,1.35,-2.6)[k]; z=(5.6,6.7,5.4,6.9,6.9,7.7,8.0,8.3,8.2)[k]
        e=emp((x,y,z),(R.uniform(-.7,.7)+1,R.uniform(-.8,.8),R.uniform(0,6))); s=R.uniform(.55,.85)
        o=grid(14,10,lambda u,v,s=s,k=k:((u-.5)*s,(v-.5)*s*1.35,.16*s*sin(u*3.5+k)+.1*s*sin(v*3+k)),PAGE,par=e); uv=o.data.uv_layers.new(name='uv')
        for l in o.data.loops: c=o.data.vertices[l.vertex_index].co; uv.data[l.index].uv=(.06+.4*(c.x/s+.5),.05+.9*(c.y/s/1.35+.5))
def kivilcim(n=130):
    for k in range(n):
        x=R.gauss(0,3.4);y=R.uniform(-3.5,3.5);z=.9+R.random()**1.4*7; sph(R.uniform(.008,.024),SPARK,(x,y,z),n=5)
def eskikitap(x,y,z,w,d,h,rz,col,ayakta=False,rx=0):
    m=mat('ek',col,.5,nsc=5,nz=.5,bump=.5,bsc=40); e=emp((x,y,z),(rx,0,rz)); box(0,0,h*.05,w,d,h*.1,m,par=e);box(0,0,h*.95,w,d,h*.1,m,par=e);box(.06,0,h/2,w-.2,d-.18,h*.82,EDGE,bev=0,par=e); lathe([(h/2,-d/2),(h/2,d/2)],m,(-w/2+.02,0,h/2),(pi/2,0,0),sc=(.35,1,1),par=e)
    for q in(-.32,-.1,.1,.32): lathe([(h/2*1.04,-.03),(h/2*1.04,.03)],GOLD,(-w/2+.02,q*d,h/2),(pi/2,0,0),sc=(.37,1,1),par=e)
def mum(x,y,z,h):
    lathe([(.75,0),(.8,.06),(.72,.12),(.36,.14),(.34,.26)],GOLD,(x,y,z)); lathe([(.29,.2),(.28,h-.05),(.24,h),(.05,h-.05)],WAX,(x,y,z),rf=lambda a,zz:1+.05*sin(a*5+zz*3)); lathe([(.018,h-.06),(.014,h+.12)],BLACK,(x,y,z),n=6)
    lathe([(.01,0),(.075,.1),(.085,.2),(.04,.4),(.004,.6)],FLAME,(x,y,z+h+.06)); light('POINT',(x,y-.0,z+h+.4),190,(1,.55,.2),.12)
def ortam():
    grid(2,2,lambda u,v:((u-.5)*70,-14+v*46,0),MASA)
    cols=[(.3,.05,.04),(.04,.08,.24),(.05,.17,.12),(.34,.2,.06),(.17,.05,.17),(.4,.3,.18),(.05,.05,.07)]
    ms=[mat('raf%d'%i,c,.55,nz=.4,nsc=3) for i,c in enumerate(cols)]
    for r_ in range(7):
        z=-2+r_*3.1; box(0,18,z,64,3.0,.28,WOODX,bev=0); x=-31
        while x<31:
            w=R.uniform(.35,.85);h=R.uniform(1.8,2.6); box(x+w/2,17.6,z+.14+h/2,w*.95,2,h,R.choice(ms),(0,R.choice((0,0,0,0,.09)),0),0)
            if R.random()<.5: box(x+w/2,16.58,z+.14+h*.75,w*.9,.03,.12,GOLD,bev=0)
            x+=w
            if R.random()<.04:
                sph(.28,LAMP,(x+.6,16.8,z+.6),n=8); x+=1.3
    for x in range(-32,33,11): box(x,17.8,9,.5,3.2,24,WOODX,bev=0)
def dunya(col=(.012,.028,.095),s=1):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=[n for n in w.node_tree.nodes if n.type=='BACKGROUND']
    b=b[0] if b else w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=s
def kamera(o,h,f,fst,odak):
    d=bpy.data.cameras.new('k'); k=bpy.data.objects.new('k',d); C.objects.link(k); S.camera=k; k.location=o; k.rotation_euler=(Vector(h)-Vector(o)).to_track_quat('-Z','Y').to_euler(); d.lens=f
    d.dof.use_dof=True; d.dof.focus_distance=(Vector(odak)-Vector(o)).length; d.dof.aperture_fstop=fst
    return k
def ciz(yol,w,h,spp,alfa=False):
    S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True
    try: c.denoiser='OPENIMAGEDENOISE'
    except Exception as e: print(e)
    c.max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6
    S.render.resolution_x=w; S.render.resolution_y=h; S.render.resolution_percentage=100; S.render.film_transparent=alfa
    S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA' if alfa else 'RGB'; S.view_settings.view_transform='AgX'
    for l in('AgX - Medium High Contrast','AgX - Punchy'):
        try: S.view_settings.look=l; break
        except Exception: pass
    S.view_settings.exposure=EXP; S.render.threads_mode='AUTO'; S.render.use_persistent_data=False
    S.render.filepath=yol; bpy.ops.render.render(write_still=True)
EXP=-.35
