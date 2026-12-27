import sys; src=open('/home/claude/sayfa/sahne.py').read(); exec(src)
q=sys.argv[1]; w,h,n=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
KERP=mat('kerpic',(.62,.42,.25),.95,nsc=2.2,col2=(.45,.28,.15),bump=.7,bsc=9)
KERP2=mat('kerpic2',(.72,.55,.37),.95,nsc=2.5,col2=(.55,.39,.24),bump=.7,bsc=9)
YER=mat('yer',(.50,.36,.23),.95,nsc=1.6,col2=(.36,.24,.14),bump=.9,bsc=7)
def kup(x,y,z,s,m):
    lathe([(.16*s,0),(.34*s,.25*s),(.40*s,.5*s),(.30*s,.82*s),(.16*s,.95*s),(.20*s,1.05*s),(.15*s,1.05*s),(.12*s,.9*s)],m,(x,y,z),n=36)
KIL=[mat('kil%d'%i,c,.8,nz=.35,nsc=5,bump=.4) for i,c in enumerate(((.55,.22,.09),(.42,.15,.07),(.66,.36,.18),(.2,.12,.09)))]
def ev(x,y,sx,sy,sz,m,kapi=True,yon=-1):
    o=box(x,y,sz/2,sx,sy,sz,m,bev=.12); mod(o,'SUBSURF',levels=0,render_levels=0)
    box(x,y,sz+.12,sx+.25,sy+.25,.24,m,bev=.08)
    for i in range(int(sx/.55)): lathe([(.07,0),(.07,.55)],WOODX,(x-sx/2+.3+i*.55,y-sy/2+.1,sz-.35),(pi/2,0,0),n=10)
if q=='carsi':
    grid(160,160,lambda u,v:((u-.5)*30,-6+v*34,.10*nz((u-.5)*12,v*13,2)*(1 if 1 else 0)-.03),YER)
    ev(-4.5,6.5,4.6,5,4.6,KERP); ev(4.7,7.5,5,5,5.4,KERP2); ev(-5.3,13.5,5.5,4,6.4,KERP2); ev(4.6,14.5,5,5,7.4,KERP); ev(-1.6,21,5.5,4,7.8,KERP); ev(2.6,27,5,4,10,KERP2); 
    KARA=mat('kara',(.02,.012,.01),.95); 
    for (x,y,zz,sx,sz) in((-4.3,3.97,1.35,1.4,2.7),(4.5,4.97,1.4,1.5,2.8)): box(x,y,zz,sx,.12,sz,KARA,bev=.05); box(x,y-.05,zz*2+.1,sx+.4,.25,.22,WOODX)
    for x,y,z in((-2.9,3.97,3.5),(-5.7,3.97,3.3),(3.2,4.97,4.2),(6.1,4.97,3.9),(-3.6,11.47,4.6),(3.2,11.97,5.2),(-1.6,18.97,5.6),(-.2,18.97,5.6)): box(x,y,z,.7,.1,.8,KARA,bev=.03); [box(x+d,y-.06,z,.07,.07,.8,WOODX,bev=0) for d in(-.2,0,.2)]
    # tenteler
    for x,y,c,s in((-3.05,3.0,(.62,.05,.03),1),(3.35,3.8,(.03,.16,.42),-1)):
        m1=mat('t%d'%x,c,.85,sheen=.3); m2=mat('u%d'%x,(.85,.74,.52),.85,sheen=.3)
        for i in range(8): grid(4,14,lambda u,v,i=i:(x-1.9+(i+u*1.05)*.475,y+.8-v*2.3,3.0-.75*v-.16*sin(pi*v)+.03*sin(i*3+v*4)),m1 if i%2 else m2)
        for d in(-1.85,1.85): lathe([(.06,0),(.05,2.3)],WOOD,(x+d,y-1.45,0),n=10)
        box(x,y-.7,.85,3.5,1.0,.12,WOODX); [box(x+d,y-.7,.42,.12,.8,.85,WOOD) for d in(-1.6,0,1.6)]
        for i in range(7): kup(x-1.45+i*.48,y-.75+R.uniform(-.15,.15),.91,R.uniform(.42,.62),R.choice(KIL))
    for x,y,s in((-1.75,1.0,.8),(-2.35,.7,1.1),(-3.0,1.0,.9),(2.35,1.5,1.1),(2.95,1.1,.85)): kup(x,y,0,s,R.choice(KIL))
    PIR=mat('meyve',(.75,.2,.02),.45,sss=.1)
    for x,y in((1.85,.9),(-1.45,1.9)):
        lathe([(.34,0),(.44,.3),(.46,.36),(.40,.34)],WOODX,(x,y,0),n=30); 
        for i in range(16): sph(.09,PIR,(x+R.uniform(-.27,.27),y+R.uniform(-.27,.27),.36+R.uniform(0,.1)),n=10)
    for x,y in((-1.9,17),(2.6,18.5)): palmiye(x,y,0,5.5,None) if 0 else None
    dunya((.32,.52,.9),1.0); light('SUN',(0,0,9),4.4,(1,.83,.6),1,(3.2,4.2,0),angle=.03)
    kamera((-.6,-9.2,1.9),(0,3,2.15),38,.34,(0,1.2,1)); EXP=-.1
