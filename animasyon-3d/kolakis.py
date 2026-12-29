"""KOL AKISI: eller omuz etrafinda yay cizer, dirsek sarkar, bilek on kolun devamidir. Butun videolarda kollar buradan gecer.
kullanim:  P = akis(k,P,'R',t,[(0,'bel'),(.3,'bel'),(.68,'kask'),(.95,'kask'),(1.3,'bel')])
poz: ad (asagidaki POZ), sozluk ya da t alan fonksiyon. x disa, y yukari, z one; olculer omuzdan, kol boyu = 1.
mutlak yer icin mut(k,q,(x,t,z),...) : x disa, t boyundan asagi, z one (elle ile ayni)."""
import math,numpy as np
from toon import B
n_=lambda v:np.array(v,float)/max(1e-6,np.linalg.norm(v))
yum_=lambda u:(lambda u:u*u*u*(u*(6*u-15)+10))(min(1,max(0,u)))     # yumusak kalkis, yumusak varis
def olcu(k,q):
    j=lambda n:k.J[B[n+'.'+q]['head']]; s=j('upperarm01').copy(); sg=1 if q=='L' else -1; s[0]*=sg; a=np.linalg.norm(j('lowerarm01')-j('upperarm01')); b=np.linalg.norm(j('wrist')-j('lowerarm01')); return s,a,b,sg
def mut(k,q,yer,**z):
    s,a,b,_=olcu(k,q); return dict(v=(np.array([yer[0],k.yb-yer[1],yer[2]])-s)/(a+b),**z)
def poz_(k,q,p,t):
    if callable(p): p=p(t)
    if isinstance(p,dict): return p
    s,a,b,_=olcu(k,q); sx=k.Sx/1.28
    if p=='bel': return mut(k,q,(k.Sx+.42,4.15,-.62),d=(1,-.05,-.75),el=(-.12,-.38,1),us=(-.25,1,.35),y=.22)          # el kalcanin yaninda, parmak one, sirti disari
    if p=='belyum': return mut(k,q,(k.Sx+.50,4.05,-.10),d=(1,-.05,-.6),el=(-.75,-.35,.45),us=(-.1,.75,.65),y=.86)     # yumruk belde
    if p=='kask': return mut(k,q,(2.35*sx,-2.05,-.15),d=(1,-.5,.15),el=(-.25,1,.15),us=(-.7,-.1,.7),y=.08,via=(1,-.1,-.9))
    if p=='kaskon': return mut(k,q,(2.75*sx,-1.75,1.25),d=(1,-.6,.1),el=(-.25,1,.15),us=(-.7,-.1,.7),y=.08)
    if p=='sarkik': return dict(v=(.15,-.93,.12),el=(-.05,-1,.18),us=(.75,.1,1),y=[.35,.26,.32,.38,.42],via=(.02,-.35,1,1.1),via2=(.02,-.35,1,1.1))
    if p=='zarif': return dict(v=(.62,-.42,.34),el=(.75,.35,.45),us=(-.2,.55,.8),y=.04)
    if p=='kanat': return dict(v=(.86,.02,.16),y=.05)
    if p=='selam': return dict(v=(.52,.46,.22),d=(.8,-1,.1),el=(.15,1,.12),us=(-1,.1,.1),y=.03)
    if p=='one': return dict(v=(.15,-.12,.86),y=.12)
    if p=='saskin': return dict(v=(.40,.10,.50),d=(.7,-1,0),el=(.35,1,.2),us=(-.8,.1,.5),y=.03)
    if p=='anlat': return dict(v=(.24,-.40,.60),el=(.25,.30,1),us=(1,.25,-.1),y=[.10,.10,.16,.24,.32])       # avuc yukari, "bak soyle"
    if p=='ikna': return dict(v=(.10,-.30,.62),el=(-.15,.45,1),us=(-.2,1,-.1),y=.14)
    if p=='dur': return dict(v=(.30,-.04,.60),d=(.6,-1,0),el=(.05,1,.12),us=(-1,.05,.1),y=.02)
    if p=='isaret': return dict(v=(.18,-.06,.70),el=(-.05,.35,1),us=(-.4,1,0),y=[.05,-.03,1,1,1])
    if p=='say': return dict(v=(.20,.04,.50),d=(.6,-1,0),el=(.0,1,.1),us=(-1,.1,.25),y=[0.,-.03,1,1,1])
    if p=='gogus': return mut(k,q,(.55*sx,2.05,2.0),d=(1,-.75,.1),el=(-1,.28,-.1),us=(0,1,.1),y=.12,via=(.6,-.6,1))
    if p=='omuzsilk': return dict(v=(.44,-.24,.46),el=(.7,.5,.55),us=(.1,.25,-1),y=[.1,.06,.12,.2,.28])
    raise KeyError(p)
