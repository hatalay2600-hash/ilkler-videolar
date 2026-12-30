import cv2,subprocess,numpy as np,glob,os
d='ates1/'; Y={}
for l in open(d+'yama.txt'):
    n,a,b=map(int,l.split()); c=cv2.VideoCapture(f'{d}yama_{a}.mp4'); i=a
    while 1:
        ok,f=c.read()
        if not ok: break
        Y[i]=cv2.imencode('.png',f,[cv2.IMWRITE_PNG_COMPRESSION,1])[1]; i+=1
H=sorted(glob.glob(d+'hal/h/*.webp')); z=.42; X0,Y0=int(190-750*z),int(1080-1300*z+14); os.makedirs('teslim',exist_ok=True)
p=subprocess.Popen('ffmpeg -y -nostats -v error -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 24 -i - -i ates1/son.wav -c:v libx264 -preset medium -crf 18 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart teslim/Dont_Let_the_Fire_Go_Out_1.mp4'.split(),stdin=subprocess.PIPE)
c=cv2.VideoCapture(d+'taban.mp4'); i=0; son=-1
while 1:
    ok,f=c.read()
    if not ok: break
    if i in Y: f=cv2.imdecode(Y[i],1)
    j=min(i//2,len(H)-1)
    if j!=son: q=cv2.imread(H[j],-1).astype(np.float32); al=q[...,3:]/255; q=np.dstack([q[...,:3]*al,q[...,3]]); q=cv2.resize(q,(int(1500*z),int(1300*z)),interpolation=cv2.INTER_AREA); son=j; x0,y0=max(0,X0),max(0,Y0); q=q[y0-Y0:y0-Y0+1080-y0,x0-X0:]
    h,w=q.shape[:2]; r=f[y0:y0+h,x0:x0+w].astype(np.float32); f[y0:y0+h,x0:x0+w]=np.clip(r*(1-q[...,3:]/255)+q[...,:3],0,255); p.stdin.write(f.tobytes()); i+=1
p.stdin.close(); p.wait(); print(i,len(H))
