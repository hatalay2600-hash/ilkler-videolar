"""Arka plan + insan katmani -> video. python3 kalabalik_birlestir.py arka.png on_klasoru cikti.mp4 [yakinlasma=.06] (15 kare/sn cizim, 30 kare/sn video)"""
import sys,glob,subprocess,numpy as np,cv2
A,D,C=sys.argv[1:4]; ZM=float(sys.argv[4]) if len(sys.argv)>4 else .06; W,H=1080,1920
b=cv2.resize(cv2.imread(A),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32); F=sorted(glob.glob(D+'/*.png')); yy,xx=np.mgrid[:H,:W].astype(np.float32); v=(1-.18*(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.62))**2).clip(0,1.4)**1.4)[...,None]
def golge(q):
    "yerdeki golgenin kumlanmasini temizler, insanlara dokunmaz"
    al=q[...,3]; kisi=(q[...,:3].max(2)>13)|(al>247); kisi=kisi.astype(np.uint8); kisi=cv2.dilate(kisi,np.ones((2,2),np.uint8)); m=(1-kisi).astype(np.float32); s=cv2.medianBlur(np.where(kisi>0,0,al).astype(np.uint8),5).astype(np.float32)
    g=lambda x,r:cv2.GaussianBlur(x,(0,0),r); y=g(np.where(kisi>0,0,al),2.2)/np.maximum(g(m,2.2),.05); y=np.clip((y-16)*1.07,0,235); o=q.copy(); o[...,3]=np.where(kisi>0,al,y); o[...,:3]*=kisi[...,None]; return o
def kare(i):
    q=cv2.imread(F[i],-1).astype(np.float32); q[...,:3]*=q[...,3:]/255; q=golge(q); q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,255); q[...,:3]=(q[...,:3]*1.35-cv2.GaussianBlur(q[...,:3],(0,0),1.6)*.35).clip(0,255); return b*(1-q[...,3:]/255)+q[...,:3]
def boya(o,z):
    x=(o/255).clip(0,1); x=x+.16*(x*x*(3-2*x)-x); l=x.mean(2,keepdims=True); x=(x*(1+np.float32([-.045,0,.035])*l)*v).clip(0,1)*255; return cv2.warpAffine(x,np.float32([[z,0,W/2*(1-z)],[0,z,H*.45*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',C],stdin=subprocess.PIPE); n=len(F)*2
    for i in range(n):
        if i%2==0: o=kare(i//2)
        p.stdin.write(boya(o,1+ZM*i/n).tobytes())
    p.stdin.close(); p.wait(); print('bitti',n/30)
