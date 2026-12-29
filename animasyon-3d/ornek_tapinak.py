"""Gobeklitepe tarzi T sutunlu tapinak, gun batimi, pus. python3 ornek_tapinak.py cikti.png olcek isin [genis|tilki]"""
import sys,math,numpy as np,bpy,cv2; import mekan as M
cik,olc,isin,cek=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
M.basla(1080,1920,isin,olc); M.gok(5.5,8,.16,.55); r=np.random.default_rng(11)
kirec=M.malzeme('kirec',(.22,.165,.11),(.56,.45,.32),1.3,.93,.85,26); duv=M.malzeme('duv',(.17,.125,.085),(.44,.34,.235),2.2,.95,.9,20); top=M.malzeme('top',(.13,.085,.05),(.34,.24,.145),1.2,.97,.8,34); ot=M.malzeme('ot',(.20,.14,.05),(.50,.38,.16),9,.8,.2,4)
zem=lambda x,y:(lambda q:.10*M.fbm(q,.35,5,.5,4)+.020*M.fbm(q,3,4,.5,8)+.9*np.clip((np.hypot(x,y-7)-6.6)/7,0,1)**1.4)(np.stack([x,y,0*x],-1))
gx,gy=np.meshgrid(np.linspace(-11,11,620),np.linspace(-3,30,900)); M.izgara('z',np.stack([gx,gy,zem(gx,gy)],-1),top); z1=lambda x,y:float(zem(np.float64(x),np.float64(y)))
tx,ty=np.meshgrid(np.linspace(-160,160,300),np.linspace(29,260,160)); q=np.stack([tx,ty,0*tx],-1); M.izgara('t',np.stack([tx,ty,.6+np.maximum(0,(ty-60)*.055)*(1+.9*M.fbm(q,.022,5,.5,3,True))],-1),M.malzeme('t',(.16,.125,.09),(.32,.25,.17),.08,.95,.5,30))
# kabartma: kosan tilki
def tilki():
    im=np.zeros((400,400),np.uint8); c=lambda P:cv2.fillPoly(im,[np.int32(P)],255)
    s=np.array([(70,175),(95,150),(125,142),(135,118),(148,140),(165,150),(195,160),(250,158),(285,165),(318,150),(352,112),(372,78),(382,112),(368,158),(335,192),(305,208),(312,235),(345,262),(352,290),(338,292),(325,272),(288,248),(270,222),(200,222),(172,240),(142,268),(118,292),(104,288),(128,250),(146,222),(150,200),(120,192),(92,196)]); c(s); b=lambda q,k:cv2.GaussianBlur(q,(0,0),k).astype(float)/255; return b(im,2.6)-.55*(b(cv2.dilate(im,np.ones((31,31))),7)-b(im,2.6)).clip(0)
TK=tilki()
def sutun(x,y,yon,boy=1.,tohum=0,kab=False):
    "T sutun: govde + baslik, kosesi asinmis kirectasi"
    def blok(w,d,z0,z1_,nz,n=132,kb=False):
        f=np.linspace(0,2*np.pi,40001); c,s=np.cos(f),np.sin(f); e=2/9.; bx=np.sign(c)*np.abs(c)**e*w/2; by=np.sign(s)*np.abs(s)**e*d/2; yl_=np.concatenate([[0],np.cumsum(np.hypot(np.diff(bx),np.diff(by)))]); u_=np.linspace(0,yl_[-1],n,endpoint=False); bx,by=np.interp(u_,yl_,bx),np.interp(u_,yl_,by)
        L=np.concatenate([[0,.0,.012],np.linspace(.03,.97,nz),[.988,1.,1.]]); k=np.concatenate([[.02,.93,.975],np.ones(nz),[.975,.93,.02]])
        P=np.stack([k[:,None]*bx,k[:,None]*by,np.repeat((z0+(z1_-z0)*L)[:,None],n,1)],-1); W=P+np.array([x*3.1+tohum,y*2.3,tohum*1.7]); nr=np.stack([np.sign(bx)*(np.abs(bx)/(w/2))**6,np.sign(by)*(np.abs(by)/(d/2))**6,0*bx],-1); nr/=np.maximum(np.linalg.norm(nr,axis=-1,keepdims=True),1e-6)
        g=.030*M.fbm(W,1.6,5,.55,3)+.012*M.fbm(W,7,4,.55,6)-.045*np.maximum(0,M.fbm(W,2.3,4,.5,9)-.42)
        if kb:
            u=(P[...,0]/w+.5)*1.18-.09; v=(P[...,2]-kb[0])/kb[1]; ic=(by<0)&(u>0)&(u<1)&(v>0)&(v<1); g=g+np.where(ic,cv2.remap(TK,(u*399).astype(np.float32),((1-v)*399).astype(np.float32),cv2.INTER_LINEAR),0)*.058
        return P+nr[None]*g[...,None]*(k>.5)[:,None,None]
    h=3.1*boy; o=[]
    for P in(blok(.95*boy,.36*boy,-.3,h,230 if kab else 90,420 if kab else 132,(1.02,.98) if kab else False),blok(1.75*boy,.46*boy,h-.02,h+.72*boy,46)):
        q=M.izgara('sutun',P,kirec,True); q.location=(x,y,z1(x,y)); q.rotation_euler=(r.normal(0,.012),r.normal(0,.014),yon); o.append(q)
