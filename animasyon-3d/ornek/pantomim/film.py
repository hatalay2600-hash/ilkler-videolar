import sys; sys.argv_=sys.argv[:]
import functools
from film import *
import film,motor
sys.path.insert(0,'/home/claude/kayik')
S_x='stroke="#170d12" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
r_=np.random.default_rng(3); kn_=' L'.join(f'{250+(224+r_.uniform(-5,7))*math.cos(a):.0f} {250+(224+r_.uniform(-5,7))*math.sin(a):.0f}' for a in np.linspace(0,6.283,40)[:-1])
UC=(svg_png('uc',500,500,f'<path d="M{kn_}Z" fill="#6b4226" {S_x}/><circle cx="250" cy="250" r="190" fill="#d9a868" stroke="#170d12" stroke-width="7"/>'+''.join(f'<ellipse cx="{250+k}" cy="{250-k*.6}" rx="{r}" ry="{r*.96}" fill="none" stroke="#a87640" stroke-width="8"/>' for k,r in((2,158),(5,126),(8,94),(11,62),(13,30)))+'<circle cx="264" cy="242" r="9" fill="#7e5029"/><path d="M264 242L150 118M264 242L402 300" stroke="#8a5c30" stroke-width="9"/><circle cx="330" cy="150" r="17" fill="#8a5c30" stroke="#5a3a1c" stroke-width="6"/><path d="M118 70Q80 96 62 138L98 158Q116 122 148 96Z" fill="#5f8a3a" '+S_x+'/>'),250,250)
KSK=(svg_png('kask',300,260,f'<path d="M62 190Q58 60 110 30Q150 12 192 30Q244 60 238 190Z" fill="#1c2540" {S_x}/><path d="M190 32Q240 62 234 188L200 190Q214 90 176 26Z" fill="#111731"/><path d="M24 220Q60 178 150 180T276 220Q150 252 24 220Z" fill="#1c2540" {S_x}/><path d="M84 150Q82 80 112 52" stroke="#3a4a78" stroke-width="10" fill="none" stroke-linecap="round"/>'),150,215)
import importlib.util
src=open('/home/claude/toon/deneme.py').read(); ns=dict(np=np,math=math); from math import sin,cos,pi
ns.update(sin=sin,cos=cos,pi=pi,S=S); i=src.index('kk=lambda'); j=src.index('dn_=lambda'); exec(src[i:j],ns)
aci,egim,hiz=ns['aci'],ns['egim'],ns['hiz']; ek=lambda t0:t0 if t0<6.55 else max(6.55,t0-.95)
CX,CY,R=520,1395,196; SURE=16.9; OR=None
KD=np.linspace(0,1,1)
def kutuk(o,a,dy=0,dx=0):
    dy=int(round(dy)); dx=int(dx)
    p=np.int32([[CX+dx-R*.99,CY+dy],[CX+dx+230-R*.72,CY+dy-120],[CX+dx+230+R*.72,CY+dy-120],[CX+dx+R*.99,CY+dy]]); 
    cv2.circle(o,(CX+dx+230,CY+dy-120),int(R*.74)+6,(18,13,23),-1,cv2.LINE_AA); q=[]
    ux,uy=230,-120; n=math.hypot(ux,uy); nx,ny=-uy/n,ux/n
    P=np.array([[CX+dx+nx*R,CY+dy+ny*R],[CX+dx+ux+nx*R*.74,CY+dy+uy+ny*R*.74],[CX+dx+ux-nx*R*.74,CY+dy+uy-ny*R*.74],[CX+dx-nx*R,CY+dy-ny*R]]); cv2.fillConvexPoly(o,np.int32(P),(38,66,107),cv2.LINE_AA); cv2.circle(o,(CX+dx+ux,CY+dy+uy),int(R*.74),(38,66,107),-1,cv2.LINE_AA); cv2.line(o,tuple(map(int,P[0])),tuple(map(int,P[1])),(18,13,23),10,cv2.LINE_AA); cv2.line(o,tuple(map(int,P[3])),tuple(map(int,P[2])),(18,13,23),10,cv2.LINE_AA)
    for k in range(12): # kabuk cizgileri donusle kayar
        b=math.radians(k*30+a)%(2*math.pi); c=math.cos(b)
        if math.sin(b)<.05: continue
        x0,y0=CX+dx+nx*R*c*-1,CY+dy+ny*R*c*-1; h=.10+.09*(k%3); x1,y1=CX+dx+ux-nx*R*.74*c,CY+dy+uy-ny*R*.74*c; cv2.line(o,(int(x0+(x1-x0)*h),int(y0+(y1-y0)*h)),(int(x0+(x1-x0)*(.9-h*.4)),int(y0+(y1-y0)*(.9-h*.4))),(26,44,74),7,cv2.LINE_AA)
    bin_(o,UC,CX+dx,CY+dy,R/224,-a*-1)
