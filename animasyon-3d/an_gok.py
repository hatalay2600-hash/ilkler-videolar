"""arka plani anime tarzina cevir: canli renk, ince kahverengi cizgi, kumulus bulutlu gok"""
import cv2,numpy as np,sys
def bulut(H,W,tohum,yer):
    r=np.random.default_rng(tohum); a=np.zeros((H,W),np.float32); isik=np.zeros((H,W),np.float32)
    for cx,cy,s in yer:
        m=np.zeros((H,W),np.uint8); g=np.zeros((H,W),np.uint8)
        for k in range(46):
            u=r.uniform(-1,1); yk=(1-abs(u)**1.6)*r.uniform(.15,1.); R=s*r.uniform(.12,.25)*(1.1-.5*abs(u)); x,y=cx+u*s*1.15,cy-yk*s*.62; cv2.circle(m,(int(x),int(y)),int(R),255,-1,cv2.LINE_AA); cv2.circle(g,(int(x-R*.18),int(y-R*.22)),int(R*.84),255,-1,cv2.LINE_AA)
        cv2.ellipse(m,(int(cx),int(cy)),(int(s*1.25),int(s*.15)),0,0,360,255,-1,cv2.LINE_AA); m[int(cy+s*.10):]=0
        g=cv2.GaussianBlur(g,(0,0),s*.012); mm=m/255.; g_=np.clip(g/255.,0,1)*np.clip((cy-np.arange(H)[:,None])/(s*.35)+.15,0,1); isik=isik*(1-mm)+g_*mm; a=a*(1-mm)+mm
    return a[...,None].astype(np.float32),isik[...,None].astype(np.float32)
def yap(q,al):
    H,W=1920,1080; im=cv2.imread(f'cz_{q}_a.png',-1).astype(np.float32)/255; A=im[...,3:]; c=im[...,:3]
    l=c.mean(2,keepdims=True); c=np.clip(l+(c-l)*1.30,0,1)**.92; koy=np.clip(1-l/.24,0,1); c=c*(1-koy*.35)+np.float32([.12,.16,.30])*koy*.35
    c=cv2.bilateralFilter(c.astype(np.float32),7,.10,5)
    y=np.linspace(0,1,H)[:,None,None].astype(np.float32); t=np.clip(y/.55,0,1)
    if q=='carsi': g=np.float32([.86,.45,.10])*(1-t)+np.float32([.98,.84,.55])*t; yer=[(840,640,330),(150,700,270),(560,330,150)]; b1,b2=np.float32([.93,.80,.70]),np.float32([1,1,1])
    else: g=np.float32([.52,.26,.20])*(1-t)**1.3+np.float32([.45,.62,1.0])*(1-(1-t)**1.3); yer=[(180,560,300),(980,470,230),(520,250,130)]; b1,b2=np.float32([.62,.48,.78]),np.float32([.66,.84,1.0])
    g=np.repeat(g,W,1); a,i=bulut(H,W,5 if q=='carsi' else 8,yer); g=g*(1-a)+(b1*(1-i)+b2*i)*a
    o=c*A+g*(1-A); cv2.imwrite(f'an_{q}.png',(o.clip(0,1)*255).astype(np.uint8))
for q in('carsi','col'): yap(q,0)
