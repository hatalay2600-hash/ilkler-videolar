"""python3 film.py tr|en [kare t1,t2..]"""
import sys,os,json,math,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
DIL=sys.argv[1]; W,H=1080,1920; F=30; B='/home/claude/buz/'; KW=json.load(open(B+f'ses/{DIL}.json')) if DIL!='sz' else []
S=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(1,max(0,(t-a)/(b-a))))
def bas(k):
    T=[w[0] for w in KW]; n=len(k.split()); return next(KW[z][1] for z in range(len(T)) if ' '.join(T[z:z+n])==k)
CEK=dict(tr=[('serbet',0),('dron',"İran'da,"),('soru','Buzdolabı'),('kaz','İşe'),('duvar','Yanına'),('golge','Duvarın tek'),('su','Gece olunca'),('donma','Çölde'),('kir','Ertesi'),('tasi','Nereye?'),('ic','Araya'),('kapi','Yaz gelince'),('tasi2','Adı'),('mutfak','İranlılar')],
 en=[('serbet',0),('dron','This is Persia,'),('soru','No fridge,'),('kaz','They start'),('duvar','Next to'),('golge','Its only'),('su','At night'),('donma','The desert'),('kir','The next'),('tasi','Where to?'),('ic','They stack'),('kapi','When summer'),('tasi2',"It's called"),('mutfak','In Iran,')]).get(DIL,[])
CEK=[(c,0 if k==0 else bas(k)-.10) for c,k in CEK]; SURE=(KW[-1][2]+.35) if KW else 0
# cekim basina yakinlasma: (basla, bitir, merkez x, merkez y)
ZM=dict(serbet=(1.0,1.08,.5,.40),dron=(1.0,1.10,.62,.40),soru=(1.0,1.08,.45,.45),kaz=(1.08,1.0,.5,.45),duvar=(1.0,1.07,.5,.35),golge=(1.08,1.0,.5,.45),su=(1.0,1.09,.45,.62),donma=(1.0,1.06,.45,.35),kir=(1.0,1.08,.5,.55),tasi=(1.0,1.07,.45,.6),ic=(1.06,1.0,.5,.5),kapi=(1.0,1.09,.42,.55),tasi2=(1.42,1.30,.48,.38),mutfak=(1.0,1.08,.6,.45))
ETI=dict(tr=dict(dron=('İRAN','YAKLAŞIK 2.400 YIL ÖNCE'),duvar=('10 METRE',''),tasi2=('YAHÇAL','BUZ ÇUKURU')),en=dict(dron=('PERSIA','ABOUT 2,400 YEARS AGO'),duvar=('30 FEET',''),tasi2=('YAKHCHAL','ICE PIT'))).get(DIL,{})
FIL=['Halit ATALAY']+(['ABONE OL','TAKİP ET'] if DIL=='tr' else ['SUBSCRIBE','FOLLOW'] if DIL=='en' else [])
sys_a=sys.argv; sys.argv=['x',B+'bos.png',B+'on/serbet','x']; import kalabalik_birlestir as KB; sys.argv=sys_a
_on={}
def kareler(c):
    "bir cekimin 20 karelik dongusu, arka planla birlesmis"
    if c in _on: return _on[c]
    _on.clear(); b=cv2.resize(cv2.imread(B+f'arka/{c}.png'),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); KB.b=b; KB.F=sorted(glob.glob(B+f'on/{c}/*.png')); KB.GAMA=dict(soru=.72,serbet=.85,duvar=.88).get(c,1.); _on[c]=[np.clip(KB.kare(i),0,255).astype(np.uint8) for i in range(len(KB.F))] or [b.clip(0,255).astype(np.uint8)]; return _on[c]
