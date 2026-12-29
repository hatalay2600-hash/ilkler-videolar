"""Gercekci dag golu panosu (3240x1000, alt kenar = su kiyisi) ve donen kutuk + ordek. python3 ornek_gol.py pano|kutuk|ordek cikti olcek isin [bas son adim]"""
import sys,math,os,numpy as np,bpy; import mekan as M
tur,cik,olc,isin=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); r=np.random.default_rng(5)
GUN=(math.radians(56),0,math.radians(-52))
def gunes(guc=4.2,renk=(1.,.86,.68)): g=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); g.data.energy=guc; g.data.color=renk; g.data.angle=.012; g.rotation_euler=GUN; M.sc.collection.objects.link(g)
if tur=='pano':
    M.basla(3240,1000,isin,olc); M.gok(34,128,.085,.0); gunes(6.2,(1.,.84,.62))
    kiyi=lambda x:46+4*np.sin(x*.045)+2.5*np.sin(x*.11+1)
    def yuk(x,y):
        q=np.stack([x,y,0*x],-1); d=y-kiyi(x); s=np.clip(d/26,0,1); s=s*s*(3-2*s); t=np.clip((d-20)/150,0,1); return np.where(d>0,.12+np.clip(d,0,3)*.10+s*(1.6+2.4*M.fbm(q,.022,5,.5,3))+t**1.35*34*(.75+.55*M.fbm(q,.0095,6,.52,7,True))+.16*M.fbm(q,.32,4,.5,5),-.8+.0*x)
    X,Y=np.meshgrid(np.linspace(-215,215,1100),40+np.linspace(0,1,420)**1.6*235); Z=yuk(X,Y)
    def karisim(ad,cim1,cim2,kaya1,kaya2,esik=.72):
        "egime gore: duz yer cimen, dik yer kaya"
        m=M.malzeme(ad,kaya1,kaya2,.35,.95,.9,30); t=m.node_tree; n=t.nodes; L=t.links.new; b=n['Principled BSDF']; eski=b.inputs['Base Color'].links[0].from_socket; g=n.new('ShaderNodeNewGeometry'); s=n.new('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],s.inputs[0]); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.6; no.inputs['Detail'].default_value=10; tc=n.new('ShaderNodeTexCoord'); L(tc.outputs['Object'],no.inputs['Vector']); ra=n.new('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].position=.35; e[1].position=.68; e[0].color=(*cim1,1); e[1].color=(*cim2,1); L(no.outputs[0],ra.inputs[0]); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=esik-.10; mr.inputs[2].default_value=esik+.10; ad_=n.new('ShaderNodeMath'); ad_.operation='ADD'; su=n.new('ShaderNodeMath'); su.operation='MULTIPLY_ADD'; L(no.outputs[0],su.inputs[0]); su.inputs[1].default_value=.35; su.inputs[2].default_value=-.17; L(s.outputs[2],ad_.inputs[0]); L(su.outputs[0],ad_.inputs[1]); L(ad_.outputs[0],mr.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; L(mr.outputs[0],x.inputs[0]); L(eski,x.inputs[6]); L(ra.outputs[0],x.inputs[7]); L(x.outputs[2],b.inputs['Base Color']); return m
    M.izgara('arazi',np.stack([X,Y,Z],-1),karisim('arazi',(.050,.085,.020),(.135,.165,.050),(.16,.15,.135),(.36,.33,.29)))
    # uzak daglar: karli, puslu
    for yy,hh,x0,tz,rk in((330,105,520,11,((.17,.20,.24),(.42,.44,.47))),(620,190,900,23,((.30,.36,.45),(.55,.60,.68)))):
        a,b=np.meshgrid(np.linspace(-x0,x0,900),np.linspace(0,1,260)); q=np.stack([a,yy+b*170,0*a],-1); f=2.4/hh; h=(.52+.50*M.fbm(q,f*.55,3,.45,tz))+.24*M.fbm(q,f*1.15,7,.46,tz+3,True)+.018*M.fbm(q,f*9,4,.5,tz+5,True); h=np.maximum(0,h)*np.sin(np.clip(b*1.25,0,1)*math.pi/2)**.8
        M.izgara('dag',np.stack([a,yy+b*170,-4+hh*h],-1),karisim('dag%d'%tz,(.72,.76,.82),(.90,.92,.95),*rk,.66))
    # cam agaclari: gercek dal kumeleri
    ig=M.malzeme('igne',(.018,.045,.012),(.085,.140,.035),2.2,.85,.2,8); gv=M.malzeme('gov',(.045,.028,.018),(.13,.085,.055),4,.95,.6,12)
    def cam(t):
        q=np.random.default_rng(t); P=[];F=[];N=q.integers(30,38)
        for j in range(N):
            u=j/(N-1); z=.10+.88*u; R=.205*(1-u)**.80*(1+.22*q.normal())+.010; k=int(9+9*(1-u))
            for _ in range(k):
                a=q.uniform(0,6.283); l=R*q.uniform(.75,1.12); d=np.array([math.cos(a),math.sin(a),0]); s=np.array([-d[1],d[0],0]); w=l*q.uniform(.22,.34); sark=-.30*l*(1-.6*u); n=5; b=len(P)
                for i in range(n): v=i/(n-1); g=w*math.sin(math.pi*min(1,.18+v*.86))*(1-.25*v); c=d*l*v+np.array([0,0,z+sark*v*v+.10*l*v]); P+=[c-s*g+np.array([0,0,-.30*g]),c+np.array([0,0,.10*g]),c+s*g+np.array([0,0,-.30*g])]
                for i in range(n-1):
                    for e in(0,1): F.append((b+3*i+e,b+3*i+e+1,b+3*i+e+4,b+3*i+e+3))
        me=bpy.data.meshes.new('cam'); g0=len(P)
        for z,rr in((-.02,.017),(.55,.010),(.97,.002)): P+=[np.array([rr*math.cos(a),rr*math.sin(a),z]) for a in np.linspace(0,6.283,7)[:-1]]
        gf=[(g0+6*k+i,g0+6*k+(i+1)%6,g0+6*k+6+(i+1)%6,g0+6*k+6+i) for k in range(2) for i in range(6)]; me.from_pydata([tuple(map(float,p)) for p in P],[],F+gf); me.materials.append(ig); me.materials.append(gv); me.polygons.foreach_set('material_index',[0]*len(F)+[1]*len(gf)); return me
    A=[cam(i) for i in range(9)]; k=0
    while k<2600:
        y=47+abs(r.normal(0,1))*48; x=r.uniform(-1,1)*(58+y*.86); d=y-float(kiyi(np.float64(x)))
        if d<3.5 or M.fbm(np.array([[x,y,0.]]),.05,3,.5,4)[0]<-.10-.2*(d>20): continue
        z=float(yuk(np.array([[x]]),np.array([[y]]))[0,0]); o=bpy.data.objects.new('a',A[r.integers(9)]); h=r.uniform(4.2,9.5)*(.72 if d<9 else 1); w=h*r.uniform(.82,1.15); o.scale=(w,w,h); o.location=(x,y,z-.1); o.rotation_euler=(r.normal(0,.025),r.normal(0,.025),r.uniform(0,6.3)); M.sc.collection.objects.link(o); k+=1
    ks=M.malzeme('ks',(.10,.095,.09),(.36,.34,.31),1.1,.92,.9,22)
    def ky(q): x=q.uniform(-75,75); y=float(kiyi(np.float64(x)))+q.normal(.4,1.1); return(x,y,.02+max(0,y-float(kiyi(np.float64(x))))*.08)
    M.taslar(420,ky,lambda q:.10+1.05*q.random()**3.2,ks,2)
    ot=M.malzeme('ot',(.06,.10,.02),(.24,.26,.08),3,.8,.2,4); yl=[]
    for _ in range(5200):
        x=r.uniform(-60,60); y=float(kiyi(np.float64(x)))+abs(r.normal(0,3.5))+.3; z=float(yuk(np.array([[x]]),np.array([[y]]))[0,0])
        for j in range(5): a=r.uniform(0,6.3); l=r.uniform(.22,.62); yl.append([(x+r.normal(0,.10)+math.cos(a)*l*.35*u*u,y+math.sin(a)*l*.35*u*u,z+l*u) for u in(0,.5,1)])
    M.saplar(yl,.013,ot)
    # hava pusu
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,520,60)); o=bpy.context.object; o.scale=(2600,1000,190); m=bpy.data.materials.new('pus'); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); v=n.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value=.00055; v.inputs['Anisotropy'].default_value=.3; v.inputs['Color'].default_value=(.80,.90,1,1); m.node_tree.links.new(v.outputs[0],n['Material Output'].inputs['Volume']); o.data.materials.append(m)
    c=M.kamera((0,0,3.0),(0,10,3.0),24); c.data.sensor_fit='HORIZONTAL'; c.data.shift_y=.115; c.data.clip_end=3000; M.ciz(cik)
