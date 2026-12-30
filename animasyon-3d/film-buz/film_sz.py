"""Sozsuz: ilk hesap makinesi. python3 film_sz.py [kare t1,t2]"""
import sys; _a=sys.argv; sys.argv=['x','sz']
from film import *
import film as FM
sys.argv=_a
HK='/home/claude/hesap/k/'; C=[('baba',3.0),('cocuk',2.2),('kadran',3.4),('acil',5.0),('elde',2.7),('topla',1.2),('sevinc',2.4),('cep',3.2)]; T0=[sum(d for _,d in C[:i]) for i in range(len(C))]; SURE=sum(d for _,d in C); FPS=24
_ck={}
def oku(c,i):
    k=(c,i)
    if k not in _ck:
        im=cv2.imread(HK+f'{c}/{i:03d}.png'); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); im=np.clip(im.astype(np.float32)*1.35-cv2.GaussianBlur(im,(0,0),1.8).astype(np.float32)*.35,0,255).astype(np.uint8); _ck[k]=im
        while len(_ck)>4: del _ck[next(iter(_ck))]
    return _ck[k]
ds2=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def ara(c,x,son):
    "yarim hizda cizilen agir hareketleri akisla tamamlar"
    x=min(max(x,0),son); q=int(round(x))
    if os.path.exists(HK+f'{c}/{q:03d}.png'): return oku(c,q)
    i=int(x//2)*2; u=(x-i)/2
    if u<.02 or i+2>son: return oku(c,i)
    a,b=oku(c,i),oku(c,i+2); kc=lambda q:cv2.resize(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),(540,960)); A,B_=kc(a),kc(b); f=cv2.resize(ds2.calc(A,B_,None),(W,H))*2; g=cv2.resize(ds2.calc(B_,A,None),(W,H))*2
    p=cv2.remap(a,_xx-f[...,0]*u,_yy-f[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); q=cv2.remap(b,_xx-g[...,0]*(1-u),_yy-g[...,1]*(1-u),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); return (p*(1-u)+q*u).astype(np.uint8)
from film import _xx,_yy
ZS=dict(baba=(1.0,1.08,.45,.4),cocuk=(1.0,1.09,.5,.45),sevinc=(1.0,1.05,.5,.45))
def kare(t):
    j=max(i for i,a in enumerate(T0) if a<=t+1e-6); c,L=C[j]; tc=t-T0[j]; n=int(round(tc*24))
    if c in ZS: o=kareler(c)[int(tc*15)%20]; z0,z1,cx,cy=ZS[c]; z=z0+(z1-z0)*tc/L; o=cv2.warpAffine(o,np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC).astype(np.float32); o=o.mean(2,keepdims=True)*.24+o*.76; o=(255*(o/255).clip(0,1)**.86).astype(np.uint8); o=renk(o)
    elif c=='acil': o=ara('acil',n,118)
    elif c=='topla': o=ara('acil',74*(1-S(0,1.12,tc)),118)
    elif c=='cep': o=ara('cep',n,74)
    else: o=oku(c,min(n,80 if c=='kadran' else 63))
    o=o.copy(); halka_koy(o,t)
    q=int(t//4); a=.28*S(0,.25,t%4)*(1-S(3.7,4.,t%4)); koy(o,yaz('Halit ATALAY',44,e=3),*[(300,215),(760,1740),(770,240)][q%3],1,0,a)
    if c=='baba': g=S(.2,.45,tc)*(1-S(2.7,2.95,tc)); g>0 and koy(o,yaz('1642',150,(255,214,74)),540,360,.8+.2*g,0,g)
    if c=='kadran':
        s='7' if tc<1.75 else '7 + 5' if tc<2.75 else '7 + 5 = 12'; b=0.3 if tc<1.75 else 1.75 if tc<2.75 else 2.75; g=S(b,b+.12,tc); g>0 and koy(o,yaz(s,140,(255,214,74) if '=' in s else (255,255,255)),540,1660,.75+.25*g,0,g)
    return o
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='kare':
        for q in sys.argv[2].split(','): cv2.imwrite(f'/tmp/f_sz_{float(q):05.1f}.jpg',kare(float(q)))
    else:
        n=round(SURE*FPS); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','/home/claude/buz/sz_ses_siz.mp4'],stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(kare(i/FPS).tobytes())
        p.stdin.close(); p.wait(); print('bitti',n/FPS)
