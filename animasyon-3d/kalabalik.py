"""SAHNENIN ICINDE 3B INSANLAR (golgesi yere duser, is yapar, kalabalik olur). mekan.py ile birlikte kullanilir.
K=Kadro(); K.ekle('isci1',giysi='misir',poz='cek',faz=0,...); K.koy('isci1',(x,y,z),yon_derece)   ornek: ornek_kalabalik.py"""
import sys,math,numpy as np
_a=sys.argv; sys.path.insert(0,__import__('os').environ.get('TOON','/home/claude/toon'))
sys.argv=_a
import bpy
T=B=None
def _toon():
    global T,B
    a=sys.argv; sys.argv=['x']; import toon; T=toon; B=toon.B; sys.argv=a
def _hiza(k,P,q,dunya,dirsek,el,yum):
    "eli dunyadaki noktaya goturur (govde egik olsa da)"
    m=k.mat(P)[1]; A=m['clavicle.'+q]; ters=np.linalg.inv(A); h=(ters@np.r_[dunya,1])[:3]; P.update(T.kol(k,q,h,ters[:3,:3]@np.array(dirsek,float),ters[:3,:3]@np.array(el,float))); w=P['wrist.'+q]; P.update(T.parmak(k,q,[1.75,1.05,1.05,1.05,1.05] if yum==1. else yum)); P['wrist.'+q]=w
def _bacak(P,q,up,kn): sg=1 if q=='L' else -1; P['upperleg01.'+q]=[('z',-3*sg),('x',up)]; P['lowerleg01.'+q]=[('x',kn)]; P['foot.'+q]=[('x',-(up+kn)*.75)]
def _egil(P,a,yan=0,don=0):
    for b in('spine01','spine02','spine03','spine04','spine05'): P[b]=[('x',a/5),('z',yan/5),('y',don/5)]
