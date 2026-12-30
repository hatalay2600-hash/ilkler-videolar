# bugunku mutfak: acik buzdolabi, icinde buz
w=bpy.data.worlds.new('w'); M.sc.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.9,.95,1,1); b.inputs[1].default_value=.35; pus=None; EXP=.25
def duz(ad,c,p=.4,me=0,em=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=p; b.inputs['Metallic'].default_value=me
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    return m
siva=mz('siva',(.60,.66,.62),(.72,.77,.72),1.5,.9,.25,40); fay=mz('fay',(.10,.30,.34),(.20,.46,.48),3,.22,.1,20); ahs=mz('ahs',(.24,.13,.06),(.46,.28,.14),3,.45,.3,18); bey=duz('bey',(.86,.87,.88),.25); ice=duz('ice',(.92,.94,.96),.3); cel=duz('cel',(.62,.64,.66),.28,.9); cam=duz("cam",(.75,.88,.92),.08); isk=duz('isk',(.95,.98,1.),.5,0,14)
kutu('dv',(9,.2,5),siva,(0,3.4,2.4),puruz=.004,n=30); kutu('dy',(.2,8,5),siva,(3.4,0,2.4),puruz=.004,n=30)
for i in range(18):
    for j in range(5): kutu('fy',(.235,.03,.235),fay,(-3.4+.25*i,3.28,1.05+.25*j),(0,0,0),.002,i+j,8,.06)
for i in range(12): kutu('par',(.34,9,.06),ahs,(-2.2+.355*i,-1,-.03),(0,0,0),.004,i,12,.04)
kutu('dolap',(3.2,.85,.86),ahs,(-2.05,2.9,.45),puruz=.004,n=30); kutu('mer',(3.3,.92,.06),duz('mer',(.82,.80,.76),.18),(-2.05,2.88,.91),puruz=.001,n=20); kutu('ust_',(3.0,.45,.85),ahs,(-2.2,3.1,2.75),puruz=.004,n=30)
X,Y,G,D_,H=.95,2.75,1.02,.86,2.12   # buzdolabi govdesi
for b_,p_ in(((.07,D_,H),(X-G/2,Y,H/2)),((.07,D_,H),(X+G/2,Y,H/2)),((G,.06,H),(X,Y+D_/2,H/2)),((G,D_,.08),(X,Y,H)),((G,D_,.10),(X,Y,.05)),((G,D_,.06),(X,Y,1.42))): kutu('bd',b_,bey,p_,(0,0,0),.0005,1,10,.2)
[kutu('raf',(G-.1,D_-.14,.018),cam,(X,Y,z),(0,0,0),0,1,6,.2) for z in(.55,.88,1.16)]; kutu('isk',(G-.3,.04,.05),isk,(X,Y+.34,2.0),(0,0,0),0,1,4); kutu('isk',(G-.3,.04,.04),isk,(X,Y+.34,1.36),(0,0,0),0,1,4); M.nokta((X,Y-.1,1.92),26,.15,(.85,.94,1.)); M.nokta((X,Y-.15,1.30),16,.12,(.92,.97,1.))
for kz,kh in((.72,1.34),(1.78,.64)): a_=rad(-68); kutu('kapi',(G,.09,kh),bey,(X+G/2+math.cos(a_)*G/2,Y-D_/2+math.sin(a_)*G/2,kz),(0,0,a_),.0005,1,14,.25)
q=np.random.default_rng(3)
for k in range(3): [kutu('buz',(.20,.17,.13),buz,(X-.33+.22*i+q.uniform(-.01,.01),Y-.22+.0*k,1.53+.135*k),(0,0,q.normal(0,.12)),.008,i+k,12,.15) for i in range(4) if k<2 or i in(1,2)]
for i,(x,z,c) in enumerate(((-.32,.92,(.55,.06,.05)),(-.12,.92,(.85,.55,.08)),(.10,.92,(.12,.34,.08)),(.32,.92,(.80,.80,.76)),(-.28,.59,(.40,.10,.28)),(.0,.59,(.70,.35,.05)),(.27,.59,(.15,.30,.40)),(-.2,1.18,(.78,.70,.50)),(.2,1.18,(.50,.08,.06)))): o=M.cevir([(.001,0),(.075,0),(.082,.02),(.082,.15),(.06,.18),(.001,.19)],duz('kv%d'%i,c,.35),36,'kv',.002); o.location=(X+x,Y-.14,z)
kutu('masa',(2.9,.95,.07),ahs,(.1,.55,.92),puruz=.004,n=30); kutu('masa',(2.7,.80,.88),duz('ada',(.16,.30,.33),.5),(.1,.58,.44),puruz=.002,n=20)
for x in(-.55,.05,.62): # buzlu serbet bardaklari
    o=M.cevir([(.001,0),(.052,0),(.064,.17),(.060,.17),(.048,.01),(.001,.01)],cam,40,'brd',.0005); o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.20; o.location=(x,.36,.957); o=M.cevir([(.001,.012),(.046,.012),(.056,.135),(.001,.137)],serbet,36,'sb',.0005); o.location=(x,.36,.957); [kutu('buz',(.042,.038,.036),buz,(x+.024*math.cos(a),.36+.024*math.sin(a),.957+.145),(a,.4,a),.003,4,8,.2) for a in(.2,2.3,4.4)]
M.isik((-3.2,-1.5,3.3),(0,2,1),190,2.0,(1,.95,.86)); M.isik((.5,-3.2,3.6),(.5,2,1),120,2.6,(1,.97,.92))
dd=lambda p,f:dict(no=31,giysi='koylu',poz_=p,f=round(f%1*N)%N/N,renk=(.10,.22,.42),sakal=True)
insanlar=lambda t:[(dd('ic',t),(-.52,1.75,0),12,y_kase)]
M.kamera((-.05,-2.35,1.75),(.22,1.6,.92),20)
