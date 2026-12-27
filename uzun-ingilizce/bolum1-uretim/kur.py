"""Bolum 1 acilis (0-32.2 sn): arazi + kisiler + ates + yagmur + altyazi. python3 kur.py cikti.mp4 | --kare t1,t2,.. out.jpg"""
import sys,json,math,subprocess,os,cv2,numpy as np,cairocffi as cairo
cv2.setNumThreads(2); W,H=1920,1080; FPS=24; K='/home/claude/ates/k/'; rg=np.random.default_rng(3); f32=np.float32; sin,cos,exp=math.sin,math.cos,math.exp
def sm(a,b,x): x=max(0.,min(1.,(x-a)/(b-a))); return x*x*(3-2*x)
def L(a,b,t): return a+(b-a)*t
def titre(t): return 1+.07*sin(t*17)+.06*sin(t*29.3+1)+.05*sin(t*7.1+2)
# ---------- gurultu + alev
def gur(n,okt,s):
    r=np.random.default_rng(s); a=np.zeros((n,n),f32); m=1;
    for o in okt: 
        g=r.random((o,o),dtype=f32); g=np.pad(g,2,mode='wrap'); q=cv2.resize(g,None,fx=n/o,fy=n/o,interpolation=cv2.INTER_CUBIC); k=int(2*n/o); a+=m*q[k:k+n,k:k+n]; m*=.55
    a-=a.min(); return a/a.max()
G1=gur(256,(4,8,16,32),1); G2=gur(256,(8,16,32,64),2)
vv,uu=np.mgrid[0:300,0:200].astype(f32); vv=np.maximum(1-vv/299,0); uu=(uu/199-.5)*2
def alev(t,guc=1.,ruz=0.,s=0):
    """300x200x3 toplamsal RGB(0..1.6)"""
    n1=cv2.remap(G1,((uu*42+s*31)%256).astype(f32),((vv*95-t*230+s*17)%256).astype(f32),1,borderMode=cv2.BORDER_WRAP); n2=cv2.remap(G2,((uu*60+s*11)%256).astype(f32),((vv*110-t*330)%256).astype(f32),1,borderMode=cv2.BORDER_WRAP)
    v=vv/max(.25,guc); u=uu+(n1-.5)*1.5*np.clip(v,0,1)**.8-ruz*v**1.5+.05*sin(t*9); w=.50*np.clip(v+.06,0,1)**.42*np.clip(1.02-v,0,1)**.85+1e-3; d=1-np.abs(u)/w; i=np.clip(d*1.9,0,1)*np.clip(1.25-v*.75-(n2-.45)*1.5*v,0,1); i=np.where(v<1.02,i,0)*np.clip(vv*14,0,1)
    i=cv2.GaussianBlur(i.astype(f32),(0,0),1.2); r=np.clip(i*2.6,0,1.35); g=np.clip(i*1.75-.28,0,1.15); b=np.clip(i*1.7-1.05,0,.75); return np.dstack([r,g,b]).astype(f32)