def poz(k,ad,f=0.,sol=1):
    "f: 0..1 hareketin ani. sol: ip kisinin solunda mi (1) saginda mi (-1)"
    P=T.rahat(k); y0=k.yer; s=math.sin(2*math.pi*f); c=math.cos(2*math.pi*f); w=lambda x,y,z:np.array([x,y0+y,z])
    if ad in('cek','it'):
        _egil(P,34+4*c); _bacak(P,'L',-28*s-14,22+26*max(0,c)); _bacak(P,'R',28*s-14,22+26*max(0,-c)); P['head']=[('x',-22)]
        if ad=='cek':
            for q,z in(('L',5.2),('R',1.4)) if sol>0 else(('R',5.2),('L',1.4)): _hiza(k,P,q,w(2.6*sol,9.6,z),(1 if q=='L' else -1,-.6,-.5),(0,-.2,1),1.)
        else:
            for q,x in(('L',2.),('R',-2.)): _hiza(k,P,q,w(x,11.0,6.2),(1 if q=='L' else -1,-.8,-.2),(0,.7,.7),.05)
    elif ad=='yuru':
        _egil(P,4); _bacak(P,'L',-26*s,8+26*max(0,c)); _bacak(P,'R',26*s,8+26*max(0,-c))
        for q,g in(('L',1),('R',-1)): _hiza(k,P,q,w(3.1*g,8.6,3.4*s*g+.8),(g,-.4,-.9),(0,-1,.25),.35)
    elif ad=='dok': # kizagin onune su doker
        _egil(P,24,0,-10); _bacak(P,'L',-22,18); _bacak(P,'R',14,14); P['head']=[('x',8)]
        _hiza(k,P,'L',w(1.0,9.2,6.0),(1,-.5,-.3),(-.5,-.3,1),.55); _hiza(k,P,'R',w(-1.1,10.4,5.0),(-1,-.5,-.3),(.5,-.5,1),.55)
    elif ad=='buyur': # ustabasi: kol ileri uzanir
        _egil(P,-3,0,-8); _bacak(P,'L',-6,4); _bacak(P,'R',6,4); _hiza(k,P,'R',w(-3.4,14.6+.5*s,6.0),(-1,-.6,-.2),(-.2,.15,1),[.1,.0,1,1,1]); _hiza(k,P,'L',w(2.6,9.4,1.0),(1,.0,-.8),(-.8,-.4,.5),.6)
    elif ad=='devriye': # mizrakla yurur
        _egil(P,3); _bacak(P,'L',-24*s,8+24*max(0,c)); _bacak(P,'R',24*s,8+24*max(0,-c)); _hiza(k,P,'R',w(-3.3,11.6,2.4),(-1,-.6,-.4),(.1,.1,1),1.); _hiza(k,P,'L',w(3.1,8.6,2.6*s+.6),(1,-.4,-.9),(0,-1,.25),.35)
    elif ad=='mizrak': # nobet: mizrak sagda
        _egil(P,0); _bacak(P,'L',-4,3); _bacak(P,'R',3,3); P['head']=[('y',f*50-25)]; _hiza(k,P,'R',w(-3.5,11.2,2.6),(-1,-.6,-.4),(.1,.1,1),1.); _hiza(k,P,'L',w(3.2,8.4,1.2),(1,-.3,-.8),(0,-1,.3),.5)
    elif ad=='bak': # siperden egilip uzaga bakar, el alinda
        _egil(P,20,0,6); _bacak(P,'L',-14,12); _bacak(P,'R',8,6); P['head']=[('x',-14)]; _hiza(k,P,'R',w(-1.5,16.0,4.4),(-1,-.2,.1),(1,.25,.1),.1); _hiza(k,P,'L',w(2.2,10.4,5.4),(1,-.5,-.3),(-.2,-.3,1),.3)
    elif ad=='isaret':
        _egil(P,6,0,-14); _bacak(P,'L',-8,6); _bacak(P,'R',6,5); _hiza(k,P,'R',w(-3.0,14.2,6.4),(-1,-.6,-.2),(-.1,.05,1),[.6,.0,1,1,1]); _hiza(k,P,'L',w(2.3,10.0,4.6),(1,-.5,-.3),(-.2,-.3,1),.5)
    elif ad=='sepet': # sepeti acip gosterir / tasir
        _egil(P,-4); _bacak(P,'L',-6,4); _bacak(P,'R',4,3); [_hiza(k,P,q,w(1.9*g,10.4,4.6),(g,-.8,-.3),(-.5*g,0,1),.5) for q,g in(('L',1),('R',-1))]
    elif ad=='karistir': # one egilip iki eliyle arar
        _egil(P,30); _bacak(P,'L',-12,12); _bacak(P,'R',6,6); P['head']=[('x',10)]; [_hiza(k,P,q,w(1.1*g,9.6+.6*s*g,6.2),(g,-.5,-.2),(-.2*g,-.7,.8),.45) for q,g in(('L',1),('R',-1))]
    elif ad=='vur': # tokmakla keskiye vurur (iki el birlikte)
        _egil(P,26); _bacak(P,'L',-16,14); _bacak(P,'R',8,8); P['head']=[('x',14)]; h=w(0,9.8+3.2*max(0,s),6.0+1.2*max(0,s)); [_hiza(k,P,q,h+np.array([.35*g,0,0]),(g,-.6,-.2),(0,.2,1),1.) for q,g in(('L',1),('R',-1))]
    elif ad=='kaldir': # iki kolu havaya kaldirir, sevinir
        _egil(P,-6); _bacak(P,'L',-5,4); _bacak(P,'R',5,4); P['head']=[('x',-12)]; [_hiza(k,P,q,w(2.6*g,19.0+.6*s*g,1.2),(g,.2,-.3),(0,1,.1),.3) for q,g in(('L',1),('R',-1))]
    elif ad=='ye': # ekmegi agzina goturur
        _egil(P,4); _bacak(P,'L',-4,3); _bacak(P,'R',4,3); _hiza(k,P,'R',w(-.5,14.6-.6*max(0,s),1.9),(-1,-.5,-.6),(0,.4,1),.6); _hiza(k,P,'L',w(1.2,11.6,2.4),(1,-.6,-.4),(-.4,.2,1),.6)
    elif ad=='yaz': # one egilmis, sol el tahtayi tutar, sag el yazar
        _egil(P,34); _bacak(P,'L',-30,40); _bacak(P,'R',-10,30); P['head']=[('x',18)]; _hiza(k,P,'L',w(1.6,9.0,5.6),(1,-.6,-.2),(-.3,-.2,1),.6); _hiza(k,P,'R',w(-.4+.5*s,9.4,6.2),(-1,-.5,-.2),(.3,-.5,1),[.2,.1,1,1,1])
    elif ad=='kurek': # oturmus kurek ceker
        _egil(P,8+22*c); _bacak(P,'L',-82,96); _bacak(P,'R',-82,96); P['head']=[('x',-10-8*c)]; [_hiza(k,P,q,w(1.6*g,10.6-2.2*c,3.4+2.6*c),(g,-.5,-.6),(0,.3,1),1.) for q,g in(('L',1),('R',-1))]
    elif ad=='otur': # yere oturmus, ekmek yer / testiden icer
        _egil(P,10); _bacak(P,'L',-84,70); _bacak(P,'R',-78,94); P['head']=[('x',-6*max(0,s))]; _hiza(k,P,'R',w(-.5,15.0-1.4*max(0,-s),2.0+1.2*max(0,-s)),(-1,-.5,-.6),(0,.4,1),.6); _hiza(k,P,'L',w(1.8,10.2,3.6),(1,-.6,-.4),(-.4,.2,1),.6)
    elif ad=='diz': # diz cokmus, onundeki seye uzanir (yazar / birakir / siler)
        _egil(P,30); _bacak(P,'L',-70,110); _bacak(P,'R',10,120); P['head']=[('x',20)]; _hiza(k,P,'R',w(-.8+.8*s,7.0,6.4),(-1,-.5,-.2),(.3,-.6,1),[.2,.1,1,1,1]); _hiza(k,P,'L',w(1.6,7.4,5.8),(1,-.6,-.2),(-.3,-.4,1),.5)
    elif ad=='dur': # ayakta bekler, hafif agirlik degistirir
        _egil(P,2+1.5*s,1.5*c); _bacak(P,'L',-3-2*s,3); _bacak(P,'R',3+2*s,3); P['head']=[('y',8*c),('x',-4)]; [_hiza(k,P,q,w(2.7*g,7.6,1.3+.15*s),(g,-.2,-.9),(0,-1,.3),.45) for q,g in(('L',1),('R',-1))]
    elif ad=='uzat': # bir seyi (ekmek, testi, paket) one uzatir
        _egil(P,8); _bacak(P,'L',-6,5); _bacak(P,'R',5,4); P['head']=[('x',8)]; [_hiza(k,P,q,w(1.3*g,11.6+.4*s,5.6+.6*s),(g,-.7,-.3),(-.3*g,.1,1),.55) for q,g in(('L',1),('R',-1))]
    elif ad=='gul': # kahkaha: geriye yaslanir, eller karinda
        _egil(P,-8+7*s); _bacak(P,'L',-4,3); _bacak(P,'R',4,3); P['head']=[('x',-18+8*s)]; [_hiza(k,P,q,w(1.6*g,10.2+.3*s,2.4),(g,-.6,-.5),(-.4*g,-.6,.7),.5) for q,g in(('L',1),('R',-1))]
    elif ad=='ayak': # sirada oturur, bir ayagini ileri (atese) uzatir, elleri dizinde
        _egil(P,-6+2*s); _bacak(P,'L',-84,84); _bacak(P,'R',-70,8); P['head']=[('x',-6)]; _hiza(k,P,'L',w(1.6,9.0,3.6),(1,-.5,-.4),(0,-.6,.8),.5); _hiza(k,P,'R',w(-1.4,8.8,4.0),(-1,-.5,-.4),(0,-.6,.8),.5)
    elif ad=='gosterir': # oturur, iki eliyle bir seyi havaya kaldirip gosterir
        _egil(P,0); _bacak(P,'L',-84,84); _bacak(P,'R',-84,84); P['head']=[('x',-12)]; [_hiza(k,P,q,w(2.4*g,12.6+.5*s,4.2),(g,-.6,-.3),(-.4*g,.2,1),.6) for q,g in(('L',1),('R',-1))]
    return P
