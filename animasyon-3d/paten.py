"""Kemik paten videosu kareleri: python3 paten.py cekim [kare...]"""
import sys,os; A=sys.argv[1:]; sys.argv=['x']
from tip3 import *; import karakterler as KR, copy
from tip3 import ES,E,kol2
OUT='/home/claude/paten/k2'; bul=lambda ad:next(copy.deepcopy(t) for g in KR.K.values() for a,t in g if a==ad)
SAR=None; KAY=[0,0]
def ayakta(e,fn):
    for q in'LR':
        k=e.k; c=k.J[B['foot.'+q]['head']].copy(); Rk=k.R[np.abs(k.R-c).max(1)<4]; c[1]=Rk[:,1].min(); e2=E(k,None,'foot.'+q,c); e2.no=60 if q=='L' else 90; e2.c=e2.c+np.array([0,0,KAY[q=='R']]); fn(e2)
@es
def kemik(e):
    def f(e):
        z=np.linspace(-1.5,2.7,15); r=.23+.17*np.exp(-((z+1.4)/.35)**2)+.19*np.exp(-((z-2.55)/.38)**2); e.yol(np.c_[0*z,-.28+0*z,z],r,'#f3e6c6',12)
        for x in(-1,1): e.top(.25,(x*.17,-.24,-1.45),'#f3e6c6'); e.top(.27,(x*.19,-.24,2.65),'#f3e6c6')
        for no,zz in enumerate((-.35,1.35)):
            u=SAR[(e.no>=90)*2+no] if SAR else 1
            if u<.04: continue
            a=np.linspace(-pi/2,-pi/2+2*pi*u,max(4,int(20*u))); e.yol(np.c_[.46*np.cos(a),.17+.66*np.sin(a),zz+0*a],.085,'#5a3420',6)
    ayakta(e,f)
@es
def celik(e): ayakta(e,lambda e:(e.kutu(.10,.34,3.7,'#c9d6e0',(0,-.42,.55)),e.kutu(.20,.30,.30,'#8f9aa5',(0,-.14,-.6)),e.kutu(.20,.30,.30,'#8f9aa5',(0,-.14,1.5))))
@es
def sirik(e): e.yol([[0,y,.05*sin(y*.7)] for y in np.linspace(-8.6,3.4,14)],.13,'#8a6038',8)
@es
def buyukkemik(e):
    y=np.linspace(-1.5,2.3,15); r=.20+.16*np.exp(-((y+1.4)/.35)**2)+.18*np.exp(-((y-2.2)/.38)**2); e.yol(np.c_[0*y,y,0*y],r,'#f3e6c6',12)
    for yy in(-1.45,2.3):
        for x in(-1,1): e.top(.25,(x*.17,yy,0),'#f3e6c6')
def bacak(P,q,up,kn,yan=2,ay=None): sg=1 if q=='L' else -1; P['upperleg01.'+q]=[('z',-yan*sg),('x',up)]; P['lowerleg01.'+q]=[('x',kn)]; P['foot.'+q]=[('x',(-up-kn if ay is None else ay))]
def elle(k,P,q,x,t,z,dirsek=(1,-.8,-.4),el=(.3,.2,1),ust=(0,1,0),y=.25): # x disa, t boyundan asagi
    sg=1 if q=='L' else -1; sy=(k.yb-k.y0)/5.4; P.update(kol2(k,q,[sg*x,k.yb-t,z],dirsek,el,ust,y))
