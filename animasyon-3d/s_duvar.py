"""Kalabalik is sahneleri. python3 ornek_kalabalik.py tas|duvar cikti olcek isin [tam|arka|on] [bas,son,adim]"""
import sys,os,math,numpy as np,bpy,mekan as M
sys.argv.insert(1,"duvar"); KAM=os.environ.get("KAM","sis")
tur,cik,olc,isin=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); KAT=sys.argv[5] if len(sys.argv)>5 else 'tam'; HZ=15   # KAT: tam | arka (insansiz) | on (yalniz insanlar+golge, kareler sys.argv[6]='bas,son,adim')
M.basla(1080,1920,isin,olc); r=np.random.default_rng(4)
from kalabalik import Kadro; K=Kadro(); rad=math.radians
def gunes(e,y,g,c): o=bpy.data.objects.new('g',bpy.data.lights.new('g','SUN')); o.data.energy=g; o.data.color=c; o.data.angle=.010; o.rotation_euler=(rad(90-e),0,rad(y)); M.sc.collection.objects.link(o)
def kutu(ad,b,m,yer,don=(0,0,0),puruz=.02,t=1,n=26):
    "kosesi asinmis gercek tas blok"
    P=[];F=[]
    for ax in range(3):
        for sg in(1,-1):
            u,v=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); q=np.zeros((n,n,3)); q[...,ax]=sg; q[...,(ax+1)%3]=u*sg; q[...,(ax+2)%3]=v; b0=sum(len(p) for p in P); P.append(q.reshape(-1,3)); F+=[(b0+i*n+j,b0+i*n+j+1,b0+(i+1)*n+j+1,b0+(i+1)*n+j) for i in range(n-1) for j in range(n-1)]
    P=np.concatenate(P); B_=np.array(b)/2; X=P*B_; k=min(b)*.045; ic=np.clip(X,-(B_-k),B_-k); d=X-ic; l=np.linalg.norm(d,axis=1,keepdims=True); X=ic+np.where(l>1e-6,d/np.maximum(l,1e-6)*np.minimum(l,k),0); X=X+P/np.linalg.norm(P,axis=1,keepdims=True)*(puruz*M.fbm(X,1.6/max(.3,min(b)),5,.55,t))[:,None]; o=M.ag(ad,X,F,m); o.location=yer; o.rotation_euler=don; return o
