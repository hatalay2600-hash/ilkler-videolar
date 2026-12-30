"""Colde buz (yahcal) sahneleri. python3 buz.py <cekim> cikti olcek isin tam|arka|on [bas,son]   dongu 20 kare (15 kare/sn)"""
import sys,os,math,numpy as np,bpy,mekan as M
cek,cik,olc,isin,KAT=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; N=20
M.basla(1080,1920,isin,olc); from kalabalik import Kadro; K=Kadro(); rad=math.radians; r=np.random.default_rng(3)
from mathutils import Vector
GD=[]
def gunes(e,y,g,c,a=.010): GD.append((math.sin(math.radians(90-e))*-math.sin(math.radians(y)),math.sin(math.radians(90-e))*math.cos(math.radians(y)),-math.cos(math.radians(90-e)))); gunes_(e,y,g,c,a)
def gunes_(e,y,g,c,a=.010): o=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); o.data.energy=g; o.data.color=c; o.data.angle=a; o.rotation_euler=(rad(90-e),0,rad(y)); M.sc.collection.objects.link(o)
def kutu(ad,b,m,yer,don=(0,0,0),puruz=.02,t=1,n=22,kose=.05):
    P=[];F=[]
    for ax in range(3):
        for sg in(1,-1):
            u,v=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); q=np.zeros((n,n,3)); q[...,ax]=sg; q[...,(ax+1)%3]=u*sg; q[...,(ax+2)%3]=v; b0=sum(len(p) for p in P); P.append(q.reshape(-1,3)); F+=[(b0+i*n+j,b0+i*n+j+1,b0+(i+1)*n+j+1,b0+(i+1)*n+j) for i in range(n-1) for j in range(n-1)]
    P=np.concatenate(P); B_=np.array(b)/2; X=P*B_; k=min(b)*kose; ic=np.clip(X,-(B_-k),B_-k); d=X-ic; l=np.linalg.norm(d,axis=1,keepdims=True); X=ic+np.where(l>1e-6,d/np.maximum(l,1e-6)*np.minimum(l,k),0); X=X+P/np.linalg.norm(P,axis=1,keepdims=True)*(puruz*M.fbm(X,1.6/max(.3,min(b)),5,.55,t))[:,None]; o=M.ag(ad,X,F,m); o.location=yer; o.rotation_euler=don; return o