T0=10.0; HIP=(877.9,862.3); SC=1.12; PX_=SC/1.6; IN=.33
def teta(t):
    u=t-T0; w=0 if u<.8 else -7*S(.8,1.02,u)*(1-S(1.02,1.3,u)); a=360*S(1.05,3.55,u); q=max(0,u-3.5); a+=7*math.exp(-3*q)*math.sin(q*9)*(u>3.5); q=max(0,t-15.0); return a+w+min(200,8*q+165*q**2.1)
@functools.lru_cache(None)
def otb(j): # oturan sekilde: kask tepesi ve oturma yeri (buyuk piksel)
    a=np.asarray(motor._kr('otur',j))[...,3]>90; b=a[:,700:1060]; y=int((b.sum(1)>6).nonzero()[0][0]); x=700+float(np.mean(b[y+8].nonzero()[0])); al=int(a[:,840:900].any(1).nonzero()[0].max()); return x,y,al
def adam(t):
    """oturma klibinin yeri: kalca (x,y), donme, basma"""
    u=t-T0; j=int(min(67.5,u*12)*2+1e-4); im=motor._kr('otur',j); th=teta(t); al=np.mean([otb(int(np.clip(j+d,16,135)))[2] for d in(-2,0,2)]) if u>IN else OTB
    ot=(al-HIP[1])*PX_-10; bob=7*math.sin(t*2.1); hy1=CY-R+bob-ot; hy0=CY-R+bob+14-(DN0-HIP[1])*PX_
    if u<IN: v=(u/IN)**2; return im,j,CX-14*S(0,IN,u),hy0+(hy1-hy0)*v,0,1.,1.
    q=u-IN; zp=math.exp(-8*q)*math.cos(q*22); r=math.radians(th); d=R+ot; return im,j,CX+(d*math.sin(r))-14*math.cos(r),CY+bob-d*math.cos(r)-14*math.sin(r),th,1+.09*zp,1-.13*zp
def nokta(t,px,py):
    im,j,x,y,th,ex,ey=adam(t); r=math.radians(th); a,b=(px-HIP[0])*PX_*ex,(py-HIP[1])*PX_*ey; return x+a*math.cos(r)-b*math.sin(r),y+a*math.sin(r)+b*math.cos(r)
def kask_(t): j=adam(t)[1]; p=otb(j); x,y=nokta(t,p[0],p[1]); return x+4,y+12
def ordek(t):
    bob=7*math.sin(t*2.1); P1=(CX+112,CY-R+bob+20); P0=(CX+6,CY-R+bob+10)
    def zip_(a,b,q,sr,h,yan=0): u=min(1,q/sr); return a[0]+(b[0]-a[0])*u+yan*math.sin(math.pi*u),a[1]+(b[1]-a[1])*u-h*4*u*(1-u),14*math.sin(u*math.pi*2)
    if t<8.06: u=(t-7.72)/.34; return 1180+(P1[0]-1180)*u,520+(P1[1]-520)*u-150*math.sin(math.pi*u),-20+20*u
    if t<10.36: q=t-8.06; return P1[0],P1[1]-abs(math.sin(q*9))*14*(t>8.7),4*math.sin(q*7)*math.exp(-q*2)
    if t<10.86: return zip_(P1,kask_(10.86),t-10.36,.5,190,190)
    if t<11.2: x,y=kask_(t); return x,y,0
    if t<11.62: return zip_(kask_(11.2),P0,t-11.2,.42,150)
    if t<13.26: q=t-11.62; return P0[0]+10*math.sin(q*5),P0[1]-26*abs(math.sin(q*7.6)),7*math.sin(q*7.6)
    if t<13.78: return zip_(P0,kask_(13.78),t-13.26,.52,300,170)
    if t<15.12: x,y=kask_(t); return x,y,3*math.sin(t*5)
    if t<15.6: return zip_(kask_(15.12),P0,t-15.12,.48,130)
    q=t-15.6; return P0[0],P0[1],5*math.exp(-q*3)*math.sin(q*12)
