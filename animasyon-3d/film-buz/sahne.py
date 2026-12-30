T_YOL=1.35
def kervan(z1,A,B,n,no0,yuk,poz='tasi',kay=0):
    "A->B dongulu yuruyen sira: her dongude bir aralik ilerler"
    A,B=np.array(A,float),np.array(B,float); D=B-A; L=np.linalg.norm(D); u=D/L; ar=L/n; yn=math.degrees(math.atan2(u[0],-u[1])); return lambda t:[(kisi(no0+(i-0)*3+0,poz,(t+kay)) if 0 else kisi(no0+((i)%2)*3,poz,t+kay+.5*(i%2)),(*(A+u*ar*(i+t)),z1(*(A+u*ar*(i+t)))),yn,yuk) for i in range(n)]
yaz=lambda:(M.gok(52,140,.13,0),gunes(50,-48,5.6,(1.,.90,.74)))
kis=lambda:(M.gok(30,20,.13,0),gunes(40,196,5.0,(1.,.88,.72)))
if cek in('serbet','soru'):
    yaz(); z1=yer(False); kubbe(-20,(6.5,30),7.2,14); koy_ayar(5,(-40,-4),(36,70)); [palmiye(x,y,0,h,t) for x,y,h,t in((-5.5,17,6.5,1),(-7.4,21,7.6,2),(9.5,15,6.2,3))]
    zt=.98; kutu('tezgah',(3.3,.95,.90),ker,(.1,2.4,.45),(0,0,.0),.03,4,60); kutu('ust',(3.5,1.1,.09),ah,(.1,2.4,.94),puruz=.008,n=40)
    [kutu('buz',(.62,.46,.40),buz,(x,2.52,zt+.21),(0,0,a),.02,i+2,36,.10) for i,(x,a) in enumerate(((-.78,.12),(-.12,-.1)))]; kutu('buz',(.5,.42,.34),buz,(-.45,2.55,zt+.58),(0,0,.4),.02,8,36,.10)
    q=np.random.default_rng(2); [kutu('buz',(.09,.08,.07),buz,(.12+q.uniform(-.25,.35),2.12+q.uniform(-.08,.16),zt+.045),tuple(q.uniform(0,3,3)),.006,i,8,.2) for i in range(12)]
    def kase(x,y,z): o=M.cevir([(.001,.0),(.05,.0),(.095,.04),(.118,.095),(.110,.098),(.088,.05),(.001,.02)],kil,44,'kase'); o.location=(x,y,z); o=M.cevir([(.001,.085),(.06,.084),(.106,.077)],serbet,36,'srb'); o.location=(x,y,z); [kutu('buz',(.06,.05,.05),buz,(x+.03*math.cos(a),y+.03*math.sin(a),z+.092),(a,.5,a),.005,3,8,.2) for a in(0,2.1,4.2)]
    [kase(x,y,zt) for x,y in((.62,2.12),(.92,2.2),(1.22,2.1),(-1.15,2.1))]; o=M.cevir([(.001,0),(.13,0),(.20,.12),(.21,.26),(.14,.40),(.085,.46),(.10,.52),(.085,.52),(.07,.46)],kil,60,'testi'); o.location=(1.45,2.62,zt)
    M.saplar([[(x,y,zt+.01),(x+.05*math.cos(a),y+.05*math.sin(a),zt+.03),(x+.12*math.cos(a),y+.12*math.sin(a),zt+.015)] for x,y,a in zip(q.uniform(-1.3,.3,260),q.uniform(2.2,2.8,260),q.uniform(0,6.3,260))],.0035,saman)
    # golgelik
    gx,gy=np.meshgrid(np.linspace(-2.3,2.5,90),np.linspace(1.9,4.6,60)); M.izgara('tente',np.stack([gx,gy,2.78-.14*np.sin(np.pi*(gx+2.3)/4.8)-.12*np.sin(np.pi*(gy-1.9)/2.7)+.03*M.fbm(np.stack([gx,gy,0*gx],-1),1.4,4)],-1),bez); [M.boru([(x,y,0),(x,y,2.8)],.04,ah) for x in(-2.25,2.45) for y in(1.95,4.55)]
    if cek=='serbet':
        insanlar=lambda t:[(kisi(2,'ver',t),(.15,3.12,z1(.15,3.12)),0,y_kase),(kisi(1,'ic',t),(-1.35,1.25,z1(-1.35,1.25)),38,y_kase),(kisi(3,'ic',t+.45),(1.55,1.35,z1(1.55,1.35)),-42,y_kase),(kisi(5,'ic',t+.7),(-2.2,2.6,0),62,y_kase),(kisi(4,'ic',t+.2),(2.5,2.9,0),-60,y_kase),(kisi(6,'ic',t+.55),(-1.5,5.0,0),20,y_kase),(kisi(7,'ver',t+.3),(-.6,5.6,0),-60,y_kase),(kisi(0,'ic',t+.9),(1.6,5.4,0),-15,y_kase),(kisi(1,'sevin',t+.5),(.6,6.6,0),0,None)]
        M.kamera((.2,-5.0,2.5),(.12,3,.62),25)
    else:
        insanlar=lambda t:[(kisi(3,'kaz',t),(.12,3.5,z1(.12,3.5)),18,y_kazma('kazma')),(kisi(5,'ic',t+.7),(-2.0,3.6,0),40,y_kase),(kisi(6,'ic',t+.2),(1.7,3.9,0),-25,y_kase)]
        M.kamera((.55,.15,2.0),(-.28,2.9,1.0),22)
