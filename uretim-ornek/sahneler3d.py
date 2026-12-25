import bpy,sys,math,random
from mathutils import Vector
z,sp,ol=sys.argv[1],int(sys.argv[2]),float(sys.argv[3])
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
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast';S.view_settings.exposure=-.35;r.image_settings.file_format='JPEG';r.image_settings.quality=94;r.filepath=f'/home/claude/otomat/video/public/{z}.jpg'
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
if z=='otomat':
    kirm=M('kirm',(.56,.10,.05),.75,0,3,.35,.25,22,(.36,.06,.035));sari=M('sari',(.83,.52,.20),.8,0,2.5,.3,.25,22)
    kutu(0,1.1,0,6,.1,1.55,kirm,0);kutu(0,1.1,1.55,6,.1,.07,altin,.01);kutu(0,1.1,1.62,6,.1,4,sari,0);kutu(0,0,-.1,6,6,.1,tas,0)
    kaide(0,0,.82,.62);urn(0,0,.62,1.0);kaide(0,-.72,.42,.16);tekne(0,-.66,.14,1.0)
    kutu(0,0,1.925,.25,.12,.075,altin,.015);kutu(0,0,1.998,.18,.03,.006,M('del',(.02,.015,.01)),0)
    for x in(-1.25,1.25):
        torna(yum([(.16,0),(.18,.03),(.05,.08),(.035,.3),(.045,.75),(.035,1.15),(.10,1.22),(.17,1.27),(.15,1.275),(0,1.25)]),altin,x,.55)
        torna(yum([(.055,0),(.06,.05),(.03,.13),(0,.2)]),M('alev',(1,.55,.12),1,0,3,.2,0,em=9),x,.55,1.26);isik('POINT',(x,.45,1.6),(0,0,0),22,(1,.6,.28))
    isik('AREA',(-2.2,-2.6,3.4),(0,0,1),260,(1,.9,.76),1.4);isik('AREA',(2.6,-2.4,1.6),(0,0,1),70,(.7,.82,1),2);dunya((.5,.42,.36),.35)
    kamera((0,-4.6,1.55),(0,0,1.02),1080,1920,92,dof=4.2)
