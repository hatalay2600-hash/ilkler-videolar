"""BUTUN PLATFORMLAR (YouTube dahil): kapagi videonun BASINA koyar, varsayilan 6 kare = 0,25 sn, titreme gibi durmaz, gozle gorulur. Sure, ses ve altyazi zamani degismez.
python3 kapak_basa.py video.mp4 kapak.png cikti_Kapakli.mp4 [kare]      (hicbir yere kapaksiz video yuklenmez; YouTube'a ayrica kapak gorseli de verilir)"""
import sys,subprocess as S,cv2,numpy as np
v,k,o=sys.argv[1:4]; N=int(sys.argv[4]) if len(sys.argv)>4 else 6; c=cv2.VideoCapture(v); w,h=int(c.get(3)),int(c.get(4))
S.run(['ffmpeg','-nostdin','-v','error','-y','-i',v,'-i',k,'-filter_complex',f"[1:v]scale={w}:{h},format=yuv420p[k];[0:v][k]overlay=enable='lt(n,{N})':eof_action=repeat[v]",'-map','[v]','-map','0:a?','-c:v','libx264','-preset','medium','-crf','18','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',o],check=True)
c=cv2.VideoCapture(o); f=[c.read()[1] for _ in range(N+2)]; K=cv2.resize(cv2.imread(k),(w,h)); d=[float(np.abs(q.astype(int)-K).mean()) for q in f]; print('kare farki',[round(x,1) for x in d]); sys.exit(0 if max(d[:N])<6 and d[N]>12 else 'HATA: kapak basta degil')