yy,xx=np.mgrid[0:H//4,0:W//4].astype(f32); 
def hale(x,y,r): d2=((xx*4-x)**2+(yy*4-y)**2)/(r*r); return 1/(1+d2)**1.6
def ekle(I,A,x,y): # toplamsal, x,y sol ust
    h,w=A.shape[:2]; x,y=int(round(x)),int(round(y)); a,b,c,d=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if c>a and d>b: q=I[b:d,a:c]; s=A[b-y:d-y,a-x:c-x]; q+=s*(1.15-np.minimum(q,1.1)*.75)
def alevkoy(I,x,y,h,t,guc=1,ruz=0,s=0,halo=1.,gen=.84):
    A=cv2.resize(alev(t,guc,ruz,s),(max(2,int(h*gen)),max(2,int(h))),interpolation=cv2.INTER_CUBIC); g=cv2.resize(hale(x,y-h*.35*guc,h*.85*(.6+.4*guc)),(W,H))[...,None]*halo*guc*titre(t)
    I+=g*f32([.42,.165,.045]); ekle(I,np.maximum(A,0),x-h*gen/2,y-h*.97)
    r=np.random.default_rng(s+5) # kivilcim
    for i in range(int(16*min(1,guc))):
        p,o,q=r.random(3); T=.8+.7*p; a=((t+o*3)%T)/T; ex=x+(q-.5)*h*.35+sin(t*5+i*2)*h*.05*a*3+ruz*h*a*1.2; ey=y-h*.45-a*h*(1.1+q)
        if a>.72: continue
        if not(0<=ex<W and 0<=ey<H): continue
        al=I[int(ey),int(ex)]; cv2.circle(I,(int(ex*8),int(ey*8)),int(max(1.2,h*.006)*(1-a*.6)*8),tuple(float(max(z*(1-a),w)) for z,w in zip((1.3,.62,.16),al)),-1,cv2.LINE_AA,3)
# ---------- kisiler
_o={}
def oku(ad,i):
    k=(ad,i)
    if k not in _o:
        if len(_o)>14: _o.pop(next(iter(_o)))
        a=cv2.imread(f'{K}{ad}/{i:03d}.webp',-1); n=cv2.imread(f'{K}{ad}/{i:03d}.png'); s_=900/a.shape[0]; a=cv2.resize(a,None,fx=s_,fy=s_,interpolation=cv2.INTER_CUBIC) if s_>1.01 else a; n=cv2.resize(n,(a.shape[1],a.shape[0])); a=a.astype(f32)/255; a[...,:3]=a[...,2::-1]**1.12; _o[k]=(a,n.astype(f32)/127.5-1)
    return _o[k]
_b={}
def bilgi(ad):
    if ad not in _b:
        q=json.load(open(f'{K}{ad}/bilgi.json')); z=900/q['H']; q['W']=q['W']*z; q['H']=900; q['uc']=[None if u is None else [u[0]*z,u[1]*z] for u in q['uc']]; _b[ad]=q
    return _b[ad]
def kisi(I,ad,sn,x,y,olc,isik,amb=(.27,.34,.48),dongu=False,ayna=False,bul=0,isla=0.,T=0,dz=260,cev=0.,cep=False):
    """x: orta, y: alt kenar (px); isik: (fx,fy,guc) sahne pikseli. alev ucunu dondurur"""
    B=bilgi(ad); i=int(sn*12+1e-6); i=i%B['n'] if dongu else min(i,B['n']-1); a,n=oku(ad,i); w,h=B['W']*olc,B['H']*olc; M=np.float32([[olc,0,x-w/2],[0,olc,y-h]])
    if ayna: M=np.float32([[-olc,0,x+w/2],[0,olc,y-h]])
    if cev: R=cv2.getRotationMatrix2D((x,y),cev,1); M=(np.vstack([R,[0,0,1]])@np.vstack([M,[0,0,1]]))[:2].astype(f32)
    k=np.array([[0,0],[B['W'],0],[0,B['H']],[B['W'],B['H']]],f32)@M[:,:2].T+M[:,2]; x0,y0=np.floor(k.min(0)).astype(int); x1,y1=np.ceil(k.max(0)).astype(int); x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    u=B['uc'][i]; uc=None if u is None else (M[:,:2]@np.array(u)+M[:,2])
    if x1<=x0 or y1<=y0: return uc
    M2=M.copy(); M2[:,2]-=[x0,y0]; s=(x1-x0,y1-y0); fl=cv2.INTER_AREA if olc<.6 else cv2.INTER_LINEAR
    if olc<.5: a=cv2.GaussianBlur(a*np.dstack([a[...,3:]]*3+[np.ones_like(a[...,3:])]),(0,0),.42/olc); a[...,:3]/=np.maximum(a[...,3:],1e-3)
    a=cv2.warpAffine(a,M2,s,flags=fl); n=cv2.warpAffine(n,M2,s,flags=fl); 
    if ayna: n[...,0]*=-1
    fx,fy,g=isik; Y,X=np.mgrid[y0:y1,x0:x1].astype(f32); dx,dy=fx-X,fy-Y; z=dz*max(.35,olc); d2=dx*dx+dy*dy+z*z; il=1/np.sqrt(d2); nl=np.clip((n[...,0]*dx-n[...,2]*dy-n[...,1]*z)*il,0,1); at=g/(1+d2/(620*max(.5,olc))**2); w_=(at*(.16+1.0*nl))[...,None]*f32([1.45,.80,.40]); hem=(.72+.28*n[...,2])[...,None]
    c=a[...,:3]*(f32(amb)*hem+w_)
    if isla: sp=np.clip(n[...,2]*.8+n[...,0]*-.25-n[...,1]*.35,0,1)**22; c+=(sp*isla)[...,None]*(f32([.22,.28,.36])+at[...,None]*f32([.5,.26,.1])*.5)
    A=a[...,3:]
    if bul: A=cv2.GaussianBlur(A,(0,0),bul)[...,None]; c=cv2.GaussianBlur(c*a[...,3:],(0,0),bul)/np.maximum(A,1e-3)
    q=I[y0:y1,x0:x1]; q*=(1-A); q+=c*A
    if cep: _tepe[ad]=(x0,y0,a[...,3])
    return uc
_tepe={}
# ---------- yagmur
def ylayer(n,uz,kal,s,eg=.13):
    a=np.zeros((1536,2048),np.uint8); r=np.random.default_rng(s)
    for _ in range(n):
        x,y=r.integers(0,2048),r.integers(0,1536); l=uz*r.uniform(.6,1.3); c=int(r.uniform(70,255))
        for ox in(-2048,0,2048):
            for oy in(-1536,0): 
                if -300<x+ox<2348: cv2.line(a,(int((x+ox)*16),int((y+oy)*16)),(int((x+ox-l*eg)*16),int((y+oy+l)*16)),c,kal,cv2.LINE_AA,4)
    return a
YG=[(ylayer(3000,46,1,1),1250,.20),(ylayer(900,95,1,2),2150,.34),(cv2.GaussianBlur(ylayer(170,190,3,3),(0,0),1.6),3400,.42)]
def yagmur(I,t,g,ates=None,ton=(.55,.66,.82)):
    if g<=0: return
    s=np.zeros((H,W),f32)
    for (a,v,k) in YG:
        oy=int(-v*t)%1536; ox=int(v*.13*t)%2048; b=np.take(np.take(a,np.arange(oy,oy+H)%1536,0),np.arange(ox,ox+W)%2048,1); s+=b.astype(f32)*(k/255)
    s*=g; T=np.ones((H,W,3),f32)*f32(ton)*.42
    if ates is not None: T+=cv2.resize(hale(ates[0],ates[1],430*ates[2]),(W,H))[...,None]*f32([1.15,.62,.26])*ates[3]
    I+=s[...,None]*T
def sicra(I,t,ad,xs,n,g,ates): # sirttan sicrayan damlalar
    x0,y0,A=_tepe[ad]; h,w=A.shape
    for i in range(n):
        f=int(t*24)-(i%4); r=np.random.default_rng(f*131+i*7); X=int(r.uniform(*xs))-x0
        if not 0<=X<w: continue
        c=np.flatnonzero(A[:,X]>.6); 
        if len(c)==0: continue
        yb=c[0]+y0; a=(i%4)/3; k=ates/(1+((X+x0-_at[0])/500)**2); col=tuple(float(q*g*(1-a*.75)) for q in(.62+.5*k,.72+.15*k,.86))
        for j in range(4):
            an=r.uniform(-1.25,1.25); v=r.uniform(14,40); px=X+x0+sin(an)*v*(a+.15)*1.2; py=yb-cos(an)*v*(a+.1)+a*a*30; 
            if not(0<=px<W and 0<=py<H): continue
            cv2.circle(I,(int(px*8),int(py*8)),int(r.uniform(1.2,2.8)*8),tuple(float(max(p,w)) for p,w in zip(col,I[int(py),int(px)]*1.12)),-1,cv2.LINE_AA,3)
_at=[0,0]
# ---------- arazi
class Arazi:
    def __init__(s,w,h): s.w,s.h=w,h; s.p=subprocess.Popen(['/home/claude/ates/arazi',str(w),str(h)],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    def al(s,p): s.p.stdin.write((' '.join(f'{q:.5f}' for q in p)+'\n').encode()); s.p.stdin.flush(); b=s.p.stdout.read(s.w*s.h*3); return np.frombuffer(b,np.uint8).reshape(s.h,s.w,3)
_A={}
def zemin(cam,bak,fov,T,ates=(0,0,0),guc=0,gun=(.3,1),gg=.5,sis=.0012,par=1,roll=0,yh=0,E=1.2,yari=True,bul=0,gunduz=0.,kizil=0.):
    k=(W//2,H//2) if yari else (W,H)
    if k not in _A: _A[k]=Arazi(*k)
    a=_A[k].al([*cam,*bak,fov,T,*ates,guc,*gun,gg,sis,par,roll,yh,E,gunduz,kizil,0,0]); 
    if yari: a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
    if bul: a=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),bul/4),(W,H),interpolation=cv2.INTER_CUBIC)
    return a.astype(f32)*(1/255)
