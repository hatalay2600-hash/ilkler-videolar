"""Ortak sahne cercevesi. Sahne dosyasi: import sahne_kit as S; S.bas(); ...dunya...; S.calistir(insanlar, sabit_sonrasi=None)
argv: cikti olcek isin arka|on|tam [bas,son,adim]"""
import sys,math,os,numpy as np,bpy,mekan as M
from kalabalik import Kadro
rad=math.radians; K=Kadro(); HZ=15
CIK,OLC,ISIN=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); KAT=sys.argv[4] if len(sys.argv)>4 else 'tam'
def bas(): M.basla(1080,1920,ISIN,OLC)
def gunes(e,y,g,c=(1,.87,.68)): o=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); o.data.energy=g; o.data.color=c; o.data.angle=.010; o.rotation_euler=(rad(90-e),0,rad(y)); M.sc.collection.objects.link(o)
def kutu(ad,b,m,yer,don=(0,0,0),puruz=.02,t=1,n=26):
    P=[];F=[]
    for ax in range(3):
        for sg in(1,-1):
            u,v=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); q=np.zeros((n,n,3)); q[...,ax]=sg; q[...,(ax+1)%3]=u*sg; q[...,(ax+2)%3]=v; b0=sum(len(p) for p in P); P.append(q.reshape(-1,3)); F+=[(b0+i*n+j,b0+i*n+j+1,b0+(i+1)*n+j+1,b0+(i+1)*n+j) for i in range(n-1) for j in range(n-1)]
    P=np.concatenate(P); B_=np.array(b)/2; X=P*B_; k=min(b)*.045; ic=np.clip(X,-(B_-k),B_-k); d=X-ic; l=np.linalg.norm(d,axis=1,keepdims=True); X=ic+np.where(l>1e-6,d/np.maximum(l,1e-6)*np.minimum(l,k),0); X=X+P/np.linalg.norm(P,axis=1,keepdims=True)*(puruz*M.fbm(X,1.6/max(.3,min(b)),5,.55,t))[:,None]; o=M.ag(ad,X,F,m); o.location=yer; o.rotation_euler=don; return o
def testi(yer,m,don=(0,0,0),s=1.):
    t=np.linspace(0,1,16); pr=[(.001,-.16)]+[(.05+.115*math.sin(math.pi*min(1,x*.95))**.8,-.16+.34*x) for x in t]+[(.07,.20),(.055,.17)]; a=np.linspace(0,2*np.pi,30,endpoint=False); o=M.izgara('testi',np.array([[(R_*math.cos(b)*s,R_*math.sin(b)*s,(z+.16)*s) for b in a] for R_,z in pr]),m,True); o.location=yer; o.rotation_euler=don; return o
def pus(d=.0012,c=(1,.95,.88)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,300,30)); o=bpy.context.object; o.scale=(1500,700,140); m=bpy.data.materials.new('pus'); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); v=n.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value=d; v.inputs['Color'].default_value=(*c,1); m.node_tree.links.new(v.outputs[0],n['Material Output'].inputs['Volume']); o.data.materials.append(m)
ph=lambda p,t,T=1.,n=15:round((p+t/T)%1*n)%n/n
def calistir(insanlar,gizle=('pir','kum2','dag','uzak'),taban=(.30,.25,.18)):
    M.sc.camera.data.clip_end=9000
    if taban: gx,gy=np.meshgrid(np.linspace(-8000,8000,60),np.linspace(-8000,8000,60)); M.izgara('taban',np.stack([gx,gy,-3+0*gx],-1),M.malzeme('taban',tuple(np.array(taban)*.7),taban,.02,.95,.3,10))
    SAB=set(bpy.data.objects)
    def temizle(tut):
        for o in list(bpy.data.objects):
            if o not in tut: bpy.data.objects.remove(o)
        for me in list(bpy.data.meshes):
            if me.users==0 and me.name!='mg': bpy.data.meshes.remove(me)
        for k in list(K.S):
            if isinstance(k,str) and isinstance(K.S[k],dict): del K.S[k]
    if KAT=='arka': M.ciz(CIK); return
    if KAT=='tam': insanlar(0.); M.ciz(CIK); return
    os.makedirs(CIK,exist_ok=True); [setattr(o,'is_shadow_catcher',True) for o in SAB if o.type in('MESH','CURVE')]; [setattr(o,'hide_render',True) for o in SAB if o.type=='MESH' and any(q.material and q.material.name.startswith('pus') for q in o.material_slots)]
    M.sc.render.use_persistent_data=True; M.sc.cycles.max_bounces=2; M.sc.cycles.diffuse_bounces=1; M.sc.cycles.denoising_quality='FAST'; M.sc.cycles.denoising_prefilter='NONE'
    a,b_,ad_=[int(v) for v in sys.argv[5].split(',')]; T_={}; e0,k0=K.ekle,K.koy; K.ekle=lambda L:T_.update({str(d):d for d in L.values()}); K.koy=lambda *x,**y:{'L':np.zeros(3),'R':np.zeros(3)}
    for n in range(a,b_,ad_): temizle(SAB); insanlar(n/HZ)
    temizle(SAB); K.ekle,K.koy=e0,k0; K.yalniz_uret=True; K.ekle(T_); K.yalniz_uret=False; print('kalip',len(T_),flush=True)
    [setattr(o,'hide_render',True) for o in SAB if o.name.startswith(gizle)]
    for n in range(a,b_,ad_):
        y_=f'{CIK}/{n:03d}.png'
        if os.path.exists(y_): continue
        temizle(SAB); insanlar(n/HZ); M.ciz(y_,True); print('kare',n,flush=True)
