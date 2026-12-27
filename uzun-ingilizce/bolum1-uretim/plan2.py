from plan import *
def V(a,b,x): return a+(b-a)*x
def vur(t,h=1.9,a=.0): # iki tasi vurma dongusu: 0 acik,1 temas
    p=(t*h+a)%1; return (1-sm(.0,.55,p)) if p<.55 else sm(.55,.80,p)**2
def tasvur(don,egil,if_,h=1.9,dt=1.0,bx=9,dx0=-.62,bak=(0,-6),ek=None):
    def f(t):
        w=vur(t,h); q=D(L=('yumrukon',D(dx=dx0-.42,dt=dt-.20,dz=.65)),R=('yumrukon',D(dx=dx0+.95*(1-w)-.92,dt=dt-1.25*(1-w)-.72,dz=.65+.12*(1-w))),don=don,egil=egil+2.5*w,bas=(2*s(t*1.1),bx+3*w,0),bak=bak,ifade=if_(t) if callable(if_) else if_)
        if ek: q=ek(t,q)
        return q
    return f
def yakin(t): return D(don=8+16*sm(.9,1.7,t)*(1-sm(2.4,3.0,t)),egil=2+3*sm(1.9,3.2,t),bas=(-14+20*sm(.3,1.1,t),2-6*sm(1.9,3.,t),9*sm(2.0,2.6,t)-4*sm(.4,1.,t)),bak=(-6+8*sm(.3,1.,t),0),ifade=D(kkalk=.2+.5*sm(2.,2.6,t),acik=.4*sm(2.,2.6,t),ac=.12*sm(2.2,2.6,t),kin=.25*(1-sm(1.9,2.4,t))))
def dusunen(t):
    y=sm(.1,1.0,t); z=sm(2.1,2.8,t); return D(L=('tut',D(dt=.5-.85*y+.10*s(t*2),dx=-.35,el=(-.35*(1-.9*z),.3*z,.8),ust=(.5*s(t*1.7),1,.05))),R=('cene',{}) if t>1.75 else {} ,don=14+4*s(t*.7),egil=3+2*y,bas=(8*y,7*y-3*z,-7*z),bak=(8*y,-7*y),ifade=D(kin=.35*(1-z),kisol=.9*z,kkalk=.35*z,gul=.35*z))
def dus2(t):
    q=dusunen(t); 
    if not q['R']: q.pop('R')
    return q
def goster(don,if_,sall=0): return lambda t: D(R=('tut',D(dt=-.95-.12*sm(0,.25,t)+.02*s(t*8),dx=-.55,dz=.25,el=(-.15,.1,.9),ust=(0,1,.05))),L=('bel',{}) if sall==1 else ('sar',{}),don=don,egil=0,bas=(4*s(t*3),-2,3*s(t*2.2)),bak=(-3,2),ifade=if_)
def yaz(t): z=sm(.55,.95,t); return D(R=('tut',D(dt=-.95,dx=-.55,dz=.25,el=(-.15,.1,.9),ust=(0,1,.05))),L=('avucyan',D(dt=1.2-1.2*z)),don=4,bas=(-8+6*z,2,10*z),bak=(-8*(1-z),2),ifade=D(kisol=.9*z,kkalk=.3+.4*z,gul=-.25*z,kir=0,kic=.2))
def uyku(t): y=sm(.35,1.6,t); n=s(t*1.8); return D(L=('tutyan',D(dt=-.7+1.0*y,dx=-.45)),don=12,egil=3+10*y+n,bas=(4*y,2+22*y-7*sm(.75,.95,t)*(1-sm(1.0,1.25,t)),-9*y),ifade=D(kir=V(.1,1.,sm(.25,1.0,t))*(1-.6*sm(.75,.9,t)*(1-sm(1.0,1.15,t))),kic=.3,ac=.12*y),bak=(3,-3))
def suclu(t): return D(don=4+3*s(t*3),egil=5,bas=(16*s(t*2.6),7,0),bak=(12*s(t*2.6),-5),L=('sar',{}),R=('sar',{}),ifade=D(kic=.95,gul=-.35,ter=1))
def donuk(don,to,bx): return lambda t: D(don=don+V(26,0,sm(0,.55,t))*(1 if don>0 else -1)*-1+1.*s(t*2+to),bas=(bx*sm(.1,.6,t),-3,0),egil=0,R=('kavusa',{}),L=('kavus',{}),ifade=D(kin=.4))
kiz=lambda t:D(kin=.95,gul=-.55,kis=.2,dis=.5*(vur(t)>.8))
def koku(t):
    a=sm(.15,.7,t); b=sm(1.7,2.35,t); c=sm(2.75,3.0,t); return D(L=('tut',D(dt=.2-.55*a-1.15*b+.45*c+.06*s(t*6)*(1-b),dx=-.35-.95*b+.25*c,dz=.1-.15*b,el=(-.35,.15+.4*b,.7))),don=12,egil=2-5*c,bas=(10*a-4*c,6*a-4*b-9*c,5*b-12*c),bak=(8*(1-c),-6*(1-c)),ifade=D(kin=.25*a*(1-b)+.75*c,kir=.9*c,kis=.3*b,gul=-.75*c,kkalk=.3*a*(1-b)))
