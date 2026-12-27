"""Anime karakter: govde/iskelet toon.py'den, kafa ozel; goz-kas-burun-agiz yuzeye oturan 2B cizim"""
from toon import *; import toon, cizgi, cv2
from scipy.interpolate import PchipInterpolator as Pc
Yk=[0,.03,.08,.15,.25,.35,.45,.55,.65,.75,.85,.93,.98,1]
Wk=[.0,.075,.140,.215,.305,.368,.398,.410,.408,.385,.315,.215,.115,0]
Zf=[.300,.360,.385,.390,.392,.392,.392,.405,.412,.392,.325,.225,.115,-.02]
Zb=[.290,.150,.020,-.09,-.21,-.32,-.40,-.44,-.455,-.435,-.36,-.255,-.14,-.03]
w_,f_,b_=Pc(Yk,Wk),Pc(Yk,Zf),Pc(Yk,Zb)
def yuzey(x,y):
    """on yuz: (x,y) -> z; kafa yuksekligi=1, cene 0"""
    w=np.maximum(w_(y),1e-4); u=np.clip(np.abs(x)/w,0,1); c=(1-u**2.25)**(1/2.25); m=(f_(y)+b_(y))/2; h=(f_(y)-b_(y))/2
    return m+h*c+burun_(x,y)
