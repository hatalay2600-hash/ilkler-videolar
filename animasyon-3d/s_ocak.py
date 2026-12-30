import math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
S.bas(); M.gok(30,110,.12,0); S.gunes(32,-72,6.0,(1,.86,.66))
kir=M.malzeme('kirec',(.47,.40,.30),(.88,.82,.70),.35,.93,1.0,38); kum=M.malzeme('kum',(.33,.24,.14),(.55,.42,.27),.9,.97,.55,46); toz=M.malzeme('toz',(.62,.58,.50),(.84,.80,.72),1.2,.95,.4,30); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12); ip=M.malzeme('ip',(.26,.18,.09),(.50,.38,.21),18,.85,.6,6)
def h(x,y):
    q=np.stack([x,y,0*x],-1); k=(y-3.0)/3.2; fr=k-np.floor(k); yz=np.clip((fr-.86)/.14,0,1); lv=np.clip(np.floor(k)+yz,0,6); return 2.1*lv+.04*M.fbm(q,.9,4,.5,2)+.05*np.sin(x*7.5+np.floor(k)*2)*(yz>0)*(yz<1)+.35*M.fbm(q,.08,3,.5,7)*(k>0)+.25*np.clip(y-23,0,9)+.5*np.clip(np.abs(x)-14,0,9)*np.clip(y,0,1)
h1=lambda x,y:float(h(np.float64(x),np.float64(y)))
gx,gy=np.meshgrid(np.linspace(-24,24,700),np.linspace(2.6,34,1500)); Z=h(gx,gy); P=np.stack([gx,gy,Z],-1); M.izgara('ocak',P,kir)
gx,gy=np.meshgrid(np.linspace(-24,24,200),np.linspace(-10,3.2,200)); M.izgara('kum',np.stack([gx,gy,.03+.06*M.fbm(np.stack([gx,gy,0*gx],-1),.4,4,.5,1)],-1),kum)
r=np.random.default_rng(3)
for i in range(40): # kesilmis bloklar, yarim kalan oyuklar
    lv=int(r.integers(0,6)); y=3.0+3.2*lv+r.uniform(-.6,1.6); x=r.uniform(-15,15); z=h1(x,y); kutu=S.kutu('b',tuple(r.uniform([.9,.9,.6],[1.6,1.9,1.1])),kir if i%3 else toz,(x,y,z+.35),(0,0,r.normal(0,.08)),.03,i,14)
for lv in range(6):
    for j in range(5): x=-12+j*6+r.uniform(-1,1); y=3.0+3.2*(lv+1)-.15; z=2.1*lv; S.kutu('kanal',(1.5,.12,1.6),kir,(x,y,z+.9),(0,0,0),.01,lv*7+j,10)
M.taslar(600,lambda q:(lambda x,y:(x,y,h1(x,y)))(q.uniform(-16,16),q.uniform(-6,20)),lambda q:.01+.06*q.random()**5,toz,3)
for i in range(3): S.kutu('kz',(1.6,3.2,.22),ah,(-6+i*6.5,1.2+i*.5,.15),(0,0,rad(8-i*6)),.02,i+30,12); S.kutu('yb',(1.4,2.2,1.1),kir,(-6+i*6.5,1.2+i*.5,.82),(0,0,rad(8-i*6)),.03,i+50,30)
for i in range(3):
    c=np.array([-6+i*6.5,1.2+i*.5]); a=rad(8-i*6); bk=np.array([math.sin(a),-math.cos(a)]); sd=np.array([math.cos(a),math.sin(a)])
    for sg in(1,-1): M.boru([np.r_[c+bk*1.1+sd*sg*.6,.5],np.r_[c+bk*2.4+sd*sg*.55,.95],np.r_[c+bk*6.6+sd*sg*.55,.95]],.022,ip)
S.pus(.0016,(1,.96,.9))
IS=[(x,lv) for lv in range(5) for x in np.linspace(-13,13,7)]; SP=r.uniform(-1,1,(80,3))
def insanlar(t):
    L={}
    for i in range(6): L[f'v{i}']=dict(no=20+i,giysi='misir',poz_='vur',f=ph(i/6,t,.75)); L[f'k{i}']=dict(no=30+i,giysi='misir',poz_='karistir',f=ph(i/6,t))
    for i in range(4): L[f'c{i}{1}']=dict(no=40+i,giysi='misir',poz_='cek',f=ph(i/4,t),sol=1); L[f'c{i}-1']=dict(no=44+i,giysi='misir',poz_='cek',f=ph(i/4+.5,t),sol=-1)
    L['u']=dict(no=7,giysi='misir',poz_='buyur',f=ph(0,t,2.)); L['s']=dict(no=9,giysi='misir',poz_='sepet'); K.ekle(L)
    for q,(x,lv) in enumerate(IS):
        y=3.0+3.2*(lv+1)-.75; z=2.1*lv+.02; x+=SP[q,0]*1.3
        K.koy(f'v{q%6}' if q%3 else f'k{q%6}',(x,y,z),180+SP[q,1]*25,1+.05*SP[q,2])
    for i in range(3):
        c=np.array([-6+i*6.5,1.2+i*.5]); a=rad(8-i*6); f=np.array([-math.sin(a),-math.cos(a)])*-1
        for j in range(4):
            for yn,sg in((1,1),(-1,-1)): p=c+np.array([math.cos(a),math.sin(a)])*sg*.75+np.array([math.sin(a),-math.cos(a)])*(2.4+j*1.0); K.koy(f'c{(j+i)%4}{yn}',(p[0],p[1],.05),8-i*6)
    K.koy('u',(2.6,-1.5,.05),200); K.koy('s',(-10.5,0,.05),160)
    for q,(x,lv) in enumerate(IS[::2]): y=3.0+3.2*(lv+1)-1.25; K.koy(f'k{(q+2)%6}',(x+1.1,y,2.1*lv+.02),170+SP[q+40,1]*30)
M.kamera((4.0,-13.5,6.5),(0,12,5.2),25)
S.calistir(insanlar)