def _mal(ad,c,ru=.8,me=0,puruz=.25,ol=40):
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; n=t.nodes; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ru; b.inputs['Metallic'].default_value=me
    if puruz: x=n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=ol; u=n.new('ShaderNodeBump'); u.inputs['Strength'].default_value=puruz; u.inputs['Distance'].default_value=.01; t.links.new(x.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal'])
    return m
TEN=[(.50,.255,.145),(.45,.225,.125),(.55,.30,.18),(.42,.21,.115)]   # acik-bugday, koyu kahve yok
SAC=[(.03,.02,.015),(.06,.035,.02),(.11,.06,.03),(.02,.016,.014)]
class Kadro:
    def __init__(s): s.S={}; s.K={}
    def ekle(s,L):
        """L: {ad: dict(no,giysi,poz_,f,sol,renk,sakal,esya)}. Her kisi ayri islemde uretilir (bellek), KALIP klasorunde saklanir, sonra hep hazirdir"""
        import os,json,subprocess,hashlib; D=os.environ.get('KALIP','/home/claude/kalip/'); os.makedirs(D,exist_ok=True); yol=lambda d:D+hashlib.md5((json.dumps(d,sort_keys=True)+'v8').encode()).hexdigest()[:12]+'.npz'; G={}
        for ad,d in L.items():
            if not os.path.exists(yol(d)): G.setdefault((d.get('no',0),d.get('giysi','misir'),str(d.get('renk')),d.get('sakal',False)),[]).append((yol(d),d))
        for g in G.values(): r=subprocess.run([sys.executable,os.path.abspath(__file__),json.dumps(g)],capture_output=True,text=True); assert all(os.path.exists(y) for y,_ in g),r.stderr[-900:]
        if not getattr(s,'yalniz_uret',False):
            for ad,d in L.items(): s._yukle(ad,yol(d))
    def _yukle(s,ad,y):
        z=np.load(y); F=z['F']; me=bpy.data.meshes.new(ad); dort=F[:,3]>=0; n=np.where(dort,4,3); me.vertices.add(len(z['V'])); me.vertices.foreach_set('co',z['V'].ravel()); me.loops.add(int(n.sum())); me.loops.foreach_set('vertex_index',F.ravel()[F.ravel()>=0]); me.polygons.add(len(F)); bs=np.r_[0,np.cumsum(n)[:-1]]; me.polygons.foreach_set('loop_start',bs); me.polygons.foreach_set('loop_total',n); me.polygons.foreach_set('material_index',z['M'].astype(np.int32)); me.polygons.foreach_set('use_smooth',[True]*len(F))
        a=me.color_attributes.new('renk','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[z['C'],np.ones(len(z['C']))].astype(np.float32).ravel()); me.update(); me.validate()
        for ad_,r in zip(z['mt'],z['mr']):
            q=(str(ad_),*np.round(r,3).tolist()); 
            if q not in s.S:
                m=_mal('k_'+str(ad_),tuple(map(float,r[:3])),float(max(.35,r[5])),float(r[4]),.9 if ad_=='zirh' else .12,95 if ad_=='zirh' else 45); s.S[q]=m
                if r[3]>.5: x=m.node_tree.nodes.new('ShaderNodeAttribute'); x.attribute_name='renk'; m.node_tree.links.new(x.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
            me.materials.append(s.S[q])
        es=[str(e) for e in z['esya']]; p=[(me,None)]+([(s._migfer(),(z['ust'],z['bas']))] if 'migfer' in es else []); s.S[ad]=dict(p=p,el=dict(L=z['elL'],R=z['elR']),esya=es)
    def _kisi(s,no,giysi,renk,sakal):
        a=(no,giysi,renk,sakal)
        if a in s.K: return s.K[a]
        q=np.random.default_rng(no); y=dict(T.ERKEK,kafa=1.33+.07*q.random(),bacak=.90,goz=1.70,el=1.12); hd=[list(h) for h in y['hedef']]; cc=q.uniform(.0,.12); hd[0][1]=1-cc; hd[1][1]=cc; hd[2][1]=.95-cc; hd[3][1]=.05+cc
        y['hedef']=[tuple(h) for h in hd]+[('nose/nose-hump-incr',q.uniform(0,.8)),('chin/chin-width-incr',q.uniform(-.2,.6)),('head/head-oval',q.uniform(0,.6))]
        mis=giysi=='misir'; tun={'misir':(.72,.66,.54),'roma':(.36,.055,.035)}.get(giysi,renk or (.45,.33,.18)); k=T.Kisi(T=y,ten=TEN[no%4],sac=SAC[(no//2)%4],tunik=tun,pant=(.16,.11,.07),bot=(.16,.085,.04),kus=(.62,.55,.42) if mis else (.20,.11,.05),sakal=sakal,tohum=no+1)
        gz={'misir':('gomlek','tunik','serit','pant','bot'),'roma':('gomlek','pant','serit')}.get(giysi,('serit',))
        for o in list(bpy.data.objects):
            if o.name.split('.')[0]=='tunik' and giysi=='roma' and any(o==p[0] for p in k.parc): o.data.materials[0]=_mal('zirh',(.42,.44,.47),.38,.85,.9,95)
        if giysi!='koylu':
            u=np.unique(np.array(T.F['body'])); mp=-np.ones(len(T.V),int); mp[u]=np.arange(len(u)); G=[[mp[i] for i in f] for f in T.F['body']]; X=k.R[u].copy(); X-=k._nrm(X,G)*.015; ka=X[:,1]<k.J[B['neck01']['head']][1]+.2; G=[f for f in G if ka[f].all()]; o=k.ob('govde',X*.1,G,k.mz('govde',TEN[no%4],.55),1,0); k.parc.append((o,X,k.wm[u],None))
        [setattr(m,'levels',0) or setattr(m,'render_levels',0) for p in k.parc for m in p[0].modifiers if m.type=='SUBSURF' and len(p[0].data.vertices)>9000]; k.gizli=[p[0] for p in k.parc if p[0].name.split('.')[0] in gz]; k.ger=[p[0] for p in k.parc if p[0] not in k.gizli]+[e[0] for e in k.goz.values()]; s.K[a]=k; return k
    def _uret(s,no=0,giysi='misir',poz_='yuru',f=0.,sol=1,renk=None,sakal=False,esya=()):
        "bir kisi + bir an -> tek kalip (istedigin kadar koy)"
        k=s._kisi(no,giysi,renk,sakal); sk=[o for o in k.ger if 'migfer' in esya and o.name.split('.')[0] in('sac','perc')]; P=poz(k,poz_,f,sol); k.koy(P=P,yuz=dict(kis=.25))
        for o in k.ger+k.gizli:
            for m in o.modifiers:
                if m.type=='SUBSURF': m.levels=m.render_levels=min(1,m.render_levels)
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); V=[];F=[];M=[];mt=[];C=[]; n=0
        for o in k.ger:
            if o in sk: continue
            e=o.evaluated_get(dg); me=e.to_mesh(); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); mw=np.array(o.matrix_world); v=v@mw[:3,:3].T+mw[:3,3]; c=np.ones((len(v),4),np.float32); at=me.color_attributes.get('renk')
            if at is not None and len(at.data)==len(v): at.data.foreach_get('color',c.ravel()); cc=np.empty(len(v)*4,np.float32); at.data.foreach_get('color',cc); c=cc.reshape(-1,4)
            mb=len(mt); mt+=list(o.data.materials); 
            for p in me.polygons:
                w=[i+n for i in p.vertices]
                for j in ([0] if len(w)<=4 else range(1,len(w)-1)): F.append(tuple(w) if len(w)<=4 else (w[0],w[j],w[j+1])); M.append(mb)
            V.append(v); C.append(c); n+=len(v); e.to_mesh_clear()
        V=np.concatenate(V); alt=V[:,2].min(); V[:,2]-=alt; ham=dict(V=V.astype(np.float32),C=np.concatenate(C)[:,:3].astype(np.float32),F=np.array([list(f)+[-1]*(4-len(f)) for f in F],np.int32),M=np.array(M,np.int16),mt=np.array([m.name.split('.')[0] for m in mt]),mr=np.array([list(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value)[:3]+[float(any(l.to_socket.name=='Base Color' and l.from_node.type=='ATTRIBUTE' for l in m.node_tree.links)),m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value,m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value] for m in mt],np.float32))
        me=None
        mm,ml=k.mat(P); d=lambda v_:(k.son[0](np.array(v_,float)[None,:3])[0]-[0,0,alt]); eln={}
        for q in 'LR': Me,f3,wr,eb=k.elno[q]; e0=Me[:3,:3]@wr+Me[:3,3]; h=e0+(Me[:3,:3]@f3+Me[:3,3]-e0)*eb; eln[q]=d(h)
        H=ml['head']; tepe=k.R[:,1].max(); hb=k.J[B['head']['head']]; bas=np.array([d((H@np.r_[hb+np.array([x,0,z]),1])[:3]) for x,z in((0,0),(1,0),(0,1))]); ust=d((H@np.r_[[0,tepe,hb[2]+.2],1])[:3]); ham.update(elL=eln['L'],elR=eln['R'],ust=ust,bas=bas,esya=np.array(list(esya) or ['']))
        return ham
    def _migfer(s):
        if 'mg' in s.S: return s.S['mg']
        n=48; pr=[(.001,.03),(.05,.027),(.09,.005),(.118,-.04),(.128,-.10),(.130,-.15),(.150,-.158),(.152,-.165),(.127,-.162),(.120,-.10)]; pr=[(r*1.16,z*1.12+.022) for r,z in pr]; a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.array([[(r*math.cos(t),r*1.14*math.sin(t)+(.045*max(0,math.sin(t))**3 if r>.14 else 0),z-(.035*max(0,math.sin(t))**2 if r>.14 else 0)) for t in a] for r,z in pr]).reshape(-1,3); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)]; P=P.tolist()
        for sg in(1,-1): # yanaklik
            b=len(P); P+=[(sg*.142,-.06,-.12),(sg*.142,.05,-.12),(sg*.124,-.095,-.25),(sg*.124,-.01,-.27)]; F.append((b,b+1,b+3,b+2))
        me=bpy.data.meshes.new('mg'); me.from_pydata([tuple(map(float,p)) for p in P],[],F); me.materials.append(_mal('mig',(.50,.40,.24),.32,.9,.15,60)); me.polygons.foreach_set('use_smooth',[True]*len(F)); s.S['mg']=me; return me
    def koy(s,ad,yer,yon=0,boy=1.,sc=None):
        "yon: 0 = -y'ye (kameraya) bakar, 90 = +x'e"
        sc=sc or bpy.context.scene; from mathutils import Matrix,Vector; k=s.S[ad]; W=Matrix.Translation(Vector(yer))@Matrix.Rotation(math.radians(yon),4,'Z')@Matrix.Scale(boy*.92,4); 
        for me,b in k['p']:
            o=bpy.data.objects.new(ad,me); L=Matrix.Identity(4)
            if b is not None: u,(c,x,z)=b; X=(x-c)/np.linalg.norm(x-c); Z=-(z-c)/np.linalg.norm(z-c); U=np.cross(X,Z); R=np.stack([X,Z,U],1); L=Matrix([[*R[i],u[i]-0.0] for i in range(3)]+[[0,0,0,1]])
            o.matrix_world=W@L; sc.collection.objects.link(o)
        el={q:np.array(W@Vector(map(float,v))) for q,v in k['el'].items()}
        if 'mizrak' in k['esya']:
            a=el['R']; c=bpy.data.curves.new('mz','CURVE'); c.dimensions='3D'; c.bevel_depth=.014; p=c.splines.new('POLY'); p.points.add(1); p.points[0].co=(a[0],a[1],yer[2]+.02,1); p.points[1].co=(a[0],a[1],yer[2]+2.15,1); c.materials.append(s.S.setdefault('odun',_mal('odun',(.22,.12,.055),.8))); o=bpy.data.objects.new('mz',c); sc.collection.objects.link(o)
            bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.035,depth=.26,location=(a[0],a[1],yer[2]+2.28)); bpy.context.object.data.materials.append(s.S.setdefault('demir',_mal('demir',(.45,.46,.48),.35,.9)))
        return el
if __name__=='__main__':
    import json; _toon(); K=Kadro()
    for y,d in json.loads(sys.argv[1]): d=dict(d); d['esya']=tuple(d.get('esya',())); d['renk']=tuple(d['renk']) if d.get('renk') else None; np.savez(y,**K._uret(**d))
