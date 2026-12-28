import sys,json; YON=sys.argv[1]; KARE=sys.argv[2:]; sys.argv=['x']
from film import *
import glob,subprocess
F=24; SR=14.2; DK=YON=='dikey'; W2,H2=(1080,1920) if DK else (1920,1080); k=json.load(open('/tmp/h1.json'))['cekim'][0]['kelimeler']+[['HIH!',4.42,4.9],['OFF...',7.9,8.66],['HAHAHA',11.58,12.4]]
from PIL import Image,ImageDraw,ImageFont
FD=glob.glob('/root/.claude/skills/synced/*/animasyon-uret/sablon/video/public/fonts/')[0]
from fontTools.ttLib import TTFont
def ac(ad):
    y=f'/tmp/{ad}.ttf'
    if not os.path.exists(y): f=TTFont(FD+ad+'.woff2'); f.flavor=None; f.save(y)
    return y
A1,A2=ac('montserrat-latin-800-normal'),ac('montserrat-latin-ext-800-normal'); EXT=set('İıĞğŞş')
yk={}
def yaz(s,b):
    if s not in yk:
        f1,f2=ImageFont.truetype(A1,b),ImageFont.truetype(A2,b); fs=[f2 if c in EXT else f1 for c in s]; w=[f.getlength(c) for f,c in zip(fs,s)]; e=b//8; im=Image.new('RGBA',(int(sum(w))+4*e,int(b*1.5))); d=ImageDraw.Draw(im)
        for tur in(0,1):
            x=2*e
            for f,c,q in zip(fs,s,w): d.text((x,int(b*1.12)),c,font=f,anchor='ls',fill=(255,255,255,255) if tur else (18,18,20,255),stroke_width=0 if tur else e,stroke_fill=(18,18,20,255)); x+=q
        yk[s]=np.array(im)[...,[2,1,0,3]]
    return yk[s]
def buyuk(w): return (w if w[0]!='O' and w.isupper() else w.rstrip('.,!?')).replace('i','İ').replace('ı','I').upper()
def koy(o,s,x,y,z,ac=0,al=1.): # merkez
    h,w=s.shape[:2]; c,q=math.cos(math.radians(ac))*z,math.sin(math.radians(ac))*z; M=np.float32([[c,-q,x-c*w/2+q*h/2],[q,c,y-q*w/2-c*h/2]]); ko=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]])@M.T; x0,y0=np.maximum(np.floor(ko.min(0)).astype(int),0); x1,y1=np.minimum(np.ceil(ko.max(0)).astype(int)+1,[o.shape[1],o.shape[0]])
    if x1<=x0 or y1<=y0: return
    M[:,2]-=[x0,y0]; p=s.astype(np.float32); p[...,:3]*=p[...,3:]/255; t=np.clip(cv2.warpAffine(p,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC),0,255); r=o[y0:y1,x0:x1]; r[:]=np.clip(r*(1-t[...,3:]/255*al)+t[...,:3]*al,0,255).astype(np.uint8)
AY,OT=cv2.imread('/tmp/ayak.png',-1),cv2.imread('/tmp/ot.png',-1); oku=lambda d,i:cv2.imread(f'{d}/{min(i,len(glob.glob(d+"/*.webp"))-1):04d}.webp',-1)
PY=None
def halka_(cx,cy,r): # marka halkasi: lacivert daire, sari cizgi
    n=cx,cy,r; s=np.zeros((2*r+40,2*r+40,4),np.uint8); m=r+20; yy,xx=np.mgrid[:2*r+40,:2*r+40]; d=np.hypot(xx-m,yy-m); g=np.clip(1-(yy-20)/(2*r),0,1)[...,None]; s[...,:3]=np.float32([92,52,28])*(.62+.55*g); cv2.circle(s,(m,m),r-5,(60,200,255,255),13 if r>200 else 10,cv2.LINE_AA); a=np.clip(r-d,0,1)*255; s[...,3]=a; return s
