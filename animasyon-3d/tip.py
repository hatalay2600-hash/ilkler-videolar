"""Tarifle calisan karakter ureticisi. Tip(tarif) -> yuz/sac/kiyafet/esya; kiyafet desenleri piksel duzeyinde (dinlenme konumu uzerinden) boyanir."""
import sys
_a=sys.argv; sys.argv=['x']
from dene import *
for o in list(bpy.data.objects):
    if o.type=='MESH': bpy.data.objects.remove(o)
from anime import Anime,Pc,Yk,Wk,Zf,Zb,_yt,KH,yukle
import anime,cizgi,cv2,OpenEXR; from hareket import *
sys.argv=_a
hx=lambda h:np.array([int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)]) if isinstance(h,str) else np.array(h,float)
lin=lambda c:np.where(hx(c)<=.04045,hx(c)/12.92,((hx(c)+.055)/1.055)**2.4)
koy_=lambda c,k:np.clip(hx(c)*k,0,1)
def ic(poly,X,Y):
    r=np.zeros(X.shape,bool); n=len(poly)
    for i in range(n):
        (x1,y1),(x2,y2)=poly[i],poly[i-1]
        if y1==y2: continue
        r^=((y1>Y)!=(y2>Y))&(X<(x2-x1)*(Y-y1)/(y2-y1)+x1)
    return r
def hedef(c='e',yas=0,kas=.5,kilo=.5,ek=()):
    """c e/k; yas -1 cocuk,0 genc,1 yasli; kas,kilo 0..1"""
    n={'e':'male','k':'female'}[c]; h=[]; w=dict(child=max(0,-yas),old=max(0,yas)); w['young']=1-sum(w.values())
    for a,q in w.items():
        if q<=0: continue
        h.append((M+f'caucasian-{n}-{a}',q)); 
        for mn,mw in(('min',max(0,1-2*kas)),('average',1-abs(2*kas-1)),('max',max(0,2*kas-1))):
            for wn_,ww in(('min',max(0,1-2*kilo)),('average',1-abs(2*kilo-1)),('max',max(0,2*kilo-1))):
                if mw*ww>0: h.append((M+f'universal-{n}-{a}-{mn}muscle-{wn_}weight',q*mw*ww))
    if c=='k': h.append(('neck/neck-scale-horiz-decr',.4))
    return h+list(ek)
class Boya:
    """bir parcanin gorunen pikselleri: X yan, t boyundan asagi (dm), z, a kol (0 omuz,1 dirsek,2 bilek), on: on yuz"""
    def __init__(s,parca,X,t,z,a,ten,zc=-.05):
        s.parca=parca; s.X,s.t,s.z,s.a=X,t,z,a; s.on=(z>zc)&(a<=.05); s.c=np.tile(np.float32(ten),(len(X),1)); s.g=np.ones(len(X),np.float32); s.L=np.zeros(len(X),np.float32); s.n=0; s.ten=np.float32(ten); s.met=np.zeros(len(X),bool)
    def kat(s,m,renk,grup=True):
        s.c[m]=np.float32(hx(renk)); s.L[m]=0
        if grup: s.n+=1; s.g[m]=100+s.n*3
        return m
    def cz(s,d,w=.03,m=True,k=1.): s.L=np.maximum(s.L,k*(np.abs(d)<w)*m)
    def boya(s,m,renk,k=1.): s.c[m]=s.c[m]*(1-k)+np.float32(hx(renk))*k
    def yakaT(s,d=.45,w=.95,v=False):
        on=d*(1-np.abs(s.X/w)) if v else d*(1-(s.X/w)**2); return np.where(s.on,np.maximum(on,-.35),-.34)
def P2(x): return np.where(x>0,x,0)
# ---------- giysiler: fonksiyon(p,renk,...)
G={}
def giy(f): G[f.__name__]=f; return f
def _kol(p,kol,yirtik=0): return p.a<kol+yirtik*np.sin(p.z*17+p.X*9)*.06
def _kiv(p,m,renk,tohum=1,n=5):
    """kumas kirisiklari"""
    r=np.random.default_rng(tohum); X,t=p.X,p.t
    for sg in(1,-1):
        Xs=X*sg
        for i in range(n):
            t0=r.uniform(1.5,4.4); e=r.uniform(.25,.75); L=r.uniform(.5,1.1); u=(1.95-Xs)/L; p.cz(t-t0-e*u*L*.6-.10*np.sin(u*2.5),.016*(1-np.clip(u,0,1))+.004,m&p.on&(u>0)&(u<1)&(p.a<=0.02),.8)
        for a0,e in((.86,.10),(1.02,-.12),(1.16,.10),(1.80,.06),(.42,-.10)): p.cz(p.a-a0-e*p.z,.0055,m&(X*sg>0)&(p.z>.0)&(p.z<.75),.8)
