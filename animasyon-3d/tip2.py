from tip import *
from tip import _kurk
from scipy.interpolate import PchipInterpolator as Pc
BY=[0]
class Tip(Anime):
    # ================= kurulum
    def __init__(s,t):
        s.t=t=dict(t); c=t.get('cins','e'); y=t.get('yas',0); k=c=='k'; Y=t.setdefault('yuz',{})
        T=dict(hedef=hedef(c,max(-.80,min(1,y)) if y<0 else y*.55,t.get('kas',.45 if k else .6),t.get('kilo',.45),list(t.get('ek',()))+([(q,w*2.2*max(0,t.get('kas',.5)-.6)) for q,w in(('torso/torso-vshape-incr',.7),('torso/torso-muscle-pectoral-incr',.7),('measure/measure-shoulder-dist-incr',.55),('armslegs/l-upperarm-muscle-incr',.9),('armslegs/r-upperarm-muscle-incr',.9),('armslegs/l-lowerarm-muscle-incr',.6),('armslegs/r-lowerarm-muscle-incr',.6),('measure/measure-neck-circ-incr',.5))] if t.get('kas',.5)>.62 else [])),goz=1.0,kafa=1.0,bacak=t.get('bacak',1.02),el=.98 if k else 1.02,acik=0,dar=t.get('dar',.14 if k else max(0,.10-.25*max(0,t.get('kas',.6)-.6))),ay=0,tip=c,kenar=14,giysi=1.,kadin=k,
            boyK=t.get('kafa',2.62 if y>=0 else 2.70),uzun=Y.get('uzun',((1.22,1.04,.94) if k else (1.30,1.04,.92)) if y>=0 else (1.12,1.05,.97)))
        s.T_=T; Yk_=np.array(Yk); cn=Y.get('cene',.10 if k else .42) if y>=0 else 0; h=Y.get('homo',0)
        W_=np.array(Wk)*(1+cn*np.exp(-((Yk_-.09)/.10)**2)+cn*.35*np.exp(-((Yk_-.25)/.08)**2)-Y.get('alin',0)*.0)
        Zf_=np.array(Zf)+h*(.10*np.exp(-((Yk_-.17)/.12)**2)+.055*np.exp(-((Yk_-.49)/.05)**2)-.12*np.clip((Yk_-.55)/.2,0,1)*(1-np.clip((Yk_-.9)/.1,0,1))); Wx=W_*(1+h*.10*np.exp(-((Yk_-.45)/.12)**2)-h*.16*np.exp(-((Yk_-.8)/.12)**2))
        s.w_,s.f_,s.b_=Pc(Yk,Wx),Pc(Yk,Zf_),Pc(Yk,Zb); bh=Y.get('burun',.058 if k or y<0 else .078)*(1-.35*h); bw=Y.get('burunw',.026 if k or y<0 else .034)*(1+1.1*h); s.bur=lambda x,y_:bh*np.exp(-(x/bw)**2-((y_-.262)/np.where(y_>.262,.085,.022))**2)
        super(Anime,s).__init__(T=T,tohum=t.get('tohum',1),ten=lin(t.get('ten','#efbd96')),goz=lin(t.get('goz','#6b4526')),sac=lin(t.get('sac','#4a2f22')),sakal=False)
    def yz_(s,x,y):
        w=np.maximum(s.w_(y),1e-4); u=np.clip(np.abs(x)/w,0,1); c=(1-u**2.25)**(1/2.25); return (s.f_(y)+s.b_(y))/2+(s.f_(y)-s.b_(y))/2*c+s.bur(x,y)
    def yuz_n(s,az,y,off=0):
        a=math.radians(az); n=2.25; f=lambda v:math.copysign(abs(v)**(2/n),v); m=(s.f_(y)+s.b_(y))/2; h=(s.f_(y)-s.b_(y))/2; return [(float(s.w_(y))+off)*f(sin(a)),y,float(m)+(float(h)+off)*f(cos(a))]
    def ek(s,ad,X,Q,renk,no,kem='head',sub=1,sol=0,wm=None):
        """duz renkli parca; X dm"""
        s.sayi=getattr(s,'sayi',0)+1; m=s.mz(f'{ad}{s.sayi}',lin(renk),.5); o=s.ob(ad,np.asarray(X)*.1,Q,m,sub,sol); o.pass_index=no
        if wm is None and kem!='head': wm=np.zeros((len(X),len(s.bn))); wm[:,s.bn.index(kem)]=1
        s.parc.append((o,np.asarray(X,float),'bas' if wm is None else wm,None)); return o
    def bas_(s,P): return s.uz(P)*s.HH+s.C0
    def _kur(s,ten,goz,sac,*a):
        t=s.t; R=s.R; ten=np.array(ten); s.rk=dict(goz=np.array(goz),sac=np.array(sac),ten=ten); mp=-np.ones(len(V),int); bas=np.unique(np.array(F['body']))
        P=R[bas]; Pw=wh[bas]; q=P[(Pw>.9)&(np.abs(P[:,0])<.1)&(P[:,2]>s.gozc['l'][2]-.3)]; cene=q[:,1].min(); on=q[np.abs(q[:,1]-s.gozc['l'][1])<.25][:,2].max()
        s.HH=s.T_['boyK']; s.C0=np.array([0,cene-.04+t.get('boyun',0),on-.392*s.HH+.02]); s.yb=s.J[B['neck01']['head']][1]; s.y0=s.J[B['upperleg01.L']['head']][1]; s.Sx=s.J[B['upperarm01.L']['head']][0]
        TEN=s.mz('ten',ten,.5,vc=True); el=sum(W[b] for q in'LR' for b in I.kol('wrist.'+q)); s.elw=el
        gor=((wn>.02)&(R[:,1]<cene+.75)&(R[:,1]>s.yb-.15)&(np.abs(R[:,0])<.62)&(wh<.75))|(el>.22)|((R[:,1]>s.yb-.15)&(np.abs(R[:,0])<.62)&(R[:,1]<cene+.3)&(wh<.6)); Fb=[f for f in F['body'] if gor[f].all()]; u=np.unique(np.array(Fb)); mp[u]=np.arange(len(u)); X=R[u].copy()
        by=(np.abs(X[:,0])<1.3)&(X[:,1]>s.yb-1); tt=np.clip((X[:,1]-(cene-.30))/.55,0,1); tt=tt*tt*(3-2*tt)*by; X[:,0]*=1-.38*tt; zc=s.C0[2]-.02*s.HH; X[:,2]=zc+(X[:,2]-zc)*(1-.42*tt)
        cl=np.tile(ten,(len(u),1)); ev=t.get('eldiven'); 
        if ev: cl[el[u]>.3]=lin(ev)
        if t.get('ayak',0): pass
        o=s.ob('ten',X*.1,[[mp[i] for i in f] for f in Fb],TEN,2,0,cl); o.pass_index=1; s.parc.append((o,X,s.wm[u],None))
        # kafa
        ny,na=230,340; yy=.5-.5*np.cos(np.linspace(0,pi,ny)); th=np.linspace(-pi,pi,na,endpoint=False); Y,A=np.meshgrid(yy,th,indexing='ij'); n=2.25; sp=lambda v:np.sign(v)*np.abs(v)**(2/n)
        m=(s.f_(Y)+s.b_(Y))/2; h=(s.f_(Y)-s.b_(Y))/2; x=s.w_(Y)*sp(np.sin(A)); z=m+h*sp(np.cos(A)); z=z+np.where(np.cos(A)>0,s.bur(x,Y),0); G_=np.stack([x,Y,z],-1).reshape(-1,3); Q=[[j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i] for j in range(ny-1) for i in range(na)]
        X=s.bas_(G_); o=s.ob('yuz',X*.1,Q,s.mz('yuz',ten,.5,vc=True),0,0,G_*.5+.5); o.pass_index=2; s.parc.append((o,X,'bas',None)); gx,gy,gz=G_.T; az=np.degrees(np.arctan2(np.abs(gx),gz+.02))
        if not t.get('kulaksiz') and t.get('sactip') not in('kut','duz','misir'):
            kul=np.abs(yukle('ears/l-ear-wing-incr')).sum(1); kul=kul>kul.max()*.02; ko=t['yuz'].get('kulak',1.)
            for sg in(1,-1):
                Fk=[f for f in F['body'] if kul[f].all()]; u=np.unique(np.array(Fk)); mp[:]=-1; mp[u]=np.arange(len(u)); K=V[u].copy(); K-=K[np.argsort(K[:,0])[:20]].mean(0); K*=1.12*ko*s.HH/2.85; K[:,0]*=sg; K[:,1]*=1.1; K+=s.C0+s.uz([sg*(float(s.w_(.385))-.024),.385,-.055])*s.HH; o=s.ob('kulak',K*.1,[[mp[i] for i in f][::sg] for f in Fk],TEN,1,0,np.tile(ten,(len(u),1))); o.pass_index=1; s.parc.append((o,K,'bas',None))
        N=s._nrm(X,Q); s.Xh,s.Nh=X,N; kd=KDTree(len(X)); [kd.insert(Vector(p),i) for i,p in enumerate(X)]; kd.balance(); s.kd=kd
        s.SAC=s.mz('sac',sac,.5); st=t.get('sactip','dagin'); HAT=dict(kel=None,tepeacik=[.62,.60,.56,.52,.40,.22,.16],geri=[.83,.80,.69,.55,.40,.22,.16]).get(st,[.80,.79,.70,.55,.40,.22,.16])
        if t.get('hominin'): HAT=[.66,.66,.60,.50,.34,.10,.06]
        if HAT is not None:
            tep=gy>np.interp(az,[0,30,55,75,95,130,180],HAT)
            if st=='tepeacik': tep&=(gy<.66)&(az>80)
            tk=np.array([f for f in Q if tep[f].all()]); u=np.unique(tk); mp2=-np.ones(len(X),int); mp2[u]=np.arange(len(u)); X2=(X+N*(.05 if st!='tepeacik' else .035))[u]; o=s.ob('kapak',X2*.1,mp2[tk],s.SAC,0); o.pass_index=6; s.parc.append((o,X2,'bas',None))
        s.tut_=[]; getattr(s,'sac_'+st,lambda:None)(); s._sac_kur(s.tut_); s._sakal(); s.goz={}; s._giyim(); 
        for a in t.get('aksesuar',()): a=(a,) if isinstance(a,str) else a; getattr(s,'ak_'+a[0])(*a[1:])
        for a in t.get('esya',()): s._esya(*a)
        s.yer=R[bas][:,1].min()-.12
    # ================= sac
    def _sac_kur(s,L,uzun=False):
        PP=[];QQ=[];of=0;kis=[]; sp=any((a if isinstance(a,str) else a[0]) in('kep','sapka','bere','silindir','asci','migfer','pilot','bobi','kask') for a in s.t.get('aksesuar',()))
        for q,d,l,k,kw in L:
            if sp and q[1]>.68: continue
            kw=dict(kw); uz=kw.pop('uz',0); P,Q=s.tutam(q,d,l,k,**kw); PP.append(P); QQ+=[[i+of for i in f] for f in Q]; of+=len(P); kis.append(np.full(len(P),uz))
        if not PP: return
        P=np.concatenate(PP); uz=np.concatenate(kis); al=np.where(uz>0,np.clip((P[:,1]-(s.C0[1]-.95))/1.15,.12,1),1); wm=np.zeros((len(P),len(s.bn))); wm[:,s.bn.index('head')]=al; wm[:,s.bn.index('spine01')]=1-al; o=s.ob('sac',P*.1,QQ,s.SAC,1); o.pass_index=6; s.parc.append((o,P,wm,None))
    def tutam(s,kok,yon,L,ka,kivir=0,kalk=.0,uc=0,n=10,yc=8,cek=.0,incelik=.42,dalga=0,frek=2.,faz=0,kut=0,gom=.03):
        H=s.HH; p=s.bas_(kok); d=np.array(yon,float); d/=np.linalg.norm(d); L=L*H; ka=ka*H; pts=[];ns=[]
        for j in range(n+1):
            t=j/n; _,ix,_=s.kd.find(Vector(p)); nn=s.Nh[ix]; dist=(p-s.Xh[ix])@nn; q=p+nn*max(0,(gom*H+ka*.30)-dist); pts.append(q+nn*kalk*H*sin(pi*min(1,t*.9))); ns.append(nn)
            if t<uc or dist<.0: d=d-nn*(d@nn)*(1 if t<uc else .5)
            d=d+np.array([0,-1,0])*cek/n+np.array([kivir,0,0])/n; d/=np.linalg.norm(d); p=q+d*L/n
        if dalga:
            for j in range(n+1):
                t=j/n; tt=pts[min(j+1,n)]-pts[max(j-1,0)]; a=np.cross(tt/np.linalg.norm(tt),ns[j]); a/=max(1e-6,np.linalg.norm(a)); w=min(1,t*2.5)*dalga*H; pts[j]=pts[j]+a*w*sin(2*pi*frek*t+faz)+ns[j]*w*.6*(1+cos(2*pi*frek*t+faz))
        P=[];Q=[]
        for j in range(n+1):
            t=j/n; tt=pts[min(j+1,n)]-pts[max(j-1,0)]; tt/=max(1e-6,np.linalg.norm(tt)); a=np.cross(tt,ns[j]); a/=max(1e-6,np.linalg.norm(a)); b=np.cross(a,tt); w=ka*min(1,.60+t*1.6)*((1-t**1.7)**.95 if not kut else (1-t**9*.75))+.002
            for c in range(yc): an=2*pi*c/yc; P.append(pts[j]+a*cos(an)*w+b*(sin(an)*w*incelik+(.18*w if sin(an)>.9 else 0)))
        for j in range(n):
            for c in range(yc): Q.append([j*yc+c,j*yc+(c+1)%yc,(j+1)*yc+(c+1)%yc,(j+1)*yc+c])
        Q.append(list(range(yc))[::-1]); Q.append([n*yc+c for c in range(yc)]); return np.array(P),Q
    def T(s,q,d,l,k,**kw): s.tut_.append((q,d,l*s.t.get('sacboy',1),k,kw))
    def _dip(s,Lr=(.15,.20,.24,.28),ka=(.06,.07,.08,.09),alt=(.36,.48,.62,.76)):
        r=s.r
        for y,n_,l,k in zip(alt,(9,11,12,11),Lr,ka):
            for i in range(n_): az=96+168*(i+.5*(int(y*50)%2))/n_+r.normal(0,3); a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.75,-.75 if y<.7 else -.25,cos(a)*.75-.25],l*r.uniform(.85,1.2),k*r.uniform(.9,1.15),cek=.4,uc=.45,kalk=.015)
    def _sakak(s,l=1,uz=0):
        for sg in(1,-1):
            for az,y,L_,k in((70,.66,.30,.055),(80,.60,.27,.060),(90,.56,.26,.065)): s.T(s.yuz_n(sg*az,y),[sg*.20,-1,.06],L_*l,k,cek=.3,uc=.4,kalk=.012,uz=uz)
    def _tepe(s,yk=-.05,uc=.42,cek=.55,kalk=.045,l=1,yan=.25,on=True):
        r=s.r
        for y,azs,Lr,ka in((.78,range(-168,181,26),.27,.088),(.88,range(-150,181,30),.34,.105),(.955,range(-160,181,40),.36,.110)):
            for az in azs:
                if on and abs(az)<40 and y<.9: continue
                a=math.radians(az+r.normal(0,5)); s.T(s.yuz_n(az,y),[sin(a)+yan,yk,cos(a)*.75-.25],Lr*l*r.uniform(.88,1.15),ka*r.uniform(.92,1.1),cek=cek,uc=uc,kalk=kalk)
    def _percem(s,L,y0=.86,one=.62,uz=0):
        for x,l,k,kv in L: y=y0-.55*x*x; s.T([x*.72,y,float(s.yz_(np.array(x),np.array(y)))],[x*1.5+kv*.35,-.75,one],l,k,cek=1.5,kivir=kv*.5,kalk=.035,uz=uz)
    PER=((-.30,.40,.080,-.55),(-.205,.33,.088,-.35),(-.095,.40,.096,-.75),(-.01,.27,.072,.30),(.085,.42,.100,.80),(.19,.36,.092,.60),(.29,.42,.082,.35))
    def sac_dagin(s): s._dip(); s._tepe(yk=.15,uc=.25); s._sakak(); s._percem(s.PER)
    def sac_perde(s): s._dip((.24,.30,.34,.34)); s._tepe(); s._sakak(1.35); s._percem([(x,l*1.18,k,kv) for x,l,k,kv in s.PER])
    def sac_dik(s,u=1.):
        r=s.r; s._dip((.20,.25,.30,.32)); s._sakak()
        for y,azs,Lr in((.78,range(-168,181,24),.34),(.88,range(-150,181,30),.42),(.955,range(-160,181,40),.42)):
            for az in azs: a=math.radians(az+r.normal(0,7)); s.T(s.yuz_n(az,y),[sin(a)*.95,.62+.5*(y>.85),cos(a)*.75-.25],Lr*u*r.uniform(.8,1.2),.085*r.uniform(.9,1.15),cek=.55,kalk=.02,incelik=.55)
        s._percem([(x,l*.85,k*.95,kv) for x,l,k,kv in s.PER])
    def sac_cilgin(s): s.sac_dik(1.25); s._dip((.30,.36,.40,.42))
    def sac_kisa(s):
        r=s.r; s._dip((.10,.13,.15,.18),(.05,.055,.06,.07)); s._sakak(.62)
        for y,azs,Lr in((.74,range(-170,181,20),.15),(.82,range(-170,181,20),.18),(.90,range(-160,181,28),.20),(.96,range(-150,181,45),.20)):
            for az in azs: a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.6+.35,.35 if abs(az)<70 else -.1,cos(a)*.6+.05],Lr*r.uniform(.85,1.2),.062,cek=.4,uc=.35,kalk=.02)
    def sac_roma(s):
        r=s.r; s._dip((.10,.13,.15,.18),(.05,.055,.06,.07)); s._sakak(.7)
        for y,azs,Lr in((.955,range(-160,181,36),.24),(.90,range(-170,181,24),.24),(.83,range(-170,181,18),.20)):
            for az in azs: a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.8,-.25,cos(a)*.9+.35],Lr*r.uniform(.9,1.15),.058,cek=.6,uc=.7,kalk=.012)
        for x in np.linspace(-.29,.29,11): s.T([x*.95,.82-.35*x*x,float(s.yz_(np.array(x*.95),np.array(.82-.35*x*x)))],[x*.8+.12,-1,.25],r.uniform(.13,.18),.046,cek=.5,uc=.3,kalk=.02)
    def sac_tepeacik(s):
        r=s.r
        for y,n_,l in((.30,9,.12),(.40,11,.14),(.50,13,.16),(.60,14,.17),(.68,14,.16)):
            for i in range(n_): az=78+204*(i+.5*(int(y*50)%2))/n_; a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.4,-.6,cos(a)*.4-.4],l*r.uniform(.85,1.2),.052,cek=.3,uc=.6,kalk=.012)
    def _geri(s,hedef_=None,l=.62,y1=.80,ka=.056):
        r=s.r; hy=np.interp
        for i,x in enumerate(np.linspace(-1,1,21)):
            az=x*88; y=hy(abs(az),[0,30,55,75,90],[.83,.80,.70,.56,.42]); q=s.yuz_n(az,y); a=math.radians(az); d=(np.array(hedef_)-q) if hedef_ is not None else np.array([sin(a)*.15,.62*cos(a)-.12*abs(sin(a)),-1.]); s.T(q,d,l*(1. if hedef_ is None else np.linalg.norm(d)/.62*1.02),ka*r.uniform(.9,1.12),uc=.95,kalk=.012,n=14,gom=.02)
        for y,azs in((.90,range(-60,61,24)),(.95,range(-160,181,40)),(.80,range(100,261,20)),(.62,range(98,263,18)),(.44,range(100,261,20)),(.30,range(110,251,22))):
            for az in azs: q=s.yuz_n(az,y); a=math.radians(az); d=(np.array(hedef_)-q) if hedef_ is not None else np.array([sin(a)*.2,.1 if y>.85 else -.6,-1 if y>.85 else -.2]); s.T(q,d,(.34 if hedef_ is None else np.linalg.norm(d)*1.02),ka,uc=.95,kalk=.015)
    def sac_geri(s): s._geri()
    def sac_yana(s):
        r=s.r; s._dip((.10,.13,.16,.20),(.05,.055,.06,.075)); s._sakak(.6)
        for i,y in enumerate((.80,.83,.86,.89,.92,.95)):
            for j in range(3): z=float(s.yz_(np.array(-.12),np.array(y))); s.T([-.17+.05*j,y,z*(1-.35*j)-.05*j],[1.,.45-.06*i,-.12-.35*j],.52*r.uniform(.92,1.1),.076,cek=.9,uc=.35,kalk=.050)
        for y in(.76,.82,.88): s.T([-.20,y,float(s.yz_(np.array(-.20),np.array(y)))],[-.7,-.3,-.8],.32,.060,uc=.7,cek=.5,kalk=.012)
        for az in range(110,260,24): a=math.radians(az); s.T(s.yuz_n(az,.92),[sin(a),-.2,cos(a)],.36,.08,uc=.7,cek=.8)
    def sac_duz(s,l=1.0,da=0,per=True,ka=1.):
        r=s.r; dk=dict(dalga=da,frek=2.2) if da else {}
        for y,n_,Lr,k in((.50,11,1.02,.085),(.62,12,1.05,.095),(.74,12,1.02,.10)):
            for i in range(n_): az=100+160*(i+.5*(int(y*50)%2))/n_+r.normal(0,2); a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*(.28+da*4),-1,cos(a)*.30-.30],Lr*l*r.uniform(.9,1.08),k*ka*r.uniform(.9,1.1),cek=.5,uc=.16,kalk=.035,kivir=.10*sin(i*2.1),n=16,uz=1,faz=r.uniform(0,6),**dk)
        for y,azs,Lr in((.80,range(-168,181,24),.42),(.90,range(-150,181,30),.46),(.965,range(-160,181,45),.42)):
            for az in azs: a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a),-.12,cos(a)*.75-.25],Lr*r.uniform(.9,1.1),.092,cek=1.3,uc=.75,kalk=.02,**({} if not da else dict(dalga=da*.5,frek=1.5,faz=r.uniform(0,6))))
        for sg in(1,-1):
            for az,y,L_,k in((62,.72,.44,.050),(72,.68,.50,.056),(84,.64,.52,.062)): s.T(s.yuz_n(sg*az,y),[sg*(.20+da*2),-1,.0],L_*max(.75,l*1.35),k,cek=.6,uc=.16,kalk=.02,n=14,uz=1,faz=r.uniform(0,6),**dk)
        if per: s._percem([(-.29,.30,.062,-.75),(-.21,.33,.070,-.65),(-.12,.30,.070,-.45),(-.035,.25,.062,-.15),(.05,.26,.066,.25),(.135,.31,.072,.55),(.22,.33,.070,.65),(.295,.30,.060,.7)],.875,.60)
        else:
            for sg in(1,-1):
                for x,L_,k in((.03,.62,.075),(.09,.60,.080),(.16,.55,.075)): y=.90-.5*x*x; s.T([sg*x*.6,y,float(s.yz_(np.array(x),np.array(y)))],[sg*1.0,-.35,.32],L_*max(.8,min(1.2,l)),k,cek=1.5,uc=.32,kalk=.035,n=14,uz=1,**dk)
    def sac_uzun(s): s.sac_duz(s.t.get('uz',.62),0,False)
    def sac_dalgali(s): s.sac_duz(s.t.get('uz',1.),.030,False)
    def sac_kut(s): s.sac_duz(.42,0,True); s._kakul()
    def sac_kakul(s): s.sac_duz(s.t.get('uz',1.1),0,True); s._kakul()
    def _kakul(s,l=.36):
        for x in np.linspace(-.30,.30,10): y=.86-.5*x*x; s.T([x*.85,y,float(s.yz_(np.array(x*.85),np.array(y)))],[x*.7,-1,.42],l,.050,cek=.9,kalk=.03,kut=.0)
    def _bukle(s,n=150,l=.15,k=.040,y0=.16,uz=0,da=.030,fr_=1.6,per=True):
        r=s.r; i=0
        while i<n:
            y=1-(1-y0)*r.random()**1.0; az=r.uniform(-180,180); lim=np.interp(abs(az),[0,30,55,75,95,130,180],[.80,.78,.70,.55,.40,.22,.16])
            if y<max(lim,y0) or y>.95: continue
            a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.6+r.normal(0,.6),r.normal(-.1,.5),cos(a)*.6+r.normal(0,.6)],l*r.uniform(.8,1.25),k*r.uniform(.85,1.2),cek=.6,kivir=r.choice([-2.4,2.4]),n=8,kalk=.018,incelik=.7,dalga=da,frek=fr_,faz=r.uniform(0,6),uz=uz); i+=1
    def sac_kivircik(s): s._bukle(230,.115,.042,da=.018,fr_=1.2)
    def sac_burgu(s):
        r=s.r; s._bukle(80,.2,.05)
        for y,n_ in((.40,12),(.52,16),(.64,18),(.76,18),(.86,16),(.94,10)):
            for i in range(n_):
                az=(58 if y<.8 else 20)+(244 if y<.8 else 320)*(i+.5*r.random())/n_; a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.9,-.5,cos(a)*.7-.1],.62*r.uniform(.8,1.15),.040,cek=4.0,n=22,dalga=.032,frek=4.2,faz=r.uniform(0,6),incelik=.8,uz=1)
        for x in np.linspace(-.26,.26,8): s.T([x*.8,.88,float(s.yz_(np.array(x*.8),np.array(.88)))],[x*3,-.2,.8],.32,.036,cek=2,n=14,dalga=.025,frek=2.6,faz=x*20,incelik=.8)
    def sac_rasta(s):
        r=s.r; s._geri(l=.5)
        for y,n_ in((.46,11),(.60,13),(.74,14),(.86,12)):
            for i in range(n_): az=72+216*(i+.5*r.random())/n_; a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.8,.0,cos(a)*.7-.3],s.t.get('uz',.85)*r.uniform(.8,1.15),.036,cek=2.0,n=16,kut=1,incelik=.9,kivir=r.normal(0,.5),uz=1)
        for x in(-.24,-.12,.12,.24): s.T([x*.7,.87,float(s.yz_(np.array(x),np.array(.87)))],[x*3.5,.25,.5],.62,.034,cek=2.4,n=16,kut=1,incelik=.9,uz=1)
    def sac_misir(s):
        r=s.r
        for y,n_,l in((.60,20,1.08),(.74,22,1.18),(.88,20,1.25)):
            for i in range(n_):
                az=62+236*(i+.5*(int(y*50)%2))/(n_-1); a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.5,-1.1 if y>.8 else -2,cos(a)*.4],l,.040,cek=5.,n=22,kut=1,incelik=.9,uz=1,dalga=.006,frek=9)
        for x in np.linspace(-.31,.31,13): y=.88-.4*x*x; s.T([x*.9,y,float(s.yz_(np.array(x*.9),np.array(y)))],[x*.6,-1,.40],.30,.036,cek=.9,kut=1,incelik=.8,dalga=.004,frek=6)
        for az in range(-180,180,20): a=math.radians(az); s.T(s.yuz_n(az,.965),[sin(a),-.1,cos(a)],.36,.05,cek=1.2,uc=.9)
    def _top(s,c,r_,n=26,no=6):
        r=s.r; c=np.array(c,float); P=[];Q=[]; nn,mm=22,14
        for j in range(mm):
            for i in range(nn): th,ph=pi*j/(mm-1),2*pi*i/nn; q=1+.07*sin(6*ph+5*th); P.append(c+r_*q*np.array([sin(th)*cos(ph),cos(th)*.92,sin(th)*sin(ph)]))
        for j in range(mm-1):
            for i in range(nn): Q.append([j*nn+i,j*nn+(i+1)%nn,(j+1)*nn+(i+1)%nn,(j+1)*nn+i])
        o=s.ob('sac',s.bas_(np.array(P))*.1,Q,s.SAC,1); o.pass_index=no; s.parc.append((o,s.bas_(np.array(P)),'bas',None))
    def sac_topuz(s):
        c=[0,1.02,-.24]; s._geri(c); s._top(c,.17); r=s.r
        for sg in(1,-1): s.T(s.yuz_n(sg*66,.66),[sg*.25,-1,.25],.46,.022,cek=.6,kivir=-sg*.8,n=12); s.T(s.yuz_n(sg*24,.83),[sg*1.1,-.2,.75],.34,.030,cek=2.2,kalk=.04)
    def sac_hotoz(s): c=[0,1.12,-.10]; s._geri(c,ka=.062); s._top(c,.125)
    def sac_enseTopuz(s): c=[0,.52,-.52]; s._geri(c); s._top(c,.17); s._yankabar()
    def _yankabar(s):
        for sg in(1,-1):
            for x,y,l in((.02,.90,.60),(.06,.87,.60),(.10,.85,.56),(.15,.82,.52)): s.T([sg*x,y,float(s.yz_(np.array(x),np.array(y)))],[sg*1.,-.12,.1],l,.062,cek=1.5,uc=.45,kalk=.05,dalga=.012,frek=3)
    def sac_atkuyrugu(s):
        c=[0,.92,-.42]; s._geri(c); r=s.r
        for i in range(12): a=2*pi*i/12; s.T([c[0]+.05*cos(a),c[1]+.05*sin(a),c[2]-.02],[2.2+.3*cos(a),.8+.3*sin(a),-.5],s.t.get('uz',.95)*r.uniform(.85,1.1),.095,cek=4.0,n=14,uz=1,gom=0,incelik=.7)
        s._percem([(x,l*.92,k,kv) for x,l,k,kv in s.PER])
    def sac_ikiz(s):
        for sg in(1,-1): s._geri_yan(sg); [s.T([sg*.42+.04*cos(i),.84+.04*sin(i),-.16],[sg*(1.0+.25*cos(i*2.1)),.35+.2*sin(i*1.7),.0],1.25*s.r.uniform(.85,1.1),.105,cek=4.5,n=18,uz=1,gom=0,incelik=.7,dalga=.03,frek=1.3,faz=i) for i in range(9)]
        s._percem([(-.29,.36,.062,-.75),(-.21,.38,.070,-.65),(-.12,.34,.070,-.45),(-.035,.29,.062,-.15),(.05,.30,.066,.25),(.135,.35,.072,.55),(.22,.38,.070,.65),(.295,.36,.060,.7)],.875,.60)
    def _geri_yan(s,sg):
        c=np.array([sg*.42,.84,-.16])
        for az in range(8,180,17):
            for y in(.88,.70,.50):
                if y<np.interp(az,[0,30,55,75,95,130],[.80,.78,.68,.55,.38,.2]): continue
                q=np.array(s.yuz_n(sg*az,y)); s.T(q,c-q,np.linalg.norm(c-q)*1.02,.075,uc=.95,kalk=.015)
    def _orgu(s,q0,yol,ka=.055,n=9,toka=None):
        """yol: kafa birimi noktalar; bogumlu orgu"""
        yol=np.array(yol,float); t=np.linspace(0,1,len(yol)); PP=[];QQ=[];of=0
        for i in range(n):
            u=(i+.5)/n; c=np.array([np.interp(u,t,yol[:,k]) for k in range(3)]); d=np.array([np.interp(min(1,u+.05),t,yol[:,k])-np.interp(max(0,u-.05),t,yol[:,k]) for k in range(3)]); d/=np.linalg.norm(d); a=np.cross(d,[0,0,1.]); a/=max(1e-6,np.linalg.norm(a)); b=np.cross(a,d); w=ka*(1-.35*u); ll=np.linalg.norm(np.diff(yol,axis=0),axis=1).sum()/n
            for sg in(1,-1):
                cc_=c+a*sg*w*.42+b*(.01*sg); dd=d*.9+a*sg*-.55; dd/=np.linalg.norm(dd); aa=np.cross(dd,b); 
                for j in range(8):
                    for m in range(10): th,ph=pi*j/7,2*pi*m/10; PP.append(cc_+dd*cos(th)*ll*.85+aa*sin(th)*cos(ph)*w*.72+b*sin(th)*sin(ph)*w*.72)
                for j in range(7):
                    for m in range(10): QQ.append([of+j*10+m,of+j*10+(m+1)%10,of+(j+1)*10+(m+1)%10,of+(j+1)*10+m])
                of+=80
        e=yol[-1]; P=s.bas_(np.array(PP)); al=np.clip((P[:,1]-(s.C0[1]-.95))/1.15,.12,1); wm=np.zeros((len(P),len(s.bn))); wm[:,s.bn.index('head')]=al; wm[:,s.bn.index('spine01')]=1-al; o=s.ob('sac',P*.1,QQ,s.SAC,1); o.pass_index=6; s.parc.append((o,P,wm,None)); s.T(e,[0,-1,.1],.16,ka*.8,uz=1,gom=0)
        if toka: s._kure(e,ka*1.0,toka,31,wmk=wm[-1:])
    def _kure(s,c,r_,renk,no,wmk=None,ol=(1,1,1)):
        P=[];Q=[]
        for j in range(9):
            for i in range(14): th,ph=pi*j/8,2*pi*i/14; P.append(np.array(c)+r_*np.array(ol)*[sin(th)*cos(ph),cos(th),sin(th)*sin(ph)])
        for j in range(8):
            for i in range(14): Q.append([j*14+i,j*14+(i+1)%14,(j+1)*14+(i+1)%14,(j+1)*14+i])
        P=s.bas_(np.array(P)); s.ek('kure',P,Q,renk,no,wm=None if wmk is None else np.repeat(wmk,len(P),0))
    def sac_orgulu(s):
        s.sac_duz(.60,0,False) if s.t.get('uz',1)>.5 else s._geri()
        for sg in(1,-1): x=.36; s._orgu(None,[[sg*x,.46,.12],[sg*(x+.05),.20,.20],[sg*(x+.02),-.05,.30],[sg*(x-.05),-.32,.42],[sg*(x-.07),-.52,.44]],s.t.get('orguk',.060),9,s.t.get('toka'))
    def sac_topkuyruk(s):
        c=[0,1.0,-.20]; s._geri(c,ka=.06); r=s.r
        for i in range(16): a=2*pi*i/16; s.T(c,[cos(a)*.8,1.1,sin(a)*.6-.2],.34*r.uniform(.8,1.3),.045,cek=1.3,gom=0,n=9)
        for sg in(1,-1): s.T(s.yuz_n(sg*62,.68),[sg*.5,-1,.25],.48,.026,cek=.8,n=12); s.T(s.yuz_n(sg*95,.45),[sg*.5,-1,-.1],.42,.05,cek=.8,n=12)
    def sac_vahsi(s):
        s.sac_duz(s.t.get('uz',.55),.022,False); s._dip((.40,.44,.46,.44),(.055,.06,.065,.07)); s._sakak(1.3)
    # ================= sakal
    def _sakal(s):
        sk=s.t.get('sakal') or {}; r=s.r; tp=sk.get('tip'); rn=lin(sk.get('renk',s.t.get('sac','#4a2f22'))); 
        if tp in('tam','uzun','keci'):
            sac,s.SAC=s.SAC,s.mz('sakal',rn,.5); L=[]; b=sk.get('boy',.16 if tp=='tam' else .55)
            def ekl(az,y,l,k,z=.55): a=math.radians(az); L.append((s.yuz_n(az,y),[sin(a)*.42,-1,cos(a)*z],l,k,dict(cek=.8,uc=.0,kalk=.012,gom=.004)))
            if tp!='keci':
                for y,azs,q in((.24,(-74,-62,62,74),.7),(.17,range(-66,67,12),.85),(.10,range(-60,61,12),1.),(.045,range(-60,61,20),1.1)):
                    for az in azs:
                        if abs(az)<20 and y>.13: continue
                        ekl(az+r.normal(0,2),y,b*q*r.uniform(.85,1.15)*(1-.45*abs(az)/75 if tp=='uzun' else 1),.050 if tp=='tam' else .062)
            else:
                for y,azs in((.10,(-16,-5,6,17)),(.05,(-24,-8,8,24))): 
                    for az in azs: ekl(az,y,b*r.uniform(.8,1.1),.036)
            s._sac_kur([(q,d,l,k,kw) for q,d,l,k,kw in L]); s.SAC=sac
    # ================= giyim
    def _kabuk(s,parca,Fq,of,duz,bol,mx=None,extra=None,ad=None):
        BY[0]+=1; o,X,u=s.giysi(ad or f'{parca}{s.T_["tip"]}',Fq,of,s.mz(parca,(1,1,1),.5,vc=True),2,0,duz,extra); o.pass_index=dict(ust=3,alt=4,etek=5)[parca]; me=o.data; n=len(X)
        # boyama icin dinlenme konumu (govde yuzeyi) ve kol olcusu
        D0=s.R[u]; c=(D0+10)/20; at=me.color_attributes.new('renk','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.c_[c,np.ones(n)].astype('f4').ravel())
        a=np.full(n,-9.); kw=np.zeros(n)
        for q in'LR':
            j=lambda b:s.J[B[b+'.'+q]['head']]; S_,E,Wr=j('upperarm01'),j('lowerarm01'),j('wrist'); w=sum(W[b] for b in I.kol('upperarm01.'+q))[u]; w2=sum(W[b] for b in I.kol('lowerarm01.'+q))[u]; a1=((D0-S_)@(E-S_))/((E-S_)@(E-S_)); a2=1+((D0-E)@(Wr-E))/((Wr-E)@(Wr-E)); v=np.where(w2>.5,np.maximum(a2,.9),np.minimum(a1,1.1)); v=np.where(w>.35,v,np.minimum(v,-.10)); yan=(D0[:,0]>0)==(q=='L'); a=np.where(yan,v,a)
        v=np.zeros(n) if parca!='etek' else (D0[:,1].max()-D0[:,1])/np.ptp(D0[:,1])
        uvl=me.uv_layers.new(name='uv'); li=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',li); uvl.data.foreach_set('uv',np.c_[(a+2)/6,v][li].astype('f4').ravel()); return o,X,u
    def _giyim(s):
        t=s.t; R=s.R; Ht=F['helper-tights']; Yt=lambda f:R[f][:,1].mean(); kolu=sum(W[b] for q in'LR' for b in I.kol('upperarm01.'+q)); lw=sum(W[b] for q in'LR' for b in I.kol('lowerarm01.'+q)); y0,yb=s.y0,s.yb; ay=s.J[B['foot.L']['head']][1]; bo=t.get('bol',.0); kb=t.get('kolbol',0)
        s._kabuk('ust',[f for f in Ht if (Yt(f)>y0+.30 or kolu[f].mean()>.5) and Yt(f)<yb+.26 and s.elw[f].mean()<.3],lambda X:np.full(len(X),.055+bo)+.045*np.clip((np.abs(X[:,0])-2.9)/.8,0,1),2 if not bo else 5,bo,ad=f'ust{t.get("cins","e")}')
        s._kabuk('alt',[f for f in Ht if Yt(f)<y0+1.0 and kolu[f].mean()<.3],lambda X:np.where(X[:,1]<ay+1.2,.09,np.where(X[:,1]>y0+.1,.0,.06+t.get('pbol',.03))),3,0,ad=f'alt{t.get("cins","e")}')
        if t.get('etek') is not None:
            es=y0-1.0-t['etek']*(y0-1.0-ay-.5); sis=t.get('etekbol',1.)
            def ete(X): q_=np.clip((y0+1.2-X[:,1])/3.6,0,1.6); an=np.arctan2(X[:,2],X[:,0]); q=1+sis*(.10*q_+.045*q_*np.sin(an*9)+.02*q_*np.sin(an*17+1)); c=np.array([0,.12]); Y=X.copy(); Y[:,[0,2]]=c+(X[:,[0,2]]-c)*q[:,None]; return Y
            s._kabuk('etek',[f for f in F['helper-skirt'] if Yt(f)>es and Yt(f)<y0+.9],.12+bo,2,0,extra=ete,ad=f'etek{t["etek"]:.2f}{t.get("cins","e")}')
        P=R[np.unique(np.array(Ht))]; P=P[np.abs(P[:,0])<.9]; ys=np.arange(y0-1,yb+.6,.35); s.zcy=(ys,np.array([(lambda q:(q.max()+q.min())/2 if len(q) else 0)(P[np.abs(P[:,1]-y)<.35][:,2]) for y in ys]))
    # ================= aksesuar
    def donel(s,prof,renk,no,eg=0,c=(0,0,-.03),en=(1.,1.12),n=40,kem='head',kap=False):
        """prof: [(yaricap,y)] kafa birimi"""
        P=[];Q=[]; m=len(prof)
        for r_,y in prof:
            for i in range(n): a=2*pi*i/n; x,z=r_*en[0]*sin(a),r_*en[1]*cos(a); P.append([c[0]+x,c[1]+y+z*eg,c[2]+z])
        for j in range(m-1):
            for i in range(n): Q.append([j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i])
        return s.ek('donel',s.bas_(np.array(P)),Q,renk,no,kem)
    def bant(s,y0,y1,renk,no,off=.075,az=(-180,180),eg=0,n=60,uc=None):
        P=[];Q=[]; A=np.linspace(*az,n); kr=[(y0,off-.02),(y0,off),((y0+y1)/2,off+.012),(y1,off),(y1,off-.02)]
        for y,o in kr:
            for q in A: yy=y+eg*math.cos(math.radians(q))+(uc(q) if uc and y==y1 else 0); P.append(s.yuz_n(q,min(.97,yy),o)); P[-1][1]=yy
        for j in range(4):
            for i in range(n-1): Q.append([j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i])
        return s.ek('bant',s.bas_(np.array(P)),Q,renk,no)
    def ak_bant(s,renk='#c8313a',y=.70,w=.07,eg=.03,kuyruk=0):
        s.bant(y,y+w,renk,32,.155,eg=eg)
        if kuyruk: [s.ek('kuyruk',s.bas_(np.array([[q*.10+.02,y+.03,-.50],[q*.10+.09,y+.05,-.50],[.35+q*.25+.05,y-.10-q*.12,-.72],[.35+q*.25,y-.20-q*.12,-.72],[.75+q*.1,y-.10-q*.25,-.80],[.78+q*.1,y-.22-q*.25,-.80]])),[[0,1,2,3],[3,2,4,5]],renk,33+q,sol=.02) for q in(0,1)]
    def ak_tac(s,renk='#e2b13c',tas='#c8313a',y=.76):
        s.bant(y,y+.12,renk,32,.165,eg=.03,n=96,uc=lambda q:.13*abs(cos(math.radians(q)*4))**.7); [s._kure(s.yuz_n(a,y+.09+.03*cos(math.radians(a)),.18),.030,tas,34) for a in(-90,-45,0,45,90)]
    def ak_ince(s,renk='#e2b13c',y=.72,tas=None,w=.032):
        s.bant(y,y+w,renk,32,.095,eg=.02)
        if tas: s._kure(s.yuz_n(0,y+.03,.11),.030,tas,34)
    def ak_defne(s,renk='#c9a23a'):
        for sg in(1,-1):
            for i in range(9): az=sg*(14+i*14); q=s.yuz_n(az,.76-.004*i,.09); s._kure(q,.052,renk,32+i%2,ol=(.55,.95,.5))
    def ak_sapka(s,renk='#8a5a34',bant='#4a2c1a'):
        prof=[(.02,.33),(.20,.345),(.30,.31),(.345,.22),(.40,.02),(.43,0),(.62,-.03),(.82,-.015),(.86,.02),(.84,.0),(.62,-.055),(.40,-.03)]; s.donel(prof,renk,32,c=(0,.80,-.05),en=(1.05,1.05),eg=-.05); s.donel([(.405,.02),(.42,.03),(.405,.10),(.385,.11)],bant,34,c=(0,.80,-.05),en=(1.05,1.05),eg=-.05)
    def ak_kep(s,renk='#7a5a40'):
        s.donel([(.02,.30),(.18,.29),(.33,.22),(.42,.10),(.445,-.02),(.44,-.05)],renk,32,c=(0,.76,-.04),en=(1.02,1.12)); P=[];Q=[]
        for j,r_ in enumerate((.42,.56,.74)):
            for i in range(15): a=math.radians(-62+124*i/14); P.append([r_*sin(a)*1.0,.735-.10*(j/2)**1.5-.05*abs(sin(a))**2,-.04+r_*1.12*cos(a)])
        for j in range(2):
            for i in range(14): Q.append([j*15+i,j*15+i+1,(j+1)*15+i+1,(j+1)*15+i])
        s.ek('siper',s.bas_(np.array(P)),Q,koy_(renk,.85),33,sol=.004)
    def ak_bere(s,renk='#3b4a34',rozet='#e2b13c'):
        s.donel([(.02,.20),(.25,.20),(.44,.14),(.50,.05),(.44,-.01),(.42,-.05),(.41,-.06)],renk,32,c=(.05,.80,-.05),en=(1.02,1.05),eg=0); s._kure(s.yuz_n(-22,.77,.12),.045,rozet,34)
    def ak_bobi(s,renk='#1f2740'):
        s.donel([(.02,.66),(.10,.64),(.24,.56),(.36,.36),(.40,.14),(.415,.0),(.50,-.05),(.50,-.08),(.40,-.06)],renk,32,c=(0,.74,-.05),en=(1.05,1.1)); s._kure([0,1.42,-.05],.045,'#d8b050',34); s._kure(s.yuz_n(0,.98,.14),.085,'#d8c070',34,ol=(1,1.25,.5))
    def ak_bone(s,renk='#e8dcc8',kur='#b8384a'):
        s._kukla(renk,.10,52,y0=.18); s.bant(.62,.70,kur,34,.12)
    def ak_silindir(s,renk='#5a3a28',bant='#2c1a12'):
        s.donel([(.02,.36),(.34,.36),(.37,.34),(.385,.02),(.40,0),(.56,-.01),(.60,.02),(.56,-.03),(.40,-.03)],renk,32,c=(0,.80,-.05),en=(1.05,1.08)); s.donel([(.39,.02),(.402,.03),(.395,.10),(.38,.11)],bant,34,c=(0,.80,-.05),en=(1.05,1.08))
    def ak_asci(s,renk='#f4f2ec'): s.bant(.70,.86,renk,32,.135); s.donel([(.02,.30),(.25,.29),(.42,.20),(.46,.06),(.42,0)],renk,33,c=(0,.84,-.04),en=(1.02,1.1))
    def ak_havagoz(s,cam='#7fd4e0',renk='#6a4226',goz=False,cer='#c9963e'):
        y0=.405 if goz else .80; s.bant(y0-.02,y0+.05,renk,32,.085)
        for sg in(1,-1):
            q=np.array(s.yuz_n(sg*24,y0+.015,.10)); q[0]=sg*.178; n=np.array([sg*.25,.0 if goz else .35,1.]); n/=np.linalg.norm(n); a=np.cross([0,1,0],n); a/=np.linalg.norm(a); b=np.cross(n,a)
            for prof,rk,no in(([(.125,-.03),(.128,.05),(.118,.065),(.098,.065),(.095,.045)],cer,34),([(.097,.047),(.07,.055),(.0,.062)],cam,36)):
                P=[];Q=[]
                for r_,h in prof: P+=[q+n*h+(a*cos(2*pi*i/24)+b*sin(2*pi*i/24))*r_ for i in range(24)]
                for j in range(len(prof)-1): Q+=[[j*24+i,j*24+(i+1)%24,(j+1)*24+(i+1)%24,(j+1)*24+i] for i in range(24)]
                s.ek('cam',s.bas_(np.array(P)),Q,rk,no)
    def ak_pilot(s,renk='#7a4a2c'): s._kukla(renk,.07,52); s.ak_havagoz('#8fb8c8','#4a2c1a')
    def _kukla(s,renk,off,az0,no=32,y0=.10):
        P=[];Q=[]; Yy=np.linspace(y0,.985,24); n=48
        for y in Yy:
            lim=np.interp(y,[y0,.35,.62,.80,.90,1],[az0-6,az0,az0,az0*.72,0,0]); 
            for i in range(n+1): P.append(s.yuz_n(lim+(360-2*lim)*i/n,y,off+.02*(1-y)))
        for j in range(23): Q+=[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for i in range(n)]
        s.ek('kukla',s.bas_(np.array(P)),Q,renk,no,sol=.014)
    def ak_kukuleta(s,renk='#2f3440'): s._kukla(renk,.17,56,y0=.02); s.ak_boyunluk(renk)
    def ak_boyunluk(s,renk='#2f3440',r_=.40,kat=3,y=-.02):
        pr=[(r_*.80,.16+y)]+[(r_*(1.02+.10*i+.05*(-1)**j),.12+y-.10*i-.05*j) for i in range(kat) for j in(0,1)]+[(r_*.9,-.12-.10*kat+.08+y)]; o=s.donel(pr,renk,35,c=(0,-.05,-.06),en=(1.0,1.0),kem='neck01',n=48)
    def ak_ninja(s,renk='#23262e'): s.t['maske']=renk; s.ak_boyunluk(renk)
    def ak_kulaklik(s,renk='#30343c',r2='#8a94a0',boyunda=True):
        if boyunda:
            for sg in(1,-1): s._disk([sg*.36,-.12,.26],[sg*.45,.2,1],.15,.09,renk,r2)
            P=[];Q=[]; n=18
            for i in range(n+1): a=pi*i/n; c=np.array([.40*cos(a),-.04+.03*sin(a),.18-.62*sin(a)]); P+=[c+[0,.035,0],c+[.02*cos(a),0,-.02*sin(a)],c-[0,.035,0]]
            Q=[[3*i+j,3*i+j+1,3*i+j+4,3*i+j+3] for i in range(n) for j in range(2)]; s.ek('kbant',s.bas_(np.array(P)),Q,renk,37,'neck01',sol=.02)
        else:
            for sg in(1,-1): s._disk([sg*.43,.42,-.04],[sg,.0,.05],.16,.10,renk,r2,'head')
            P=[]; n=24
            for i in range(n+1): a=pi*i/n; r_=.50; c=np.array([r_*cos(a),.46+.66*sin(a),-.04]); P+=[c+[0,0,.05],c+[.02*cos(a),.02*sin(a),0],c-[0,0,.05]]
            s.ek('kbant',s.bas_(np.array(P)),[[3*i+j,3*i+j+1,3*i+j+4,3*i+j+3] for i in range(n) for j in range(2)],renk,37,sol=.03)
            s.ek('mik',s.bas_(np.array([[-.42,.33,.04],[-.42,.30,.04],[-.30,.10,.36],[-.30,.075,.36],[-.12,.085,.50],[-.12,.055,.50]])),[[0,1,3,2],[2,3,5,4]],'#22252b',38,sol=.02)
    def _disk(s,c,n,r_,h,rk,r2,kem='neck01'):
        n=np.array(n,float); n/=np.linalg.norm(n); a=np.cross([0,1,0],n); a/=np.linalg.norm(a); b=np.cross(n,a); c=np.array(c,float)
        for prof,rr,no in(([(.0,-h/2),(r_*.9,-h/2),(r_,-h*.2),(r_,h*.3),(r_*.86,h/2),(r_*.6,h/2)],rk,34),([(r_*.62,h/2-.005),(r_*.5,h/2+.02),(0,h/2+.025)],r2,36)):
            P=[]; 
            for q,w in prof: P+=[c+n*w+(a*cos(2*pi*i/24)+b*sin(2*pi*i/24))*q for i in range(24)]
            s.ek('disk',s.bas_(np.array(P)),[[j*24+i,j*24+(i+1)%24,(j+1)*24+(i+1)%24,(j+1)*24+i] for j in range(len(prof)-1) for i in range(24)],rr,no,kem)
    def ak_igne(s,renk='#d8a93a'): s.bant(.97,1.02,renk,32,.0); s.donel([(.13,0),(.14,.02),(.14,.06),(.12,.08)],renk,33,c=(0,.99,-.10)); s.ek('igne',s.bas_(np.array([[-.34,1.07,-.10],[.34,1.05,-.10],[.34,1.03,-.10],[-.34,1.045,-.10]])),[[0,1,2,3]],renk,34,sub=0,sol=.05); s._kure([-.34,1.06,-.10],.03,renk,34)
    def ak_tuy(s,renk='#e8e0d0',uc='#8a3a2a',x=-1):
        for i in range(2):
            q=np.array(s.yuz_n(x*78,.62-.05*i,.09)); d=np.array([x*.35,-.9,.1]); a=np.array([.9,.35*x,0]); P=[q,q+d*.14+a*.04,q+d*.36+a*.045,q+d*.46,q+d*.36-a*.045,q+d*.14-a*.04]; s.ek('tuy',s.bas_(np.array(P)+i*np.array([.05*x,0,.03])),[[0,1,2,3],[0,3,4,5]],renk if i==0 else uc,33+i,sub=0,sol=.008)
    def ak_fiyonk(s,renk='#c8313a'):
        for sg in(1,-1):
            for q in(1,-1): s._kure([sg*.43+q*.055,.89,-.12],.05,renk,33,ol=(1.1,.9,.6))
    def ak_toka(s,renk='#e2b13c'): [s._kure(s.yuz_n(sg*64,.70,.09),.035,renk,33,ol=(.5,1.5,.6)) for sg in(1,-1)]
    def ak_kupe(s,renk='#e2b13c',r_=.028,y=.27): [s._kure([sg*(float(s.w_(.385))+.022),y-.02*i,-.03],r_*(1-.2*i),renk,33) for sg in(1,-1) for i in(0,2)]
    def ak_kemik(s): pass
    def ak_kask(s,renk='#a9b2bb'):  # yüzü açık miğfer (Bizans, Roma sonrası; 28 Ara 2026)
        s._kukla(renk,.12,0,y0=.60); s.bant(.60,.67,koy_(renk,.8),34,.16)
    def ak_migfer(s,renk='#a9b2bb'):
        s._kukla(renk,.12,0,y0=.02); P=[];Q=[]; n=24; Yy=np.linspace(.02,.62,14)
        for y in Yy:
            for i in range(n+1): P.append(s.yuz_n(-70+140*i/n,y,.17+.05*math.cos(math.radians(-70+140*i/n))**4))
        for j in range(13): Q+=[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for i in range(n) if not(j in(9,) and 3<i<20 and abs(i-11.5)>1.2)]
        s.ek('siperlik',s.bas_(np.array(P)),Q,np.clip(hx(renk)*1.08,0,1),36,sol=.012); s.bant(.62,.68,koy_(renk,.8),34,.16)
    def ak_kurk(s,renk='#a08a70',r2=None,kat=3,l=.75,rx=1.5,t0=.35):
        r=s.r; L=[]; GV=s.R[np.unique(np.array(F['helper-tights']))]; GV=GV[GV[:,1]>s.yb-2.6]
        for j in range(kat):
            n=34+5*j
            for i in range(n):
                a=2*pi*(i+.5*(j%2))/n; f=j/max(1,kat-1); X=(rx*(.50+.50*f))*sin(a)*s.Sx/1.28; Z=(.42+.50*f)*cos(a)+.10; q_=GV[np.argsort((GV[:,0]-X)**2+(GV[:,2]-Z)**2-.10*(GV[:,1]-s.yb))[:4]]; y=min(q_[:,1].max(),s.yb+.15)+(.40 if 'pelerin' in str(s.t.get('aksesuar')) else .16); d=np.array([sin(a)*.75,-1.15,cos(a)*.75]); L.append((np.array([X,y,Z]),d,l*r.uniform(.6,1.15),.125*r.uniform(.8,1.2)))
        for kk,(rn,no) in enumerate(((renk,40),(r2 or koy_(renk,.82),41))):
            PP=[];QQ=[];of=0
            for i,(q,d,ll,k) in enumerate(L):
                if (i%3==0)!=(kk==1): continue
                d=d/np.linalg.norm(d); a=np.cross(d,[0,0,1.]); a/=np.linalg.norm(a); b=np.cross(a,d)
                for h in range(7):
                    u=h/6; c=q+d*ll*u+np.array([0,-.25*u*u*ll,0]); w=k*min(1,.7+u)*(1-u**1.5)+.004
                    for m in range(7): an=2*pi*m/7; PP.append(c+a*cos(an)*w+b*sin(an)*w*.5)
                for h in range(6):
                    for m in range(7): QQ.append([of+h*7+m,of+h*7+(m+1)%7,of+(h+1)*7+(m+1)%7,of+(h+1)*7+m])
                of+=49
            s.ek('kurk',np.array(PP),QQ,rn,no,'spine01')
    def ak_pelerin(s,renk='#8c2f2a',boy=.8,on=88,kenar=None,yaka=True,t0=.0):
        P=[];Q=[]; nv,nu=26,64; ay=s.J[B['foot.L']['head']][1]; alt=s.yb-(s.yb-ay)*boy
        for j in range(nv):
            v=j/(nv-1); y=s.yb+.10-t0 if j==0 else (s.yb+.10-t0)+(alt-s.yb)*v**1.15; dt=s.yb-y; rx=np.interp(dt,[-.1,.25,.7,1.3,2.5,6,14],[.62,1.05,1.72,2.12,2.42,2.7,3.1])*s.Sx/1.28; rz=np.interp(dt,[-.1,.25,.7,1.3,2.5,6,14],[.60,.80,.98,1.12,1.22,1.45,1.8]); lim=np.interp(dt,[0,.8,2,5,14],[28,46,on*.85,on,on+4])
            for i in range(nu+1): a=math.radians(lim+(360-2*lim)*i/nu); f=1+.05*min(1,dt/2.5)*sin(a*11+.6*v); P.append([rx*f*sin(a),y+(.12*abs(sin(a)) if j==0 else 0),.02+rz*f*cos(a)])
        for j in range(nv-1): Q+=[[j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i] for i in range(nu)]
        P=np.array(P); wm=np.zeros((len(P),len(s.bn))); u=np.clip((P[:,1]-s.y0)/(s.yb-s.y0),0,1); wm[:,s.bn.index('spine01')]=u; wm[:,s.bn.index('root')]=1-u; s.ek('pelerin',P,Q,renk,42,wm=wm,sol=.012)
        if kenar: k=(nv-2)*(nu+1); s.ek('pkenar',P[k:]*[1.012,1,1.012],[[i,i+1,nu+1+i+1,nu+1+i] for i in range(nu)],kenar,43,wm=wm[k:],sol=.014)
        if yaka: s.ek('pyaka',P[:4*(nu+1)]*[1.02,1,1.03]+[0,.03,.0],Q[:3*nu],kenar if kenar is not None else koy_(renk,.85),43,wm=wm[:4*(nu+1)],sol=.02)
    def ak_omuzluk(s,renk='#a9b2bb',kenar='#d8a93a',kat=3,r_=.62):
        for q,sg in(('L',1),('R',-1)):
            S_=s.J[B['upperarm01.'+q]['head']]; E=s.J[B['lowerarm01.'+q]['head']]; d=(E-S_)/np.linalg.norm(E-S_); a=np.array([0,0,1.]); b=np.array([sg,.25,0.]); b-=d*(b@d); b/=np.linalg.norm(b)
            for k in range(kat):
                P=[];Q=[]; c=S_+d*(-.10+.36*k)-b*.10; R_=r_*(1.16-.07*k)
                for j,(h,w) in enumerate(((-.62,.30),(-.48,.66),(-.20,.93),(.16,1.04),(.40,1.10)) if k==0 else ((-.30,.90),(-.12,.95),(.08,1.),(.30,1.06),(.38,1.08))):
                    for i in range(21): an=pi*(-.62+1.24*i/20); P.append(c+d*h*r_*1.1+(b*cos(an)+a*sin(an))*w*R_)
                for j in range(4): Q+=[[j*21+i,j*21+i+1,(j+1)*21+i+1,(j+1)*21+i] for i in range(20)]
                s.ek('omuz',np.array(P),Q,renk,44+k,'upperarm01.'+q,sol=.02)
                if kenar and k==0: s.ek('omuzk',np.array(P[63:]),[[i,i+1,21+i+1,21+i] for i in range(20)],kenar,48,'upperarm01.'+q,sol=.035)
    def ak_canta(s,renk='#8a5a38'):
        P=[];Q=[]; nn=2.6; n=28; Yy=np.linspace(-1,1,14)
        for y in Yy:
            f=(1-abs(y)**5)**.3 if abs(y)<1 else .35
            for i in range(n): a=2*pi*i/n; sp=lambda v:math.copysign(abs(v)**.55,v); P.append([1.25*f*sp(cos(a)),s.yb-2.3+1.9*y,-1.35+.62*f*sp(sin(a))])
        for j in range(13): Q+=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for i in range(n)]
        s.ek('canta',P,Q,renk,46,'spine01')
    # ================= yuz boyama (piksel)
    def yuz_boya(s,G_,al):
        t=s.t; x,y,z=G_.T; ten=np.float32(cizgi.srgb(s.rk['ten'])); c=np.tile(ten,(len(x),1)); L=np.zeros(len(x),np.float32); az=np.degrees(np.arctan2(np.abs(x),z+.02)); on=z>-.10; g=np.full(len(x),1.,np.float32)
        ho=t['yuz'].get('homo',0)
        if ho:
            k=((np.abs(x)/.31)**2.4+(np.abs(y-.36)/.30)**2.4+.05*np.sin(az*.9+y*60))>1; c[k]=hx(t.get('sac','#3a2820'))*1.1; 
        sk=t.get('sakal') or {}
        if sk:
            tp=sk.get('tip','kirli'); rn=np.float32(hx(sk.get('renk',t.get('sac','#4a2f22')))); jag=.006*np.sin(x*150)+.005*np.sin(x*260+y*90)
            U=dict(kirli=[.135,.135,.18,.22,.27,.35,.46],tam=[.128,.128,.175,.215,.27,.35,.48],uzun=[.128,.128,.175,.215,.27,.35,.48],cene=[.088,.092,.112,.150,.225,.33,.46],keci=[.105,.10,.03,-1,-1,-1,-1],yok=[-1]*7)[tp]; m=(y<np.interp(az,[0,12,22,34,50,66,80],U)+jag)&(az<86)&on; b=sk.get('biyik',tp in('kirli','tam','uzun')); 
            if b: m|=(np.abs(x)<.105)&(y<.222-.35*np.abs(x)+jag*.6)&(y>.172-.45*np.abs(x))&(np.abs(x)>.006)&on
            m&=~(((x/.078)**2+((y-.148)/.026)**2)<1)
            if tp=='kirli': k=sk.get('k',.30); c[m]=c[m]*(1-k)+rn*k; n=(np.sin(x*410+y*130)*np.sin(y*430-x*90)>.80)&m; c[n]=c[n]*.55+rn*.45
            else: c[m]=rn*1.05; q=np.mod(x*22+.8*np.sin(y*30),1)-.5; L=np.maximum(L,.55*((np.abs(q)<.06)&m&(np.sin(y*70+np.floor(x*22)*2.3)>0)))
        for b in t.get('boya',()):  # yuz boyasi seritleri: (x0,y0,x1,y1,w,renk)
            x0,y0,x1,y1,w,rk=b; d=np.array([x1-x0,y1-y0]); l=np.hypot(*d); d/=l; u=(x-x0)*d[0]+(y-y0)*d[1]; v=-(x-x0)*d[1]+(y-y0)*d[0]; m=(u>0)&(u<l)&(np.abs(v)<w*(1-.4*u/l))&on; c[m]=c[m]*.2+np.float32(hx(rk))*.8
        mk=t.get('maske')
        if mk is not None: m=(y<.315-.10*np.abs(x)+.05*np.exp(-(x/.06)**2))&(az<100); c[m]=hx(mk); g[m]=36; L=np.maximum(L,.9*(np.abs(np.mod((y-.6*np.abs(x))*9,1)-.5)<.04)*m)
        if t.get('golge'): c[:]=hx(t['golge'])
        return c,g,L
    def ciz_yuz(s,im,Z,yuz,bak,cam,W_,H,ku):
        t=s.t; Y=t['yuz']; k=t.get('cins','e')=='k'; coc=t.get('yas',0)<0; yas=max(0,t.get('yas',0)); ho=Y.get('homo',0)
        dun,Hm=s.son; Rc=np.array(cam.matrix_world.to_3x3()); oc=np.array(cam.matrix_world.translation); fpx=cam.data.lens/36*max(W_,H); y=dict(kir=0,acik=0,kis=0,gul=0,ac=0,o=0,kkalk=0,kic=0,kin=0,kisol=0,genis=0,uz=0); y.update({a:b for a,b in yuz.items() if a in y}); sr=cizgi.srgb
        def pr(P,kal=.004): P=np.asarray(P,float); X=s.uz(np.c_[P,s.yz_(P[:,0],P[:,1])+kal])*s.HH+s.C0; X=dun(X@Hm[:3,:3].T+Hm[:3,3]); q=(X-oc)@Rc; return np.c_[W_/2+fpx*q[:,0]/-q[:,2],H/2-fpx*q[:,1]/-q[:,2]],-q[:,2]
        elyuz=any((v if isinstance(v,str) else v[0]) in('alin','cene','agiz','yanak') for q,v in (t.get('poz') or {}).items() if q in 'RL')
        def boya(P,renk,a=1.,tol=.055,mask=None,yumus=0,kal=.004):
            p,d=pr(P,kal); m=np.zeros((H,W_),np.uint8); cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4); x0,y0=np.maximum(np.floor(p.min(0)).astype(int)-3-3*int(yumus),0); x1,y1=np.minimum(np.ceil(p.max(0)).astype(int)+4+3*int(yumus),[W_,H])
            if x1<=x0 or y1<=y0: return None
            sl=(slice(y0,y1),slice(x0,x1)); mm=m[sl].astype(np.float32)/255
            if yumus: mm=cv2.GaussianBlur(mm,(0,0),yumus)
            mm=mm*(Z[sl]>d.mean()-(min(tol,.022) if elyuz else tol))
            if mask is not None: mm=mm*mask[sl]
            im[sl]=im[sl]*(1-a*mm[...,None])+np.float32(renk)*(a*mm[...,None]); f=np.zeros((H,W_),np.float32); f[sl]=mm; return f
        def cz(P,k0,renk=(.10,.05,.07),a=1.,**kw): P=np.asarray(P,float); q=np.gradient(P,axis=0); n=np.c_[-q[:,1],q[:,0]]; n/=np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None]; k0=np.asarray(k0,float)*np.ones(len(P)); k0=k0[:,None]; return boya(np.r_[P+n*k0,(P-n*k0)[::-1]],renk,a,**kw)
        def egri(P,n=14): P=np.array(P,float); u=np.linspace(0,1,len(P)); v=np.linspace(0,1,n); return np.c_[Pc(u,P[:,0])(v),Pc(u,P[:,1])(v)]
        ten=sr(s.rk['ten']); hat=np.clip(ten*np.array([.52,.36,.34]),0,1); koyu=np.array([.10,.05,.07]); sac=hx(t.get('sac','#4a2f22')); kasr=hx(t['kasrenk']) if 'kasrenk' in t else np.clip(sac*.72,0,.8) if sac.max()>.22 else np.array([.11,.08,.09]); gz=hx(t.get('goz','#6b4526')); ink=lambda P,w=.0024,a=1.: cz(P,w*np.interp(np.linspace(0,1,len(P)),[0,.35,1],[.35,1,.15]),hat,a)
        if t.get('golge'):
            for sg in(1,-1): boya(egri([(sg*.09,.40),(sg*.17,.445),(sg*.27,.44)],10).tolist()+egri([(sg*.27,.44),(sg*.18,.39),(sg*.09,.40)],10).tolist(),(1,1,1))
            u=np.linspace(-1,1,21); boya(np.r_[np.c_[u*.15,.165+.055*u*u],np.c_[u*.15,.125+.095*u*u][::-1]],(1,1,1)); [cz([(q,.118+.095*(q/.15)**2),(q,.172+.055*(q/.15)**2)],.0025,hx(t['golge'])) for q in np.linspace(-.12,.12,9)]; return
        gw=Y.get('gw',.094 if k else .100 if coc else .078); gh=Y.get('gh',.062 if k else .082 if coc else .044); gx=Y.get('gx',.170 if not ho else .150); gy=Y.get('gy',.405); eg=Y.get('egim',.10 if k else .04)
        if (k or coc) and not ho:
            for sg in(1,-1): v=np.linspace(0,2*pi,24); boya(np.c_[sg*.205+.070*np.cos(v),.270+.032*np.sin(v)],(.95,.45,.42),t.get('allik',.26),yumus=5*ku)
        # yas cizgileri
        if yas>.3 or ho:
            q=max(yas,.5*ho)
            for sg in(1,-1):
                ink(egri([(sg*.062,.245),(sg*.105,.20),(sg*.118,.140)]),.0028*q+.0008); ink(egri([(sg*(gx-gw*.7),gy-gh-.030),(sg*gx,gy-gh-.050),(sg*(gx+gw*.7),gy-gh-.030)]),.0024*q+.0005,.9)
                if yas>.6: [ink([(sg*(gx+gw+.02),gy+.005+.012*i),(sg*(gx+gw+.065),gy+.030*i)],.0018) for i in(-1,0,1)]; ink(egri([(sg*.255,.30),(sg*.225,.24),(sg*.195,.17)]),.0022)
            for i,yy_ in enumerate((.60,.645,.69) if q>.55 else (.63,)): ink(egri([(-.17+.03*i,yy_-.012),(-.05,yy_+.004),(.06,yy_-.002),(.17-.03*i,yy_-.012)]),.0020*q+.0004,.85)
        elif not k and not coc: # elmacik
            for sg in(1,): ink(egri([(sg*.265,.285),(sg*.235,.235),(sg*.205,.185)]),.0018,.7)
        kz=Y.get('kizgin',0)+y['kin']
        for sg in(1,-1):
            kr=min(1,y['kir']); ac=(1-kr)*(1+.35*y['acik']-.32*y['kis']); ust=gh*max(0,ac); alt=gh*(.80 if not ho else .7)*max(0,1-kr)*(1-.25*y['gul'])*(1+.25*y['acik']); cy=gy-.026*kr; u=np.linspace(-1,1,25); x=sg*gx+u*gw; e=sg*u; egm=eg*gw*e
            Uy=cy+egm+ust*np.clip(1-np.abs((u+.14*sg)/1.14)**2.5,0,1)-kz*.020*np.clip(.5-e*.5,0,1)*(gh/.05)**.5*(1-kr); Dy=cy+egm*.6-alt*np.clip(1-np.abs(u)**2.5,0,1); Uy=np.maximum(Uy,Dy)
            kap=kr>.72
            if not kap:
                by=boya(np.r_[np.c_[x,Uy],np.c_[x,Dy][::-1]],(.985,.975,.965) if not ho else (.93,.88,.80))
                if by is not None:
                    bx,byy=bak; ry=Y.get('iris',max(gh*.98,.052)); rx=min(gw*.60,ry*.88); ry*=1-.18*y['acik']; rx*=1-.18*y['acik']; ix=sg*gx-sg*.006+bx*.0021; iy=gy+.004+byy*.0016; v=np.linspace(0,2*pi,40); O=lambda a,b,dx=0,dy=0:np.c_[ix+dx+a*np.cos(v),iy+dy+b*np.sin(v)]
                    boya(O(rx,ry),np.clip(gz*.38,0,1),mask=by); boya(O(rx*.86,ry*.88),np.clip(gz*.95,0,1),mask=by); boya(O(rx*.72,ry*.52,0,-ry*.34),np.clip(gz*1.28+.05,0,1),mask=by,yumus=1.2*ku); boya(O(rx*.42,ry*.44),(.05,.03,.05),mask=by); boya(np.r_[np.c_[x,Uy],np.c_[x,Uy-gh*.40][::-1]],(.22,.12,.25),.42,mask=by); boya(O(rx*.29,ry*.25,-rx*.34,ry*.36),(1,1,1),mask=by); 
                    if k or coc: boya(O(rx*.15,ry*.12,rx*.40,-ry*.46),(1,1,1),.95,mask=by)
            else: Uy=cy+egm*.5-(.018 if y['gul']<.6 else -.026)*np.clip(1-np.abs(u)**2,0,1)
            w=(e+1)/2; kk=1.15 if k else 1. if coc else .72; k0=(.0048+.0088*w**1.2)*kk*(1 if not kap else .75); k0[e>.93]*=.7; o_=np.argsort(e); P=np.c_[x,Uy+.003][o_]; P=np.r_[P,[[sg*(gx+gw*(1.16 if k else 1.06)),P[-1,1]+(.014 if k else .003)]]]; K=np.r_[k0[o_],[.0008]]; K[0]=.0015; cz(P,K,koyu)
            if t.get('surme'): cz(egri([(sg*(gx+gw*.75),gy+egm[o_][-4]),(sg*(gx+gw*1.35),gy+.022),(sg*(gx+gw*1.8),gy+.034)],8),[.008,.009,.008,.007,.006,.005,.003,.001],koyu); P=np.c_[x,Dy][o_]; cz(P,.005,koyu)
            if not kap:
                m=(e>-.35)&(e<.98); P=np.c_[x,Dy][m]; o_=np.argsort(e[m]); cz(P[o_],np.interp(np.linspace(0,1,m.sum()),[0,.7,1],[.0006,.0030,.0012]),koyu,.9)
                m=(e>-.75)&(e<.8); P=np.c_[x,Uy+gh*.34+.006+.006*y['acik']][m]; cz(P,.0014 if k or coc else .0019,hat,.85)
            if t.get('morluk') or y.get('uykulu'): ink(egri([(sg*(gx-gw*.8),gy-gh-.02),(sg*gx,gy-gh-.045),(sg*(gx+gw*.8),gy-gh-.02)]),.003)
            kq=np.linspace(0,1,14); kas=Y.get('kas',.0085 if k else .0105 if coc else .0165); by_=gy+gh+(.052 if k or coc else .036)+.040*y['kkalk']+(.045*y['kisol'] if sg==1 else -.012*y['kisol'])-(.012 if ho else 0); bx_=sg*(.058+(.205 if not k else .20)*kq)
            P=np.c_[bx_,by_+(.022 if k or coc else .014)*np.sin(pi*kq**.8)+.004*kq+kz*(.034*kq-.030*(1-kq)**1.0)+y['kic']*.030*(1-kq)]; cz(P,kas*np.interp(kq,[0,.12,.55,1],[.60,1,.88,.10]),kasr,1,tol=.16)
            if kz>.5: ink(egri([(sg*.022,gy+.035),(sg*.030,gy+.07),(sg*.020,gy+.105)]),.0026)
        # burun
        if ho:
            for sg in(1,-1): cz(egri([(sg*.012,.225),(sg*.042,.212),(sg*.066,.232),(sg*.058,.262)]),[.002]+[.0045]*12+[.001],hat); boya(np.c_[sg*.030+.017*np.cos(np.linspace(0,6.28,16)),.226+.010*np.sin(np.linspace(0,6.28,16))],(.14,.07,.06))
            cz(egri([(-.05,.33),(-.02,.345),(.02,.345),(.05,.33)]),.0022,hat)
        elif k or coc: cz(np.c_[np.linspace(.006,-.022,6),.238+np.array([0,-.006,-.009,-.009,-.005,.002])],[.0008,.0024,.0030,.0028,.002,.0006],hat)
        else:
            bw=Y.get('burunw',.034)/.034; cz(egri([(-.006*bw,.40),(-.024*bw,.335),(-.040*bw,.275),(-.050*bw,.245),(-.030*bw,.232)]),np.interp(np.linspace(0,1,14),[0,.5,.8,1],[.0004,.0020,.0032,.0012]),hat); cz(egri([(-.030*bw,.232),(-.010,.224),(.012,.224),(.034*bw,.234)]),np.interp(np.linspace(0,1,14),[0,.5,1],[.001,.0036,.001]),hat); cz(egri([(.034*bw,.232),(.052*bw,.244),(.046*bw,.268)]),.0022,hat)
        # agiz
        sk=t.get('sakal') or {}; my=.150-(.018 if ho else 0); ac=max(0,y['ac']); o=max(0,y['o']); gu=y['gul']; mw=(.058 if k or coc else .072+.03*ho)+.026*max(0,min(1.2,gu))+.012*y['genis']-.030*o-.006*ac; u=np.linspace(-1,1,21); kur=.034*max(-1,min(1.2,gu))+.002-.03*y['uz']; ruj=t.get('ruj')
        if ac<.10:
            f=lambda q:my+kur*(np.abs(q)**2-.45)
            if k and ruj: boya(np.r_[np.c_[u*mw*.92,f(u)+.017*(1-u*u)-.007*np.exp(-(u/.16)**2)],np.c_[u*mw*.92,f(u)-.024*(1-u*u)][::-1]],hx(ruj),.85)
            if gu>.75 and t.get('disli',1) and y['ac']>-.5 and yuz.get('dis'):
                q=boya(np.r_[np.c_[u*mw,f(u)+.010*(1-u**4)],np.c_[u*mw,f(u)-.026*(1-u*u)**.8][::-1]],(1,.99,.97)); cz(np.c_[u*mw,f(u)-.026*(1-u*u)**.8],.0022,(.34,.10,.12))
            cz(np.c_[u*mw,f(u)+(.010*(1-u**4) if yuz.get('dis') else 0)],.0034*np.interp(np.abs(u),[0,.6,.9,1],[.75,.9,1.2,.3]),(.30,.10,.11)); cz(np.c_[u[6:15]*.034,np.full(9,my-.036-.004*(k==0))],.0016,hat,.8)
        else:
            h_=.018+.075*ac; U=my+.010+kur*(np.abs(u)**2-.35)+.006*(1-u*u); D_=np.minimum(my+.008+kur*.55-h_*(1-np.abs(u)**(2.4 if o<.3 else 2))**.85,U); i_=boya(np.r_[np.c_[u*mw,U],np.c_[u*mw,D_][::-1]],(.36,.07,.10))
            if i_ is not None:
                v=np.linspace(0,2*pi,24); boya(np.c_[.70*mw*np.cos(v),my+.004-h_*.92+h_*.42*np.sin(v)],(.86,.40,.40),mask=i_)
                if ac>.18: boya(np.r_[np.c_[u*mw,U+.01],np.c_[u*mw*.96,U-.014-.008*ac][::-1]],(1,.99,.96),mask=i_)
                if ac>.6 and kz>.4: boya(np.r_[np.c_[u*mw*.8,D_+.016],np.c_[u*mw*.8,D_-.01][::-1]],(1,.99,.96),mask=i_)
            cz(np.c_[u*mw,U],.0026*np.interp(np.abs(u),[0,.7,1],[.8,1,.5]),(.26,.07,.10)); cz(np.c_[u*mw,D_],.0024*np.interp(np.abs(u),[0,.8,1],[1,.8,.3]),(.26,.07,.10))
        if t.get('maske') is not None: # maske agzi orter
            v=np.linspace(-1,1,17); boya(np.r_[np.c_[v*.16,np.full(17,.215)],np.c_[v*.16,np.full(17,.07)][::-1]],hx(t['maske']),1); cz(egri([(-.17,.20),(0,.235),(.17,.20)]),.0025,koyu,.8)
        pb=sk.get('pos')
        if pb: # posbiyik
            rn=np.clip(hx(sk.get('renk',t.get('sac')))*.95,0,1)
            for sg in(1,-1): q=np.linspace(0,1,14); cz(np.c_[sg*(.003+(.085+.035*pb)*q),.200-.030*q**1.4*(1 if pb<1.5 else .4)+(.045*q**3 if pb>=1.5 else -.03*pb*q**3)],.0165*np.interp(q,[0,.3,.7,1],[.62,1,.62,.05])*(.8+.3*pb),rn); ink(np.c_[sg*(.02+.075*q),.200-.026*q**1.4],.0012,.5)
        for q in t.get('yara',()): P=np.array(q,float); cz(egri(P,8),[.001,.004,.005,.005,.005,.004,.003,.001],np.clip(ten*[.86,.55,.52],0,1)); [cz([(a[0]-.012,a[1]+.006),(a[0]+.012,a[1]-.006)],.0015,hat) for a in egri(P,5)[1:4]]
        if t.get('cil'): [boya(np.c_[sg*(.15+.05*a)+.0045*np.cos(np.linspace(0,6.28,10)),.27+.02*b+.0045*np.sin(np.linspace(0,6.28,10))],np.clip(ten*[.78,.60,.5],0,1),.8) for sg in(1,-1) for a,b in((0,0),(1,.6),(1.6,-.3),(.6,-.9))]
        if y.get('ter') or t.get('ter'): [boya(np.r_[[(a,b+.035)],np.c_[a+.011*np.cos(np.linspace(-3.4,.3,12)),b+.011*np.sin(np.linspace(-3.4,.3,12))]],(.72,.88,.98)) for a,b in((-.26,.55),(.25,.62),(-.20,.70))]
        gl=t.get('gozluk')
        if gl:
            kare=gl.get('kare',0); rx,ry=gl.get('b',(.118,.105) if not kare else (.122,.082)); rk=hx(gl.get('renk','#1c1a1e')); w=gl.get('w',.0060); v=np.linspace(0,2*pi,41); f=lambda q,n:np.sign(q)*np.abs(q)**n; n=.45 if kare else 1.
            for sg in(1,-1):
                E=np.c_[sg*gx+rx*f(np.cos(v),n),gy-.005+ry*f(np.sin(v),n)]; ii_=boya(E,(.86,.94,1) if not gl.get('cam') else hx(gl['cam']),.16 if not gl.get('cam') else .9,kal=.02,tol=.12)
                if ii_ is not None: boya([(sg*gx-rx*.75,gy+ry),(sg*gx-rx*.35,gy+ry),(sg*gx-rx*.9,gy-ry*.4),(sg*gx-rx*1.2,gy-ry*.2)],(1,1,1),.30,mask=ii_)
                if not(gl.get('tek') and sg==-1): cz(E,w,rk,kal=.02,tol=.12); cz([(sg*(gx+rx),gy+.02),(sg*.335,gy+.03),(sg*.375,gy+.028)],w*.9,rk,kal=.02,tol=.10)
            if not gl.get('tek'): cz(egri([(-(gx-rx),gy+.010),(0,gy+.028),(gx-rx,gy+.010)]),w,rk,kal=.02,tol=.12)
