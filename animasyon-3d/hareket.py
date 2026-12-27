from toon import *
S2=lambda t:float(sm(np.float64(t)))
def kar(a,b,t):  # iki poz arasi
    o={}
    for k in set(a)|set(b):
        A=dict_(a.get(k,[]));B_=dict_(b.get(k,[])); ks=list(dict.fromkeys(list(A)+list(B_))); o[k]=[(np.array(q) if isinstance(q,tuple) else q,A.get(q,0)*(1-t)+B_.get(q,0)*t) for q in ks]
    return o
def dict_(l): return {(tuple(np.round(a,5)) if not isinstance(a,str) else a):v for a,v in l}
def ek(P,**k):
    P=dict(P)
    for b,v in k.items(): P[b.replace('_','.')]=v
    return P
def kirp(f,anlar):
    w=0
    for a in anlar:
        d=f-a
        if -2<=d<=4: w=max(w,[.35,.85,1,.9,.55,.2,.05][d+2])
    return w
def temel(k,f):
    n=sin(f/24*2*pi*.32); P=rahat(k); P['spine02']=[('x',.8*n)]; P['spine04']=[('x',1.0*n)]; return P,n
HZ={}
def el_salla(k,f,n=60):
    P,_=temel(k,f); t=S2((f-3)/10)*(1-S2((f-n+13)/11)); w=sin((f-10)/24*2*pi*1.7)
    Q=ek(P,**{'upperarm01_R':[('z',6),('x',-22)],'lowerarm01_R':[('z',-66+20*w),('x',-64)],'wrist_R':[('z',12*w)],'clavicle_R':[('z',-8)]}); Q.update(parmak(k,'R',.0))
    Q['head']=[('z',-7),('y',-4)]; Q['spine03']=[('z',2.5)]; P=kar(P,Q,t)
    return dict(P=P,yuz=dict(gul=.35+.65*t,kkalk=.1+.6*t,ac=.35*t*(.6+.4*w*w),kir=kirp(f,[1,n-7])),bak=(0,1))
def agiz(f,tohum=3):
    x=f/24; a=max(0,.5+.5*sin(x*21+tohum))*(.55+.45*sin(x*6.1+1)); b=max(0,sin(x*8.3+tohum*2)); return dict(ac=.62*a,o=.55*b*(1-a),genis=.25*max(0,sin(x*11+1)))
def konus(k,f,n=96):
    P,_=temel(k,f); x=f/24; g=S2(f/9)*(1-S2((f-n+10)/9)); a=sin(x*2*pi*.62); b=sin(x*2*pi*.47+1.3)
    by=k.J[B['spine03']['head']][1]; Q=dict(P); Q.update(kol(k,'R',[-1.75-.25*a,by+.25+.55*a,2.7+.2*b],[-1,-.7,-.4],[.15,.55,1])); Q.update(kol(k,'L',[1.75+.3*b,by+.1+.5*b,2.6-.2*a],[1,-.7,-.4],[-.15,.45,1])); Q.update(parmak(k,'R',.12+.12*max(0,a))); Q.update(parmak(k,'L',.16))
    Q['head']=[('y',5*b),('x',2.5*sin(x*2*pi*.9)),('z',2.5*a)]; Q['spine03']=[('y',3*b)]; P=kar(P,Q,g); y=agiz(f); 
    return dict(P=P,yuz=dict(gul=.35,kkalk=.25+.45*max(0,a),kir=kirp(f,[17,n-8]),**{q:w*g for q,w in y.items()}),bak=(2*b,0))
def sasir(k,f,n=48):
    P,_=temel(k,f); t=S2((f-5)/5)*(1-S2((f-n+9)/9)); on=S2(f/5)*(1-S2((f-5)/4)); z=1+.25*math.exp(-max(0,f-10)/4)*sin(max(0,f-10)*.9)
    Q=ek(P,**{'upperarm01_R':[('z',14),('x',-30)],'lowerarm01_R':[('z',-58),('x',-66)],'upperarm01_L':[('z',-14),('x',-30)],'lowerarm01_L':[('z',58),('x',-66)],'clavicle_R':[('z',-9)],'clavicle_L':[('z',9)]}); Q.update(parmak(k,'R',-.05)); Q.update(parmak(k,'L',-.05)); Q['head']=[('x',-7)]; Q['spine03']=[('x',-6)]
    P=kar(P,Q,t*z); P['spine02']=P.get('spine02',[])+[('x',5*on)]
    return dict(P=P,yuz=dict(gul=.3*(1-t),kkalk=.1+1.25*t,acik=.9*t,ac=.95*t,o=.25*t,kir=max(kirp(f,[4,n-4]),.7*on)),bak=(0,1),kay=.03*max(0,sin(pi*min(1,max(0,(f-5)/9)))))