@giy
def tisort(p,renk,kol=.55,yaka='o',d=.42,w=.9,yirtik=0,kenar=None,kiv=3):
    if p.parca!='ust': return
    m=(p.t>p.yakaT(d,w,yaka=='v'))&_kol(p,kol,yirtik); p.kat(m,renk); _kiv(p,m,renk,3,kiv)
    if not yirtik: p.cz(p.a-kol+.07,.008,m); p.cz(p.t-p.yakaT(d,w,yaka=='v')-.10,.012,m)
    if kenar: b=m&((p.t<p.yakaT(d,w,yaka=='v')+.12)|((p.a>kol-.09)&(p.a>0))); p.kat(b,kenar)
@giy
def gomlek(p,renk,kol=1.95,acik=.55,dugme='#e8e2d6',yaka=True,manset=True):
    if p.parca!='ust': return
    m=(p.t>p.yakaT(acik,.55 if acik<1 else .62,True))&(p.a<kol); p.kat(m,renk); _kiv(p,m,renk,5,5); X=np.abs(p.X); p.cz(p.X-.10,.010,m&p.on&(p.t>acik))
    for q in np.arange(acik+.35,6,.75): p.kat(p.on&(np.hypot(p.X,p.t-q)<.055),dugme)
    if manset: p.cz(p.a-kol+.16,.010,m)
    if yaka: p.kat(p.on&(p.a<.05)&ic([(.02,acik*.62),(.34,acik*.55+.75),(.86,.42),(.62,-.6),(.35,-.6)],X,p.t),koy_(renk,1.03))
@giy
def kazak(p,renk,yaka='o',orgu=False,kol=1.97):
    if p.parca!='ust': return
    y=p.yakaT(.28,.85); m=(p.t>y)&(p.a<kol); p.kat(m,renk); _kiv(p,m,renk,8,5); p.cz(p.t-y-.16,.010,m); p.cz(p.a-1.82,.012,m)
    r=((p.t<y+.16)|(p.a>1.82))&m; p.cz(np.mod(np.where(p.a>1.5,p.z,p.X)*7,1)-.5,.09,r,.45)
    if orgu: q=(np.mod(p.X*3.2,1)-.5); p.cz(np.mod(p.t*3.2+np.abs(q)*1.2,1)-.5,.06,m&~r,.35)
@giy
def ceket(p,renk,acik=((0,.30),(2.6,.42),(6,.75)),yaka='klapa',kol=1.95,yakar=None,cep=True,dugme=None,kapali=99,dikis=False):
    X=np.abs(p.X); o=np.interp(p.t,*zip(*acik)); o=np.where(p.t>kapali,0,o)
    if p.parca=='ust':
        m=(~p.on|(X>o)|(p.a>0))&(p.t>-.6)&(p.a<kol); p.kat(m,renk); _kiv(p,m,renk,11,6); yr=yakar if yakar is not None else koy_(renk,.86); f=p.on&(p.a<.12)&m; p.cz(p.a-kol+.14,.010,m)
        if kapali<6: p.cz(p.X-.02,.013,p.on&(p.t>kapali))
        if yaka=='klapa': p.kat(f&ic([(o0,t0) for t0,o0 in((-.5,.05),(1.0,.05),(min(2.6,kapali),.0))]+[(.85,1.55),(.98,1.05),(.74,.98),(1.0,.62),(.80,-.5)],X,p.t),yr); p.cz(p.t-1.0+.05*0,.012,f&(X>.45)&(X<.76))
        if yaka=='gomlek': p.kat(f&ic([(.10,.1),(.62,1.05),(1.05,.62),(.75,-.6),(.2,-.6)],X,p.t),yr)
        if yaka=='dik': p.kat((p.t<.18+.25*np.abs(p.X))&(p.a<=0)&m,yr)
        if cep: 
            for q in(1,): p.kat(f&(X>.78)&(X<1.45)&(p.t>1.95)&(p.t<2.18+.10*(1-np.abs(X-1.11)/.33)),koy_(renk,.92)); p.cz(np.maximum(np.abs(X-1.11)-.30,np.abs(p.t-2.5)-.46),.012,f&(p.t>2.2))
        if dugme:
            for q in np.arange(1.4 if kapali>6 else kapali+.3,5.4,.85): p.kat(p.on&(np.hypot(p.X-(.0 if kapali<6 else np.interp(q,*zip(*acik))+.14),p.t-q)<.075),dugme)
        if dikis: p.cz(X-o-.13,.007,f&(p.t>1),.7); p.cz(p.t-1.75,.008,f&(X>o),.7)
    if p.parca=='etek' : p.kat(~p.on|(X>o),renk); p.cz(np.sin(p.X*3.1+p.z)*.5,.01,p.t>5.5,.6)
