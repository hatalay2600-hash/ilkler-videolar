from tip2 import *
from hareket import *
UV='uv'
# ================= esya
class E:
    def __init__(s,k,q,kem=None,c=None,cer=None):
        s.k,s.q=k,q
        if kem is None:
            j=lambda b,e='head':k.J[B[b+'.'+q][e]]; wr=j('wrist'); K=(j('finger3-1')+j('finger4-1'))/2; f=K-wr; f/=np.linalg.norm(f); up=j('finger2-1')-j('finger5-1'); up-=f*(up@f); up/=np.linalg.norm(up); _,m=k.mat(parmak(k,q,1.)); tj=j('finger3-3','tail'); Tj=(m[f'finger3-3.{q}']@np.r_[tj,1])[:3]; n=np.cross(f,up); n*=np.sign(n@(Tj-K)); s.c=K+n*.27+f*.08; s.M=np.stack([f,up,n],1); s.kem='wrist.'+q
        else: s.c=np.array(c,float); s.M=np.eye(3) if cer is None else np.array(cer,float).T; s.kem=kem
        s.no=60
    def yer(s,P): return s.c+np.asarray(P,float)@s.M.T
    def koy(s,P,Q,renk,sub=0,sol=0): s.no+=2; s.k.ek('esya',s.yer(P),Q,renk,s.no,s.kem,sub,sol)
    def rev(s,prof,renk,c=(0,0,0),ek='y',n=20,en=(1,1),sub=0):
        P=[]; 
        for r,y in prof:
            for i in range(n): a=2*pi*i/n; q=(r*en[0]*cos(a),y,r*en[1]*sin(a)); q={'y':q,'x':(y,q[0],q[2]),'z':(q[0],q[2],y)}[ek]; P.append([q[0]+c[0],q[1]+c[1],q[2]+c[2]])
        s.koy(P,[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(len(prof)-1) for i in range(n)],renk,sub)
    def sil(s,r,y0,y1,renk,c=(0,0,0),ek='y',**k): s.rev([(0,y0),(r,y0),(r,y1),(0,y1)],renk,c,ek,**k)
    def kutu(s,a,b,d,renk,c=(0,0,0)):
        P=[[x*a/2+c[0],y*b/2+c[1],z*d/2+c[2]] for x in(-1,1) for y in(-1,1) for z in(-1,1)]; s.koy(P,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],renk)
    def yassi(s,poly,d,renk,z=0):
        n=len(poly); P=[[x,y,z+d/2] for x,y in poly]+[[x,y,z-d/2] for x,y in poly]; s.koy(P,[list(range(n)),list(range(n,2*n))[::-1]]+[[i,(i+1)%n,n+(i+1)%n,n+i][::-1] for i in range(n)],renk)
    def yol(s,pts,r,renk,n=8):
        pts=np.array(pts,float); P=[]; m=len(pts); r=np.broadcast_to(r,m)
        for i in range(m): t=pts[min(i+1,m-1)]-pts[max(i-1,0)]; t/=np.linalg.norm(t); a=np.cross(t,[.13,.2,1]); a/=np.linalg.norm(a); b=np.cross(t,a); P+=[pts[i]+(a*cos(2*pi*j/n)+b*sin(2*pi*j/n))*r[i] for j in range(n)]
        s.koy(P,[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(m-1) for j in range(n)]+[list(range(n)),[(m-1)*n+j for j in range(n)][::-1]],renk)
    def top(s,r,c,renk,ol=(1,1,1),n=14): s.rev([(r*sin(pi*j/10),-r*cos(pi*j/10)*ol[1]) for j in range(11)],renk,c,'y',n,(ol[0],ol[2]))
AH,BR,DM,KA='#8a5c36','#c98a3a','#aab2ba','#efe3c6'
ES={}
def es(f): ES[f.__name__]=f; return f
@es
def mizrak(e,u=BR,tuy=True):
    e.sil(.07,-4.5,3.4,AH); e.yassi([(-.10,3.2),(.10,3.2),(.27,3.75),(.0,4.9),(-.27,3.75)],.10,u); e.yassi([(-.02,3.3),(.02,3.3),(.02,4.7),(-.02,4.7)],.13,koy_(u,.75))
    for y in(2.9,3.05,3.2): e.sil(.11,y,y+.10,'#5a3a24')
    if tuy: [e.yassi([(x,2.9),(x+.10,2.5),(x+.04,2.0),(x-.06,2.45)],.03,'#eee6d6') for x in(.10,-.22)]
@es
def balta(e,u=BR,cift=False):
    e.sil(.08,-2.2,2.5,AH); p=[(.05,1.55),(.45,1.45),(1.05,.95),(1.22,1.8),(1.05,2.6),(.45,2.15),(.05,2.1)]; e.yassi(p,.13,u); e.yassi([(1.0,1.02),(1.05,.95),(1.22,1.8),(1.05,2.6),(1.0,2.5),(1.10,1.8)],.15,np.clip(hx(u)*1.25,0,1)); e.yassi([(-x,y) for x,y in p] if cift else [(-.05,1.6),(-.38,1.65),(-.38,2.0),(-.05,2.05)],.13,u)
@es
def cekic(e,u='#6a6e74'): e.sil(.08,-1.3,1.9,AH); e.kutu(1.15,.55,.52,u,(0,1.9,0)); e.kutu(.12,.62,.60,koy_(u,.8),(-.5,1.9,0)); e.kutu(.12,.62,.60,koy_(u,.8),(.5,1.9,0))
@es
def kazma(e,u=BR): 
    e.sil(.08,-2.6,2.3,AH); x=np.linspace(-1.7,1.7,17); e.yassi([(a,2.35-.22*a*a+.0) for a in x]+[(a,2.05-.22*a*a+.24*(abs(a)/1.7)**2) for a in x[::-1]],.2,u); e.kutu(.36,.50,.30,koy_(u,.8),(0,2.2,0))
@es
def orak(e,u=BR): 
    e.sil(.09,-.9,.55,AH); a=np.linspace(-1.35,2.35,24); e.yassi([(.95+1.0*cos(q+pi-.2)*-1*-1,1.25+1.0*sin(q+pi-.2)*-1) for q in -a+.2]+[(.95+(.62+.36*(i/23)**.5*0+.36*(1-i/23)**1.2*0+.30*(i==0 or i==23))*cos(q+pi-.2),1.25-(.72)*sin(q+pi-.2)) for i,q in enumerate((-a+.2)[::-1])],.07,u)
@es
def asa(e,renk=AH,uc='#7fd0c0',top=True):
    e.yol([[.0,-4.6,0],[.04,-2,0],[-.03,0,0],[.04,2,0],[0,3.4,0]],[.09,.10,.10,.10,.12],renk); 
    if top:
        for sg in(1,-1): e.yol([[0,3.3,0],[sg*.42,3.7,0],[sg*.40,4.25,0],[sg*.12,4.55,0]],[.11,.10,.08,.03],renk)
        e.rev([(0,-.35),(.2,0),(0,.35)],uc,(0,3.95,0),n=6)