elif cek=='dron':
    yaz(); z1=yer(True); duvar(); D=kubbe(-28); koy_ayar(13,(-46,42),(44,92)); [palmiye(x,y,0,h,t) for x,y,h,t in((-24,34,7,1),(-19,38,8,2),(3,39,7,3),(21,37,7.5,4),(24,31,6.5,5),(-27,40,7,6))]
    c_=D[0]+D[1]*1.2; k1=kervan(z1,(2,-3),(c_[0]-.2,c_[1]),18,1,y_sepet,'yuru'); k2=kervan(z1,(c_[0]+1.4,c_[1]-.4),(16,-4),16,2,y_buz)
    insanlar=lambda t:[(d,p,a,None) for d,p,a,_ in k1(t)]+k2(t)+[(kisi(i,'yuru',t+.2*i),(-16+4.2*i,5+2*(i%3),0),90,None) for i in range(0)]
    M.kamera((1.0,-13.5,14.5),(2.4,19.5,3.4),21); pus=(.0014,(1,.93,.82))
elif cek=='kaz':
    kis(); z1=yer(True,1); kubbe(-28); koy_ayar(6,(-46,0),(50,90)); 
    [M.taslar(150,(lambda cx,cy:lambda q:(lambda a,d:(cx+d*math.cos(a),cy+d*.6*math.sin(a),z1(cx,cy)+max(0,.75-.62*d)))(q.uniform(0,6.3),1.5*q.random()**.6))(cx,cy),lambda q:.10+.12*q.random(),nem,i) for i,(cx,cy) in enumerate(((-1.6,8.8),(-8.8,9.0)))]
    q=np.random.default_rng(5); Y=[(-9.6+i*2.05+q.uniform(-.3,.3),11.6+j*2.0+q.uniform(-.35,.35),q.uniform(-35,35)+(180 if (i+j)%3==0 else 0),(i*3+j)%5) for j in range(3) for i in range(5)]
    k1=kervan(z1,(-7.4,10.2),(-2.6,8.6),4,2,y_sepet)
    insanlar=lambda t:[(kisi([0,3,5,1,4][m],'kaz',t+.2*m),(x,y,z1(x,y)),a,y_kazma()) for x,y,a,m in Y]+k1(t)
    M.kamera((-5.4,1.6,5.6),(-5.0,13.6,-.3),22)
