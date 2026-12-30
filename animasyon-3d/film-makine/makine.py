"""Pascal'in hesap makinesi ve cep hesap makinesi: parca parca. python3 makine.py <cekim> klasor olcek isin bas,son,adim"""
import sys,os,math,numpy as np,bpy,mekan as M
from mathutils import Matrix,Vector
cek,cik,olc,isin=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); a0,b0,ad0=[int(v) for v in sys.argv[5].split(',')]
sc=M.basla(1080,1920,isin,olc); rad=math.radians; S=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(1,max(0,(t-a)/(b-a))))
def mal(ad,c,p=.3,me=0,puruz=0,ol=60,em=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=p; b.inputs['Metallic'].default_value=me
    if puruz: x=n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=ol; x.inputs['Detail'].default_value=6; u=n.new('ShaderNodeBump'); u.inputs['Strength'].default_value=puruz; u.inputs['Distance'].default_value=.01; L=m.node_tree.links.new; L(x.outputs[0],u.inputs['Height']); L(u.outputs[0],b.inputs['Normal']); r=n.new('ShaderNodeMapRange'); r.inputs[3].default_value=max(.05,p-.10); r.inputs[4].default_value=p+.16; L(x.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness'])
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    return m
pir=mal('pirinc',(.78,.50,.17),.26,1,.12,45); pir2=mal('pirinc2',(.62,.36,.12),.34,1,.2,60); cel=mal('celik',(.46,.47,.50),.28,1,.12,70); fild=mal('fildisi',(.80,.72,.55),.5,0,.1,80); sy=mal('siyah',(.015,.012,.010),.5); ahk=M.malzeme('ahk',(.055,.022,.010),(.20,.085,.035),1.6,.32,.25,26); masa=mal('masa',(.17,.09,.042),.42,0,.2,8)
def nes(P,F,m,ad='n',duz=False):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,p)) for p in P],[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[duz]*len(me.polygons)); o=bpy.data.objects.new(ad,me); sc.collection.objects.link(o); return o
def pah(o,w=.012,s=2): m=o.modifiers.new('b','BEVEL'); m.width=w; m.segments=s; m.limit_method='ANGLE'; m.angle_limit=rad(35); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
def kutu(b,m,w=.015): x,y,z=[q/2 for q in b]; P=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)]; return pah(nes(P,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m),w)
def prizma(poly,z0,z1,m,delik=None,w=.006):
    "2B kontur + istege bagli ic delikler (curve ile)"
    c=bpy.data.curves.new('p','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=(z1-z0)/2; c.bevel_depth=w; c.bevel_resolution=1; c.offset=-w
    for q in [poly]+(delik or []): s=c.splines.new('POLY'); s.points.add(len(q)-1); [s.points[i].co.__setitem__(slice(0,4),(q[i][0],q[i][1],0,1)) for i in range(len(q))]; s.use_cyclic_u=True
    c.materials.append(m); o=bpy.data.objects.new('p',c); sc.collection.objects.link(o); return o
daire=lambda r,n=64,x=0,y=0:[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def disli(r,dis,h,m,ic=.06,kol=0,boy=.05):
    q=[]; 
    for i in range(dis):
        for f,rr in((-.30,r-boy),(-.17,r),(.17,r),(.30,r-boy)): a=2*math.pi*(i+f)/dis; q.append((rr*math.cos(a),rr*math.sin(a)))
    D=[daire(ic,28)]
    for k in range(kol): a0_,a1=2*math.pi*(k+.14)/kol,2*math.pi*(k+.86)/kol; R0,R1=ic+.07,r-boy-.06; D.append([(R1*math.cos(a),R1*math.sin(a)) for a in np.linspace(a0_,a1,14)]+[(R0*math.cos(a),R0*math.sin(a)) for a in np.linspace(a1,a0_,8)])
    return prizma(q,0,h,m,D)
def sil(r,h,m,n=40): P=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for z in(-h/2,h/2) for i in range(n)]; return pah(nes(P,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m),min(.008,h/5))
def yazi(t,b,m,yuk=.004): c=bpy.data.curves.new('y','FONT'); c.body=str(t); c.size=b; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=yuk; c.materials.append(m); o=bpy.data.objects.new('y',c); sc.collection.objects.link(o); return o
Tr=Matrix.Translation; Ro=lambda a,e:Matrix.Rotation(a,4,e)
class Grup:   # parcalar: [(nesne, yerel matris)]
    def __init__(s): s.p=[]
    def ekle(s,o,m=Matrix()): s.p.append((o,m)); return o
    def koy(s,W):
        for o,m in s.p: o.matrix_world=W@m
nn=6; AR=.70; xs=[(i-(nn-1)/2)*AR for i in range(nn)]; EN,DER,YK=nn*AR+.42,1.72,1.02; DY,PY=-.34,.52
def pascal():
    G={}; g=Grup(); t=.09
    for b,p in(((EN,t,YK),(0,-DER/2,YK/2)),((EN,t,YK),(0,DER/2,YK/2)),((t,DER,YK),(-EN/2,0,YK/2)),((t,DER,YK),(EN/2,0,YK/2)),((EN,DER,.07),(0,0,.035)),((EN+.16,DER+.16,.06),(0,0,.0))): g.ekle(kutu(b,ahk),Tr(p))
    G['kutu']=g; g=Grup(); de=[daire(.245,60,x,DY) for x in xs]+[[(x-.125,PY-.10),(x+.125,PY-.10),(x+.125,PY+.10),(x-.125,PY+.10)] for x in xs]; w,h=(EN+.03)/2,(DER+.03)/2; g.ekle(prizma([(-w,-h),(w,-h),(w,h),(-w,h)],0,.045,pir,de,.008))
    for x in xs:
        g.ekle(prizma(daire(.325,72),0,.02,pir2,[daire(.25,60)],.004),Tr((x,DY,.032)))
        for k in range(10): a=math.pi/2-2*math.pi*(k+.5)/10-.9; g.ekle(yazi(k,.075,sy),Tr((x+.287*math.cos(a),DY+.287*math.sin(a),.045)))
        g.ekle(prizma([(-.165,-.14),(.165,-.14),(.165,.14),(-.165,.14)],0,.02,pir2,[[(-.128,-.103),(.128,-.103),(.128,.103),(-.128,.103)]],.004),Tr((x,PY,.03))); g.ekle(sil(.016,.04,cel,16),Tr((x+.35,DY+.42,.03)) if x!=xs[-1] else Tr((x+.30,DY+.42,.03)))
    for sx in(-1,1):
        for sy_ in(-1,1): g.ekle(sil(.034,.03,cel,20),Tr((sx*(w-.09),sy_*(h-.09),.03)))
    G['kapak']=g
    for i,x in enumerate(xs):
        g=Grup(); g.ekle(disli(.243,10,.035,pir,.05,10,.018)); g.ekle(sil(.05,.07,cel),Tr((0,0,.01))); G['kadran',i]=g   # parmak carki
        g=Grup(); g.ekle(sil(.022,.62,cel,24),Tr((0,0,-.02))); g.ekle(disli(.25,20,.05,pir,.03,5,.045),Tr((0,0,-.16))); g.ekle(sil(.07,.10,pir2),Tr((0,0,-.05))); [g.ekle(sil(.013,.12,cel,12),Tr((.205*math.cos(a),.205*math.sin(a),-.23))) for a in np.arange(10)*2*math.pi/10]; G['tac',i]=g   # tac disli
        g=Grup(); ek=Ro(rad(90),'X'); g.ekle(sil(.02,1.05,cel,24),Tr((0,.02,0))@ek)
        for y_ in(-.26,-.12): g.ekle(sil(.115,.02,pir2),Tr((0,y_,0))@ek)
        [g.ekle(sil(.013,.16,cel,12),Tr((.088*math.cos(a),-.19,.088*math.sin(a)))@ek) for a in np.arange(5)*2*math.pi/5]; g.ekle(disli(.20,20,.045,pir,.03,4,.035),Tr((0,.10,0))@ek)   # fener disli
        R=.205; g.ekle(prizma([(R/math.cos(math.pi/10)*math.cos(math.pi/2+math.pi/10+2*math.pi*k/10),R/math.cos(math.pi/10)*math.sin(math.pi/2+math.pi/10+2*math.pi*k/10)) for k in range(10)],0,.26,fild,None,.004),Tr((0,PY-.0,0))@Ro(rad(90),'X'))
        for k in range(10): g.ekle(yazi(k,.17,sy,.003),Ro(-2*math.pi*k/10,'Y')@Tr((0,PY,R+.002)))
        [g.ekle(sil(.085,.02,pir2),Tr((0,PY+s_*.142,0))@ek) for s_ in(-1,1)]; G['tambur',i]=g
        if i<nn-1:
            g=Grup(); g.ekle(prizma([(-.02,-.05),(.30,-.03),(.33,.02),(.30,.05),(.06,.05),(.02,.30),(-.05,.30),(-.05,.0)],0,.04,cel,[daire(.022,20,.0,.0)],.004),Ro(rad(90),'X')); g.ekle(sil(.045,.09,pir2),Tr((.29,0,.01))@Ro(rad(90),'X')); g.ekle(sil(.018,.13,cel,16),Ro(rad(90),'X')); G['kol',i]=g   # sautoir: elde tasiyan kol
    g=Grup(); g.ekle(sil(.022,.95,cel,20),Tr((0,0,.55))); g.ekle(sil(.045,.62,ahk,24),Tr((0,0,.98))); g.ekle(sil(.05,.03,pir),Tr((0,0,.66))); G['kalem']=g
    return G
def poz_pascal(G,acil,deg,kal=None,t=0,kapak=True):
    "acil 0-1 parca ayrilma; deg: hane degerleri (surekli); parcalar sirayla cikar"
    p=lambda a,b:S(a,b,acil); W=Matrix(); sal=lambda k:.03*math.sin(t*1.6+k*1.3)*p(.5,1)
    G['kutu'].koy(Tr((0,0,-.0)))
    if kapak: G['kapak'].koy(Tr((0,0,YK-.02+3.05*p(0,.42)+sal(0)))@Ro(rad(0),'X'))
    else: G['kapak'].koy(Tr((0,0,60)))
    for i,x in enumerate(xs):
        d=deg[i]; s_=.5*abs(i-2.5)/2.5; ex=x*(1+.0*acil)
        G['kadran',i].koy(Tr((ex,DY,YK+.005+3.95*p(.0,.5)+sal(i)+ (60 if not kapak else 0)))@Ro(-2*math.pi*d/10,'Z')); G['tac',i].koy(Tr((ex,DY,YK-.30+2.15*p(.12+.04*i,.62+.04*i)+sal(i+2)))@Ro(-2*math.pi*d/10,'Z')); G['tambur',i].koy(Tr((ex,.045,YK-.248+1.02*p(.22+.04*i,.72+.04*i)+sal(i+4)))@Ro(2*math.pi*d/10,'Y'))
        if i<nn-1: q=deg[i+1]%10; vur=S(8.6,9.,q)*(1-S(9.55,9.95,q)) if q>8 else 0; G['kol',i].koy(Tr((ex+.30,-.02+.0,YK-.50+.0+.42*p(.3+.03*i,.8+.03*i)-.75*p(.3,.9)*0+sal(i+7)))@Ro(rad(-24*vur),'Y'))
    if kal is None: G['kalem'].koy(Tr((0,0,90)))
    else: G['kalem'].koy(kal)
def ortam(guc=1.):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; b=n.get('Background') or n.new('ShaderNodeBackground'); b.inputs[0].default_value=(.05,.045,.05,1); b.inputs[1].default_value=.7
    gx,gy=np.meshgrid(np.linspace(-16,16,200),np.linspace(-9,9,120)); q=np.stack([gx,gy,0*gx],-1); tah=np.minimum(np.mod(gy+9,1.5),1.5-np.mod(gy+9,1.5)); M.izgara('masa',np.stack([gx,gy,-.05+.006*M.fbm(q,1.1,4)-.03*np.exp(-(tah/.03)**2)],-1),masa)
    M.isik((-5.5,-3.5,6.5),(0,0,1),620*guc,2.4,(1,.80,.55)); M.isik((5.5,1.5,5.5),(0,0,1.2),260*guc,3.2,(.62,.76,1.)); M.isik((0,5.5,4.5),(0,0,1.5),300*guc,3.5,(1,.72,.42)); M.isik((0,-7,3.2),(0,0,1.4),90*guc,4,(1,.92,.82))
    dv=mal('dv',(.08,.058,.045),.95); gx,gz=np.meshgrid(np.linspace(-18,18,80),np.linspace(-1,16,60)); M.izgara('dv',np.stack([gx,8.8+.10*M.fbm(np.stack([gx,gz,0*gx],-1),.8,5),gz],-1),dv)
    for x,y,h in((-3.6,4.6,1.5),(3.9,5.4,1.0),(4.7,4.4,.7)): # mumlar
        o=M.cevir([(.001,0),(.16,0),(.155,h*.95),(.12,h),(.001,h-.03)],mal('mum%f'%x,(.80,.70,.50),.5),40,'mum'); o.location=(x,y,-.03); o=M.cevir([(.001,0),(.055,.06),(.07,.14),(.04,.30),(.001,.46)],mal('al%f'%x,(1,.50,.14),.5,0,0,1,22),20,'al'); o.location=(x,y,h+.02); M.nokta((x,y,h+.35),55,.10,(1,.55,.20))
    for i in range(7): # arkada kagitlar
        q=np.random.default_rng(i); gx,gy=np.meshgrid(np.linspace(-.8,.8,20),np.linspace(-1.1,1.1,26)); o=M.izgara('kag',np.stack([gx,gy,.02+.012*i+.05*M.fbm(np.stack([gx,gy,0*gx+i],-1),.9,3)],-1),mal('kag%d'%i,(.70,.60,.42),.8)); o.location=(q.uniform(-4.2,4.2),q.uniform(2.6,5.2),0); o.rotation_euler=(0,0,q.uniform(-1,1))
def cep():
    "cep hesap makinesi"
    G={}; ks=mal('kasa',(.035,.04,.05),.38,0,.06,300); on=mal('on',(.10,.11,.13),.32,0,.05,300); gri=mal('tus',(.62,.64,.66),.4); tur=mal('tus2',(.90,.30,.05),.4); pcb=mal('pcb',(.01,.13,.06),.35); lcd=mal('lcd',(.42,.50,.38),.25); alt=mal('altin',(.85,.60,.22),.25,1); pil=mal('pil',(.72,.74,.76),.22,1); lst=mal('lst',(.45,.46,.48),.7)
    rr=lambda w,h,r,n=10:[(sx*(w-r)+r*math.cos(a),sy_*(h-r)+r*math.sin(a)) for sx,sy_,b in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for a in np.linspace(rad(b),rad(b+90),n)]
    W_,H_=1.05,1.70; T=[(c,r_) for r_ in range(5) for c in range(4)]; yer=lambda c,r_:(-.72+.48*c,.42-.42*r_); g=Grup(); g.ekle(prizma(rr(W_,H_,.16),0,.16,ks,None,.03),Tr((0,0,.10))); g.ekle(sil(.24,.05,pil,48),Tr((.45,1.2,.13))); G['kasa']=g
    g=Grup(); g.ekle(prizma(rr(W_-.10,H_-.12,.10),0,.03,pcb,None,.004)); g.ekle(kutu((.42,.42,.03),sy),Tr((-.1,1.0,.025))); [g.ekle(kutu((.10,.02,.02),cel,.003),Tr((-.1+s_*.25,.85+.06*k,.018))) for s_ in(-1,1) for k in range(6)]; [g.ekle(sil(.13,.012,alt,30),Tr((*yer(c,r_),.022))) for c,r_ in T]; [g.ekle(kutu((.012,.9,.008),alt,.002),Tr((-.85+.09*k,.95,.02))) for k in range(6)]; [g.ekle(kutu((.09,.05,.05),pir2,.004),Tr((.35+.14*(k%3),.72+.14*(k//3),.012))) for k in range(5)]; G['pcb']=g
    g=Grup(); g.ekle(prizma(rr(W_-.12,1.10,.08),0,.03,lst,None,.006),Tr((0,-.42,0))); [g.ekle(sil(.12,.07,lst,24),Tr((*yer(c,r_),.03))) for c,r_ in T]; G['lastik']=g
    g=Grup(); ye='789÷456×123-0.=+C%√M'
    ad_=['7','8','9','÷','4','5','6','×','1','2','3','-','0','.','=','+','C','%','M','±']
    for (c,r_),a in zip(T,ad_): g.ekle(prizma(rr(.175,.14,.05),0,.10,tur if a=='=' else gri,None,.018),Tr((*yer(c,r_),0))); g.ekle(yazi(a,.17,sy,.002),Tr((*yer(c,r_),.072)))
    G['tus']=g; g=Grup(); g.ekle(prizma(rr(W_,H_,.16),0,.10,on,[rr(.195,.16,.05)and[(x+yer(c,r_)[0],y+yer(c,r_)[1]) for x,y in rr(.195,.16,.05)] for c,r_ in T]+[[(-.82,.92),(.82,.92),(.82,1.42),(-.82,1.42)]],.025)); G['on']=g
    g=Grup(); g.ekle(kutu((1.72,.58,.04),lcd,.006),Tr((0,1.17,0))); g.ekle(yazi('12',.44,sy,.003),Tr((.48,1.16,.024))); G['lcd']=g; return G
def poz_cep(G,e,t=0):
    p=lambda a,b:S(a,b,e); sal=lambda k:.03*math.sin(t*1.7+k); [G[k].koy(Tr((0,0,z+u*p(a,b)+sal(j)))) for j,(k,z,u,a,b) in enumerate((('kasa',0,0,0,1),('pcb',.20,.95,.2,.85),('lastik',.25,1.75,.14,.75),('tus',.34,2.5,.08,.65),('lcd',.31,2.9,.05,.6),('on',.31,3.75,0,.5)))]
def kam(az,el,dis,hd,mm):
    c=sc.camera
    if not c: c=M.kamera((0,-5,3),(0,0,0),mm)
    c.data.lens=mm; h=Vector(hd); p=h+Vector((math.sin(rad(az))*math.cos(rad(el)),-math.cos(rad(az))*math.cos(rad(el)),math.sin(rad(el))))*dis; c.location=p; c.rotation_euler=(h-p).to_track_quat('-Z','Y').to_euler()
ortam(); FPS=24; ll=lambda a,b,u:a+(b-a)*u
G=cep() if cek=='cep' else pascal(); SUR=dict(kadran=3.4,acil=5.0,elde=2.7,cep=3.2)[cek]
bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT')
for o in list(sc.objects):
    if o.type in('CURVE','FONT') or (o.type=='MESH' and o.modifiers): o.select_set(True); bpy.context.view_layer.objects.active=o
bpy.ops.object.convert(target='MESH')
def yuru(n):
    t=n/FPS; d=[0,0,0,0,0,0]
    if cek=='kadran': # 7 cevir, sonra 5 daha: 12
        u=7*S(.35,1.25,t)+5*S(1.95,2.75,t); d[5]=u; d[4]=S(1.95+.8*.55,1.95+.8*.68,t); f=S(.1,.35,t)*(1-S(1.3,1.5,t))+S(1.7,1.92,t)*(1-S(2.8,3.0,t))
        # kalem carkin kolunda doner; ikinci turda basa gelir
        a0=math.pi/2-.55; w=7*S(.35,1.25,t) if t<1.6 else 5*S(1.95,2.75,t); r_=.18; a=a0-2*math.pi*w/10; K_=Tr((xs[5]+r_*math.cos(a),DY+r_*math.sin(a),YK+.55*(1-f)-.24))@Ro(rad(16),'X')@Ro(rad(14),'Y'); poz_pascal(G,0,d,K_,t); u=S(0,4,t); kam(ll(12,4,u),ll(50,56,u),ll(4.3,3.6,u),(xs[5]-.42,.08,YK),27)
    elif cek=='acil': d=[0,0,0,0,1,2]; e=S(.15,3.1,t); poz_pascal(G,e,d,None,t); u=S(0,6,t); kam(ll(16,-34,u),ll(42,29,S(0,3.2,t)),ll(8.6,10.4,S(0,3,t)),(0,0,ll(.7,2.30,S(.1,3,t))),24)
    elif cek=='elde': # kapaksiz: 9 -> 0, kol vurur, yandaki 1 artar
        v=7+3*(S(.35,.75,t)+S(1.0,1.4,t)+S(1.7,2.2,t))/3*1.0; v=7+S(.35,.7,t)+S(1.0,1.35,t)+S(1.75,2.2,t); d=[0,0,0,0,S(1.95,2.2,t),v]; poz_pascal(G,0,d,None,t,False); u=S(0,3.2,t); kam(ll(-20,-8,u),ll(40,46,u),ll(3.3,2.75,u),(xs[4]+.20,.22,YK-.25),27)
    else: e=S(.45,2.2,t); poz_cep(G,e,t); u=S(0,3.6,t); kam(ll(-6,24,u),ll(62,16,S(.3,2.2,t)),ll(6.6,8.8,S(.3,2.2,t)),(0,0,ll(.2,1.95,S(.3,2.2,t))),24)
sc.render.use_persistent_data=True; sc.cycles.use_light_tree=False; sc.cycles.max_bounces=3; sc.cycles.denoising_quality='BALANCED'; os.makedirs(cik,exist_ok=True)
for n in range(a0,min(b0,int(SUR*FPS)),ad0):
    y=f'{cik}/{n:03d}.png'
    if not os.path.exists(y): yuru(n); M.ciz(y)
