"""Magarada gece atesi. python3 ornek_ates.py cikti.png olcek isin [plaka|duman|alev] [bas son adim]  (duman: klasore seffaf kareler)"""
import sys,math,os,numpy as np,bpy; import mekan as M
cik,olc,isin,tur=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
M.basla(1080,1920,isin,olc); r=np.random.default_rng(7); D=tur in('duman','alev','maske'); X0,Y0=0.05,.9
kaya=M.malzeme('kaya',(.10,.075,.055),(.40,.31,.23),.55,.88,.9,26); toprak=M.malzeme('toprak',(.10,.066,.042),(.30,.21,.135),1.6,.95,.8,30); is_=M.malzeme('is',(.012,.010,.009),(.10,.065,.04),7,.9,1.,9); kil=M.malzeme('kil',(.16,.060,.028),(.40,.19,.095),5,.72,.35,22); kul=M.malzeme('kul',(.05,.045,.042),(.30,.28,.26),6,1,.6,12)
z1=(lambda x,y:0.) if D else M.magara(kaya,toprak,2.5,.02,9,3)
H=[]
def tasg(): 
    n0=set(bpy.data.objects); 
    aci=iter(np.linspace(0,6.28,15)[:-1]); M.taslar(14,lambda q:(lambda a:(X0+.41*math.cos(a)+q.normal(0,.015),Y0+.41*math.sin(a),.045))(next(aci)),lambda q:q.uniform(.085,.12),kaya,3); H.extend(set(bpy.data.objects)-n0)
tasg()
for k in range(7):
    a=k*.9+.2; e=np.array([X0+.30*math.cos(a),Y0+.30*math.sin(a),.06]); u=np.array([X0+.05*math.cos(a+2.6),Y0+.05*math.sin(a+2.6),.24+.02*k]); P=[]; ek=(u-e)/np.linalg.norm(u-e); s1=np.cross(ek,[0,0,1]); s1/=np.linalg.norm(s1); s2=np.cross(ek,s1); f=np.linspace(0,6.283,28,endpoint=False)
    for i in range(40): P.append(e+(u-e)*i/39*1.1+(.036*(1-.25*i/39)*(0.02 if i in(0,39) else 1))*(np.cos(f)[:,None]*s1+np.sin(f)[:,None]*s2))
    P=np.array(P); P=P+(.007*M.fbm(P*np.array([1,1,1]),22,4,.55,k,True))[...,None]*np.array([.5,.5,1]); H.append(M.izgara('odun',P,is_,True))