if tur=='tas':
    M.gok(34,120,.115,0); gunes(36,-58,5.2,(1.,.87,.68))
    kum=M.malzeme('kum',(.33,.235,.135),(.55,.42,.27),.9,.97,.55,46); islak=M.malzeme('islak',(.15,.095,.05),(.24,.16,.09),1.4,.42,.4,40); beyaz=M.malzeme('beyaz',(.58,.53,.45),(.78,.74,.66),1.1,.82,.35,30); kir=M.malzeme('kir',(.46,.38,.27),(.66,.57,.44),1.,.9,.8,26); ah=M.malzeme('ah',(.13,.075,.04),(.34,.22,.13),5,.75,.7,12); ip=M.malzeme('ip',(.26,.18,.09),(.50,.38,.21),18,.85,.6,6)
    zf=lambda x,y:(lambda q:.10*M.fbm(q,.13,5,.5,4)+.022*M.fbm(q,1.3,4,.5,8)+.007*M.fbm(q,5.5,3,.5,2))(np.stack([x,y,0*x],-1)); z1=lambda x,y:float(zf(np.float64(x),np.float64(y)))
    gx,gy=np.meshgrid(np.linspace(-15,15,760),np.linspace(-6,40,1100)); M.izgara('kum',np.stack([gx,gy,zf(gx,gy)],-1),kum); gx,gy=np.meshgrid(np.linspace(-240,240,200),np.linspace(39.5,520,200)); M.izgara('kum2',np.stack([gx,gy,-.02+0*gx+1.2*np.maximum(0,M.fbm(np.stack([gx,gy,0*gx],-1),.012,4,.5,6))],-1),kum)
    # duz beyaz kaplamali sivri piramit (kaplama yarida: ustu bitmis)
    YP,HP=470,146*.80; u=np.linspace(0,1,260); 
    for kn in range(4):
        a=rad(45+90*kn+24); b=a+rad(90); Rb=230*.80/math.sqrt(2); A=np.array([math.cos(a),math.sin(a)])*Rb; Bk=np.array([math.cos(b),math.sin(b)])*Rb; U,V=np.meshgrid(u,np.linspace(0,1,320)); P=np.stack([(A[0]*(1-U)+Bk[0]*U)*(1-V),(A[1]*(1-U)+Bk[1]*U)*(1-V)+YP,HP*V],-1)+np.array([-34,0,0]); nr=np.array([math.cos((a+b)/2),math.sin((a+b)/2),.6]); ka=.12*(np.mod(V*105,1)<.12)+.10*M.fbm(P,.12,4,.5,3); alt=(V<.10+.03*np.sin(U*9)); ka=ka+alt*(1.3*np.mod(V*52,1)+.12*M.fbm(P,.5,3,.5,5)); P=P-nr*ka[...,None]; M.izgara('pir',P,beyaz)
    H=22.; f=np.array([math.sin(rad(H)),-math.cos(rad(H))]); sol=np.array([math.cos(rad(H)),math.sin(rad(H))]); S0=np.array([-2.3,9.6]); at=lambda i,y:S0+f*i+sol*y
    # islak iz
    sx,sy=np.meshgrid(np.linspace(1.6,5.6,120),np.linspace(-1.0,1.0,60)); XY=S0+f*sx[...,None]+sol*sy[...,None]; M.izgara('iz',np.concatenate([XY,(zf(XY[...,0],XY[...,1])+.035-.09*np.clip(np.abs(sy)-.75+.2*M.fbm(np.stack([sx,sy,0*sx],-1),1.4,3,.5,2),0,1)-.05*np.clip(sx-5.1,0,1)-.05*np.clip(1.8-sx,0,1))[...,None]],-1),islak)
    z0=z1(*S0); D=(0,0,rad(H)); VZ=.62; TC=1.5
    def yuk(): # tas, kizak, ipler: bir kere kurulur, sonra kayar
        O=set(bpy.data.objects); [kutu('kz',(.24,4.0,.26),ah,(*(S0+sol*g),z0+.16),D,.02,i+3) for i,g in enumerate((.72,-.72))]; [kutu('kr',(1.95,.20,.16),ah,(*at(g,0),z0+.36),D,.015,i+7) for i,g in enumerate((-1.5,-.5,.5,1.62))]
        kutu('blok',(1.75,2.7,1.45),beyaz,(*at(-.05,0),z0+.44+.725),D,.035,3,60)
        for g in(-.9,.85): M.boru([np.r_[at(g,s_*.90),z0+.40+h] for s_,h in((1,0),(1,.75),(1,1.52),(0,1.54),(-1,1.52),(-1,.75),(-1,0))],.026,ip)
        for ry in(.78,-.78): uc=np.array([np.r_[at(1.9,ry*.9),z0+.34]]+[np.r_[at(4.3+i*1.02,ry),z1(*at(4.3+i*1.02,ry))+.885] for i in range(6)]+[np.r_[at(10.2,ry),z1(*at(10.2,ry))+.62]]); tt=np.linspace(0,len(uc)-1,90); M.boru(np.stack([np.interp(tt,range(len(uc)),uc[:,j]) for j in range(3)],1),.024,ip)
        t=np.linspace(0,1,16); pr=[(.001,-.16)]+[(.05+.115*math.sin(math.pi*min(1,x*.95))**.8,-.16+.34*x) for x in t]+[(.07,.20),(.055,.17)]; a=np.linspace(0,2*np.pi,40,endpoint=False); e=np.r_[at(2.10,.0),z0+1.42]; o=M.izgara('testi',np.array([[(R_*math.cos(b),R_*math.sin(b),z) for b in a] for R_,z in pr]),M.malzeme('kil',(.22,.09,.045),(.42,.20,.10),6,.7,.3,20),True); o.location=e; o.rotation_euler=(rad(100),0,rad(H)+rad(0))
        m=bpy.data.materials.new('su'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.75,.88,.95,1); b.inputs['Roughness'].default_value=.05; b.inputs['Transmission Weight'].default_value=.85; [M.boru([np.r_[e[:2]+f*(.16+.42*x+j*.015),e[2]-.02-1.3*x*x+.02*math.sin(x*14+j)] for x in np.linspace(0,1,14)],.012+.006*(j==0),m) for j in(-1,0,1)]
        return [o for o in set(bpy.data.objects)-O]
    rr=np.random.default_rng(9); SAP=rr.uniform(-1,1,(400,3)); YRY=[(rr.uniform(-24,24),rr.uniform(20,90),rr.uniform(0,360),int(rr.integers(3)),rr.random()) for _ in range(34)]; EK=((7.5,27,-62),(-13,38,70),(9,56,-75)); YK=None
    def insanlar(t):
        global YK; ph=lambda p:round((p+t/TC)%1*24)%24/24; L={}
        for i,(n,p) in enumerate(((1,.0),(2,.28),(3,.52),(4,.77),(5,.14))):
            for y_ in(1,-1): L[f'c{i}{y_}']=dict(no=n,giysi='misir',poz_='cek',f=ph(p),sol=y_)
        L.update(it1=dict(no=2,giysi='misir',poz_='it',f=ph(.2)),it2=dict(no=5,giysi='misir',poz_='it',f=ph(.7)),dok=dict(no=6,giysi='misir',poz_='dok'),usta=dict(no=7,giysi='misir',poz_='buyur',f=round((t*.8%1)*8)/8)); [L.update({f'yu{i}':dict(no=[3,6,4][i],giysi='misir',poz_='yuru',f=ph(.33*i))}) for i in range(3)]; K.ekle(L)
        if YK is None: YK=yuk(); [setattr(o,'yer0',0) if 0 else None for o in YK]; insanlar.b0=[tuple(o.location) for o in YK]
        g=f*VZ*t; dz=z1(*(S0+g))-z0
        for o,b in zip(YK,insanlar.b0): o.location=(b[0]+g[0],b[1]+g[1],b[2]+dz)
        q=0
        for ry in(.78,-.78):
            for i in range(6):
                for yan in(1,-1):
                    p=at(4.3+i*1.02+SAP[q,0]*.07+(.45 if yan<0 else 0),ry-yan*.27)+g; K.koy(f'c{(q*2+i)%5}{yan}',(p[0],p[1],z1(*p)),H+SAP[q,1]*3,1+.045*SAP[q,2]); q+=1
        p=at(1.62,0)+g; K.koy('dok',(p[0],p[1],z0+dz+.44),H); p=at(-.35,0)+g; K.koy('usta',(p[0],p[1],z0+dz+.44+1.46),H-6)
        for k_,y_ in(('it1',.5),('it2',-.5)): p=at(-2.05,y_)+g; K.koy(k_,(p[0],p[1],z1(*p)),H)
        for G,(gx_,gy_,h) in enumerate(EK):
            ff=np.array([math.sin(rad(h)),-math.cos(rad(h))]); ss=np.array([math.cos(rad(h)),math.sin(rad(h))]); c=np.array([gx_,gy_])+ff*VZ*t; zz=0 if gy_>39 else z1(gx_,gy_); o=insanlar.arka[G]
            for a_,b_ in o: a_.location=(b_[0]+ff[0]*VZ*t,b_[1]+ff[1]*VZ*t,b_[2])
            for i in range(8):
                for y_,yn in((.35,-1),(-.35,1)): p=c+ff*(3+i*.95)+ss*y_; K.koy(f'c{(i*3+G+(yn>0))%5}{yn}',(p[0],p[1],0 if p[1]>39 else z1(*p)),h)
            K.koy('usta',(c[0],c[1],zz+1.66),h)
        for x,y,h,i,p in YRY: x+=math.sin(rad(h))*1.0*t; y-=math.cos(rad(h))*1.0*t; K.koy(f'yu{i}',(x,y,0 if y>39 or abs(x)>=15 else z1(x,y)),h)
    def arka_ekip():
        for G,(gx_,gy_,h) in enumerate(EK): ff=np.array([math.sin(rad(h)),-math.cos(rad(h))]); c=np.array([gx_,gy_]); zz=0 if gy_>39 else z1(gx_,gy_); o=[kutu('b2',(1.7,2.6,1.4),beyaz,(*c,zz+.95),(0,0,rad(h)),.04,G+20,30),kutu('k2',(1.7,3.4,.25),ah,(*c,zz+.13),(0,0,rad(h)),.02,3,10),M.boru([np.r_[c+ff*1.4,zz+.3],np.r_[c+ff*3,zz+.88],np.r_[c+ff*10,zz+.88]],.03,ip)]; insanlar.arka.append([(q,tuple(q.location)) for q in o])
    insanlar.arka=[]
    for i in range(46): x,y=r.choice([-1,1])*r.uniform(4.5,30),r.uniform(12,110); kutu('b3',tuple(r.uniform(.8,1.9,3)),kir if i%3 else beyaz,(x,y,.35),(r.normal(0,.05),0,r.uniform(0,3)),.05,i,14)
    M.taslar(420,lambda q:(lambda x,y:(x,y,z1(x,y)))(q.uniform(-7,7),q.uniform(-4.5,18)),lambda q:.012+.07*q.random()**5,kir,3)
    M.kamera((2.1,-8.6,4.4),(.25,6.2,1.75),29)