mz=M.malzeme
kum=mz('kum',(.36,.25,.14),(.58,.44,.28),.9,.97,.55,46); nem=mz('nem',(.17,.11,.06),(.28,.19,.11),1.2,.6,.5,40); ker=mz('ker',(.36,.24,.135),(.56,.41,.25),1.3,.95,.8,30); ker2=mz('ker2',(.30,.20,.115),(.50,.36,.22),2.4,.95,.9,24); ah=mz('ah',(.12,.07,.035),(.32,.20,.11),5,.8,.7,12); saman=mz('saman',(.42,.29,.10),(.72,.55,.25),6,.8,.5,8); hasir=mz('hasir',(.28,.18,.08),(.55,.39,.20),16,.85,.9,6); kil=mz('kil',(.26,.11,.05),(.46,.23,.12),5,.75,.4,20); bez=mz('bez',(.62,.52,.38),(.80,.72,.58),2,.95,.4,60); kar=mz('dag',(.23,.17,.14),(.42,.34,.29),.012,.98,.6,18)
def buzm(ad='buz',tr=.55,puruz=.10):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links.new; b=n['Principled BSDF']; g=n.new('ShaderNodeTexCoord'); q=n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=2.6; q.inputs['Detail'].default_value=10; q.inputs['Roughness'].default_value=.62; L(g.outputs['Object'],q.inputs['Vector']); R=n.new('ShaderNodeValToRGB'); e=R.color_ramp.elements; e[0].position=.40; e[1].position=.68; e[0].color=(.42,.68,.80,1); e[1].color=(.90,.96,.98,1); L(q.outputs[0],R.inputs[0]); L(R.outputs[0],b.inputs['Base Color'])
    v=n.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=1.7; L(g.outputs['Object'],v.inputs['Vector']); u=n.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.35; u.inputs['Distance'].default_value=.02; L(q.outputs[0],u.inputs['Height']); L(u.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=puruz; b.inputs['Transmission Weight'].default_value=tr; b.inputs['IOR'].default_value=1.31; b.inputs['Subsurface Weight'].default_value=.25; b.inputs['Subsurface Radius'].default_value=(.1,.2,.25); return m
buz=buzm()
def su_m(renk=(.05,.10,.12),p=.03):
    m=bpy.data.materials.new('su'); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links.new; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=p; b.inputs['IOR'].default_value=1.33; b.inputs['Specular IOR Level'].default_value=.8; q=n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=1.3; q.inputs['Detail'].default_value=3; g=n.new('ShaderNodeTexCoord'); L(g.outputs['Object'],q.inputs['Vector']); u=n.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.10; u.inputs['Distance'].default_value=.05; L(q.outputs[0],u.inputs['Height']); L(u.outputs[0],b.inputs['Normal']); return m
# --- yer: havuz cukuru ile
HX,HY=(-20.,2.),(10.5,18.)
def yer(havuz,kazi=0,kopru=None):
    sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
    def zf(x,y):
        q=np.stack([x,y,0*x],-1); z=.10*M.fbm(q,.10,5,.5,4)*np.clip((np.abs(y-14)-5)/6,.15,1)+.020*M.fbm(q,1.3,4,.5,8)+.007*M.fbm(q,5.5,3,.5,2)
        if havuz: w=.5+.25*kazi; ic=sm(HX[0],HX[0]+w,x)*(1-sm(HX[1]-w,HX[1],x))*sm(HY[0],HY[0]+w,y)*(1-sm(HY[1]-w,HY[1],y)); z=z-ic*(.50+(.13*M.fbm(q,.9,5,.55,6) if kazi else .015*M.fbm(q,2,3,.5,6)))+.10*np.exp(-((y-HY[0]+.35)/.35)**2)*sm(HX[0]-1,HX[0],x)*(1-sm(HX[1],HX[1]+1,x))
        return z
    z1=lambda x,y:float(zf(np.float64(x),np.float64(y)))
    gx,gy=np.meshgrid(np.linspace(-26,26,1000),np.linspace(-8,34,820)); M.izgara('kum',np.stack([gx,gy,zf(gx,gy)],-1),kum); gx,gy=np.meshgrid(np.linspace(-500,500,240),np.linspace(33.5,900,240)); d=np.stack([gx,gy,0*gx],-1); M.izgara('kum2',np.stack([gx,gy,-.03+np.clip((gy-40)/60,0,1)*(1.6*np.maximum(0,M.fbm(d,.014,4,.5,6))+.5*M.fbm(d,.05,3,.5,2,True))],-1),kum)
    for yy,h,t in((760,74,3),(860,120,9)): gx,v=np.meshgrid(np.linspace(-620,620,420),np.linspace(0,1,50)); s=.35+.65*np.clip(M.fbm(np.stack([gx,0*gx+t,0*gx],-1),.0055,6,.55,t)+.45,0,1.4); z=h*s*v+0; y_=yy-120*(1-v)+18*M.fbm(np.stack([gx,v*90,0*gx],-1),.02,5,.55,t,True)*(1-v); M.izgara('dag',np.stack([gx,y_,z-2+6*M.fbm(np.stack([gx,v*120,0*gx],-1),.03,5,.55,t,True)*v],-1),kar)
    return z1
def duvar(x0=-22,x1=3,y=19.6,h=lambda x:10+0*x,kal=1.15):
    "kerpic golge duvari: siralar belli, tepesi asinmis, payandali"
    for sg in(-1,1):
        gx,v=np.meshgrid(np.linspace(x0,x1,int((x1-x0)*22)),np.linspace(0,1,230)); H=h(gx); z=H*v; q=np.stack([gx,0*gx+sg*3,z],-1); sira=np.minimum(np.mod(z,.26),.26-np.mod(z,.26)); kay=np.floor(z/.26)%2*.25; dik=np.minimum(np.mod(gx+kay,.5),.5-np.mod(gx+kay,.5)); der=.030*np.exp(-(sira/.022)**2)+.022*np.exp(-(dik/.022)**2); py=.55*np.clip(1-np.abs(np.mod(gx-x0,5.)-2.5)/.55,0,1)**.35*(z<H*.86); yy=y+sg*(kal*(1-.35*v)/1)-0+sg*(py-der+.05*M.fbm(q,.6,5,.55,3)); M.izgara('duvar',np.stack([gx,yy,z-.25+.10*M.fbm(q,1.1,4,.5,7)*v**8],-1),ker)
    gx,w=np.meshgrid(np.linspace(x0,x1,400),np.linspace(-1,1,14)); H=h(gx); M.izgara('duvar',np.stack([gx,y+w*kal*.68,H-.27+.07*M.fbm(np.stack([gx,w,0*w],-1),1.3,4,.5,2)],-1),ker2)
    for x in(x0,x1): w,v=np.meshgrid(np.linspace(-1,1,30),np.linspace(0,1,120)); H=h(np.float64(x)); M.izgara('duvar',np.stack([0*w+x+.04*M.fbm(np.stack([w,v*8,0*w],-1),2,4),y+w*kal*(1-.33*v),H*v-.25],-1),ker2)
KP=(11.5,27.); KR=7.2; KH=14.
def kubbe(kapi_yon=0,p=KP,R=KR,H=KH):
    "basamakli kerpic koni + one cikan kapi"
    n=420; a=np.linspace(0,2*np.pi,n,endpoint=False); z=np.linspace(0,1,520); A,Z=np.meshgrid(a,z); bas=np.floor(Z*13)/13; kes=(Z*13)%1; rr=R*(1-(bas+.35*(kes**6)/13)**1.55)**.86; rr=np.maximum(rr*(1-.045*kes),.35); q=np.stack([rr*np.cos(A),rr*np.sin(A),Z*H],-1); rr=rr+.10*M.fbm(q,.55,5,.55,4)-.02*(np.mod(Z*H,.3)<.04); P=np.stack([p[0]+rr*np.cos(A),p[1]+rr*np.sin(A),Z*H-.2],-1); M.izgara('kubbe',P,ker,True); kutu('tepe',(1.1,1.1,.7),ker2,(p[0],p[1],H+.05),puruz=.05)
    f=np.array([math.sin(rad(kapi_yon)),-math.cos(rad(kapi_yon))]); s=np.array([math.cos(rad(kapi_yon)),math.sin(rad(kapi_yon))]); c=np.array(p)+f*(R+.25); D=(0,0,rad(kapi_yon)); kara=bpy.data.materials.new('kara'); kara.use_nodes=True; b=kara.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.012,.010,.009,1); b.inputs['Roughness'].default_value=1
    for g in(1,-1): kutu('sove',(.85,2.2,3.1),ker2,(*(c+s*g*1.35),1.45),D,.05,5+g,40)
    kutu('lento',(3.6,2.3,.8),ker2,(*c,3.3),D,.05,9,40); kutu('esik',(1.9,2.4,.12),ker2,(*(c+f*.2),.02),D,.02,3); kutu('kara',(1.95,.1,3.),kara,(*(c+f*.62),1.4),D,0,1,3); return c,f,s