else:
    kitap_=0
    grid(200,200,lambda u,v:((u-.5)*70,-6+v*76,(1.6*max(0,v-.16)**1.0*(nz((u-.5)*3.2,v*3.2,5)+.35)*3.0+.05*sin((u*70+3*nz(u*4,v*4))*2.2+v*30)*min(1,1)) ),SAND)
    g=emp((0,0,0)); 
    for x,y,z,w0 in((4.2,34,.0,19),(-8,46,.4,17)): piramit(x,y,z,w0,g)
    ROCKS=SANDS
    for i in range(26):
        x=R.uniform(-6,6);y=R.uniform(1.5,12); 
        if abs(x)<1.6 and y<4: continue
        sph(R.uniform(.08,.3),SANDS,(x,y,.02),(1,1.3,.6),(0,0,R.random()*3),n=7)
    e=emp((-2.5,4.6,0),(0,0,0),1.75); palmiye(0,0,0,2.7,e); e=emp((-3.4,5.8,0),(0,0,0),1.5); palmiye(0,0,0,2.2,e); e=emp((3.4,8,0),(0,0,0),1.6); palmiye(0,0,0,2.4,e)
    e=emp((1.75,3.2,-.05),(0,0,.1),1.5); sutun(0,0,0,1.15,e,kirik=True); sutun(.95,.8,0,2.3,e)
    dunya((.62,.62,.8),.7); light('SUN',(0,0,9),4.2,(1,.68,.38),1,(6,3.5,3.6-9+5.2),angle=.03)
    kamera((0,-9.2,1.7),(0,3,2.35),38,.34,(0,1.2,1)); EXP=-.1

import sys as _s; _s.path.insert(0,'/home/claude/toon'); import cizgi
S.camera.data.dof.use_dof=False
cizgi.kur((.75,.85,-.95) if q=='carsi' else (-.85,.75,-.75),duz=False)
n_=0
for o in bpy.data.objects:
    if o.type=='MESH': n_+=1; o.pass_index=n_%250+1
cizgi.ham('/tmp/bg.exr',w*2,h*2); a,_=cizgi.boya('/tmp/bg.exr',2,kal=.5,golge=(.62,.55,.72) if q=='carsi' else (.66,.52,.66),icz=.25)
cizgi.cv2.imwrite(sys.argv[5],a); cizgi.cv2.imwrite(sys.argv[5].replace('.png','_a.png'),a)


import cv2
a=cv2.imread(sys.argv[5],-1).astype(np.float32)/255; H,Wd=a.shape[:2]; yy=np.linspace(0,1,H)[:,None,None]
ust,alt=((np.float32([.78,.50,.20]),np.float32([.90,.86,.74])) if q=='carsi' else (np.float32([.62,.42,.42]),np.float32([.52,.78,1.0])))
t=np.clip(yy/.62,0,1)**1.2; g=np.repeat(ust*(1-t)+alt*t,Wd,1).astype(np.float32); r_=np.random.default_rng(4); b=np.zeros((H,Wd),np.float32)
for k in range(5):
    n_=2**(k+2); b+=cv2.resize(r_.random((n_*3,n_)).astype(np.float32),(Wd,H),interpolation=cv2.INTER_CUBIC)/2**k*.5
b=np.clip((b-1.0)*1.9,0,1)[...,None]*np.clip(1-yy/.6,0,1); g=g*(1-b*.55)+np.float32([1,.98,.96] if q=='carsi' else [.80,.88,1])*b*.55
A=a[...,3:]; o=a[...,:3]*A+g*(1-A); cv2.imwrite(sys.argv[5],(o*255).clip(0,255).astype(np.uint8))
