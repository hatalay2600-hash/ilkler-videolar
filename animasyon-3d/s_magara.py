import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
S.bas(); M.gok(30,110,.03,0)
kay=M.malzeme('kaya',(.18,.13,.08),(.42,.33,.22),.9,.95,1.2,30); kum=M.malzeme('kum',(.30,.22,.13),(.50,.39,.25),1.2,.97,.6,46)
pap=M.malzeme('pap',(.46,.36,.20),(.70,.58,.38),3,.9,.4,24); bez=M.malzeme('bez',(.50,.46,.38),(.70,.66,.56),2,.9,.3,20)
# tunel: silindir benzeri kaya, ici bize bakar
a=np.linspace(-.15,math.pi+.15,120); y=np.linspace(-6,22,300); A,Y=np.meshgrid(a,y); R=2.6+.35*M.fbm(np.stack([A*3,Y,0*A],-1),.5,5,.5,3)+.12*M.fbm(np.stack([A*9,Y*3,0*A],-1),1,3,.5,5)
P=np.stack([R*np.cos(A)*1.3,Y,R*np.sin(A)*1.0-.3],-1); M.izgara('tunel',P,kay)
gx,gy=np.meshgrid(np.linspace(-4,4,300),np.linspace(-6,22,500)); M.izgara('zemin',np.stack([gx,gy,.05*M.fbm(np.stack([gx,gy,0*gx],-1),.8,4,.5,2)],-1),kum)
M.taslar(400,lambda q:(q.uniform(-2.8,2.8),q.uniform(-4,14),0),lambda q:.01+.07*q.random()**4,kay,3)
# serili papirus: acilmis kisim + rulo
U,V=np.meshgrid(np.linspace(0,1,40),np.linspace(0,1,12)); M.izgara('papirus',np.stack([-.4+U*.9,.6+V*.32,.075+.008*np.sin(U*20)*V],-1),pap)
ink=M.malzeme('murekkep',(.03,.02,.015),(.06,.04,.03),3,.9,.1,10)
for j in range(5):
    for k_ in range(9): x0=-.35+k_*.09; yy=.65+j*.055; M.boru([(x0,yy,.085),(x0+.05,yy+.004*(k_%3),.085)],.004,ink)
c=np.linspace(0,2*np.pi,20); M.izgara('rulo',np.array([[(.52,.6+v,.0)+np.array([0,0,0])+(0,0,0) for v in [0]] for _ in [0]])*0+np.array([[(.54+.05*math.cos(t),.6+v*.32,.10+.05*math.sin(t)) for t in c] for v in np.linspace(0,1,8)]),pap)
S.kutu('kasa',(.6,.4,.3),M.malzeme('tahta',(.16,.09,.045),(.36,.22,.11),3,.7,.8,14),(-1.6,2.0,.15),(0,0,.3),.01,3,10)
for i,(x,yy) in enumerate([(-1.3,3.5),(1.2,1.0),(0,7.5)]): M.isik((x,yy,.6+i*.2),(x,yy+1,0),[90,55,40][i],.25,(1,.72,.42))
M.isik((0,-5,2),(0,4,0),80,2,(.75,.85,1))
def insanlar(t):
    K.ekle(dict(a=dict(no=180,giysi='koylu',poz_='diz',f=ph(0,t),renk=(.52,.45,.30)),b=dict(no=181,giysi='koylu',poz_='karistir',f=ph(.4,t),renk=(.38,.40,.36),sakal=True)))
    e=K.koy('a',(.05,.05,0),170); K.koy('b',(-1.15,1.7,0),120)
M.kamera((1.9,2.9,1.35),(-.1,.5,.25),28,odak=(.05,.75,.1),f=3.2)
S.calistir(insanlar,gizle=('uzak',))
