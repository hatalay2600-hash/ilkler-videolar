import sys; A_=sys.argv[1:]; sys.argv=['x']
from paten import *; import paten,os
OUT='/home/claude/kayik/k2'
@es
def keser(e): e.sil(.10,-2.2,2.0,'#7a5030'); e.yassi([(-.25,1.45),(1.35,1.05),(1.5,1.35),(-.1,2.15)],.42,'#8d9298'); e.sil(.19,1.5,1.95,'#4a2f1c')
@es
def kurek(e): e.sil(.10,-6.2,3.0,'#a8763f'); e.yassi([(-.12,-5.6),(.12,-5.6),(.52,-6.6),(.48,-8.4),(.0,-8.9),(-.48,-8.4),(-.52,-6.6)],.12,'#b98a4e')
@es
def kurek2(e): e.sil(.08,-7,7,'#22262e'); [e.yassi([(-.1,s*5.8),(.1,s*5.8),(.55,s*6.8),(.5,s*8.4),(0,s*8.8),(-.4,s*8.2)],.1,'#ffd23a') for s in(1,-1)]
def _avuc(k,q):
    c=k.__dict__.setdefault('_av',{})
    if q not in c:
        j=lambda b,e='head':k.J[B[b+'.'+q][e]]; wr=j('wrist'); K=(j('finger3-1')+j('finger4-1'))/2; f=K-wr; L=np.linalg.norm(f); f/=L; up=j('finger2-1')-j('finger5-1'); up-=f*(up@f); up/=np.linalg.norm(up); fz=getattr(k,'faz',None); k.faz=None; m=k.mat(parmak(k,q,1.))[1]; k.faz=fz; Tj=(m[f'finger3-3.{q}']@np.r_[j('finger3-3','tail'),1])[:3]; n=np.cross(f,up); c[q]=(L,float(np.sign(n@(Tj-K))))
    return c[q]
def cift(k,P,R,d,elL,dirsekL,ters=1):
    """iki elle tutus: sag el R=(x,t,z,dirsek,el,ust); sol el ayni sapin d dm ilerisini tutar"""
    x,t,z,di,el,ust=R; elle(k,P,'R',x,t,z,di,el,ust,.95); nr=lambda v:v/np.linalg.norm(v); eb=getattr(k,'elb',1.22)
    f=nr(np.array([-el[0],el[1],el[2]],float)); u=np.array([-ust[0],ust[1],ust[2]],float); u=nr(u-f*(u@f)); L,s_=_avuc(k,'R'); C=np.array([-x,k.yb-t,z])+eb*(f*(L+.08)+np.cross(f,u)*s_*.27)+u*d
    f2=np.array(elL,float); f2=nr(f2-u*(f2@u)); u2=u*ters; L2,s2=_avuc(k,'L'); h=C-eb*(f2*(L2+.08)+np.cross(f2,u2)*s2*.27); elle(k,P,'L',h[0],k.yb-h[1],h[2],dirsekL,tuple(f2),tuple(u2),.95)
def salla(k,i,n,g=1.):
    P,_=temel(k,int(i*2)); a=2*pi*i/n; w=sin(a*2)
    elle(k,P,'R',2.3+.7*w,-1.6,.7,(1,-.6,.1),(.15*w-.05,1,.1),(-1,.1,.1),0); elle(k,P,'L',2.3-.7*w,-1.6,.7,(1,-.6,.1),(-.15*w-.05,1,.1),(-1,.1,.1),0)
    P['head']=[('z',4*w)]; P['spine03']=[('z',3*w)]; ky=.05*max(0,sin(a*2)); [bacak(P,q,-10*(ky>0),20*(ky>0),2) for q in'LR']
    return P,dict(gul=.8,ac=.7,kkalk=.5),(0,0),ky
def usu(k,i,n):
    P=rahat(k); t=sin(i*2.6)*1.0; [elle(k,P,q,.35,1.7+.15*t,1.7,(1,-.8,.1),(-1,.5,.1),(0,.6,.6),.7) for q in'LR']
    [bacak(P,q,-14+2*t,30,1) for q in'LR']; P['spine03']=[('x',12)]; P['head']=[('y',2.5*t),('x',-6)]; P['clavicle.R']=[('z',-9)]; P['clavicle.L']=[('z',9)]
    return P,dict(gul=-.7,ac=.35,genis=1.,dis=1,kic=.9,kis=.4),(0,0),0
def fikir(k,i,n):
    P,_=temel(k,int(i*2)); t=i/12; b=-16+30*S(.0,.7,t); g=S(.85,1.05,t); P['head']=[('y',b*(1-g)),('x',4*(1-g)-3*g)]
    if g>0: elle(k,P,'R',1.9,.1-.0*g+1.8*(1-g),1.4,(1,-1,-.2),(-.1,1,.25),(-.9,0,.45),[.75,-.03,1,1,1])
    return P,dict(gul=-.1+1.2*g,dis=1 if g>.5 else 0,ac=.2*g,acik=.7*S(.2,.5,t),kkalk=.4+.6*g,kir=kirp(int(i),[9])*.9),(b*.5*(1-g),0),0