elif tur=='kutuk':
    # on yuz R=1; kamera sagda-yukarida: arka uc saga yukari kayar (motor/film ile ayni perspektif)
    M.basla(760,700,isin,olc); M.gok(34,128,.13,0); gunes(4.6); L=2.81; kb=M.malzeme('kabuk',(.075,.042,.025),(.33,.215,.135),2.6,.95,1.,14); kes=M.malzeme('kesit',(.30,.17,.075),(.60,.40,.205),1.4,.75,.35,26)
    n=360; a=np.linspace(0,2*np.pi,n,endpoint=False); y=np.linspace(0,L,150); Y_,A_=np.meshgrid(y,a,indexing='ij'); C=np.stack([np.cos(A_)*1.9,Y_*.55,np.sin(A_)*1.9],-1); yar=M.fbm(C*np.array([1,.45,1]),2.6,5,.55,3,True); R=.955+.038*yar+.012*M.fbm(C,9,3,.5,6)+.03*M.fbm(C,.8,2,.5,8); P=np.stack([R*np.cos(A_),Y_,R*np.sin(A_)],-1); g=[M.izgara('kabuk',P,kb,True)]
    rr=np.linspace(0,1,150); wq=np.clip((rr-.84)/.16,0,1); wq=(wq*wq*(3-2*wq))[:,None]; ya=rr[:,None]*(.945*(1-wq)+R[0]*wq); Q=np.stack([ya*np.cos(a),0*rr[:,None]*a,ya*np.sin(a)],-1); hal=rr[:,None]*15+.55*M.fbm(np.stack([np.cos(a)*1.2,np.sin(a)*1.2,0*a],-1)[None]*np.ones((150,1,1)),1.,3,.5,4)*rr[:,None]; cat=np.zeros((150,n))
    for s0,w,u0 in((.6,.030,.05),(2.55,.022,.12),(4.4,.036,.0),(5.5,.016,.25)): d=np.abs((a-s0-.10*np.sin(rr[:,None]*7)+np.pi)%(2*np.pi)-np.pi)*np.maximum(rr[:,None],.05); cat=np.maximum(cat,np.clip(1-d/(w*rr[:,None]+.006),0,1)*(rr[:,None]>u0))
    Q[...,1]=-.006+.0065*np.sin(hal*2*np.pi)+.045*cat+.012*M.fbm(Q,5,3,.5,7)*0; ke=M.izgara('kesit',Q,kes,True); g.append(ke); me=ke.data; at=me.color_attributes.new('h','FLOAT_COLOR','POINT'); h=(.5+.5*np.sin(hal*2*np.pi))**1.6; ko=np.where(rr[:,None]>.90,.16,1.)*(1-.80*cat)*(.60+.40*h)*(1-.28*np.exp(-(rr[:,None]/.10)**2)); at.data.foreach_set('color',np.stack([ko]*3+[1+0*ko],-1).astype(np.float32).ravel()); t=kes.node_tree; nn=t.nodes; b=nn['Principled BSDF']; e=b.inputs['Base Color'].links[0].from_socket; v=nn.new('ShaderNodeVertexColor'); v.layer_name='h'; x=nn.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; t.links.new(e,x.inputs[6]); t.links.new(v.outputs[0],x.inputs[7]); t.links.new(x.outputs[2],b.inputs['Base Color'])
    # yosun ve budak
    ys=M.malzeme('yosun',(.030,.060,.010),(.13,.20,.035),7,.95,.9,9); yl=[]
    for _ in range(5200):
        aa=r.normal(1.05,.20); yy=abs(r.normal(.35,.42)); 
        if yy>L*.95: continue
        i=int((aa%(2*np.pi))/(2*np.pi)*n)%n; q=R[min(149,int(yy/L*149)),i]; l=r.uniform(.02,.055); d=np.array([math.cos(aa),0,math.sin(aa)]); p=np.array([q*math.cos(aa),yy,q*math.sin(aa)])-d*.01; e_=r.normal(0,.6,3)*l; yl.append([p,p+d*l*.6+e_*.3,p+d*l+e_])
    g.append(M.saplar(yl,.0045,ys))
    bd=np.linspace(0,1,14); f=np.linspace(0,2*np.pi,40,endpoint=False); BP=np.stack([.13*(1-.25*bd[:,None])*np.cos(f)*(1+.10*np.sin(5*f)),1.55+.13*(1-.25*bd[:,None])*np.sin(f),.88+.26*bd[:,None]+0*f],-1); BP=np.concatenate([BP,np.stack([.0*f,1.55+0*f,1.15+0*f],-1)[None]]); g.append(M.izgara('budak',BP,kb,True))
    e=bpy.data.objects.new('e',None); M.sc.collection.objects.link(e); [setattr(o,'parent',e) for o in g]
    isl=M.isik((2.2,-3.5,-2.2),(0,0,0),25,3,(.45,.75,.85))   # sudan yansiyan isik
    d=8.; cx,cz=4.51,2.355; c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); M.sc.collection.objects.link(c); M.sc.camera=c; c.location=(cx,-d,cz); c.rotation_euler=(math.radians(90),0,0); c.data.sensor_fit='HORIZONTAL'; c.data.sensor_width=36; f_px=224*d/1.; c.data.lens=f_px/760*36   # on yuz yaricapi 224 px
    # on yuz merkezi (250,440) pikselde
    c.data.shift_x=(-(250-380)+ -cx/d*f_px)/760; c.data.shift_y=((440-350)+ -cz/d*f_px)/760; os.makedirs(cik,exist_ok=True); M.sc.render.use_persistent_data=True; a0,a1,ad=[int(v) for v in sys.argv[5:8]]
    for i in range(a0,a1,ad):
        y_=f'{cik}/{i:03d}.png'
        if os.path.exists(y_): continue
        e.rotation_euler=(0,math.radians(i),0); M.ciz(y_,True)   # aci arttikca saat yonunde doner