@es
def baston(e): e.sil(.06,-4.5,.2,'#3a2820'); e.yol([[0,.15,0],[0,.35,0],[-.25,.45,0],[-.6,.36,0]],[.10,.12,.11,.09],'#c9963e')
@es
def tomar(e): e.sil(.24,-1.0,1.0,KA); e.sil(.26,-.75,-.6,'#b8433a'); [e.sil(.09,a,b,AH) for a,b in((-1.3,-1.0),(1.0,1.3))]; [e.top(.13,(0,y,0),AH) for y in(-1.3,1.3)]
@es
def harita(e): 
    x=np.linspace(-.4,2.4,15); P=[[a,y,.12*sin(a*2.4)] for y in(-.9,1.1) for a in x]; e.koy(P,[[i,i+1,16+i,15+i] for i in range(14)],KA,0,.03); [e.sil(.17,-1.0,1.2,koy_(KA,.92),(a,0,0)) for a in(-.45,2.45)]
    for q in([[.1,.5],[.6,.7],[1.1,.4],[1.6,.6],[2.0,.3]],[[.3,-.2],[.8,-.1],[1.2,-.5],[1.8,-.3]]): e.yol([[a,b,.12*sin(a*2.4)+.04] for a,b in q],.022,'#8a6a40',5)
@es
def kalem(e,u='#3a2a22'): e.yol([[.25,-.55,.1],[-.1,1.1,-.1]],[.02,.05],u)
@es
def kitap(e,renk='#8a3a34',n=1,ac=False):
    if ac:
        for sg in(1,-1): P=[[sg*x*.98,y,.10*sin(x*2.6)+.12*x] for y in(-.75,.85) for x in np.linspace(0,1.25,8)]; Q=[[i,i+1,9+i,8+i] for i in range(7)]; e.koy(np.array(P)+[0,.38,.08],Q,'#f4ecd8',0,.10); e.koy(np.array(P)*[1.06,1.0,1]+[0,.30,.22],Q,renk,0,.05); e.koy(np.array(P)*[.5,.08,1]+[sg*.3,.6,.27],Q,koy_(renk,1.5),0,.03)
        return
    for i in range(n): r=[renk,'#3f6a5c','#c08a3e','#3d5578','#7a4a68'][i%5]; y=.42*i; dx=.08*sin(i*2.3); e.kutu(1.9,.36,1.35,r,(dx+.3,y,.35)); e.kutu(1.82,.24,1.37,'#f1e8d2',(dx+.36,y,.36))
@es
def defter(e,renk='#8a3a34'): e.kutu(1.45,1.95,.30,renk,(.35,.25,.10)); e.kutu(1.38,1.86,.20,'#f1e8d2',(.41,.25,.10)); e.kutu(.9,.10,.33,koy_(renk,1.5),(.35,.75,.10)); e.kutu(.9,.10,.33,koy_(renk,1.5),(.35,.55,.10))
@es
def kupa(e,renk='#f2eee4',ic_='#4a2a18'): e.rev([(0,-.45),(.34,-.45),(.40,.45),(.36,.45),(.35,.34),(0,.34)],renk,(.42,.1,.05)); e.sil(.35,.34,.37,ic_,(.42,.1,.05)); e.yol([[.05,.35,.05],[-.18,.25,.05],[-.18,-.1,.05],[.08,-.25,.05]],.055,renk)
@es
def fincan(e,renk='#f6f2e8'): e.rev([(0,-.28),(.22,-.28),(.44,.18),(.40,.18),(.2,-.1)],renk,(.45,.2,.05)); e.sil(.38,.09,.12,'#5a3420',(.45,.2,.05)); e.rev([(0,-.33),(.6,-.24),(.6,-.21),(0,-.29)],renk,(.45,.2,.05))
@es
def surahi(e,renk='#b9c1c9'): e.rev([(0,-.6),(.42,-.6),(.45,-.2),(.32,.45),(.36,.6),(.30,.5),(.28,.4)],renk,(.42,.1,.05)); e.yol([[.05,.5,.05],[-.12,.3,.05],[-.1,-.2,.05],[.05,-.4,.05]],.05,renk)
@es
def bardak(e): e.rev([(0,-.5),(.27,-.5),(.34,.5),(.31,.5),(.25,-.4)],'#cfe6ee',(.25,.15,.0)); e.yassi([(-.1,-.2),(.55,-.35),(.6,.35),(-.05,.45)],.05,'#f4f0e4',.32)
@es
def tup(e,s1='#7ee05a'): e.rev([(0,-.75),(.10,-.72),(.155,-.6),(.155,.95),(.19,.98),(.19,1.05),(.13,1.05)],'#d6eef2',(0,.3,.0)); e.rev([(0,-.70),(.125,-.6),(.158,-.58),(.158,.15),(0,.15)],s1,(0,.3,.0)); [e.top(r,(x,y,0),s1) for r,x,y in((.07,.05,1.6),(.05,-.10,1.85),(.09,.12,2.05))]
@es
def erlen(e,s1='#6fdc4e'): e.rev([(0,-.95),(.68,-.95),(.74,-.85),(.17,.35),(.17,.85),(.23,.9),(.23,.98),(.12,.98)],'#d6eef2',(0,-.45,0)); e.rev([(0,-.92),(.70,-.92),(.745,-.84),(.44,-.20),(0,-.20)],s1,(0,-.45,0)); [e.top(r,(x,y,0),s1) for r,x,y in((.10,.1,.9),(.07,-.15,1.2),(.12,.18,1.45))]
@es
def buyutec(e): 
    e.sil(.08,-.7,.55,'#5a3a24'); a=np.linspace(0,2*pi,29); e.yol([[.62*sin(q),1.2-.62*cos(q),0] for q in a],.075,'#b98a3a'); e.sil(.58,-.02,.02,'#cfe8f0',(0,1.2,0),'z',n=28); e.yassi([(-.3,1.3),(-.15,1.55),(.05,1.6),(-.2,1.2)],.02,'#ffffff',.05)
@es
def kilic(e,u='#c9d2da',kab='#d8a93a',boy=5.2,yon=1):
    y=yon; e.sil(.085,-.5,.45,'#5a3424'); e.top(.14,(0,-.55*y,0),kab); e.kutu(1.25,.16,.22,kab,(0,.52*y,0)); e.yassi([(-.19,.6*y),(.19,.6*y),(.17,(boy-.6)*y),(0,boy*y),(-.17,(boy-.6)*y)],.09,u); e.yassi([(-.03,.6*y),(.03,.6*y),(.03,(boy-.9)*y),(-.03,(boy-.9)*y)],.12,koy_(u,.82))