def bin(k,i,n,dus_=0):
    """kutugun/kayigin ustunde oturur, dengeyi arar"""
    P=rahat(k); a=2*pi*i/n
    [bacak(P,q,-78,70,16) for q in'LR']; [elle(k,P,q,3.0,1.3+1.5*sin(a+(q=='R')*2.8),.7*cos(a),(1,-.4,-.7),(.9,.15,.35),(0,.3,1),.06) for q in'LR']
    P['spine03']=[('z',9*sin(a)),('x',6*cos(a))]; P['head']=[('z',-8*sin(a))]; return P,dict(acik=.9,kkalk=.8,ac=.6,o=.4,gul=-.2),(0,-4),0
def yont(k,i,n):
    """diz cokup keserle oyar"""
    P=rahat(k); p=i/n; u=S(0,.55,p)-S(.55,.75,p); h=1.0*(p>.72)*(p<.95); bacak(P,'L',-72,88,6,0); bacak(P,'R',-4,104,4,30)
    th=math.radians(20-75*(1-u)); ust=(-.10,cos(th),sin(th)*1.0); t=3.6-4.0*u; z=2.5-1.0*u
    cift(k,P,(.6,t,z,(1,-.5,-.3),(-.4,-.4*(1-u)+.5*u,.9),(0,cos(math.radians(-62+78*u)),-sin(math.radians(-62+78*u)))),-1.25,(-.8,-.1,.7),(1,-.7,-.2))
    P['spine03']=[('x',26-26*u)]; P['spine01']=[('x',8)]; P['head']=[('x',-6+10*u)]; return P,dict(kin=.6,gul=.25,genis=.4,kir=.0,kis=.3*(1-u)),(0,-8),0
def cek(k,i,n,g=1.):
    P=rahat(k); p=i/n; u=.5-.5*cos(2*pi*p); [bacak(P,q,-84,34,9) for q in'LR']; e_=8+16*(1-u); P['spine03']=[('x',e_*.7),('y',-10+20*u)]; P['head']=[('x',-e_*.5),('y',8-16*u)]
    th=math.radians(28-62*u); ust=(-.10,cos(th),sin(th)); y=1.3+.7*sin(2*pi*p); z=2.9-2.0*u
    elle(k,P,'R',.9,y,z,(1,-.3,-.3),(-.5,.1,.9),ust,.95); elle(k,P,'L',.5,y+1.9,z-1.9*sin(th)-.1,(1,-.6,-.3),(-.6,0,.8),ust,.95)
    return P,dict(gul=1.,dis=1,ac=.25,kkalk=.3),(0,0),0
def cek2(k,i,n):
    P=rahat(k); a=2*pi*i/n; c=sin(a); [bacak(P,q,-84,34,9) for q in'LR']; P['spine03']=[('x',6),('y',12*c)]; P['head']=[('y',-9*c)]
    cift(k,P,(1.55,2.3+.75*c,2.7+.35*cos(a),(1,-.7,-.3),(-.1,-.15,1),(-1,-.42*c,.12*cos(a))),3.1,(.1,-.15,1),(1,-.8,-.2),-1)
    return P,dict(gul=1.,dis=1,ac=.3,kkalk=.3),(0,0),0
C=dict(
 salla=('Kayıkçı Kadın',[],(760,960),-150,lambda k,i:salla(k,i,12),12), salyan=('Kayıkçı Kadın',[],(760,960),35,lambda k,i:salla(k,i,12),12), csalla=('Kıyıdaki Çocuk',[],(560,760),8,lambda k,i:salla(k,i,12),12),
 usu=('Kayıkçı Kadın',[],(700,960),28,lambda k,i:usu(k,i,8),8), yuz=('Kayıkçı Kadın',[],(860,860,'p'),4,lambda k,i:fikir(k,i,20),20),
 bin=('Kayıkçı Kadın',[],(860,960),30,lambda k,i:bin(k,i,12),12), yont=('Kayıkçı Kadın',[('keser','R')],(960,960),55,lambda k,i:yont(k,i,12),12),
 cek=('Kayıkçı Kadın',[('kurek','R')],(960,960),58,lambda k,i:cek(k,i,16),16), cbin=('Kıyıdaki Çocuk',[],(560,760),40,lambda k,i:salla(k,i,12)[:1]+(dict(gul=1.,ac=.6,kkalk=.4),(0,0),0),12),
 mcek=('Kanocu Kadın',[('kurek2','R')],(1100,960),42,lambda k,i:cek2(k,i,16),16), mcocuk=('Kanocu Çocuk',[],(560,760),42,lambda k,i:salla(k,i,12)[:1]+(dict(gul=1.,ac=.6,kkalk=.4),(0,0),0),12))
def bir(ad,kar=None):
    kim,ek_,pl,don,fn,n=C[ad]; W,H=pl[:2]; boy=len(pl)==2; t=bul(kim); t['esya']=ek_; k,_=portre(t,W//5,H//5,boy,1,don); os.makedirs(f'{OUT}/{ad}',exist_ok=True)
    if boy: ust=k.uz([0,1.12,0])[1]*k.HH+k.C0[1]-k.yer; kam((0,-14,ust*.05),(0,0,ust*.05),14*36/(ust*.1*1.10)*H/max(W,H)*.86)
    import canli; canli.ciz(k,ad,fn,n,W,H,don,cila,OUT,kar,None if boy else 1.6)
if __name__=='__main__': bir(A_[0],[int(q) for q in A_[1:]] or None); print('tamam',A_[0])