RX,RY,RR=(250,1287,226) if DK else (222,888,168); HL=halka_(RX,RY,RR)
def kare(n):
    t=n/F; global PY
    if DK: bg=su(t*.5,3)
    else:
        P=cv2.imread(K+'pano.png') if PY is None else PY; PY=P; x=700+t*14; bg=cv2.warpAffine(P,np.float32([[1.32,0,-x],[0,1.32,-170]]),(W2,H2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    o=cv2.GaussianBlur(bg,(0,0),4 if DK else 5).copy(); 
    c=oku('/tmp/ht/c',n)
    if DK: koy(o,c,790,H2-1240*.96/2,.96)
    else: koy(o,c,1230,H2-1240*.80/2,.80)
    if DK: # karakter belden asagisi kadrajda surer: alt bant sahnenin kendi suyu
        pass
    g=S(1.55,1.8,t)*(1-S(13.9,14.2,t)*0); zp=1+.18*math.exp(-6*max(0,t-1.7))*math.sin(max(0,t-1.7)*18); ax,ay=(560,330) if DK else (690,300); z=(.80 if DK else .66)*g*zp; ay+=8*math.sin(t*1.8)
    if t>1.55:
        u=S(5.3,5.6,t); 
        if u>0: koy(o,OT,ax-172*z/ .8*.8,ay-118*z-110*z*u+60*z,z*.95*(.4+.6*u))
        koy(o,AY,ax,ay,z,2.5*math.sin(t*1.3))
    h=oku('/tmp/ht/h',n)
    if 1:
        koy(o,HL,RX,RY,1.); zz=.455*RR/226; hx,hy=RX+4,RY+RR-6-1300*zz/2; q=np.zeros((H2,W2,4),np.uint8); x0=int(hx-1500*zz/2); y0=int(hy-1300*zz/2); s=cv2.resize(h,None,fx=zz,fy=zz,interpolation=cv2.INTER_AREA); sh,sw=s.shape[:2]; yy,xx=np.mgrid[y0:y0+sh,x0:x0+sw]; ic=np.clip(RR-11-np.hypot(xx-RX,yy-RY)+.5,0,1); ust_=np.where(yy<RY+165*RR/226,1.,0.); eln=np.clip((yy-(RY+165*RR/226))/1.,0,1); m=np.maximum(ic,ust_); s=s.copy(); s[...,3]=(s[...,3]*m).astype(np.uint8); koy(o,s,x0+sw/2,y0+sh/2,1.); hl=HL.copy(); yy2,xx2=np.mgrid[:hl.shape[0],:hl.shape[1]]; d2=np.hypot(xx2-RR-20,yy2-RR-20); hl[...,3]=(hl[...,3]*np.clip(d2-(RR-12),0,1)*np.clip((yy2-RR-20-140*RR/226)/25,0,1)).astype(np.uint8); koy(o,hl,RX,RY,1.)
    for w,a,b in k:
        if a-.05<=t<b+.16 and not any(a2-.05<=t and a2>a for _,a2,_b in k): s=yaz(buyuk(w),108 if DK else 96); koy(o,s,540 if DK else 1010,1594 if DK else 936,(.86+.14*S(a-.05,a+.07,t))*min(1,(W2-160)/s.shape[1]))
    return o
if KARE and KARE[0]=='kare':
    for n in KARE[1].split(','): cv2.imwrite(f'/tmp/an_{YON}_{int(n):04d}.jpg',kare(int(n)))
else:
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W2}x{H2}','-r','24','-i','-','-i','/tmp/hses.wav','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'/home/claude/kayik/Halit_Anlatici_{YON.capitalize()}.mp4'],stdin=subprocess.PIPE)
    for n in range(int(SR*F)): p.stdin.write(kare(n).tobytes())
    p.stdin.close(); p.wait(); print('bitti')