s01=lambda a,b,t:float(np.clip((t-a)/(b-a),0,1)); S=lambda a,b,t:(lambda u:u*u*(3-2*u))(s01(a,b,t))
def dus(k,t,elinde=False):
    """0-.3 yurur, .3-1.15 cirpinir, 1.15-1.5 duser, sonra oturur"""
    P=rahat(k); f=S(1.10,1.48,t); w=S(.25,.45,t); a=2*pi*2.1*t; ot=S(1.48,1.62,t); 
    for q,sg in(('L',1),('R',-1)):
        up=w*(-18+38*sin(a+(0 if sg>0 else pi))); kn=w*(30+24*cos(a+sg)); bacak(P,q,up*(1-f)+f*(-93+3*sg),kn*(1-f)+f*(12+6*sg),2+7*w,None if f<.05 else (-up-kn)*(1-f)+f*(6))
        c,s_=cos(a+(0 if sg>0 else pi*.8)),sin(a+(0 if sg>0 else pi*.8)); hx_=2.3+.4*c; ht=2.9-(1.9+2.6*s_)*w; hz=.9+2.7*c*w
        hx_,ht,hz=[u*(1-f)+f*v for u,v in zip((hx_,ht,hz),(2.7,4.6,-1.7))]; elle(k,P,q,hx_,ht,hz,(1,-.3,-.8),(.7,.2*(1-f)-.7*f,.5*(1-f)-.4*f),(0,.6,1),.92 if elinde and q=='R' and t<1.0 else .08)
    eg=w*14*sin(a*1.0+.6)*(1-f)-24*f*(1-.5*ot); P['spine03']=[('x',eg)]; P['spine01']=[('x',-8*f)]; P['head']=[('x',-eg*.5+8*f+10*f*math.exp(-max(0,t-1.48)*7)),('y',6*sin(a*.7)*w*(1-f))]
    ky=-f*(k.J[B['upperleg01.L']['head']][1]-k.yer-1.9)*.1+.05*math.exp(-max(0,t-1.48)*8)*abs(sin((t-1.48)*18))*(t>1.48)
    yz=dict(gul=.6*(1-w)-.4*w,acik=.9*w*(1-ot),kkalk=.8*w*(1-ot),ac=.75*w*(1-.6*ot),o=.4*w,kis=.0,kir=.95*S(1.42,1.5,t)*(1-S(1.95,2.1,t)),kic=.7*ot)
    return P,yz,(0,0),ky
def it(k,p,hiz=1,neşe=1):
    """sirikla itme dongusu p 0..1"""
    P=rahat(k); u=.5-.5*cos(2*pi*p); it_=S(0,.62,p)-S(.66,1,p); eg=10+20*it_; ck=10+8*it_
    bacak(P,'L',-28-ck*.5,40+ck,3); bacak(P,'R',-10-ck*.5,40+ck,3)
    P['spine03']=[('x',eg*.6)]; P['spine01']=[('x',eg*.4)]; P['head']=[('x',-eg*.75),('y',3*sin(2*pi*p))]
    th=math.radians(-16+58*it_); ust=(0,cos(th),sin(th)); y=2.6+2.0*it_; z=2.6-1.3*it_
    elle(k,P,'R',-.05,y,z,(1,-.7,-.5),(-.5,-.2*it_,.85),ust,.95); elle(k,P,'L',.35,y-.75,z-.75*sin(th)+.1,(1,-.6,-.5),(-.6,-.2*it_,.8),ust,.95)
    kay=(k.J[B['foot.L']['head']][1]-k.y0); return P,dict(gul=.9*neşe,dis=1,ac=.35*neşe*(.6+.4*it_),kkalk=.35,kir=.3*it_),(0,0),0
def sal(k,t,faz=0,g=1):
    """ayakta dengesini kurmaya calisir"""
    P=rahat(k); a=2*pi*1.25*t+faz
    for q,sg in(('L',1),('R',-1)): bacak(P,q,g*(-16+15*sin(a+sg*.9)),g*(34+12*cos(a+sg)),4*g); elle(k,P,q,2.95+.25*sin(a+sg),1.5+g*1.3*sin(a+(sg>0)*2.6),.8+.7*g*cos(a+sg),(1,-.4,-.7),(.9,.15,.35),(0,.3,1),.06)
    e_=g*12*sin(a+.5); P['spine03']=[('x',5+e_)]; P['spine02']=[('z',g*7*sin(a*.5+1))]; P['head']=[('x',-e_*.6)]
    return P,dict(gul=-.2*g+.5*(1-g),acik=.8*g,kkalk=.7*g,ac=.5*g,o=.35*g,genis=.4),(0,-5),0
def suz(k,p):
    """bugunku patenci, yandan adim"""
    P=rahat(k); a=2*pi*p; c=cos(a)
    bacak(P,'L',-14-24*c,34+10*c,3); bacak(P,'R',-14+24*c,34-10*c,3)
    P['spine03']=[('x',12),('y',7*c)]; P['spine01']=[('x',6)]; P['head']=[('x',-12),('y',-6*c)]
    elle(k,P,'L',1.5,3.0-.4*c,-.2-2.2*c+.6,(1,-.3,-.9),(0,.2,1),(0,1,-.2),.3); elle(k,P,'R',1.5,3.0+.4*c,-.2+2.2*c+.6,(1,-.3,-.9),(0,.2,1),(0,1,-.2),.3)
    return P,dict(gul=1.,dis=1,ac=.2,kkalk=.3),(0,0),0