else:
    M.basla(700,560,isin,olc); M.gok(34,128,.13,0); gunes(4.6)
    def renkli(ad,pu=.6,ka=.5): 
        m=M.malzeme(ad,(1,1,1),(1,1,1),3,pu,ka,20); t=m.node_tree; n=t.nodes; b=n['Principled BSDF']; v=n.new('ShaderNodeVertexColor'); v.layer_name='h'; t.links.new(v.outputs[0],b.inputs['Base Color']); return m
    def tup(yol,ry,rz,renk,m,nn=64,nt=120):
        "omurga boyunca kesit; yol [(x,z)], renk fn(s,aci)->rgb"
        from numpy import interp; s=np.linspace(0,1,len(yol)); u=np.linspace(0,1,nt); cs=lambda v:np.interp(u,s,v); ku=lambda v:(lambda w:np.convolve(np.pad(w,8,mode='edge'),np.hanning(17)/np.hanning(17).sum(),'valid'))(cs(v)); X=ku([p[0] for p in yol]); Z=ku([p[1] for p in yol]); a=ku(ry); b=ku(rz); a[0]=a[-1]=b[0]=b[-1]=.002; tx=np.gradient(X); tz=np.gradient(Z); l=np.hypot(tx,tz); nx,nz=-tz/l,tx/l; f=np.linspace(0,2*np.pi,nn,endpoint=False); P=np.stack([X[:,None]+nx[:,None]*b[:,None]*np.sin(f),a[:,None]*np.cos(f),Z[:,None]+nz[:,None]*b[:,None]*np.sin(f)],-1); P=P+.012*M.fbm(P*np.array([.35,1,1]),16,3,.5,4,True)[...,None]*np.array([.3,.6,.6]); o=M.izgara('o',P,m,True); C=np.array([[renk(uu,ff) for ff in f] for uu in u]); at=o.data.color_attributes.new('h','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([C,np.ones(C.shape[:2]+(1,))],-1).astype(np.float32).ravel()); return o
    ty=renkli('tuy',.62,.6); r2=np.random.default_rng(2)
    def gvd(s,f):
        ust=math.sin(f); c=np.array([.20,.135,.080]) if ust>-.1 else np.array([.34,.27,.19]); c=c*(.80+.35*(.5+.5*math.sin(s*95+math.cos(f)*9)))
        if s>.80: c=np.array([.17,.075,.04])
        if s<.10: c=np.array([.045,.035,.03])
        return c
    tup([(1.35,.62),(1.12,.42),(.55,.30),(-.05,.28),(-.55,.36),(-.80,.62)],[.02,.20,.46,.50,.36,.20],[.02,.12,.34,.40,.34,.18],gvd,ty)
    bas=lambda s,f:np.array([.75,.75,.72]) if s<.20 else np.array([.012,.13,.055])*(1+.6*max(0,math.sin(f*2+1))) if s<.97 else np.array([.10,.09,.02])
    tup([(-.62,.46),(-.76,.72),(-.82,.98),(-.92,1.20),(-1.08,1.24),(-1.20,1.17)],[.22,.17,.16,.23,.20,.08],[.22,.17,.17,.23,.19,.08],bas,ty)
    ga=renkli('gaga',.4,.15); tup([(-1.12,1.18),(-1.30,1.12),(-1.47,1.08),(-1.58,1.09)],[.10,.10,.115,.07],[.09,.055,.035,.022],lambda s,f:np.array([.62,.36,.035]) if s<.93 else np.array([.08,.06,.03]),ga)
    for sg in(1,-1): 
        o=tup([(.98,.56),(.60,.55),(.10,.50),(-.32,.46)],[.02,.07,.09,.04],[.03,.17,.25,.12],lambda s,f:(np.array([.03,.08,.34]) if .34<s<.50 else np.array([.62,.60,.56]) if .30<s<.54 else np.array([.24,.17,.11])*(.75+.4*(.5+.5*math.sin(s*60+f*3)))),ty); o.location.y=sg*-.42
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.036,location=(-1.03,-.185*sg,1.27),segments=24,ring_count=16); e=bpy.context.object; m=bpy.data.materials.new('goz'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.004,.003,.003,1); b.inputs['Roughness'].default_value=.06; e.data.materials.append(m); e.data.polygons.foreach_set('use_smooth',[True]*len(e.data.polygons))
    M.isik((-1,-4,-1.4),(0,0,.5),30,3,(.55,.8,.9)); c=M.kamera((-.35,-7,1.25),(-.10,0,.66),70); c.data.sensor_fit='HORIZONTAL'; M.ciz(cik,True)