else:
    M.gok(14 if KAM=='sis' else 25,150,.14 if KAM=='sis' else .08,0); gunes(22 if KAM=='sis' else 40,-66,4.5 if KAM=='sis' else 1.8,(1.,.78,.58) if KAM=='sis' else (.8,.85,.95)); r=np.random.default_rng(6)
    tas=[M.malzeme('t%d'%i,tuple(np.array((.13,.115,.095))*a),tuple(np.array((.38,.34,.28))*a),2.,.93,.9,22) for i,a in enumerate((1,.82,1.18))]; cim=M.malzeme('cim',(.050,.075,.018),(.16,.175,.055),.8,.95,.8,34); yol=M.malzeme('yol',(.17,.125,.08),(.33,.255,.17),1.6,.95,.7,30)
    WX=lambda y:1.6+3.4*np.sin(y*.052-.3)+9*np.clip((y-30)/90,0,1)**1.5; tz=lambda x,y:(lambda q:1.5*M.fbm(q,.030,5,.5,4)+.05*M.fbm(q,.9,4,.5,8)+3.2*np.sin(y*.045+.4)*np.clip((y-14)/30,0,1)+.010*M.fbm(q,6,3,.5,3))(np.stack([x,y,0*x],-1)-0); t1=lambda x,y:float(tz(np.float64(x),np.float64(y)))
    gx,gy=np.meshgrid(np.linspace(-34,40,800),np.concatenate([np.linspace(-12,45,800),np.linspace(45.3,260,320)])); gx=gx*(1+np.clip((gy-30)/50,0,4)); M.izgara('yer',np.stack([gx,gy,tz(gx,gy)],-1),cim)
    KAPI=17.5; GN=3.0; WD=2.6; HT=4.4; ys=[ -9.]; 
    while ys[-1]<150: ys.append(ys[-1]+.02)
    ys=np.array(ys); cx=WX(ys); sl=np.r_[0,np.cumsum(np.hypot(np.diff(ys),np.diff(cx)))]; bz=np.array([t1(a,b) for a,b in zip(cx[::50],ys[::50])]); bz=np.interp(ys,ys[::50],bz); bz=np.convolve(np.pad(bz,300,mode='edge'),np.ones(601)/601,'valid'); at=lambda s_:(np.interp(s_,sl,cx),np.interp(s_,sl,ys),np.interp(s_,sl,bz)); yon=lambda s_:math.atan2(*(lambda a,b:(b[1]-a[1],b[0]-a[0]))(at(s_-.2),at(s_+.2))); SK=float(np.interp(KAPI,ys,sl))
    # tas bloklar: 9 kalip, binlerce kopya
    KB=[]
    for i in range(9): o=kutu('kb',(1,1,1),tas[i%3],(0,0,-50),(0,0,0),.05,i+2,14); KB.append(o.data); o.hide_render=True
    def blok(p,b,a,m=None): o=bpy.data.objects.new('b',KB[r.integers(9)]); o.location=p; o.scale=b; o.rotation_euler=(r.normal(0,.012),r.normal(0,.012),a+r.normal(0,.012)); M.sc.collection.objects.link(o)
    for kat in range(18):
        s_=r.uniform(0,.4)
        while s_<sl[-1]-1:
            uz=float(np.clip((s_-45)/40,0,1)); l=r.uniform(.42,.85)*(1+2.2*uz); c=s_+l/2; x,y,z=at(c); a=yon(c); s_+=l+.012; h=.30; zz=z+.12+kat*h; 
            if kat>=15 and False: continue
            for sg in(1,-1):
                if kat>=15 and sg<0: continue   # siper yalniz kuzey (sag) yuzde
                if kat>=17 and int(c/1.05)%2: continue # mazgal
                if abs(c-SK)<GN/2+(.0 if kat<9 else -9) and kat<9+0: continue
                if kat>=9 and kat<11 and abs(c-SK)<GN/2+.3 and kat==9 and int(c*9)%7: pass
                nx,ny=math.sin(a),-math.cos(a); blok((x+nx*sg*(WD/2),y+ny*sg*(WD/2),zz),(l,r.uniform(.42,.52),h*1.0),a)
    # yurume yolu ve ic dolgu
    ss=np.arange(0,sl[-1]-1,.12); W_=np.linspace(-WD/2+.1,WD/2-.1,26); P=np.array([[(lambda x,y,z,a:(x+math.sin(a)*w,y-math.cos(a)*w,z+HT+.10))(*at(q),yon(q)) for w in W_] for q in ss]); P[...,2]+=.03*M.fbm(P,1.2,4,.5,3); M.izgara('ust',P,yol)
    x,y,z=at(SK); a=yon(SK); kutu('lento',(GN+1.2,WD+.35,.42),tas[0],(x,y,z+.12+9*.30+.02),(0,0,a),.05,5,40); 
    for sg in(1,-1): kx,ky=x+math.cos(a)*sg*(GN/2+.25),y+math.sin(a)*sg*(GN/2+.25); kutu('sove',(.5,WD+.2,2.7),tas[1],(kx,ky,z+1.35),(0,0,a),.05,7+sg,40)
    def ust(s_,w): x,y,z=at(s_); a=yon(s_); return (x+math.sin(a)*w,y-math.cos(a)*w,z+HT+.12),math.degrees(a)
    x,y,z=at(SK); a=yon(SK); bx=lambda i,w,x=x,y=y,a=a:(lambda X,Y:(X,Y,t1(X,Y)))(x-math.sin(a)*(1.6+i)+math.cos(a)*w,y+math.cos(a)*(1.6+i)+math.sin(a)*w); ad=math.degrees(a)
    yo=np.stack([[bx(i,w)[j]+(.03 if j==2 else 0) for j in range(3)] for i in np.linspace(-6,26,120) for w in np.linspace(-1.5,1.5,14)]).reshape(120,14,3); M.izgara('yol',yo,yol); SAP=np.random.default_rng(9).uniform(-1,1,(60,3)); TC=1.12; VY=1.15
    def insanlar(t):
        U=dict(giysi='roma'); ph=lambda p,T_=TC:round((p+t/T_)%1*24)%24/24; sa=lambda p,T_:round((.5+.5*math.sin(2*math.pi*(p+t/T_)))*10)/10
        P_='dur' if KAM!='sis' else None
        L=dict(bak=dict(no=6,poz_='bak' if KAM=='sis' else 'dur',esya=['migfer'],**U),bak2=dict(no=2,poz_='bak' if KAM=='sis' else 'dur',f=ph(.3,1.),esya=['migfer'],**U),isaret=dict(no=7,poz_='isaret' if KAM=='sis' else 'dur',f=ph(.6,1.),esya=['migfer'],**U),n1=dict(no=5,poz_='mizrak',f=sa(.1,5),esya=['migfer','mizrak'],**U),n2=dict(no=3,poz_='mizrak',f=sa(.6,6.5),esya=['migfer','mizrak'],**U),kar=dict(no=8,poz_='karistir',f=ph(0,1.),esya=['migfer'],**U))
        for i in range(4): L[f'd{i}']=dict(no=[1,5,3,7][i],poz_='devriye',f=ph([.05,.3,.55,.8][i]),esya=['migfer','mizrak'],**U)
        for i,(n,rk) in enumerate(((11,(.28,.20,.10)),(12,(.12,.17,.10)),(13,(.24,.10,.06)))): L[f's{i}']=dict(no=n,giysi='koylu',poz_='sepet',renk=rk,sakal=bool(i%2)); L[f'y{i}']=dict(no=n,giysi='koylu',poz_='yuru',f=ph(.3*i),renk=rk,sakal=bool(i%2))
        K.ekle(L)
        for a_,s_,w,g in(('bak',9.6,.78,0),('isaret',11.0,.55,-10),('n1',12.4,.45,14),('bak2',14.6,.80,8),('n1',SK-1.2,.7,0),('n2',SK+2.4,.7,20),('bak',SK+6,.78,0),('n2',36,.6,5),('bak2',41,.78,0),('n1',47,.6,0),('isaret',52,.5,0),('n2',60,.6,0),('n1',70,.6,0),('n2',82,.6,0),('n1',95,.6,0)): p,q=ust(s_,w); K.koy(a_,p,q+g)
        for i in range(3): p,q=ust(5.6-i*1.25+VY*t,-.35+.05*SAP[i,1]); K.koy(f'd{i}',p,q+90)      # kameranin onunden gecen devriye
        for i in range(14): p,q=ust(SK+14.6+i*1.15-VY*t,-.35 if i%2 else .30); K.koy(f'd{i%4}',p,q+270,1+.03*SAP[i,0])
        for i in range(8): p,q=ust(58+i*1.3+VY*t,-.2); K.koy(f'd{i%4}',p,q+90)
        K.koy('n1',bx(.6,1.35),ad+200); K.koy('n2',bx(.6,-1.35),ad+160); K.koy('kar',bx(1.5,.35),ad+180); K.koy('s0',bx(2.5,.35),ad)
        for i in range(7): K.koy(f's{(i+1)%3}',bx(3.8+i*1.05,.3+.3*SAP[i,1]),ad+12*SAP[i,2],1+.05*SAP[i,0])
        for i in range(5): K.koy(f'y{i%3}',bx(16.+i*1.6-1.05*t,.2+.5*SAP[20+i,1]),ad,1+.05*SAP[i+9,0])
    M.taslar(260,lambda q:(lambda X,Y:(X,Y,t1(X,Y)))(q.uniform(-22,24),q.uniform(-6,50)),lambda q:.05+.5*q.random()**5,tas[0],4)
    yl=[]; ot=M.malzeme('ot',(.08,.10,.025),(.27,.26,.09),3,.8,.2,4)
    for _ in range(9000):
        X,Y=r.uniform(-17,14),r.uniform(-6,30); 
        if abs(X-WX(Y))<1.8: continue
        Z=t1(X,Y); [yl.append([(X+r.normal(0,.09)+math.cos(q)*l*.35*u*u,Y+math.sin(q)*l*.35*u*u,Z+l*u) for u in(0,.5,1)]) for q,l in zip(r.uniform(0,6.3,4),r.uniform(.12,.34,4))]
    M.saplar(yl,.010,ot)
    p,a=ust(4.,0); M.kamera((p[0]-3.6,p[1]-6.4,p[2]+4.4),(at(20)[0]-.6,at(20)[1],at(20)[2]+3.2),26) if KAM=='sis' else (lambda q:M.kamera((q[0][0]+.5,q[0][1]-.3,q[0][2]+1.75),(at(11.5)[0],at(11.5)[1],at(11.5)[2]+HT+1.2),30))(ust(7.4,.1))
