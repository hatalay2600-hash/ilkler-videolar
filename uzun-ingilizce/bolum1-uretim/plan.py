import math
D=dict; s=math.sin
def sm(a,b,x): x=max(0,min(1,(x-a)/(b-a))); return x*x*(3-2*x)
def L(a,b,t): return a+(b-a)*t
def bak4(don,to,bx,ifd,to2=0,el=None):
    def f(t):
        q=D(don=don+1.5*s(t*.9+to),egil=1.2*s(t*1.7+to),bas=(4*s(t*.8+to)+to2*sm(3.2,3.9,t),2*s(t*1.3+to)-3,2*s(t*.7+to)),bak=(bx,-2),ifade=ifd); 
        if el: q['R']=(el[0],D(el[1],dt=el[1].get('dt',0)+1.4*(1-sm(3.0,3.8,t))+.06*s(t*3)))
        return q
    return f
def f1(t): return D(L=('tutyan',D(dt=-1.0+.05*s(t*3),dx=-.35)),don=20,bas=(12,-4+2*s(t*2),0),bak=(8,3),ifade=D(kic=.35,kis=.1))
def f6(t):
    y=sm(.9,2.6,t); tr=.05*s(t*31)*(.3+y); return D(L=('tutyan',D(dt=-1.5+1.7*y+tr,dx=-.2+tr*.5)),don=12-3*y,egil=5*y+1.2*s(t*2),bas=(6+6*y,2+8*y,5*y),bak=(6,-1+5*(1-y)),ifade=D(kin=.35+.5*y,gul=-.2-.3*y,kis=.35*y,ac=.12*y*(1+s(t*5)),dis=.6*(y>.7)))
def f7a(t): y=sm(0,.75,t); return D(L=('tut',D(dt=-.55*y,dx=-1.0,dz=.1+1.35*y,ust=(0,1,.05))),R=('tutasagi',D(dz=-.8)),don=66,egil=6*y,bas=(0,3,0),bak=(0,-2),ifade=D(kic=.6,kin=.2))
def f7b(t): y=sm(.35,1.15,t); return D(R=('tut',D(dt=.25-.55*y,dx=-1.0,dz=-.4+1.75*y,yum=L(.1,.92,sm(1.15,1.4,t)))),L=('sar',{}),don=-66,egil=7*y,bas=(0,3,0),bak=(0,-2),ifade=D(kic=.4,kkalk=.4))
def f8(t): y=sm(.15,1.35,t); n=s(t*2.1); return D(L=('altsar',D(dt=-.9+1.0*y,dx=-.3,dz=.75-.15*y)),R=('altsar',D(dt=-1.2+.9*y,dz=.75-.15*y)),egil=6+29*y+1.1*n,bas=(0,4+11*y+1.5*s(t*1.4),0),don=58,bak=(0,-4*y),ifade=D(kic=.55,kis=.35*y,gul=.1))
def f10(t): w=abs(s(t*6.2)); return D(L=('yumrukon',D(dx=-.70-.30*w,dt=.9,dz=.6)),R=('yumrukon',D(dx=-.70-.30*w,dt=.9-.35*(1-w),dz=.6)),don=-16,egil=8,bas=(-4,9,0),bak=(0,-6),ifade=D(kin=.7*sm(0,.8,t)+.1,gul=-.35))
def f12(t): y=sm(.15,1.7,t); n=s(t*1.5); return D(L=('tutyan',D(dt=-.7+.9*y,dx=-.5)),don=14,egil=4+9*y+1.*n,bas=(4*y,3+20*y+2*n*y,9*y),ifade=D(kir=L(.15,1.,sm(.2,1.1,t)),kic=.3,ac=.10*y),bak=(3,-3))
yr=lambda kol=None:(lambda t:D(yuru=int(round(t*24))%24,don=62,kol=kol or {},ifade=D(gul=-.2,kic=.3)))
A=4*1.02; WB=(1000,900)
C=[D(id='s1',kim='Ateş Taşıyan',sure=1.9,boyut=(1200,900),degis=D(kadraj=.95),f=f1),
D(id='s6',kim='Ateş Taşıyan',sure=3.4,boyut=(1200,900),degis=D(kadraj=.95),f=f6),
D(id='s7a',kay=(.24,0),kim='Ateş Taşıyan',sure=1.75,boyut=(1200,900),degis=D(kadraj=1.25),f=f7a),
D(id='s7b',kay=(-.20,0),kim='Yağmur Kadını',sure=1.75,boyut=(1200,900),degis=D(kadraj=1.25),f=f7b),
D(id='s8',kay=(.10,0),kim='Yağmur Kadını',sure=4.4,boyut=(1200,900),degis=D(kadraj=1.3),esya=[('mesale','L')],f=f8),
D(id='s12',kim='Ateş Dedesi',sure=3.9,boyut=(1200,900),degis=D(kadraj=1.05),esya=[('mesale','L')],f=f12),
D(id='s10',kim='Ateş Çırağı',sure=1.5,boyut=WB,esya=[('tas','L'),('tas','R')],f=f10),
D(id='g1',kim='Ateş Dedesi',sure=4.6,boyut=(690,690),f=bak4(38,.3,8,D(kic=.6,gul=-.2),6)),
D(id='g2',kim='Yağmur Kadını',sure=4.6,boyut=(767,690),f=bak4(24,1.7,8,D(kic=.5,kkalk=.2),4,('avuc',D(dz=.3)))),
D(id='g3',kim='Ateş Çırağı',sure=4.6,boyut=(690,690),f=bak4(-28,3.1,-8,D(kkalk=.6,acik=.25,kic=.3),-6)),
D(id='g4',kim='Kızıl Örgülü',sure=4.6,boyut=(690,690),f=bak4(-40,4.4,-8,D(kin=.35,gul=-.15),-5)),
D(id='sirt',kim='Ateş Taşıyan',sure=1.6,boyut=(1200,900),f=lambda t:D(L=('tutyan',D(dt=-1.3+.05*s(t*4))),don=176+2*s(t),bas=(9*s(t*2.4),0,0))),
D(id='y1',kim='Ateş Taşıyan',kare=12,boydan=True,boyut=(620,900),f=yr(D(L=('tutyan',D(dt=-.9))))),
D(id='y2',kim='Yağmur Kadını',kare=12,boydan=True,boyut=(560,900),f=yr()),
D(id='y3',kim='Ateş Dedesi',kare=12,boydan=True,boyut=(560,900),f=yr()),
D(id='y4',kim='Ateş Çırağı',kare=12,boydan=True,boyut=(560,900),f=yr()),
D(id='y5',kim='Kızıl Örgülü',kare=12,boydan=True,boyut=(620,900),esya=[('mesale','L')],f=yr(D(L=('tutyan',D(dt=-.9))))),
]
for c in C:
    if c['id'][0]=='y': c['_g']=1
# yuruyuste kare araligi 1/12 sn = 2 poz; 12 kare = 1 dongu