_y={}
def yer(x,z):
    k=(round(x,2),round(z,2))
    if k not in _y: r=subprocess.run(['/home/claude/ates/arazi','2','2','y'],input=(' '.join(map(str,[x,0,z,x,0,z+1,.5]+[0]*17))).encode(),capture_output=True); _y[k]=float(r.stderr.split()[0])
    return _y[k]
def iz(p,cam,bak,fov):
    p,c,b=[np.array(q,float) for q in(p,cam,bak)]; f=b-c; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); d=p-c; z=d@f; return W/2+(d@r)/z/(2*fov)*H,H/2-(d@u)/z/(2*fov)*H,H/(2*fov*z)
# ---------- yazi
_y2={}
def yazi(s,boy,renk,kontur=0,font='Anton'):
    k=(s,boy,renk,kontur)
    if k not in _y2:
        if len(_y2)>40: _y2.clear()
        su=cairo.ImageSurface(cairo.FORMAT_ARGB32,1700,int(boy*2)); c=cairo.Context(su); c.select_font_face(font); c.set_font_size(boy); e=c.text_extents(s); c.move_to(850-e[2]/2-e[0],boy*1.45); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND)
        if kontur: c.set_source_rgba(.03,.02,.03,1); c.set_line_width(kontur*2); c.stroke_preserve()
        c.set_source_rgba(*renk,1); c.fill(); a=np.frombuffer(su.get_data(),np.uint8).reshape(su.get_height(),1700,4).astype(f32)/255; _y2[k]=a[...,[2,1,0,3]].copy()
    return _y2[k]