@giy
def kapuson(p,renk):
    if p.parca!='ust': return
    y=.95-.55*np.abs(p.X)/1.2; p.kat((p.a<.05)&(np.abs(p.X)<1.25)&np.where(p.on,(p.t<y+.12)&(p.t>p.yakaT(.62,.62,True)),p.t<1.6),renk); p.cz(np.abs(p.X)-.30-.02*np.sin(p.t*5),.022,p.on&(p.t>.75)&(p.t<2.1))
@giy
def atlet(p,renk,kenar=None,d=1.25,yirtik=0):
    if p.parca!='ust': return
    X=np.abs(p.X); f=lambda e:(p.t>np.where(p.on,(d+e)*np.sqrt(np.clip(1-(X/(.66+e))**2,0,1)),.35))&(X<1.06-e+.10*P2(p.t-1.2)+.9*P2(p.t-1.9)+yirtik*.05*np.sin(p.t*14))&(p.a<.5)
    m=p.kat(f(0),renk)
    if kenar: p.kat(m&~f(.09)&(p.t<2.3),kenar)
    _kiv(p,m,renk,2,4)
@giy
def onluk(p,renk,ust=1.7,aski=True):
    X=np.abs(p.X)
    if p.parca=='ust':
        if aski: p.kat(p.on&(np.abs(X-.72)<.10)&(p.t<ust+.1)&(p.a<=.05)|(~p.on&(np.abs(X-.72)<.10)&(p.t<4)&(p.a<=.05)),koy_(renk,.8))
        p.kat(p.on&(p.t>ust)&(X<.88+1.6*P2(p.t-2.6)**1.0)&(p.a<=0),renk); p.cz(p.t-ust-.13,.010,p.on&(X<.86)); 
        for q in(-.72,.72): p.kat(p.on&(np.hypot(p.X-q,p.t-ust-.12)<.07),'#d8b25a')
        p.kat((np.abs(p.t-4.25)<.09)&~(p.on&(X<.9))&(p.a<=0),koy_(renk,.8))
    else: p.kat(p.on&(X<1.7)&(p.t<9.5),renk)
@giy
def aski(p,renk,w=.10):
    if p.parca=='ust': X=np.abs(p.X); p.kat((np.abs(X-.80+.06*(p.t-2))<w)&(p.a<=.05),renk)
@giy
def tulum(p,renk):
    onluk(p,renk,1.8); 
    if p.parca=='alt': p.kat(p.t<13.2,renk)
@giy
def kravat(p,renk,gevsek=0):
    if p.parca!='ust': return
    g=gevsek*.35; p.kat(p.on&ic([(-.11,.50+g),(.11,.50+g),(.075,.78+g),(-.075,.78+g)],p.X-.02*gevsek,p.t),koy_(renk,1.1)); p.kat(p.on&ic([(-.07,.78+g),(.07,.78+g),(.17,3.3),(0,3.6),(-.17,3.3)],p.X-.05*gevsek*np.sin(p.t),p.t),renk)
@giy
def papyon(p,renk):
    if p.parca=='ust': X=np.abs(p.X); p.kat(p.on&ic([(.0,.42),(.42,.24),(.42,.82),(.0,.64)],X,p.t),renk); p.kat(p.on&(X<.08)&(np.abs(p.t-.53)<.12),koy_(renk,1.3))
@giy
def fular(p,renk,uc=1.6):
    if p.parca!='ust': return
    X=np.abs(p.X); p.kat(p.on&(p.t<.62-.25*X)&(p.a<=0)&(X<1.0),renk); p.cz(p.t-.22+.10*np.sin(p.X*6),.012,p.on&(X<.8)); p.kat(p.on&ic([(-.16,.55),(.16,.55),(.36,uc),(.0,uc+.16),(-.36,uc)],p.X,p.t),koy_(renk,.96))
    for q in(-.12,.08): p.cz(p.X-q*(p.t),.010,p.on&(p.t>.65)&(p.t<uc))
