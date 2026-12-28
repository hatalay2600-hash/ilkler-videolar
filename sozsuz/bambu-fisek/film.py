from motor import *
import motor
S_='stroke="#170d12" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
def sp(ad,w,h,cx,cy,ic): return (svg_png(ad,w,h,ic),cx,cy)
# --- arka planlar
def gokg(a):
    y=np.linspace(0,1,1000)[:,None,None]; T_=dict(orman=((10,18,46),(60,74,120)),cadde=((14,14,44),(96,60,92)),sehir=((6,10,30),(40,44,92)),atolye=((60,40,24),(60,40,24)))[a]; g=np.repeat(renk(*T_[0])*(1-y)+renk(*T_[1])*y,3240,1).astype(np.float32); r=np.random.default_rng(3); st=np.zeros((1000,3240),np.float32)
    for _ in range(700): st[r.integers(0,640),r.integers(0,3240)]=r.uniform(.25,1)
    g+=np.maximum(st,cv2.GaussianBlur(st,(0,0),1.)*3)[...,None]*(.8 if a!='sehir' else .4)
    if a in('orman','cadde'):
        m=np.zeros((1000,3240),np.float32); cv2.circle(m,(1890 if a=='orman' else 1330,190),62,1.,-1,cv2.LINE_AA); g=g*(1-m[...,None])+m[...,None]*renk(255,246,214)*(.86+.14*fbm(3240,1000,60,60,4,2)[...,None]); g+=cv2.GaussianBlur(m,(0,0),60)[...,None]*renk(255,236,190)*.5
    return g
@functools.lru_cache(None)
def pano(a):
    y=K+f'pano-{a}.png'
    if os.path.exists(y): return cv2.imread(y)
    p=cv2.imread(K+a+'.png',-1).astype(np.float32)/255; al=p[...,3:]; c=np.clip((p[...,:3]-.40)*1.2+dict(orman=.50,atolye=.46,cadde=.48,sehir=.46)[a],0,1); g=gokg(a)
    if a=='sehir': c=c*.62
    s=np.exp(-((np.arange(1000)-860)/190.)**2)[:,None,None]*dict(orman=.30,atolye=0,cadde=.12,sehir=.22)[a]; c=c*(1-s)+s*renk(96,112,160); o=np.clip(g,0,1)*(1-al)+c*al; o=o+cv2.GaussianBlur(np.clip(o-.70,0,1),(0,0),20)*np.float32([.4,.85,1.25])*1.7; o=u8(np.clip(o,0,1)); cv2.imwrite(y,o); return o
def dz(ad,f):
    y=K+ad+'.png'
    if not os.path.exists(y): cv2.imwrite(y,f())
    return cv2.imread(y)
def kar_(): n=fbm(2048,2048,300,120,7,5)[...,None]; q=fbm(2048,2048,20,14,3,6)[...,None]; return u8(np.clip(renk(150,170,214)*(.62+.42*n)+q*.07,0,1))
def tahta():
    a=np.zeros((2048,2048,3),np.float32); r=np.random.default_rng(2); n=fbm(2048,2048,700,16,6,8)[...,None]
    for j in range(16): a[:,j*128:(j+1)*128]=renk(128,80,44)*r.uniform(.78,1.12)
    a=a*(.74+.45*n.transpose(1,0,2)); a[:,::128]*=.3; a[:,1::128]*=.4; a[:,2::128]*=.6; return u8(np.clip(a,0,1))
