import sys; AL_=sys.argv[1:]; sys.argv=['x']
from kayik import *; import os
OUT='/home/claude/lamba/k'; from hareket import yuru as YR
@es
def dizgin(e): e.yol([[0,0,0],[.1,-.3,2],[.2,-1.4,5],[.2,-2.2,8]],.05,'#3a2418',6)
def yur(k,i,n,hz=dict(gul=.5)):
    r=YR(k,i*24/n,24) if 0 else YR(k,int(round(i*24/n))%24,24); return r['P'],dict(hz),(0,0),r['kay']
def urk(k,i,n):
    """adim atar, araba gecince geri sicrar"""
    t=i/12; P=rahat(k); g=S(.35,.55,t); bacak(P,'L',-34*(1-g)+8*g,20*(1-g)+14*g,2); bacak(P,'R',10*(1-g)-14*g,10+12*g,2); w=sin(i*1.9)
    [elle(k,P,q,1.6+.9*g,2.9-2.2*g+.3*w*g,1.2+.4*g,(1,-.7,-.4),(.3,.9*g+.1,.5),(-.4,.3,.6),.1) for q in'LR']; P['spine03']=[('x',10*(1-g)-13*g)]; P['head']=[('x',-8*g),('y',14*g)]
    return P,dict(acik=1.*g,kkalk=1.*g,ac=.8*g,o=.5*g,gul=-.2),(0,0),.05*sin(pi*s01(.35,.6,t))
def kol_cek(k,i,n):
    """polis kolu ceker"""
    p=i/n; u=.5-.5*cos(2*pi*p) if n>14 else S(.15,.6,p); P=rahat(k); bacak(P,'L',-12,12,5); bacak(P,'R',8,10,5); elle(k,P,'R',1.2,1.1+2.6*u,2.7-.2*u,(1,-.6,-.2),(-.2,.1,1),(0,1,.1),.95); elle(k,P,'L',1.9,4.2,.2,(1,.1,-.7),(-.7,-.6,.35),(.3,.1,-1),.35); P['spine03']=[('x',4+9*u)]; P['head']=[('x',-10+4*u)]
    return P,dict(kin=.3,gul=.3+.5*u),(0,3),0
def kokla(k,i,n):
    t=i/12; P=rahat(k); w=max(0,sin(2*pi*1.6*t)); g=S(.1,.5,t); elle(k,P,'R',2.0,2.8,1.0,(1,-.6,-.5),(.3,-.2,.8),(0,1,0),.3); P['spine03']=[('x',14*g)]; P['head']=[('x',-8*g-5*w),('y',12*sin(t*2.2))]
    return P,dict(kin=.7*g,kisol=.9*g,kis=.25,gul=-.45,kir=.6*(w>.8)),(5*sin(t*2.2),-3),0
def kac(k,i,n):
    t=i/12; P=rahat(k); g=S(0,.18,t); a=2*pi*2.4*t
    for q,sg in(('L',1),('R',-1)): bacak(P,q,-26+44*sin(a+(sg<0)*pi),44+30*cos(a+(sg<0)*pi),3); elle(k,P,q,2.0,-.3+.5*sin(a+sg),.9,(1,-.5,.1),(0,1,.15),(-.8,.1,.3),.1)
    P['spine03']=[('x',16*g)]; P['head']=[('x',-12),('y',-10)]; return P,dict(acik=1.,kkalk=1.,ac=.9,genis=.5,gul=-.4),(0,0),.05*abs(sin(a))
def otur_(k,i,n):
    P=rahat(k); a=2*pi*i/n; [bacak(P,q,-80,66,8) for q in'LR']; [elle(k,P,q,.8,3.2+.12*sin(a+(q=='R')),2.3,(1,-.5,-.3),(-.3,.05,1),(0,1,.1),.95) for q in'LR']; P['spine03']=[('x',5+2*sin(a))]; P['head']=[('x',-4)]; return P,dict(kin=.2,gul=.1),(0,0),0
def isle(k,i,n):
    "fikir: govde kolu acip saskin, is"
    P=rahat(k); a=2*pi*i/n; [bacak(P,q,-6,8,9) for q in'LR']; [elle(k,P,q,2.3,4.3+1.2*sin(a+(q=='R')*pi),1.3,(1,-.5,-.2),(.4*(1 if q=='L' else -1),1,.3),(0,0,-1),.05) for q in'LR']; P['head']=[('z',7*sin(a)),('x',-4)]
    return P,dict(kin=.4,kkalk=.4,ac=.55,acik=.6,gul=-.5),(0,0),0