@giy
def denizci(p,renk='#27406e',fiyonk='#c8313a',serit='#f4f0e6'):
    if p.parca!='ust': return
    X=np.abs(p.X); v=p.yakaT(1.15,.80,True); m=(p.a<=.05)&np.where(p.on,(p.t>v)&(p.t<v+.62)&(X<1.05),(p.t<1.7)&(X<1.15)); p.kat(m,renk); p.boya(m&p.on&(np.abs(p.t-v-.46)<.035),serit); p.boya(m&~p.on&(np.abs(p.t-1.5)<.03),serit)
    if fiyonk: p.kat(p.on&ic([(0,1.25),(.62,.98),(.62,1.72),(0,1.45)],X,p.t),fiyonk); p.kat(p.on&ic([(0,1.4),(.12,1.4),(.36,2.35),(.12,2.25)],X,p.t),koy_(fiyonk,.9)); p.kat(p.on&(X<.13)&(np.abs(p.t-1.35)<.15),koy_(fiyonk,1.1))
def _kivrim(p,m,d,ar=.34,k=.02,t0=0):
    p.cz(np.mod(d/ar+.16*np.sin(p.t*1.3+d*2),1)-.5,k/ar,m,.9)
@giy
def toga(p,renk,ic_='#ece3cf',kol=.75,serit=None,yon=1):
    X=p.X*yon
    if p.parca=='ust':
        m=(p.t>p.yakaT(.50,.95))&(p.a<kol); p.kat(m,ic_); _kivrim(p,m&p.on,p.X+.06*p.t*np.sign(p.X),.42,.010); sn=np.where(p.on,.30-.62*P2(p.t-.15),.2-.5*p.t); m=(X>sn)&(p.t>np.where(p.on,-.6,-.15))&(p.a<1.55)&((p.a<=0)|(X>0)); p.kat(m,renk); d=X-sn+.10*np.sin(p.t*2); _kivrim(p,m&(p.a<=.6),d,.36,.020); p.cz(p.a-1.0-.2*p.z,.006,m)
        if serit: p.kat(m&(d<.17),serit)
    if p.parca=='etek': p.kat(p.t>0,renk); _kivrim(p,p.t>0,X+.12*(p.t-5),.40,.018)
@giy
def tunik(p,renk,kol=.6,d=.5,w=.9,yirtik=0,yarik=.0,nakis=None,dokum=0,etek=True):
    if p.parca=='ust':
        y=p.yakaT(d,w); m=((p.t>y)&~(p.on&(np.abs(p.X)<.10*(1-(p.t-d)/max(yarik,.01)))&(p.t<d+yarik)))&_kol(p,kol,yirtik); p.kat(m,renk); _kiv(p,m,renk,21,6)
        if nakis: b=m&((p.t<y+.26)|((p.a>kol-.20)&(p.a>0))); p.kat(b,nakis); u=np.where(p.a>0.05,p.z,p.X); v=np.where(p.a>0.05,(p.a-kol+.10)*1.6,p.t-y-.13); p.cz(v-.07*(np.abs(np.mod(u*3.2,1)-.5)*4-1),.020,b,.8)
    if p.parca=='ust' and dokum: _kivrim(p,m&(p.t>1.9)&(p.a<=.0),p.X*(1+.05*p.t),.40,.012)
    if p.parca=='etek' and etek:
        p.kat(p.t>0,renk); p.cz(np.mod((p.X+p.z*.6)*1.7+.2*np.sin(p.t),1)-.5,.02,p.t>5.3,.8)
        if nakis: p.kat(p.v>.90,nakis)
@giy
def kaftan(p,renk,kenar,ic_='#efe6d2',kol=1.9,desen=True):
    X=p.X
    if p.parca=='ust':
        m=(p.t>p.yakaT(.35,.7))&(p.a<kol+.2); p.kat(m,ic_); s1=np.where(p.on,-.55+.42*p.t,-9); s2=np.where(p.on,-.55+.42*p.t,-9); m1=(-X>-.62+.40*p.t-.0)|~p.on|(p.a>0); m1=m1&(p.t>-.15); m2=((X>.62-.40*p.t))&p.on|((p.a>0)&(X>0)); m2=m2&(p.t>-.5); b=lambda q:np.abs(q)<.17
        p.kat(m1&(p.a<kol),renk); p.kat(m1&p.on&(p.a<=0)&(-X<-.62+.40*p.t+.30),kenar); p.kat(m2&(p.a<kol),renk); k2=p.kat(m2&p.on&(p.a<=0)&(X<.62-.40*p.t+.30),kenar); _kiv(p,(p.a<kol)&~k2,renk,31,4)
        p.kat((p.a>kol-.22)&(p.a<kol),kenar)
        if desen: p.cz(np.abs(np.mod(p.t*2.4,1)-.5)-.25,.05,p.on&(np.abs(X-.62+.40*p.t-.15)<.09),.5)
    if p.parca=='etek': p.kat(p.t>0,renk); p.kat(p.v>.93,kenar); p.kat(p.on&(np.abs(X+.5)<.16),kenar)
