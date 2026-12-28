import sys; DL_=sys.argv[1:]; sys.argv=['x']
import lamba as LM
from lamba import *
LM.OUT=__import__('os').environ.get('CIK','/home/claude/fisek/k2')
@es
def bambu(e): e.sil(.26,-2.3,2.3,'#8ab84a'); [e.sil(.31,y-.07,y+.07,'#5e8a2e') for y in(-1.3,0.,1.3)]
def at(k,i,n):
    "bambuyu atese atar (0-6 kurar, 7-11 firlatir), sonra bakar"
    P=rahat(k); u=S(0,.35,i/12); v=S(.40,.62,i/12); bacak(P,'L',-10-14*v,14,5); bacak(P,'R',12,10,5); tt=getattr(k,'bambulu',0)
    elle(k,P,'R',2.3+.5*u-1.0*v,1.9-3.8*u+3.0*v,1.5-1.5*u+3.6*v,(1,-.5,-.3),(.1,.9-.7*v,.35+.75*v),(-.55,.35+.3*v,.75-.5*v),.95 if tt else .85*(1-v)); elle(k,P,'L',2.4-.4*v,3.1-.3*v,1.3,(1,-.5,-.5),(.4,-.2,1),(-.2,1,.1),.2); P['spine03']=[('x',-7*u+19*v),('y',-8*u+16*v)]; P['head']=[('x',4),('y',8*u-14*v)]
    return P,dict(gul=.7,dis=1,ac=.2,kkalk=.4),(0,-4),0
def sicra(k,i,n):
    "patlayinca ziplar"
    t=i/12; P=rahat(k); g=S(0,.12,t); h=max(0,sin(pi*s01(.0,.45,t))); [bacak(P,q,-26*h,44*h,2) for q in'LR']; w=sin(i*2.2); [elle(k,P,q,2.4+.3*w*g,1.-2.6*g,.8,(1,-.5,0),(.3*(1 if q=='L' else -1),1,.2),(-1,.1,.2),0) for q in'LR']; P['spine03']=[('x',-8*g)]
    return P,dict(acik=1.*g,kkalk=1.*g,ac=.9*g,o=.3*g,gul=.1),(0,0),0
def doldur(k,i,n):
    P=rahat(k); a=2*pi*i/n; elle(k,P,'R',.6,1.4+.35*sin(a),2.6,(1,-.4,-.4),(-.3,-.9,.4),(0,.3,1),.8); elle(k,P,'L',.8,3.4,2.2,(1,-.5,-.3),(-.5,.3,1),(0,1,.1),.9); P['head']=[('x',16),('z',3*sin(a))]; P['spine03']=[('x',10)]
    return P,dict(kin=.3,gul=.5,dis=0),(0,10),0
def isli2(k,i,n):
    t=i/12; P=rahat(k); kr_=1. if int(i) in(5,6,13,14) else 0; g=S(1.1,1.5,t); P['head']=[('z',5*sin(t*3)),('x',2)]
    return P,dict(acik=1.-.6*g,kir=kr_,kkalk=1.,o=.4*(1-g),gul=1.1*g,dis=g,ac=.6*g),(0,0),0
def isaret(k,i,n):
    "gokyuzunu parmakla gosterir, oteki eliyle sevinir"
    P=rahat(k); a=2*pi*i/n; elle(k,P,'R',2.5+.1*sin(a),-2.2-.25*sin(a),1.4,(1,-.4,-.2),(.25,1,.3),(-.9,.1,.4),[.75,-.03,1,1,1]); elle(k,P,'L',2.5+.15*sin(a*2),2.0+.35*sin(a*2),1.7,(1,-.9,-.3),(.55,.7,.45),(-.7,.3,.4),.05); P['head']=[('x',-14),('y',8*sin(a))]; P['spine03']=[('z',2.5*sin(a))]; ky=.06*max(0,sin(a*2)); return P,dict(gul=1.,ac=.6,kkalk=.7,acik=.4),(0,6),ky
LM.C.clear(); LM.C.update(katb=('Han Köylüsü',[('bambu','R')],(860,960),44,lambda k,i:(setattr(k,'bambulu',1),at(k,i,12))[1],8), kat=('Han Köylüsü',[],(860,960),44,lambda k,i:at(k,i,12),12), kzip=('Han Köylüsü',[],(860,960),16,lambda k,i:sicra(k,i,10),10), nzip=('Han Ninesi',[],(760,960),-20,lambda k,i:sicra(k,i,10),10), czip=('Han Çocuğu',[],(600,760),-30,lambda k,i:sicra(k,i,10),10),
 ksev=('Han Köylüsü',[],(860,960),10,lambda k,i:salla(k,i,12),12), nsev=('Han Ninesi',[],(760,960),-10,lambda k,i:salla(k,i+3,12),12), csev=('Han Çocuğu',[],(600,760),-20,lambda k,i:salla(k,i+6,12),12),
 dold=('Simyacı',[],(860,960),30,lambda k,i:doldur(k,i,12),12), syuz=('Simyacı',[],(860,860,'p'),2,lambda k,i:isli2(k,i,24),24), szip=('Simyacı',[],(860,960),20,lambda k,i:sicra(k,i,10),10),
 mc=('Kanocu Çocuk',[],(600,760),0,lambda k,i:salla(k,i,12),12), mg=('Şehir Gezgini',[],(760,960),-10,lambda k,i:isaret(k,i,12),12),
 kiz=('Song Kızı',[],(620,860),24,lambda k,i:isaret(k,i,12),12), fen=('Song Fenercisi',[],(760,960),-22,lambda k,i:isaret(k,i+5,12),12), kizz=('Song Kızı',[],(620,860),20,lambda k,i:sicra(k,i,10),10), fenz=('Song Fenercisi',[],(760,960),-20,lambda k,i:sicra(k,i,10),10))
if __name__=='__main__': bir2(DL_[0],[int(q) for q in DL_[1:]] or None); print('tamam',DL_[0])