def kamera(o,t):
    f1=S(6.3,6.85,t)*(1-S(7.85,8.12,t)); f2=S(10.5,10.95,t)*(1-S(11.02,11.4,t)); f3=S(13.8,14.2,t)*(1-S(14.75,15.1,t)); f=max(f1,f2,f3)
    if f<.002: return o
    z,fx,fy=(1.72,CX+8,480) if f1>=f2 and f1>=f3 else (1.30,CX+30,960) if f2>=f3 else (1.34,CX+30,900)
    z=1+(z-1)*f; w,h=W/z,H/z; cx,cy=540+(fx-540)*f,960+(fy-960)*f; x0=min(max(0,cx-w/2),W-w); y0=min(max(0,cy-h/2),H-h)
    return cv2.warpAffine(o,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def kare(n):
    t=n/FPS; o=su(t*.7,3); kus(o,t*.25+6.2); v=hiz(ek(t)); th=teta(t) if t>=T0 else 0; a=aci(ek(t))+th; vt=(teta(t+.02)-teta(t-.02))/.04 if t>T0+.5 else 0; hz=v if t<T0+.5 else vt
    bob=7*math.sin(t*2.1); WL=1490; halka(o,CX+40,WL+4,t,3,420+abs(hz)*.35); kutuk(o,a,bob)
    if t<T0:
        i=min(121.5,t*12); im=kr('den',i); dn=sum(alt('den',max(0,min(121.5,i+d))) for d in(-1,-.5,0,.5,1))/5-10*min(1,abs(v)/300); c=S(9.75,T0,t); dn=dn*(1-c)+DN0*c
        bin_(o,(im,HIP[0]+2,dn),CX,CY-R+bob+14,SC,egim(t)*(1-S(9.7,T0,t)))
    elif teta(t)<560:
        im,j,x,y,tt,ex,ey=adam(t); y+=1100*max(0,t-15.92); b=im.b; h,w=im.shape[:2]
        if abs(ex-1)>.004: im=cv2.resize(np.asarray(im),(int(w*ex),int(h*ey)),interpolation=cv2.INTER_AREA).view(Spr); im.b=b
        bin_(o,(im,HIP[0]*ex,HIP[1]*ey),x,y,SC,tt)
    w=su(t*.7,3); m=np.zeros((H,1,1),np.float32); m[WL:,0]=np.clip(np.linspace(.45,1.2,H-WL),0,1)[:,None]; b=o[WL:].astype(np.float32); o[WL:]=(b*(1-m[WL:])+w[WL:]*m[WL:]).astype(np.uint8); cv2.ellipse(o,(CX+40,WL),(250,17),0,8,172,(250,246,236),4,cv2.LINE_AA)
    if abs(hz)>120: g=1 if hz>0 else -1; kopuk(o,CX-(210*g if hz>0 else -330),WL+6,t*1.5,300,g); sicra(o,(t*1.3)%.8,CX-190*g,WL,0,26,.6,.45*min(1.2,abs(hz)/400))
    for c,x_,n_,b_ in((DAL[0],CX+430,110,1.2),(DAL[0]+.09,CX+330,60,1.),(DAL[1],CX-400,70,.95),(DAL[1]+.1,CX-300,60,1.05),(DAL[2],CX+430,110,1.15),(DAL[2]+.1,CX+330,60,.9)):
        sicra(o,t-c,x_,WL,0,n_,1.1,b_); 0<t-c<1.4 and halka(o,x_,WL+26,t-c,3,280)
    for c0,c1 in((DAL[0]+.3,DAL[1]),(DAL[2]+.3,16.8)): # kabarciklar
        for k in range(14):
            q=(t-c0)*1.5+k*.41; p=q%1; x_=CX+(330-560*s01(c0,c1,t) if c0<14 else 300)+55*math.sin(k*2.4)
            if c0+.05*k<t<c1: cv2.circle(o,(int(x_),int(WL+90-84*p)),int(5+9*p*(k%3+1)/2),(252,248,238),3,cv2.LINE_AA)
    if 13.4<t<15.3: # ustunden su damlar
        for k in range(16):
            p=((t*1.7+k*.37)%1); x_,y_=nokta(t,700+(k*83)%360,(260,520,640,800)[k%4]); al_=1-S(14.4,15.3,t); y2=y_+420*p*p; (y2<CY-R+20 and (k%5)/5<al_) and cv2.ellipse(o,(int(x_),int(y2)),(5,9),0,0,360,(250,236,214),-1,cv2.LINE_AA)
    if 13.86<t<14.75: # agzindan su
        x_,y_=nokta(t,AGZ[0],AGZ[1])
        for k in range(34):
            u=(t-13.88)-k*.013; (0<u<.62) and cv2.circle(o,(int(x_-4-560*u+26*u*math.sin(k*2.3)*2),int(y_-360*u+1350*u*u+60*u*math.sin(k*4.1))),int(5+16*u+(2+4*u)*math.sin(k*1.7)),(252,240,222),-1,cv2.LINE_AA)
    if t>7.72: x,y,r=ordek(t); bin_(o,ORD,x,y,.50,r)
    return son(kamera(o,t),t)
DN0=OTB=None; DAL=(11.86,12.68,15.71); AGZ=(1000,480)
def hazir():
    global DN0,OTB; DN0=int((np.asarray(motor._kr('otur',0))[...,3]>90).sum(1).__gt__(3).nonzero()[0].max()); OTB=otb(20)[2]; print(DN0,OTB,otb(90),otb(0))
if __name__=='__main__': hazir(); calistir(kare,SURE,globals())