rn=np.random.default_rng(4); gr=np.zeros((H,W),np.float32)
for f_,a_ in((14,.5),(40,.3),(110,.2)): gr+=a_*cv2.resize(rn.random((H//f_+2,W//f_+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
gr=(gr-gr.min())/(gr.max()-gr.min()); _yy,_xx=np.mgrid[:H,:W].astype(np.float32)
_ice=None
def ozel(c,i,t,L):
    global _ice
    if c=='donma': # once su, sonra kenardan ice dogru buz
        if _ice is None:
            on=kareler('donma2'); s=cv2.resize(cv2.imread(B+'arka/donma.png'),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); KB.GAMA=1.; KB.b=s; KB.F=sorted(glob.glob(B+'on/donma2/*.png')); _ice=([np.clip(KB.kare(q),0,255).astype(np.uint8) for q in range(20)],list(on))
        a,b=_ice[0][i],_ice[1][i]; t0=L[1] if L[1] else 1.; u=S(t0,t0+1.5,t)*1.25; d=.26*gr+.74*(1-np.clip((_yy-1210)/710,0,1)); m=np.clip((u-d)/.10,0,1)[...,None]; k=np.clip(1-np.abs(u-d)/.05,0,1)[...,None]*(np.abs(a.astype(np.float32)-b).max(2,keepdims=True)>6); return np.clip(a*(1-m)+b*m+k*np.float32([60,48,34]),0,255).astype(np.uint8)
    o=kareler(c)[i%len(kareler(c))]
    if c=='su': # akan su: parlak seritler asagidan havuza
        P=np.array(SUP,np.float32); m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[P.astype(np.int32)],1.); m=cv2.GaussianBlur(m,(0,0),5); dx=5*np.sin(_yy*.045+t*9+_xx*.03)+3*np.sin(_yy*.11+t*13); dy=6*np.sin(_yy*.03+t*8); q=cv2.remap(o,_xx+dx*m,_yy+dy*m,cv2.INTER_LINEAR).astype(np.float32); iz=np.roll(gr,-int(t*420),0); iz=cv2.resize(iz[::3],(W,H)); g=np.clip((iz-.50)/.45,0,1)**1.3*m; return np.clip(q+g[...,None]*np.float32([95,82,58]),0,255).astype(np.uint8)
    return o
SUP=[(0,0)]*3
try: SUP=json.load(open(B+'su_kanal.json'))
except Exception: pass
FD=glob.glob('/root/.claude/skills/synced/*/animasyon-uret/sablon/video/public/fonts/')[0]
def ac(ad):
    y=f'/tmp/{ad}.ttf'
    if not os.path.exists(y): f=TTFont(FD+ad+'.woff2'); f.flavor=None; f.save(y)
    return y
A1,A2=ac('montserrat-latin-800-normal'),ac('montserrat-latin-ext-800-normal'); EXT=set('İıĞğŞş≈'); yk={}
def yaz(s,b,renk=(255,255,255),e=None):
    k=(s,b,renk)
    if k not in yk:
        f1,f2=ImageFont.truetype(A1,b),ImageFont.truetype(A2,b); fs=[f2 if c in EXT and c!='≈' else f1 for c in s]; w=[f.getlength(c) for f,c in zip(fs,s)]; e=b//8 if e is None else e; im=Image.new('RGBA',(int(sum(w))+4*e+4,int(b*1.5))); d=ImageDraw.Draw(im)
        for tur in(0,1):
            x=2*e
            for f,c,q in zip(fs,s,w): d.text((x,int(b*1.12)),c,font=f,anchor='ls',fill=(*renk,255) if tur else (18,18,20,255),stroke_width=0 if tur else e,stroke_fill=(18,18,20,255)); x+=q
        yk[k]=np.array(im)[...,[2,1,0,3]]
    return yk[k]
buyuk=(lambda w:w.rstrip('.,!?').replace('i','İ').replace('ı','I').upper()) if DIL!='en' else (lambda w:w.rstrip('.,!?').upper())
def koy(o,s,x,y,z=1.,ac=0,al=1.):
    h,w=s.shape[:2]; c,q=math.cos(math.radians(ac))*z,math.sin(math.radians(ac))*z; M=np.float32([[c,-q,x-c*w/2+q*h/2],[q,c,y-q*w/2-c*h/2]]); ko=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]])@M.T; x0,y0=np.maximum(np.floor(ko.min(0)).astype(int),0); x1,y1=np.minimum(np.ceil(ko.max(0)).astype(int)+1,[o.shape[1],o.shape[0]])
    if x1<=x0 or y1<=y0: return
    M[:,2]-=[x0,y0]; p=s.astype(np.float32); p[...,:3]*=p[...,3:]/255; t=np.clip(cv2.warpAffine(p,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC),0,255); r=o[y0:y1,x0:x1]; r[:]=np.clip(r*(1-t[...,3:]/255*al)+t[...,:3]*al,0,255).astype(np.uint8)
RX,RY,RR=250,1287,226
def halka_(r):
    s=np.zeros((2*r+40,2*r+40,4),np.uint8); m=r+20; yy,xx=np.mgrid[:2*r+40,:2*r+40]; d=np.hypot(xx-m,yy-m); g=np.clip(1-(yy-20)/(2*r),0,1)[...,None]; s[...,:3]=np.float32([92,52,28])*(.62+.55*g); cv2.circle(s,(m,m),r-5,(60,200,255,255),13,cv2.LINE_AA); s[...,3]=np.clip(r-d,0,1)*255; return s
HL=halka_(RR); _hz={}; ZZ=.455; NH=len(glob.glob(B+f'hal/{DIL}/*.webp')); dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def hk(i):
    i=min(max(i,0),NH-1)
    if i not in _hz:
        s=cv2.imread(B+f'hal/{DIL}/{i:04d}.webp',-1); s=cv2.resize(s,None,fx=ZZ,fy=ZZ,interpolation=cv2.INTER_AREA).astype(np.float32); s[...,:3]*=s[...,3:]/255; _hz[i]=s
        for k in [k for k in _hz if k<i-3]: del _hz[k]
    return _hz[i]