@giy
def kemer(p,renk,t=4.2,w=.20,toka='#d8a93a'):
    if p.parca!='ust': return
    p.kat((np.abs(p.t-t)<w)&(p.a<=.0),renk)
    if toka: p.kat(p.on&(np.abs(p.X)<.20)&(np.abs(p.t-t)<w+.03),toka); p.kat(p.on&(np.abs(p.X)<.09)&(np.abs(p.t-t)<w-.10),renk)
@giy
def kayis(p,renk,yon=1,w=.13,toka=None,x0=.85,e=.46):
    if p.parca!='ust': return
    d=p.X*yon-x0+e*p.t; m=(np.abs(d)<w*1.1)&(p.a<=.05); p.kat(m,renk); p.cz(np.abs(d)-w*.8,.006,m,.6)
    if toka: p.kat(p.on&(np.abs(d)<w*1.4)&(np.abs(p.t-1.7)<.16),toka)
@giy
def boncuk(p,renk,T=1.0,w=.85,r=.075,renk2=None,uc=None):
    if p.parca!='ust': return
    X=np.clip(p.X,-w,w); f=lambda x:T*(1-np.abs(x/w)**2.2)-.05; xs=np.linspace(-w,w,400); s=np.r_[0,np.cumsum(np.hypot(np.diff(xs),np.diff(f(xs))))]; n=int(s[-1]/(2*r*1.02))
    for i in range(n+1):
        x=np.interp(s[-1]*i/n,s,xs); p.kat(p.on&(np.hypot(p.X-x,p.t-f(x))<r),renk2 if renk2 and i%2 else renk)
    if uc: p.kat(p.on&(np.hypot(p.X,p.t-T-.14)<.17),uc); p.cz(np.hypot(p.X,p.t-T-.14)-.09,.012,p.on)
@giy
def dis_kolye(p,renk='#efe4c8',T=.95,w=.85):
    if p.parca!='ust': return
    p.cz(p.t-T*(1-np.abs(p.X/w)**2.2),.025,p.on&(np.abs(p.X)<w))
    for x in np.linspace(-.62,.62,7): t=T*(1-abs(x/w)**2.2); p.kat(p.on&ic([(x-.06,t),(x+.06,t),(x*1.12,t+.30)],p.X,p.t),renk)
@giy
def halka(p,renk='#d8a93a',T=.42,w=.72):
    if p.parca!='ust': return
    y=T*(1-(p.X/(w+.12))**2); m=(np.abs(p.t-y)<.075)&p.on&(np.abs(p.X)<w)&(np.abs(p.X)>.10); p.kat(m,renk); p.cz(np.mod((p.X+p.t)*8,1)-.5,.10,m,.5)
    for q in(-.13,.13): p.kat(p.on&(np.hypot(p.X-q,p.t-T)<.12),renk)
@giy
def bros(p,x=-.95,t=.75,r=.26,renk='#d8a93a'):
    if p.parca!='ust': return
    d=np.hypot(p.X-x,p.t-t); p.kat(p.on&(d<r),renk); p.cz(d-r*.66,.014,p.on); p.kat(p.on&(d<r*.32),koy_(renk,.75))
@giy
def yaka_altin(p,renk='#d8a93a',r2='#2f8f9a'):
    if p.parca!='ust': return
    d=np.hypot(p.X*1.0,(p.t+.25)*.95) ; m=(d<1.32)&(d>.55)&p.on&(p.a<.1); p.kat(m,renk); b=m&(np.abs(np.mod(d*3.9,1)-.5)<.22); p.boya(b,r2); an=np.arctan2(p.X,p.t+.4); p.cz(np.mod(an*11,1)-.5,.09,b,.6); p.cz(np.mod(d*3.9,1)-.25,.05,m,.6)