burun_=lambda x,y:.050*np.exp(-(x/.026)**2-((y-.262)/np.where(y>.262,.075,.022))**2)
_yt=np.linspace(-.2,1.3,601)
class Anime(Kisi):
    sakal=False
    def uz(s,P):
        """kafa birimi -> uzatilmis yuz: alt yuz (goz alti) uzar, en daralir"""
        P=np.array(P,float); a,b,en=s.T_.get('uzun',(1.36,1.05,.90)); eg=b+(a-b)/(1+np.exp((_yt-.36)/.035)); c=np.cumsum(eg)*(_yt[1]-_yt[0]); c-=np.interp(0,_yt,c); P[...,1]=np.interp(P[...,1],_yt,c); P[...,0]*=en; return P
    def _kafatasi(s,R,c,T): return R
    def _kur(s,ten,goz,sac,tunik,pant,bot,kus,sakal):
        R=s.R; ten=np.array(ten); s.rk=dict(goz=np.array(goz),sac=np.array(sac),ten=ten); mp=-np.ones(len(V),int)
        P=R[np.unique(np.array(F['body']))]; Pw=wh[np.unique(np.array(F['body']))]; q=P[(Pw>.9)&(np.abs(P[:,0])<.1)&(P[:,2]>s.gozc['l'][2]-.3)]; cene=q[:,1].min(); on=q[np.abs(q[:,1]-s.gozc['l'][1])<.25][:,2].max()
        s.HH=s.T_.get('boyK',2.66); s.C0=np.array([0,cene-.04,on-.392*s.HH+.02])
        TEN=s.mz('ten',ten,.5,vc=True)
        # boyun + eller
        el=sum(W[b] for q in'LR' for b in I.kol('wrist.'+q)); kolw=sum(W['lowerarm02.'+q] for q in'LR'); gor=((wn>.02)&(R[:,1]<cene+.75)&(R[:,1]>5.0)&(wh<.75))|(el>.22)|((R[:,1]>5.4)&(np.abs(R[:,0])<.9)&(R[:,1]<cene+.3)&(wh<.6))
        Fb=[f for f in F['body'] if gor[f].all()]; u=np.unique(np.array(Fb)); mp[u]=np.arange(len(u)); X=R[u].copy()
        by=(np.abs(X[:,0])<1.3)&(X[:,1]>5); tt=np.clip((X[:,1]-(cene-.30))/.55,0,1); tt=tt*tt*(3-2*tt)*by; X[:,0]*=1-.38*tt; zc=s.C0[2]-.02*s.HH; X[:,2]=zc+(X[:,2]-zc)*(1-.42*tt)
        o=s.ob('ten',X*.1,[[mp[i] for i in f] for f in Fb],TEN,2,0,np.tile(ten,(len(u),1))); s.parc.append((o,X,s.wm[u],None))
        # kafa kabugu
        ny,na=230,340; yy=.5-.5*np.cos(np.linspace(0,pi,ny)); th=np.linspace(-pi,pi,na,endpoint=False); Y,A=np.meshgrid(yy,th,indexing='ij'); n=2.25
        sp=lambda v:np.sign(v)*np.abs(v)**(2/n); m=(f_(Y)+b_(Y))/2; h=(f_(Y)-b_(Y))/2; x=w_(Y)*sp(np.sin(A)); z=m+h*sp(np.cos(A)); z=z+np.where(np.cos(A)>0,burun_(x,Y),0)
        G=np.stack([x,Y,z],-1).reshape(-1,3); Q=[[j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i] for j in range(ny-1) for i in range(na)]
        col=np.tile(ten,(len(G),1)); gx,gy,gz=G.T; az=np.degrees(np.arctan2(np.abs(gx),gz+.02))
        if sakal:
            ust=np.interp(az,[0,12,22,34,50,66,80],[.088,.092,.112,.150,.225,.33,.46]); b=np.clip((ust-gy)/.006+.5,0,1)*np.clip((84-az)/2,0,1)*(gz>-.08); col=col*(1-b[:,None])+np.array(sac)*1.25*b[:,None]
        s.sakal=sakal
        X=s.uz(G)*s.HH+s.C0; o=s.ob('yuz',X*.1,Q,TEN,0,0,col); s.parc.append((o,X,'bas',None))
        # kulak: standart kulagi tasi
        kul=np.abs(yukle('ears/l-ear-wing-incr')).sum(1); kul=kul>kul.max()*.02
        for sg in(() if s.T_.get('kadin') else (1,-1)):
            Fk=[f for f in F['body'] if kul[f].all()]; u=np.unique(np.array(Fk)); mp[:]=-1; mp[u]=np.arange(len(u)); K=V[u].copy(); K-=K[np.argsort(K[:,0])[:20]].mean(0); K*=1.12*s.HH/2.85; K[:,0]*=sg; K[:,1]*=1.1; K+=s.C0+s.uz([sg*.375,.385,-.055])*s.HH; Fk=[[mp[i] for i in f][::sg] for f in Fk]; o=s.ob('kulak',K*.1,Fk,TEN,1,0,np.tile(ten,(len(u),1))); s.parc.append((o,K,'bas',None))
        # ---- sac: iri sivri tutamlar
        N=s._nrm(X,Q); s.Xh,s.Nh=X,N; kd=KDTree(len(X)); [kd.insert(Vector(p),i) for i,p in enumerate(X)]; kd.balance(); s.kd=kd
        SAC=s.mz('sac',sac,.5); s.SAC=SAC; kap=(gy>np.interp(az,[0,30,55,75,95,130,180],[.80,.79,.70,.55,.40,.22,.16])); tk=np.array([f for f in Q if kap[f].all()]); u=np.unique(tk); mp2=-np.ones(len(X),int); mp2[u]=np.arange(len(u)); X2=(X+N*.05)[u]; o=s.ob('kapak',X2*.1,mp2[tk],SAC,0); s.parc.append((o,X2,'bas',None))
        (s.stil_k if s.T_.get('kadin') else s.stil)(SAC,X,N,G)
        s.goz={}; s._giy(tunik,pant,bot,kus)
    def kilit(s,kok,yon,L,ka,kivir=0,kalk=.0,uc=0,n=10,yc=8,cek=.0,incelik=.42):
        """tek tutam: kok (kafa birimi), yon, uzunluk; ucu sivri, bas yuzeyinden cikar"""
        H=s.HH; p=s.uz(kok)*H+s.C0; d=np.array(yon,float); d/=np.linalg.norm(d); L=L*H; ka=ka*H; pts=[];ns=[]
        for j in range(n+1):
            t=j/n; _,ix,_=s.kd.find(Vector(p)); nn=s.Nh[ix]; dist=(p-s.Xh[ix])@nn; q=p+nn*max(0,(.03*H+ka*.30)-dist); pts.append(q+nn*kalk*H*sin(pi*min(1,t*.9))); ns.append(nn)
            if t<uc or dist<.0: d=d-nn*(d@nn)*(1 if t<uc else .5)
            d=d+np.array([0,-1,0])*cek/n+np.array([kivir,0,0])/n; d/=np.linalg.norm(d); p=q+d*L/n
        P=[];Q=[]
        for j in range(n+1):
            t=j/n; tt=pts[min(j+1,n)]-pts[max(j-1,0)]; tt/=np.linalg.norm(tt); a=np.cross(tt,ns[j]); a/=max(1e-6,np.linalg.norm(a)); b=np.cross(a,tt); w=ka*min(1,.60+t*1.6)*(1-t**1.7)**.95+.002
            for c in range(yc): an=2*pi*c/yc; P.append(pts[j]+a*cos(an)*w+b*(sin(an)*w*incelik+ (.18*w if sin(an)>.9 else 0)))
        for j in range(n):
            for c in range(yc): Q.append([j*yc+c,j*yc+(c+1)%yc,(j+1)*yc+(c+1)%yc,(j+1)*yc+c])
        Q.append(list(range(yc))[::-1]); Q.append([n*yc+c for c in range(yc)]); return np.array(P),Q
    def stil(s,SAC,X,N,G):
        r=s.r; L=[]
        def yz(az,y): # kafa yuzeyinde nokta
            a=math.radians(az); n=2.25; f=lambda v:math.copysign(abs(v)**(2/n),v); m=(f_(y)+b_(y))/2; h=(f_(y)-b_(y))/2; return [float(w_(y))*f(sin(a)),y,float(m)+float(h)*f(cos(a))]
        # arka ve yan katmanlar (asagidan yukari)
        for y,n_,Lr,k,ck in((.36,9,.15,.060,1.2),(.48,11,.20,.070,1.0),(.62,12,.24,.080,.8),(.76,11,.28,.09,.55)):
            for i in range(n_):
                az=96+168*(i+.5*(int(y*50)%2))/n_ ; az=az+r.normal(0,3); q=yz(az,y); d=np.array([sin(math.radians(az))*.75,-.75 if y<.7 else -.25,cos(math.radians(az))*.75-.25]); L.append((q,d,Lr*r.uniform(.85,1.2),k*r.uniform(.9,1.15),dict(cek=ck*.4,uc=.45,kalk=.015)))
        # tepe: geriye/yana dogru dikenler
        kd_=s.T_.get('diken',1.)
        for y,azs,Lr,ka in((.78,range(-168,181,26),.27,.088),(.88,range(-150,181,30),.34,.105),(.955,range(-160,181,40),.36,.110)):
            for az in azs:
                if abs(az)<40 and y<.9: continue
                a=math.radians(az+r.normal(0,5)); q=yz(az,y); L.append((q,[sin(a)+.25,-.05,cos(a)*.75-.25],Lr*r.uniform(.88,1.15),ka*r.uniform(.92,1.1),dict(cek=.55,uc=.42,kalk=.045)))
        # sakak
        for sg in(1,-1):
            for az,y,l,k in((70,.66,.30,.055),(80,.60,.27,.060),(90,.56,.26,.065)): q=yz(sg*az,y); L.append((q,[sg*.25,-1,.12],l,k,dict(cek=.3,uc=.6,kalk=.012)))
        # percem: alindan one dusen, yana taranmis
        for x,l,k,kv in((-.30,.40,.080,-.55),(-.205,.33,.088,-.35),(-.095,.40,.096,-.75),(-.01,.27,.072,.30),(.085,.42,.100,.80),(.19,.36,.092,.60),(.29,.42,.082,.35)):
            y=.86-.55*x*x; z=float(yuzey(np.array(x),np.array(y))); L.append(([x*.72,y,z],[x*1.5+kv*.35,-.75,.62],l,k,dict(cek=1.5,uc=.0,kivir=kv*.5,kalk=.035)))
        for q,d,l,k,kw in L:
            P,Q=s.kilit(q,d,l*s.T_.get('sacboy',1),k,**kw); o=s.ob('sac',P*.1,Q,SAC,1); s.parc.append((o,P,'bas',None))
    def stil_k(s,SAC,X,N,G):
        r=s.r; L=[]
        def yz(az,y):
            a=math.radians(az); n=2.25; f=lambda v:math.copysign(abs(v)**(2/n),v); m=(f_(y)+b_(y))/2; h=(f_(y)-b_(y))/2; return [float(w_(y))*f(sin(a)),y,float(m)+float(h)*f(cos(a))]
        # uzun arka sac
        for y,n_,Lr,k in((.50,11,1.02,.085),(.62,12,1.05,.095),(.74,12,1.02,.10)):
            for i in range(n_): az=100+160*(i+.5*(int(y*50)%2))/n_+r.normal(0,2); q=yz(az,y); a=math.radians(az); L.append((q,[sin(a)*.28,-1,cos(a)*.30-.30],Lr*r.uniform(.9,1.08),k*r.uniform(.9,1.1),dict(cek=.5,uc=.16,kalk=.035,kivir=.10*sin(i*2.1),n=16)))
        # tepe ortusu: ayrimdan yanlara
        for y,azs,Lr in((.80,range(-168,181,24),.42),(.90,range(-150,181,30),.46),(.965,range(-160,181,45),.42)):
            for az in azs: a=math.radians(az); q=yz(az,y); L.append((q,[sin(a),-.12,cos(a)*.75-.25],Lr*r.uniform(.9,1.1),.092,dict(cek=1.3,uc=.75,kalk=.02)))
        for sg in(1,-1):
            for az,y,l,k in((62,.72,.44,.050),(72,.68,.50,.056),(84,.64,.52,.062)): q=yz(sg*az,y); L.append((q,[sg*.20,-1,.0],l,k,dict(cek=.6,uc=.16,kalk=.02,n=14)))
        for x,l,k,kv in((-.29,.30,.062,-.75),(-.21,.33,.070,-.65),(-.12,.30,.070,-.45),(-.035,.25,.062,-.15),(.05,.26,.066,.25),(.135,.31,.072,.55),(.22,.33,.070,.65),(.295,.30,.060,.7)):
            y=.875-.6*x*x; z=float(yuzey(np.array(x),np.array(y))); L.append(([x*.66,y,z],[x*1.4+kv*.4,-.75,.60],l,k,dict(cek=1.6,uc=.0,kivir=kv*.6,kalk=.030)))
        for q,d,l,k,kw in L:
            P,Q=s.kilit(q,d,l,k,**kw); o=s.ob('sac',P*.1,Q,SAC,1); al=np.clip((P[:,1]-(s.C0[1]-.95))/1.15,.12,1); wm=np.zeros((len(P),len(s.bn))); wm[:,s.bn.index('head')]=al; wm[:,s.bn.index('spine01')]=1-al; s.parc.append((o,P,wm,None))
    def __init__(s,T=None,**k): s.T_=T; super().__init__(T=T,**k)
    # ---- yuz cizimi
    def ciz_yuz(s,im,Z,yuz,bak,kam,W,H,kucult):
        """im: float RGB (buyuk boy), Z derinlik; yuz hatlari yuzeye oturtulup cizilir"""
        dun,Hm=s.son; cam=kam; Rc=np.array(cam.matrix_world.to_3x3()); oc=np.array(cam.matrix_world.translation); fpx=cam.data.lens/36*max(W,H); y=dict(kir=0,acik=0,kis=0,gul=0,ac=0,o=0,kkalk=0,kic=0,kin=0,kisol=0,genis=0); y.update({a:b for a,b in yuz.items() if a in y}); HH=s.HH; g=s.T_
        def pr(P,kaldir=.004):
            P=np.asarray(P,float); zz=yuzey(P[:,0],P[:,1])+kaldir; X=s.uz(np.c_[P,zz])*HH+s.C0; X=dun(X@Hm[:3,:3].T+Hm[:3,3]); q=(X-oc)@Rc; return np.c_[W/2+fpx*q[:,0]/-q[:,2],H/2-fpx*q[:,1]/-q[:,2]],-q[:,2]
        def boya(P,renk,a=1.,tol=.055,mask=None,yumus=0):
            p,d=pr(P); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4); 
            x0,y0=np.maximum(np.floor(p.min(0)).astype(int)-3-3*int(yumus),0); x1,y1=np.minimum(np.ceil(p.max(0)).astype(int)+4+3*int(yumus),[W,H]); 
            if x1<=x0 or y1<=y0: return None
            sl=(slice(y0,y1),slice(x0,x1)); mm=m[sl].astype(np.float32)/255
            if yumus: mm=cv2.GaussianBlur(mm,(0,0),yumus)
            mm=mm*(Z[sl]>d.mean()-tol); 
            if mask is not None: mm=mm*mask[sl]
            im[sl]=im[sl]*(1-a*mm[...,None])+np.float32(renk)*(a*mm[...,None]); f=np.zeros((H,W),np.float32); f[sl]=mm; return f
        def cizgi_(P,k0,renk=(.10,.05,.07),a=1.,**kw):
            """degisen kalinlikta firca cizgisi; k0: kalinliklar (kafa birimi)"""
            P=np.asarray(P,float); t=np.gradient(P,axis=0); n=np.c_[-t[:,1],t[:,0]]; n/=np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None]; k0=np.asarray(k0,float)[:,None]; return boya(np.r_[P+n*k0,(P-n*k0)[::-1]],renk,a,**kw)
        koyu=(.13,.06,.08); sr=cizgi.srgb; gz=np.clip(sr(np.clip(s.rk['goz'],0,1)),0,1)
        gw,gh=g.get('gw',.098),g.get('gh',.066); gy0=.405; gx=g.get('gx',.178)
        # yanak kizarikligi
        for sg in(1,-1):
            th=np.linspace(0,2*pi,24); boya(np.c_[sg*.205+.075*np.cos(th),.268+.035*np.sin(th)],(.95,.45,.42),.30,yumus=5*kucult)
        for sg in(1,-1):
            kr=min(1,y['kir']); ac=(1-kr)*(1+.24*y['acik']-.30*y['kis']); ust=gh*max(.0,ac); alt=gh*.80*max(0,(1-kr))*(1-.35*y['gul']*.6); cy=gy0-.030*kr
            t=np.linspace(-1,1,25); x=sg*gx+t*gw; e=sg*t  # e: +1 dis kose
            egim=.012*e
            U=cy+egim+ust*(1-np.abs(t-(-.12*sg))**2.6*.98)*np.where(np.abs(t)<1,1,0)+ust*.0; Uy=cy+egim+ust*np.clip(1-np.abs((t+.10*sg)/1.10)**2.8,0,1); Dy=cy+egim*.6-alt*np.clip(1-np.abs((t+.0*sg)/1.0)**2.6,0,1)
            gul_kapali=kr>.72
            if not gul_kapali:
                beyaz=boya(np.r_[np.c_[x,Uy],np.c_[x,Dy][::-1]],(.985,.975,.975))
                if beyaz is not None:
                    bx,by=bak; ix=sg*gx-sg*.010+bx*.0021; iy=gy0+.004+by*.0016; rx,ry=gw*.60,gh*.98; th=np.linspace(0,2*pi,40); O=lambda a,b,dx=0,dy=0:np.c_[ix+dx+a*np.cos(th),iy+dy+b*np.sin(th)]
                    boya(O(rx,ry),gz*.30,mask=beyaz); boya(O(rx*.88,ry*.90),gz*.75,mask=beyaz); boya(O(rx*.74,ry*.56,0,-ry*.34),np.clip(gz*1.45+.10,0,1),mask=beyaz,yumus=1.2*kucult); boya(O(rx*.40,ry*.42,0,ry*.02),(.05,.03,.05),mask=beyaz)
                    # ust kapak golgesi
                    boya(np.r_[np.c_[x,Uy],np.c_[x,Uy-gh*.42][::-1]],(.22,.12,.25),.42,mask=beyaz)
                    boya(O(rx*.31,ry*.25,-rx*.36,ry*.42),(1,1,1),mask=beyaz); boya(O(rx*.15,ry*.12,rx*.40,-ry*.46),(1,1,1),.95,mask=beyaz)
            else: Uy=cy+egim*.5-(.020 if y['gul']<.6 else -.030)*np.clip(1-np.abs(t)**2,0,1)
            # ust kirpik: disa dogru kalin, kuyruklu
            u=(e+1)/2; k0=(.0050+.0095*u**1.2)*(1 if not gul_kapali else .75); k0[(e>.93)]*=.7; o_=np.argsort(e); P=np.c_[x,Uy+.004][o_]; P=np.r_[P,[[sg*(gx+gw*1.13),P[-1,1]+.011]]]; K=np.r_[k0[o_],[.0008]]; K[0]=.0015; cizgi_(P,K,koyu)
            if not gul_kapali:
                m=(e>-.25)&(e<.98); P=np.c_[x,Dy][m]; o_=np.argsort(e[m]); cizgi_(P[o_],np.interp(np.linspace(0,1,m.sum()),[0,.7,1],[.0006,.0034,.0012]),koyu,.9)
                m=(e>-.7)&(e<.75); P=np.c_[x,Uy+.026+.006*y['acik']][m]; cizgi_(P,np.full(m.sum(),.0014),(.62,.30,.28),.8)
            # kas
            by_=gy0+gh+.062+.040*y['kkalk']-.030*y['kin']+(.045*y['kisol'] if sg==1 else -.012*y['kisol']); q=np.linspace(0,1,14); bx_=sg*(.075+.205*q); P=np.c_[bx_,by_+.026*np.sin(pi*q**.8)+.006*q+.02*y['kin']*(q-.35)]; cizgi_(P,g.get('kask',.0125)*np.interp(q,[0,.12,.55,1],[.55,1,.85,.08]),np.clip(sr(np.clip(s.rk['sac'],0,1))*.75,0,1),1,tol=.16)
        # burun
        cizgi_(np.c_[np.linspace(.004,-.022,6),.238+np.array([.0,-.006,-.009,-.009,-.005,.002])],[.0008,.0026,.0032,.003,.002,.0006],(.45,.16,.15))
        if s.sakal:
            for sg in(1,-1): q=np.linspace(0,1,12); cizgi_(np.c_[sg*(.004+.088*q),.206-.020*q**1.8+.012*min(1,y['gul'])*q**2],.0125*np.interp(q,[0,.25,.7,1],[.55,1,.6,.06]),np.clip(sr(np.clip(s.rk['sac'],0,1))*.95,0,1))
        # agiz
        my=.150; ac=max(0,y['ac']); o=max(0,y['o']); gu=y['gul']; mw=.064+.026*min(1.2,gu)+.012*y['genis']-.030*o-.006*ac; t=np.linspace(-1,1,21); kur=.034*min(1.2,gu)+.007
        if ac<.10: cizgi_(np.c_[t*mw,my+kur*(np.abs(t)**2-.45)],.0032*np.interp(np.abs(t),[0,.6,.9,1],[.75,.9,1.2,.3]),(.34,.10,.12)); cizgi_(np.c_[t[7:14]*.03,np.full(7,my-.040)],np.full(7,.0011),(.62,.30,.28),.7)
        else:
            h_=.018+.066*ac; U=my+.010+kur*(np.abs(t)**2-.35)*1.0+.006*(1-t*t); D_=my+.008+kur*.55-h_*(1-np.abs(t)**(2.4 if o<.3 else 2))**.85; D_=np.minimum(D_,U); pol=np.r_[np.c_[t*mw,U],np.c_[t*mw,D_][::-1]]; ic=boya(pol,(.42,.09,.12))
            if ic is not None:
                th=np.linspace(0,2*pi,24); boya(np.c_[.70*mw*np.cos(th),my+.004-h_*.92+h_*.42*np.sin(th)],(.90,.42,.42),mask=ic)
                if ac>.22: boya(np.r_[np.c_[t*mw,U+.01],np.c_[t*mw*.96,U-.013-.006*ac][::-1]],(1,.99,.97),mask=ic)
            cizgi_(np.c_[t*mw,U],.0026*np.interp(np.abs(t),[0,.7,1],[.8,1,.5]),(.26,.07,.10)); cizgi_(np.c_[t*mw,D_],.0022*np.interp(np.abs(t),[0,.8,1],[1,.8,.3]),(.26,.07,.10))
