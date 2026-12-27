GUN=(.98,.96,.93); AY=(1.24,1.17,1.08); GECE=(.44,.50,.64)
def tek(I,ad,t,x,y,z,amb,isik=(300,-200,0.),**k): return kisi(I,ad,t,x,y,z,isik,amb,**k)
def golge(I,x,y,a,b,g=.55,bl=14):
    m=np.zeros((H//2,W//2),f32); cv2.ellipse(m,(int(x/2),int(y/2)),(max(1,int(a/2)),max(1,int(b/2))),0,0,360,g,-1,cv2.LINE_AA); I*=1-cv2.resize(cv2.GaussianBlur(m,(0,0),bl/2),(W,H))[...,None]
def ctx(w,h): su=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return su,cairo.Context(su)
def dizi(su): a=np.frombuffer(su.get_data(),np.uint8).reshape(su.get_height(),su.get_width(),4).astype(f32)/255; return a[...,[2,1,0,3]].copy()
def kiv(I,x,y,t,n,s,v=520,yon=-1.2,ac=1.0,om=.55,ger=900,b=3.2):
    """t: vurustan beri sn; kivilcim demeti"""
    if t<0 or t>om*1.5: return
    r=np.random.default_rng(s)
    if t<.30: g=cv2.resize(hale(x,y,110+220*t),(W,H))[...,None]*(1-t/.30)*.55; I+=g*f32([.95,.48,.13])
    for i in range(n):
        a=yon+r.normal(0,ac); q=v*r.uniform(.35,1.25); L_=om*r.uniform(.5,1.4); 
        if t>L_: continue
        f=lambda u:(x+cos(a)*q*u,y+sin(a)*q*u+ger*u*u/2); p,p0=f(t),f(max(0,t-.035)); k=1-t/L_; c=(1.3*k+.2,.72*k+.08,.22*k); cv2.line(I,(int(p0[0]*8),int(p0[1]*8)),(int(p[0]*8),int(p[1]*8)),c,int(max(1,b*k+1)),cv2.LINE_AA,3)
# ---------- tas
def tasciz(R,m,don=0.,cev=1.,tohum=1,renk=(.60,.54,.46),catlak=False):
    n=22; ozx,ozy=1-.20*m,1+.16*m; r=np.random.default_rng(tohum); th=np.linspace(0,2*np.pi,n,endpoint=False); lump=.88+.13*np.sin(th*2+1+tohum*1.7)+.07*np.sin(th*3+.4+tohum)+.028*np.random.default_rng(9+tohum).normal(0,1,n); u=np.cos(th); tear=np.where(u>0,.78+.62*u**2.4,.78+.02*u)*np.where(np.abs(np.sin(th))>.2,1-.10*np.maximum(0,u),1); rr=lump*(1-m)+tear*m*(1+.022*np.random.default_rng(4).normal(0,1,n)); P=np.stack([ozx*rr*np.sin(th),-ozy*rr*np.cos(th)],1); jj=np.random.default_rng(6+int(cev<0)); I1=P*(.66+.07*jj.normal(0,1,n))[:,None]; I2=P*(.26+.07*jj.normal(0,1,n))[:,None]
    S=int(R*3.4); su,c=ctx(S,S); cs,sn=cos(don),sin(don); f=lambda p:(S/2+R*(p[0]*abs(cev)*cs-p[1]*sn),S/2+R*(p[0]*abs(cev)*sn+p[1]*cs))
    def yuz(ps,l,k=1): c.move_to(*f(ps[0])); [c.line_to(*f(p)) for p in ps[1:]]; c.close_path(); c.set_source_rgb(*[min(1,q*l) for q in renk]); c.fill_preserve(); c.set_line_width(1.6); c.set_source_rgba(.12,.09,.08,.45*k); c.stroke()
    I1=P*(.62+.10*jj.normal(0,1,n))[:,None]+[.05,-.04]; I2=P*(.24+.06*jj.normal(0,1,n))[:,None]+[-.08,.03]; yuz(list(P),.85,0)
    i=0
    while i<n:
        g=int(jj.integers(2,4)); g=min(g,n-i); ix=[(i+q)%n for q in range(g+1)]; a=th[i]+don+.14*g; e=.80+.40*cos(a+.85)+.09*jj.normal(); yuz([P[q] for q in ix]+[I1[ix[-1]],I1[ix[0]]],e); i+=g
    i=1
    while i<n+1:
        g=int(jj.integers(3,6)); g=min(g,n+1-i); ix=[(i+q)%n for q in range(g+1)]; a=th[i%n]+don+.14*g; yuz([I1[ix[0]],P[ix[g//2]]*.72,I1[ix[-1]],I2[ix[-1]],I2[ix[0]]],1.0+.20*cos(a+.85)+.07*jj.normal()); i+=g
    yuz(list(I2[::3]),1.10,.6)
    if catlak:
        for x0 in(-.2,.3): 
            p=np.array([x0,-.7]); c.move_to(*f(p))
            for _ in range(7): p=p+[r.normal(0,.13),.20]; c.line_to(*f(p))
            c.set_line_width(max(2,R*.022)); c.set_source_rgb(.10,.07,.06); c.stroke()
    c.move_to(*f(P[0])); [c.line_to(*f(p)) for p in P[1:]]; c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(max(3,R*.030)); c.set_source_rgb(.08,.055,.05); c.stroke(); return dizi(su)
def don_im(a,aci): h,w=a.shape[:2]; return cv2.warpAffine(a,cv2.getRotationMatrix2D((w/2,h/2),aci,1),(w,h),flags=cv2.INTER_LINEAR)
def yonga(I,x,y,t,n,s,b=1.,ger=1500,v=620):
    if t<0 or t>1.1: return
    r=np.random.default_rng(s)
    for i in range(n):
        a=-1.4+r.normal(0,.75); q=v*r.uniform(.3,1.2); px,py=x+cos(a)*q*t,y+sin(a)*q*t+ger*t*t/2; w=r.uniform(5,20)*b; e=r.uniform(0,6)+t*r.uniform(-14,14); p=np.array([[px+w*r.uniform(.6,1.2)*cos(e+k*2.1),py+w*r.uniform(.6,1.2)*sin(e+k*2.1)] for k in range(3)]); l=r.uniform(.45,.78); cv2.fillPoly(I,[(p*8).astype(np.int32)],(l,l*.90,l*.78),cv2.LINE_AA,3); cv2.polylines(I,[(p*8).astype(np.int32)],True,(.1,.07,.06),2,cv2.LINE_AA,3)
# ---------- akasya
def akasya(s,w=760,h=560):
    r=np.random.default_rng(s); su,c=ctx(w,h); c.set_line_cap(cairo.LINE_CAP_ROUND); U=[]
    def d(x,y,a,l,k,n):
        X,Y=x+sin(a)*l,y-cos(a)*l; c.set_line_width(k); c.set_source_rgb(.27,.20,.15); c.move_to(x,y); c.curve_to(x+sin(a*.4)*l*.5,y-cos(a*.4)*l*.5,X-sin(a)*l*.2,Y+cos(a)*l*.2,X,Y); c.stroke()
        if n==0: U.append((X,Y)); return
        [d(X,Y,a*.6+q+r.normal(0,.10),l*r.uniform(.62,.80),k*.62,n-1) for q in(-.55,.05,.55)]
    d(w/2,h-6,r.normal(0,.08),150,20,3)
    for ku,(cc,oy) in enumerate((((.23,.27,.13),10),((.35,.40,.18),0),((.50,.53,.25),-9))):
        for X,Y in U:
            for _ in range(26): c.arc(X+r.normal(0,44),190+(Y-190)*.35+oy+r.normal(0,11),r.uniform(2,8),0,7); c.set_source_rgba(*[q*r.uniform(.8,1.15) for q in cc],.92); c.fill()
    return dizi(su)
AK=[akasya(i) for i in(2,5,8)]
def agaclar(I,cam,bak,fov,L_,ton=(1,1,1),bl=0):
    for i,(x,z,b) in enumerate(sorted(L_,key=lambda q:-q[1])):
        X,Y,s=iz((x,yumus(x,z),z),cam,bak,fov); k=s*b/540; 
        if not(-400<X<W+400): continue
        a=cv2.resize(AK[i%3],None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else cv2.resize(AK[i%3],None,fx=k,fy=k); f=min(.6,z/260); a=a.copy(); a[...,:3]=(a[...,:3]*(1-f)+f32([.62,.68,.74])*f*a[...,3:])*f32(ton)
        if bl: a=cv2.GaussianBlur(a,(0,0),bl)
        golge(I,X+s*.5,Y,s*b*.55,max(2,s*b*.045),.40,max(3,s*.10)); bas(I,a,X,Y-a.shape[0]/2+3)
SAV=[(-9,34,5.2),(11,46,6),(-24,70,6.5),(26,60,5.5),(4,110,7),(-46,120,7),(48,130,7)]
def savan(cam,bak,T,bul=0,fov=.45,E=.80,ag=True,kizil=1.,gg=.4,yari=True,gun=(.6,1)):
    I=zemin(cam,bak,fov,T,gun=gun,gg=gg,sis=.0007,E=E,gunduz=1,kizil=kizil,yari=yari,bul=bul)
    if ag: agaclar(I,cam,bak,fov,[(x+cam[0],z,q) for x,z,q in SAV],bl=bul*.5)
    return I
# ---------- 2. bolum: tas
def p1(t,T,D): # gece geri sariliyor, gun aciliyor
    k=sm(.0,1.35,t); I=zemin((0,1.6+.5*k,0),(3*k-3*(1-k),2.3,14),.47,31.9-26*sm(0,1.6,t)*1.0,gun=(.6,1),gg=.10+.55*k,sis=.0007,E=L(.42,.82,k),gunduz=sm(.25,1.3,t),kizil=sm(.2,1.2,t),yari=False)
    if k>.55: J=I.copy(); agaclar(J,(0,1.6+.5*k,0),(3*k-3*(1-k),2.3,14),.47,SAV); I+= (J-I)*sm(.55,.95,k)
    return I
def p2(t,T,D): # Rocks.
    e=min(1,t/1.05); I=savan((30,y_(30,30,1.0-.10*e),28.9+.15*e),(30.1,y_(30,30,.10),30.4),T,ag=False,fov=.40,yari=False,E=.72)
    for i,(x,y,R,s,tt) in enumerate([(560,600,150,3,.02),(1330,560,185,12,.10),(960,730,250,21,.18)]):
        q=sm(tt,tt+.16,t); y0=y-240*(1-q)**2; golge(I,x+30,y+R*.80,R*1.15,R*.24,.62*q,18); bas(I,tasciz(R,0,.4*i+.25*(1-q),1,s,[(.62,.50,.40),(.50,.48,.47),(.58,.53,.46)][i]),x,y0,1,q)
    return I
import json as _j
WA=_j.load(open('/tmp/wa/package/countries-50m.json')) if os.path.exists('/tmp/wa/package') else None
def _ark():
    sc,tr=WA['transform']['scale'],WA['transform']['translate']; O=[]
    for a in WA['arcs']: q=np.cumsum(np.array(a,float),0); O.append(q*sc+tr)
    return O
_AR=_ark()
def halka_(ix): return np.concatenate([(_AR[i] if i>=0 else _AR[~i][::-1])[(0 if k==0 else 1):] for k,i in enumerate(ix)])
def harita_yap(lon,lat,der,ad,w=2688,h=1512):
    """gercek kiyi cizgisi; der: ekranin yuksekligi (derece)"""
    k=h/der; kx=k*cos(math.radians(lat)); f=lambda p:np.stack([(p[:,0]-lon)*kx+w/2,(lat-p[:,1])*k+h/2],1); su,c=ctx(w,h); c.set_source_rgb(1,0,0); sm2,c2=ctx(w,h); c2.set_source_rgb(1,1,1); sn,c3=ctx(w,h); c3.set_line_join(cairo.LINE_JOIN_ROUND)
    for g in WA['objects']['countries']['geometries']:
        pol=[g['arcs']] if g['type']=='Polygon' else g['arcs'] if g['type']=='MultiPolygon' else []; sec=g['properties']['name']==ad
        for P in pol:
            hs=[f(halka_(r)) for r in P]
            if hs[0][:,0].max()<-50 or hs[0][:,0].min()>w+50 or hs[0][:,1].max()<-50 or hs[0][:,1].min()>h+50: continue
            for C_ in ([c]+([c2] if sec else [])+[c3]):
                for q in hs: C_.move_to(*q[0]); [C_.line_to(*z) for z in q[1:]]; C_.close_path()
                if C_ is c3: c3.set_line_width(5 if sec else 1.8); c3.set_source_rgba(*((.98,.93,.80,1) if sec else (.22,.17,.12,.55))); c3.stroke()
                else: C_.fill()
    kara=dizi(su)[...,3]; se=dizi(sm2)[...,3]; ci=dizi(sn); n=cv2.resize(gur(512,(4,8,16,32,64,128),5),(w,w))[:h]; n2=cv2.resize(gur(512,(8,16,32,64,128,256),8),(w,w))[:h]; gx=cv2.Sobel(cv2.GaussianBlur(n,(0,0),2),cv2.CV_32F,1,0,ksize=5)-cv2.Sobel(cv2.GaussianBlur(n,(0,0),2),cv2.CV_32F,0,1,ksize=5)*-1; sh=np.clip(1-gx*1.6,.62,1.35)[...,None]; yv=np.mgrid[0:h,0:w][0]; la=np.abs(lat-(yv-h/2)/k)[...,None]
    col_=lambda l:np.interp(l[...,0],[0,6,14,24,34,45,60],np.arange(7)); ix=col_(la)+ (n2-.5)*1.6; pal=f32([(.20,.33,.13),(.38,.43,.19),(.66,.57,.32),(.80,.69,.45),(.55,.53,.30),(.31,.43,.20),(.27,.40,.22)]); lo=np.clip(ix,0,5.999); i0=lo.astype(int); fr=(lo-i0)[...,None].astype(f32); land=(pal[i0]*(1-fr)+pal[i0+1]*fr)*sh; ds=cv2.distanceTransform((kara<.5).astype(np.uint8),cv2.DIST_L2,5); d=np.clip(ds/170,0,1)[...,None]; sea=(f32([.16,.42,.52])*(1-d**.6)+f32([.035,.13,.25])*d**.6)*(1+.10*(n2[...,None]-.5)); A=kara[...,None]; I=sea*(1-A)+land*A; I=I*(1+.32*se[...,None]); I=I*(1-ci[...,3:])+ci[...,:3]; return I.astype(f32)
_H={}
def hrt(ad,*a):
    if ad not in _H: _H[ad]=harita_yap(*a)
    return _H[ad]
def harita(t,ad,par,ig,z0,z1,D,yaz_):
    M=hrt(ad,*par); lon,lat,der=par[:3]; h,w=M.shape[:2]; k=h/der; px,py=(ig[0]-lon)*k*cos(math.radians(lat))+w/2,(lat-ig[1])*k+h/2; e=sm(0,D*.95,t); z=L(z0,z1,e); cx,cy=L(w/2,px,e),L(h/2,py,e); cx,cy=np.clip(cx,W/2/z,w-W/2/z),np.clip(cy,H/2/z,h-H/2/z); I=cv2.warpAffine(M,f32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]),(W,H),flags=cv2.INTER_LINEAR if z>=1 else cv2.INTER_AREA).copy(); X,Y=(px-cx)*z+W/2,(py-cy)*z+H/2; q=sm(.25,.5,t); b=max(0,q+.18*sin(min(1,max(0,(t-.25)/.45))*3.14)); 
    for i in range(2):
        p=((t*.9+i*.5)%1); 
        if t>.45: J=I.copy(); cv2.circle(J,(int(X*8),int(Y*8)),int((14+80*p)*8),(1,.86,.35),4,cv2.LINE_AA,3); I+=(J-I)*(1-p)*.8
    if b>.02:
        g=lambda a:(int(a[0]*8),int(a[1]*8)); golge(I,X+12,Y+3,20*b,8*b,.6,6); S=46*b; Y0=Y-S*1.75; pts=np.array([(X+S*cos(a)*.98,Y0+S*sin(a)) for a in np.linspace(2.65,2.65+4.12,40)]+[(X,Y)]); cv2.fillPoly(I,[(pts*8).astype(np.int32)],(.86,.20,.13),cv2.LINE_AA,3); cv2.polylines(I,[(pts*8).astype(np.int32)],True,(.10,.03,.03),5,cv2.LINE_AA,3); cv2.circle(I,g((X,Y0)),int(S*.40*8),(1,.95,.86),-1,cv2.LINE_AA,3); bas(I,yazi(yaz_,64,(1,.97,.88),6),X,Y0-S-52,.6+.4*q,q)
    return I
def p3(t,T,D): return harita(t,'KENYA',(22,3,62,'Kenya'),(35.75,3.9),.74,1.30,D,'KENYA')
def p4(t,T,D): # tasa vuran
    k=sm(0,D,t); I=savan((0,1.5,0),(-2+1.2*k,2.0,12),T,bul=7); z=1.12+.05*k; tek(I,'h1',t%2.0,920,1090+30*k,z,AY); 
    for v in np.arange(.0,D,1/1.9): yonga(I,880,760,t-v,5,int(v*100),.8)
    return I
def p5(t,T,D): k=sm(0,D,t); I=savan((0,1.5,0),(3-1.0*k,2.0,12),T,bul=8); z=1.16+.20*k; tek(I,'h2',t,960,1100+95*k,z,AY); return I
def yurug(I,t,cam,bak,fov,liste,z0,X0,hiz,amb):
    for ad,dx,h_ in liste:
        x=X0-hiz*t-dx; X,Y,s=iz((x,yumus(x,z0),z0),cam,bak,fov); o=s*h_/818; golge(I,X+s*.35,Y,s*.62,s*.07,.45,max(3,s*.05)); tek(I,ad,t+dx*.37,X,Y+41*o,o,amb,dongu=True)
def p6(t,T,D): # bizden baska kimse
    c=(20-1.0*t,1.3,-9); b=(c[0]-.4,1.75,0); I=savan(c,b,T,yari=False,fov=.44,ag=False); agaclar(I,c,b,.44,[(x+18,z,q) for x,z,q in SAV]); yurug(I,t,c,b,.44,[('w1',0,1.35),('w2',1.5,1.25)],0,19.2,1.15,AY); return I
def p7(t,T,D): # tas kiriliyor
    k=sm(0,D,t); I=savan((0,1.5,0),(1,1.5,12),T,bul=11); z=1.22; tek(I,'h3',t,728,1100,z,AY); u=t-1.0 
    if u>0: yonga(I,700,640,u,16,77,1.6)
    if 0<u<1.0: a=don_im(tasciz(74,.75,0,1,31),-260*u); bas(I,a,740+330*u,640-300*u+900*u*u)
    return I
def dalp(w=2300,h=330):
    r=np.random.default_rng(3); su,c=ctx(w,h); 
    for i in range(130): y=h*.24+i*(h*.52)/130; q=i/130; l=.45+.75*sin(q*3.0+.25); c.set_source_rgb(.50*l,.36*l,.22*l); c.rectangle(0,y,w,3); c.fill()
    for i in range(150): x=r.uniform(0,w); y=r.uniform(h*.27,h*.72); c.set_source_rgba(.14,.09,.06,.5); c.set_line_width(r.uniform(1,4)); c.move_to(x,y); c.curve_to(x+30,y+r.normal(0,5),x+60,y+r.normal(0,5),x+r.uniform(60,170),y+r.normal(0,4)); c.stroke()
    c.set_line_width(9); c.set_source_rgb(.08,.055,.05)
    for y in(h*.24,h*.765): c.move_to(-9,y); c.line_to(w+9,y); c.stroke()
    return dizi(su)
DALP=dalp()
def p8(t,T,D): # kirik kenar keser
    I=savan((30,y_(30,30,.95),29),(30,y_(30,30,.1),30.5),T,ag=False,bul=7,fov=.40,E=.72); q=sm(.15,1.0,t); ac=sm(.85,1.25,t); m=960; w=DALP.shape[1]; golge(I,960,800,760,40,.55,30)
    for sg in(-1,1):
        a=DALP[:,:w//2].copy() if sg<0 else DALP[:,w//2:].copy(); xk=w//2-1 if sg<0 else 0; h=a.shape[0]
        yk=np.arange(h)[:,None]; e=np.arange(w//2)[None]; d=(w//2-e if sg<0 else e); iv=np.clip((d-6-7*np.abs(np.sin(yk*.21)*np.sin(yk*.077)))/2,0,1)[...,None]; gec=(yk/h<.20+.62*q)[...,None]; a=np.where(gec,a*iv,a); ic=((d<34)&(d>4)&(yk>h*.26)&(yk<h*.75))[...,None]&gec; a=np.where(ic&(a[...,3:]>.5),f32([.87,.76,.52,1]),a).astype(f32); bas(I,a,m+sg*(w/4+46*ac),640+10*ac)
    yy_=640-150+190*q+ (sin(t*34)*7 if q<1 else 0); xx_=960+sin(t*17)*46*(q<1)*(q>0); F_=don_im(tasciz(170,.72,0,1,31,(.66,.60,.52)),176); bas(I,F_,xx_+120*ac,yy_-150-120*ac); return I
def p9(t,T,D): k=sm(0,D,t); I=savan((40,y_(40,0,1.5),0),(38+1.6*k,2.2,12),T,bul=8,gun=(-.8,.7),gg=1.2,E=.74); tek(I,'i1',t,960,1090+50*k,1.14+.10*k,(1.0,.92,.82)); return I
CHIP=[(.20,'c'),(.76,'t'),(1.60,'c'),(2.24,'t'),(2.92,'c'),(3.24,'c'),(3.64,'c'),(4.0,'c'),(4.56,'c')]
def p10(t,T,D): # yont, cevir
    k=sm(0,D,t); I=savan((40,y_(40,0,1.5),0),(38,2.0,12),T,bul=14,gun=(-.8,.7),gg=1.2,E=.62); tek(I,'i1',.6,960,1430,1.75,(.80,.72,.64),bul=9); n=sum(1 for a,q in CHIP if q=='c' and t>=a); m=[0,.14,.30,.46,.62,.78,.90,1.][n]; dn=0; cv=1.
    for a,q in CHIP:
        if q=='t' and t>a: e=sm(a,a+.42,t); dn+=.85*e; cv*=(1-2*e)
    dn=dn*(1-sm(2.6,4.4,t)); sars=sum(exp(-(t-a)*16)*(1 if t>=a else 0) for a,q in CHIP if q=='c'); R=265; cv=cv if abs(cv)>.06 else .06; bas(I,tasciz(R,m,dn+.03*sars,cv,1,(.64,.55,.44)),960,500+10*sars,1+.03*k)
    for j,(a,q) in enumerate(CHIP):
        if q=='c': an=[-.9,-2.2,-.4,-2.7,-1.6,-.7,-2.4][sum(1 for b,z in CHIP[:j] if z=='c')]; yonga(I,960+cos(an)*R*.95,500+sin(an)*R*.95,t-a,13,j*7,1.7)
    if t>4.6: 
        g=sm(4.6,4.75,t)*(1-sm(4.75,5.2,t)); x,y=960,500-R*1.36*1.0; [cv2.line(I,(int(x-dx*70*g),int(y-dy*70*g)),(int(x+dx*70*g),int(y+dy*70*g)),(1,.97,.85),3,cv2.LINE_AA) for dx,dy in((1,0),(0,1))]
    return I
def p11(t,T,D): # el baltasi
    k=sm(0,D,t); I=savan((40,y_(40,0,1.5),0),(38,3.2,12),T,bul=10,gun=(-.8,.7),gg=1.4,E=.70); g=cv2.resize(hale(960,470,430),(W,H))[...,None]; I+=g*f32([.34,.25,.12]); bas(I,tasciz(300,1,.10*sin(t*2.2),1-.10*sin(t*2)**2,1,(.68,.59,.47)),960,500-14*k,.92+.10*k); return I
ESIT=[('e1',(1.0,.94,.86),(0,1)),('e2',(.96,.96,.94),(1,.4)),('e3',(.90,.93,1.0),(.3,1)),('e4',(1.0,.94,.86),(-.6,1))]
def p12(t,T,D): # ayni balta, degisen insanlar
    i=min(3,int(t/(D/4))); u=t-i*D/4; ad,am,gn=ESIT[i]; I=savan((10+25*i,y_(10+25*i,0,1.5),0),(8+25*i,2.1,12),T+i*7,bul=8,gun=gn,kizil=[1,.8,.25,.5][i],ag=i<2,E=[.80,.78,.70,.76][i]); tek(I,ad,u,960,1100,1.18,am); return I
def ofis():
    su,c=ctx(W,H); r=np.random.default_rng(4); g=cairo.LinearGradient(0,0,W,H); g.add_color_stop_rgb(0,.23,.27,.34); g.add_color_stop_rgb(1,.12,.14,.19); c.set_source(g); c.paint()
    c.set_source_rgb(.52,.66,.80); c.rectangle(110,90,560,560); c.fill()
    for i in range(16): x=120+i*34; h=r.uniform(90,330); c.set_source_rgb(*[q*r.uniform(.8,1.1) for q in(.30,.37,.47)]); c.rectangle(x,650-h,32,h); c.fill(); [(c.set_source_rgba(1,.88,.55,.8),c.rectangle(x+6+12*(j%2),660-h+j*13,6,7),c.fill()) for j in range(int(h/14)-1) if r.random()<.55]
    c.set_source_rgb(.09,.10,.13); [(c.rectangle(*q),c.fill()) for q in((100,80,580,14),(100,640,580,14),(100,80,14,574),(666,80,14,574),(384,80,10,574))]
    for y in(170,360,550):
        c.set_source_rgb(.38,.27,.19); c.rectangle(1290,y,560,18); c.fill(); x=1305
        while x<1800: w=r.uniform(16,44); h=r.uniform(80,150); c.set_source_rgb(*r.uniform(.22,.72,3)); c.rectangle(x,y-h,w,h); c.fill(); x+=w+4
    c.set_source_rgb(.31,.23,.17); c.rectangle(0,900,W,180); c.fill(); c.set_source_rgb(.06,.07,.09); c.rectangle(1230,640,430,262); c.fill(); c.set_source_rgb(.13,.30,.36); c.rectangle(1244,654,402,234); c.fill()
    for j in range(13): c.set_source_rgb(*[(.45,.85,.75),(.9,.75,.4),(.6,.7,.95)][j%3]); c.rectangle(1262+18*(j%4),670+j*16,r.uniform(70,250),6); c.fill()
    return cv2.GaussianBlur(dizi(su)[...,:3],(0,0),7)
OFIS=None
def p13(t,T,D): # guncelleme istemedi
    global OFIS
    if OFIS is None: OFIS=ofis()
    k=sm(0,D,t); z=1.05+.04*k; I=cv2.warpAffine(OFIS,f32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H)).copy(); I+=cv2.resize(hale(1450,770,260),(W,H))[...,None]*f32([.05,.14,.16])*(1+.15*sin(T*9)); tek(I,'e5',t,960,1100+16*k,1.18+.03*k,(.90,.92,.97)); return I
# ---------- 3. bolum: kivilcim
def gece(cam,bak,T,bul=8,E=1.05,gg=.35,**k): return zemin(cam,bak,k.pop('fov',.43),T,gun=k.pop('gun',(.5,1)),gg=gg,E=E,bul=bul,**k)
def dumanl(I,x,y,T,g,boy=560,gen=1.,renk=(.42,.45,.52)):
    if g<=0: return
    a=np.zeros((H//4,W//4),f32)
    for i in range(30): p=((T*.36+i/30)%1); cv2.circle(a,(int((x+(sin(p*6+i*.2+T)*46*p-p*80)*gen)/4),int((y-p*boy)/4)),max(1,int((3+p*17)*gen)),float((1-p)*.55*min(1,p*8)),-1,cv2.LINE_AA)
    a=np.clip(cv2.resize(cv2.GaussianBlur(a,(0,0),5),(W,H))*1.9,0,1)[...,None]*g; I*=1-a; I+=f32(renk)*a
def q1(t,T,D): # biri uyudu
    k=sm(0,D,t); s=1-sm(1.05,1.7,t); I=gece((60,y_(60,0,1.4),0),(62-.5*k,1.9,12),T,E=L(.95,1.12,s)); z=1.14+.08*k; x,y=930,1100+50*k; B=bilgi('u1'); uc=B['uc'][min(int(t*12),B['n']-1)]; fx=x+(uc[0]-600)*z; fy=y-(900-uc[1])*z; tek(I,'u1',t,x,y,z,(.38,.43,.56),(fx+10,fy-90,1.7*s*titre(T))); alevkoy(I,fx,fy+14,300*max(.05,s)**.6,T,max(.3,s),-.15) if s>.04 else 0; dumanl(I,fx,fy,T,.45*sm(1.2,1.9,t)); return I
def q2(t,T,D): # ates oldu
    I=gece((61,y_(61,3,.9),1.6),(61,y_(61,3,.1),3.2),T,bul=3,fov=.40,E=.95); k=sm(0,D,t); golge(I,960,760,420,60,.55,24)
    for i,(x,y,a,l) in enumerate([(820,720,20,430),(1100,730,-24,420),(960,690,4,470),(900,770,-8,400)]): 
        c_,s_=cos(math.radians(a)),sin(math.radians(a)); p=np.array([(x-l/2*c_,y-l/2*s_),(x+l/2*c_,y+l/2*s_)]); 
        for w_,c in((58,(.05,.035,.03)),(48,(.17,.13,.115)),(20,(.27,.22,.20))): q=p-[0,(48-w_)*.22]; cv2.line(I,tuple(int(v*8) for v in q[0]),tuple(int(v*8) for v in q[1]),c,w_,cv2.LINE_AA,3)
    r=np.random.default_rng(2); s=(1-sm(.1,1.0,t))
    for i in range(46): x,y=960+r.normal(0,150),735+r.normal(0,24); g=s*(.5+.5*sin(T*6+i*1.7)); par(I,x,y,r.uniform(2,6),(1.1*g,.36*g,.05*g))
    I+=cv2.resize(hale(960,730,190),(W,H))[...,None]*f32([.55,.16,.03])*s; dumanl(I,960,680,T,.62,620,1.5); return I
def q3(t,T,D): # kimse konusmuyor
    k=sm(0,D,t); I=gece((60,y_(60,0,1.4),0),(59,1.9,12),T,gg=.55,E=1.2,gun=(-.4,1)); 
    for ad,x,y,o in(('n2',560-16*k,1040,.88),('n3',1370+16*k,1040,.88),('n1',240-26*k,1120,1.02),('n4',1690+26*k,1120,1.02)): tek(I,ad,t,x,y+40,o,(.50,.55,.68))
    tek(I,'n0',t,960,1100+20*k,1.04+.05*k,(.72,.74,.82)); return I
def q4(t,T,D): # sinirli
    k=sm(0,D,t); I=gece((63,y_(63,0,1.3),0),(61+1.2*k,1.7,12),T,E=1.15,gg=.45); z=1.10+.10*k; tek(I,'s4',t,960,1090+50*k,z,(.82,.83,.92))
    for v in np.arange(0,D,1/2.1): yonga(I,900,790,t-v,4,int(v*90),.7)
    return I
def q5(t,T,D): k=sm(0,D,t); I=gece((63,y_(63,0,1.3),0),(65-1.2*k,1.9,12),T,E=1.15,gg=.45); tek(I,'s5b',t,930,1100+60*k,1.16+.10*k,(.86,.86,.93)); return I
def el(t,T,ad,am,vs,n=0,say=0,v0=0):
    I=gece((63,y_(63,0,1.3),0),(63,1.4,12),T,E=.95,bul=11,gg=.3); tek(I,ad,(t+v0)%2.0,728,1100,1.22,am)
    for v in vs: 
        yonga(I,700,640,t-v,3,int(v*70),.7)
        if n: kiv(I,700,650,t-v,n,int(v*50)+3,om=.5)
    return I
def q6(t,T,D): return el(t,T,'s6b',(.76,.78,.87),[.45],0,v0=.55)
def q7(t,T,D): # kivilcim sicradi
    I=gece((63,y_(63,0,1.3),0),(62,1.8,12),T,E=.95,gg=.3); k=sm(0,D,t); g=exp(-t*2.2); fx,fy=930,840; tek(I,'s7',t,960,1100+25*k,1.18+.05*k,(.56,.60,.72),(fx,fy-60,1.1*g)); kiv(I,fx,fy,t*.45,46,11,v=900,ac=.75,om=.62,ger=1100,b=6); return I
def q8(t,T,D): # small, orange, gone
    I=gece((63,y_(63,2.6,.55),2),(63,y_(63,2.6,.05),2.9),T,bul=4,fov=.42,E=.72); e=min(1,t/1.35); x=700+420*e; y=170+520*e*e; g=1 if t<1.35 else max(0,1-(t-1.35)/.45); g*=.85+.15*sin(T*31)
    if g>0:
        I+=cv2.resize(hale(x,y,150),(W,H))[...,None]*f32([.80,.33,.07])*g*.9
        for i in range(10): u=max(0,e-.018*i); par(I,700+420*u,170+520*u*u,10-i*.8,(1.3*g*(1-i*.08),.66*g*(1-i*.09),.18*g*(1-i*.1))) if t<1.35 or i==0 else 0
    dumanl(I,1120,690,T,.30*sm(1.6,1.9,t),260,.5); return I
def yuva(s=3,w=1100,h=560):
    su,c=ctx(w,h); r=np.random.default_rng(s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for kat,(n,l0,sp) in enumerate(((260,.42,1.),(320,.72,.92),(260,1.0,.78))):
        for _ in range(n):
            a=r.uniform(0,6.28); R1=r.uniform(.55,1)*sp; x=w/2+cos(a)*w*.36*R1; y=h*.60+sin(a)*h*.24*R1-kat*8; d=a+1.57+r.normal(0,.5); q=r.uniform(60,190); l=l0*r.uniform(.75,1.15); c.set_line_width(r.uniform(2,5)); c.set_source_rgb(.74*l,.60*l,.34*l); c.move_to(x-cos(d)*q/2,y-sin(d)*q*.22); c.curve_to(x,y+r.normal(0,16),x,y+r.normal(0,16),x+cos(d)*q/2+r.normal(0,20),y+sin(d)*q*.22+r.normal(0,18)); c.stroke()
    return dizi(su)
def yuva2(s=8,w=1100,h=560):
    su,c=ctx(w,h); r=np.random.default_rng(s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(420): l=.30+.42*i/420; x=w/2+r.normal(0,105); y=h*.62+r.normal(0,22)-i*.02; d=r.uniform(0,3.14); q=r.uniform(50,150); c.set_line_width(r.uniform(2,4.5)); c.set_source_rgb(.76*l,.61*l,.34*l); c.move_to(x-cos(d)*q/2,y-sin(d)*q*.18); c.curve_to(x,y+r.normal(0,12),x,y,x+cos(d)*q/2,y+sin(d)*q*.18); c.stroke()
    return dizi(su)
YV=yuva(); _q=yuva2(); YV=_q*(1-YV[...,3:])+YV
def par(I,x,y,R,c):
    if 0<=x<W and 0<=y<H: a=I[int(y),int(x)]; cv2.circle(I,(int(x*8),int(y*8)),int(max(1,R)*8),tuple(float(max(p,q)) for p,q in zip(c,a)),-1,cv2.LINE_AA,3)
def yuvasahne(T,am=(.62,.66,.80),z=1.,kor=0,x=960,y=690):
    I=gece((63,y_(63,2.6,.6),2),(63,y_(63,2.6,.08),2.95),T,bul=5,fov=.42,E=.85); golge(I,x,y+70,430*z,80*z,.65,26); a=YV.copy(); a[...,:3]*=f32(am); bas(I,a,x,y,z); 0
    return I
def q9(t,T,D): # kuru ot, olmuyor. vuruslar .35, 1.2 ; Nothing 2.55
    I=yuvasahne(T); k=sm(0,D,t)
    for v in(.35,.85,1.35,1.85): kiv(I,960,330,t-v,26,int(v*31),v=330,yon=1.4,ac=.5,om=.85,ger=700,b=4)
    for i,v in enumerate((.35,.85,1.35,1.85)):
        u=t-v-.5
        if 0<u<.7: x=960+[-60,40,-20,70][i]; g=(1-u/.7); I+=cv2.resize(hale(x,690,40),(W,H))[...,None]*f32([.7,.24,.04])*g
    return I
def q10(t,T,D): I=gece((63,y_(63,0,1.3),0),(64,1.7,12),T,E=1.05,gg=.4); tek(I,'s8b',t,960,1100,1.18+.03*t,(.82,.83,.92)); return I
def q11(t,T,D): return el(t,T,'s6b',(.76,.78,.87),[.45],30,v0=.55)
def q12(t,T,D): # yine olmadi, tekrar
    if t<.62: I=yuvasahne(T,x=1010,z=1.12); dumanl(I,1010,680,T,.0); r=0; return I
    return el(t-.62,T,'s6b',(.76,.78,.87),[.40],44,v0=.60)
def q13(t,T,D): # Smoke
    I=yuvasahne(T,z=1.08); k=sm(0,.9,t); g=(.55+.45*k)*(.88+.12*sin(T*11)); I+=cv2.resize(hale(960,690,120+60*k),(W,H))[...,None]*f32([.95,.34,.06])*g; r=np.random.default_rng(1)
    for i in range(24): x,y=960+r.normal(0,46),692+r.normal(0,12); q=g*(.5+.5*sin(T*7+i)); par(I,x,y,r.uniform(2,6),(1.25*q,.50*q,.10*q))
    dumanl(I,960,670,T,.30+.55*k,640,1.3,(.60,.60,.64)); return I
def q14(t,T,D): I=gece((63,y_(63,0,1.3),0),(62,1.7,12),T,E=1.05,gg=.45); k=sm(0,D,t); tek(I,'s9',t+.15,960,1100,1.20+.04*k,(.56,.58,.68),(960,1010,1.15*titre(T))); dumanl(I,960,1040,T,.42,760,1.6,(.62,.60,.60)); return I
def r1(t,T,D): return harita(t,'BARNHAM',(0,53.5,17,'United Kingdom'),(.75,52.37),.74,1.45,D,'BARNHAM')
KAZ=None
def r2(t,T,D): # kazi alani: yanmis kil, balta, pirit
    global KAZ
    cx=L(0,1500,sm(.9,2.0,t)*.5+sm(2.6,3.7,t)*.5); wx=cx/1500*1.75; I=zemin((90-wx,y_(90,60,1.25),59),(90-wx,y_(90,60,0),60.25),.42,T,gun=(.5,.6),gg=.2,sis=.0007,E=.62,gunduz=1,kizil=.45,yari=False)
    if KAZ is None:
        su,c=ctx(900,620); r=np.random.default_rng(6)
        for i in range(420): a=r.uniform(0,6.28); q=r.uniform(0,1)**.6; l=r.uniform(.7,1.1); c.set_source_rgba(.66*l,.27*l,.16*l,.22*(1.15-q)); c.arc(450+cos(a)*q*330,310+sin(a)*q*190,r.uniform(18,62),0,7); c.fill()
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(26): x,y=450+r.normal(0,170),310+r.normal(0,95); c.move_to(x,y); [c.line_to(x:=x+r.normal(0,34),y:=y+r.normal(0,24)) for _ in range(5)]; c.set_line_width(r.uniform(2,5)); c.set_source_rgba(.17,.07,.05,.75); c.stroke()
        for i in range(60): c.arc(450+r.normal(0,190),310+r.normal(0,105),r.uniform(2,7),0,7); c.set_source_rgba(.07,.05,.05,.8); c.fill()
        KAZ=dizi(su)
    X=lambda x:x-cx; bas(I,KAZ,X(960),500,1.05); 
    for i,(x,y,m) in enumerate([(1560,470,-24),(1900,540,17)]):
        q=sm(1.75+.25*i,2.05+.25*i,t); golge(I,X(x)+16,y+20,150,170,.45*q,16); bas(I,don_im(tasciz(150,1,0,1,1+i,(.56,.47,.38),True),m),X(x),y,.9+.1*q,q)
    for i,(x,y) in enumerate([(2330,470),(2560,585)]):
        q=sm(3.25+.22*i,3.45+.22*i,t)
        if q>0:
            xx_=X(x); golge(I,xx_+6,y+10,34,16,.5*q,6); p=np.array([(-26,8),(-14,-20),(12,-24),(28,-4),(18,20),(-10,22)])*1.15; cv2.fillPoly(I,[((p*q+[xx_,y])*8).astype(np.int32)],(.80,.63,.24),cv2.LINE_AA,3); cv2.fillPoly(I,[((p[[1,2,3]]*q+[xx_,y])*8).astype(np.int32)],(.98,.87,.52),cv2.LINE_AA,3); cv2.polylines(I,[((p*q+[xx_,y])*8).astype(np.int32)],True,(.12,.07,.03),4,cv2.LINE_AA,3); s=max(0,sin(t*5+i*2)); [cv2.line(I,(int(xx_-14-a*34*s),int(y-22-b*34*s)),(int(xx_-14+a*34*s),int(y-22+b*34*s)),(1,.98,.86),3,cv2.LINE_AA) for a,b in((1,0),(0,1))]; J=I.copy(); cv2.circle(J,(int(xx_),int(y)),66,(1,.95,.80),5,cv2.LINE_AA); I+=(J-I)*.85*q
    for y in(215,800): cv2.line(I,(-5,int(y+3)),(W+5,int(y+9)),(.30,.22,.14),3,cv2.LINE_AA); cv2.line(I,(-5,int(y-3)),(W+5,int(y+3)),(.93,.90,.80),4,cv2.LINE_AA)
    for x in(-200,430,1230,2060,2860): cv2.line(I,(int(X(x)),-5),(int(X(x))+8,H+5),(.93,.90,.80),4,cv2.LINE_AA)
    return I
def r3(t,T,D): # birisi tasidi
    c=(140-1.1*t,1.15,-5.2); b=(c[0]-.25,1.35,0); I=savan(c,b,T,yari=False,fov=.42,ag=False,kizil=.30,E=.76); yurug(I,t,c,b,.42,[('w3',0,1.62)],0,140.1,1.2,GUN); return I
def r4(t,T,D): # cakmakli kadin
    k=sm(0,D,t); I=savan((120,y_(120,0,1.5),0),(121.5-1.2*k,2.0,12),T,bul=8,ag=False,kizil=.30,E=.76); z=1.14+.10*k; x,y=940,1100+55*k; tek(I,'c1',t,x,y,z,GUN); px,py=x+165*z,y-405*z
    s=max(0,sin((t-.9)*2.4))**6
    if s>.02 and t>.9: [cv2.line(I,(int(px-a*60*s),int(py-b*60*s)),(int(px+a*60*s),int(py+b*60*s)),(1,.97,.80),4,cv2.LINE_AA) for a,b in((1,0),(0,1))]
    return I
def r5(t,T,D): # artik yakabiliyorsun
    k=sm(0,D,t); I=zemin((60,y_(60,0,1.4),0),(59+1.*k,1.9,12),.45,T,(60,y_(60,5,.6),5),1.5,(-.4,1),.4,bul=8); fx,fy=960,900; [kisi(I,ad,.4+t,x,y,o,(fx,fy-120,1.75*titre(T)),(.30,.35,.47),bul=b,ayna=ay) for ad,x,y,o,b,ay in(('g3',610-10*k,1110,.92,1,1),('g1',1330+10*k,1120,.92,1,1),('g4',1660+20*k,1210,1.14,0,0),('g2',270-20*k,1200,1.12,0,0))]; alevkoy(I,fx,1150,600,T,1,.06); return I
def r6(t,T,D): # islak, ruzgarli
    k=sm(0,D,t); I=zemin((63,y_(63,0,1.3),0),(62+1.*k,1.8,12),.43,T,gun=(.5,1),gg=.35,E=1.05,bul=8); tek(I,'s4',t+.2,960,1095+40*k,1.12+.08*k,(.76,.78,.87),isla=.8,cep=True); _at[:]=[-9999,0]; yagmur(I,T,1.15); sicra(I,T,'s4',(760,1180),46,1.0,0); return I
def r7(t,T,D): # kaybetmek istemiyorsun
    k=sm(0,D,t); z=1.40+.12*k; I=zemin((0,1.3,0),(3-.6*k,1.6,12),.42,T,(1.4,.8,4),1.1,(-.6,1),.4,bul=9); u=2.4+t; x,y=960,1100+260*1; B=bilgi('s8'); uc=B['uc'][min(int(u*12),B['n']-1)]; y=1330; fx=x+(uc[0]-600)*z; fy=y-(900-uc[1])*z; dy=max(0,fy-760); y-=dy; fy-=dy; y=max(y,1082); fy=y-(900-uc[1])*z; tek(I,'s8',u,x,y,z,(.24,.30,.42),(fx-60,fy-70,1.85*titre(T)),isla=.6); alevkoy(I,fx-6,fy+10,290,T,.95,-.15-.06*sin(T*4)); yagmur(I,T,.9,(fx,fy,.8,1)); I*=1-sm(1.35,1.62,t); return I
SAHNE[-1]=(30.20,31.875,s15)
SAHNE+=[(31.875,33.5,p1),(33.5,34.5,p2),(34.5,36.2,p3),(36.2,40.05,p4),(40.05,42.2,p5),(42.2,44.25,p6),(44.25,46.7,p7),(46.7,48.5,p8),(48.5,53.0,p9),(53.0,58.05,p10),(58.05,59.25,p11),(59.25,64.35,p12),(64.35,66.3,p13),
(66.3,68.65,q1),(68.65,70.05,q2),(70.05,71.55,q3),(71.55,74.8,q4),(74.8,78.6,q5),(78.6,79.85,q6),(79.85,81.95,q7),(81.95,84.05,q8),(84.05,86.55,q9),(86.55,87.55,q10),(87.55,88.7,q12),(88.7,89.5,q11),(89.5,90.05,q13),(90.05,90.6,q14),
(90.6,92.65,r1),(92.65,98.3,r2),(98.3,101.25,r3),(101.25,105.85,r4),(105.85,107.7,r5),(107.7,111.2,r6),(111.2,112.85,r7)]