def ev(x,y,b,t): kutu('ev',b,ker,(x,y,b[2]/2-.1),(0,0,r.normal(0,.12)),.09,t,26); kutu('kp',(1.0,.12,1.9),mz('kapi%d'%t,(.05,.03,.02),(.12,.07,.04),4),(x+.3,y-b[1]/2-.02,.9),puruz=.01,n=6); (M.cevir([(b[0]*.42*math.cos(q),b[0]*.34*math.sin(q)) for q in np.linspace(0,1.5,14)],ker,40,'kb') if t%2 else None) and setattr(bpy.context.scene.objects[-1],'location',(x,y,b[2]-.12))
def koy_ayar(n=6,x=(-60,60),y=(48,95)):
    for i in range(n): ev(r.uniform(*x),r.uniform(*y),(r.uniform(4,7),r.uniform(4,6),r.uniform(2.8,4.2)),i+2)
def palmiye(x,y,z,h,t):
    q=np.random.default_rng(t); L=q.uniform(-.6,.6); M.boru([(x+L*(u**2),y,z+h*u) for u in np.linspace(0,1,18)],.17,ah,'govde',.35); yp=mz('yap%d'%t,(.06,.10,.02),(.18,.24,.07),3,.7,.3,9)
    for k in range(17):
        a=k*2.4; e=q.uniform(.1,.9); l=q.uniform(2.0,2.8); U=np.linspace(0,1,16); w=np.array([[-1],[0],[1]]); cx=x+L+math.cos(a)*l*U*math.cos(e*.6); cy=y+math.sin(a)*l*U*math.cos(e*.6); cz=z+h+l*(.55*e*U-1.0*U**2); W=.30*np.sin(np.pi*np.clip(U*.9+.08,0,1))**.7; P=np.stack([cx+w*W*(-math.sin(a)),cy+w*W*math.cos(a),cz-np.abs(w)*W*.55],-1); M.izgara('yaprak',P,yp)
