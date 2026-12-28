import sys; BL_=sys.argv[1:]; sys.argv=['x']
import lamba as LM
from lamba import *
LM.OUT='/home/claude/parasut/k2'
@es
def cakibic(e): e.yol([[0,-.9,0],[0,.1,0]],.10,'#6a3a20',6); e.yol([[0,.1,0],[.02,.7,.03],[.10,1.25,.05]],.085,'#d8dde2',6)
def kes(k,i,n):
    P=rahat(k); u=.5-.5*cos(2*pi*i/6); elle(k,P,'R',.7,-2.1-.45*u,1.2,(1,-.2,-.3),(-.2,1,.2),(0,0,1),.95); elle(k,P,'L',.5,-1.5,1.0,(1,-.2,-.3),(0,1,.1),(0,0,1),.95); P['head']=[('x',-26),('z',4*sin(i*1.05))]; P['spine03']=[('x',-4)]
    return P,dict(kin=.7,gul=-.2,ac=.15,dis=1),(0,8),0
def bagir(k,i,n):
    P=rahat(k); a=2*pi*i/n; [elle(k,P,q,1.7,-2.0-.15*sin(a*2),.7,(1,-.3,-.2),(0,1,0),(0,0,1),.95) for q in'LR']; P['head']=[('z',6*sin(a*2)),('x',4)]
    return P,dict(acik=1.,kkalk=1.,ac=1.,genis=.6,gul=-.3),(0,-6),0
def bulan(k,i,n):
    P=rahat(k); a=2*pi*i/n; [elle(k,P,q,1.7,-1.9,.8,(1,-.3,-.2),(0,1,0),(0,0,1),.95) for q in'LR']; P['head']=[('z',14*sin(a)),('x',8+5*cos(a))]
    return P,dict(kir=.45,kkalk=.8,o=.55,gul=-.7),(12*sin(a),8*cos(a)),0
def yut(k,i,n):
    t=i/12; P=rahat(k); g=S(.0,.35,t); w=S(1.0,1.2,t)-S(1.4,1.6,t); [elle(k,P,q,1.7,1.6,1.8,(1,-.5,-.5),(0,.2,1),(0,1,0),.9) for q in'LR']; P['head']=[('x',20*g-14*w),('y',4*sin(t*3))]; P['spine03']=[('x',8*g)]
    return P,dict(acik=.95,kkalk=.9*g,o=.35*w,gul=-.5+.2*w,ac=.05),(0,14*g-10*w),0
def yukari(k,i,n,tip=0):
    "gokyuzune bakar: 0 parmakla gosterir, 1 iki elini acar"
    P=rahat(k); a=2*pi*i/n
    if tip==0: elle(k,P,'R',2.4+.1*sin(a),-2.1-.2*sin(a),1.5,(1,-.4,-.2),(.2,1,.3),(-.9,.1,.4),[.75,-.03,1,1,1]); elle(k,P,'L',2.5,3.0+.2*sin(a),1.3,(1,-.7,-.4),(.5,-.1,.8),(-.3,.9,.2),.2)
    else: [elle(k,P,q,2.7,1.6+.35*sin(a+(q=='R')),2.0,(1,-.8,-.3),(.5,.75,.5),(-.6,.3,.5),.05) for q in'LR']
    P['head']=[('x',-22),('y',8*sin(a))]; return P,dict(acik=.9,kkalk=1.,ac=.7,o=.4,gul=-.1),(0,8),0
def kosu(k,i,n,g=1.):
    "kosu: kollar bacaklara capraz gider, yumruk yari kapali"
    P=rahat(k); a=2*pi*i/n
    for q,f in(('L',0),('R',pi)): bacak(P,q,(-20+38*sin(a+f))*g,(40+34*cos(a+f))*g,3); s_=sin(a+f+pi); elle(k,P,q,1.9,2.5-.7*s_,1.3+1.7*s_,(.7,-.5,-1),(-.15,.45+.25*s_,1),(0,1,-.2),.7)
    P['spine03']=[('x',13),('y',7*sin(a))]; P['head']=[('x',-16),('y',-6*sin(a))]; return P,dict(acik=.9,kkalk=.9,ac=.7,gul=-.3),(0,6),.05*abs(sin(a))
def dizz(k,i,n):
    P=rahat(k); a=2*pi*i/n; bacak(P,'L',-6+6*sin(a),12,10); bacak(P,'R',6-6*sin(a),12,10); [elle(k,P,q,3.4,3.0+.7*sin(a+(q=='R')*2),.8,(1,-.4,-.2),(1 if q=='L' else -1,.2,.3),(0,-1,0),.05) for q in'LR']; P['spine03']=[('z',8*sin(a))]; P['head']=[('z',-12*sin(a)),('x',6)]
    return P,dict(kir=.35,gul=.9,dis=1,ac=.25,kkalk=.6),(12*sin(a),6*cos(a)),.0
HL=dict(hh='Paris Hanımı',ff='Paris Fırıncısı',mm='Paris Muhafızı',cc='Paris Kızı')
LM.C.clear(); LM.C.update(yut=('Garnerin',[],(860,860,'p'),6,lambda k,i:yut(k,i,20),20), kes=('Garnerin',[('cakibic','R')],(860,960),20,lambda k,i:kes(k,i,6),6), bagir=('Garnerin',[],(860,960),8,lambda k,i:bagir(k,i,6),6), bulan=('Garnerin',[],(860,960),4,lambda k,i:bulan(k,i,12),12), dizz=('Garnerin',[],(900,960),6,lambda k,i:dizz(k,i,12),12))
for a,b in HL.items():
    W_=(640,960) if a!='cc' else (560,760); LM.C[a+'y']=(b,[],W_,(18,-18,14,-14)['hh ff mm cc'.split().index(a)],lambda k,i,a=a:yukari(k,i,8,0 if a in('ff','cc') else 1),8); LM.C[a+'s']=(b,[],(760,960) if a!='cc' else (600,760),4,lambda k,i:salla(k,i,12),12); LM.C[a+'k']=(b,[],(760,960) if a!='cc' else (600,760),60,lambda k,i,a=a:kosu(k,i,10,.5 if a=='hh' else 1.),10)
if __name__=='__main__': bir2(BL_[0],[int(q) for q in BL_[1:]] or None); print('tamam',BL_[0])
