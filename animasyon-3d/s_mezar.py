import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
S.bas(); M.gok(22,100,.13,0); S.gunes(22,-65,5.0,(1,.80,.58))
kum=M.malzeme('kum',(.33,.24,.14),(.55,.42,.27),.9,.97,.55,46); ker=M.malzeme('kerpic',(.30,.21,.13),(.52,.40,.26),1.2,.95,.9,26); kir=M.malzeme('kirec',(.55,.50,.40),(.86,.81,.70),.6,.9,.6,38); kil=M.malzeme('kil',(.22,.09,.045),(.42,.20,.10),6,.7,.3,20)
zf=lambda x,y:.08*M.fbm(np.stack([x,y,0*x],-1),.35,4,.5,2)+.06*np.clip(y,0,60); z1=lambda x,y:float(zf(np.float64(x),np.float64(y)))
gx,gy=np.meshgrid(np.linspace(-40,40,500),np.linspace(-10,80,600)); M.izgara('zemin',np.stack([gx,gy,zf(gx,gy)],-1),kum)
gx,gy=np.meshgrid(np.linspace(-500,500,100),np.linspace(79,900,100)); M.izgara('uzak',np.stack([gx,gy,4.7+0*gx],-1),kum)
r=np.random.default_rng(31)
def mastaba(x,y,b,h,m,ana=False):
    z=z1(x,y); S.kutu('mas',(b,b*.8,h),m,(x,y,z+h/2-.05),(0,0,0),.04,int(x*7)%9,20); S.kutu('ust',(b*.85,b*.68,h*.25),m,(x,y,z+h+h*.1),(0,0,0),.03,3,12)
    if ana: S.kutu('kapi',(.7,.10,1.3),kir,(x,y-b*.4-.03,z+.7),(0,0,0),.01,4,16); S.kutu('nis',(.4,.12,1.0),M.malzeme('koyu',(.08,.05,.03),(.16,.11,.07),2,.9,.3,10),(x,y-b*.4-.06,z+.6),(0,0,0),.005,5,8)
mastaba(0,1.6,2.2,1.5,ker,True)
for i in range(38): x=r.uniform(-24,24); y=r.uniform(4,50); 
for i in range(38):
    x=r.uniform(-24,24); y=r.uniform(4,50)
    if abs(x)<3 and y<8: continue
    mastaba(x,y,r.uniform(1.4,2.6),r.uniform(.9,1.8),ker if i%3 else kir)
YP,HP=420,120
for kn in range(4):
    a=rad(45+90*kn+15); bb=a+rad(90); Rb=170/math.sqrt(2); A=np.array([math.cos(a),math.sin(a)])*Rb; Bk=np.array([math.cos(bb),math.sin(bb)])*Rb; U,V=np.meshgrid(np.linspace(0,1,80),np.linspace(0,1,80)); M.izgara('pir',np.stack([(A[0]*(1-U)+Bk[0]*U)*(1-V)+40,(A[1]*(1-U)+Bk[1]*U)*(1-V)+YP,HP*V+5],-1),M.malzeme('pb',(.58,.53,.45),(.80,.76,.68),1,.8,.3,20))
for i in range(4): S.testi((-.5+i*.32,.5,z1(0,.5)),kil,s=.6)
S.pus(.0016,(1,.92,.82))
def insanlar(t):
    K.ekle(dict(a=dict(no=150,giysi='misir',poz_='diz',f=ph(0,t)),b=dict(no=151,giysi='koylu',poz_='dur',f=ph(.3,t),renk=(.62,.55,.42),sakal=True),c=dict(no=152,giysi='misir',poz_='dur',f=ph(.6,t)),d=dict(no=153,giysi='misir',poz_='sepet')))
    e=K.koy('a',(.45,-.15,z1(.45,-.15)),200); S.testi(tuple(e['R']-[0,0,.20]),kil,s=.7)
    K.koy('b',(-1.4,-1.1,z1(-1.4,-1.1)),160); K.koy('c',(1.7,-1.3,z1(1.7,-1.3)),205,.66); K.koy('d',(-.6,-1.7,z1(-.6,-1.7)),175)
M.kamera((2.4,-8.6,1.7),(-.1,.4,1.2),28,odak=(.2,-.6,.8),f=5)
S.calistir(insanlar)