ZM=dict(orman=dz('z_kar',kar_),atolye=dz('z_tahta',tahta),cadde=cv2.imread(K+'tas.png'),sehir=cv2.imread(K+'tas.png')); ZB={k:cv2.GaussianBlur(v,(0,0),5) for k,v in ZM.items()}; TNK=dict(orman=[1.05,1,.98],atolye=[.92,.98,1.05],cadde=[.80,.68,.76],sehir=[.72,.56,.52])
def yer(a,cx=0,isikg=None):
    g=pano(a); o=np.empty((H,W,3),np.uint8); ox=dict(orman=1010,atolye=1080,cadde=700,sehir=1080)[a]+cx*28; o[:KY]=g[950-KY:950][:,np.clip(np.arange(W)+int(ox),0,3239)]
    tr=lambda q:np.abs((q+2047)%4094-2047).astype(np.float32); u=tr((MX[KY:]+cx)*300+500); v=tr(MZ[KY:]*230); y=cv2.remap(ZM[a],u,v,cv2.INTER_LINEAR); f=cv2.remap(ZB[a],u,v,cv2.INTER_LINEAR); z=np.clip((Zm[KY:]-4)/6,0,1)[...,None]; y=(y*(1-z)+f*z)*np.float32(TNK[a])
    n=520; R=cv2.resize(cv2.GaussianBlur(cv2.resize(o[KY-1:KY-1-n:-1],(W//4,n//4)),(0,0),sigmaX=2,sigmaY=10),(W,n)).astype(np.float32); q=np.linspace(dict(orman=.25,atolye=.30,cadde=.55,sehir=.75)[a],0,n)[:,None,None]; y[:n]=y[:n]*(1-q)+R*q; o[KY:]=np.clip(y,0,255).astype(np.uint8); return o
def isik(o,x,y,r,c,g=1.):
    q=int(r*2.1); y0,y1,x0,x1=max(0,int(y)-q),min(H,int(y)+q),max(0,int(x)-q),min(W,int(x)+q)
    if y1<=y0 or x1<=x0: return
    yy,xx=np.mgrid[y0:y1:4,x0:x1:4].astype(np.float32); a=np.exp(-((xx-x)**2+(yy-y)**2)/(r*r)*1.6)*g; L=cv2.resize((a[...,None]*np.float32(c[::-1])).astype(np.float32),(x1-x0,y1-y0)); o[y0:y1,x0:x1]=cv2.add(o[y0:y1,x0:x1],np.clip(L,0,255).astype(np.uint8))
def golge(o,x,y,w,h=22,a=.45):
    y0,y1=max(0,int(y)-90),min(H,int(y)+90)
    if y1<=y0: return
    G_=np.zeros(((y1-y0)//4+1,W//4),np.float32); cv2.ellipse(G_,(int(x/4),int((y-y0)/4)),(max(1,int(w/4)),max(1,int(h/4))),0,0,360,1,-1); G_=cv2.resize(cv2.GaussianBlur(G_,(0,0),4),(W,y1-y0))[...,None]; o[y0:y1]=(o[y0:y1]*(1-a*G_)).astype(np.uint8)
TON=dict(orman=np.float32([.92,.88,.96]),atolye=np.float32([.86,.94,1.02]),cadde=np.float32([.90,.86,.98]),sehir=np.float32([1.,.86,.84]))
def f_(o,z,ad,i,x,y,s,ay=0,hop=0):
    im=kr(ad,i); im=im[:,::-1] if ay else im; golge(o,x,y+4,(125-60*hop)*s,18*s); bin_(o,(im,im.shape[1]/2,alt(ad,i)),x,y-hop*170*s,s,0,1,TON[z])
# --- canavar (ozgun)
def tuy(n,rx,ry,cx,cy,d): return 'M'+' '.join(f'{"L" if i else ""}{cx+(rx+(d if i%2 else 0))*math.cos(i*math.pi/n):.0f} {cy+(ry+(d if i%2 else 0))*math.sin(i*math.pi/n):.0f}' for i in range(2*n))+'Z'
GOV=f'<path d="M150 110Q90 90 84 20Q130 30 176 84M350 110Q410 90 416 20Q370 30 324 84" fill="#f0d8a0" {S_}/><path d="{tuy(26,176,166,250,250,26)}" fill="#5a4ac0" {S_}/><path d="{tuy(20,112,96,250,318,16)}" fill="#8a7ce8"/><path d="M96 190l-20 -16M404 190l20-16M120 330l-26 12M380 330l26 12" stroke="#3a2c90" stroke-width="9" stroke-linecap="round"/>'
GOZ=lambda dx,dy,p:f'<circle cx="190" cy="212" r="50" fill="#fff6c0" {S_}/><circle cx="310" cy="212" r="50" fill="#fff6c0" {S_}/><circle cx="{190+dx}" cy="{212+dy}" r="{p}" fill="#170d12"/><circle cx="{310+dx}" cy="{212+dy}" r="{p}" fill="#170d12"/><circle cx="{182+dx}" cy="{204+dy}" r="{p*.3:.0f}" fill="#fff"/><circle cx="{302+dx}" cy="{204+dy}" r="{p*.3:.0f}" fill="#fff"/>'
KZG='<path d="M134 168L226 190M366 168L274 190" stroke="#170d12" stroke-width="17" stroke-linecap="round"/>'
DIS='<path d="M170 306Q250 352 330 306Q322 378 250 382Q178 378 170 306Z" fill="#3a1030" '+S_+'/><path d="M186 316l14 34 16-22M314 316l-14 34-16-22" fill="#fff" stroke="#170d12" stroke-width="6" stroke-linejoin="round"/>'
CNV=dict(sinsi=sp('c_s',500,460,250,430,GOV+GOZ(-14,6,20)+KZG+DIS),kork=sp('c_k',500,460,250,430,GOV+GOZ(0,0,10)+'<path d="M132 140Q170 116 214 136M368 140Q330 116 286 136" stroke="#170d12" stroke-width="13" fill="none" stroke-linecap="round"/><ellipse cx="250" cy="340" rx="40" ry="50" fill="#3a1030" '+S_+'/>'),
 mutlu=sp('c_m',500,460,250,430,GOV+GOZ(0,-20,30)+DIS+'<path d="M190 100L250 -4 310 100Q250 122 190 100Z" fill="#e8324a" '+S_+'/><path d="M212 66Q250 82 288 66M228 36Q250 46 272 36" stroke="#ffe14a" stroke-width="12" fill="none"/><circle cx="250" cy="8" r="18" fill="#ffe14a" '+S_+'/>'))
AYK=sp('c_a',110,120,50,14,'<path d="M34 10Q52 0 70 10L74 74Q108 80 100 106H24Q22 80 32 74Z" fill="#4638a0" '+S_+'/>')
def canavar(o,ad,x,y,s,t,kos=0,ay=0,z='orman',ez=0):
    w=2*math.pi*3.2*t; hop=kos*34*abs(math.sin(w)); golge(o,x,y+4,170*s,22*s); ton=TON[z]
    for k,d in enumerate((-78,78)): a=kos*48*math.sin(w+k*math.pi); im,cx,cy=AYK; bin_(o,(im[:,::-1] if ay else im,cx,cy),x+d*s,y-104*s-hop*s,s,-a if ay else a,1,ton)
    im,cx,cy=CNV[ad]; im=im[:,::-1] if ay else im
    if ez: im=cv2.resize(im,(int(im.shape[1]*(1+ez)),int(im.shape[0]*(1-ez)))); cx,cy=im.shape[1]/2,cy*(1-ez)
    bin_(o,(im,cx,cy),x,y-62*s-hop*s,s,kos*7*math.sin(w)*(1 if not ay else -1),1,ton)
# --- ates, kivilcim, patlama
def ates(o,x,y,s,t,g=1.):
    isik(o,x,y-90*s,460*s,(255,140,50),.50*g*(1+.08*math.sin(t*19)+.06*math.sin(t*31))); [cv2.ellipse(o,(int(x+k*62*s),int(y+8*s)),(int(44*s),int(26*s)),0,0,360,c,-1 if j==0 else 4,cv2.LINE_AA) for k in(-2,-1,0,1,2) for j,c in((0,(96,92,100)),(1,(18,13,23)))]
    for a in(-14,12): bin_(o,ODN,x,y-8*s,s*.8,a)
    for (w,h,c,sd) in((120,250,(44,92,236),0),(84,180,(50,166,252),1.7),(46,108,(160,236,255),3.1)):
        L=[];R_=[]
        for i in range(9): u=i/8; ww=w*s*(math.sin(math.pi*(u*.86+.14))**.8)*(1-u*.35); dx=22*s*u*math.sin(t*9+sd+u*5)+10*s*u*math.sin(t*17+sd); yy=y-10*s-h*s*g*u*(1+.10*math.sin(t*13+sd)); L.append((x+dx-ww*(1-u**3)*.62,yy)); R_.append((x+dx+ww*(1-u**3)*.62,yy))
        P=np.int32(np.array(L+R_[::-1])*8); (sd==0) and cv2.polylines(o,[P],True,(18,13,23),int(16*s),cv2.LINE_AA,3); cv2.fillPoly(o,[P],c,cv2.LINE_AA,3)
ODN=sp('odun',340,80,170,40,'<path d="M20 14H320V66H20Q4 40 20 14Z" fill="#7a4a28" '+S_+'/><ellipse cx="320" cy="40" rx="16" ry="27" fill="#d8a868" '+S_+'/>')
def bambu_(k): c,d,e=(('#8ab84a','#5e8a2e','#b8dc7a'),('#5a4a2a','#33261a','#ff9a3a'))[k]; return sp(f'bam{k}',420,90,210,45,f'<path d="M14 16H406V74H14Z" fill="{c}" {S_}/><path d="M14 54H406V74H14Z" fill="{d}"/><path d="M20 26H400" stroke="{e}" stroke-width="7" opacity=".8"/>'+''.join(f'<path d="M{x} 8Q{x+9} 45 {x} 82" stroke="#170d12" stroke-width="20" fill="none"/><path d="M{x} 12Q{x+9} 45 {x} 78" stroke="{c}" stroke-width="8" fill="none"/>' for x in(110,210,310))+f'<ellipse cx="406" cy="45" rx="12" ry="29" fill="{d}" {S_}/>')
BM=[bambu_(0),bambu_(1)]
def bang(o,x,y,q,b=1.,sd=1):
    """cizgi film patlamasi; ekran parlamaz"""
    if not 0<=q<1.1: return
    r=np.random.default_rng(sd); g=1-math.exp(-q*9); so=S(.45,1.1,q); L=o.copy(); P=[(x+math.cos(a)*d*200*b*g,y+math.sin(a)*d*160*b*g-110*q*b,r.uniform(44,96)*b*(.4+.7*g),int(r.integers(3))) for a,d in zip(r.uniform(0,6.3,26),r.uniform(.1,1,26)**.7)]
    if q<.16:
        n=11; st=[(x+(330 if i%2 else 170)*b*(.6+g*.5)*math.cos(i*math.pi/n),y+(330 if i%2 else 170)*b*(.6+g*.5)*math.sin(i*math.pi/n)) for i in range(2*n)]; cv2.fillPoly(L,[np.int32(st)],(70,196,255),cv2.LINE_AA); cv2.polylines(L,[np.int32(st)],True,(18,13,23),9,cv2.LINE_AA)
    for px,py,rr,k in P: cv2.circle(L,(int(px),int(py)),int(rr+6),(18,13,23),-1,cv2.LINE_AA)
    sc=S(.10,.55,q); CA=[(60,140,240),(72,176,250),(50,100,214)]; CB=[(120,112,112),(150,142,140),(96,90,92)]
    for m,dx in((.8,0),(1.,.14)):
        for px,py,rr,k in P: c=[CA[k][i]*(1-sc)+CB[k][i]*sc for i in range(3)]; cv2.circle(L,(int(px-rr*dx),int(py-rr*dx)),int(rr*(1 if dx==0 else .8)),tuple(float(v*m) for v in c),-1,cv2.LINE_AA)
    cv2.addWeighted(L,1-so,o,so,0,o)
    for k in range(int(22*b)): a=r.uniform(-3.0,-.14); v=r.uniform(500,1300)*b; px=x+v*math.cos(a)*q; py=y+v*math.sin(a)*q+1300*q*q; cv2.circle(o,(int(px),int(py)),int(max(1,8*b*(1-q))),(90,206,255),-1,cv2.LINE_AA)
def kiv(o,x,y,t,s=1.):
    """kahraman kivilcim"""
    isik(o,x,y,130*s,(255,170,60),.8); n=8; R=(46+8*math.sin(t*37))*s; st=[(x+(R if i%2 else R*.36)*math.cos(i*math.pi/n+t*7),y+(R if i%2 else R*.36)*math.sin(i*math.pi/n+t*7)) for i in range(2*n)]; cv2.fillPoly(o,[np.int32(np.array(st)*8)],(40,150,255),cv2.LINE_AA,3); cv2.circle(o,(int(x),int(y)),int(17*s),(190,246,255),-1,cv2.LINE_AA); r=np.random.default_rng(int(t*24))
    for _ in range(9): a=r.uniform(0,6.3); d=r.uniform(30,96)*s; cv2.circle(o,(int(x+d*math.cos(a)),int(y+d*math.sin(a))),int(r.uniform(2,6)*s),(110,214,255),-1,cv2.LINE_AA)
# --- havai fisek
RNK=[(255,70,90),(255,206,70),(90,220,255),(150,110,255),(110,255,150),(255,140,60),(255,120,220)]
def fisekler(o,L,t):
    """L: (t0,x,y,R,renk no,tur)"""
    h,w=H//2,W//2; A=np.zeros((h,w,3),np.uint8); var=0
    for i,(t0,x,y,R,c,tur) in enumerate(L):
        q=t-t0
        if -.55<q<0: u=1+q/.55; yy=y+(1500-y)*(1-u)**1.5; [cv2.circle(A,(int((x+6*math.sin(j+t*30))/2),int((yy+j*16)/2)),max(1,int(4-j*.35)),(90,180,255),-1,cv2.LINE_AA) for j in range(9)]; var=1
        if not 0<=q<2.1: continue
        var=1; r=np.random.default_rng(i+50); n=84 if tur!=1 else 56; g=1-math.exp(-q*3.0); fa=1-S(.9,2.1,q); fa*=min(1,q/.10+.2); col=np.array(RNK[c%7][::-1],float); col2=np.array(RNK[(c+2)%7][::-1],float)
        for k in range(n):
            a=k*2.39996+r.uniform(-.06,.06); m=math.sqrt((k+.5)/n) if tur==0 else 1.*r.uniform(.94,1.04) if tur==1 else r.uniform(.3,1); f0=lambda qq:(x+R*m*(1-math.exp(-qq*3.0))*math.cos(a),y+R*m*(1-math.exp(-qq*3.0))*math.sin(a)+70*qq*qq*(1.7 if tur==2 else 1)); p1=f0(q); p0=f0(max(0,q-(.10 if tur!=2 else .34))); cc=(col if (m<.6)==(tur==0) or tur else col2)*fa*(.55+.45*(r.random() if q>.9 else 1)); cv2.line(A,(int(p0[0]*4),int(p0[1]*4)),(int(p1[0]*4),int(p1[1]*4)),tuple(map(float,cc)),2,cv2.LINE_AA,3); cv2.circle(A,(int(p1[0]*4),int(p1[1]*4)),20,tuple(map(float,np.minimum(255,cc*.6+140*fa))),-1,cv2.LINE_AA,3)
    if var: B=cv2.resize(cv2.GaussianBlur(cv2.resize(A,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),5),(W,H)); cv2.add(o,cv2.resize(A,(W,H)),o); cv2.addWeighted(o,1,B,1.1,0,o)
    return A
@functools.lru_cache(None)
def sayi_nokta(s):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('L',(1080,460)); ImageDraw.Draw(im).text((540,230),s,255,ImageFont.truetype('/tmp/fg.ttf',360),anchor='mm'); a=np.array(im); r=np.random.default_rng(1); ys_,xs_=np.nonzero(a>128); p=[]; 
    for k in r.permutation(len(xs_)):
        q=(xs_[k],ys_[k])
        if all((q[0]-u)**2+(q[1]-v)**2>15**2 for u,v in p[-500:]): p.append(q)
        if len(p)>430: break
    return p
def yil_fisek(o,s,q,cx,cy,t):
    if q<0: return
    A=np.zeros((H//2,W//2,3),np.uint8); r=np.random.default_rng(4); g=1-math.exp(-q*4.2)
    for x,y in sayi_nokta(s):
        x1,y1=cx+(x-540)*.92,cy+(y-230)*.92; px,py=cx+(x1-cx)*g,cy+(y1-cy)*g; tw=.62+.38*math.sin(t*r.uniform(7,15)+r.uniform(0,6)); c=RNK[1] if r.random()<.72 else (255,255,235); cv2.circle(A,(int(px*4),int(py*4)),int(8*r.uniform(3.2,4.6)),tuple(float(v*tw) for v in c[::-1]),-1,cv2.LINE_AA,3)
    B=cv2.resize(cv2.GaussianBlur(cv2.resize(A,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),4),(W,H)); cv2.add(o,cv2.resize(A,(W,H)),o); cv2.addWeighted(o,1,B,1.2,0,o)
def yazi(o,s,x,y,b,a=1.):
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype('/tmp/fg.ttf',b); im=Image.new('L',(1000,int(b*1.5))); ImageDraw.Draw(im).text((500,b*.75),s,255,f,anchor='mm'); d=np.array(im,np.float32)[...,None]/255; e=cv2.dilate(d,np.ones((13,13)))[...,None]*a; d=d*a; x0,y0=int(x-500),int(y-b*.75); c0=max(0,-x0); c1=min(1000,W-x0); d=d[:,c0:c1]; e=e[:,c0:c1]; x0+=c0; q=o[y0:y0+len(d),x0:x0+c1-c0].astype(np.float32); q=q*(1-e)+e*np.float32([30,18,24]); q=q*(1-d)+d*np.float32([225,246,255]); o[y0:y0+len(d),x0:x0+c1-c0]=q.astype(np.uint8)
MASA=sp('masa',760,360,380,340,'<path d="M20 20H740V64H20Z" fill="#8a4a2a" '+S_+'/><path d="M60 64H110L96 340H66ZM650 64H700L694 340H664Z" fill="#6a3620" '+S_+'/><path d="M110 64H650V104Q380 130 110 104Z" fill="#6a3620" '+S_+'/>')
KASE=sp('kase',200,130,100,120,'<path d="M10 30H190Q180 116 130 120H70Q20 116 10 30Z" fill="#c8d8d4" '+S_+'/><path d="M24 34Q100 -16 176 34Z" fill="#2a2630" '+S_+'/><path d="M30 62H170" stroke="#3a7a9a" stroke-width="9"/>')
FIT=sp('fitilb',130,420,65,410,'<path d="M20 30H110V410H20Z" fill="#8ab84a" '+S_+'/><path d="M78 30H110V410H78Z" fill="#5e8a2e"/><path d="M8 150H122M8 280H122" stroke="#170d12" stroke-width="22"/><path d="M12 150H118M12 280H118" stroke="#a8d060" stroke-width="9"/><ellipse cx="65" cy="30" rx="46" ry="15" fill="#2a2630" '+S_+'/>')
CTP=sp('catapat',120,86,60,43,'<path d="M8 20H52V66H8Z" fill="#e02a34" '+S_+'/><path d="M68 20H112V66H68Z" fill="#e02a34" '+S_+'/><path d="M8 30H52M68 30H112" stroke="#ffd25a" stroke-width="8"/>')
ROK=sp('roket',150,620,75,610,'<path d="M70 300H82V610H70Z" fill="#c8965a" '+S_+'/><path d="M36 110H114V360H36Z" fill="#e02a34" '+S_+'/><path d="M36 150H114V186H36ZM36 290H114V326H36Z" fill="#ffd25a"/><path d="M36 110L75 14 114 110Z" fill="#ffd25a" '+S_+'/><path d="M36 110H114V360H36Z" fill="none" '+S_+'/>')
YOLA=[(-80,1660),(200,1690),(420,1640),(620,1680),(760,1600),(742,1440),(700,1216)]
def egri(P,u):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=u*d[-1]; return float(np.interp(q,d,P[:,0])),float(np.interp(q,d,P[:,1]))
from scipy.interpolate import splprep,splev
def yumus(P,n=90): tck,_=splprep(np.array(P,float).T,s=0); return np.array(splev(np.linspace(0,1,n),tck)).T
FA=yumus(YOLA); DIZI=yumus([(300,560),(330,760),(300,960),(360,1150),(330,1330)],60)
C=[('han',6.0),('sim',3.1),('yuz',1.9),('song',4.6),('uc',1.5),('sehir',6.9)]
T0=np.r_[0,np.cumsum([c[1] for c in C])]; SURE=float(T0[-1])
def sahne(ad,q,t):
    f=q*12; D=dict(C)[ad]
    if ad=='han':
        ucan=None
        o=yer('orman',.5*S(4.2,6,q)); B1,B2=1.9,4.0; fx,fy=600,1430; vur=[q-B1,q-B2]
        # canavar calidan bakar
        cx=905; 
        if q<4.25: k='kork' if B1<q<B1+1.0 or q>B2 else 'sinsi'; up=50*S(.3,.7,q)-(90*S(B1+.25,B1+.45,q)-90*S(B1+1.0,B1+1.3,q)); canavar(o,k,cx+(14*math.sin(q*60) if k=='kork' else 0),1275-up,.80,q,0,1)
        else: canavar(o,'kork',cx+1500*(q-4.25)**1.3,1290,.84,q,1,0)
        for x,r_ in((800,64),(870,84),(960,92),(1050,80)): cv2.circle(o,(x,1290),r_+6,(18,13,23),-1,cv2.LINE_AA)
        for x,r_ in((800,64),(870,84),(960,92),(1050,80)): cv2.circle(o,(x,1290),r_,(74,70,38),-1,cv2.LINE_AA); cv2.circle(o,(x-12,1270),int(r_*.7),(206,190,176),-1,cv2.LINE_AA)
        ho=lambda z:max([max(0,math.sin(math.pi*min(1,max(0,v/.42)))) if 0<v<.42 else 0 for v in(z,)]+[0]); hop=max(ho(vur[0]),ho(vur[1])); zi=0<vur[0]<.8 or 0<vur[1]<.8; zf=min(9,((vur[0] if vur[0]<.8 else vur[1])*12)) if zi else 0
        ates(o,fx,fy,1.0,t,1+.25*sum(math.exp(-v*3) for v in vur if v>0))
        for z0,b in((.583,B1),(2.883,B2)):
            v=q-z0
            if 0<v<.45: u=v/.45; ucan=(367+233*u,1028+350*u-150*math.sin(math.pi*u),.62,-52+398*u)
            elif v>=.45 and q<b: u=(q-z0-.45)/(b-z0-.45); sk=1+.10*math.sin(q*42)*u; bin_(o,BM[0],fx,1378,.66*sk,-14+3*math.sin(q*50)*u); bin_(o,BM[1],fx,1378,.66*sk,-14+3*math.sin(q*50)*u,.9*u)
        if zi: f_(o,'orman','nzip',zf,130,1500,.92,0,hop); f_(o,'orman','czip',zf,860,1680,1.0,0,hop*1.2)
        else: f_(o,'orman','nsev' ,f%12 if q>2.6 else 0,130,1500,.92); f_(o,'orman','csev',f%12 if q>2.6 or q<.6 else 1,860,1680,1.0)
        if zi: f_(o,'orman','kzip',zf,290,1640,1.12,0,hop*.8)
        elif q<1.2: f_(o,'orman','katb' if q<.583 else 'kat',min(11,(q*12)),290,1640,1.12)
        elif 2.3<q<3.5: f_(o,'orman','katb' if q<2.883 else 'kat',min(11,max(0,((q-2.3)*12))),290,1640,1.12)
        else: f_(o,'orman','kat',11,290,1640,1.12) if q<2.3 or q<4 else f_(o,'orman','ksev',f%12,290,1640,1.12)
        if ucan: bin_(o,BM[0],*ucan,1,TON['orman'])
        bang(o,fx,1330,vur[0],.75,3); bang(o,fx,1310,vur[1],1.15,5)
        if q>4.1: u=(q-4.1); kiv(o,fx+90+430*u,1240-520*u+330*u*u,t,.9)
        a=S(.05,.2,q)*(1-S(1.5,1.75,q)); a and yazi(o,'CHINA, 200 BC',540,330,96,a); kar(o,t,0,.7); return yakinla(o,1+.05*q/D,600,1300)
    if ad=='sim':
        o=yer('atolye',.2*q); P=q-2.15; bam=(700,1220)
        canavar(o,'sinsi' if q<1.7 else 'kork',118,1330,.62,q,0,0,'atolye'); 
        for a,b in((0,(18,13,23)),(1,(96,150,190))): cv2.polylines(o,[np.int32(FA*8)],False,b,(16,7)[a],cv2.LINE_AA,3)
        f_(o,'atolye','dold' if P<0 else 'szip',f%12 if P<0 else min(9,int(P*12)),400,1540,1.16,0,0 if P<0 else math.sin(math.pi*min(1,P/.42))*.7 if P<.42 else 0)
        golge(o,680,1572,330,30); bin_(o,MASA,690,1570,.86,0,1,TON['atolye']); bin_(o,KASE,520,1294,.80,0,1,TON['atolye'])
        if P<0: bin_(o,FIT,700,1294,.74+.02*math.sin(q*40)*S(1.6,2.1,q),2*math.sin(q*40)*S(1.6,2.1,q),1,TON['atolye'])
        if P<0: u=min(1,(q+.1)/2.2); x,y=egri(FA,u); y=y if u<.99 else y; kiv(o,x,y-(0 if u<.8 else 170*(u-.8)/.2),t,.9)
        bang(o,690,1130,P,1.9,8); a=S(.3,.45,q)*(1-S(1.8,2.0,q)); a and yazi(o,'AROUND 850',540,330,110,a); return yakinla(o,1+.06*q/D,560,1250)
    if ad=='yuz':
        o=cv2.GaussianBlur(yer('atolye',2),(0,0),8); im=kr('syuz',min(23,f)).copy(); h_,w_=im.shape[:2]; m=np.zeros((h_//2,w_//2),np.float32); r=np.random.default_rng(5)
        for x,y,b in((.42,.50,.026),(.57,.42,.022),(.50,.40,.018),(.56,.56,.016),(.46,.22,.05),(.58,.18,.04),(.40,.75,.06),(.62,.82,.07)):
            for _ in range(7): cv2.circle(m,(int((x+r.normal(0,b*.5))*w_/2),int((y+r.normal(0,b*.4))*h_/2)),int(r.uniform(.35,.75)*b*w_/2),1.,-1,cv2.LINE_AA)
        m=cv2.resize(cv2.GaussianBlur(m,(0,0),1.5),(w_,h_))[...,None]*.68; im[...,:3]=(im[...,:3]*(1-m)+m*np.float32([92,84,82])).astype(np.uint8); b=.05*math.exp(-4*q)*math.sin(q*18); bin_(o,(im,688,1370),540,1925,1.80*(1+b),2*math.sin(q*5),1,TON['atolye'])
        L=o.copy(); r=np.random.default_rng(6); [cv2.circle(L,(int(r.uniform(150,930)+40*math.sin(q*3+k)),int(1750-900*((q*.35+k/16)%1))),int(r.uniform(40,110)),(150,146,150),-1,cv2.LINE_AA) for k in range(16)]; L=cv2.blur(L,(41,41)); cv2.addWeighted(L,.34*(1-q/D*.7),o,1-.34*(1-q/D*.7),0,o); return yakinla(o,1+.06*q/D,540,1000)
    if ad=='song':
        o=yer('cadde',.4*q); 
        if 1.2<q<3.6: canavar(o,'kork',-250+700*(q-1.2),1230,.74,q,1,0,'cadde')
        cv2.line(o,(330,1560),(330,540),(18,13,23),36,cv2.LINE_AA); cv2.line(o,(330,1560),(330,540),(74,138,170),20,cv2.LINE_AA); cv2.line(o,(320,548),(320,548),(18,13,23),1); golge(o,330,1562,70,12)
        u=S(.5,.55,q)*min(1,max(0,(q-.5)/2.6)); n=26; kal=int((1-u)*n+.999) if q>.5 else n; DZ=DIZI+np.stack([14*np.sin(np.linspace(0,3,60)+t*4)*np.linspace(0,1,60),np.zeros(60)],1); DZ=DZ+[110,0]; cv2.line(o,(330,552),(int(DZ[0,0]),int(DZ[0,1])),(18,13,23),16,cv2.LINE_AA); cv2.polylines(o,[np.int32(DZ[:max(2,int(60*(1-u)))])],False,(60,170,220),7,cv2.LINE_AA)
        for k in range(kal): x,y=DZ[min(59,int(k/n*59))]; bin_(o,CTP,x,y,.92,10*math.sin(k*1.3+t*5),1,TON['cadde'])
        x,y=DZ[min(59,int((1-u)*59))]
        if q<.5: kiv(o,-60+(x+60)*(q/.5),1500-(1500-y)*(q/.5)**1.5,t,.9)
        elif u<1: kiv(o,x,y,t,1.); [bang(o,x+r_[0],y+26+r_[1],(q*9+k*.31)%1*.42,.34,int(q*9+k*.31)*3+k) for k,r_ in enumerate(((-30,0),(36,20),(0,60)))]
        r=np.random.default_rng(8)
        for k in range(90):
            z0=.55+2.6*k/90; v=q-z0
            if v>0: yy=1330-800*(z0-.55)/2.6; a=r.uniform(-2.8,-.3); w_=r.uniform(120,460); px=440+w_*math.cos(a)*(1-math.exp(-v*3))*1.1+12*math.sin(v*6+k); py=min(1500+90*((k*37)%10)/10,yy+w_*math.sin(a)*(1-math.exp(-v*4))+420*v*v*.5+120*v); cv2.fillConvexPoly(o,np.int32(cv2.boxPoints(((px,py),(17,10),k*40+(200*v if py<1500 else 0)))),(52,42,(224,190)[k%2]),cv2.LINE_AA)
            else: r.uniform(0,1),r.uniform(0,1)
        zi=.5<q<1.1; hop=math.sin(math.pi*min(1,(q-.5)/.4)) if .5<q<.9 else 0
        f_(o,'cadde','fenz' if zi else 'fen',min(9,((q-.5)*12)) if zi else f%12,905,1560,1.10,0,hop); f_(o,'cadde','kizz' if zi else 'kiz',min(9,((q-.5)*12)) if zi else (f+4)%12,170,1680,1.10,0,hop)
        # roket
        rq=q-3.95; ry=1610-(2600*rq*rq+260*rq if rq>0 else 0); golge(o,640,1614,60,10); bin_(o,ROK,640+(3*math.sin(q*70) if q>3.6 else 0),ry,.80,0,1,TON['cadde'])
        if q>3.1 and rq<0: u2=(q-3.1)/.85; kiv(o,440+200*u2,560+800*u2-260*math.sin(math.pi*u2),t,.9)
        if rq>0: isik(o,640,ry-240,260,(255,170,70),.8); [cv2.circle(o,(int(640+18*math.sin(k*9+t*40)),int(ry-230+k*22)),int(26-k*1.6),((60,170,255),(120,220,255))[k%2],-1,cv2.LINE_AA) for k in range(13)]
        a=S(.2,.35,q)*(1-S(2.0,2.25,q)); a and yazi(o,'AROUND 1100',580,330,104,a); return yakinla(o,1+.05*q/D,560,1100)
    if ad=='uc':
        u=q/D; y=np.linspace(0,1,H)[:,None,None]; o=u8(np.repeat(renk(8,12,36)*(1-y)+renk(38,36,84)*y,W,1).astype(np.float32)); r=np.random.default_rng(11)
        for k in range(150): z=r.uniform(.2,1); yy=(r.uniform(0,2100)+q*1500*z)%2100-90; x=r.uniform(0,W); cv2.line(o,(int(x),int(yy)),(int(x),int(yy+46*z)),tuple(float(180*z+60) for _ in range(3)),max(1,int(3*z)),cv2.LINE_AA)
        x=540+22*math.sin(q*11); y0=1130-120*S(0,1,u); 
        for k in range(26): cv2.circle(o,(int(x-22*math.sin((q-k*.012)*11)*0+16*math.sin(k*2.1+t*30)),int(y0+30+k*38)),int(44-k*1.4),[(50,120,240),(70,176,252),(120,112,120)][min(2,k//7)],-1,cv2.LINE_AA)
        isik(o,x,y0,420,(255,160,70),.6); bin_(o,ROK,x,y0+190,1.12,4*math.sin(q*11)); yil=[1100,1400,1700,1900,2000,2026][min(5,int(u*6.2))]; yazi(o,str(yil),540,470,190); return o
    o=yer('sehir',.25*q); F=[(.35,540,520,520,1,0),(1.25,250,640,330,0,1),(1.55,850,560,360,2,0),(2.15,520,760,300,6,2),(2.45,190,430,300,4,0),(2.75,900,820,280,3,1),(4.3,170,900,250,0,0),(4.6,930,900,260,2,2),(5.1,200,880,240,5,1),(5.5,900,900,250,4,0)]
    A=fisekler(o,F,q); yil_fisek(o,'2027',q-3.55,540,560,t); g=min(1,.25+A.mean()/14); 
    R=cv2.flip(o[KY-560:KY],0); R=cv2.GaussianBlur(cv2.resize(R,(W//4,140)),(0,0),sigmaX=2,sigmaY=9); R=cv2.resize(R,(W,560)); o[KY:KY+560]=cv2.addWeighted(o[KY:KY+560],1,cv2.convertScaleAbs(R,alpha=.42),.8,0)
    canavar(o,'mutlu',560,1640,1.0,q*.62,.35,0,'sehir',.03*math.sin(q*11)); f_(o,'sehir','mg',f%12,215,1610,1.10); f_(o,'sehir','mc',f%12,900,1670,1.02); return yakinla(o,1.12-.12*S(0,1.6,q),540,900)
GEC=.24
def kare(n):
    t=n/FPS; j=min(int(np.searchsorted(T0,t+1e-6,'right')-1),len(C)-1); q=t-T0[j]; ad,D=C[j]
    for b,(l,r_) in ((T0[1],('han','sim')),(T0[3],('yuz','song'))):
        if abs(t-b)<GEC:
            u=S(-GEC,GEC,t-b); A=sahne(l,min(dict(C)[l]-.001,t-T0[[c[0] for c in C].index(l)]),t); B=sahne(r_,max(0,t-b),t); k=int(u*W); o=np.hstack([A,B])[:,k:k+W].copy(); bl=int(150*math.sin(math.pi*u))|1; return son(cv2.blur(o,(bl,1)),t)
    return son(sahne(ad,q,t),t)
if __name__=='__main__': calistir(kare,SURE,globals())