if not D:
    q=np.linspace(0,1,40)[:,None]*.34; f=np.linspace(0,6.283,90,endpoint=False); P=np.stack([X0+q*np.cos(f),Y0+q*np.sin(f),z1(X0,Y0)+.035*(1-(q/.34)**2)+0*f],-1); P[...,2]+=.012*M.fbm(P,14,4,.6,2); M.izgara('kul',P,kul,True)
    kor=bpy.data.materials.new('kor'); kor.use_nodes=True; n=kor.node_tree.nodes; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(.02,.01,.01,1); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=7; ra=n.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.42; ra.color_ramp.elements[0].color=(0,0,0,1); ra.color_ramp.elements[1].position=.66; ra.color_ramp.elements[1].color=(1,.10,.006,1); L=kor.node_tree.links.new; L(no.outputs[0],ra.inputs[0]); L(ra.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.7
    M.taslar(150,lambda q:(X0+q.normal(0,.11),Y0+q.normal(0,.11),z1(X0,Y0)+.035+abs(q.normal(0,.02))),lambda q:q.uniform(.010,.034),kor,8)
    yer=lambda q:(lambda x,y:(x,y,z1(x,y)))(q.normal(0,1.1),q.uniform(-1.3,6)); M.taslar(1300,yer,lambda q:.004+.024*q.random()**5,kaya,1)
    M.taslar(60,lambda q:(lambda x,y:(x,y,z1(x,y)+.02))(q.choice([-1,1])*q.uniform(1.05,2.1),q.uniform(.0,8)),lambda q:.05+.22*q.random()**2.2,kaya,2)
    gx,gz=np.meshgrid(np.linspace(-3.2,3.2,420),np.linspace(-.4,3.6,300)); P=np.stack([gx,3.0+0*gx-.35*(gx/2.2)**2,gz],-1); P[...,1]+=.55*M.fbm(P,.7,5,.52,21)+.22*M.fbm(P,1.7,5,.5,23,True)-.28*np.clip(gz-1.6,0,3)**1.5; M.izgara('duvar',P,kaya)
    # canak comlek
    t=np.linspace(0,1,60); pr=[(.001,.0)]+[(.10+.155*math.sin(math.pi*min(1,u*1.02)**.80)*(1 if u<.8 else 1)-.02*u,.46*u) for u in t]+[(.115,.475),(.128,.50),(.118,.505),(.10,.48),(.09,.42),(.12,.3),(.05,.05)]
    k=M.cevir(pr,kil); k.scale=(.86,)*3; k.location=(.50,1.38,z1(.50,1.38)-.005); m=k.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1
    pr=[(.001,0)]+[(.07+.10*u**.6,.12*u) for u in t[::3]]+[(.165,.125),(.155,.12)]+[(.06+.09*u**.6,.02+.095*u) for u in t[::-3]]+[(.001,.02)]; k=M.cevir(pr,kil,96,'kase',.004,5); k.scale=(.8,)*3; k.location=(.36,.24,z1(.36,.24)-.002); k.rotation_euler=(.05,.03,0)
    # yigilmis odun
    for k in range(9):
        a0=np.array([-1.0+.02*k,1.05+.10*(k%4)+.05*(k//4),.06+.085*(k//4)]); u=a0+np.array([.62,.10*r.normal(),.0]); f=np.linspace(0,6.283,36,endpoint=False); P=np.array([a0+(u-a0)*i/59+(.047*(0.02 if i in(0,59) else 1))*np.stack([0*f,np.cos(f),np.sin(f)],-1) for i in range(60)]); P=P+(.010*M.fbm(P*np.array([.25,1,1]),24,4,.55,k+20,True))[...,None]*np.array([0,.6,1]); M.izgara('od',P,M.malzeme('odun%d'%k,(.055,.030,.016),(.20,.115,.06),6,.9,.8,10),True)
    M.nokta((X0,Y0,.60),105,.16,(1,.47,.16)); M.nokta((X0+.05,Y0-.05,.22),12,.10,(1,.30,.06)); M.isik((0,7,2.2),(0,1,.5),7,2,(.35,.5,1.)) if 0 else M.isik((-1.6,1.2,2.3),(.3,2.6,.9),5,.8,(.38,.52,1.)); M.isik((-1.5,-1.8,1.9),(0,1,.3),3.2,1.5,(.4,.55,1.))
w=bpy.data.worlds.new('w'); M.sc.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.05,.08,.2,1); b.inputs[1].default_value=.0 if D else .03
M.kamera((.10,-2.05,.92),(.05,1.2,.40),32,(X0,Y0-.2,.25),4 if not D else 40)
if not D: M.ciz(cik,derinlik=True)
elif tur=='maske': # alevin onunde kalan tas ve odunlar
    for o in list(H):
        v=np.array([(o.matrix_world@__import__('mathutils').Vector(c))[1] for c in o.bound_box]).mean(); o.hide_render=bool(v>Y0-.02)
    M.isik((0,-2,2),(0,1,0),50,2); M.ciz(cik,True)
else:
    os.makedirs(cik,exist_ok=True); M.sc.cycles.volume_bounces=0; M.sc.cycles.volume_step_rate=1.0; M.sc.cycles.volume_max_steps=48 if tur=='alev' else 40; M.sc.cycles.max_bounces=1; M.sc.render.use_persistent_data=True; R=M.sc.render; R.use_border=True; R.use_crop_to_border=False; R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=(.27,.76,.28,.62) if tur=='alev' else (.0,1.,.40,1.); M.sc.cycles.use_adaptive_sampling=False
    for o in H: o.is_holdout=True
    M.nokta((X0,Y0,.30),60,.12,(1,.5,.2)); M.isik((-1.2,.2,2.2),(0,1,1.4),45,1,(.45,.6,1.))
    a,b_,ad=[int(v) for v in sys.argv[5:8]]; y=None
    for i in range(a,b_,ad):
        f=f'{cik}/{i:04d}.png'
        if os.path.exists(f): continue
        if y: [bpy.data.objects.remove(q) for q in y]
        T=i/24+3; y=[M.duman((X0,Y0,.10,.70,.30),17,True,T,r0=.27,hiz=1.5)] if tur=='alev' else [M.duman((X0,Y0,.36,2.5,.95),80,False,T,(.72,.67,.63),.13,.24,.55)]; M.ciz(f,tur=='duman')