_fl={}
def akis(i):
    if i not in _fl:
        g=lambda s:cv2.cvtColor(np.clip(s[...,:3]+(255-s[...,3:])*.5,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY); a,b=g(hk(i)),g(hk(i+1)); _fl[i]=(dis.calc(a,b,None),dis.calc(b,a,None))
        for k in [k for k in _fl if k<i-3]: del _fl[k]
    return _fl[i]
def halit(t):
    q=t*12; i=int(q); u=q-i
    if u<.04 or i>=NH-1: s=hk(i).copy()
    else:
        f,g=akis(i); a,b=hk(i),hk(i+1); h,w=a.shape[:2]; yy,xx=np.mgrid[:h,:w].astype(np.float32); A=cv2.remap(a,xx-f[...,0]*u,yy-f[...,1]*u,cv2.INTER_LINEAR); C=cv2.remap(b,xx-g[...,0]*(1-u),yy-g[...,1]*(1-u),cv2.INTER_LINEAR); s=A*(1-u)+C*u
    al=np.maximum(s[...,3:],1e-3); s=np.concatenate([np.clip(s[...,:3]*255/al,0,255),s[...,3:]],2); return s
_y2,_x2=np.mgrid[:HL.shape[0],:HL.shape[1]]; HL2=HL.copy(); HL2[...,3]=(HL[...,3]*np.clip(np.hypot(_x2-RR-20,_y2-RR-20)-(RR-12),0,1)*np.clip((_y2-RR-20-140)/25,0,1)).astype(np.uint8)
def halka_koy(o,t):
    s=halit(t); koy(o,HL,RX,RY); hx,hy=RX+4,RY+RR-6-1300*ZZ/2; x0,y0=int(hx-1500*ZZ/2),int(hy-1300*ZZ/2); h,w=s.shape[:2]; yy,xx=np.mgrid[y0:y0+h,x0:x0+w]; ic=np.clip(RR-11-np.hypot(xx-RX,yy-RY)+.5,0,1); m=np.maximum(ic,np.where(yy<RY+165,1.,0.)); s=s.copy(); s[...,3]*=m; koy(o,s.astype(np.uint8),x0+w/2,y0+h/2); koy(o,HL2,RX,RY)
def renk(o): x=o.astype(np.float32)/255*1.07; l0=x.mean(2,keepdims=True); x=(l0+(x-l0)*1.14).clip(0,1); x=x+.16*(x*x*(3-2*x)-x); l=x.mean(2,keepdims=True); return ((x*(1+np.float32([-.045,0,.035])*l)*KB.v).clip(0,1)*255).astype(np.uint8)
def yazilar(o,t,cekim=None,tc=0,Lc=9):
    n=int(t//2); s=FIL[n%len(FIL)]; x,y=[(300,215),(700,1745),(760,250),(420,1760),(330,330)][n%5]; a=(0 if cekim in ETI and y<400 else .30)*S(0,.25,t%2)*(1-S(1.75,2.,t%2))*(0 if SURE*.56-.1<t<SURE*.56+2.3 else 1); koy(o,yaz(s,44,e=3),x,y,1,0,a)
    if cekim in ETI:
        a,b=ETI[cekim]; g=S(.15,.4,tc)*(1-S(Lc-.25,Lc-.02,tc)); 
        if g>0: koy(o,yaz(a,104,(255,214,74)),(650 if cekim=='duvar' else 540),330,.8+.2*g,0,g); b and koy(o,yaz(b,54),540,428,.8+.2*g,0,g)
    if DIL in('tr','en'):
        tm=SURE*.56; g=S(tm,tm+.25,t)*(1-S(tm+2.,tm+2.25,t))
        if g>0:
            for j,(q,r_) in enumerate(((FIL[1],(255,92,72)),(FIL[2],(255,214,74)))): koy(o,yaz(q,60,r_),540,250+86*j+(1-g)*-40,1+.05*math.sin(t*9+j),0,g)
    for i,(w,a,b) in enumerate(KW):
        nx=KW[i+1][1] if i+1<len(KW) else 99
        if a-.05<=t<min(b+.16,nx-.05): s=yaz(buyuk(w),108); koy(o,s,560,1594,(.86+.14*S(a-.05,a+.07,t))*min(1,(W-180)/s.shape[1]))
def kare(t):
    j=max(i for i,(c,a) in enumerate(CEK) if a<=t+1e-6); c,a=CEK[j]; L=(CEK[j+1][1] if j+1<len(CEK) else SURE)-a; tc=t-a; kk=c.replace('tasi2','tasi'); ek=None
    if c=='donma': ek=bas('sabaha buz' if DIL=='tr' else 'and by')-a
    o=ozel(kk,int(tc*15)%20,tc,(L,ek)); z0,z1,cx,cy=ZM[c]; z=z0+(z1-z0)*tc/L; o=cv2.warpAffine(o,np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o=renk(o); halka_koy(o,t); yazilar(o,t,c,tc,L); return o
if __name__=='__main__':
    if len(sys.argv)>2 and sys.argv[2]=='kare':
        for q in sys.argv[3].split(','): cv2.imwrite(f'/tmp/f_{DIL}_{float(q):05.1f}.jpg',kare(float(q)))
    else:
        n=round(SURE*F); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',B+f'{DIL}_ses_siz.mp4'],stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(kare(i/F).tobytes())
        p.stdin.close(); p.wait(); print('bitti',n/F)