def gulme(k,f,n=60):
    P,_=temel(k,f); t=S2(f/8)*(1-S2((f-n+9)/9)); h=sin(f/24*2*pi*4.2)
    by=k.J[B['spine03']['head']][1]; Q=dict(P); Q.update(kol(k,'R',[-.95,by-.15+.05*h,1.95],[-1,-.3,-.2],[1,-.1,.1])); Q.update(kol(k,'L',[2.3,by-.6,1.3],[1,-.4,-.6],[.1,-.6,.8])); Q['clavicle.R']=[('z',4-3*h)]; Q['clavicle.L']=[('z',-4+3*h)]; Q.update(parmak(k,'R',.12)); Q.update(parmak(k,'L',.25)); Q['head']=[('x',-13+2.4*h),('z',4)]; Q['spine03']=[('x',-5+1.8*h)]
    return dict(P=kar(P,Q,t),yuz=dict(gul=.35+.85*t,ac=(.62+.16*h)*t,kir=max(.80*t,kirp(f,[])),kkalk=.45*t),bak=(0,2),kay=.004*h*t)
def dusun(k,f,n=60):
    P,_=temel(k,f); t=S2(f/12)*(1-S2((f-n+12)/11)); w=sin(f/24*2*pi*.9)
    by=k.J[B['spine03']['head']][1]; Q=dict(P); Q.update(kol(k,'L',k.agz+np.array([.62,-1.25,.42]),[.55,-1,.25],[-.35,1,.0])); Q.update(kol(k,'R',[.35,by+.05,2.05],[-1,-.4,-.1],[1,.05,.15])); Q.update(parmak(k,'L',[.0,.10+.10*w,.8,.95,1])); Q.update(parmak(k,'R',.3)); Q['head']=[('z',7),('x',-3),('y',9)]
    return dict(P=kar(P,Q,t),yuz=dict(gul=.35*(1-t)+.12*t,kin=.35*t,kisol=1.1*t,kis=.35*t,o=.22*t,kir=kirp(f,[10,41])),bak=(14*t,13*t))
def yuru(k,f,n=24):
    p=2*pi*f/n; P,_=temel(k,0); 
    for q,sg in(('L',1),('R',-1)):
        a=p if q=='L' else p+pi; up=-24*cos(a)-5; kn=8+46*max(0,sin(a+.25+pi))**1.4 if False else 8+44*max(0,-sin(a-.15))**1.3; an=-up*.35-kn*.25+4
        P['upperleg01.'+q]=[('z',-2*sg),('x',up)]; P['lowerleg01.'+q]=[('x',kn)]; P['foot.'+q]=[('x',an)]
        S=k.J[B['upperarm01.'+q]['head']]; c_=-cos(a); P.update(kol(k,q,[S[0]+sg*.75,S[1]-3.55+.45*abs(c_)+.25*c_,.55+2.0*c_],[sg*.5,-.2,-1],[0,-1+.6*max(0,c_),.35+.7*max(0,c_)]))
    P['spine03']=[('y',5*cos(p)),('x',3)]; P['root']=[('z',1.6*sin(p))]; P['head']=[('y',-4*cos(p)),('x',-2)]; P.update(parmak(k,'L',.4)); P.update(parmak(k,'R',.4))
    return dict(P=P,yuz=dict(gul=.55,kkalk=.2,kir=kirp(f,[12])),bak=(0,0),kay=.016*cos(2*p+.5)-.012)
HZ=dict(selam=(el_salla,60),konus=(konus,96),sasir=(sasir,48),gul=(gulme,60),dusun=(dusun,60),yuru=(yuru,24))