@es
def kisakilic(e,u=BR,yon=1): kilic(e,u,'#7a4a28',2.9,yon)
@es
def katana(e,yon=1): y=yon; e.sil(.085,-1.1,.5,'#2c2a34'); [e.sil(.092,q,q+.07,'#d8d2c4') for q in np.arange(-1,.4,.28)]; e.sil(.28,.5,.58,'#c9963e',n=20); a=np.linspace(.6,5.2,14); e.yassi([(-.10+.035*(q-1)**2*.4,q*y) for q in a]+[(.10+.035*(q-1)**2*.4-(.18 if q>5 else 0),q*y) for q in a[::-1]],.06,'#cfd8e0')
@es
def sprey(e,renk='#e8478c'): e.sil(.27,-.8,.75,'#d8dde2'); e.sil(.275,-.55,.45,renk); e.sil(.278,-.2,.05,'#35b6c9'); e.rev([(.27,.75),(.12,.92),(.12,1.0),(0,1.0)],'#aab2ba'); e.kutu(.14,.16,.14,'#f4f4f4',(0,1.08,0))
@es
def telefon(e,arka=True): e.kutu(.80,1.65,.11,'#262a33',(.12,.45,.0)); e.kutu(.72,1.52,.13,'#3c4656' if arka else '#8fd6ee',(.12,.45,.0)); (e.kutu(.30,.36,.16,'#1a1d24',(-.08,1.0,0)),e.sil(.08,-.09,.09,'#6f8aa0',(-.14,1.08,0),'z'),e.sil(.08,-.09,.09,'#6f8aa0',(.0,.95,0),'z')) if arka else None
@es
def tripod(e): 
    e.sil(.12,-.9,.5,'#23262e'); e.sil(.18,.5,.75,'#3a3f4a'); e.kutu(1.75,.88,.12,'#2a2e38',(0,1.3,0)); e.kutu(1.66,.80,.13,'#4a5a70',(0,1.3,0)); e.kutu(.34,.34,.17,'#1a1d24',(-.6,1.48,0)); e.kutu(.16,.98,.2,'#23262e',(.25,1.25,0))
@es
def tablet(e): e.kutu(2.3,1.6,.12,'#23262e',(.9,.5,0)); e.kutu(2.1,1.42,.14,'#7fd4ee',(.9,.5,0)); [e.kutu(l,.07,.16,'#2f6f90',(.2+l/2,.95-.2*i,0)) for i,l in enumerate((1.3,.9,1.5,.7))]
@es
def kagit(e): e.kutu(1.5,1.9,.03,'#f6f2e6',(.5,.45,.0)); e.kutu(1.5,1.9,.03,'#e8e2d2',(.6,.38,-.05)); [e.kutu(1.1 if i%3 else .7,.05,.05,'#8a8f98',(.5,1.15-.2*i,0)) for i in range(7)]
@es
def kart(e,n=4):
    for i in range(n): 
        a=math.radians(-28+56*i/(n-1)); R=np.array([[cos(a),sin(a)],[-sin(a),cos(a)]]); f=lambda x,y:tuple(np.array([0,-.1])+R@np.array([x,y])); e.yassi([f(-.36,.3),(f(.36,.3)),(f(.36,1.4)),(f(-.36,1.4))],.02,'#faf6ea',.05*i); rk='#c8313a' if i%2 else '#23262e'; e.yassi([f(0,1.10),f(.15,.88),f(0,.62),f(-.15,.88)],.03,rk,.05*i+.005)
@es
def ingiliz(e,u='#9aa4ae'): e.kutu(.22,2.0,.12,u,(0,.6,0)); a=np.linspace(.75,2*pi-.75,18); e.yassi([(.42*sin(q),1.75+.42*cos(q)) for q in a]+[(-.10,1.95),(-.14,1.65),(.14,1.65),(.10,1.95)],.16,u)
@es
def saat(e): 
    e.sil(.50,-.07,.07,'#d8a93a',(0,.62,0),'z',n=28); e.sil(.42,-.085,.085,'#faf4e2',(0,.62,0),'z',n=28); [e.kutu(.03,.09,.19,'#3a2a22',(.34*sin(q),.62+.34*cos(q),0)) for q in np.linspace(0,2*pi,12,endpoint=False)]; e.kutu(.035,.30,.20,'#23262e',(0,.74,0)); e.yassi([(0,.60),(.22,.70),(.21,.73),(0,.65)],.20,'#23262e'); e.sil(.08,1.1,1.25,'#d8a93a'); e.yol([[.09*sin(i*1.3),.0-.25*i,.06] for i in range(9)],.035,'#d8a93a',6)
@es
def gozetle(e): e.sil(.16,-.9,.2,'#c9963e',ek='x'); e.sil(.21,.2,1.2,'#7a4a2c',ek='x')
@es
def flut(e): e.rev([(0,-1.6),(.13,-1.6),(.10,-1.4),(.10,1.5),(.13,1.7),(0,1.7)],'#efe4c8'); [e.sil(.03,-.115,.115,'#5a4030',(0,q,0),'z') for q in np.arange(-.9,1.2,.35)]
@es
def demet(e,renk='#6f8a3e',cic='#a08ac0'):
    r=np.random.default_rng(2)
    for i in range(13):
        a=(i-6)/6; x,y=a*1.0+r.normal(0,.05),1.9-.5*a*a+r.normal(0,.15); z=r.normal(0,.12); e.yol([[a*.1,-.9,z*.2],[a*.15,0,z*.3],[x*.55,y*.55,z],[x,y,z]],[.03,.03,.025,.015],koy_(renk,.8),5)
        for u in np.linspace(.35,.98,7):
            for sg in(1,-1): p=np.array([x*u,y*u]); e.yassi([tuple(p),tuple(p+[sg*.13,.06]),tuple(p+[sg*.20,.20]),tuple(p+[sg*.05,.14])],.02,cic if i%3==0 and u>.7 else koy_(renk,r.uniform(.85,1.25)),z)
@es
def basak(e): 
    r=np.random.default_rng(5)
    for i in range(17):
        a=(i-8)/8; x,y=a*1.15,2.5-.45*a*a+r.normal(0,.12); z=r.normal(0,.12); e.yol([[-a*.25,-1.6,z*.3],[0,-.1,z*.3],[x*.6,y*.6,z],[x,y,z]],.028,'#d8b050',5)
        for u in np.linspace(.80,1.05,5): 
            for sg in(1,-1): e.top(.075,(x*u+sg*.06,y*u,z),'#e6bc58',(.7,1.6,.7),8)
    e.sil(.24,-.2,.12,'#9a6a34')
@es
def kase(e,renk='#a8623a'): e.rev([(0,-.35),(.25,-.35),(.58,.18),(.52,.18),(.2,-.1),(0,-.1)],renk,(.45,.3,.1)); e.sil(.47,.05,.08,'#7a8a4a',(.45,.3,.1))
@es
def kanca(e): a=np.linspace(-.2,pi+.5,14); e.yol([[0,2.0,0],[0,-.3,0]],[.07,.10],'#efe4c8'); e.yol([[.5-.5*cos(q),-.3-.55*sin(q),0] for q in a],list(np.linspace(.10,.03,14)),'#efe4c8'); [e.sil(.12,y,y+.09,'#8a5c36') for y in(1.5,1.65,1.8)]
@es
def halat(e): 
    for i in range(4): e.yol([[(.62+.05*i)*sin(q)+.1,-.75+(1.0+.05*i)*cos(q),.07*i-.1] for q in np.linspace(0,2*pi,28)],.055,koy_('#c9a873',1-.06*(i%2)),6)