# --- eldeki yukler (ortak kaliplar)
KL={}
def kal(ad,f):
    if ad not in KL: o=f(); KL[ad]=o.data; o.data.name='mg_'+ad; bpy.data.objects.remove(o)
    return KL[ad]
def ek(ad,f,yer,don,sc=1.): o=bpy.data.objects.new('yk',kal(ad,f)); o.location=tuple(map(float,yer)); o.rotation_euler=don; o.scale=(sc,)*3; M.sc.collection.objects.link(o); return o
ort=lambda e:(e['L']+e['R'])/2
bz_=lambda:kutu('bz',(.46,.34,.27),buz,(0,0,0),puruz=.02,kose=.10,n=16)
def y_buz(e,p,a): m=ort(e); f=np.array([math.sin(rad(a)),-math.cos(rad(a)),0]); ek('bz',bz_,m+f*.05+[0,0,.12],(0,0,rad(a)))
def y_tugla(e,p,a): m=ort(e); ek('tg',lambda:kutu('tg',(.44,.24,.13),ker2,(0,0,0),puruz=.012,kose=.08,n=10),m+[0,0,.08],(0,0,rad(a)))
def y_sepet(e,p,a):
    m=ort(e); f=np.array([math.sin(rad(a)),-math.cos(rad(a)),0]); ek('sp',lambda:M.cevir([(.001,.0),(.17,.0),(.215,.10),(.24,.22),(.255,.225),(.235,.20),(.20,.16),(.001,.15)],hasir,40,'sp'),m+f*.10-[0,0,.10],(0,0,0)); ek('tp',lambda:M.cevir([(.001,.12),(.08,.10),(.16,.05),(.215,0)],nem,30,'tp',.05),m+f*.10+[0,0,.05],(0,0,0))
serbet=mz('serbet',(.40,.03,.05),(.62,.10,.12),9,.25,.1,9)
def y_kase(e,p,a):
    m=ort(e); ek('ks',lambda:M.cevir([(.001,.0),(.045,.0),(.085,.035),(.105,.085),(.098,.088),(.078,.045),(.001,.02)],kil,36,'ks'),m+[0,0,-.02],(0,0,0)); ek('sb',lambda:M.cevir([(.001,.075),(.05,.074),(.094,.068)],serbet,30,'sb'),m+[0,0,-.02],(0,0,0)); [ek('kb',lambda:kutu('kb',(.05,.045,.04),buz,(0,0,0),puruz=.004,kose=.2,n=8),m+[.028*math.cos(q),.028*math.sin(q),.062],(q,.4,q)) for q in(0.3,2.4,4.6)]
