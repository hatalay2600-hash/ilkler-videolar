"""Tek kare cizilmis gercekci mekana GERCEK kamera hareketi verir (uzaklik haritasiyla: yakin hizli, uzak yavas kayar) + ucusan toz.
P=Plaka('genis.png',38); kare=P.kare(dx,dy,dz)   (metre: saga, asagi, ileri)   P.toz(kare,t)"""
import cv2,numpy as np,numba as nb
@nb.njit(fastmath=True,cache=True)
def it(D,f,dx,dy,dz,W,H,pay):
    "uzakligi yeni kameraya tasir; en yakin olan kazanir"
    Z=np.full((H,W),1e9,np.float32)
    for j in range(H):
        for i in range(W):
            z=D[j,i]; n=z-dz
            if n<.05: continue
            u=((i+.5-W/2)*z-f*dx)/n*pay+W/2; v=((j+.5-H/2)*z-f*dy)/n*pay+H/2; a=int(np.floor(u)); b=int(np.floor(v)); r=1 if z/n*pay<1.9 else 2
            for q in range(b-0,b+r+1):
                for p in range(a-0,a+r+1):
                    if 0<=q<H and 0<=p<W and n<Z[q,p]: Z[q,p]=n
    return Z
@nb.njit(fastmath=True,cache=True)
def doldur(Z):
    "acilan bosluga soldan/sagdan UZAK olani yaz"
    H,W=Z.shape
    for j in range(H):
        i=0
        while i<W:
            if Z[j,i]>1e8:
                k=i
                while k<W and Z[j,k]>1e8: k+=1
                a=Z[j,i-1] if i>0 else 0.; b=Z[j,k] if k<W else 0.; m=max(a,b)
                for q in range(i,k): Z[j,q]=m if m>0 else 50.
                i=k
            else: i+=1
    return Z
class Plaka:
    def __init__(s,png,mm,boyut=(1080,1920),pay=1.07):
        s.W,s.H=boyut; im=cv2.imread(png); s.im=im if im.shape[1]==s.W else cv2.resize(im,boyut,interpolation=cv2.INTER_AREA); s.f=(mm/24*s.H if s.H>s.W else mm/36*s.W); s.pay=pay
        D=np.load(png.rsplit('.',1)[0]+'.npy').astype(np.float32); D=cv2.resize(D,boyut,interpolation=cv2.INTER_NEAREST); s.z=cv2.medianBlur(D,5); s.D=1/cv2.resize(s.z,(s.W//2,s.H//2),interpolation=cv2.INTER_NEAREST)
        # on nesnelerin arkasi: kenar bandini uzak plandan doldur
        k=3; kc=lambda q,i:cv2.resize(q,(s.W//k,s.H//k),interpolation=i); z=kc(s.z,cv2.INTER_NEAREST); uz=cv2.dilate(z,np.ones((61,61))); m=(z<uz*.72).astype(np.uint8); m=cv2.dilate(m,np.ones((7,7))); a=cv2.inpaint(kc(s.im,cv2.INTER_AREA),m,5,cv2.INPAINT_TELEA); s.arka=cv2.resize(a,boyut,interpolation=cv2.INTER_CUBIC); g=cv2.randn(np.zeros((s.H,s.W),np.float32),0,2.2)[...,None]; s.arka=np.clip(s.arka+g,0,255).astype(np.uint8)
        s.u,s.v=np.meshgrid(np.arange(s.W,dtype=np.float32)+.5-s.W/2,np.arange(s.H,dtype=np.float32)+.5-s.H/2); q=np.random.default_rng(3); s.T=q.random((90,6))
    def kare(s,dx=0,dy=0,dz=0):
        n=doldur(it(s.z,s.f,dx,dy,dz,s.W,s.H,s.pay)); n=cv2.medianBlur(n,5); z=n+np.float32(dz); X=((s.u/s.pay)*n+s.f*dx)/z+s.W/2-.5; Y=((s.v/s.pay)*n+s.f*dy)/z+s.H/2-.5; X=X.astype(np.float32); Y=Y.astype(np.float32)
        o=cv2.remap(s.im,X,Y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); kz=cv2.remap(s.z,X,Y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT); m=(kz<z*.80).astype(np.float32); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),.9)[...,None]
        if m.max()>0: o=(o*(1-m)+cv2.remap(s.arka,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*m).astype(np.uint8)
        return o
    def toz(s,o,t,guc=.5,alan=(.30,.75)):
        "gunes isiginda yavas suzulen toz"
        L=np.zeros((s.H//2,s.W//2),np.float32)
        for a,b,c,d,e,g in s.T:
            x=((a+t*(.006+.012*c)+.012*np.sin(t*.7+d*9))%1)*s.W/2; y=(((b-t*(.004+.008*d))%1)*(alan[1]-alan[0])+alan[0])*s.H/2; al=guc*(.35+.65*e)*(.55+.45*np.sin(t*(.6+g)+a*20)); cv2.circle(L,(int(x*16),int(y*16)),int((.7+2.2*g**4)*16),float(al),-1,cv2.LINE_AA,4)
        L=cv2.resize(cv2.GaussianBlur(L,(0,0),1.1),(s.W,s.H)); L=L[...,None]*np.float32([165,215,255]); return np.clip(o+L*(1-o/300.),0,255).astype(np.uint8)
