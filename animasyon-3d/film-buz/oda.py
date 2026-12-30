# 1642, mum isiginda calisma odasi
w=bpy.data.worlds.new('w'); M.sc.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.10,.12,.20,1); b.inputs[1].default_value=.35; pus=(.010,(1,.88,.72)); EXP=.75
def duz(ad,c,p=.4,me=0,em=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=p; b.inputs['Metallic'].default_value=me
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    return m
siva=mz('siva',(.26,.19,.13),(.42,.33,.24),1.2,.95,.6,26); ko=mz('koyu',(.045,.022,.011),(.14,.070,.032),3.2,.45,.4,20); kag=mz('kagit',(.56,.47,.32),(.74,.65,.48),2,.85,.2,30); alt=duz('altin',(.83,.56,.18),.28,1); pir=duz('pir',(.75,.48,.17),.28,1); q=np.random.default_rng(7)
kutu('dv',(9,.3,5.2),siva,(0,4.0,2.4),puruz=.05,n=60); kutu('dv',(.3,9,5.2),siva,(-2.9,0,2.4),puruz=.05,n=60); [kutu('kiris',(.26,.22,4.8),ko,(x,3.82,2.4),puruz=.02,n=24) for x in(-1.9,.1,2.1)]; [kutu('kiris',(.28,8,.30),ko,(x,0,3.55),puruz=.02,n=24) for x in(-1.7,-.1,1.5)]
for i in range(16): kutu('par',(.42,8,.07),ko,(-3.2+.43*i,0,-.035),puruz=.006,t=i,n=14)
kutu('cam',(1.0,.08,1.3),duz('camg',(.05,.09,.20),.9,0,.8),(1.15,3.83,2.1),puruz=0,n=4); [kutu('cer',s_,ko,p_,puruz=.006,n=12) for s_,p_ in(((1.25,.14,.12),(1.15,3.78,2.8)),((1.25,.14,.12),(1.15,3.78,1.4)),((.12,.14,1.5),(.58,3.78,2.1)),((.12,.14,1.5),(1.72,3.78,2.1)),((.06,.12,1.4),(1.15,3.78,2.1)),((1.1,.12,.06),(1.15,3.78,2.1)))]
def kitap(x,y,z,a,t): r_=np.random.default_rng(t); c=[(.20,.05,.03),(.05,.10,.09),(.12,.08,.03),(.07,.06,.12)][t%4]; h=r_.uniform(.05,.09); m=mz('kt%d'%t,tuple(np.array(c)*.7),tuple(np.array(c)*1.6),6,.6,.3); kutu('kit',(.34,.25,h),m,(x,y,z+h/2),(0,0,a),.003,t,12,.06); kutu('kit',(.325,.24,h*.72),kag,(x+.012,y-.008,z+h/2),(0,0,a),.002,t,8,.02); return z+h
def kule(x,y,z,n,t):
    r_=np.random.default_rng(t)
    for i in range(n): gx,gy=np.meshgrid(np.linspace(-.12,.12,8),np.linspace(-.16,.16,10)); a=r_.normal(0,.22); X=gx*math.cos(a)-gy*math.sin(a)+x+r_.normal(0,.012); Y=gx*math.sin(a)+gy*math.cos(a)+y+r_.normal(0,.012); M.izgara('kag',np.stack([X,Y,z+i*.0085+.006*M.fbm(np.stack([X,Y,0*X+i],-1),4,3)],-1),kag)
def mum(x,y,z,h=.18,g=9): o=M.cevir([(.001,0),(.075,0),(.08,.012),(.03,.03),(.028,.03),(.001,.03)],pir,30,'sm',.001); o.location=(x,y,z); o=M.cevir([(.001,0),(.022,0),(.021,h),(.001,h)],duz('mm%.2f'%x,(.85,.76,.58),.5),20,'mum',.002); o.location=(x,y,z+.02); o=M.cevir([(.001,0),(.010,.012),(.013,.03),(.007,.06),(.001,.09)],duz('al%.2f'%x,(1,.50,.14),.5,0,26),16,'alv',.001); o.location=(x,y,z+h+.025); M.nokta((x,y,z+h+.09),g,.03,(1,.56,.22))
def disl(R,dis,h=.02):
    P=[]; 
    for i in range(dis):
        for f_,rr in((-.3,R*.86),(-.17,R),(.17,R),(.3,R*.86)): a=2*math.pi*(i+f_)/dis; P.append((rr*math.cos(a),rr*math.sin(a)))
    n=len(P); ic=[(R*.55*math.cos(2*math.pi*k/n),R*.55*math.sin(2*math.pi*k/n)) for k in range(n)]; V=[(x,y,z) for z in(0,h) for x,y in P]+[(x,y,z) for z in(0,h) for x,y in ic]; F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(2*n+(i+1)%n,2*n+i,3*n+i,3*n+(i+1)%n) for i in range(n)]+[(n+i,n+(i+1)%n,3*n+(i+1)%n,3*n+i) for i in range(n)]+[((i+1)%n,i,2*n+i,2*n+(i+1)%n) for i in range(n)]
    for k in range(4): a=k*math.pi/4; w_=.014; b=len(V); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); V+=[(*(u*s_*R*.6+v*w_*g),z) for z in(.003,h-.003) for s_,g in((-1,-1),(1,-1),(1,1),(-1,1))]; F+=[(b,b+1,b+5,b+4),(b+1,b+2,b+6,b+5),(b+2,b+3,b+7,b+6),(b+3,b,b+4,b+7),(b+4,b+5,b+6,b+7)]
    return M.ag('dis',V,F,pir,False)