elif cek=='duvar':
    kis(); z1=yer(True); h=lambda x:np.clip(6.1-.62*(np.floor((np.asarray(x,float)+22)/2.6)),2.3,10)+0*x; h=lambda x:np.where(np.asarray(x,float)<-7.4,7.6,np.where(np.asarray(x,float)<-2.2,5.2,2.9))+0*np.asarray(x,float); duvar(h=h); kubbe(-28); koy_ayar(3,(-40,-20),(50,90))
    # iskele
    for x in(-10.4,-7.7,-5.0,-2.3): [M.boru([(x,y,-.2),(x+r.normal(0,.04),y,6.4 if x<-7 else 4.6)],.055,ah) for y in(16.5,17.8)]
    for z,x0,x1 in((1.9,-10.8,-1.9),(3.9,-10.8,-4.6)): [kutu('kalas',(x1-x0,.30,.06),ah,((x0+x1)/2,16.65+.34*i,z),(0,0,r.normal(0,.004)),.008,i,14) for i in range(4)]; [M.boru([(x,16.45,z-.07),(x,17.9,z-.07)],.05,ah) for x in np.arange(x0+.4,x1,2.7)]
    M.boru([(-3.4,14.6,-.4),(-3.4,16.4,2.2)],.045,ah); M.boru([(-2.9,14.6,-.4),(-2.9,16.4,2.2)],.045,ah); [M.boru([(-3.4,14.6+1.8*u,-.4+2.6*u),(-2.9,14.6+1.8*u,-.4+2.6*u)],.03,ah) for u in np.linspace(.1,.95,8)]
    [kutu('tugla',(.44,.24,.13),ker2,(-7.6+.5*i+.0*k+r.normal(0,.02),9.0+.28*j,z1(-7,9)+.07+.135*k),(0,0,r.normal(0,.05)),.012,i+j,8,.08) for i in range(6) for j in range(3) for k in range(5-j)]
    zt=lambda x:float(h(np.float64(x)))-.20
    insanlar=lambda t:[(kisi([0,3,5][i%3],'koy_',t+.33*i),(x,19.75,zt(x)),0,y_tugla) for i,x in enumerate((-9.9,-8.4,-6.2,-4.4,-3.0,-.9,.6))]+[(kisi([1,4][i%2],'ver',t+.5*(i%2)),(-9.4+1.9*i,17.15,z_),180,y_tugla) for i,z_ in enumerate((3.95,3.95,1.95,1.95))]+[(kisi([2,6,7][i%3],'ver',t+.33*i),(-6.6+.82*i,10.4+.95*i,z1(-6.6+.82*i,10.4+.95*i)),205-0,y_tugla) for i in range(5)]+[(kisi(4,'koy_',t),(-8.6,8.6,z1(-8.6,8.6)),70,y_tugla)]
    M.kamera((-5.6,3.0,3.3),(-5.3,18.5,2.4),20)
elif cek=='golge':
    kis(); z1=yer(True); duvar(); kubbe(-28); koy_ayar(8,(-46,42),(48,92)); gx,gy=np.meshgrid(np.linspace(HX[0]+.3,HX[1]-.3,160),np.linspace(HY[0]+.3,HY[1]-.3,60)); M.izgara('nem',np.stack([gx,gy,-.47+.03*M.fbm(np.stack([gx,gy,0*gx],-1),.8,4)],-1),nem)
    k1=kervan(z1,(-14,9.2),(3.5,9.2),9,1,None,'yuru'); insanlar=lambda t:k1(t)+[(kisi([0,3,5,1][i%4],'kaz',t+.25*i),(-13+3.4*i,14.2+(i%2)*1.2,-.45),20-40*(i%2),y_kazma()) for i in range(5)]
    M.kamera((-10.5,-6.5,15.5),(-5.2,17.2,1.6),20)
