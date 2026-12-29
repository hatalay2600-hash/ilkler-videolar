"""HACIMLI ates ve duman: gercek 3 boyutlu akiskan hesabi (kaldirma kuvveti, basinc, girdap). Kredi harcamaz, ekran karti istemez.
python3 akiskan.py klasor kare_sayisi   -> alev_0000.npy (H,W,3 isik) ve duman_0000.npy (H,W,4)  | olcu: alev .52x.96 m, duman 1.5x3.0 m"""
import numpy as np,numba as nb,sys,os
J=dict(parallel=True,fastmath=True,cache=True)
@nb.njit(**J)
def tasi(q,u,v,w,dt,cik):
    X,Y,Z=q.shape
    for i in nb.prange(X):
        for j in range(Y):
            for k in range(Z):
                x=i-dt*u[i,j,k]; y=j-dt*v[i,j,k]; z=k-dt*w[i,j,k]; x=min(max(x,0.),X-1.001); y=min(max(y,0.),Y-1.001); z=min(max(z,0.),Z-1.001)
                a=int(x); b=int(y); c=int(z); f=x-a; g=y-b; h=z-c
                cik[i,j,k]=((q[a,b,c]*(1-h)+q[a,b,c+1]*h)*(1-g)+(q[a,b+1,c]*(1-h)+q[a,b+1,c+1]*h)*g)*(1-f)+((q[a+1,b,c]*(1-h)+q[a+1,b,c+1]*h)*(1-g)+(q[a+1,b+1,c]*(1-h)+q[a+1,b+1,c+1]*h)*g)*f
    return cik
@nb.njit(**J)
def girdap(u,v,w,eps,dt):
    X,Y,Z=u.shape; a=np.zeros((X,Y,Z),np.float32); b=a.copy(); c=a.copy(); m=a.copy()
    for i in nb.prange(1,X-1):
        for j in range(1,Y-1):
            for k in range(1,Z-1):
                a[i,j,k]=.5*(w[i,j+1,k]-w[i,j-1,k]-v[i,j,k+1]+v[i,j,k-1]); b[i,j,k]=.5*(u[i,j,k+1]-u[i,j,k-1]-w[i+1,j,k]+w[i-1,j,k]); c[i,j,k]=.5*(v[i+1,j,k]-v[i-1,j,k]-u[i,j+1,k]+u[i,j-1,k]); m[i,j,k]=np.sqrt(a[i,j,k]**2+b[i,j,k]**2+c[i,j,k]**2)
    for i in nb.prange(2,X-2):
        for j in range(2,Y-2):
            for k in range(2,Z-2):
                x=m[i+1,j,k]-m[i-1,j,k]; y=m[i,j+1,k]-m[i,j-1,k]; z=m[i,j,k+1]-m[i,j,k-1]; l=1./(np.sqrt(x*x+y*y+z*z)+1e-3); x*=l;y*=l;z*=l
                u[i,j,k]+=eps*dt*(y*c[i,j,k]-z*b[i,j,k]); v[i,j,k]+=eps*dt*(z*a[i,j,k]-x*c[i,j,k]); w[i,j,k]+=eps*dt*(x*b[i,j,k]-y*a[i,j,k])
