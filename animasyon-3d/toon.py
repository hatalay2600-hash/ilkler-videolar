"""Animasyon tarzı 3D karakter. Bir kere kurulur; yüz/poz/kıyafet/bakış her karede sayıyla verilir."""
import sys; sys.path.insert(0,'/home/claude/canli')
import numpy as np, bpy, math
import insan as I
from insan import D,F,W,B,V,tg,rot,cc
from mathutils import Vector
from mathutils.kdtree import KDTree
sin,cos,pi=math.sin,math.cos,math.pi
E_='expression/units/caucasian/'; M='macrodetails/'
hd=I.kol('head'); wh=sum(W[b] for b in hd); wn=sum(W[b] for b in('neck01','neck02','neck03'))
GR=.855; GO=np.array([-.055,.02,-.03])
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def yukle(p,w=1):
    try: return w*tg(p)
    except FileNotFoundError: print('yok',p); return np.zeros_like(V)
ERKEK=dict(hedef=[(M+'caucasian-male-young',.78),(M+'caucasian-male-child',.22),(M+'universal-male-young-averagemuscle-averageweight',.72),(M+'universal-male-child-averagemuscle-averageweight',.28),
  ('nose/nose-scale-horiz-incr',.45),('nose/nose-scale-depth-incr',.55),('nose/nose-point-width-incr',.5),('nose/nose-volume-incr',.5),('chin/chin-width-incr',.6),('chin/chin-prominent-incr',.3),('head/head-square',.35),('head/head-round',.25),('mouth/mouth-scale-horiz-incr',.3)],
  goz=1.72,kafa=1.60,bacak=.84,el=1.22,acik=1.15)