@giy
def zirh(p,renk='#a9b2bb',kenar='#d8a93a',kol=True,plaka=.60):
    if p.parca=='ust':
        m=(p.t>p.yakaT(.18,.9))&(p.a<(1.98 if kol else .05)); p.kat(m,renk); X=np.abs(p.X); q=p.on&(p.a<=0)&m; p.cz(p.X,.016,q&(p.t>.6)&(p.t<3.6)); p.cz(p.t-2.55-.25*np.cos(X*1.6)+.3,.020,q)
        for t0 in np.arange(3.2,6,plaka): p.cz(p.t-t0+.12*X,.020,q); 
        for a0 in(.30,.55,.80,1.05,1.3,1.6): p.cz(p.a-a0-.05*p.z,.018,m)
        for t0 in np.arange(1.1,3,.62): 
            for x0 in(-1.02,1.02): p.kat(p.on&(np.hypot(p.X-x0,p.t-t0)<.05),koy_(renk,1.2))
        p.kat((p.t<p.yakaT(.18,.9)+.18)&m&(p.a<=0),kenar); p.boya(m&p.on&(np.abs(np.mod(p.X*.55+p.t*.35,1)-.3)<.06),np.clip(hx(renk)*1.25,0,1),.8)
    if p.parca=='alt': p.kat(p.t>4,koy_(renk,.8)); [p.cz(p.t-q,.02) for q in(6.5,8.6,9.4,10.2,12)]
    if p.parca=='etek': p.kat(p.t>0,koy_(renk,.9)); p.cz(np.mod(p.X*1.4,1)-.5,.03)
@giy
def deri_zirh(p,renk='#8a4f2c',kenar='#c88f45',pul=False):
    X=np.abs(p.X)
    if p.parca=='ust':
        m=(p.t>p.yakaT(.55,.92))&(p.a<.06); p.kat(m,renk); q=m&p.on; y=2.35-.42*np.cos(np.clip((X-.72)*2.2,-1.6,1.6)); 
        if pul: r=np.mod(p.t*3.2,2).astype(int); p.cz(np.hypot(np.mod(p.X*3.2+r*.5,1)-.5,np.mod(p.t*3.2,1)-.1)-.5,.06,m)
        else: p.cz(p.t-2.05-.45*np.sqrt(np.clip(1-((X-.72)/.62)**2,0,1)),.020,q&(X<1.34)&(X>.10)); p.cz(p.X,.016,q&(p.t>1.3)); p.cz(p.t-3.0,.014,q&(X<.5)); p.cz(p.t-3.55,.014,q&(X<.45))
        p.kat(m&(p.t<p.yakaT(.55,.92)+.15),kenar); s_=p.kat((p.a>.0)&(p.a<.48),koy_(renk,.92)); p.cz(np.mod(p.z*3.4,1)-.5,.06,s_); p.kat((p.a>.44)&(p.a<.50),kenar); p.kat(p.on&(np.abs(X-.86)<.17)&(p.t<1.2)&(p.a<=.05),koy_(renk,1.12)); p.kat(p.on&(np.hypot(X-.86,p.t-1.02)<.07),kenar)
    if p.parca=='etek': p.kat(p.t>0,renk); p.cz(np.mod(p.X*1.9,1)-.5,.05); p.kat(p.v>.92,kenar)
@giy
def yelek(p,renk,acik=((0,.45),(6,.6)),kurk=0,kol=.06,kenar=None):
    if p.parca=='alt': return
    X=np.abs(p.X); j=kurk*(.05*np.sin(p.t*13)+.04*np.sin(p.t*29+1)); o=np.interp(p.t,*zip(*acik))+j; m=(~p.on|(X>o))&(p.t>-.1)&(p.a<kol+(.05*np.sin(p.z*19) if kurk else 0))
    if p.parca=='etek': m=m&(p.v<.75+j)
    p.kat(m,renk)
    if kurk: _kurk(p,m,renk)
    if kenar is not None: p.kat(m&(X<o+.13)&p.on&(p.a<=0),kenar)
def _kurk(p,m,renk,s=1):
    q=p.X*3.1*s; r=np.floor(q); y=p.t*2.2*s+np.sin(r*12.9)*.5; f=np.mod(q,1)-.5; g=np.mod(y,1); p.cz(f-.18*np.sin(r*7.7)*g,.035*(1-g)+.004,m&(g>.25)&(np.sin(r*5.1+np.floor(y)*3.3)>-.2),.7)
@giy
def post(p,renk,kenar=None):
    """tek omuzdan sarkan hayvan postu"""
    if p.parca=='alt': return
    d=np.where(p.on,p.X+.25+.55*(p.t-.4),p.X+.6*p.t)+.06*np.sin(p.t*15)+.04*np.sin(p.t*31); m=(d>0)&(p.a<.20+.05*np.sin(p.z*21))&(p.t>-.1)
    if p.parca=='etek': m=p.v<.86+.10*np.sin(p.X*9)*np.sin(p.X*23)
    p.kat(m,renk); _kurk(p,m,renk)