def sas(t): y=sm(.05,.3,t); return D(don=12,egil=V(7,-5,y),bas=(0,V(9,-5,y),0),bak=(0,-5),L=('yumrukon',D(dx=-.55+.3*y,dt=.9-.2*y,dz=.6)),R=('yumrukon',D(dx=-.6+.5*y,dt=.8-.3*y,dz=.6)),ifade=D(acik=1.*y,kkalk=1.*y,ac=.5*y,o=.4*y,kir=0))
def hayal(t): y=sm(.1,.6,t); return D(don=8,egil=6+4*y,bas=(5*y,8+9*y,7*y),bak=(0,-8),L=('yumrukon',D(dx=-.4,dt=1.2,dz=.6)),R=('yumrukon',D(dx=-.1,dt=1.2,dz=.6)),ifade=D(kic=.8*y,kis=.3*y,gul=-.6*y,kir=.5*y))
def sevin(t): y=sm(.0,.35,t); return D(don=6,egil=10-4*y,bas=(0,10-5*y,0),bak=(0,-7),L=('avuc',D(dt=.9-.4*y,dx=-.3)),R=('avuc',D(dt=.9-.4*y,dx=-.3)),ifade=D(gul=1.1*y,ac=.6*y,acik=.7*y,kkalk=.8*y))
def cakmak(t):
    a=sm(.1,.8,t); g=sm(2.3,2.8,t); return D(L=('tut',D(dt=.45-1.0*a+.03*s(t*4),dx=-.45,dz=.35*a,el=(-.45,.3,.75),yum=V(.92,.45,a))),R=('bel',{}),don=16-8*g,egil=2,bas=(10*a-9*g,6*a-7*g,-6*g),bak=(9*(1-g),-6*(1-g)),ifade=D(gul=.25+.65*g,kisol=.8*g,kkalk=.25*g,kis=.15*g))
P=[('pirit','L'),('tas','R')]; T2=[('tas','L'),('tas','R')]; O=(900,720); BY=(1000,750)
yr2=lambda kol=None,don=62:(lambda t:D(yuru=int(round(t*24))%24,don=don,kol=kol or {},ifade=D(gul=-.1)))
C=[D(id='h1',kim='Turkana Kaşifi',sure=2.0,boyut=BY,esya=T2,f=tasvur(-14,10,D(kin=.5,ac=.08))),
D(id='h2',kim='Turkana Yoldaşı',sure=2.2,boyut=BY,degis=D(kadraj=.80),f=yakin),
D(id='h3',kim='Turkana Kaşifi',sure=2.0,boyut=BY,degis=D(kadraj=.62),kay=(0,-.24),esya=T2,f=tasvur(-6,8,D(),h=1.0,dt=1.0)),
D(id='w1',kim='Turkana Kaşifi',kare=12,boydan=True,boyut=(420,630),f=yr2()),
D(id='w2',kim='Turkana Yoldaşı',kare=12,boydan=True,boyut=(420,630),f=yr2()),
D(id='i1',kim='İnatçı Usta',sure=4.2,boyut=BY,esya=[('tas','L')],f=dus2),
D(id='e1',kim='İnatçı Usta',sure=1.3,boyut=BY,esya=[('elbalta','R')],f=goster(6,D(gul=.7,dis=1))),
D(id='e2',kim='Usta Kadın',sure=1.3,boyut=BY,esya=[('elbalta','R')],f=goster(6,D(gul=.8))),
D(id='e3',kim='Ateş Taşıyan',sure=1.3,boyut=BY,esya=[('elbalta','R')],f=goster(6,D(kin=.3,gul=.3))),
D(id='e4',kim='Sarı Sakal',sure=1.3,boyut=BY,esya=[('elbalta','R')],f=goster(6,D(gul=1.,ac=.3))),
D(id='e5',kim='Yazılımcı',sure=1.9,boyut=BY,esya=[('elbalta','R')],f=yaz),
D(id='u1',kim='Ateş Çırağı',sure=2.2,boyut=BY,esya=[('mesale','L')],f=uyku),
D(id='n0',kim='Ateş Çırağı',sure=1.5,boyut=BY,f=suclu),
D(id='n1',kim='Ateş Dedesi',sure=1.5,boyut=(690,690),f=donuk(150,.3,-10)),
D(id='n2',kim='Yağmur Kadını',sure=1.5,boyut=(690,690),f=donuk(158,1.3,-8)),
D(id='n3',kim='Kızıl Örgülü',sure=1.5,boyut=(690,690),f=donuk(-158,2.3,8)),
D(id='n4',kim='Ateş Taşıyan',sure=1.5,boyut=(690,690),esya=False,f=donuk(-150,3.3,10)),
D(id='s4',kim='Ateş Çırağı',sure=3.2,boyut=BY,esya=T2,f=tasvur(-12,8,kiz,h=2.1)),
D(id='s5b',kim='Ateş Çırağı',sure=3.8,boyut=BY,esya=[('pirit','L')],f=koku),
D(id='s6b',kim='Ateş Çırağı',sure=2.0,boyut=BY,degis=D(kadraj=.62),kay=(0,-.24),esya=P,f=tasvur(-6,8,D(),h=1.0,dt=1.0)),
D(id='s7',kim='Ateş Çırağı',sure=2.1,boyut=BY,esya=P,f=sas),
D(id='s8b',kim='Ateş Çırağı',sure=1.1,boyut=BY,esya=P,f=hayal),
D(id='s9',kim='Ateş Çırağı',sure=1.1,boyut=BY,f=sevin),
D(id='w3',kim='Yağmur Kadını',kare=12,boydan=True,boyut=(420,630),esya=[('pirit','L')],f=yr2(D(L=('tut',D(dt=.2,dx=-.3))))),
D(id='c1',kim='Yağmur Kadını',sure=4.2,boyut=BY,esya=[('pirit','L')],f=cakmak)]
