"""Sifirdan 2B cizgi roman kalemi: egri, dolgu, kalinligi degisen murekkep, tarama, nokta."""
import skia,numpy as np,math
W,H=1080,1920
def renk(h,a=1.): h=h.lstrip('#'); return skia.Color4f(int(h[:2],16)/255,int(h[2:4],16)/255,int(h[4:],16)/255,a)
def egri(P,kapali=False,n=14):
    "noktalardan gecen yumusak egri; (x,y,1) keskin kose"
    Q=[p[:2] for p in P]; K=[len(p)>2 and p[2] for p in P]; N=len(Q); R=[]
    for i in range(N if kapali else N-1):
        a,b=np.float64(Q[i]),np.float64(Q[(i+1)%N]); o=np.float64(Q[i-1]) if (i>0 or kapali) else a; s=np.float64(Q[(i+2)%N]) if (i+2<N or kapali) else b
        L=np.linalg.norm(b-a); ta=np.zeros(2) if K[i] else (b-o)/max(np.linalg.norm(b-o),1e-6)*L; tb=np.zeros(2) if K[(i+1)%N] else (s-a)/max(np.linalg.norm(s-a),1e-6)*L
        if K[i]: ta=(b-a)*.8+0*ta
        if K[(i+1)%N]: tb=(b-a)*.8
        for u in np.linspace(0,1,n,endpoint=False): R.append((2*u**3-3*u*u+1)*a+(u**3-2*u*u+u)*ta+(-2*u**3+3*u*u)*b+(u**3-u*u)*tb)
    if not kapali: R.append(np.float64(Q[-1]))
    return np.array(R)
def yol(P,kapali=True):
    p=skia.Path(); p.moveTo(*map(float,P[0][:2])); [p.lineTo(*map(float,q[:2])) for q in P[1:]]; kapali and p.close(); return p
class Kagit:
    def __init__(s,k=2): s.k=k; s.y=skia.Surface(W*k,H*k); s.c=s.y.getCanvas(); s.c.scale(k,k); s.mur='#120d14'; s.kal=1.; s.sade=False
    def boya(s,c,a=1.,bul=0,karis=None):
        p=skia.Paint(AntiAlias=True,Color4f=renk(c,a) if isinstance(c,str) else c)
        if bul: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bul))
        if karis: p.setBlendMode(karis)
        return p
    def dol(s,P,c,a=1.,bul=0,ham=False,karis=None): q=P if isinstance(P,skia.Path) else yol(P if ham else egri(P,True)); s.c.drawPath(q,s.boya(c,a,bul,karis)); return q
    def cizgi(s,P,w=6,bas=.15,son=.15,orta=.5,c=None,kapali=False,ham=False,tit=0.):
        "firca cizgisi: basta/sonda incelir, ortada kalinlasir"
        q=np.array([p[:2] for p in P],float) if ham else egri(P,kapali); 
        if kapali: q=np.vstack([q,q[:1]])
        d=np.gradient(q,axis=0); l=np.hypot(*d.T); l[l==0]=1; n=np.stack([-d[:,1]/l,d[:,0]/l],1); L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; u=L/max(L[-1],1e-6)
        k=np.where(u<orta,bas+(1-bas)*np.sin(np.pi/2*u/max(orta,1e-3)),son+(1-son)*np.sin(np.pi/2*(1-u)/max(1-orta,1e-3))); 
        if kapali: k=.72+.28*np.sin(2*np.pi*u+orta*6.28)
        k=k*(1+tit*np.sin(L*.05+P[0][0])); h=n*(w*s.kal*k/2)[:,None]; s.c.drawPath(yol(np.vstack([q+h,(q-h)[::-1]])),s.boya(c or s.mur)); return q
    def kes(s,p): s.c.save(); s.c.clipPath(p if isinstance(p,skia.Path) else yol(egri(p,True)),True)
    def bit(s): s.c.restore()
    def nokta(s,kutu,ar,rf,c,a=1.,ac=.6):
        x0,y0,x1,y1=kutu; p=s.boya(c,a); R=math.hypot(x1-x0,y1-y0)/2; mx,my=(x0+x1)/2,(y0+y1)/2; n=int(R/ar)+1
        for i in range(-n,n+1):
            for j in range(-n,n+1):
                u,v=(i+.5*(j%2))*ar,j*ar*.866; x=mx+u*math.cos(ac)-v*math.sin(ac); y=my+u*math.sin(ac)+v*math.cos(ac)
                if x0-ar<x<x1+ar and y0-ar<y<y1+ar:
                    r=rf(x,y)*ar
                    if r>.4: s.c.drawCircle(x,y,r,p)
    def tara(s,P,yon,ar=11,w=4,uz=1.,c=None,sd=0):
        "bir seklin icine tarama cizgileri"
        r=np.random.default_rng(sd); q=egri(P,True); x0,y0=q.min(0); x1,y1=q.max(0); R=math.hypot(x1-x0,y1-y0); m=(q.min(0)+q.max(0))/2; d=np.array([math.cos(yon),math.sin(yon)]); nn=np.array([-d[1],d[0]]); s.kes(yol(q))
        for t in np.arange(-R/2,R/2,ar): a=m+nn*t; s.cizgi([a-d*R/2*uz+r.normal(0,2,2),a+nn*r.normal(0,1.5)+d*0,a+d*R/2*uz+r.normal(0,2,2)],w*r.uniform(.8,1.2),.5,.05,.2,c)
        s.bit()
    def yaz(s,t,x,y,b,c='#ffffff',k=0,kc=None,ac=0,font='mont',egim=0,yay=0):
        F={'mont':'/usr/share/fonts/truetype/google-fonts/ofl/montserrat','rom':'/usr/share/fonts/truetype/google-fonts/ofl/comicrelief'}[font]; import glob; f=[q for q in glob.glob(F+'/**/*.ttf',recursive=True) if 'Italic' not in q and (font=='mont' or 'Bold' in q)][0]; tf=skia.Typeface.MakeFromFile(f)
        if font=='mont' and not hasattr(Kagit,'_kalin'):
            import os; yk='/home/claude/mikro/kalin.ttf'
            if not os.path.exists(yk):
                from fontTools.ttLib import TTFont; from fontTools.varLib.instancer import instantiateVariableFont as iv; iv(TTFont(f),{'wght':900}).save(yk)
            Kagit._kalin=skia.Typeface.MakeFromFile(yk)
        if font=='mont': tf=Kagit._kalin
        fn=skia.Font(tf,b); fn.setSkewX(egim); s.c.save(); s.c.translate(x,y); s.c.rotate(ac); w=fn.measureText(t); X=-w/2
        gl=[(ch,fn.measureText(ch)) for ch in t]
        for asama in(0,1):
            X=-w/2
            for i,(ch,cw) in enumerate(gl):
                p=skia.Paint(AntiAlias=True,Color4f=renk((kc or s.mur) if asama==0 else c)); 
                if asama==0:
                    if not k: X+=cw; continue
                    p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(k); p.setStrokeJoin(skia.Paint.kRound_Join)
                yy=yay*((X+cw/2)/(w/2+1e-6))**2; s.c.drawString(ch,X,b*.36+yy,fn,p); X+=cw
        s.c.restore()
    def kaydet(s,y): im=s.y.makeImageSnapshot().resize(W,H,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); im.save(y,skia.kPNG); return im