@giy
def ciplak(p,k=1.):
    """kas cizgileri"""
    if p.parca!='ust': return
    X=np.abs(p.X); q=p.on&(p.a<=.02)&(p.g==1); w=.014*k; p.cz(p.t-1.95-.42*np.sqrt(np.clip(1-((X-.70)/.66)**2,0,1)),w,q&(X>.06)&(X<1.34)); p.cz(p.X,w*.8,q&(p.t>1.3)&(p.t<4.6)); 
    for t0 in(2.95,3.45,3.95): p.cz(p.t-t0-.05*np.cos(X*5),w*.8,q&(X<.50)&(X>.06)&(k>.6))
    p.cz(X-.62+.05*(p.t-3),w*.8,q&(p.t>2.8)&(p.t<4.5)&(k>.6)); s_=(p.g==1)&(p.z>.0)&(p.z<.55)&(p.a>.15); p.cz(p.a-.52-.35*(p.z-.3)**2,.010,s_,.8); p.cz(p.a-.90-.12*p.z,.010,s_,.8); p.cz(p.z-.42,.012,(p.g==1)&(p.a>1.15)&(p.a<1.6),.7)
@giy
def kopruk(p):
    if p.parca!='ust': return
    X=np.abs(p.X); p.cz(p.t-.50-.10*X+.10*(X-.15)**2,.013,p.on&(p.g==1)&(X>.16)&(X<1.0)&(p.a<=0))
@giy
def tuylu(p,renk='#3d2a20',k=1.):
    if p.parca not in('ust','alt'): return
    m=p.g==1; g_=~p.on|(p.a>.0)|(np.abs(p.X)>1.0)|(p.t>3.6+.2*np.sin(p.X*8))|(p.t<.9+.15*np.sin(p.X*11)); 
    if p.parca=='alt': g_=p.t<13.2
    p.c[m&g_]=p.c[m&g_]*(1-.62*k)+np.float32(hx(renk))*.62*k; _kurk(p,m&g_,renk,1.0); u=np.where(p.a>0,p.z,p.X)
@giy
def sargi(p,renk='#e6dcc6',a0=1.35,a1=2.05,yalniz=0):
    if p.parca!='ust': return
    m=(p.a>a0)&(p.a<a1)&((yalniz==0)|(p.X*yalniz>0)); p.kat(m,renk); p.cz(np.mod(p.a*7+p.z*.7,1)-.5,.07,m,.8)
@giy
def pazubent(p,renk='#d8a93a',a=.45,w=.05):
    if p.parca=='ust': p.kat(np.abs(p.a-a)<w,renk)
@giy
def pantolon(p,renk,bot='#4a2f20',by=11.6,diz=False):
    if p.parca!='alt': return
    p.kat(p.t>3.5,renk); p.cz(p.t-9.3-.3*np.abs(p.z),.012,p.on,.8); p.cz(p.t-9.9+.2*p.z,.012,p.on,.8); p.cz(p.X,.014,p.t<6.6)
    if bot: p.kat(p.t>by,bot); p.cz(p.t-by-.22,.012); p.kat(p.t>14.0,koy_(bot,.6))
@giy
def sandalet(p,renk='#7a4a28',ust=11.5):
    if p.parca!='alt': return
    m=(p.t>ust); X=np.abs(p.X); p.cz(np.abs(np.mod(p.t*1.1+.5*np.abs(X-1.7)*2,1)-.5),.05,m,1.); p.boya(m&(np.abs(np.mod(p.t*1.1+np.abs(X-1.7),1)-.5)<.11),renk); p.kat(p.t>14.1,renk)
@giy
def apolet(p,renk='#e0b040',sacak=True):
    if p.parca!='ust': return
    m=(p.a>-.42)&(p.a<.20)&(p.t<1.15)&(np.abs(p.X)>.85); p.kat(m,renk); 
    if sacak: q=p.kat((p.a>=.20)&(p.a<.46),koy_(renk,.92)); p.cz(np.mod(p.z*6,1)-.5,.12,q)
@giy
def rutbe(p,renk='#d8a93a'):
    if p.parca=='ust': p.kat((np.abs(p.t-.75)<.13)&(np.abs(np.abs(p.X)-1.05)<.28)&(p.a<=.1),renk)
@giy
def madalya(p,n=3):
    if p.parca!='ust': return
    for i in range(n): x=.72+.24*i; p.kat(p.on&(np.abs(p.X-x)<.085)&(np.abs(p.t-1.75)<.16),['#c8313a','#3a62a8','#e2b13c'][i%3]); p.kat(p.on&(np.hypot(p.X-x,p.t-2.03)<.10),'#e0b040')
@giy
def dugmeler(p,renk='#e0b040',x=(0,),t0=.8,t1=4.2,ar=.62,r=.07):
    if p.parca=='ust': [p.kat(p.on&(np.hypot(p.X-q,p.t-t)<r),renk) for q in x for t in np.arange(t0,t1,ar)]