@es
def tas(e): r=np.random.default_rng(4); P=[]; [P.append(np.array([sin(pi*j/6)*cos(2*pi*i/8),-cos(pi*j/6),sin(pi*j/6)*sin(2*pi*i/8)])*[.62,.92,.45]*(1+r.normal(0,.09))+[.1,.45,.1]) for j in range(7) for i in range(8)]; e.koy(P,[[j*8+i,j*8+(i+1)%8,(j+1)*8+(i+1)%8,(j+1)*8+i] for j in range(6) for i in range(8)],'#8f9296')
@es
def kok(e): e.yol([[-.05,-1.0,0],[0,-.3,0],[.05,.5,0],[.2,1.2,0]],[.04,.18,.24,.12],'#a87a4a'); [e.yol([[.1,.8+.1*i,0],[x,1.6+.15*i,.05],[x*1.5,2.1+.1*i,0]],[.10,.05,.015],'#8f6438') for i,x in enumerate((-.3,.2,.6))]
@es
def dal(e): e.yol([[-.3,-3.0,0],[0,-1,0],[.05,.6,0],[.4,2.4,0]],[.16,.15,.13,.08],'#7a5636'); e.yol([[.1,1.0,0],[-.5,1.9,0],[-.8,2.6,0]],[.10,.07,.03],'#7a5636'); [e.yassi([(x,y),(x+.28,y+.12),(x+.42,y+.36),(x+.10,y+.28)],.03,'#6f9a4a') for x,y in((-.8,2.5),(-.6,2.0),(.4,2.3),(.3,1.8))]
@es
def mesale(e): e.yol([[-.12,-2.2,0],[.03,-.8,0],[-.03,.6,0],[.10,1.9,0]],[.13,.14,.15,.13],'#7a5636'); e.yol([[.09,1.7,0],[.12,2.3,.02],[.10,2.75,0]],[.17,.19,.10],'#2a201c'); e.k.alev=(e.kem,e.yer([.11,2.55,0]))
@es
def pirit(e): e.kutu(.72,.66,.60,'#c9a446',(.08,.30,.10)); e.kutu(.46,.44,.50,'#dabb62',(.32,.62,.20)); e.kutu(.40,.42,.42,'#a88433',(-.20,.62,-.02)); e.kutu(.30,.28,.34,'#e6cf8a',(.08,.84,.22)); e.kutu(.30,.34,.30,'#b8933c',(.42,.20,-.12))
@es
def elbalta(e,renk='#8d8478'):
    P=[(0,2.35),(.34,1.75),(.62,1.05),(.74,.35),(.62,-.25),(.25,-.60),(-.25,-.60),(-.62,-.25),(-.74,.35),(-.62,1.05),(-.34,1.75)]; n=len(P); Q=[[x,y,0] for x,y in P]+[[.05,.45,.36],[-.05,.45,-.36],[.0,1.2,.22],[0,1.2,-.22]]
    F=[]
    for z,(m,u) in((1,(n,n+2)),(-1,(n+1,n+3))):
        for i in range(n):
            j=(i+1)%n; c=u if (P[i][1]+P[j][1])/2>1.0 else m; F.append([i,j,c][::z])
        F.append([2,n and u,m][::z]); F.append([9,m,u][::z])
    Q=[[z,y*.80-.05,x*1.12] for x,y,z in Q]; F=[f[::-1] for f in F]; e.koy(Q,F,renk)
@es
def cubuk(e): e.yol([[-.15,-1.2,0],[0,0,0],[.1,1.9,0]],[.13,.14,.15],'#a87c4a'); [e.kutu(.12,.05,.34,'#6a4526',(.05,.5+.22*i,0)) for i in range(6)]
@es
def satranc(e,renk='#2c2a30'): e.rev([(0,-.35),(.26,-.35),(.26,-.22),(.13,-.1),(.10,.45),(.2,.55),(.2,.62),(0,.62)],renk,(0,.3,0)); e.kutu(.30,.10,.10,renk,(0,1.05,0)); e.kutu(.10,.30,.10,renk,(0,1.05,0))
@es
def supurge(e): e.sil(.08,-4.2,3.2,AH); e.rev([(.12,0),(.5,-1.2),(0,-1.2)],'#d8b050',(0,-4.0,0),en=(1,.5))
@es
def yay(e):
    a=np.linspace(-1.15,1.15,23); e.yol([[-1.7*(cos(q)-1)*-1*-1,3.2*sin(q)/sin(1.15),0] for q in a],[.05+.06*cos(q) for q in a],'#7a4a28'); e.yol([[1.7*(1-cos(1.15)),-3.2,0],[1.7*(1-cos(1.15)),3.2,0]],.018,'#f0e8d8',5)
@es
def disli(e): e.sil(.10,-1.1,.6,'#b98a3a'); e.rev([(0,-.35),(.22,-.3),(.30,.1),(.22,.42),(0,.46)],'#aee6ff',(0,1.05,0)); [e.rev([(.16,-.05),(.26,-.05),(.26,.05),(.16,.05)],'#b98a3a',(0,y,0)) for y in(.62,.45)]; r=np.random.default_rng(1); [e.yol([[.25*cos(q),1.1+.25*sin(q),0],[.55*cos(q+.2),1.1+.55*sin(q+.2),0],[.7*cos(q-.1),1.1+.7*sin(q-.1),0],[1.05*cos(q),1.1+1.05*sin(q),0]],[.03,.03,.02,.005],'#dff6ff',5) for q in np.linspace(-.3,3.5,6)]
@es
def bicak_asci(e): e.sil(.09,-.55,.4,'#3a2a22'); e.yassi([(-.10,.4),(.28,.4),(.30,1.6),(.0,2.2),(-.10,1.9)],.05,'#cfd6dc')
@es
def kepce(e): e.sil(.055,-.9,1.9,'#aab2ba'); e.rev([(.0,-.28),(.26,-.2),(.36,.06),(.32,.06)],'#aab2ba',(.2,2.0,.1))
# --- iki elle / govdede
@es
def gitar(e,renk='#c8402f'):
    a=np.linspace(0,2*pi,40,endpoint=False); p=[((.95+.22*cos(2*q))*cos(q)*1.35-.25*(cos(q)>0)*cos(q),(.95-.18*cos(2*q))*sin(q)) for q in a]; e.yassi(p,.34,renk); e.yassi([(x*.62-.1,y*.5) for x,y in p],.37,'#f2e8d4'); e.kutu(3.6,.26,.16,'#7a4a28',(2.9,.0,.18)); [e.kutu(.03,.27,.18,'#e8d8a8',(1.5+.30*i,0,.18)) for i in range(10)]; e.yassi([(4.6,-.18),(5.5,-.34),(5.65,.30),(4.6,.18)],.14,'#c8924e',.18); [e.top(.07,(4.85+.22*i,.33,.18),'#d8dde2') for i in range(4)]; [e.kutu(.12,.62,.42,'#23262e',(x,0,0)) for x in(-.35,.2)]