sutun(-1.02,6.2,math.radians(-14),1.18,1,True); sutun(1.45,7.6,math.radians(20),1.18,2)
N=11
for i in range(N):
    a=math.radians(-62+i*(304/(N-1))); x,y=6.1*math.sin(a+math.pi)*1.0,7.2-6.1*math.cos(a+math.pi)*-1.0
    if y<2.4: continue
    sutun(x,y,math.atan2(-(x),(y-7.2))*-1+math.pi,r.uniform(.72,.88),i+5)
# kuru orulmus tas duvar (sutunlarin arasinda)
K=[]
for k in range(8):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; V=np.array([v.co[:] for v in o.data.vertices]); V=np.sign(V)*np.abs(V)**.42; V*=(1+.11*M.fbm(V,1.3,4,.55,k+3))[:,None]; o.data.vertices.foreach_set('co',V.ravel()); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(duv); K.append(o.data); bpy.data.objects.remove(o)
for kat in range(13):
    a=-2.62+r.uniform(0,.05)
    while a<2.62:
        w=r.uniform(.14,.34); x,y=6.55*math.sin(a),7.2+6.55*math.cos(a); a+=w*2.02/6.55
        if y<2.0 or (kat>9 and r.random()<.35*(kat-9)): continue
        o=bpy.data.objects.new('d',K[r.integers(8)]); o.location=(x+r.normal(0,.03),y+r.normal(0,.03),z1(x,y)+.05+kat*.150); o.scale=(w,.22,.082*r.uniform(.9,1.1)); o.rotation_euler=(r.normal(0,.03),r.normal(0,.03),-a+r.normal(0,.05)); M.sc.collection.objects.link(o)
yer=lambda q:(lambda x,y:(x,y,z1(x,y)))(q.normal(0,3),q.uniform(-1.5,12)); M.taslar(1500,yer,lambda q:.012+.055*q.random()**5,duv,1); M.taslar(26,lambda q:(lambda x,y:(x,y,z1(x,y)+.03))(q.choice([-1,1])*q.uniform(1.2,4),q.uniform(1.5,6)),lambda q:q.uniform(.08,.26),duv,2)
yl=[]
for k in range(330):
    x,y=r.normal(0,2.2),r.uniform(-.8,8); 
    if abs(x)<.35 and y<4: continue
    for j in range(16): a=r.uniform(0,6.3); l=r.uniform(.07,.24); b=np.array([x+r.normal(0,.03),y+r.normal(0,.03),z1(x,y)-.01]); yl.append([b+np.array([math.cos(a)*l*.55*u*u,math.sin(a)*l*.55*u*u,l*u-.25*l*u*u]) for u in np.linspace(0,1,6)])
M.saplar(yl,.0032,ot)
# hacimli pus: isik huzmesi
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,12,4)); o=bpy.context.object; o.scale=(60,44,14); m=bpy.data.materials.new('pus'); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); v=n.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value=.0055; v.inputs['Anisotropy'].default_value=.62; v.inputs['Color'].default_value=(1,.93,.85,1); m.node_tree.links.new(v.outputs[0],n['Material Output'].inputs['Volume']); o.data.materials.append(m)
g=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); g.data.energy=6.5; g.data.color=(1,.62,.32); g.data.angle=.012; g.rotation_euler=(math.radians(66),0,math.radians(56)); M.sc.collection.objects.link(g); M.isik((-3.5,-1.5,4),(-.5,6,1.8),110,3,(.62,.76,1.))
{'genis':lambda:M.kamera((.35,-2.3,1.25),(.10,7,1.92),25),'tilki':lambda:M.kamera((-.35,2.75,1.35),(-.92,6.1,1.72),30,(-1,6,1.6),4)}[cek]()
M.ciz(cik,derinlik=olc>.5)