demir=None
def y_kazma(tip='capa'):
    def g(e,p,a):
        A,B=e['R'],e['L']; d=(B-A)/max(np.linalg.norm(B-A),.05); u0=A-d*.28; u1=B+d*.62; q=Vector(d.tolist()).to_track_quat('Z','Y').to_euler(); L=float(np.linalg.norm(u1-u0)); o=ek('sap',lambda:M.cevir([(.001,0),(.017,0),(.019,.5),(.017,1),(.001,1)],ah,10,'sap',.002),u0,q); o.scale=(1,1,L)
        f=np.array([math.sin(rad(a)),-math.cos(rad(a)),0]); n=np.cross(d,[0,0,1]); n=n/max(np.linalg.norm(n),1e-3); t=np.cross(n,d); t=t if t[2]<0 or np.dot(t,f)<0 else -t
        global demir
        demir=demir or mz('demir',(.10,.09,.085),(.24,.22,.20),8,.5,.4,12)
        b=u1+t*(.12); w=(.03,.17,.25) if tip=='capa' else (.035,.045,.42); o=ek('bas_'+tip,lambda:kutu('bs',w,demir,(0,0,0),puruz=.003,kose=.3,n=10),b,Vector(t.tolist()).to_track_quat('Z','Y').to_euler())
    return g
def y_mesale(e,p,a):
    m=e['R']; M_=ek('mes',lambda:M.cevir([(.001,-.35),(.018,-.35),(.026,.3),(.05,.33),(.045,.45),(.001,.47)],ah,14,'mes',.01),m,(0,0,0))
REN=[(.42,.30,.16),(.10,.14,.24),(.46,.40,.30),(.32,.09,.05),(.16,.18,.09),(.36,.22,.10),(.22,.10,.16),(.50,.36,.14)]
kisi=lambda no,p,f=0.:dict(no=20+no%8,giysi='koylu',poz_=p,f=round(f%1*N)%N/N,renk=REN[no%8],sakal=no%3!=1,esya=['kece'])
ONCE=[]   # sahne basina: insanlar(t) -> [(kisi, yer, yon, yuk, boy)]
def gece(ay=(35,150),g=.16):
    w=bpy.data.worlds.new('w'); M.sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; L=w.node_tree.links.new; b=n.get('Background') or n.new('ShaderNodeBackground'); c=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); L(c.outputs['Generated'],s.inputs[0]); q=n.new('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].color=(.030,.052,.105,1); e[1].color=(.004,.009,.028,1); e[1].position=.55; L(s.outputs[2],q.inputs[0])
    def yil(ol,es,gc): v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=ol; L(c.outputs['Generated'],v.inputs['Vector']); m=n.new('ShaderNodeMapRange'); m.inputs[1].default_value=es; m.inputs[2].default_value=0; m.inputs[3].default_value=0; m.inputs[4].default_value=gc; L(v.outputs['Distance'],m.inputs[0]); return m.outputs[0]
    ad=n.new('ShaderNodeMath'); L(yil(150,.085,3.2),ad.inputs[0]); L(yil(55,.030,9.),ad.inputs[1]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='ADD'; mx.inputs[0].default_value=1; L(q.outputs[0],mx.inputs[6]); L(ad.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs[0]); b.inputs[1].default_value=1.; gunes(ay[0],ay[1],g*2.2,(.55,.70,1.),.02)
pus=(.0010,(1,.95,.88)); EXP=0.
exec(open('sahne.py').read())
c=M.sc.camera; c.data.clip_end=2500; M.sc.view_settings.exposure=EXP
if pus: 
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,300,30)); o=bpy.context.object; o.scale=(1600,760,150); m=bpy.data.materials.new('pus'); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); v=n.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value=pus[0]; v.inputs['Color'].default_value=(*pus[1],1); m.node_tree.links.new(v.outputs[0],n['Material Output'].inputs['Volume']); o.data.materials.append(m)
SAB=set(bpy.data.objects)
ADI=lambda d,a:'n%02d_%d'%(d['no'],abs(hash(a))%10**12)
def diz(n):
    L=insanlar(n/N); T={}
    for d,*_ in L: T[str(sorted(d.items(),key=str))]=d
    K.ekle({ADI(d,a):d for a,d in T.items() if ADI(d,a) not in K.S}) if not K.__dict__.get('yalniz_uret') else K.ekle({a:d for a,d in T.items()})
    if K.__dict__.get('yalniz_uret'): return
    for d,p,yn,yk,*b in L: K.koy(ADI(d,str(sorted(d.items(),key=str))),tuple(map(float,p)),yn,b[0] if b else 1.,yuk=yk)
