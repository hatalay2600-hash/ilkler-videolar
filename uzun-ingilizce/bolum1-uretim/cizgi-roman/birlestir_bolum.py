"""Bolum parcalarini birlestirir: python3 birlestir_bolum.py Cikis.mp4 ates1:1958 ates2  (her klasorde taban.mp4, son.wav, hal/h; :N = son kare, :B-N ya da :B- = B. kareden basla)"""
import cv2,subprocess,numpy as np,glob,sys,os
out=sys.argv[1]; z=.42; X0,Y0=int(190-750*z),int(1080-1300*z+14); os.makedirs('teslim',exist_ok=True); S=[]; P=[]
for a in sys.argv[2:]: d,_,n=a.partition(':'); b0,_,n=n.rpartition('-'); b0=int(b0 or 0); c=cv2.VideoCapture(d+'/taban.mp4'); t=int(c.get(7)); P.append((d,b0,min(t,int(n)) if n else t)); w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',d+'/son.wav','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2); m=P[-1][2]*2000; w=np.vstack([w,np.zeros((max(0,m-len(w)),2),np.float32)])[b0*2000:m].copy(); f=np.linspace(0,1,480)[:,None]; w[:480]*=f; w[-480:]*=f[::-1]; S.append(w)
open('/tmp/s.raw','wb').write(np.vstack(S).tobytes())
p=subprocess.Popen(f'ffmpeg -y -nostats -v error -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 24 -i - -f f32le -ar 48000 -ac 2 -i /tmp/s.raw -c:v libx264 -preset medium -crf 19 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {out}'.split(),stdin=subprocess.PIPE)
for d,b0,n in P:
    H=sorted(glob.glob(d+'/hal/h/*.webp')); c=cv2.VideoCapture(d+'/taban.mp4'); son=-1; Y={int(y.split('_')[-1][:-4]):y for y in glob.glob(d+'/yama_*.mp4')}; yc=None
    for i in range(n):
        ok,f=c.read(); j=min(i//2,len(H)-1)
        if not ok: raise SystemExit(f'{d} kare {i} yok')
        if i in Y: yc=cv2.VideoCapture(Y[i])  # yama_<kare>.mp4 = o kareden baslayan yenilenmis yer
        if yc is not None:
            o2,f2=yc.read()
            if o2: f=f2
            else: yc=None
        if i<b0: continue
        if j!=son: q=cv2.imread(H[j],-1).astype(np.float32); al=q[...,3:]/255; q=np.dstack([q[...,:3]*al,q[...,3]]); q=cv2.resize(q,(int(1500*z),int(1300*z)),interpolation=cv2.INTER_AREA); son=j; x0,y0=max(0,X0),max(0,Y0); q=q[y0-Y0:y0-Y0+1080-y0,x0-X0:]
        h,w=q.shape[:2]; r=f[y0:y0+h,x0:x0+w].astype(np.float32); f[y0:y0+h,x0:x0+w]=np.clip(r*(1-q[...,3:]/255)+q[...,:3],0,255); p.stdin.write(f.tobytes())
    print(d,n,len(H))
p.stdin.close(); p.wait()
