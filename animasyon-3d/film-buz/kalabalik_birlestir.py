"""Arka plan + insan katmani -> video. python3 kalabalik_birlestir.py arka.png on_klasoru cikti.mp4 [yakinlasma=.06] (15 kare/sn cizim, 30 kare/sn video)"""
import sys,glob,subprocess,numpy as np,cv2
A,D,C=sys.argv[1:4]; ZM=float(sys.argv[4]) if len(sys.argv)>4 else .06; W,H=1080,1920
b=cv2.resize(cv2.imread(A),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32); F=sorted(glob.glob(D+'/*.png')); yy,xx=np.mgrid[:H,:W].astype(np.float32); v=(1-.18*(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.62))**2).clip(0,1.4)**1.4)[...,None]
GAMA=1.
def isik(q):
    'golgede kalan insanlari acar'
    if GAMA==1: return q
    q=q.copy(); al=np.maximum(q[...,3:4].astype(np.float32)/255,1e-3); q[...,:3]=np.clip(255*al*np.clip(q[...,:3]/255./al,0,1)**GAMA,0,255); return q
def golge(q,ham):
    "yerdeki golgenin kumlanmasini temizler, insanlara dokunmaz"
    al=q[...,3]; kisi=(ham>5)|(al>247); kisi=kisi.astype(np.uint8); m=(1-kisi).astype(np.float32); s=cv2.medianBlur(np.where(kisi>0,0,al).astype(np.uint8),5).astype(np.float32)
    g=lambda x,r:cv2.GaussianBlur(x,(0,0),r); y=g(np.where(kisi>0,0,al),2.2)/np.maximum(g(m,2.2),.05); y=np.clip((y-16)*1.07,0,235); o=q.copy(); o[...,3]=np.where(kisi>0,al,y); o[...,:3]*=kisi[...,None]; return o
def kare(i):
    "insan ve golge ayri katman: kenar rengi icerden tasirilir, boylece kenarda koyu/beyaz nokta kalmaz"
    q=cv2.imread(F[i],-1).astype(np.float32); c=q[...,:3]; al=q[...,3]; ham=c.max(2); kisi=((ham>5)&(al>20))|(al>247); g=lambda x,r:cv2.GaussianBlur(x,(0,0),r)
    m=1-cv2.dilate(kisi.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32); s=cv2.medianBlur(np.where(m>0,al,0).astype(np.uint8),5).astype(np.float32)*m
    a1,k1=g(s,2.2),g(m,2.2); a2,k2=g(s,9),g(m,9); w=np.clip(k1/.15,0,1); y=w*a1/np.maximum(k1,.05)+(1-w)*a2/np.maximum(k2,.02); gol=np.clip((y-16)*1.07,0,235)/255
    tam=(kisi&(al>=250)).astype(np.uint8); ic=cv2.erode(tam,np.ones((3,3),np.uint8)).astype(np.float32); tamf=tam.astype(np.float32); dl=lambda x,r:(g(c*x[...,None],r),g(x,r)[...,None])
    p1,n1=dl(ic,1.); p2,n2=dl(tamf,1.); p3,n3=dl(tamf,3.); D=np.where(n1>.06,p1/np.maximum(n1,.06),np.where(n2>.06,p2/np.maximum(n2,.06),p3/np.maximum(n3,.004))); C=np.where(ic[...,None]>0,c,D)
    if GAMA!=1: C=255*np.clip(C/255,0,1)**GAMA
    pa=np.where(kisi,al,0)/255; pa=np.where(cv2.blur((pa>.3).astype(np.float32),(3,3))<.23,0,pa).astype(np.float32); bu=lambda x,k:cv2.resize(x.astype(np.float32),(W,H),interpolation=k)
    C=bu(C,cv2.INTER_CUBIC); C=(C*1.12-g(C,1.6)*.12).clip(0,255); pa=np.clip((g(bu(pa,cv2.INTER_LINEAR),1.1)-.5)*1.5+.46,0,1)[...,None]; gol=bu(gol,cv2.INTER_LINEAR)[...,None]
    return b*(1-gol)*(1-pa)+C*pa
def boya(o,z):
    x=(o/255).clip(0,1); x=x+.16*(x*x*(3-2*x)-x); l=x.mean(2,keepdims=True); x=(x*(1+np.float32([-.045,0,.035])*l)*v).clip(0,1)*255; return cv2.warpAffine(x,np.float32([[z,0,W/2*(1-z)],[0,z,H*.45*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',C],stdin=subprocess.PIPE); n=len(F)*2
    for i in range(n):
        if i%2==0: o=kare(i//2)
        p.stdin.write(boya(o,1+ZM*i/n).tobytes())
    p.stdin.close(); p.wait(); print('bitti',n/30)