@es
def kamera(e): e.kutu(1.75,1.15,.60,'#2a2c33'); e.kutu(.72,.30,.52,'#2a2c33',(0,.70,0)); e.kutu(1.77,.40,.62,'#4a4d56',(0,-.02,0)); [e.sil(r,.25,z,c,(0,-.02,0),'z',n=28) for r,z,c in((.52,.62,'#1c1d22'),(.47,.86,'#33363e'),(.39,.90,'#2e6a58'),(.18,.92,'#8fe0c0'))]; e.sil(.12,.55,.68,'#8a8f98',(.62,0,0)); e.kutu(.28,.16,.62,'#c8313a',(-.62,.42,0))
@es
def saksi(e): e.rev([(0,-.95),(.55,-.95),(.78,.05),(.88,.05),(.88,.32),(.74,.32),(.72,.15),(0,.15)],'#b8653a'); e.sil(.70,.14,.18,'#5a3a26'); e.yol([[0,.1,0],[.05,.9,0],[-.03,1.7,0]],[.06,.05,.03],'#5f8a3a'); [e.yassi([(0,y),(sg*.35,y+.10),(sg*.80,y+.42),(sg*.45,y+.45)],.04,g,.05*sg) for y,sg,g in((.6,1,'#6fae46'),(.8,-1,'#5f9a3e'),(1.2,1,'#7cbc50'),(1.4,-1,'#6fae46'))]; e.yassi([(0,1.6),(.18,1.95),(.02,2.4),(-.16,1.95)],.04,'#86c65a')
@es
def comlek(e): e.rev([(0,-1.25),(.52,-1.25),(.95,-.5),(1.0,.05),(.72,.72),(.48,.95),(.62,1.2),(.52,1.2),(.42,.98)],'#b8673c',n=30); [e.rev([(r,y),(r+.02,y+.04),(r,y+.08)],'#8f4a2a',n=30) for r,y in((.99,.1),(.98,-.2))]
@es
def koli(e): e.kutu(2.5,1.55,1.5,'#c89a62'); e.kutu(.30,1.57,1.52,'#e6cfa0'); e.kutu(.62,.36,1.53,'#f4efe2',(.75,.3,0))
@es
def disk(e): e.sil(.98,-.07,.05,'#d8a93a',(0,0,0),'z',n=40); e.sil(.80,0,.09,'#c08a2c',(0,0,0),'z',n=40); e.sil(.66,0,.12,'#e6be54',(0,0,0),'z',n=40); e.top(.26,(0,0,.08),'#f6da7a'); [e.top(.06,(.88*cos(q),.88*sin(q),.05),'#f6da7a') for q in np.linspace(0,2*pi,16,endpoint=False)]
@es
def kedi(e,renk='#e0954a'):
    e.top(.55,(0,-.45,0),renk,(.95,1.1,.8)); e.top(.46,(0,.35,.12),renk,(1.05,.92,.9)); [e.yassi([(sg*.12,.68),(sg*.44,.60),(sg*.38,1.02)],.12,renk,.1) for sg in(1,-1)]; [e.top(.10,(sg*.17,.40,.50),'#3a2a1a',(1,1.2,.5)) for sg in(1,-1)]; [e.top(.03,(sg*.17-.03,.44,.56),'#ffffff') for sg in(1,-1)]; e.top(.16,(0,.20,.46),'#faf0e0',(1.2,.8,.7)); e.top(.045,(0,.27,.58),'#d8707a'); [e.top(.15,(sg*.25,-.55,.42),'#faf0e0',(1,1.1,1)) for sg in(1,-1)]; [e.kutu(.30,.05,.05,koy_(renk,.65),(0,.66+.09*i,.40-.06*i)) for i in range(2)]
@es
def kask(e): pass
@es
def sadak(e): e.sil(.34,-1.3,1.2,'#7a4a28',(-1.0,1.0,-.9)); [(e.sil(.03,1.0,2.1,'#d8c49a',(-1.0+.13*i,1.0,-.9+.08*(i%2))),e.yassi([(-1.1+.13*i,2.6),(-.9+.13*i,2.6),(-.9+.13*i,3.15),(-1.1+.13*i,3.15)],.03,'#f0e8d8',-.9+.08*(i%2))) for i in range(-1,3)]
@es
def bilgisayar(e): e.kutu(3.1,2.0,.10,'#b8c0c8',(0,.6,0)); e.sil(.18,.05,.07,'#eef2f4',(0,.7,0),'z')
def _esya(s,ad,el,*a,**k):
    if el in('R','L'): e=E(s,el)
    else:
        x,t,z,don=(el+(0,))[:4]; r=math.radians(don); e=E(s,None,'spine01',(x*s.Sx/1.28,s.yb-t,z),[[cos(r),sin(r),0],[-sin(r),cos(r),0],[0,0,1]]); 
    if a and isinstance(a[0],dict): k=a[0]; a=()
    ES[ad](e,*a,**k)
Tip._esya=_esya
# ================= poz
def _olcu(k):
    "kafa ve govde olculeri (el bunlarin icine giremez)"
    if hasattr(k,'_olc'): return k._olc
    Q=np.concatenate([X0 for o,X0,w,u in k.parc if isinstance(w,str) and w=='bas' and o.name.split('.')[0] in('yuz','kapak','kulak')]); lo,hi=np.percentile(Q,1,0),np.percentile(Q,99,0); c=(lo+hi)/2; r=(hi-lo)/2*1.12+np.array([.22,.16,.16]); w3=k.J[B['wrist.L']['head']]; Lh=np.linalg.norm(k.J[B['finger3-3.L']['tail']]-w3)*1.22
    G=k.R[np.abs(k.R[:,0])<k.Sx*.9]; ys=np.arange(k.y0-1.5,k.yb+.3,.4); zf=np.array([(lambda v:np.percentile(v,98) if len(v)>3 else 0)(G[np.abs(G[:,1]-y)<.4][:,2]) for y in ys]); k._olc=(c,r,Lh,ys,zf); return k._olc