MZ=.93; kutu('masa',(2.3,.86,.08),ko,(0,1.15,MZ-.04),puruz=.006,n=40); [kutu('ayak',(.10,.10,MZ-.06),ko,(x,y,(MZ-.06)/2),puruz=.006,n=10) for x in(-1.05,1.05) for y in(.82,1.5)]
[kutu('pano',(2.06/9-.006,.045,MZ-.14),ko,(-1.03+2.06/9*(i+.5),.765,(MZ-.14)/2+.03),puruz=.004,t=i+3,n=18,kose=.03) for i in range(9)]; [kutu('pc',(2.2,.07,.08),ko,(0,.75,z_),puruz=.004,n=30) for z_ in(.09,MZ-.13)]
def yerde(n,sd):
    r_=np.random.default_rng(sd)
    for i in range(n): x,y=r_.uniform(-1.1,1.1),r_.uniform(-.45,.55); gx,gy=np.meshgrid(np.linspace(-.12,.12,10),np.linspace(-.16,.16,10)); a_=r_.uniform(0,6.28); M.izgara('kag',np.stack([gx*math.cos(a_)-gy*math.sin(a_)+x,gx*math.sin(a_)+gy*math.cos(a_)+y,.008+.004*i+.02*np.abs(gx/.12)**3*r_.random()+.004*np.sin(gx*20+i)],-1),kag)
def kova(x,y,sd):
    o=M.cevir([(.001,.01),(.15,.01),(.17,.17),(.19,.34),(.20,.36),(.18,.36),(.16,.17),(.13,.03),(.001,.03)],mz('hasir',(.20,.11,.05),(.42,.27,.13),40,.8,.6),40,'kova',.003); o.location=(x,y,0); r_=np.random.default_rng(sd)
    for i in range(7): o=M.cevir([(.001,0),(.024,0),(.024,.46),(.001,.46)],kag,18,'rulo',.002); o.location=(x+r_.uniform(-.08,.08),y+r_.uniform(-.08,.08),.05); o.rotation_euler=(r_.uniform(-.22,.22),r_.uniform(-.22,.22),0)
