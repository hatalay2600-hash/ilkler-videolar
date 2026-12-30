import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','kontrol'); S.bas(); M.gok(22,150,.10,0); S.gunes(24,-55,3.6,(.95,.88,.78))
tas=[M.malzeme('t%d'%i,tuple(np.array((.13,.115,.095))*a),tuple(np.array((.38,.34,.28))*a),2.,.93,.9,22) for i,a in enumerate((1,.82,1.18))]; cim=M.malzeme('cim',(.050,.075,.018),(.16,.175,.055),.8,.95,.8,34); yol=M.malzeme('yol',(.15,.11,.07),(.30,.23,.15),1.6,.95,.7,30); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12); sep=M.malzeme('sepet',(.25,.17,.08),(.48,.36,.18),14,.9,.9,10); bez=M.malzeme('bez',(.40,.34,.24),(.60,.52,.38),3,.9,.4,18)
zf=lambda x,y:(lambda q:.8*M.fbm(q,.03,4,.5,4)+.04*M.fbm(q,.9,3,.5,8))(np.stack([x,y,0*x],-1)); z1=lambda x,y:float(zf(np.float64(x),np.float64(y)))
gx,gy=np.meshgrid(np.linspace(-60,60,600),np.linspace(-30,120,700)); M.izgara('yer',np.stack([gx,gy,zf(gx,gy)],-1),cim)
gx,gy=np.meshgrid(np.linspace(-1.8,1.8,30),np.linspace(-30,30,400)); M.izgara('yol',np.stack([gx,gy,zf(gx,gy)+.04],-1),yol)
r=np.random.default_rng(8); KB=[]
for i in range(9): o=S.kutu('kb',(1,1,1),tas[i%3],(0,0,-50),(0,0,0),.05,i+2,12); KB.append(o.data); o.hide_render=True
def blok(p,b,a=0): o=bpy.data.objects.new('b',KB[r.integers(9)]); o.location=p; o.scale=b; o.rotation_euler=(r.normal(0,.01),r.normal(0,.01),a+r.normal(0,.01)); M.sc.collection.objects.link(o)
# duvar x boyunca y=6'da; ortada kapi (genislik 3.2) ve kemer; ustte kule
WD=2.6; GN=3.2; Y0=6
for k in range(16):
    x=-40+r.uniform(0,.4)
    while x<40:
        l=r.uniform(.45,.8); c=x+l/2
        if not (abs(c)<GN/2 and k<10): 
            for sg in(1,-1): blok((c,Y0+sg*WD/2,z1(c,Y0)+.15+k*.3),(l,.48,.29))
        x+=l+.012
for k in range(8): # kule
    x=-3.2
    while x<3.2: l=r.uniform(.45,.8); c=x+l/2; [blok((c,Y0+sg*(WD/2+.6),z1(0,Y0)+4.95+k*.3),(l,.48,.29)) for sg in(1,-1)]; x+=l+.012
a=np.linspace(0,math.pi,24); [blok((math.cos(t)*(GN/2+.25),Y0+sg*WD/2,z1(0,Y0)+2.6+math.sin(t)*(GN/2+.2)),(.5,.5,.32),-t+math.pi/2) for t in a for sg in(1,-1)]
S.kutu('kapi_sol',(.12,1.6,2.6),ah,(-GN/2+.1,Y0+.8,1.35),(0,0,rad(70)),.01,3,10)
for i in range(8): S.kutu('cuval',(.6,.4,.4),bez,(r.uniform(3,6),r.uniform(1,4),.25),(0,0,r.uniform(0,3)),.05,i,8)
if KAM=='araba':
    c=np.array([0.2,-1.4]); S.kutu('kasa',(1.6,2.6,.7),ah,(c[0],c[1],.95),(0,0,0),.02,4,14)
    for sg in(1,-1):
        for dy in(-.6,.6): u=np.linspace(0,2*np.pi,26); M.boru([(c[0]+sg*.9,c[1]+dy+.45*math.cos(t),.5+.45*math.sin(t)) for t in u],.04,ah)
    for i in range(10): S.testi((c[0]-.5+(i%3)*.5,c[1]-.9+(i//3)*.55,1.3),M.malzeme('amfora',(.30,.12,.06),(.52,.28,.14),6,.7,.3,20),s=.9)
    M.boru([(c[0],c[1]-1.3,.8),(c[0],c[1]-3.0,.7)],.05,ah)
S.pus(.004,(.88,.92,.98))
def insanlar(t):
    U=dict(giysi='roma',esya=['migfer']); L=dict(ar=dict(no=250,poz_='karistir',f=ph(0,t),**U),n=dict(no=251,poz_='mizrak',f=ph(0,t),giysi='roma',esya=['migfer','mizrak']),say=dict(no=252,poz_='isaret',**U),yu=dict(no=253,poz_='yuru',f=ph(0,t),giysi='koylu',renk=(.42,.30,.18),sakal=True),sp=dict(no=254,giysi='koylu',poz_='sepet',renk=(.30,.32,.22)))
    for i in range(6): L[f'q{i}']=dict(no=256+i,giysi='koylu',poz_='dur',f=ph(i/6,t),renk=[(.42,.30,.18),(.30,.32,.22),(.50,.40,.26),(.25,.20,.16),(.45,.36,.30),(.36,.26,.20)][i],sakal=bool(i%2))
    K.ekle(L)
    if KAM=='kontrol':
        K.koy('ar',(-.5,1.8,z1(-.5,1.8)),-20); S.kutu('sepet',(.55,.45,.35),sep,(-.35,1.25,.30),(0,0,.2),.03,2,10); K.koy('sp',(.35,.8,z1(.35,.8)),20)
        for i in range(7): x=.1*math.sin(i*1.9); y=-.4-i*.95; K.koy(f'q{i%6}',(x,y,z1(x,y)),180+6*math.sin(i*2.3))
        u=(t%1); K.koy('yu',(.2,Y0+.6+1.0*u,z1(0,Y0)),180); K.koy('n',(-2.1,Y0-1.8,z1(-2.1,Y0-1.8)),-15); K.koy('n',(2.1,Y0-1.8,z1(2.1,Y0-1.8)),15)
    else:
        K.koy('say',(1.6,-1.0,z1(1.6,-1.0)),110); K.koy('n',(-1.5,-.8,z1(-1.5,-.8)),-70); K.koy('q0',(-.3,-3.4,z1(-.3,-3.4)),180); K.koy('q3',(1.0,-4.2,z1(1.0,-4.2)),200)
    for i in range(4): K.koy('n',(-6+i*4,Y0,z1(0,Y0)+16*.3+.15),180)
if KAM=='kontrol': M.kamera((3.8,-7.8,2.6),(-.3,1.8,1.4),28)
else: M.kamera((-2.6,-8.4,2.3),(.6,-.8,1.1),26)
S.calistir(insanlar)