def bas(I,a,x,y,o=1.,op=1.):
    if abs(o-1)>.003: a=cv2.resize(a,None,fx=o,fy=o,interpolation=cv2.INTER_LINEAR)
    h,w=a.shape[:2]; x,y=int(x-w/2),int(y-h/2); X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0 or op<=0: return
    s=a[Y0-y:Y1-y,X0-x:X1-x]*op; q=I[Y0:Y1,X0:X1]; q*=1-s[...,3:]; q+=s[...,:3]
KEL=[(w['text'],w['start'],w['end']) for w in json.load(open('/home/claude/ates/ses/p1.json')) if not w['text'].startswith('[') and w['start']<112.8]
def obek():
    O=[];g=[]
    for i,(w,a,b) in enumerate(KEL):
        g.append((w,a,b)); s=' '.join(q[0] for q in g); son=w[-1] in '.,?!'; n=KEL[i+1][0] if i+1<len(KEL) else ''
        if son or len(g)>=3 or (len(g)==2 and len(s+n)>12): O.append([s,g[0][1],b]); g=[]
    if g: O.append([' '.join(q[0] for q in g),g[0][1],g[-1][2]])
    for i in range(len(O)): O[i][2]=min(O[i+1][1] if i+1<len(O) else O[i][2]+.4,O[i][2]+.45)
    return O
OB=obek(); VUR={'ROCKS','KENYA','MILLION','BREAKS','CUTS','CHIP','TURN','AXE','UPDATE','DEAD','ANGRY','YELLOW','EGGS','NOTHING','SMOKE','ENGLAND','BARNHAM','THOUSAND','LIGHTER','PAIN','STICK','FIRE','RAIN','YOU','TIRED','LIGHTNING','ASLEEP','EYES','DARK'}
def altyazi(I,t):
    for s,a,b in OB:
        if a<=t<b:
            S=s.upper().strip('.,'); v=any(q.strip('.,?') in VUR for q in S.split()); o=.90+.10*sm(0,.10,t-a); bas(I,yazi(S,92,(1.,.80,.28) if v else (1,1,1),9),450 if 14.3<=t<18.2 or t>=111.2 else W/2,948,o)
FL=['Halit ATALAY','SUBSCRIBE','FOLLOW']; YR=[(300,150),(1600,330),(320,620),(1640,130),(1610,640),(960,110)]
def filig(I,t): i=int(t/2); a=min(1,(t%2)/.35,(2-t%2)/.35); x,y=YR[(i*4+i//3)%6]; bas(I,yazi(FL[i%3],50,(1,1,1)),x,y,1,.17*a)
VG=1-.42*np.clip(((np.mgrid[0:H,0:W][1]/W-.5)*2)**2*.55+((np.mgrid[0:H,0:W][0]/H-.5)*2)**2*.45,0,1).astype(f32)[...,None]**1.4
exec(open('/home/claude/ates/sahneler.py').read()); exec(open('/home/claude/ates/sahneler2.py').read()) if os.path.exists('/home/claude/ates/sahneler2.py') else 0
def kare(t):
    for a,b,f in SAHNE:
        if a<=t<b: I=f(t-a,t,b-a); break
    I=np.maximum(I,0); I*=VG; I=np.where(I>.8,.8+.2*(1-np.exp(-(I-.8)*3)),I).astype(f32) if I.max()>.8 else I
    if t<.0: pass
    filig(I,t); altyazi(I,t); return cv2.convertScaleAbs(I,alpha=255)
if __name__=='__main__':
    if sys.argv[1]=='--kare':
        T=[float(q) for q in sys.argv[2].split(',')]; o=[cv2.resize(kare(t),(960,540),interpolation=cv2.INTER_AREA) for t in T]; 
        while len(o)%2: o.append(o[-1]*0)
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)])[...,::-1],[1,88])
    else:
        a,b=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (0,SAHNE[-1][1]); p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p {sys.argv[1]}'.split(),stdin=subprocess.PIPE)
        for i in range(round(a*FPS),round(b*FPS)): p.stdin.write(kare(i/FPS).tobytes()); print(i,flush=True) if i%48==0 else 0
        p.stdin.close(); p.wait()