elif cek in('su','donma','donma2'):
    gece((38,25)); z1=yer(True); duvar(); kubbe(-28); koy_ayar(4,(-46,0),(50,90)); sz=-.36; sm_=su_m() if cek!='donma2' else buzm('buzy',.15,.22); gx,gy=np.meshgrid(np.linspace(HX[0]+.1,HX[1]-.1,260),np.linspace(HY[0]+.1,HY[1]-.1,120)); q=np.stack([gx,gy,0*gx],-1); M.izgara('suy',np.stack([gx,gy,sz+(.012*M.fbm(q,1.2,5,.55,3) if cek=='donma2' else 0*gx)],-1),sm_); pus=(.0006,(.7,.8,1)); EXP=1.8
    if cek=='su':
        # ark: ondeki kanaldan havuza akan su
        ax=-3.6; U=np.linspace(0,1,60); [M.taslar(46,(lambda sg:lambda q:(lambda u:(ax+sg*(.42+.12*q.random()),5.+5.9*u,z1(ax,5.+5.9*u)+.06))(q.random()))(sg),lambda q:.10+.09*q.random(),nem,3+sg) for sg in(1,-1)]; gx,v=np.meshgrid(np.linspace(-.36,.36,16),U); yy=5.+6.6*v; zz=np.where(v<.86,.10,.10-.5*np.clip((v-.86)/.10,0,1)**1.5); M.izgara('suy',np.stack([ax+gx+.05*np.sin(yy*2),yy,zz+.015*M.fbm(np.stack([gx,yy,0*gx],-1),3,3)],-1),su_m((.06,.12,.15),.05)); kutu('kapak',(.9,.07,.75),ah,(ax+.95,9.4,.35),(0,.5,.3),.01,2)
        for x,y in((-1.75,9.0),(-6.7,9.3)): M.boru([(x,y,-.1),(x,y,1.55)],.03,ah); M.nokta((x,y-.05,1.85),95,.10,(1,.50,.18)); o=M.cevir([(.001,-.08),(.055,-.05),(.075,.03),(.05,.14),(.018,.27),(.001,.34)],bpy.data.materials.new('alev'),24,'alev',.02); o.location=(x,y,1.68); m=o.data.materials[0]; m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.42,.10,1); b.inputs['Emission Strength'].default_value=9
        insanlar=lambda t:[(kisi(3,'kaz',t),(-4.6,8.3,z1(-4.6,8.3)),150,y_kazma()),(kisi(1,'isaret',0),(-2.4,8.2,z1(-2.4,8.2)),200,None),(kisi(6,'kaz',t+.5),(-7.6,12.2,-.45),60,y_kazma()),(kisi(5,'yuru',0),(-9.0,9.4,0),100,None)]
        M.kamera((-3.0,1.6,3.5),(-4.0,13.6,.0),20)
    else: insanlar=lambda t:[(kisi(6,'koy_',.12+.1*math.sin(2*math.pi*t)),(-6.95,18.45,.05),12,None),(kisi(1,'isaret',0),(-6.35,18.6,.05),-35,None)]; M.boru([(-5.75,18.65,-.1),(-5.75,18.65,1.55)],.03,ah); M.nokta((-5.75,18.5,1.85),60,.10,(1,.50,.18)); M.kamera((-15.2,12.2,1.25),(-3.0,16.6,2.35),19)