def yuzc(k,t):
    P,_=temel(k,int(t*24)); g=S(1.15,1.4,t); bx=-22+44*S(.15,.85,t); bx*=1-S(1.0,1.2,t); P['head']=[('y',bx*.8),('x',-3*g+5*(1-g)*S(.9,1.1,t))]; P['spine03']=[('y',bx*.2)]
    return P,dict(gul=-.1+1.1*g,dis=1 if g>.4 else 0,ac=.30*(1-g)*S(.2,.5,t)+.25*g,acik=.8*S(.2,.4,t)*(1-g*.4),kkalk=.9*S(.2,.45,t),kisol=1.0*S(.95,1.15,t),kir=kirp(int(round(t*12)),[11])*.9),(bx*.45,0),0
C=dict( # kim, ekler, plan(W,H,boydan), don, fn(k,t|p), kare, 12fps
 dus=('Kemik Patenci',[('buyukkemik','R')],(860,960,1),44,lambda k,i:dus(k,i/12,True),27),
 yuz=('Kemik Patenci',[],(860,860,0),8,lambda k,i:yuzc(k,i/12),23),
 sal=('Kemik Patenci',[('kemik','L')],(860,1100,1),32,lambda k,i:sal(k,i/12,0,1-.75*S(1.2,1.9,i/12)),22),
 it=('Kemik Patenci',[('kemik','L'),('sirik','R')],(1000,960,1),50,lambda k,i:it(k,i/14),14),
 iton=('Kemik Patenci',[('kemik','L'),('sirik','R')],(960,1200,1),22,lambda k,i:it(k,i/14),14),
 dusbos=('Kemik Patenci',[],(860,960,1),44,lambda k,i:dus(k,(i+13)/12),14),
 kadinsal=('Kuzeyli Kadın',[],(700,800,1),40,lambda k,i:sal(k,i/12.5*1.0,1.),10),
 gencsal=('Kuzeyli Genç',[],(700,800,1),-35,lambda k,i:sal(k,i/12.5,3.),10),
 kadinit=('Kuzeyli Kadın',[('kemik','L'),('sirik','R')],(840,800,1),50,lambda k,i:it(k,i/14),14),
 gencit=('Kuzeyli Genç',[('kemik','L'),('sirik','R')],(840,800,1),50,lambda k,i:it(k,i/14),14),
 suz=('Buz Patencisi',[('celik','L')],(860,960,1),50,lambda k,i:suz(k,i/16),16),
 dus2=('Buz Patencisi',[('celik','L')],(860,960,1),44,lambda k,i:dus(k,.25+i/12),21))
def bag(i):
    global SAR
    t=i/12; ss=lambda a,b:S(a,b,t); SAR=[ss(.75,1.15),ss(.95,1.35),ss(1.25,1.65),ss(1.45,1.85)]; KAY[0]=-7*(1-ss(.05,.45)); KAY[1]=-7*(1-ss(.35,.75))
    tt=bul('Kemik Patenci'); tt['esya']=[('kemik','L')]; k,_=portre(tt,120,120,True,1,60); P=rahat(k); z=sum(math.exp(-((t-c)/.07)**2) for c in(1.2,1.4,1.7,1.9)); bacak(P,'L',-12+0*z,14,3); bacak(P,'R',4-0*z,10,3)
    kam((0,-14,.70),(0,0,.468),14*36/(1.02*1500/1080)); k.koy(don=60,P=P,yuz={},bak=(0,0),kay=.05+.012*z); return cila(k,{},(0,0),1080,1500)
if __name__=='__main__' and A[0]=='bag':
    os.makedirs(f'{OUT}/bag2',exist_ok=True)
    for i in ([int(q) for q in A[1:]] or range(28)):
        y=f'{OUT}/bag2/{i:03d}.png'
        if A[1:] or not os.path.exists(y): cv2.imwrite(y,bag(i))
elif __name__=='__main__':
    ad=A[0]; kim,ek_,(W,H,boy),don,fn,n=C[ad]; t=bul(kim); t['esya']=ek_; k,_=portre(t,W//5,H//5,bool(boy),1,don)
    if boy: ust=k.uz([0,1.12,0])[1]*k.HH+k.C0[1]-k.yer; kam((0,-14,ust*.05),(0,0,ust*.05),14*36/(ust*.1*1.10)*H/max(W,H)*.86)
    kk=.05 if any(q[0] in('kemik','celik') for q in ek_) else 0; os.makedirs(f'{OUT}/{ad}',exist_ok=True)
    for i in ([int(q) for q in A[1:]] or range(n)):
        y=f'{OUT}/{ad}/{i:03d}.png'
        if os.path.exists(y) and not A[1:]: continue
        P,yz,bak,ky=fn(k,i); k.koy(don=don,P=P,yuz={},bak=(0,0),kay=ky+kk); cv2.imwrite(y,cila(k,yz,bak,W,H)); 
    print('tamam',ad)
