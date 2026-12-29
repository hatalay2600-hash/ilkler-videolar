"""5500 yillik deri ayakkabi, Areni magarasi. python3 ornek_magara.py cikti.png [olcek] [isin]"""
import sys,math,numpy as np; import mekan as M
cik=sys.argv[1]; olc=float(sys.argv[2]) if len(sys.argv)>2 else 1; isin=int(sys.argv[3]) if len(sys.argv)>3 else 96
M.basla(1080,1920,isin,olc); M.gok(24,155,.085,.6)
kaya=M.malzeme('kaya',(.10,.075,.055),(.40,.31,.23),.55,.92,.8,26); toprak=M.malzeme('toprak',(.12,.080,.050),(.34,.245,.16),1.6,.97,.7,30)
deri=M.malzeme('deri',(.030,.0105,.004),(.125,.046,.017),7,.50,.55,18,.45); ip=M.malzeme('ip',(.085,.045,.02),(.21,.12,.055),30,.7,.4,8); ot=M.malzeme('ot',(.22,.14,.04),(.52,.37,.13),14,.7,.2,4)
# magara: tup, agzi arkada
a=np.linspace(0,2*np.pi,260,endpoint=False); y=np.linspace(-3,9,230); Y,A=np.meshgrid(y,a,indexing='ij'); R=2.45-.13*np.clip(Y,0,9); P=np.stack([R*1.05*np.cos(A),Y,1.35+R*np.sin(A)*.98],-1)
n=.62*M.fbm(P,.55,5,.52,2)+.34*M.fbm(P,1.2,5,.5,5,True); yon=np.stack([np.cos(A),0*A,np.sin(A)],-1); P=P+yon*(n)[...,None]; P[...,1]+=.35*M.fbm(P,.8,4,.5,9)
M.izgara('magara',P,kaya,True)
zem=lambda x,y:.05*M.fbm(np.stack([x,y,0*x],-1),.9,5,.5,4)+.012*M.fbm(np.stack([x,y,0*x],-1),7,3,.5,8)+.05*np.maximum(0,np.abs(x)-.9)**2
gx,gy=np.meshgrid(np.linspace(-3.4,3.4,420),np.linspace(-3,16,900)); M.izgara('zemin',np.stack([gx,gy,zem(gx,gy)],-1),toprak)
z1=lambda x,y:float(zem(np.float64(x),np.float64(y)))
def yer(q): x=q.normal(0,1.1); y_=q.uniform(-1.3,7); return(x,y_,z1(x,y_)+.0)
M.taslar(1500,yer,lambda q:.004+.024*q.random()**5,kaya,1)
M.taslar(1500,lambda q:(lambda x,y_:(x,y_,z1(x,y_)))(q.normal(0,.7),q.uniform(-1.6,1.4)),lambda q:.003+.010*q.random()**3,toprak,5)
def kenar(q): x=q.choice([-1,1])*q.uniform(1.0,2.1); y_=q.uniform(-.2,8); return(x,y_,z1(x,y_)+.02)
M.taslar(75,kenar,lambda q:.05+.22*q.random()**2.2,kaya,2)
# disarida tepe
tx,ty=np.meshgrid(np.linspace(-60,60,260),np.linspace(16,110,160)); q=np.stack([tx,ty,0*tx],-1); M.izgara('tepe',np.stack([tx,ty,-2+np.maximum(0,(ty-22)*.05)*(1+1.5*M.fbm(q,.035,6,.55,3,True))],-1),M.malzeme('tepe',(.27,.30,.27),(.47,.46,.40),.12,.95,.6,30))
# AYAKKABI (metre x4, yakin plan)
S=1.0; L=.98; N=90; K=72; T=np.linspace(0,1,N)
def ara(t,V): X,Yy=zip(*V); from numpy import interp; tt=interp(t,X,range(len(X))); i=np.clip(np.floor(tt).astype(int),0,len(X)-2); u=tt-i; u=u*u*(3-2*u); Yy=np.array(Yy); return Yy[i]*(1-u)+Yy[i+1]*u
gen=lambda t:ara(t,[(0,.035),(.03,.085),(.10,.128),(.22,.135),(.42,.128),(.60,.158),(.75,.178),(.87,.162),(.95,.112),(.985,.06),(1,.02)])
ust=lambda t:ara(t,[(0,.34),(.05,.43),(.16,.44),(.28,.425),(.38,.375),(.50,.295),(.62,.235),(.76,.195),(.88,.165),(.95,.130),(.985,.09),(1,.05)])
P=np.zeros((N,K,3)); f=np.linspace(0,2*np.pi,K,endpoint=False)
for i,t in enumerate(T):
    w=gen(t); h=ust(t); c=np.cos(f); s=np.sin(f); us=2.0+.9*(1-t); xx=np.sign(c)*np.abs(c)**(2/us)*w*(1-.20*np.maximum(0,s)*(1-t*.6)); zz=np.where(s>0,.055+(h-.055)*np.abs(s)**.80,.055-.055*np.abs(s)**.45); P[i]=np.stack([xx+.035*math.sin(t*3.0),0*xx+t*L-.03*np.maximum(0,s)*(t<.1),zz],-1)
