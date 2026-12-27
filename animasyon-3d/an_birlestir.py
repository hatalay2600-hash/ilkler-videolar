import cv2,numpy as np,subprocess,sys,functools
W,H=1080,1920; FPS=24
BG={q:cv2.imread(f'an_{q}.png')[...,:3].astype(np.float32)/255 for q in('carsi','col')}
@functools.lru_cache(300)
def kar(a,f):
    im=cv2.imread(f'arsiv_an/{a}/{f//2*2:03d}.png',-1).astype(np.float32)/255; al=im[...,3]; 
    ys=np.nonzero(al.max(1)>.5)[0]; return im,ys[-1]
YK=1.0
TON=dict(carsi=(np.float32([1.02,1.06,1.10])*1.10,np.float32([.55,.62,.72])),col=(np.float32([.90,1.04,1.18])*1.06,np.float32([.45,.62,.85])))
def zemin(q,z,cx,cy):  # kamera: z yakinlik, (cx,cy) bakilan nokta
    M=np.float32([[z,0,W/2-z*cx],[0,z,H/2-z*cy]]); b=cv2.warpAffine(BG[q],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return b,M
def ciz(q,a,f,x,y,s,z,cx,cy,yer=None):
    b,M=zemin(q,z,cx,cy); im,alt=kar(a,f); alt=yer or alt; k=s*z*YK; X=M[0,0]*x+M[0,2]; Y=M[1,1]*y+M[1,2]
    A=np.float32([[k,0,X-310*k],[0,k,Y-alt*k]]); p=im.copy(); p[...,:3]*=1; t,_=TON[q]
    al=cv2.warpAffine(im[...,3],A,(W,H),flags=cv2.INTER_LINEAR)
    # yere dusen golge
    sx,sq=(.75,.15) if q=='carsi' else (-.75,.16)
    G=np.float32([[k,-sx*k*.5*(1 if q=='carsi' else 1),0],[0,sq*k,0]]); G[0,2]=X-(310*G[0,0]+alt*G[0,1]); G[1,2]=Y-10*k-alt*G[1,1]
    g=cv2.warpAffine(im[...,3],G,(W,H)); g=cv2.GaussianBlur(g,(0,0),1.2)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=cv2.warpAffine(im[...,3],np.float32([[k,0,X-310*k],[0,k*.10,Y-6*k-alt*k*.10]]),(W,H)); u=cv2.GaussianBlur(u,(0,0),1.5)
    b=b*(1-np.clip(np.maximum(g,u),0,1)[...,None]*np.float32([.28,.45,.40] if q=='carsi' else [.34,.46,.34]))
    # onceden carpilmamis renk: alfa ile tasi
    c=cv2.warpAffine(im[...,:3]*im[...,3:],A,(W,H),flags=cv2.INTER_LINEAR); 
    lum=np.clip(c,0,1); o=b*(1-al[...,None])+lum; v=1-.0*np.clip(((xx/W-.5)**2/.30+(yy/H-.5)**2/.42)-.45,0,1); o=o*v[...,None]
    l=o.mean(2,keepdims=True); o=l+(o-l)*1.03; return (np.clip(o,0,1)*255).astype(np.uint8)
E_=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
HIZ=dict(usta=24.,kiz=24.)
def kareler():
    S=1.06
    for f in range(46): u=f/45; yield ciz('carsi','usta/yuru',f%24,-60+HIZ['usta']*(f//2*2),1500,S,1.03+.06*u,540,960)
    n=0
    for a,m in(('selam',40),('konus',44)):
        for f in range(m): u=n/83; n+=1; yield ciz('carsi','usta/'+a,f,560,1500,S,1.42+.14*E_(u),556,1105-45*u)
    for f in range(46): u=f/45; yield ciz('col','kiz/yuru',(f+6)%24,-60+HIZ['kiz']*(f//2*2),1500,S,1.08-.04*u,540,960)
    n=0
    for a,m in(('sasir',34),('gul',36),('selam',40)):
        for f in range(m): u=n/109; n+=1; yield ciz('col','kiz/'+a,f,530,1500,S,1.42+.14*E_(u),526,1105-45*u)
if __name__=='__main__':
    if len(sys.argv)>1:
        want=set(map(int,sys.argv[1].split(',')))
        for i,k in enumerate(kareler()):
            if i in want: cv2.imwrite(f'/tmp/r{i:03d}.jpg',k)
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart','an_demo.mp4'],stdin=subprocess.PIPE)
        for k in kareler(): p.stdin.write(cv2.cvtColor(k,cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait()
