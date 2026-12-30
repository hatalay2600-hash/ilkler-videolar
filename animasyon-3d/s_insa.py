import os,math,numpy as np,bpy,mekan as M,sahne_kit as S
from sahne_kit import K,rad,ph
KAM=os.environ.get('KAM','yakin'); S.bas(); M.gok(26,150,.13,0); S.gunes(26,-70,6.0,(1,.86,.68))
tas=[M.malzeme('t%d'%i,tuple(np.array((.13,.115,.095))*a),tuple(np.array((.38,.34,.28))*a),2.,.93,.9,22) for i,a in enumerate((1,.82,1.18))]; cim=M.malzeme('cim',(.050,.075,.018),(.16,.175,.055),.8,.95,.8,34); top=M.malzeme('toprak',(.12,.09,.06),(.26,.20,.13),1.4,.95,.7,30); har=M.malzeme('harc',(.32,.30,.26),(.52,.50,.45),3,.9,.3,20); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12)
su=bpy.data.materials.new('su'); su.use_nodes=True; b=su.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.05,.08,.10,1); b.inputs['Roughness'].default_value=.07
# duvar hatti: x boyunca, tepeler uzerinden dogudaki denize
WY=lambda x:3*np.sin(x*.011)+6*np.sin(x*.0037+1)
tz=lambda x,y:(lambda q,a:(9+15*a)*M.fbm(q,.004,4,.5,4)+(2+a)*M.fbm(q,.03,4,.5,8)+.05*M.fbm(q,.9,3,.5,2))(np.stack([x,y,0*x],-1),np.clip((np.abs(x)-30)/120,0,1))-14*np.clip((x-520)/60,0,1)
t1=lambda x,y:float(tz(np.float64(x),np.float64(y)))
gx,gy=np.meshgrid(np.concatenate([np.linspace(-80,-12,80),np.linspace(-12,24,500),np.linspace(24,1100,600)]),np.concatenate([np.linspace(-500,-12,90),np.linspace(-12,18,400),np.linspace(18,700,160)])); M.izgara('yer',np.stack([gx,gy,tz(gx,gy)],-1),cim)
gx,gy=np.meshgrid(np.linspace(540,2400,20),np.linspace(-1200,1200,20)); M.izgara('deniz',np.stack([gx,gy,-8+0*gx],-1),su)
KB=[]
for i in range(9): o=S.kutu('kb',(1,1,1),tas[i%3],(0,0,-50),(0,0,0),.05,i+2,12); KB.append(o.data); o.hide_render=True
r=np.random.default_rng(6)
def blok(p,bb,a): o=bpy.data.objects.new('b',KB[r.integers(9)]); o.location=p; o.scale=bb; o.rotation_euler=(r.normal(0,.012),r.normal(0,.012),a+r.normal(0,.012)); M.sc.collection.objects.link(o)
WD=2.6; HT=4.2
def hat(x0,x1,ust,adim=.6):
    x=x0
    while x<x1:
        l=r.uniform(.45,.8)*adim/.6; c=x+l/2; y=float(WY(c)); a=math.atan(.011*3*math.cos(c*.011)); z=t1(c,y)
        kat=int(ust(c)/.3)
        for k in range(kat):
            for sg in(1,-1): blok((c-math.sin(a)*sg*WD/2,y+math.cos(a)*sg*WD/2,z+.15+k*.3),(l,.48,.29),a)
        x+=l+.012
# insaat ucu: x<0 bitmis (tam yukseklik), 0..10 arasi kademeli yarim, sonrasi temel
hat(-60,10,lambda c:HT if c<0 else max(.6,HT*(1-c/10)))
hat(10,26,lambda c:.6)
if KAM=='genis':
    hat(26,520,lambda c:HT,1.9)   # uzak kisimlar iri bloklarla
for i in range(30): x=r.uniform(-4,18); y=float(WY(x))+r.choice([-1,1])*r.uniform(2.4,5); S.kutu('yigin',tuple(r.uniform([.4,.4,.25],[.7,.6,.35])),tas[i%3],(x,y,t1(x,y)+.15),(0,0,r.uniform(0,3)),.04,i,10)
for i,(x,dy) in enumerate([(3,-3.4),(9,3.6)]): y=float(WY(x))+dy; S.kutu('tekne',(1.6,.9,.35),ah,(x,y,t1(x,y)+.17),(0,0,.1),.01,i,10); S.kutu('harc',(1.45,.78,.05),har,(x,y,t1(x,y)+.32),(0,0,.1),.005,i+3,10)
for i in range(6): x=-1+i*2.2; y=float(WY(x))-WD/2-.9; [M.boru([(x+d,y,t1(x,y)),(x+d,y,t1(x,y)+3.6)],.05,ah) for d in(0,1.8)]; S.kutu('iskele',(2.2,.8,.06),ah,(x+.9,y+.3,t1(x,y)+2.0),(0,0,0),.005,i+5,8)
S.pus(.0011,(.9,.94,1))
def ust(x,w): y=float(WY(x)); return (x,y+w,t1(x,y)+HT+.15)
def insanlar(t):
    U=dict(giysi='roma',esya=['migfer'])
    L={}
    for i in range(5): L[f's{i}']=dict(no=200+i,poz_='sepet',**U); L[f'k{i}']=dict(no=210+i,poz_='karistir',f=ph(i/5,t),**U); L[f'y{i}']=dict(no=220+i,poz_='yuru',f=ph(i/5,t),**U); L[f'd{i}']=dict(no=230+i,poz_='dok',**U)
    L['c']=dict(no=240,poz_='isaret',**U); L['n']=dict(no=241,poz_='mizrak',f=ph(0,t),giysi='roma',esya=['migfer','mizrak']); K.ekle(L)
    for i in range(8): x=1+i*1.25; y=float(WY(x)); h_=max(.6,HT*(1-x/10)) if x<10 else .6; K.koy(f'k{i%5}',(x,y-.3+.6*(i%2),t1(x,y)+.15+round(h_/.3)*.3),90*(1 if i%2 else -1)+r.uniform(-20,20))
    for i in range(10):  # tas tasiyanlar: yigindan duvara (dongulu yuruyus)
        u=(i/10+t)%1; x=-3+i*2.0; y0=float(WY(x))-4.2; y=y0+2.0*u; K.koy(f's{i%5}' if i%2 else f'y{i%5}',(x,y,t1(x,y)),180 if True else 0)
    for i,(x,dy) in enumerate([(3,-3.4),(9,3.6)]): y=float(WY(x))+dy; K.koy(f'k{(i+2)%5}',(x-1.0,y,t1(x-1.0,y)),90); K.koy(f'k{(i+3)%5}',(x+1.0,y,t1(x+1.0,y)),-90)
    for i in range(4): p=ust(-3-i*2.6,.3); K.koy(f'd{i%5}' if i%2 else 'n',p,90+r.uniform(-15,15))
    p=ust(-1.5,-.2); K.koy('c',p,-60)
    if KAM=='genis':
        for i in range(60): x=30+i*8+r.uniform(-2,2); p=ust(x,r.uniform(-.4,.4)); K.koy('n' if i%3 else f'y{i%5}',p,90 if i%2 else -90)
if KAM=='yakin': M.kamera((1.0,-5.5,11.5),(4.5,4.6,.8),24)
else: M.kamera((-45,-38,46),(230,8,0),26)
S.calistir(insanlar,gizle=('uzak','deniz'),taban=None)