def makine(x,y,z,a): D=(0,0,a); c,s_=math.cos(a),math.sin(a); T_=lambda u,v:(x+u*c-v*s_,y+u*s_+v*c); kutu('mk',(.46,.17,.10),ko,(x,y,z+.05),D,.001,2,16,.06); kutu('mk',(.452,.162,.008),pir,(x,y,z+.103),D,.0003,2,8,.1); [setattr((lambda o:(setattr(o,'location',(*T_(-.175+.07*i,-.035),z+.107)),o)[1])(disl(.028,10,.006)),'name','dk') for i in range(6)]; [kutu('pn',(.028,.02,.005),duz('pn%d'%i,(.75,.68,.5),.5),(*T_(-.175+.07*i,.05),z+.109),D,0,1,4,.1) for i in range(6)]
adam=lambda p,f:dict(no=43,giysi='koylu',poz_=p,f=round(f%1*N)%N/N,renk=(.045,.045,.06),sakal=True); oglan=lambda p,f:dict(no=46,giysi='koylu',poz_=p,f=round(f%1*N)%N/N,renk=(.22,.06,.045),sakal=False)
raf=kutu('raf',(1.5,.32,.05),ko,(-1.15,3.65,1.75),puruz=.004,n=14); [kitap(-1.75+.0*i+.36*(i%4),3.62,1.775+(i//4)*.08,q.normal(0,.1),i) for i in range(8)]
def ucan(n,t,sd=5):
    def g(e,p,a):
        r_=np.random.default_rng(sd)
        for i in range(n):
            u=(t+r_.random())%1; x,y=r_.uniform(-1.15,1.25),r_.uniform(.5,2.6); z=2.9-1.9*u; ek('kg%d'%(i%3),lambda:(lambda gx,gy:M.izgara('kg',np.stack([gx,gy,.03*np.sin(gx*14+i)],-1),kag))(*np.meshgrid(np.linspace(-.12,.12,10),np.linspace(-.16,.16,10))),(x+.10*math.sin(6.28*u+i),y,z),(.5*math.sin(6.28*u+i),.6*math.cos(6.28*u+2*i),i+6.28*u*0))
    return g
if cek=='baba':
    for i,(x,y,n) in enumerate(((-.92,1.32,46),(-.60,1.38,30),(.62,1.38,40),(.93,1.25,58),(.80,.95,16),(-.95,.98,22))): kule(x,y,MZ,n,i)
    for i,(x,y,h) in enumerate(((-1.55,.55,8),(1.5,.5,11),(-1.35,.1,4),(1.42,2.4,10))): z=0; z=[z:=kitap(x+q.normal(0,.02),y+q.normal(0,.02),z,q.normal(0,.25),i*5+k) for k in range(h)][-1]; kule(x,y,z,24,i+9)
    kule(0,.98,MZ,3,20); [M.cevir([(.001,0),(.017,0),(.017,.0045),(.001,.0045)],alt,16,'par',.0005).__setattr__('location',(.30+.05*(i%4)+q.normal(0,.004),.86+.05*(i//4%3),MZ+.0048*(i//12))) for i in range(60)]
    mum(-.33,1.42,MZ,.20,12); mum(.40,1.46,MZ,.13,9); M.isik((.8,-2.5,2.6),(0,1.2,1.2),50,1.6,(1,.76,.52)); M.isik((1.2,3.2,2.3),(0,1.5,1.2),30,1.0,(.45,.62,1.))
    insanlar=lambda t:[(adam('karistir',t),(0,1.80,.17),0,None),(oglan('bak',0),(.93,2.30,.16),-36,None,.90)]; M.kamera((.30,-1.75,2.05),(.06,1.55,1.13),25); yerde(9,3); kova(-.80,.42,2)
elif cek=='cocuk':
    for i in range(16): o=disl([.10,.07,.055,.085][i%4],[20,14,10,18][i%4],.016); o.location=(q.uniform(-1.0,1.0),q.uniform(.80,1.02),MZ+.002+.001*i); o.rotation_euler=(0,0,q.uniform(0,3))
    [(lambda o:(setattr(o,'location',(x,y,z)),setattr(o,'rotation_euler',(rad(82),0,a))))(disl(R,n_,.02)) for x,y,z,R,n_,a in((-.72,1.45,MZ+.17,.17,28,.3),(-.45,1.50,MZ+.11,.11,20,-.2),(.70,1.46,MZ+.14,.14,24,-.35))]; kutu('mk',(.62,.24,.012),ko,(0,1.10,MZ+.006),(0,0,0),.001,2,10,.05); [kutu('mk',b_,ko,p_,(0,0,0),.001,3,10,.06) for b_,p_ in(((.62,.012,.13),(0,.985,MZ+.065)),((.62,.012,.13),(0,1.215,MZ+.065)),((.012,.24,.13),(-.31,1.1,MZ+.065)),((.012,.24,.13),(.31,1.1,MZ+.065)))]; [(lambda o:setattr(o,'location',(-.24+.095*i,1.1,MZ+.05)))(disl(.042,12,.014)) for i in range(4)]
    kule(.95,1.4,MZ,12,3); mum(-.98,1.36,MZ,.17,12); mum(.42,1.44,MZ,.21,11); M.isik((-.8,-2.5,2.6),(0,1.2,1.2),45,1.6,(1,.76,.52)); M.isik((1.2,3.2,2.3),(0,1.5,1.2),34,1.0,(.45,.62,1.))
    def y_dis(e,p,a): m=ort(e); ek('dsl',lambda:disl(.075,18,.018),m+[0,-.03,-.02],(.5,0,0))
    insanlar=lambda t:[(oglan('ver',t),(.05,1.80,.15),0,y_dis,.95)]; M.kamera((.15,-1.15,1.95),(.02,1.45,1.10),26); yerde(5,8); kova(.62,.36,4)
else:
    makine(0,1.05,MZ,.04); kule(.88,1.35,MZ,7,3); kitap(-.85,1.3,MZ,.3,2); mum(-.5,1.42,MZ,.20,12); mum(.55,1.45,MZ,.14,10); M.isik((.8,-2.5,2.6),(0,1.2,1.2),60,1.6,(1,.76,.52)); M.isik((1.2,3.2,2.3),(0,1.5,1.2),34,1.0,(.45,.62,1.)); [kule(x,y,0,3,i+30) for i,(x,y) in enumerate(((-1.2,.2),(1.3,.3),(.6,-.1)))]
    insanlar=lambda t:[(adam('sevin',t),(-.42,1.85,0),8,ucan(13,t)),(oglan('sevin',t+.5),(.52,1.92,0),-12,None,.92)]; M.kamera((.2,-1.75,1.95),(.05,1.55,1.24),23); yerde(10,12)