def temizle():
    for o in list(bpy.data.objects):
        if o not in SAB: bpy.data.objects.remove(o)
    kul={id(q[0]) for s in K.S.values() if isinstance(s,dict) for q in s['p']}|{id(q) for q in KL.values()}
    for k in list(K.S):
        if isinstance(K.S[k],dict): del K.S[k]
    for me in list(bpy.data.meshes):
        if me.users==0 and not me.name.startswith('mg'): bpy.data.meshes.remove(me)
if KAT=='arka': M.sc.cycles.volume_step_rate=4; M.sc.cycles.volume_max_steps=64; M.sc.cycles.max_bounces=4; M.sc.cycles.diffuse_bounces=3; M.ciz(cik)
elif KAT=='tam': diz(int(sys.argv[6]) if len(sys.argv)>6 else 0); M.ciz(cik)
else:
    os.makedirs(cik,exist_ok=True); a,b=[int(v) for v in sys.argv[6].split(',')]
    K.yalniz_uret=True; [diz(n) for n in range(a,b)]; K.yalniz_uret=False; print('kalip tamam',flush=True)
    [setattr(o,'is_holdout' if o.name.startswith('buz.') or o.name=='buz' else 'is_shadow_catcher',True) for o in SAB if o.type in('MESH','CURVE')]; [setattr(o,'hide_render',True) for o in SAB if o.type=='MESH' and any(q.material and q.material.name.startswith('pus') for q in o.material_slots)]; [setattr(o,'hide_render',True) for o in SAB if o.name.startswith(('kum2','dag','ev','kp','kb','yaprak','govde','duman'))]
    M.sc.render.use_persistent_data=True; q=M.sc.cycles; q.max_bounces=3; q.diffuse_bounces=1; q.transmission_bounces=3; q.denoising_quality='FAST'; q.denoising_prefilter='NONE'
    from bpy_extras.object_utils import world_to_camera_view as wc
    def pencere():
        U=[]
        for o in bpy.data.objects:
            if o in SAB or o.type not in('MESH','CURVE'): continue
            for c_ in o.bound_box:
                p=o.matrix_world@Vector(c_); L=[p]
                if GD and GD[0][2]<-.05: d=GD[0]; k=max(0,p.z+.5)/-d[2]; L.append(p+Vector(d)*k)
                else: L.append(Vector((p.x,p.y,0)))
                for z in L:
                    v=wc(M.sc,M.sc.camera,z)
                    if v.z>.05: U.append((v.x,v.y))
        U=np.array(U).clip(0,1); m=.05 if GD else .16; return (U.min(0)-m).clip(0,1),(U.max(0)+m).clip(0,1)
    for n in range(a,b):
        y=f'{cik}/{n:03d}.png'
        if os.path.exists(y): continue
        temizle(); diz(n); bpy.context.view_layer.update(); p0,p1=pencere(); R=M.sc.render; R.use_border=True; R.use_crop_to_border=False; R.border_min_x,R.border_min_y=map(float,p0); R.border_max_x,R.border_max_y=map(float,p1); M.ciz(y,True)
