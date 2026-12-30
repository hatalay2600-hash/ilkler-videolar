import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
S.bas(); M.gok(24,150,.11,0); S.gunes(26,-50,4.2,(.98,.90,.80))
cam=M.malzeme('camur',(.07,.05,.03),(.18,.13,.08),1.6,.55,.8,34); cim=M.malzeme('cim',(.050,.075,.018),(.16,.175,.055),.8,.95,.8,34); tm=M.malzeme('tas',(.13,.115,.095),(.40,.36,.30),1.2,.93,1.2,22); tah=M.malzeme('tablet',(.22,.15,.08),(.40,.30,.17),6,.7,.4,10); ink=M.malzeme('murekkep',(.02,.015,.01),(.05,.04,.03),3,.9,.1,10); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12); kov=M.malzeme('kova',(.10,.20,.30),(.15,.30,.42),3,.6,.2,10)
def h(x,y):
    q=np.stack([x,y,0*x],-1); d=np.maximum(np.abs(x)/3.2,np.abs(y)/2.4); return -1.1*np.clip((1.12-d)/.12,0,1)+.04*M.fbm(q,1.2,4,.5,2)+.3*M.fbm(q,.05,3,.5,6)*(d>1)
gx,gy=np.meshgrid(np.linspace(-40,40,700),np.linspace(-20,80,700)); Z=h(gx,gy); M.izgara('yer',np.stack([gx,gy,Z],-1),cim)
gx,gy=np.meshgrid(np.linspace(-3.7,3.7,300),np.linspace(-2.9,2.9,240)); M.izgara('cukur',np.stack([gx,gy,h(gx,gy)+.01],-1),cam)
r=np.random.default_rng(13)
for i in range(30): x=r.uniform(-14,14); y=r.uniform(6,30); S.kutu('kalinti',(r.uniform(1.5,5),.7,r.uniform(.4,1.0)),tm,(x,y,.2),(0,0,r.choice([0,1.5708])+r.normal(0,.05)),.06,i,12)
for x in np.linspace(-3,3,5): M.boru([(x,-2.6,.15),(x,2.6,.15)],.006,M.malzeme('ip',(.7,.6,.4),(.9,.8,.6),5,.9,.2,6))
for i,(x,y) in enumerate([(-3.4,-2.6),(3.4,-2.6),(-3.4,2.6),(3.4,2.6)]): M.boru([(x,y,0),(x,y,.4)],.03,ah)
S.kutu('tablet',(.20,.09,.006),tah,(.05,-.35,-1.06),(0,0,.2),.002,3,6)
for j in range(4): M.boru([(-.02,-.38+j*.018,-1.055),(.12,-.37+j*.018,-1.055)],.0025,ink)
for i in range(3): S.kutu('tablet2',(.18,.08,.006),tah,(1.4+i*.3,.5,-1.07),(0,0,r.uniform(0,3)),.002,i,6)
for i,(x,y) in enumerate([(-4.5,-3.6),(4.2,-3.8)]): a=np.linspace(0,6.3,20); M.izgara('kova',np.array([[(x+R*math.cos(t),y+R*math.sin(t),z) for t in a] for R,z in((.001,0),(.16,0),(.2,.32),(.18,.32))]),kov,True)
S.pus(.003,(.9,.93,.98))
def insanlar(t):
    K.ekle(dict(a=dict(no=300,giysi='koylu',poz_='diz',f=ph(0,t),renk=(.50,.44,.30)),b=dict(no=301,giysi='koylu',poz_='karistir',f=ph(.4,t),renk=(.30,.36,.40),sakal=True),c=dict(no=302,giysi='koylu',poz_='dur',f=ph(.2,t),renk=(.45,.40,.30)),d=dict(no=303,giysi='koylu',poz_='isaret',renk=(.36,.30,.24))))
    e=K.koy('a',(.15,-1.05,-1.1),170); a=e['R']; M.boru([a,a+[-.03,.12,-.12]],.008,ah); M.boru([a+[-.03,.12,-.12],a+[-.035,.135,-.15]],.02,M.malzeme('fir',(.5,.42,.3),(.7,.6,.45),5,.9,.2,6))
    K.koy('b',(1.6,.0,-1.1),120); K.koy('c',(-4.4,-3.0,0),40); K.koy('d',(4.6,2.0,0),230)
M.kamera((1.2,1.5,.15),(.0,-.6,-.85),30,odak=(.05,-.35,-1.05),f=3.5)
S.calistir(insanlar)