kr=.010*M.fbm(P,7,4,.5,6)+.006*M.fbm(P*np.array([1,3.2,1]),9,3,.5,12,True); mer=P.mean(1,keepdims=True); d=P-mer; P=P+d/np.linalg.norm(d,axis=-1,keepdims=True)*kr[...,None]; P[...,2]=np.maximum(P[...,2],0); P[...,2]+=.10*np.clip((T-.80)/.2,0,1)[:,None]**2; P[...,1]+=-.030*np.exp(-((P[...,2]-.10)/.07)**2)*(T<.12)[:,None]
acik=lambda i,j:(.05<T[i]<.40 and math.sin(f[j])>.80+.12*abs(T[i]-.22)/.18) or (.40<=T[i]<.80 and abs(math.cos(f[j]))<.115*(1-(T[i]-.40)/.45) and math.sin(f[j])>0)
F=[(i*K+j,i*K+(j+1)%K,(i+1)*K+(j+1)%K,(i+1)*K+j) for i in range(N-1) for j in range(K) if not acik(i,j)]+[tuple(range(K))[::-1],tuple((N-1)*K+j for j in range(K))]
o=M.ag('ayakkabi',P.reshape(-1,3),F,deri); m=o.modifiers.new('k','SOLIDIFY'); m.thickness=.013; m.offset=-1; m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=2
prc=[o]
ic=M.malzeme('ic',(.012,.007,.004),(.03,.018,.01),8,1,.2)
def nok(t,j): i=t*(N-1); i0=int(i); u=i-i0; g=np.arctan2(1,j); jj=(g/(2*np.pi)*K)%K; j0=int(jj); v=jj-j0; p=lambda a,b:P[min(a,N-1),b%K]; return (p(i0,j0)*(1-v)+p(i0,j0+1)*v)*(1-u)+(p(i0+1,j0)*(1-v)+p(i0+1,j0+1)*v)*u
# bagcik: sirim, delikten delige
D=np.linspace(.42,.76,7)
for k,t in enumerate(D):
    w=.42-.10*k/6
    for s1 in((1,-1) if k%1==0 else()):
        t2=min(t+.045,.80); yol=[]
        for u in np.linspace(0,1,14): j=s1*w*(1-2*u); q=nok(t+(t2-t)*u,j); yol.append(q+np.array([0,0,.010+.016*math.sin(math.pi*u)+(.007 if s1>0 else 0)*math.sin(math.pi*u)]))
        prc.append(M.boru(yol,.0068,ip))
q=nok(.42,.42); r=np.random.default_rng(4)
for s1,uz in((1,.30),(-1,.24)):
    b=nok(.42,s1*.42)+np.array([0,0,.012]); prc.append(M.boru([b+np.array([s1*(.12*u+.05*math.sin(u*4)),-.10*u+.03*math.sin(u*7),.03*math.sin(u*3)-(b[2]-.012)*min(1,u*1.25)**1.6]) for u in np.linspace(0,1,26)],.0062,ip))
# ici ot dolu
yl=[]
for k in range(1100):
    t=r.uniform(.10,.37); x=r.uniform(-1,1)*gen(t)*.40; b=np.array([x+.03*math.sin(t*3),t*L,ust(t)*.80]); v=np.array([x*.35,r.normal(0,.02),r.uniform(.10,.21)*(1 if r.random()<.35 else .75)]); e=np.array([x*1.9+r.normal(0,.05),r.normal(-.01,.07),-r.uniform(0,.07)]); yl.append([b+v*u+e*max(0,u-.25)**1.6 for u in np.linspace(0,1,9)])
prc.append(M.saplar(yl,.0021,ot))
yl=[]
for k in range(330):
    x,yy=r.normal(0,.36),r.normal(.42,.30); g=r.uniform(0,6.3); l=r.uniform(.03,.13); yl.append([(x+l*u*math.cos(g+u*.5),yy+l*u*math.sin(g+u*.5),.012+.012*math.sin(u*3)) for u in np.linspace(0,1,6)])
import bpy
dag=M.saplar(yl,.0016,ot); 
e=bpy.data.objects.new('e',None); M.sc.collection.objects.link(e)
for o in prc: o.parent=e
e.rotation_euler=(0,0,math.radians(-116)); e.location=(-.30,.62,.012); e.scale=(.80,)*3; dag.location=(0,0,.01)
# isik: magara agzindan gelen gun + yandan yumusak yansima
M.isik((1.5,3.6,2.4),(0,.4,.1),46,.55,(1,.80,.56)); M.isik((-1.6,-1.0,1.7),(0,.5,.2),9,1.6,(.62,.76,1.)); M.isik((0,7.6,2.2),(0,3,.6),70,2,(1,.88,.70))
cekim=sys.argv[4] if len(sys.argv)>4 else 'genis'
{'genis':lambda:M.kamera((.05,-2.45,.86),(.03,1.0,-.14),38,(.05,.42,.2),5.6),
 'yakin':lambda:M.kamera((-.52,-1.12,1.02),(-.16,.50,-.02),46,(-.12,.45,.32),4),
 'alcak':lambda:M.kamera((-.62,-1.55,.34),(.30,1.6,.02),30,(.0,.42,.2),3.2)}[cekim]()
M.ciz(cik,derinlik=olc>.5)