def kol2(k,q,h,dirsek,el,ust,yum):
    sg=1 if q=='L' else -1; h=np.array(h,float); em=np.array([el[0]*sg,el[1],el[2]],float); em/=np.linalg.norm(em); c,r,Lh,ys,zf=_olcu(k); tut=not hasattr(yum,'__len__') and yum>=.9
    v=getattr(k,'hiz',{}).get(q); k.__dict__.setdefault('sonh',{})[q]=h.copy()
    if v is not None and not tut: d_=-v*.55; n=np.linalg.norm(d_); d_=d_*min(1,.5/max(n,1e-6)); em=em+d_-em*(d_@em); em/=np.linalg.norm(em)
    S_=k.J[B['upperarm01.'+q]['head']]
    for _ in range(0 if tut or getattr(k,'serbest',0) else 6):
        um=np.array([ust[0]*sg,ust[1],ust[2]],float); um=um-em*(um@em); um/=max(1e-6,np.linalg.norm(um))
        for u_,b_ in(((.35,0),(.85,0),(.38,.42)) if not tut else ((.3,0),)): # avuc ici, parmak uclari, bas parmak
            p=h+em*Lh*u_+um*Lh*b_; ro=r+np.array([.42,.26,.34])*(Lh/1.9); o=(p-c)/ro; n=np.linalg.norm(o)
            if n<1: g=o/ro; g=np.array([g[0]+sg*.12,g[1],g[2]+.05]); g/=np.linalg.norm(g); h=h+g*(1-n)*float(ro.mean())*1.1
            p=h+em*Lh*u_+um*Lh*b_; zi=np.interp(p[1],ys,zf)+.42
            if ys[0]<p[1]<ys[-1] and abs(p[0])<k.Sx*1.05 and -.2<p[2]<zi and h[2]>.1: h[2]+=zi-p[2]
    e_=getattr(k,'_el',None) # iki el birbirine girmesin
    if e_ and e_[0]!=q and e_[1]==getattr(k,'kareno',None) and not tut and not e_[3]:
        p=h+em*Lh*.45; d_=p-e_[2]; n=np.linalg.norm(d_); mi=Lh*.62
        if n<mi: d_=d_/max(n,1e-3) if n>.05 else np.array([sg*1.,0,.2]); h=h+d_*(mi-n)
    k._el=(q,getattr(k,'kareno',None),h+em*Lh*.45,tut)
    Bo=np.linalg.norm(k.J[B['lowerarm01.'+q]['head']]-S_)+np.linalg.norm(k.J[B['wrist.'+q]['head']]-k.J[B['lowerarm01.'+q]['head']]); d_=h-S_; n=np.linalg.norm(d_)
    if n<.40*Bo and not tut: h=S_+d_/max(n,1e-3)*.40*Bo+np.array([0,0,.05])
    P0=kol(k,q,h,np.array([dirsek[0]*sg,dirsek[1],dirsek[2]],float)); F=(_M(P0['upperarm01.'+q][0])@_M(P0['lowerarm01.'+q][0]))@(k.J[B['wrist.'+q]['head']]-k.J[B['lowerarm01.'+q]['head']]); F/=np.linalg.norm(F); an=math.degrees(math.acos(max(-1,min(1,float(F@em))))); si=180 if tut else 58
    if an>si: w=em-F*(em@F); w/=max(1e-6,np.linalg.norm(w)); em=F*math.cos(math.radians(si))+w*math.sin(math.radians(si))
    el=(em[0]*sg,em[1],em[2]); P=kol2_(k,q,h,dirsek,el,ust,yum)
    ax,a_=P['wrist.'+q][0]; Rw=rot(np.array(ax),a_); fa=k.J[B['wrist.'+q]['head']]-k.J[B['lowerarm01.'+q]['head']]; fa/=np.linalg.norm(fa); t_=np.trace(Rw); w_=math.sqrt(max(0,1+t_))/2; xv=np.array([Rw[2,1]-Rw[1,2],Rw[0,2]-Rw[2,0],Rw[1,0]-Rw[0,1]])/(4*max(w_,1e-4)); tau=2*math.degrees(math.atan2(float(xv@fa),w_)); tau=(tau+180)%360-180
    T1=rot(fa,tau*.55); T1=T1 if np.abs(T1@T1.T-np.eye(3)).max()<1e-6 else np.eye(3); R2=T1.T@Rw; an2=math.degrees(math.acos(max(-1,min(1,(np.trace(R2)-1)/2)))); x2=np.array([R2[2,1]-R2[1,2],R2[0,2]-R2[2,0],R2[1,0]-R2[0,1]]); n=np.linalg.norm(x2)
    if n>1e-5 and an2<176:
        x2=tuple(x2/n)
        if np.abs(rot(np.array(x2),an2)-R2).max()>1e-3: an2=-an2
        if np.abs(rot(np.array(x2),an2)-R2).max()<1e-3: P['lowerarm02.'+q]=[(tuple(fa),tau*.55)]; P['wrist.'+q]=[(x2,an2)]
    return P
def kol2_(k,q,h,dirsek,el,ust,yum):
    sg=1 if q=='L' else -1; m=lambda v:np.array([v[0]*sg,v[1],v[2]],float); P=kol(k,q,h,m(dirsek)); M1=_M(P['upperarm01.'+q][0])@_M(P['lowerarm01.'+q][0]); j=lambda b:k.J[B[b+'.'+q]['head']]; f=(j('finger3-1')+j('finger4-1'))/2-j('wrist'); u=j('finger2-1')-j('finger5-1')
    def cer(a,b): a=a/np.linalg.norm(a); b=b-a*(a@b); b/=np.linalg.norm(b); return np.stack([a,b,np.cross(a,b)],1)
    R_=M1.T@cer(m(el),m(ust))@cer(f,u).T; an=math.degrees(math.acos(max(-1,min(1,(np.trace(R_)-1)/2)))); ax=np.array([R_[2,1]-R_[1,2],R_[0,2]-R_[2,0],R_[1,0]-R_[0,1]]); n=np.linalg.norm(ax); P['wrist.'+q]=[(tuple(ax/n) if n>1e-6 else (1.,0.,0.),an)]
    _b=rot(np.array(P['wrist.'+q][0][0]),an)
    if np.abs(_b-R_).max()>1e-3: P['wrist.'+q]=[(P['wrist.'+q][0][0],-an)]
    P.update(parmak(k,q,[1.35]+[yum]*4 if not hasattr(yum,'__len__') and yum>=.9 else yum)); return P
from toon import _M
# x,t(boyundan asagi),z , dirsek, el yonu, ust(basparmak) yonu, yumruk
KP=dict(tut=((1.75,2.55,1.9),(1,-.8,-.5),(-.55,.05,.8),(0,1,.05),.92), tutyan=((2.6,1.9,1.35),(1,-1,-.4),(-.85,.1,.45),(.05,1,0),.95), tutasagi=((1.9,4.1,1.6),(1,-.6,-.6),(-.35,-.1,.9),(0,1,.2),.92),
 yumruk=((2.35,-.55,.55),(1,-.4,.1),(-.1,1,.1),(.9,0,.3),1.), yumrukon=((1.75,1.75,1.9),(1,-1,-.2),(-.15,1,.25),(.95,.1,-.1),1.), avuc=((2.6,1.95,1.7),(1,-1,-.4),(.45,.75,.5),(.6,.1,-.8),.10), avucyan=((2.55,2.9,1.9),(1,-1,-.4),(.75,.10,.65),(.35,.6,-.7),.14), acik=((1.35,2.55,2.15),(1,-.9,-.4),(-.25,.15,1),(.2,.95,-.1),.18),
 isaret=((.95,1.75,2.7),(1,-.8,-.2),(-.05,.12,1),(-.45,.9,0),[.75,-.03,1,1,1]), parmak=((1.95,.6,1.5),(1,-1,-.2),(-.1,1,.25),(-.9,0,.45),[.75,-.03,1,1,1]), selam=((2.45,-.25,.75),(1,-1,.1),(.1,1,.12),(-1,.1,0),.0), kavus=((-.55,2.55,1.35),(1,-.5,.2),(-1,.18,.0),(0,.9,.4),.25), kavusa=((-.45,3.0,1.55),(1,-.5,.2),(-1,.05,-.1),(0,.9,.4),.5),
 bel=((1.75,4.75,.35),(1,.1,-.7),(-.7,-.6,.35),(.3,.1,-1),.35), sar=((.62,2.6,1.75),(1,-.8,.1),(-.75,.1,.55),(0,1,.1),.42), altsar=((.75,3.35,1.85),(1,-.7,.1),(-.8,-.05,.55),(.1,.75,.65),.35), karin=((.35,3.7,1.55),(1,-.6,.0),(-1,.05,.1),(0,1,.1),.35), on=((1.0,3.5,2.2),(1,-.7,-.2),(-.35,-.05,1),(-.2,1,0),.3), klavye=((.95,4.1,2.3),(1,-.5,-.4),(-.25,-.1,1),(-1,.1,-.1),.22),
 yayon=((-.6,1.05,3.0),(1,.2,.1),(-.35,0,1),(0,1,0),1.), yaycek=((.85,.75,1.0),(1,.35,-.5),(-1,.05,.45),(0,1,.1),.9), dizsap=((.55,3.3,1.75),(1,-.4,.0),(-.7,.05,.6),(-.55,.55,.45),.65), sapust=((2.35,2.15,1.6),(1,-.9,-.2),(-.3,.8,.5),(-.75,.1,.6),.7))