c=M.sc.camera; c.data.clip_end=2000
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,300,30) if tur=='tas' else (0,300,6)); o=bpy.context.object; o.scale=(1500,700,140) if tur=='tas' else (1500,700,22); m=bpy.data.materials.new('pus'); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); v=n.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value=.0011 if tur=='tas' else (.018 if KAM=='sis' else .010); v.inputs['Color'].default_value=(1,.95,.88,1) if tur=='tas' else (.85,.92,1,1); m.node_tree.links.new(v.outputs[0],n['Material Output'].inputs['Volume']); o.data.materials.append(m)
SAB=set(bpy.data.objects)
if tur=='tas': arka_ekip()
def temizle(tut):
    for o in list(bpy.data.objects):
        if o not in tut: bpy.data.objects.remove(o)
    for me in list(bpy.data.meshes):
        if me.users==0 and me.name!='mg': bpy.data.meshes.remove(me)
    for k in list(K.S):
        if isinstance(k,str) and isinstance(K.S[k],dict): del K.S[k]
if KAT=='arka': temizle(SAB); M.ciz(cik,derinlik=False)
elif KAT=='tam': insanlar(0.); M.ciz(cik)
else:
    import os; os.makedirs(cik,exist_ok=True); [setattr(o,'is_shadow_catcher',True) for o in SAB if o.type in('MESH','CURVE')]; [setattr(o,'hide_render',True) for o in SAB if o.type=='MESH' and any(q.material and q.material.name.startswith('pus') for q in o.material_slots)]; M.sc.render.use_persistent_data=True; M.sc.cycles.max_bounces=2; M.sc.cycles.diffuse_bounces=1; M.sc.cycles.denoising_quality='FAST'; M.sc.cycles.denoising_prefilter='NONE'; a,b_,ad_=[int(v) for v in sys.argv[6].split(',')]; tut=None
    # butun kaliplar bastan, kisi basina tek islemde uretilir
    T_={}; e0,k0,m0=K.ekle,K.koy,(yuk if tur=='tas' else None); K.ekle=lambda L:T_.update({str(d):d for d in L.values()}); K.koy=lambda *a_,**k_:None
    if tur=='tas': YK=[]; insanlar.b0=[]
    ark=insanlar.arka if tur=='tas' else None
    for n in range(a,b_,ad_): insanlar(n/HZ)
    K.ekle,K.koy=e0,k0; K.yalniz_uret=True; K.ekle(T_); K.yalniz_uret=False; YK=None; print('kalip',len(T_))
    [setattr(o,'hide_render',True) for o in SAB if o.name.startswith(('pir','kum2','dag'))]
    for n in range(a,b_,ad_):
        y_=f'{cik}/{n:03d}.png'
        if os.path.exists(y_): continue
        if tut is not None: temizle(tut)
        else: tut=set(bpy.data.objects)
        insanlar(n/HZ)
        if tur=='tas': tut|=set(YK)
        M.ciz(y_,True)