elif z=='kesit':
    arka=M('arka',(.035,.06,.16),.85,0,2,.4,.1,20);kutu(0,2.0,-4,12,.1,10,arka,0)
    ic=[(r*.985,h) for r,h in yum([(.34,.13),(.60,.22),(.80,.5),(.86,.95),(.80,1.35),(.60,1.72),(.44,1.88),(.42,1.98)])]
    dis=[(r,h) for r,h in yum([(.30,.02),(.64,.10),(.875,.44),(.945,.95),(.88,1.40),(.67,1.79),(.52,1.93),(.50,1.98)])]
    kp=M('ickabuk',(.36,.19,.075),.42,1,5,.4,.1,40);torna(ic,kp,a0=0,a1=math.pi);torna(dis,bronz,a0=0,a1=math.pi)
    L=ic+dis[::-1];n=len(ic);kes=M('kes',(1.0,.66,.20),.3,1,8,.15,.05,50)
    for s in(-1,1): mesh('c',[(s*r,-.004,h) for r,h in L],[(i,i+1,2*n-2-i,2*n-1-i) for i in range(n-1)],kes,False)
    mesh('dip',[(-.34,0,.13),(.34,0,.13),(.30,0,.02),(-.30,0,.02)],[(0,1,2,3)],kes,False);torna([(0,.13),(.34,.13)],kp,a0=0,a1=math.pi)
    # kapaklı üst, para deliği solda
    for a,b in((-.55,-.40),(-.22,.55)): kutu((a+b)/2,.0,1.98,b-a,.5,.075,kes,.012)
    torna(yum([(.09,2.055),(.10,2.10),(.05,2.13),(.075,2.19),(0,2.25)]),altin,.12,0)
    # su
    sm=M('sm',(.13,.48,.78),.12,0,3,.25,.0,em=.35);W_=[p for p in ic if p[1]<=.74];r0=min(ic,key=lambda p:abs(p[1]-.76))[0]
    V=[(-r,.05,h) for r,h in W_]+[(-r0,.05,.76)];V=V+[(-x,y,h) for x,y,h in V[::-1]];k=len(V);mesh('su',V,[(i,i+1,k-2-i,k-1-i) for i in range(k//2-1)],sm,False)
    mesh('yuz',[(r0*math.cos(a*math.pi/30),.05+r0*math.sin(a*math.pi/30),.76) for a in range(31)],[tuple(range(31))],M('yz',(.45,.80,.95),.05,0,6,.2,.2,12),False)
    # direk
    boru([(0,.02,.13),(0,.02,1.245)],[.038,.026],altin)
    # vana haznesi ve çıkış borusu
    for x in(.36,.56): kutu(x,0,.13,.03,.2,.40,kes,.006)
    boru([(.46,-.02,.20),(.80,-.02,.24),(1.02,-.02,.245),(1.09,-.02,.20)],[.045,.045,.045,.05],altin)
    kutu(0,.3,-.5,1.35,1.1,.5,mermer);kutu(0,.3,-3,1.18,.95,2.5,mermer)
    torna(yum([(0,-.30),(.10,-.30),(.14,-.27),(.20,-.18),(.21,-.17),(.18,-.17),(.10,-.24),(0,-.25)]),mermer,1.1,.0);boru([(1.1,0,-.3),(1.1,0,-3)],.09,mermer)
    isik('AREA',(-1.8,-3,3.4),(0,0,1),170,(1,.93,.82),1.6);isik('AREA',(2.4,-3,1),(0,0,.8),70,(.75,.86,1),2);isik('AREA',(0,-1.0,1.75),(0,.6,1.2),7,(1,.85,.6),.5);dunya((.35,.42,.6),.35)
    kamera((.08,-8,.62),(.08,0,.62),1080,1920,50,orto=2.7*1920/1920)
    S.camera.data.sensor_fit='HORIZONTAL'
elif z in('tapinak','atolye','modern'):
    if z=='tapinak':
        siva=M('siva',(.74,.36,.20),.85,0,2.2,.25,.3,18,(.58,.26,.15));krem=M('krem',(.86,.72,.50),.85,0,2,.2,.3,18);ahs=M('ahs',(.30,.15,.065),.55,0,3,.45,.3,25)
        kutu(0,1.8,.32,14,.4,5.6,krem,0);kutu(0,1.585,.32,14,.03,1.5,siva,0);kutu(0,1.57,1.82,14,.05,.09,mermer)
        # döşeme
        for i in range(-6,7):
            for j in range(-3,8): kutu(i*.92,-1.2-j*.92+.1,-.12,.905,.905,.12,(mermer if (i*7+j*5)%3 else tas),.012)
        for i,(d,h) in enumerate(((1.0,.0),(.72,.105),(.44,.21))): kutu(0,1.75-(1-d)*.0,h,14,(d+.55)*1.35,.107,mermer)
        # kapı
        X=-1.05;kutu(X,1.56,.32,2.0,.12,3.0,mermer);kutu(X,1.50,.32,1.66,.06,2.74,ahs);kutu(X,1.5,3.32,2.35,.36,.2,mermer)
        for i in range(-1,2,2):
            for j in range(4):
                kutu(X+i*.41,1.46,.42+j*.66,.62,.05,.56,ahs,.02)
                for a in(-.24,.24):
                    for b in(.07,.49):
                        torna([(.028,0),(.02,.018),(0,.025)],altin,0,0).location=(X+i*.41+a,1.42,.42+j*.66+b)
                        bpy.context.view_layer.objects;S.collection.objects[-1].rotation_euler=(math.pi/2,0,0)
            boru([(X+i*.09+.07*math.cos(t*math.pi/8),1.40,1.62+.07*math.sin(t*math.pi/8)) for t in range(17)],.013,altin)
        for x in(-2.75,.62*4.0,): sutun(x,.62,.24,4.3)
        kutu(0,.62,4.3,14,.75,.45,mermer);kutu(0,.5,4.75,14,1.1,.16,mermer)
        kaide(1.12,.1,.62,.78);urn(1.12,.1,.78,.82);tekne(1.12,-.52,.42,.72);kutu(1.12,-.50,0,.26,.26,.44,mermer)
        dunya((.32,.55,.92),.75);isik('SUN',(-4,-6,7),(0,0,0),3.6,(1,.9,.74),.03)
        kamera((0,-6.3,1.55),(0,0,1.55),1500,2000,41,sy=.035)
    elif z=='atolye':
        siva=M('siva',(.80,.62,.40),.88,0,1.8,.25,.35,14);ahs=M('ahs',(.36,.19,.085),.55,0,3,.45,.3,25);kil=M('kil',(.62,.27,.13),.7,0,5,.3,.15,30);par=M('par',(.88,.74,.48),.85,0,5,.2,.1,40)
        kutu(0,1.8,0,12,.3,9,siva,0)
        for i in range(-6,7):
            for j in range(-3,8): kutu(i*.72+(j%2)*.36,-1-j*.72+1.6,-.1,.705,.705,.1,tas,.018)
        for x in range(-3,4): kutu(x*1.15,.4,3.55,.17,4,.2,ahs,.02)
        # pencere: gök ışıklı niş
        gk=M('gk',(.45,.70,.95),1,0,1.5,.2,0,em=1.6);kutu(-1.35,1.64,1.75,.95,.02,1.2,gk,0)
        for a,b,c,d in((-1.35,1.67,1.1,.09),(-1.35,2.95,1.1,.09)): kutu(a,1.6,b,c,.14,d,ahs)
        for x in(-1.87,-1.35,-.83): kutu(x,1.6,1.7,.07,.12,1.3,ahs)
        r=random.Random(4)
        CP=[yum([(0,0),(.09,0),(.10,.02),(.17,.14),(.16,.24),(.08,.33),(.075,.38),(.10,.41),(.085,.41),(.06,.36)]),yum([(0,0),(.07,0),(.13,.08),(.14,.15),(.10,.2),(.115,.22),(.09,.21)]),yum([(0,0),(.05,0),(.09,.10),(.08,.25),(.035,.36),(.035,.45),(.05,.47),(.03,.46)])]
        for h in(1.75,2.35):
            kutu(1.25,1.5,h,1.9,.32,.055,ahs)
            for i in range(6): torna(CP[r.randrange(3)],r.choice([kil,bronz,kil,par]),.42+i*.33+r.uniform(-.03,.03),1.48,h+.055)
        # tezgâh
        kutu(0,.75,.82,4.4,.8,.08,ahs)
        for x in(-2.0,-.6,.6,2.0):
            for y in(.45,1.05): kutu(x,y,0,.10,.10,.82,ahs)
        kutu(0,.75,.25,4.2,.6,.05,ahs)
        for i in range(8): torna(CP[i%3],[kil,bronz,par][i%3],-1.8+i*.5,.85,.30)
        for i in range(5): boru([(-1.9+i*.10,.62,.945+.05*(i%2)),(-1.5+i*.10,.75,.945+.05*(i%2))],.036,par)
        urn(1.55,.8,.90,.42);torna(CP[1],kil,-.75,.7,.90);boru([(-.75,.7,1.0),(-.70,.66,1.32)],.008,par)
        for i in range(4): torna([(.05+.035*i,0),(.06+.035*i,0),(.06+.035*i,.03),(.05+.035*i,.03),(.05+.035*i,0)],bronz,.75,.62,.90+.0*i)
        isik('AREA',(-2.6,-1.6,3.2),(0,.8,1),150,(1,.88,.70),1.2);isik('AREA',(2.6,-3.2,2.6),(0,.5,1.2),80,(1,.86,.7),2.4);dunya((.6,.5,.4),.55)
        kamera((0,-5.6,1.5),(0,0,1.5),1500,2000,41,sy=.02)
    else:
        duv=M('duv',(.52,.62,.68),.9,0,2,.08,.1,30);yer=M('yer',(.55,.55,.54),.25,0,3,.15,.02,40);kir=M('kir',(.70,.035,.03),.28,0,2,.12,.02,40);koyu=M('koyu',(.02,.02,.025),.4,0,2,.1,0)
        kutu(0,1.8,0,14,.2,9,duv,0);kutu(0,1.68,0,14,.04,.14,M('sp',(.85,.85,.83),.5),.01)
        for i in range(-6,7):
            for j in range(-3,8): kutu(i*.82,1.3-j*.82,-.05,.81,.81,.05,yer,.006)
        kutu(.95,1.3,0,1.5,.8,2.55,kir,.05);kutu(.78,.885,.72,.98,.06,1.62,koyu,.02);kutu(.95,.88,.18,1.1,.05,.36,koyu,.03);kutu(1.48,.885,1.05,.26,.05,.72,M('gr',(.55,.56,.58),.35,.7),.015)
        for i in range(3):
            for j in range(4): kutu(1.41+i*.07,.855,1.42+j*.07,.05,.015,.05,M('t%d%d'%(i,j),(.9,.9,.88),.5),.006)
        kutu(1.48,.855,1.22,.15,.015,.02,koyu,.003);kutu(1.48,.85,1.30,.20,.015,.07,M('ek',(.1,.75,.35),.5,em=2.2),.004)
        R=[(.85,.06,.05),(.05,.35,.75),(.10,.62,.22),(.95,.65,.08),(.55,.12,.60),(.92,.92,.90)];ku=[M('ku%d'%i,c,.3,.25,2,.06,0) for i,c in enumerate(R)];gu=M('gu',(.8,.8,.82),.25,1)
        ic=M('ic',(.93,.95,.97),.7,em=.5);kutu(.78,.86,.76,.90,.02,1.54,ic,0)
        for j in range(5):
            kutu(.78,.80,.80+j*.30,.90,.14,.018,gu,.003)
            for i in range(6): torna([(0,0),(.042,0),(.05,.012),(.05,.165),(.042,.18)],ku[(i*2+j*5)%6],.415+i*.146,.78,.818+j*.30,40);torna([(.043,.18),(0,.178)],gu,.415+i*.146,.78,.818+j*.30,40)
        for x in(.30,1.26): kutu(x,.80,.74,.03,.16,1.6,kir,.006)
        kutu(.78,.80,2.31,.99,.16,.03,kir,.006);kutu(.78,.80,.72,.99,.16,.03,kir,.006)
        # bank ve bitki
        kutu(-1.75,1.15,.42,1.5,.5,.09,M('bnk',(.62,.40,.20),.45,0,3,.35,.1,25),.02)
        for x in(-2.35,-1.15): kutu(x,1.15,0,.07,.4,.42,koyu)
        torna(yum([(0,0),(.17,0),(.23,.35),(.25,.42),(.21,.42)]),M('sak',(.88,.86,.82),.5),-.62,1.35);yp=M('yp',(.06,.26,.07),.5,0,4,.4,.05);q=random.Random(2)
        for i in range(34):
            a=q.uniform(0,6.28);l=q.uniform(.35,.7);k=q.uniform(.5,1);V=[];F=[]
            for t in range(8):
                u=t/7;rr=l*u*k*.75;h=.42+l*(1.5*u-.75*u*u*k*1.6);w=.055*math.sin(math.pi*min(1,u*.93+.07));cx,cy=-.62+rr*math.cos(a),1.35+min(rr*math.sin(a),.3)
                V+=[(cx-w*math.sin(a),cy+w*math.cos(a),h),(cx+w*math.sin(a),cy-w*math.cos(a),h)]
            mesh('y',V,[(2*t,2*t+1,2*t+3,2*t+2) for t in range(7)],yp)
        af=M('af',(.95,.55,.15),.6,0,1.4,.5,0,c2=(.12,.35,.62));kutu(-1.75,1.68,1.35,1.15,.03,1.5,koyu);kutu(-1.75,1.66,1.40,1.05,.03,1.4,af,0)
        isik('AREA',(-1,-2,4.6),(0,.8,.8),260,(1,.97,.92),3);isik('AREA',(3,-3,2.5),(0,.8,1),80,(.85,.92,1),2);dunya((.7,.78,.9),.5)
        kamera((-.12,-5.0,1.5),(-.12,0,1.5),1500,2000,46,sy=.02)
bpy.ops.render.render(write_still=True)