def sac_maymun(s):
    r=s.r; s._dip((.22,.26,.28,.28),(.05,.055,.06,.065),(.20,.34,.48,.60)); s._sakak(.8)
    for y,azs,Lr in((.70,range(-176,181,16),.26),(.78,range(-176,181,20),.30),(.88,range(-160,181,28),.30),(.95,range(-150,181,45),.28)):
        for az in azs: a=math.radians(az); s.T(s.yuz_n(az,y),[sin(a)*.8,.25 if abs(az)<60 else -.1,-.9+.2*cos(a)],Lr*r.uniform(.8,1.25),.055,cek=.5,uc=.30,kalk=.02)
    for sg in(1,-1):
        for y,az in((.50,62),(.42,60),(.34,58),(.26,56),(.18,52),(.11,44),(.06,30),(.05,12)): s.T(s.yuz_n(sg*az,y),[sg*.5,-1,.0 if y>.15 else .25],.17,.050,cek=.5,kalk=.01,gom=.01)
Tip.sac_maymun=sac_maymun

def ak_hale(s,renk='#ffe27a'):
    P=[];Q=[]; n=40
    for i in range(n):
        a=2*pi*i/n
        for m in range(8): b=2*pi*m/8; r_=.36+.028*cos(b); P.append([r_*sin(a),1.24+.028*sin(b)+.10*cos(a)*-.3,-.05+r_*cos(a)])
    for i in range(n): Q+=[[i*8+m,i*8+(m+1)%8,((i+1)%n)*8+(m+1)%8,((i+1)%n)*8+m] for m in range(8)]
    s.ek('hale',s.bas_(np.array(P)),Q,renk,38)
Tip.ak_hale=ak_hale