def savur(t,q,yakin,hz=1.5,faz=0.,guc=1.):
    "denge kaybi: yakin kol one-asagi-arkaya sarkac (yuzun onunden gecmez), uzak kol arkada-asagida-onde yukari"
    p=2*math.pi*hz*t+faz; f=math.radians((-32+118*math.sin(p)) if yakin else (52-108*math.sin(p))); f*=guc; r=.90+.05*math.cos(2*p)
    return dict(v=np.array([.30,-math.cos(f),math.sin(f)])/1.044*r,d=(.55,-1,-.35),y=.04)
def _yay(a,b,m,via=None):
    ra,rb=np.linalg.norm(a),np.linalg.norm(b); ua,ub=n_(a),n_(b); an=math.degrees(math.acos(float(np.clip(ua@ub,-1,1))))
    if an<25 and via is None: u=n_(ua*(1-m)+ub*m)
    else:
        g=np.array([1,0,.45]) if via is None else np.array(via[:3],float); w=min(1,an/90)*(1.15 if via is None else 1.3 if len(via)<4 else via[3]); c=n_(ua+ub+n_(g)*w*1.6) if an>25 else n_(ua+ub); u=n_(ua*(1-m)**2+c*2*m*(1-m)+ub*m*m)
    return u*(ra+(rb-ra)*m)
def _dogal(k,q,p):
    s,a,b,_=olcu(k,q); v=np.array(p['v'],float)*(a+b); L=np.linalg.norm(v)
    if L>.975*(a+b): v*=.975*(a+b)/L; L=.975*(a+b)
    if L<.36*(a+b): v*=.36*(a+b)/max(L,1e-3); L=.36*(a+b)
    u=v/L; yuk=max(0,u[1]); d=np.array(p.get('d',(.5+.5*yuk,-1,-.45+.5*yuk)),float); x=(a*a-b*b+L*L)/(2*L); h=math.sqrt(max(0,a*a-x*x)); e=d-u*(d@u); e=n_(e) if np.linalg.norm(e)>1e-3 else np.array([1,0,0.]); E=u*x+e*h; F=n_(v-E)
    el=n_(p['el']) if p.get('el') is not None else F; us=np.array(p.get('us') if p.get('us') is not None else (-.35,.35+.3*max(0,F[2]),1.),float); us=us-el*(us@el); y=p.get('y',.25); return v,n_(d),el,n_(us),np.array(y,float) if hasattr(y,'__len__') else y
def _don(a,b,m): # birim yonler arasi donus
    c=float(np.clip(a@b,-1,1)); an=math.acos(c)
    if an<1e-3: return b
    if an>3.0: a=n_(a+np.array([.05,.08,.12]))
    return n_(a*math.sin((1-m)*an)+b*math.sin(m*an))
def akis(k,P,q,t,A):
    from paten import elle; from tip3 import kol2
    i=max([0]+[j for j,(z,_) in enumerate(A) if z<=t]); (t0,p0)=A[i]; (t1,p1)=A[min(i+1,len(A)-1)]; m=yum_((t-t0)/(t1-t0)) if t1>t0 else 0.
    a=poz_(k,q,p0,t); b=poz_(k,q,p1,t) if m>0 else a; va,da,ea,ua,ya=_dogal(k,q,a); s,la,lb,sg=olcu(k,q)
    if m>0 and p0 is not p1:
        vb,db,eb,ub,yb=_dogal(k,q,b); v=_yay(va,vb,m,b.get('via',a.get('via2'))); mb=yum_((m-.08)/.92); el=_don(ea,eb,mb); us=_don(ua,ub,mb); ham=min(1,max(0,(t-t0)/(t1-t0))); py=lambda y:np.array([y*.6,y,y,y,y],float) if not hasattr(y,'__len__') else np.array(y,float); w_=np.array([yum_((ham-.10-.05*d)/(.90-.05*d)) for d in(1,0,1,2,3)]); y=py(ya)*(1-w_)+py(yb)*w_; d=_don(da,db,m)
        ort=math.sin(math.pi*m); F=_dogal(k,q,dict(v=v/(la+lb),d=d))[2]; el=n_(el*(1-.75*ort)+F*.75*ort)      # yolda bilek on kolu izler
    else: v,d,el,us,y=va,da,ea,ua,ya
    h=s+v; k.serbest=bool(b.get('degsin') or a.get('degsin') or p0 in('bel','belyum') or p1 in('bel','belyum')); P.update(kol2(k,q,[sg*h[0],h[1],h[2]],tuple(d),tuple(el),tuple(us),y)); k.serbest=0; return P