elif cek=='kir':
    M.gok(9,60,.16,0); gunes(16,118,3.6,(1.,.70,.46),.02); z1=yer(True); duvar(); kubbe(-28); koy_ayar(4,(-46,0),(50,90)); gx,gy=np.meshgrid(np.linspace(HX[0]+.1,HX[1]-.1,420),np.linspace(HY[0]+.1,HY[1]-.1,200)); q=np.stack([gx,gy,0*gx],-1); kes=(gy<13.0+.35*np.round(M.fbm(q*[1,0,0],.8,2,.5,2)*2))&(gx>-9.4)&(gx<-1.2); M.izgara('buzy',np.stack([gx,gy,np.where(kes,-.44,.02+.015*M.fbm(q,1.3,5,.55,3))],-1),buzm('buzy',.25,.16),duz=False); pus=(.0011,(1,.86,.76)); EXP=.55
    q=np.random.default_rng(8); [kutu('buz',(q.uniform(.4,.75),q.uniform(.35,.55),q.uniform(.26,.4)),buz,(q.uniform(-8.8,-1.8),q.uniform(11.2,12.8),-.27),(q.normal(0,.12),q.normal(0,.12),q.uniform(0,3)),.02,i,18,.12) for i in range(26)]; [kutu('buz',(.52,.40,.32),buz,(-1.5+.56*(i%3)+.05*(i//3),8.7+.1*(i//3),.17+.33*(i//3)),(0,0,q.normal(0,.1)),.02,i,18,.12) for i in range(8)]
    k1=kervan(z1,(-8.2,10.0),(-.8,9.6),5,2,y_buz)
    insanlar=lambda t:[(kisi([0,3,5,1][i%4],'kaz',t+.25*(i%4)),(x,y,.03),a,y_kazma('kazma')) for i,(x,y,a) in enumerate(((-8.6,14.2,10),(-6.9,14.0,-15),(-5.0,14.3,15),(-3.2,13.9,-10),(-1.6,14.6,-30),(-7.6,16.2,150),(-4.2,16.4,190)))]+k1(t)
    M.kamera((-9.6,3.6,4.1),(-3.4,14.6,.2),20)
elif cek in('tasi','kapi'):
    (yaz if cek=='kapi' else lambda:(M.gok(24,60,.14,0),gunes(27,62,4.8,(1.,.80,.58))))(); z1=yer(False); c_,f,s=kubbe(-8,(1.2,17.),7.0,14.2); koy_ayar(5,(-46,-14),(44,90)); koy_ayar(3,(18,46),(44,90)); [palmiye(x,y,0,h,t) for x,y,h,t in((-9.5,20,7.,1),(-12,24,8,2),(11.5,22,7,3))]
    if cek=='tasi':
        k1=kervan(z1,(4.9,1.6),tuple(c_+f*.1+s*.40),8,1,y_buz); k2=kervan(z1,tuple(c_+f*.1-s*.45),(-4.6,2.4),7,0,None,'yuru')
        insanlar=lambda t:k1(t)+k2(t)+[(kisi(7,'buyur',0),(*(c_+f*2.0-s*2.0),0),30,None)]
        M.kamera((-.4,-3.6,2.5),(.1,12,1.9),20)
    else:
        q=np.random.default_rng(4); H_=[(c_+f*(3.6+1.15*j)+s*((i-2.5)*1.0+q.uniform(-.2,.2)+(.5 if j%2 else 0))) for j in range(4) for i in range(6) if not(i in(2,3) and j<2)]
        insanlar=lambda t:[(kisi([1,4,6][i%3],['sevin','sevin','ic'][i%3],t+.33*(i%5)),(p[0],p[1],z1(*p)),-8+180+[14,-20,0,25][i%4] if i%3!=2 else -8+[60,-50][i%2],None if i%3!=2 else y_kase,1+.05*math.sin(i*7)) for i,p in enumerate(H_)]+[(kisi(3,'tasi',.25),(*(c_+f*1.7-s*.32),.05),-8,y_buz),(kisi(0,'tasi',.75),(*(c_+f*2.5+s*.45),.03),-8,y_buz)]
        [M.boru([np.r_[c_+f*1.3+s*(1.9*u),3.75-.35*(1-u*u)] for u in np.linspace(-1,1,20)],.02,ah)]; [kutu('flama',(.26,.02,.38),mz('fl%d'%i,(.40,.06,.04) if i%2 else (.50,.34,.06),(.62,.12,.07) if i%2 else (.75,.55,.14),3),(*(c_+f*1.32+s*(-1.6+.4*i)),3.62-.35*(1-((-1.6+.4*i)/1.9)**2)-.12),(0,0,rad(-8)),.006,i,8) for i in range(9)]
        M.kamera((-1.6,-2.4,3.5),(.75,10.5,1.2),21)
elif cek=='ic':
    w=bpy.data.worlds.new('w'); M.sc.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.35,.5,.7,1); b.inputs[1].default_value=.05; n=360; a=np.linspace(0,2*np.pi,n,endpoint=False); z=np.linspace(0,1,300); A,Z=np.meshgrid(a,z); R=6.4*(1-Z**1.7)**.85; R=np.maximum(R,.42); q=np.stack([R*np.cos(A),R*np.sin(A),Z*13],-1); R=R+.10*M.fbm(q,.6,5,.55,4)+.03*(np.mod(Z*13,.3)<.05); M.izgara('icd',np.stack([R*np.cos(A),6+R*np.sin(A),Z*13-3],-1),ker,True); gx,gy=np.meshgrid(np.linspace(-7,7,160),np.linspace(-1,13,160)); M.izgara('yer',np.stack([gx,gy,-2.5+.05*M.fbm(np.stack([gx,gy,0*gx],-1),1,4)],-1),nem)
    q=np.random.default_rng(3); st=[]
    for k in range(5):
        for i in range(11-k):
            for j in range(6-k//2):
                if k>=3 and j<2: continue
                kutu('buz',(.86,.66,.48),buz,(-4.1+.45*k+.9*i-0,5.3+.72*j+.55*k,-2.22+.56*k),(0,0,q.normal(0,.06)),.025,i+j+k,14,.10) if (j<2 or k==4 or (k==3 and j==2) or i in(0,10-k)) else None
        X=q.uniform(-4.5+.45*k,4.7-.45*k,900); Y=q.uniform(4.95+.55*k,5.8+.55*k+.7*(6-k//2)*.4,900)+(1.45 if k>2 else 0); An=q.uniform(0,6.3,900); st+=[[(x,y,-1.975+.56*k),(x+.1*math.cos(a),y+.1*math.sin(a),-1.94+.56*k),(x+.24*math.cos(a),y+.24*math.sin(a),-1.99+.56*k)] for x,y,a in zip(X,Y,An)]
    M.saplar(st,.007,saman); st=[[(x,y,-2.46),(x+.12*math.cos(a),y+.12*math.sin(a),-2.42),(x+.26*math.cos(a),y+.26*math.sin(a),-2.46)] for x,y,a in zip(q.uniform(-4,4,1500),q.uniform(.5,5,1500),q.uniform(0,6.3,1500))]; M.saplar(st,.006,saman)
    l=bpy.data.lights.new('s','SPOT'); l.energy=14000; l.spot_size=rad(20); l.spot_blend=.35; l.shadow_soft_size=.12; l.color=(1,.90,.74); o=bpy.data.objects.new('s',l); o.location=(-.3,5.8,8.7); o.rotation_euler=(Vector((.6,6.2,-1.6))-Vector(o.location)).to_track_quat('-Z','Y').to_euler(); M.sc.collection.objects.link(o); M.isik((2.4,1.9,1.3),(0,6,-1.4),210,1.4,(1,.80,.58)); M.isik((-2.4,2.0,1.6),(0,6,-1),110,1.8,(.6,.78,1.))
    k1=kervan(lambda x,y:-2.47,(3.9,1.7),(-3.0,4.1),4,1,y_buz); insanlar=lambda t:k1(t)+[(kisi([0,3,5][i],'koy_',t+.33*i),(x,y,z_),a,y_buz) for i,(x,y,z_,a) in enumerate(((-1.75,6.95,-.86,200),(.25,7.05,-.86,170),(1.9,6.9,-.86,190)))]+[(kisi(6,'karistir',t),(3.2,4.5,-2.47),200,None)]
    M.kamera((.2,.75,-.15),(-.05,6.6,-1.5),15); pus=(.012,(1,.95,.88)); EXP=.7
elif cek=='mutfak':
    exec(open('mutfak.py').read())
elif cek in('baba','cocuk','sevinc'):
    exec(open('oda.py').read())