class Sim:
    "hucre biriminde hiz (hucre/sn)"
    def __init__(s,X,Y,Z,h,tohum=1):
        s.N=(X,Y,Z); s.h=h; f=lambda:np.zeros(s.N,np.float32); s.u,s.v,s.w,s.T,s.d=f(),f(),f(),f(),f(); s.b=f(); s.t=0.; s.r=np.random.default_rng(tohum)
        kx=2*np.pi*np.fft.fftfreq(X)[:,None,None]; ky=2*np.pi*np.fft.fftfreq(Y)[None,:,None]; kz=2*np.pi*np.fft.rfftfreq(Z)[None,None,:]; s.k=[np.float32(np.sin(q)) for q in(kx,ky,kz)]; K=s.k[0]**2+s.k[1]**2+s.k[2]**2; K[K<1e-9]=1; s.K=K
        s.x,s.y=np.meshgrid((np.arange(X)-X/2+.5)*h,(np.arange(Y)-Y/2+.5)*h,indexing='ij'); s.kenar=np.ones(s.N,np.float32); e=np.minimum(np.minimum(np.arange(X),X-1-np.arange(X))[:,None],np.minimum(np.arange(Y),Y-1-np.arange(Y))[None,:]); s.kenar*=np.clip(e/5,0,1)[...,None]; s.kenar*=np.clip((Z-1-np.arange(Z))/12,0,1); s.fz=s.r.random((14,4))
    def basinc(s):
        from scipy import fft; U=[fft.rfftn(q,workers=2) for q in(s.u,s.v,s.w)]; D=sum(k*q for k,q in zip(s.k,U))/s.K; s.u,s.v,s.w=[fft.irfftn(q-k*D,s=s.N,workers=2).astype(np.float32) for k,q in zip(s.k,U)]
    def kaynak(s,yaricap,parca):
        "yerinde duramayan alev dibi: birkac gezen sicak nokta"
        q=np.zeros(s.N[:2],np.float32)
        for a,b,c,e in s.fz[:parca]:
            r=yaricap*(.25+.75*a)*(1 if parca>1 else 0); g=6.28*b+.5*np.sin(s.t*(1.3+2*c)+9*e); q=np.maximum(q,np.exp(-((s.x-r*np.cos(g))**2+(s.y-r*np.sin(g))**2)/(2*(yaricap*(.24+.16*c))**2))*(.80+.20*np.sin(s.t*(5+7*e)+20*a)))
        return q
    def adim(s,dt,kaldir,sogu,sondur,eps,kay,kz,ruzgar=0,karis=0):
        a,b=kz; s.T[:,:,a:b]=np.maximum(s.T[:,:,a:b],kay[...,None]); s.d[:,:,a:b]=np.maximum(s.d[:,:,a:b],kay[...,None]); s.w+=dt*kaldir*s.T/s.h; s.u+=dt*ruzgar/s.h*s.T
        if karis:
            from scipy.ndimage import zoom; n=[max(3,q//9) for q in s.N]
            for q in(s.u,s.v): z=zoom(s.r.normal(0,1,n).astype(np.float32),[A/B for A,B in zip(s.N,n)],order=1)[:s.N[0],:s.N[1],:s.N[2]]; q+=z*karis/s.h*np.sqrt(dt)*np.clip(s.T*4+s.d,0,1)
        girdap(s.u,s.v,s.w,eps,dt); s.basinc(); 
        for q in 'uvw': setattr(s,q,getattr(s,q)*s.kenar)
        y=[tasi(getattr(s,q),s.u,s.v,s.w,dt,np.empty(s.N,np.float32)) for q in 'uvwTd']; s.u,s.v,s.w,s.T,s.d=y; s.T*=1/(1+dt*sogu*(1+.6*(1-np.clip(s.T,0,1)))); s.T=np.maximum(s.T-dt*sogu*.12,0); s.d*=np.exp(-dt*sondur)*s.kenar; s.t+=dt
def isi_renk(e):
    "sicaklik toplamindan alev rengi (BGR isik)"
    return np.stack([np.clip((e-1.15)*.34,0,.62),np.clip((e-.16)*.62,0,.93),np.clip(e*1.75,0,1.)],-1)
def alev_ciz(s):
    T=np.clip((s.T-.10)/.55,0,1); e=(T**1.5).sum(1)*s.h*13*np.clip((np.arange(s.N[2])-1)/11,0,1)**.7; return isi_renk(e).transpose(1,0,2)[::-1].astype(np.float32)
def duman_ciz(s,yog=16.):
    "onden arkaya; alttan ates isigi, soldan ay isigi, kendi golgesi"
    d=s.d*yog*s.h*np.clip((np.arange(s.N[2])-4)/22,0,1); alt=np.exp(-np.cumsum(d,2)*.55); z=(np.arange(s.N[2])*s.h)[None,None,:]; at=alt*1.15/(1+(z/.55)**2); ay=np.exp(-np.cumsum(d,0)*.5)*.30; gec=np.exp(-np.cumsum(d,1)); al=gec*(1-np.exp(-d))/np.exp(-d); al=np.minimum(al,1); L=[(al*(at*a+ay*b+.05)).sum(1) for a,b in((.24,.85),(.52,.66),(1.,.55))]; A=1-gec[:,-1]; return np.stack(L+[A],-1).transpose(1,0,2)[::-1].astype(np.float32)
if __name__=='__main__':
    cik,n=sys.argv[1],int(sys.argv[2]); os.makedirs(cik,exist_ok=True); a=Sim(72,60,128,.0078,3); b=Sim(96,64,192,.0156,5)
    for i in range(-130,n):
        for _ in range(3): a.adim(1/72,12.5,1.75,3,11.,a.kaynak(.15,12),(3,8),0,.9)
        for _ in range(1): b.adim(1/24,8.5,.24,.16,9.,b.kaynak(.11,7)*.8,(2,7),.08,.3)
        if i>=0: np.save(f'{cik}/alev_{i:04d}.npy',alev_ciz(a).astype(np.float16)); np.save(f'{cik}/duman_{i:04d}.npy',duman_ciz(b).astype(np.float16))