@giy
def dikyaka(p,renk,kenar=None):
    if p.parca=='ust': m=(p.t<.12+.18*np.where(p.on,1,0))&(p.a<=0)&(np.abs(p.X)<1.0); p.kat(m,renk); (p.kat(m&(np.abs(p.X)<.42)&(np.abs(p.X)>.12)&p.on&(p.t>-.1),kenar) if kenar else 0)
@giy
def leke(p,renkler=('#e8478c','#f2c230','#35b6c9'),n=16,tohum=3,r=.16):
    if p.parca!='ust': return
    q=np.random.default_rng(tohum); m=p.g>1
    for i in range(n): x,t,a=q.uniform(-1.5,1.5),q.uniform(.9,4.5),q.uniform(.4,1.2)*r; an=np.arctan2(p.t-t,p.X-x); p.boya(m&(np.hypot(p.X-x,p.t-t)<a*(1+.28*np.sin(an*5+i)))&p.on,renkler[i%len(renkler)])
    for i in range(n//2): a,z=q.uniform(.2,1.8),q.uniform(-.1,.5); sg=q.choice([-1,1]); p.boya(m&(np.hypot((p.a-a)*1.8,p.z-z)<.13)&(p.X*sg>0),renkler[i%len(renkler)])
@giy
def numara(p,renk='#ffffff',t=2.3):
    if p.parca=='ust': X=p.X; p.kat(p.on&(((np.abs(X+.28)<.08)&(np.abs(p.t-t)<.42))|((np.abs(X-.28)<.24)&(np.abs(p.t-t)<.42)&~((np.abs(X-.28)<.10)&(np.abs(np.abs(p.t-t)-.20)<.10)))),renk)
@giy
def desen_kare(p,renk='#2c4a38',ar=.7,k=.45):
    if p.parca in('ust','etek'): m=p.g>100; p.boya(m&((np.abs(np.mod(p.X/ar,1)-.5)<.09)|(np.abs(np.mod(p.t/ar,1)-.5)<.09)),renk,k)
@giy
def cizgili(p,renk='#5a6078',ar=.22):
    if p.parca=='ust': p.boya((p.g>1)&(np.abs(np.mod(np.where(p.a>0,p.z,p.X)/ar,1)-.5)<.05),renk,.8)
@giy
def fisek(p):
    if p.parca!='ust': return
    d=p.X-.85+.46*p.t; u=p.t; m=(np.abs(d)<.17)&(p.a<=0)&p.on; p.kat(m,'#5a3a24'); q=m&(np.abs(np.mod(u*5,1)-.5)<.32)&(np.abs(d)<.12); p.kat(q,'#c89a48')
@giy
def yildiz(p,renk='#f2c230',x=0,t=2.0,r=.42,n=5):
    if p.parca!='ust': return
    an=np.arctan2(p.X-x,-(p.t-t)); d=np.hypot(p.X-x,p.t-t); q=np.abs(np.mod(an/(2*pi/n)+.5,1)-.5)*2; p.kat(p.on&(d<r*(1-.58*q**.8)),renk)
@giy
def steteskop(p,renk='#3a4a5a'):
    if p.parca!='ust': return
    X=np.abs(p.X); m=p.on&(np.abs(X-(.62-.10*np.cos(p.t*1.3)))<.055)&(p.t<2.3)&(p.a<=.05)|(~p.on&(p.t<.15)&(p.t>-.05)&(X<.7)); p.kat(m,renk); d=np.hypot(p.X-.55,p.t-2.5); p.kat(p.on&(d<.21),'#c4ccd4'); p.kat(p.on&(d<.12),'#8f9aa6')
@giy
def blok(p,renk,t0=2.2,t1=3.4):
    if p.parca=='ust': m=(p.g>1)&(((p.t>t0)&(p.t<t1)&(p.a<=0))|((p.a>.55)&(p.a<1.1))); p.boya(m,renk); p.cz(p.t-t0,.012,p.a<=0); p.cz(p.t-t1,.012,p.a<=0)

@giy
def pileli(p,renk,serit=None):
    if p.parca!='etek': return
    p.kat(p.t>-9,renk); u=np.mod(np.arctan2(p.X,p.z)*5.2,1); p.cz(u-.5,.035); p.boya(u>.72,koy_(renk,.82),.8)
    if serit: p.kat((p.v>.80)&(p.v<.88),serit)
@giy
def corap(p,renk='#2f3a5a',t0=10.2,ayk='#4a3028'):
    if p.parca=='alt': p.kat(p.t>t0,renk); p.kat(p.t>13.7,ayk)
