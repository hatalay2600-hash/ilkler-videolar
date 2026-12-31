"""OYUNCULUK: konusan/duran kisi icin beden, kol, bilek ve parmak akisi (Halit'in onayladigi kutuk denemesinin dili).
fn = sahne(sure,hareket,kelimeler,jest,tohum) -> canli.poz ile cizilir. jest: [[sn,"sag","sol"],...] ; adlar kolakis.POZ
sag/sol: sarkik bel belyum anlat ikna dur isaret say gogus omuzsilk selam saskin kanat zarif kask one"""
import math,random,numpy as np
from tip3 import *
import kolakis as KA
SIRA=[('anlat','sarkik'),('ikna','sarkik'),('anlat','anlat'),('gogus','sarkik'),('sarkik','anlat'),('dur','sarkik'),('isaret','bel'),('omuzsilk','omuzsilk'),('sarkik','ikna'),('say','bel')]
def oto(sure,kel,tohum):
    "soz varsa jest kelimeyle baslar, 2.2-3.6 sn'de bir degisir, arada el durur; ayni jest ust uste gelmez"
    r=random.Random(tohum); S_=SIRA[:]; r.shuffle(S_); L=[[0,'sarkik','sarkik']]; t=.15; i=0; b=[w[1] for w in kel or []]
    while t<sure-.7:
        t0=min(b,key=lambda x:abs(x-t)) if b else t
        if t0>L[-1][0]+.6 or len(L)==1: L.append([max(.05,t0),*S_[i%len(S_)]]); i+=1
        t+=r.uniform(2.2,3.6) if kel else r.uniform(3.0,4.5)
    return L
def _anahtar(L,j,gec=.40):
    A=[(0,L[0][j])]
    for u in L[1:]:
        if u[j]!=A[-1][1]: A+=[(max(A[-1][0]+.02,u[0]-.10),A[-1][1]),(max(A[-1][0]+.02,u[0]-.10)+gec,u[j])]
    return A+[(1e3,A[-1][1])]
def sahne(sure,hareket='konus',kel=None,jest=None,tohum=0,taban=None):
    if not jest: jest={'selam':[[0,'sarkik','sarkik'],[.2,'selam','sarkik'],[max(1.2,sure-.6),'sarkik','sarkik']],'sasir':[[0,'sarkik','sarkik'],[.25,'saskin','saskin']],'gul':[[0,'sarkik','sarkik'],[.3,'gogus','sarkik']],'dur':[[0,'sarkik','sarkik']]}.get(hareket) or oto(sure,kel,tohum)
    A={q:_anahtar(jest,j) for q,j in(('R',1),('L',2))}; za=[u[0] for u in jest[1:]]; b0=(taban or {}).get('bas',(0,0,0)); r=random.Random(tohum+7); y_=[r.uniform(-1,1) for _ in range(99)]; ek=[r.uniform(-1,1) for _ in range(3*len(za)+9)]; yon=lambda n,o: y_[n+o] if n<30 else ek[3*(n-30)+o//30] # uzun videoda 30'dan cok vurgu
    def ses(t): return max([0]+[math.sin(math.pi*min(1,max(0,(t-b)/max(.08,s-b)))) for _,b,s in kel or [] if b<=t<s])
    uz=sorted((s-b for _,b,s in kel or []),reverse=True); esik=uz[min(len(uz)-1,len(uz)//4)] if uz else 9
    def vurgu(t): return max([0]+[math.sin(math.pi*(t-b)/(s-b)) for _,b,s in kel or [] if s-b>=max(.4,esik) and b<=t<s])   # el yalniz uzun, vurgulu kelimede iner
    def govde(t): # jest baslarken bel bukulur, omuz ve bas sonra gelir
        x=1.6*math.sin(t*1.9+tohum); y=2.2*math.sin(t*.7+tohum); z=2.4*math.sin(t*.9+tohum*2)
        for n,a in enumerate(za): q=t-a; e=math.exp(-1.7*max(0,q))*(1-math.exp(-9*max(0,q))) if q>0 else 0; x+=e*(9*yon(n,0)+4); z+=e*7*yon(n,30); y+=e*10*yon(n,60); x-=5*math.exp(-((q+.10)/.08)**2)
        if hareket=='sasir': x-=13*min(1,max(0,(t-.2)/.18))
        if hareket=='gul': x+=5*abs(math.sin(t*13))+4
        return x,y,z
    def fn(k,i):
        t=max(0,i/12); P=rahat(k); 
        for no,(b,pay) in enumerate((('spine01',.16),('spine02',.22),('spine03',.26),('spine04',.20),('spine05',.16))): x,y,z=govde(max(0,t-no*.042)); P[b]=[('z',z*pay),('x',x*pay),('y',y*pay)]
        s_=ses(t); x,y,z=govde(max(0,t-.24)); P['head']=[('y',b0[0]+4*math.sin(t*1.1+tohum)-y*.4),('x',b0[1]+3.2*s_-x*.45),('z',b0[2]+2.5*math.sin(t*.8+tohum)-z*.6)]
        om=1.6*math.sin(t*1.9+tohum)+(9 if hareket=='sasir' and t>.25 else 0); P['clavicle.L']=[('z',om)]; P['clavicle.R']=[('z',-om)]
        for q in 'RL':
            def can(ad,q=q): # elde canlilik: soz vurgusu ve el sallama
                def f(u):
                    p=dict(KA.poz_(k,q,ad,u)); v=np.array(p['v'],float); f_=1 if q=='R' else 1.7
                    if ad=='selam': v[0]+=.07*math.sin(u*12); p['el']=(.15+.42*math.sin(u*12-.8),1,.12)
                    elif ad not in('sarkik','bel','belyum'): v+=[.005*math.sin(u*1.3*f_),.007*math.sin(u*1.5*f_+1)-.030*vurgu(u),0]
                    p['v']=v; return p
                return f
            C={}; KA.akis(k,P,q,t,[(a,C.setdefault(p,can(p))) for a,p in A[q]])
        return P,{},(0,0),0
    return fn