def isli(k,i,n):
    t=i/12; P=rahat(k); kr=1. if (i%11) in(8,9) else 0; P['head']=[('z',5*sin(t*2)),('x',2*sin(t*3))]
    return P,dict(acik=1.-.2*kr,kir=kr,kkalk=1.,o=.45,gul=-.2),(0,0),0
def bakis(k,i,n):
    "kaldirimda bekler, sagina soluna bakar"
    t=i/12; P=rahat(k); bacak(P,'L',-3,4,5); bacak(P,'R',2,4,5); P['head']=[('y',34*sin(2*pi*i/n)),('x',2)]; elle(k,P,'R',1.5,2.6,1.6,(1,-.5,-.3),(0,.3,1),(0,1,0),.5); P['spine03']=[('x',2)]
    return P,dict(kkalk=.6,acik=.4,gul=-.35,o=.2),(10*sin(2*pi*i/n),0),0
def sevin(k,i,n): return salla(k,i,n)
C=dict(
 polel=('Viktorya Polisi',[],(860,960),4,lambda k,i:salla(k,i,12),12), isli=('Viktorya Polisi',[],(860,860,'p'),0,lambda k,i:isli(k,i,24),24), hbekle=('Viktorya Hanımı',[],(700,960),14,lambda k,i:bakis(k,i,16),16), cbekle=('Gazeteci Çocuk',[],(560,760),-10,lambda k,i:bakis(k,i+8,16),16),
 polkol=('Viktorya Polisi',[],(860,960),42,lambda k,i:kol_cek(k,i,14),14), koku=('Viktorya Polisi',[],(860,860,'p'),10,lambda k,i:kokla(k,i,24),24), polkok=('Viktorya Polisi',[],(860,960),30,lambda k,i:kokla(k,i,24),24), kac=('Viktorya Polisi',[],(860,960),62,lambda k,i:kac(k,i,16),16),
 muhfikir=('Demiryolu Mühendisi',[],(860,860,'p'),4,lambda k,i:fikir(k,i,20),20), urk=('Demiryolu Mühendisi',[],(860,960),50,lambda k,i:urk(k,i,18),18), muhyuru=('Demiryolu Mühendisi',[],(700,960),66,lambda k,i:yur(k,i,14),14), muhsev=('Demiryolu Mühendisi',[],(760,960),20,lambda k,i:salla(k,i,12),12),
 hanim=('Viktorya Hanımı',[],(760,960),66,lambda k,i:yur(k,i,14),14), cocuk=('Gazeteci Çocuk',[],(560,760),66,lambda k,i:yur(k,i,14,dict(gul=1.,dis=1,ac=.2)),14), surucu=('Arabacı',[('dizgin','R')],(1000,960),66,lambda k,i:otur_(k,i,8),8),
 b1=('Şehir Gezgini',None,(760,960),66,lambda k,i:yur(k,i,14),14), b2=('Koşucu',None,(700,960),66,lambda k,i:yur(k,i,14),14), b3=('Kitap Kurdu',[],(700,960),66,lambda k,i:yur(k,i,14),14), b4=('Kanocu Çocuk',[],(560,760),66,lambda k,i:yur(k,i,14,dict(gul=1.,dis=1,ac=.2)),14))
def bir2(ad,kar=None):
    kim,ek_,pl,don,fn,n=C[ad]; W,H=pl[:2]; boy=len(pl)==2; t=bul(kim)
    if ek_ is not None: t['esya']=ek_
    k,_=portre(t,W//5,H//5,boy,1,don); os.makedirs(f'{OUT}/{ad}',exist_ok=True)
    if boy: ust=k.uz([0,1.12,0])[1]*k.HH+k.C0[1]-k.yer; kam((0,-14,ust*.053),(0,0,ust*.053),14*36/(ust*.1*1.10)*H/max(W,H)*.80)
    for i in (kar if kar is not None else range(n)):
        y=f'{OUT}/{ad}/{i:03d}.png'
        if os.path.exists(y) and kar is None: continue
        P,yz,bak,ky=fn(k,i); k.koy(don=don,P=P,yuz={},bak=(0,0),kay=ky); cv2.imwrite(y,cila(k,yz,bak,W,H))
if __name__=='__main__': bir2(AL_[0],[int(q) for q in AL_[1:]] or None)