def yuz_kol(k,q,ad,oz={}):
    sx=k.Sx/1.28; sy=(k.yb-k.y0)/5.4; (x,t,z),d,el,ust,y=KP[ad]; el,ust=((-.35,.15,.9),(.1,1,0)) if ad=='yumrukon' and oz.get('dt',0)>=1 else (el,ust); x,t,z=x+oz.get('dx',0),t+oz.get('dt',0),z+oz.get('dz',0); sg=1 if q=='L' else -1; return kol2(k,q,[sg*x*sx,k.yb-t*sy,z*max(.8,sx)],oz.get('dirsek',d),oz.get('el',el),oz.get('ust',ust),oz.get('yum',y))
def bas_kol(k,q,ad,oz={}):
    """alin,cene,agiz,gozluk,sapka,kafa: basa gore"""
    (x,y,z),d,el,ust,ym=dict(alin=((.52,.56,.52),(1,-.2,.2),(-1,.12,-.05),(0,.25,-1),.10),cene=((.10,-.40,.50),(.5,-1,.1),(-.1,1,.05),(-.5,.1,.9),[.2,.1,.8,.9,1]),agiz=((.16,-.34,.50),(.8,-1,.2),(-.35,1,.15),(-.75,-.2,.3),.22),gozluk=((.52,.22,.36),(1,-1,.1),(-.35,1,.1),(-.6,.1,.8),[.2,.15,.75,.9,1]),sapka=((.86,.62,.46),(1,-.6,.2),(-.55,.75,.1),(-.3,-.1,1),.35),kafa=((.50,.66,.10),(1,-.2,.1),(-.75,.65,-.1),(0,.2,1),.15),yanak=((.40,-.30,.26),(.7,-1,.2),(-.05,1,.0),(-.3,.0,1),.25),icer=((.24,.02,.62),(1,-.7,.2),(-.75,.15,.1),(0,1,.1),.9))[ad]
    sg=1 if q=='L' else -1; h=k.uz([x,y,z])*k.HH+k.C0; h=h+np.array([oz.get('dx',0),-oz.get('dt',0),oz.get('dz',0)]); return kol2(k,q,[sg*h[0],h[1],h[2]],oz.get('dirsek',d),oz.get('el',el),oz.get('ust',ust),oz.get('yum',ym))
def poz(k,p):
    P=rahat(k)
    for q in'RL':
        v=p.get(q)
        if not v: continue
        ad,oz=v if isinstance(v,tuple) else (v,{}); fn=bas_kol if ad in('alin','cene','agiz','gozluk','sapka','kafa','yanak','icer') else yuz_kol; P.update(fn(k,q,ad,oz))
        if ad in('yumruk','selam','alin','kafa','sapka'): P['clavicle.'+q]=[('z',9 if q=='L' else -9)]
    if 'bas' in p: P['head']=[(a,v) for a,v in zip('yxz',p['bas'])]
    if 'egil' in p: P['spine03']=[('x',p['egil'])]
    return P
# ================= cizim
def el_ayir(k,GR,ii,cam,WW,HH_):
    "her eli ayri parca yapar: yuzun, govdenin, oteki elin onunde cizgisi kaybolmaz"
    from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector
    if not getattr(k,'elno',None) or not hasattr(k,'son'): return GR
    D=np.full((2,HH_,WW),1e9,np.float32); yy,xx=np.mgrid[0:HH_,0:WW].astype(np.float32); sc=bpy.context.scene
    for no,q in enumerate('LR'):
        M,f,wr,eb=k.elno[q]; a=M[:3,:3]@wr+M[:3,3]; b=a+(M[:3,:3]@f+M[:3,3]-a)*eb; m=a+(b-a)*1.02; uc=a+(b-a)*2.0; P_=k.son[0](np.stack([a,m,uc])); p=[wc(sc,cam,Vector(map(float,u))) for u in P_]; p=np.array([[u.x*WW,(1-u.y)*HH_] for u in p]); R_=wc(sc,cam,Vector(map(float,P_[1]))+Vector((float(np.linalg.norm(P_[1]-P_[0])),0,0))); r=abs(R_.x*WW-p[1][0]); D[no]=np.minimum(np.hypot(xx-p[1][0],yy-p[1][1]),np.hypot(xx-p[2][0],yy-p[2][1])*1.1)/max(r,1)
    m=(ii==1)&(D.min(0)<1.45); GR=GR.copy(); GR[m]=900+D.argmin(0)[m]; return GR