class Kisi:
    SEC={}
    def __init__(s,T=ERKEK,ten=(.84,.455,.275),goz=(.075,.026,.008),sac=(.030,.011,.005),tunik=(.56,.20,.022),pant=(.045,.07,.13),bot=(.10,.035,.013),kus=(.36,.022,.016),sakal=True,tohum=1,x=0):
        s.r=np.random.default_rng(tohum); R=V.copy()
        for p,w in T['hedef']: R+=yukle(p,w)
        # gozleri buyut: goz merkezinden yumusak genisletme
        R+=T['acik']*(yukle(E_+'eye-left-opened-up')+yukle(E_+'eye-right-opened-up'))
        c={}
        for e in'lr':
            q=R[np.unique(np.array(F[f'helper-{e}-eye']))]; c[e]=(q.max(0)+q.min(0))/2
        kaf=wh>.3
        D0=np.zeros_like(R)
        for e in'lr':  # yalniz goz cevresi; yana ve yukari, one dogru degil
            q=R-c[e]; d=np.linalg.norm(q*[1,1,.9],axis=1); f=(T['goz']-1)*(1-sm((d-.18)/.62))*kaf; D0+=q*f[:,None]*np.where(d<.27,1,1-sm((d-.27)/.16))[:,None]**np.array([0,0,1])
        R=R+D0; ay=T.get('ay',-.03)
        for e,sg in(('l',1),('r',-1)):
            d=np.linalg.norm(R-c[e],axis=1); R[:,0]+=sg*ay*(1-sm((d-.30)/.5))*kaf
        R=s._kafatasi(R,c,T)
        yy=R[:,1]; bo=R[I.J['neck01____head'] if 'neck01____head' in I.J else np.unique(np.array(F['body']))[:1]].mean(0); gv=1-np.clip(wh+wn,0,1); ax_=np.abs(R[:,0]); R[:,0]=np.sign(R[:,0])*(ax_-gv*T.get('dar',.13)*np.minimum(ax_,1.75)*sm((yy+1.2)/2.2))
        # kafa ve eller buyusun, bacak kisalsin
        J0={k:R[v].mean(0) for k,v in I.J.items()}; h=J0[B['head']['head']]; h=h+np.array([0,-.12,0])
        R=h+(R-h)*(1+(T['kafa']-1)*np.clip(wh+.35*wn,0,1))[:,None]
        for q in'LR':
            wb=I.kol('wrist.'+q); w=sum(W[b] for b in wb); p=J0[B['wrist.'+q]['head']]; R=p+(R-p)*(1+(T['el']-1)*w)[:,None]
        y0=J0[B['upperleg01.L']['head']][1]; R[:,1]=np.where(R[:,1]<y0,y0+(R[:,1]-y0)*T['bacak'],R[:,1])
        s.R=R; I.R=R; s.J={k:R[v].mean(0) for k,v in I.J.items()}; s.x=x
        k=T['kafa']
        # yuz birimleri (buyuyen kafaya olcekli)
        g=lambda *a:sum(yukle(E_+p,w) for p,w in a)*k
        s.U=dict(kir=[g(('eye-left-closure',1)),g(('eye-right-closure',1))],acik=g(('eye-left-opened-up',1),('eye-right-opened-up',1)),kis=g(('eye-left-slit',1),('eye-right-slit',1)),
            gul=g(('mouth-corner-puller',.62),('mouth-elevation',.22)),ac=g(('mouth-open',1)),o=g(('mouth-pursing',.8),('mouth-protusion',.5)),uz=g(('mouth-depression',1)),kkalk=g(('eyebrows-left-up',1),('eyebrows-right-up',1)),kic=g(('eyebrows-left-inner-up',1),('eyebrows-right-inner-up',1)),kin=g(('eyebrows-left-down',1),('eyebrows-right-down',1)),kisol=g(('eyebrows-left-up',1)),genis=g(('mouth-retraction',.8),('mouth-part-later',.4)))
        s.U={a:([np.nonzero(np.abs(q).sum(1)>1e-5)[0] for q in b],b) if isinstance(b,list) else (np.nonzero(np.abs(b).sum(1)>1e-5)[0],b) for a,b in s.U.items()}
        s.gozr={}; s.gozc={}
        for e in'lr':
            q=R[np.unique(np.array(F[f'helper-{e}-eye']))]; s.gozc[e]=(q.max(0)+q.min(0))/2+GO*[1 if e=='l' else -1,1,1]; s.gozr[e]=float(np.ptp(q,axis=0)[:2].max()/2)
        s.wm=np.stack([W[b] for b in B],1); s.wm/=np.maximum(s.wm.sum(1),1e-6)[:,None]; s.bn=list(B)
        s.parc=[]; s._kur(ten,goz,sac,tunik,pant,bot,kus,sakal)
    def _kafatasi(s,R,c,T):
        """alnin ustunu, yanlari ve arkayi yuvarlak bir kafatasina oturt; kulak ayri tasinir"""
        gy=c['l'][1]; kaf=wh>.55; bas=np.unique(np.array(F['body'])); m=np.zeros(len(R),bool); m[bas]=True; m&=kaf
        kul=sum(np.abs(yukle(f'ears/{a}-ear-wing-incr')).sum(1) for a in'lr'); kul=kul>kul.max()*.02
        P=R[m]; cene=P[(np.abs(P[:,0])<.15)&(P[:,2]>c['l'][2]-.35)][:,1].min(); h1=gy-cene
        on=P[(np.abs(P[:,0])<.08)&(np.abs(P[:,1]-(gy+.33))<.08)][:,2].max(); arka=P[:,2].min()
        yan=P[(~kul[m])&(np.abs(P[:,1]-gy)<.12)][:,0].max()
        C=np.array([0,gy+.24,(on*.52+arka*.48)]); rx=yan*T.get('en',1.08); ry=gy+h1*T.get('tepe',1.10)-C[1]; rf=on+.015-C[2]; rb=C[2]-arka+.03
        d=R-C; u=d/np.maximum(np.linalg.norm(d,axis=1),1e-6)[:,None]; rz=np.where(u[:,2]>0,rf,rb); ryy=np.where(u[:,1]>0,ry,ry*1.0)
        n=2.55; ro=(np.abs(u[:,0]/rx)**n+np.abs(u[:,1]/ryy)**n+np.abs(u[:,2]/rz)**n)**(-1/n); hed=C+u*ro[:,None]
        az=np.degrees(np.arctan2(np.abs(d[:,0]),d[:,2])); bas_y=np.interp(az,[0,30,55,80,110,180],[.40,.36,.16,-.16,-.42,-.50]); w=sm((R[:,1]-gy-bas_y)/np.interp(az,[0,60,100,180],[.30,.34,.40,.45]))*kaf
        kk=kul&kaf; w2=np.where(kk,0,w); R2=R+(hed-R)*w2[:,None]
        # kulak: yanindaki yuzeyle birlikte, biraz buyuk
        for sg in(1,-1):
            q=kk&(R[:,0]*sg>0); o=R[q]; kb=o[np.argsort(np.abs(o[:,0]))[:12]].mean(0); yk=m&~kk&(R[:,0]*sg>0); dd=np.linalg.norm(R[yk]-kb,axis=1); ix=np.nonzero(yk)[0][np.argsort(dd)[:10]]; kay=(R2[ix]-R[ix]).mean(0); R2[q]=kb+kay+(o-kb)*T.get('kulak',1.25)
        # gecisi yumusat
        Fb=[f for f in F['body'] if m[f].all()]; E=np.array([(f[a],f[a-1]) for f in Fb for a in range(len(f))]); g=(w2>.01)&~kk; ww=np.where(g,np.clip(4*w2*(1-w2),0,1),0)
        dis=np.maximum(np.linalg.norm(R-c['l'],axis=1),0); dis=np.minimum(dis,np.linalg.norm(R-c['r'],axis=1)); dy=sm((az-38)/22)*sm((R[:,1]-(gy-1.15))/.4)*sm((dis-.42)/.3)*m*~kk; ww=np.maximum(ww,dy*.95*(1-w2))
        bk=sm((.42-np.abs(R[:,0]))/.2)*sm((R[:,1]-gy+.62)/.2)*sm((gy+.75-R[:,1])/.3)*sm((dis-.27)/.14)*(R[:,2]>c['l'][2]-.2)*m; ww=np.maximum(ww,bk*.34)
        for _ in range(34):
            a=np.zeros_like(R2); k=np.zeros(len(R2)); np.add.at(a,E[:,0],R2[E[:,1]]); np.add.at(a,E[:,1],R2[E[:,0]]); np.add.at(k,E[:,0],1); np.add.at(k,E[:,1],1); R2=np.where(k[:,None]>0,R2+(a/np.maximum(k,1)[:,None]-R2)*ww[:,None]*.6,R2)
        return R2
    # --- iskelet
    def mat(s,P):
        m={}
        def f(b):
            if b in m: return m[b]
            par=B[b]['parent']; A=f(par) if par else np.eye(4); L=np.eye(4)
            if b in P:
                r=np.eye(3)
                for ax,a in P[b]: r=rot(ax,a)@r
                h=s.J[B[b]['head']]; L[:3,:3]=r; L[:3,3]=h-r@h
            m[b]=A@L; return m[b]
        L_=[f(b) for b in s.bn]; eb=getattr(s,'elb',1.22)
        if eb!=1: # eller bilekten itibaren biraz buyur: parmaklar secilir
            for q in 'LR':
                s.__dict__.setdefault('elno',{})[q]=(m['wrist.'+q],s.J[B['finger3-1.'+q]['head']],s.J[B['wrist.'+q]['head']],eb)
                c=m['wrist.'+q]@np.r_[s.J[B['wrist.'+q]['head']],1.]; T=np.eye(4); T[:3,:3]*=eb; T[:3,3]=c[:3]*(1-eb)
                for no,b in enumerate(s.bn):
                    if b=='wrist.'+q or ('.'+q in b and ('finger' in b or 'metacarpal' in b)): L_[no]=T@L_[no]
        return np.stack(L_),m
    def ob(s,ad,v,fc,m,sub=1,sol=0,renk=None):
        me=bpy.data.meshes.new(ad); me.from_pydata(v.tolist(),[],[list(map(int,q)) for q in fc]); me.materials.append(m); me.shade_smooth()
        o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o)
        if renk is not None:
            a=me.color_attributes.new('renk','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[renk,np.ones(len(renk))].astype('f4').ravel())
        if sol: q=o.modifiers.new('s','SOLIDIFY'); q.thickness=sol; q.offset=1
        if sub: q=o.modifiers.new('b','SUBSURF'); q.levels=sub; q.render_levels=sub
        return o
    def _nrm(s,X,Fq):
        n=np.zeros_like(X); Fq=np.array([f if len(f)==4 else list(f)+[f[-1]] for f in Fq]); a=np.cross(X[Fq[:,2]]-X[Fq[:,0]],X[Fq[:,3]]-X[Fq[:,1]])
        for k in range(4): np.add.at(n,Fq[:,k],a)
        return n/np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None]
    def giysi(s,ad,Fq,of,m,sub=2,sol=.006,duz=6,extra=None):
        """helper yuzeyinden kiyafet: disari kaydir, yumusat. Yuz secimi ilk (standart) kisiden alinir, kenarlar duzgun kalsin"""
        Fq=Kisi.SEC.setdefault((ad,(getattr(s,'T_',None) or {}).get('tip','')),Fq)
        u=np.unique(np.array(Fq)); mp=-np.ones(len(V),int); mp[u]=np.arange(len(u)); G=[[mp[i] for i in f] for f in Fq]; X=s.R[u].copy()
        N=s._nrm(X,G); ks=(getattr(s,'T_',None) or {}).get('giysi',1.); X=X+N*ks*of(X)[:,None] if callable(of) else X+N*of*ks
        ed=set(); cn={}
        for f in G:
            for k in range(len(f)): e=tuple(sorted((f[k],f[k-1]))); cn[e]=cn.get(e,0)+1
        E=np.array(list(cn)); bd=np.zeros(len(u),bool); bd[np.unique(np.array([e for e in cn if cn[e]==1] or [[0,0]]))]=True
        for _ in range(duz):
            a=np.zeros_like(X); n=np.zeros(len(X)); np.add.at(a,E[:,0],X[E[:,1]]); np.add.at(a,E[:,1],X[E[:,0]]); np.add.at(n,E[:,0],1); np.add.at(n,E[:,1],1)
            Y=a/np.maximum(n,1)[:,None]; X=np.where(bd[:,None],X,.5*X+.5*Y)
        bE=np.array([e for e in cn if cn[e]==1] or [[0,0]]); td=(getattr(s,'T_',None) or {}).get('kenar',0)
        for _ in range(td):
            a=np.zeros_like(X); n=np.zeros(len(X)); np.add.at(a,bE[:,0],X[bE[:,1]]); np.add.at(a,bE[:,1],X[bE[:,0]]); np.add.at(n,bE[:,0],1); np.add.at(n,bE[:,1],1); X=np.where((n>1)[:,None],.5*X+.5*a/np.maximum(n,1)[:,None],X)
            a=np.zeros_like(X); n=np.zeros(len(X)); np.add.at(a,E[:,0],X[E[:,1]]); np.add.at(a,E[:,1],X[E[:,0]]); np.add.at(n,E[:,0],1); np.add.at(n,E[:,1],1); X=np.where(bd[:,None],X,.7*X+.3*a/np.maximum(n,1)[:,None])
        if extra: X=extra(X)
        o=s.ob(ad,X*.1,G,m,sub,sol); s.parc.append((o,X,s.wm[u],None)); return o,X,u
    # --- malzeme
    def mz(s,ad,col,rough=.6,sheen=0,sss=0,vc=False,bump=0,bsc=60,coat=0,wave=None,nz=0,nsc=10):
        m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.03
        if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(1,.35,.18); b.inputs['Subsurface Scale'].default_value=.018
        if vc: a=N.new('ShaderNodeAttribute'); a.attribute_name='renk'; L.new(a.outputs[0],b.inputs['Base Color'])
        tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); L.new(tc.outputs['Generated' if vc else 'Object'],mp.inputs[0])
        if wave: mp.inputs['Scale'].default_value=wave
        if nz:
            n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=nsc; n.inputs['Detail'].default_value=5; L.new(mp.outputs[0],n.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7; r.color_ramp.elements[0].color=(*[c*(1-nz) for c in col],1); r.color_ramp.elements[1].color=(*col,1); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
        if bump:
            n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bsc; n.inputs['Detail'].default_value=4; L.new(mp.outputs[0],n.inputs[0]); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.004; L.new(n.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal'])
        return m
    def _kur(s,ten,goz,sac,tunik,pant,bot,kus,sakal):
        R=s.R; ten=np.array(ten); k=1.55
        # ---- ten renkleri
        C=np.tile(ten,(len(V),1)); al=np.array([.70,.15,.10])
        def leke(p,r,col,w): 
            d=np.linalg.norm((R-p)/r,axis=1); f=(w*np.exp(-d*d))[:,None]; C[:]=C*(1-f)+np.array(col)*f
        gl,gr=s.gozc['l'],s.gozc['r']; ky=R[(np.abs(R[:,0])<.05)&(wh>.9)&(R[:,1]<gl[1]-.15*k)&(R[:,1]>gl[1]-.62*k)]; bur=ky[np.argmax(ky[:,2])]
        for e,sg in((gl,1),(gr,-1)): leke(e+[sg*.10,-.52,.05],[.33,.26,.5],al,.42)
        leke(bur,[.22,.17,.25],al,.40)
        for sg in(1,-1):
            q=R[(wh>.9)&(R[:,0]*sg>.0)&(np.abs(R[:,1]-gl[1]+.2)<.45)]; p=q[np.argmax(q[:,0]*sg)]; leke(p,[.18,.45,.4],al,.35)
        du=np.abs(yukle('mouth/mouth-lowerlip-volume-incr')).sum(1)+np.abs(yukle('mouth/mouth-upperlip-volume-incr')).sum(1); du=np.clip(du/np.percentile(du[du>0],70),0,1)**1.0; C=C*(1-.62*du[:,None])+np.array([.52,.13,.10])*.62*du[:,None]
        agz=R[du>.5].mean(0); s.agz=agz
        # sakal golgesi
        hc=(gl+gr)/2; hc=hc+[0,-.05,-1.05]; s.hc=hc
        def aci(P): d=P-hc; return np.degrees(np.arctan2(np.abs(d[:,0]),d[:,2])),np.degrees(np.arctan2(d[:,1],np.hypot(d[:,0],d[:,2])))
        def sakalm(P):
            a,e=aci(P); ust=np.interp(a,[0,14,24,36,52,70,86],[-24,-25,-30,-35,-27,-10,6]); alt=np.interp(a,[0,60,90],[-66,-60,-30]); d=np.linalg.norm((P-agz)/[.36,.13,.5],axis=1)
            m=np.clip((ust-e)/5,0,1)*np.clip((e-alt)/6,0,1)*np.clip((d-1)/.25,0,1)*(a<88); 
            by=np.exp(-((P[:,1]-(agz[1]+.21))/.075)**2)*(np.abs(P[:,0])<.42)*(a<40); return np.maximum(m,np.clip(by*1.4,0,1)*(np.abs(P[:,0])>.035))
        if sakal: f=(.55*sakalm(R)*(wh>.5))[:,None]; C=C*(1-f)+np.minimum(np.array(sac)*2.4,np.array(ten)*.62)*f
        TEN=s.mz('ten',ten,.42,sss=.28,vc=True,bump=.05,bsc=300)
        # ---- govde: yalniz bas+boyun+eller
        el=sum(W[b] for q in'LR' for b in I.kol('wrist.'+q)); kolw=sum(W['lowerarm02.'+q] for q in'LR')
        gor=(wh+wn>.25)|(el>.02)|(kolw>.3)|((R[:,1]>5.4)&(np.abs(R[:,0])<.9))
        Fb=[f for f in F['body'] if gor[f].all()]; u=np.unique(np.array(Fb)); mp=-np.ones(len(V),int); mp[u]=np.arange(len(u))
        o=s.ob('ten',R[u]*.1,[[mp[i] for i in f] for f in Fb],TEN,2,0,C[u]); s.parc.append((o,R[u],s.wm[u],u))
        DIS=s.mz('dis',(.92,.88,.80),.2,coat=.5); DIL=s.mz('dil',(.55,.12,.12),.35)
        for g,m in(('helper-upper-teeth',DIS),('helper-lower-teeth',DIS),('helper-tongue',DIL)):
            u=np.unique(np.array(F[g])); mp[:]=-1; mp[u]=np.arange(len(u)); o=s.ob(g,R[u]*.1,[[mp[i] for i in f] for f in F[g]],m,2); s.parc.append((o,R[u],s.wm[u],u))
        KIR=s.mz('kirpik',(.012,.006,.004),.5)
        for e in'lr':
            ec=s.gozc[e]; vv=[];ff=[];src=[]
            for g in('1','2'):
                for f in F[f'helper-{e}-eyelashes-{g}']: src.append((f,g))
            Fk=[f for f,g in src if R[f][:,1].mean()>ec[1]-.02]; u=np.unique(np.array(Fk)); mp[:]=-1; mp[u]=np.arange(len(u)); X=R[u].copy(); o=s.ob('kirpik',X*.1,[[mp[i] for i in f] for f in Fk],KIR,1,.0012); s.parc.append((o,X,s.wm[u],u))
        # ---- goz kureleri
        s.goz={}
        n,mm=72,48; th=np.linspace(0,pi,mm); ph=np.linspace(0,2*pi,n,endpoint=False)
        S=np.array([[sin(t)*cos(p),sin(t)*sin(p),cos(t)] for t in th for p in ph]); G=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(mm-1) for i in range(n)]
        rr=np.arctan2(np.hypot(S[:,0],S[:,1]),S[:,2]); an=np.arctan2(S[:,1],S[:,0]); g=np.array(goz)
        ir=.64; pu=.33; cl=np.tile([.93,.91,.88],(len(S),1)).astype(float); cl-=np.array([.0,.07,.08])*sm((rr-.8)/.8)[:,None]
        t=(rr-pu)/(ir-pu); lif=.5+.5*np.sin(an*23+3*np.sin(an*7)); ic=g*(1.0+2.4*np.clip(1-np.abs(t-.35)*1.6,0,1)[:,None]*(.55+.45*lif)[:,None])*(1+.9*np.clip(-np.sin(an),0,1)*np.clip(t*2,0,1))[:,None]
        w=(1-sm((rr-ir+.03)/.05))[:,None]; hal=np.exp(-((rr-ir)/.05)**2)[:,None]; cl=cl*(1-w)+ic*w; cl=cl*(1-.8*hal)+g*.12*.8*hal; w=(1-sm((rr-pu+.02)/.035))[:,None]; cl=cl*(1-w)+np.array([.004]*3)*w
        S2=S*(1-.10*np.exp(-(rr/.55)**4))[:,None]
        GM=s.mz('goz',(1,1,1),.35,vc=True); COR=bpy.data.materials.new('kornea'); COR.use_nodes=True; b=COR.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.0; b.inputs['IOR'].default_value=1.02; b.inputs['Coat Weight'].default_value=.45; b.inputs['Coat Roughness'].default_value=.02; b.inputs['Coat IOR'].default_value=1.6
        for e in'lr':
            r=s.gozr[e]*GR; o=s.ob('goz'+e,S2*r*.1,G,GM,0,0,cl); o2=s.ob('kor'+e,S*(1.004+.05*np.exp(-(rr/.5)**2))[:,None]*r*.1,G,COR,0); o2.visible_shadow=False; s.goz[e]=(o,o2,S2*r,S*(1.004+.05*np.exp(-(rr/.5)**2))[:,None]*r)
        # ---- kas (yuzeye bagli tutamlar)
        SAC=s.mz('sac',sac,.38,sheen=.15,bump=.6,bsc=260,wave=(1,1,.12)); s.SAC=SAC
        Fh=[f for f in F['body'] if wh[f].min()>.6]; u=np.unique(np.array(Fh)); mp[:]=-1; mp[u]=np.arange(len(u)); Gh=[[mp[i] for i in f] for f in Fh]
        Gh2,(Xh,Uh)=cc(Gh,[R[u],np.eye(1)[np.zeros(len(u),int)]]); 
        Nh=s._nrm(Xh,Gh2); kd=KDTree(len(Xh)); [kd.insert(Vector(p),i) for i,p in enumerate(Xh)]; kd.balance(); s.kd=kd; s.Xh=Xh; s.Nh=Nh
        kd0=KDTree(len(u)); [kd0.insert(Vector(R[i]),int(i)) for i in u]; kd0.balance()
        def tut(kok,yon,L,ka,n=6,yc=6,yer=.0,sar=0.,uc=.05,h0=.0,lift=0.):
            """kokler: Nx3; yuzeyi izleyen sismis tutamlar"""
            P=[];Q=[];o=0
            for i in range(len(kok)):
                p=np.array(kok[i]); d=yon[i]/np.linalg.norm(yon[i]); pts=[];ns=[]
                for j in range(n+1):
                    t=j/n; _,ix,_=kd.find(Vector(p)); nn=Nh[ix]; h=h0+lift*sin(pi*min(1,t*1.1))*L[i]; q=Xh[ix]+nn*((p-Xh[ix])@nn*0+h+ka[i]*.35); q=p-nn*((p-Xh[ix])@nn)+nn*(h+ka[i]*.35); pts.append(q); ns.append(nn)
                    d=d-nn*(d@nn); d=d/np.linalg.norm(d); d=d+np.array([0,-1,0])*sar/n; p=p+d*L[i]/n
                pts=np.array(pts)
                for j in range(n+1):
                    t=j/n; tt=pts[min(j+1,n)]-pts[max(j-1,0)]; tt/=np.linalg.norm(tt); a=np.cross(tt,ns[j]); a/=np.linalg.norm(a); b=np.cross(a,tt); w=ka[i]*(.55+.45*min(1,t*4))*(1-t)**.45*(1 if j<n else uc) if j<n else ka[i]*uc
                    for c in range(yc): an=2*pi*c/yc; P.append(pts[j]+a*cos(an)*w+b*sin(an)*w*.62)
                for j in range(n):
                    for c in range(yc): Q.append([o+j*yc+c,o+j*yc+(c+1)%yc,o+(j+1)*yc+(c+1)%yc,o+(j+1)*yc+c])
                Q.append([o+c for c in range(yc)][::-1]); Q.append([o+n*yc+c for c in range(yc)]); o+=(n+1)*yc
            return np.array(P),Q
        s.tut=tut
        fr=lambda *a:np.stack(a,1)
        PP=[];QQ=[];SR=[];of=0; nk=18; yc=10
        for sg,e in((1,gl),(-1,gr)):
            t=np.linspace(0,1,nk); x=e[0]+sg*(-.34+.80*t); y=e[1]+.50+.13*np.sin(pi*np.minimum(1,t*1.05))-.12*t**2; pt=[];nr=[]
            for a,b in zip(x,y):
                q=np.nonzero((np.hypot(Xh[:,0]-a,Xh[:,1]-b)<.13)&(Xh[:,2]>e[2]-.7))[0]; ix=q[np.argmin(np.hypot(Xh[q,0]-a,Xh[q,1]-b)-.2*Xh[q,2])]; pt.append([a,b,np.sort(Xh[q,2])[-max(3,len(q)//2)]+.02]); nr.append(Nh[ix])
            pt=np.array(pt); nr=np.array(nr)
            for _ in range(8): pt[1:-1,2]=.5*pt[1:-1,2]+.25*(pt[:-2,2]+pt[2:,2]); nr[1:-1]=.5*nr[1:-1]+.25*(nr[:-2]+nr[2:])
            nr/=np.linalg.norm(nr,axis=1)[:,None]
            for q in range(nk):
                tt=pt[min(q+1,nk-1)]-pt[max(q-1,0)]; tt/=np.linalg.norm(tt); a=np.cross(nr[q],tt); a/=np.linalg.norm(a); u_=t[q]; w=.088*(min(1,.55+u_*3))*(1-u_)**.42+.006
                si=int(kd0.find(Vector(pt[q]))[1])
                for c in range(yc): an=2*pi*c/yc; PP.append(pt[q]+nr[q]*(.012+.055*sin(an)*min(1,w/.05))+a*cos(an)*w*(1+.10*sin(q*2.4+c))); SR.append(si)
            for q in range(nk-1):
                for c in range(yc): QQ.append([of+q*yc+c,of+q*yc+(c+1)%yc,of+(q+1)*yc+(c+1)%yc,of+(q+1)*yc+c])
            QQ.append([of+c for c in range(yc)][::-1]); QQ.append([of+(nk-1)*yc+c for c in range(yc)]); of+=nk*yc
        PP=np.array(PP); o=s.ob('kas',PP*.1,QQ,SAC,2); s.parc.append((o,PP,None,np.array(SR)))
        # ---- burun cizgisi (yalniz cizgi film gorunumunde gorunur)
        nk=15; t=np.linspace(-1,1,nk); pt=[]; nr=[]
        for q in t:
            a_,b=bur[0]+.185*q,bur[1]-.105+.12*abs(q)**2.4; w=np.nonzero((np.hypot(Xh[:,0]-a_,Xh[:,1]-b)<.09)&(Xh[:,2]>bur[2]-.8))[0]; ix=w[np.argmin(np.hypot(Xh[w,0]-a_,Xh[w,1]-b)-.25*Xh[w,2])]; pt.append(Xh[ix]); nr.append(Nh[ix])
        pt=np.array(pt);nr=np.array(nr)
        for _ in range(5): pt[1:-1]=.5*pt[1:-1]+.25*(pt[:-2]+pt[2:])
        PP=[];QQ=[];SR=[]
        for i in range(nk):
            tt=pt[min(i+1,nk-1)]-pt[max(i-1,0)]; tt/=np.linalg.norm(tt); a=np.cross(nr[i],tt); a/=np.linalg.norm(a); w=.004+.020*(1-t[i]**2)**.6; si=int(kd0.find(Vector(pt[i]))[1])
            for c in range(6): an=2*pi*c/6; PP.append(pt[i]+nr[i]*(.02+w*sin(an))+a*cos(an)*w); SR.append(si)
        for i in range(nk-1):
            for c in range(6): QQ.append([i*6+c,i*6+(c+1)%6,(i+1)*6+(c+1)%6,(i+1)*6+c])
        PP=np.array(PP); o=s.ob('burun',PP*.1,QQ,s.mz('burun',(.16,.035,.02),.9),1); o.hide_render=True; s.parc.append((o,PP,None,np.array(SR)))
        # ---- sac
        A,E2=aci(Xh)
        cizgi=lambda a:np.interp(a,[0,18,38,55,66,80,92,105,125,180],[37,37,34,25,11,4,-4,-14,-34,-40]); 
        mk=(E2>cizgi(A)); tk=np.array([f for f in Gh2 if mk[f].all()]); ar=np.linalg.norm(np.cross(Xh[tk[:,2]]-Xh[tk[:,0]],Xh[tk[:,3]]-Xh[tk[:,1]]),axis=1); 
        def orn(n,tk,ar):
            i=s.r.choice(len(tk),n,p=ar/ar.sum()); a,b=s.r.random((2,n)); q=Xh[tk[i]]; return q[:,0]*((1-a)*(1-b))[:,None]+q[:,1]*(a*(1-b))[:,None]+q[:,2]*(a*b)[:,None]+q[:,3]*((1-a)*b)[:,None]
        # kafa kapagi
        X=Xh+Nh*.035; uu=np.unique(tk); mp2=-np.ones(len(Xh),int); mp2[uu]=np.arange(len(uu)); o=s.ob('kapak',X[uu]*.1,mp2[tk],SAC,1); s.parc.append((o,X[uu],'bas',None))
        n=620; K=orn(n,tk,ar); a,e=aci(K); sgx=np.sign(K[:,0]+.28); dy=(K-hc)
        ust=sm((e-20)/35); yan=1-ust
        on_=(a<62)&(e<cizgi(a)+6); K=K[~on_]; a,e,ust,yan=a[~on_],e[~on_],ust[~on_],yan[~on_]; n=len(K); sgx=np.sign(K[:,0]+.28)
        yon=fr(sgx*(.55*ust*.9),np.where(e>50,.15,.0)-.95*yan*1.0,-(.95*ust+.55*yan)); yon[:,2]+=ust*(a<60)*.15
        L=(.30+.72*ust)*s.r.uniform(.85,1.2,n); ka=(.055+.062*ust)*s.r.uniform(.8,1.25,n)
        lift=.24; o_=np.argsort(e)
        P,Q=tut(K,yon+s.r.normal(0,.10,(n,3)),L,ka,7,6,h0=.03,lift=lift); o=s.ob('sac',P*.1,Q,SAC,1); s.parc.append((o,P,'bas',None))
        # on tutamlar: alindan yukari-yana hacim
        th=np.linspace(-52,50,30); kk=[]
        for q in th:
            a_=math.radians(q); el_=math.radians(float(cizgi(np.array([abs(q)]))[0])+4); d=np.array([sin(a_)*cos(el_),sin(el_),cos(a_)*cos(el_)]); _,ix,_=kd.find(Vector(hc+d*1.75)); kk.append(Xh[ix])
        kk=np.array(kk); n=len(kk); u_=np.linspace(0,1,n); yon=fr(np.where(kk[:,0]>-.42,.75,-.65),np.full(n,1.0),np.full(n,-.35)); P,Q=tut(kk,yon,.95*s.r.uniform(.9,1.15,n),.115*s.r.uniform(.85,1.2,n),8,8,h0=.03,lift=.34); o=s.ob('perc',P*.1,Q,SAC,1); s.parc.append((o,P,'bas',None))
        # ---- sakal
        if sakal:
            q=sakalm(Xh)>.55; tk=np.array([f for f in Gh2 if q[f].all()]); ar=np.linalg.norm(np.cross(Xh[tk[:,2]]-Xh[tk[:,0]],Xh[tk[:,3]]-Xh[tk[:,1]]),axis=1); n=2700; K=orn(n,tk,ar); a,e=aci(K)
            byk=np.abs(K[:,1]-(agz[1]+.2))<.12; yon=fr(np.where(byk&(np.abs(K[:,0])<.45),np.sign(K[:,0])*1.0,K[:,0]*.25),np.full(n,-.8),np.full(n,.12)); L=np.where(byk,.15,.17)*s.r.uniform(.8,1.25,n); P,Q=tut(K,yon+s.r.normal(0,.13,(n,3)),L,.026*s.r.uniform(.8,1.3,n),3,5,h0=.0,lift=.10)
            src=np.repeat([kd0.find(Vector(z))[1] for z in K],len(P)//n); o=s.ob('sakal',P*.1,Q,SAC,1); s.parc.append((o,P,None,src))
        s._giy(tunik,pant,bot,kus)
    def _giy(s,tunik,pant,bot,kus):
        R=s.R
        # ---- kiyafet
        KUM=s.mz('kumas',tunik,.85,sheen=.35,bump=.35,bsc=420,nz=.18,nsc=14); KU2=s.mz('astar',tuple(c*.55 for c in tunik),.9); PAN=s.mz('pantolon',pant,.85,sheen=.2,bump=.3,bsc=380,nz=.2); BOT=s.mz('bot',bot,.5,bump=.5,bsc=90,nz=.35); KUS=s.mz('kusak',kus,.75,sheen=.4,bump=.5,bsc=120,wave=(1,1,7),nz=.25,nsc=22); IC=s.mz('gomlek',(.80,.74,.62),.85,sheen=.3,bump=.3,bsc=420)
        elw=sum(W[b] for q in'LR' for b in I.kol('wrist.'+q)); Ht=F['helper-tights']; Yt=lambda f:R[f][:,1].mean(); Xt=lambda f:abs(R[f][:,0].mean()); kolu=sum(W[b] for q in'LR' for b in I.kol('upperarm01.'+q)); kf=lambda f:kolu[f].mean()
        lw=sum(W[b] for q in'LR' for b in I.kol('lowerarm01.'+q)); y0=s.J[B['upperleg01.L']['head']][1]; dz=s.J[B['lowerleg01.L']['head']][1]; ay=s.J[B['foot.L']['head']][1]; boy=s.J[B['neck01']['head']][1]
        s.giysi('gomlek',[f for f in Ht if Yt(f)>y0+.4 and Yt(f)<boy+(.42 if not (getattr(s,'T_',None) or {}).get('kenar') else .26) and elw[f].mean()<.3],.055,IC,2,.006,4)
        s.giysi('tunik',[f for f in Ht if Yt(f)>y0-.5 and (lw[f].mean()<.25) and Yt(f)<boy-.02-.55*max(0,1-Xt(f)/.62)*(R[f][:,2].mean()>.2) and True],.135,KUM,2,.012,8)
        def ete(X): 
            t=np.clip((y0+1.2-X[:,1])/3.6,0,1); an=np.arctan2(X[:,2],X[:,0]); q=1+.10*t+.045*t*np.sin(an*9)+.02*t*np.sin(an*17+1); c=np.array([0,0,.12]); Y=X.copy(); Y[:,[0,2]]=c[[0,2]]+(X[:,[0,2]]-c[[0,2]])*q[:,None]; return Y
        es=(getattr(s,'T_',None) or {}).get('etek',None); es=dz+.35 if es is None else ay+es
        s.giysi('etek',[f for f in F['helper-skirt'] if Yt(f)>es],.17,KUM,2,.012,3,ete)
        SER=s.mz('serit',(.70,.42,.09),.6,sheen=.3,bump=.6,bsc=200,nz=.3,nsc=30); fs=[f for f in F['helper-skirt'] if Yt(f)>es]; y1=min(Yt(f) for f in fs); s.giysi('serit',[f for f in fs if Yt(f)<y1+.38],.215+(.10 if (getattr(s,'T_',None) or {}).get('kenar') else 0),SER,2,.008,1,ete)
        s.giysi('kusak',[f for f in Ht if y0+.95<Yt(f)<y0+1.62 and kf(f)<.5 and Xt(f)<1.9],.235+(.10 if (getattr(s,'T_',None) or {}).get('kenar') else 0),KUS,2,.012,6)
        s.giysi('pant',[f for f in Ht if ay+.1<Yt(f)<y0+.6 and kf(f)<.5],lambda X:.09+.10*np.exp(-((X[:,1]-ay-1.25)/.5)**2),PAN,2,.006,5)
        s.giysi('bot',[f for f in Ht if R[f][:,1].mean()<ay+1.35 and kf(f)<.1],lambda X:np.where(X[:,1]<ay+.2,.11,.17),BOT,2,.01,10)
        s.yer=R[np.unique(np.array(F['body']))][:,1].min()-.12
    # --- bir kare
    def koy(s,P={},yuz={},bak=(0,0),yer=(0,0),don=0,kay=0):
        """P: kemik donusleri; yuz: kir,acik,kis,gul,ac,o,uz,kkalk,kic,kin,genis; bak: (saga,yukari) derece"""
        X=s.R.copy(); y=dict(yuz)
        if y.get('ac'): P=dict(P); 
        for a,w in y.items():
            if not w: continue
            i,d=s.U[a]
            if a=='kir': 
                for e in(0,1): X[i[e]]+=w*d[e][i[e]]*1.0
            else: X[i]+=w*d[i]
        mm,m=s.mat(P); H=m['head']
        root=np.eye(4); cd,sd=cos(math.radians(don)),sin(math.radians(don)); root[:3,:3]=np.array([[cd,0,sd],[0,1,0],[-sd,0,cd]]); root[:3,3]=[yer[0]*10+s.x*10,-s.yer+kay*10,yer[1]*10]
        T=root@np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1.]]); Z=np.array([[1,0,0],[0,0,-1],[0,1,0]])*.1
        def dun(Q): return (Q@T[:3,:3].T+T[:3,3])@Z.T
        def yaz(o,Q): o.data.vertices.foreach_set('co',dun(Q).astype('f4').ravel()); o.data.update()
        for o,X0,w,u in s.parc:
            if w is None: q=X0+(X[u]-s.R[u]); Q=q@H[:3,:3].T+H[:3,3]
            elif isinstance(w,str): Q=X0@H[:3,:3].T+H[:3,3]
            else:
                q=X[u] if u is not None and len(u)==len(X0) else X0; Mv=np.einsum('vb,bij->vij',w,mm); Q=np.einsum('vij,vj->vi',Mv[:,:3,:3],q)+Mv[:,:3,3]
            yaz(o,Q)
        ax,ay=np.radians(bak[0]),np.radians(bak[1]); Rg=np.array([[cos(ax),0,sin(ax)],[0,1,0],[-sin(ax),0,cos(ax)]])@np.array([[1,0,0],[0,cos(ay),sin(ay)],[0,-sin(ay),cos(ay)]])
        s.son=(dun,H)
        for e in s.goz:
            o,o2,a,b=s.goz[e]; c=s.gozc[e]
            for oo,q in((o,a),(o2,b)): yaz(oo,(q@Rg.T+c)@H[:3,:3].T+H[:3,3])
def parmak(s,taraf,k):
    """k: 0 acik, 1 yumruk; ya da 5'li liste (bas parmak..serce). s.faz: canli kip; parmak yalniz el hareketiyle oynar, el durunca durur"""
    P={}; sg=1 if taraf=='L' else -1; tek=not hasattr(k,'__len__'); fz=getattr(s,'faz',None)
    if tek: y=k; k=[k*.6]+[k+(1-min(1,k))*u for u in(-.02,.02,.07,.13)]
    else: k=list(k); y=float(np.mean(k[1:]))
    if fz is not None: # 29 Ara: surekli kipirti YOK. el durunca parmak durur; yalniz el hizla giderken hafifce geride kalir
        hz=getattr(s,'hiz',{}).get(taraf); m=min(1.,float(np.linalg.norm(hz))/1.6) if hz is not None else 0.; ge=(.045+.10*m*m)*max(0,1-y); k=[u+(ge*(.4 if d==0 else .8+.12*d) if (tek or u<.8) and u>=0 else 0) for d,u in enumerate(k)]
    hj=lambda n:s.J[B[n+'.'+taraf]['head']]; tj=lambda n:s.J[B[n+'.'+taraf]['tail']]; yan=hj('finger5-1')-hj('finger2-1'); f3=tj('finger3-3')-hj('finger3-1'); n_=np.cross(yan,f3); n_/=np.linalg.norm(n_)
    for d in range(1,6):
        f=tj(f'finger{d}-3')-hj(f'finger{d}-1'); ax=yan-f*(yan@f)/(f@f)
        if np.cross(ax,f)@np.array([-sg*1.,-.35,0])<0: ax=-ax
        for q in(1,2,3): P[f'finger{d}-{q}.{taraf}']=[(ax,(6+k[d-1]*{1:66,2:80,3:50}[q]) *(.6 if d==1 else 1))]
        if d>1: ya=(0,0,7,1.5,-4,-10)[d]*max(0,1-1.6*y); P[f'finger{d}-1.{taraf}'].append((n_,-ya))
    return P
def rahat(s): 
    P={'upperarm01.L':[('z',-38),('x',-4)],'upperarm01.R':[('z',38),('x',-4)],'lowerarm01.L':[('x',-18)],'lowerarm01.R':[('x',-18)],'clavicle.L':[('z',-4)],'clavicle.R':[('z',4)]}
    P.update(parmak(s,'L',.18)); P.update(parmak(s,'R',.18)); return P

def _don(a,b):
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); x=np.cross(a,b); n=np.linalg.norm(x); an=math.degrees(math.atan2(n,a@b))
    return (tuple(np.round(x/n,6)) if n>1e-6 else (1.,0.,0.)),an
def _M(r): return rot(np.array(r[0]),r[1])
def kol(s,t,hedef,dirsek,el=None):
    """t:'L'/'R' hedef: bilek konumu, dirsek: dirsegin bakacagi yon (dm, durus uzayi). el: elin (bilek->orta parmak) yonu"""
    j=lambda n:s.J[B[n+'.'+t]['head']]; S,E,Wr=j('upperarm01'),j('lowerarm01'),j('wrist'); a,b=np.linalg.norm(E-S),np.linalg.norm(Wr-E); h=np.array(hedef,float); d=h-S; L=min(np.linalg.norm(d),(a+b)*.995); u=d/np.linalg.norm(d); h=S+u*L
    x=(a*a-b*b+L*L)/(2*L); y=math.sqrt(max(0,a*a-x*x)); e=np.array(dirsek,float); e=e-u*(e@u); e/=np.linalg.norm(e); E2=S+u*x+e*y
    r1=_don(E-S,E2-S); R1=_M(r1); r2=_don(Wr-E,R1.T@(h-E2)); P={'upperarm01.'+t:[r1],'lowerarm01.'+t:[r2]}
    if el is not None: f=s.J[B['finger3-1.'+t]['head']]-Wr; r3=_don(f,(R1@_M(r2)).T@np.array(el,float)); P['wrist.'+t]=[r3]
    return P