KH=[(M+'caucasian-female-young',1.),(M+'universal-female-young-averagemuscle-averageweight',1.),('neck/neck-scale-horiz-decr',.4)]
ANIME=dict(ERKEK,giysi=.62,tip='a',kenar=14,diken=.62,goz=1.0,kafa=1.0,bacak=1.02,el=1.02,acik=0,dar=.30,ay=0)
ANIME_K=dict(hedef=KH,goz=1.0,kafa=1.0,bacak=1.03,el=.95,acik=0,dar=.16,ay=0,giysi=.55,tip='k',kenar=14,etek=.9,boyK=2.56,gw=.108,gh=.080,gx=.176,kask=.0085,kadin=True)
NO={'yuz':1,'ten':1,'kulak':1,'sac':6,'kapak':6,'gomlek':8,'tunik':9,'etek':9,'serit':10,'kusak':11,'pant':12,'bot':13}
def kare(k,yuz,bak,W,H,ku=2,y='/tmp/an.exr'):
    cizgi.ham(y,W*ku,H*ku); a=cizgi.boya(y,ku,kal=.72,yumusak=(1,),sac=(6,),golge=(.60,.52,.74),yuzcizim=lambda im,Z:k.ciz_yuz(im,Z,yuz,bak,bpy.context.scene.camera,W*ku,H*ku,ku))[0]; return a
def sahne_hazir():
    cizgi.kur((.50,1.0,-.62)); cizgi.no(NO)