def cila(k,yuz,bak,W,H,ku=2,yol=f'/tmp/tip{__import__("os").getpid()}.exr',kal=.80):
    from tip import G as GY
    cam=bpy.context.scene.camera; cizgi.ham(yol,int(W*ku),int(H*ku)); f=OpenEXR.File(yol); C={q:c for p in f.parts for q,c in p.channels.items()}
    def g(n,m=3):
        ks=[q for q in C if n in q]; a=C[ks[0]].pixels
        if a.ndim==2 and len(ks)>1: a=np.stack([C[q].pixels for q in sorted(ks,key=lambda q:'RGBXYZUVA'.index(q[-1]) if q[-1] in 'RGBXYZUVA' else 9)[:m]],-1)
        return a.astype(np.float32)
    col=g('Diffuse Color' if any('Diffuse Color' in q for q in C) else 'DiffCol')[...,:3]; dr=g('Diffuse Direct' if any('Diffuse Direct' in q for q in C) else 'DiffDir')[...,:3]; N=g('Normal')[...,:3]; Z=g('Depth'); Z=Z if Z.ndim==2 else Z[...,0]; ID=C[[q for q in C if 'Object Index' in q or 'IndexOB' in q][0]].pixels; ID=(ID if ID.ndim==2 else ID[...,0]).astype(np.float32); ID=np.where(np.abs(cv2.medianBlur(ID,5)-ID)>.3,cv2.medianBlur(ID,5),ID).astype(np.float32); K=[q for q in C if 'Combined' in q]; al=C[K[0]].pixels[...,3] if C[K[0]].pixels.ndim==3 else C[[q for q in K if q.endswith('A')][0]].pixels; UV_=g('.UV' if any('.UV' in q for q in C) else 'UV')[...,:2]
    HH_,WW=ID.shape; al=np.clip(al,0,1).astype(np.float32); bos=al<.5; Z=np.where(bos,60,np.clip(Z,0,60)); ii=ID.round(); c=cizgi.srgb(np.clip(col,0,1)); GR=ii.copy(); EL=np.zeros((HH_,WW),np.float32)
    # boyali parcalar
    ten=cizgi.srgb(k.rk['ten'])
    for no,parca in((3,'ust'),(4,'alt'),(5,'etek')):
        m=(ii==no)&~bos
        if not m.any(): continue
        p=col[m]*20-10; uv=UV_[m]; X=p[:,0]*1.28/k.Sx; t=(k.yb-p[:,1])*5.4/(k.yb-k.y0); b=Boya(parca,X,t,p[:,2],uv[:,0]*6-2,ten,np.interp(p[:,1],*k.zcy) if parca=='ust' else .05); b.v=uv[:,1]
        for s in k.t.get('kiyafet',()): s=(s,) if isinstance(s,str) else s; ar=[q for q in s[1:] if not isinstance(q,dict)]; kw={}; [kw.update(q) for q in s[1:] if isinstance(q,dict)]; GY[s[0]](b,*ar,**kw)
        if parca=='etek' and (b.g==1).mean()>.9: b.kat(b.t>-9,k.t.get('etekrenk','#6a5a48'))
        c[m]=b.c; GR[m]=np.where(b.g==1,1,b.g+no*40); EL[m]=b.L
    m=(ii==2)&~bos
    if m.any(): c[m],gg,EL[m]=k.yuz_boya(col[m]*2-1,al); GR[m]=gg
    ei=ii.copy(); ei[(GR==1)]=1
    isik=cv2.GaussianBlur(dr.max(2).astype(np.float32),(0,0),1.6*ku); ton=np.clip((isik-.30)/.035,0,1)[...,None]; par=np.clip((isik-.90)/.02,0,1)[...,None]; ts=(GR==1)[...,None]; G_=np.where(ts,np.float32([.84,.64,.62]),np.float32([.62,.55,.72])); sc=ii==6
    l=c.mean(2,keepdims=True); c=np.clip(l+(c-l)*1.08,0,1); G_=np.where(sc[...,None],np.float32([.58,.50,.62]),G_); r=c*(ton+(1-ton)*G_); 
    n1=N[...,2]*.86+N[...,0]*-.18-N[...,1]*.30; hh=((n1>.70)&(n1<.86)&sc)[...,None]*ton; r=r*(1-hh*.7)+np.clip(r*1.45+.08,0,1)*hh*.7
    met=((ii>=44)&(ii<=48)|(ii==32))[...,None]; h2=((n1>.80)&(n1<.90))[...,None]*met*ton; r=r*(1-h2*.5)+h2*.5*np.clip(r*1.5+.1,0,1)
    if k.t.get('golge'): r=np.where(bos[...,None],r,np.where(ton>.5,hx(k.t['golge'])*1.0,hx(k.t['golge'])*.7).astype(np.float32)); 
    e=lambda a:np.maximum(np.abs(np.diff(a,axis=0,prepend=a[:1])),np.abs(np.diff(a,axis=1,prepend=a[:,:1])))
    GR=el_ayir(k,GR,ii,cam,WW,HH_)
    ide=e(GR)>.4; ide_ic=(e(ei)<.4); yk=np.isin(ei,[1]); z=e(Z)/np.maximum(Z,.5); zk=(z>.009*2/ku); dN=np.maximum(1-(N*np.roll(N,1,0)).sum(2),1-(N*np.roll(N,1,1)).sum(2)); nk=(dN>.13)&~bos; dis=e(bos.astype(np.float32))>0
    gen=lambda m,q:cv2.dilate(m.astype(np.uint8),np.ones((q,q)))>0; s2=gen(sc,3); derili=~gen(GR>=900,3)&gen(ii==2,3)&gen(ii==1,3)&(z<.006) # yuz-boyun
    w=2.0*ku*kal*(H/460)**.6; ker=lambda t:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(1,int(round(t)))|1,)*2); u8=lambda m:m.astype(np.uint8)*255; kab=gen(ii==3,int(11*ku)|1)&gen(ii==1,int(11*ku)|1)&(GR==1) # kol-el dikisi
    elb=gen((GR>=900),int(w*2.2)|1); ka_=(ide|zk)&~s2&~(kab&(z<.03)); L1=np.where(elb,cv2.dilate(u8(dis),ker(w*1.15)),cv2.dilate(u8(dis),ker(w*1.9))); L2=np.where(elb,cv2.dilate(u8(ka_&((z>.003)|(ide&~kab))),ker(w*.75)),cv2.dilate(u8(ka_),ker(w*.95))); L3=cv2.dilate(u8(nk&~s2&~np.isin(ii,(2,))&~kab&~elb),ker(w*.5)); L4=cv2.dilate(u8((zk|(dN>.35)|(e(ID)>.4))&s2&~bos),ker(w*.55)); L=np.maximum.reduce([L1/255.,L2/255.,L3/255.*.8,L4/255.*.75,EL]).astype(np.float32); L=cv2.GaussianBlur(L,(0,0),.5*ku)[...,None]; r=r.astype(np.float32)*(1-L)+np.float32([.09,.05,.07])*L
    r=r.astype(np.float32); k.ciz_yuz(r,Z,yuz,bak,cam,WW,HH_,ku); A=np.maximum(al,cv2.GaussianBlur(L1/255.,(0,0),.5*ku).astype(np.float32))[...,None]; o=np.concatenate([np.clip(r,0,1)*A,A],2).astype(np.float32); o=cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA); A=np.maximum(o[...,3:],1e-4); o[...,:3]/=A; return (np.clip(o,0,1)*255).astype(np.uint8)[...,[2,1,0,3]]
def temizle():
    for o in list(bpy.data.objects):
        if o.type in('MESH','CAMERA'): bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
    for m in list(bpy.data.materials): bpy.data.materials.remove(m)
def kur_isik(): cizgi.kur((.50,1.0,-.62)); bpy.context.view_layer.use_pass_uv=True; bpy.context.scene.cycles.samples=1
def portre(t,W=620,H=460,boydan=False,ku=2,don=None):
    temizle(); k=Tip(t); kur_isik(); p=t.get('poz',{}); q=dict(t.get('ifade',{})); bak=t.get('bak',(0,0)); d=t.get('don',14) if don is None else don
    if boydan: ust=k.uz([0,1.12,0])[1]*k.HH+k.C0[1]-k.yer; kam((0,-14,ust*.05),(0,0,ust*.05),14*36/(ust*.1*1.10)*H/max(W,H)*1.0)
    else:
        ust=(k.uz([0,1.0,0])[1]*k.HH+k.C0[1]-k.yer)*.1; tp=max(X[:,1].max() for o,X,w,u in k.parc if not o.name.startswith(('esya','igne'))); ust=max(ust,(tp-k.yer)*.1-.02); alt=ust-(.70*t.get('kadraj',1.)); m=(ust+.045*t.get('kadraj',1.)+alt)/2; h=ust+.045*t.get('kadraj',1.)-alt; kam((0,-5,m+.05),(0,0,m),5*36/h*H/max(W,H))
    k.koy(don=d,P=poz(k,p),yuz={},bak=(0,0)); return k,cila(k,q,bak,W,H,ku)
