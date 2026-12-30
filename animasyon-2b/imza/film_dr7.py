"""Dracula part 7: 30 June. Kaynak: Dracula, 4. bolumun sonu (kapi, duvar, oda, dehliz, sandik, kurek, arabalar)."""
from dr7_mekan import *
ayar('dr7',['DOOR','MOVE','KEY','ENGLAND','EMPTY','VAULT','YOUNG','GREY','SMILE','SWINGS','EYES','DOWN','ALONE','WOMEN','WALL','YOU'],dil='en')
w=lambda i:A.KW[i][1]; Z=math.sin; b=bs
def jon(k,x,y,s,t=0,**p): P=dict(yaw=.3,I=dict(),sol=(-120,310),sag=(120,310),dirsek=(1,-1)); P.update(p); insan(k,'jonathan',x,y,s,P)
def s1(k,t,L):
    kam(k,1.03,640,900); fon(k,'hol',f_hol); u=S(0,.5,t); g=t>.5; v=Z(t*26)*S(.55,.7,t); k.dol([(60,860),(250,860),(840,1500),(330,1560)],'#ffd98a',.22,ham=True); halka(k,790+2*v,860); x=560-300*(1-u); golge(k,x+10,1454,200)
    if not g: y_=yuru(t,150,2.4,1); jon(k,x,1444,.98,aysol=y_['aysol'],aysag=y_['aysag'],kalca=y_['kalca'],egim=12,yaw=.45,I=dict(kas=.6,goz=.1,agiz=.3,bakis=(.8,0)),sol=(-150,120),sag=(200,60),dirsek=(1,1))
    else: jon(k,x,1444,.98,yaw=.32,egim=-13+1.5*v,bas=4,kalca=(-46,34),aysol=(-150,0),aysag=(112,0,-6),I=dict(kizgin=.3,kas=.7,goz=.2,agiz=.45,bakis=(.7,.2),ter=t),sol=(196,172),sag=(268,150),dirsek=(1,1),ela=(-80,-80))
    efekt(k,'RATTLE!',400,250,130,'#ffe03a',(t-.6) if t<w(6)-.1 else (t-w(6)+.0),-8)
def s2(k,t,L):
    kam(k,1.02+.07*t/L,600,860); fon(k,'kilit',f_kilit); a=.75; d=S(a-.2,a+.15,t); k.c.save(); k.c.translate(600,800); k.c.rotate(-80+80*d); [(lambda p:(p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(ww),k.c.drawOval(skia.Rect(-120,-66,120,66),p)))(k.boya(cc)) for ww,cc in((58,k.mur),(34,'#ffc83a'))]; daire(k,0,0,44,'#c98a1a',10); k.c.restore(); D=KADRO['drakula']; uzuv(k,(1180,380),(990,580),(790-40*d,790-110*(1-d)),[230,210,170,150,130],'#23222e','#12111a',kivrim=False); elcik(k,(780-40*d,800-120*(1-d)),70-20*d,'yumruk',D,-1,2.6); efekt(k,'CLICK!',420,330,180,'#c8d0ff',t-a,-8)
def s3(k,t,L):
    t2=w(20)-w(16); fon(k,'z3',lambda q:isin(q,620,760,'#6a1424','#8a1c30',30,'#ff8a5a',950))
    if t<t2-.1: kam(k,1.02+.05*t,600,850); [k.cizgi([(600+math.cos(a)*(250+20*Z(t*8)),720+math.sin(a)*(250+20*Z(t*8))),(600+math.cos(a)*370,720+math.sin(a)*370)],20,.5,.1,c='#ffe03a') for a in np.linspace(0,6.28,13)[:-1]]; anahtar(k,600,560,2.0*min(1.08,yay(t,.02,2.2,8)),10*Z(t*4)); 
    else:
        q=t-t2+.1; kam(k,1.02+.08*q/L,640,820); insan(k,'drakula',640,1560,1.28,dict(yaw=-.1,bas=-3,I=dict(gul=.9,kizgin=.55,goz=-.5,agiz=.02,bakis=(-.5,.1),kir=kirp(q,.8)),sol=(-215,90),sag=(110,320),dirsek=(-1,-1),ela=(180,None))); x,y=640-215*1.28,1560-1.28*780+90*1.28; k.c.save(); k.c.translate(x-4,y+6); k.c.rotate(14*Z(t*5)); [ (lambda p:(p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(ww),k.c.drawCircle(0,40,42,p)))(k.boya(cc)) for ww,cc in((22,k.mur),(9,'#ffc83a'))]; [anahtar(k,a*26,104,.62,a*-16) for a in(-1,1,0)]; k.c.restore(); elcik(k,(x,y),180,'yumruk',KADRO['drakula'],1,1.45)
ROTA=[(25.6,46.8),(27.9,43.2),(28.9,41.2),(26.2,40.),(25.,37.),(22.5,35.9),(16,36.),(11,37.6),(4.,38.),(-2.,36.2),(-5.6,35.95),(-9.4,37.2),(-9.8,42.),(-6.,47.8),(-1.,50.3),(1.4,51.1),(2.,52.6),(-.4,54.5)]
def s4(k,t,L):
    fon(k,'harita',f_harita); P=[pr(*q) for q in ROTA]; E=egri(P,n=10); u=S(.25,L-.35,t); n=max(2,int(len(E)*u)); 
    for i in range(0,n-5,9): k.cizgi(E[i:i+6],24,.9,.9,ham=True); k.cizgi(E[i:i+6],12,.9,.9,ham=True,c='#e0281e')
    x,y=E[n-1]; k.c.save(); k.c.translate(float(x),float(y)); k.c.rotate(5*Z(t*7)); B=[(-70,-14),(70,-14),(46,30),(-50,30)]; k.dol(B,'#7a4526',ham=True); k.cizgi(B+[B[0]],10,.9,.9,ham=True); k.cizgi([(0,-14),(0,-120)],10,.9,.9,ham=True); V=[(6,-116),(66,-70),(6,-30)]; k.dol(V,'#f4ecff',ham=True); k.cizgi(V+[V[0]],9,.9,.9,ham=True); V=[(-6,-104),(-54,-66),(-6,-32)]; k.dol(V,'#d8c8f0',ham=True); k.cizgi(V+[V[0]],9,.9,.9,ham=True); k.c.restore()
    X,Y=pr(24.8,46.9); kz=min(1.1,yay(t,.05,2.2,8)); k.c.save(); k.c.translate(X,Y-10); k.c.scale(kz,kz); [kutu(k,a,-h_,a+34,0,'#5a4a7a','#3a2f55',8) or k.dol([(a-8,-h_),(a+17,-h_-46),(a+42,-h_)],'#c9281e',ham=True) or k.cizgi([(a-8,-h_),(a+17,-h_-46),(a+42,-h_),(a-8,-h_)],8,.9,.9,ham=True) for a,h_ in((-60,80),(-18,120),(24,70))]; k.c.restore(); etiket(k,X-60,Y+76,'CASTLE',None,50,kz,-2); eX,eY=pr(-1.4,52.8); etiket(k,eX+60,eY-110,'ENGLAND',None,64,min(1.08,yay(t,b('leaves')-w(25),2.4,8)),-3,'#ff8a5c'); efekt(k,'?',820,330,260,'#ffe03a',t-1.7,10)
def tirman(k,x,y,s,t,yon=1,**p): q=Z(t*5); P=dict(yaw=.35,egim=4,bas=-6,kalca=(0,-6*abs(q)),aysol=(-86,-120-50*max(0,q)),aysag=(80,-20-50*max(0,-q)),diz=(1,-1),I=dict(kas=.8,goz=.1,agiz=.2,bakis=(-.6,.9),ter=t),sol=(-130,-120+60*max(0,-q)),sag=(150,-150+60*max(0,q)),dirsek=(-1,1),ela=(180,180)); P.update(p); insan(k,'jonathan',x,y,s,P)
def s5(k,t,L):
    kam(k,1.06,620,900,dy=-60*t/L); fon(k,'duvar',f_duvar); tirman(k,700,1210+130*t/L,.96,t); u=t%1.; t>.4 and [k.dol([(620+i*70,1240+900*u*u+i*40),(650+i*70,1226+900*u*u+i*40),(660+i*70,1254+900*u*u+i*40),(630+i*70,1262+900*u*u+i*40)],'#a89fc0',ham=True) for i in range(3)]; efekt(k,"DON'T LOOK!",600,250,100,'#ffffff',t-.4,-5)
def altin(k,x,y,t):
    r=np.random.default_rng(6); [daire(k,x+(j-(9-i)/2+.5)*46+r.uniform(-6,6),y-i*30,30,['#ffcf3a','#f0b02a'][(i+j)%2],7) for i in range(6) for j in range(9-i)]
def s6(k,t,L):
    t2=w(46)-w(42); kam(k,1.03+.03*t/L,600,900); fon(k,'kont',f_kont); altin(k,890,1430,t); p=(t*1.2)%1; k.c.drawCircle(900+20*Z(t*3),1240,4,k.boya('#ffffff')); x=350+60*S(0,.7,t); golge(k,x+60,1440,170); g=t>t2-.1; jon(k,x+70,1440,.98,yaw=.8*Z(t*3.2) if not g else 0,I=dict(kas=.4+.4*g,goz=-.1+.4*g,agiz=.05+.3*g,bakis=(.9*Z(t*3.2),0) if not g else (0,0),kir=kirp(t,1.2)),sol=(-120,310) if not g else (-210,80),sag=(120,310) if not g else (210,80),dirsek=(1,-1) if not g else (-1,1),elt=('yumruk','yumruk') if not g else ('acik','acik'),ela=(None,None) if not g else (120,-120)); efekt(k,'EMPTY!',620,300,180,'#ff8a5c',t-t2,-7)
def f_merdiven(k):
    cx,cy=600,900; n=22
    for i in range(3*n,-1,-1):
        a0=i*2*math.pi/n; a1=a0+2*math.pi/n+.04; f=.40+.60*(i/(3*n)); ro=1250*f**2.2; ri=ro*.30; c=['#8a86b8','#7a76a8'][i%2]; q=.28+.72*(i/(3*n)); P=[(cx+ri*math.cos(a0),cy+ri*math.sin(a0)),(cx+ro*math.cos(a0),cy+ro*math.sin(a0)),(cx+ro*math.cos(a1),cy+ro*math.sin(a1)),(cx+ri*math.cos(a1),cy+ri*math.sin(a1))]; k.dol(P,koyu(c,q),ham=True); k.cizgi(P+[P[0]],max(4,13*f),.9,.9,ham=True)
    k.c.drawCircle(cx,cy,70,k.boya('#05060f')); k.nokta((0,0,W,H),26,lambda x,y:max(0,.5*(1-math.hypot(x-cx,y-cy)/560)),'#0a0c20',.9)
def s7(k,t,L):
    R(k,0,0,W,H,'#5a567f'); k.c.save(); k.c.translate(600,900); k.c.rotate(-26*t); k.c.scale(1.18+.1*t,1.18+.1*t); k.c.translate(-600,-900); f_merdiven(k); k.c.restore(); a=2.2+1.1*t; x,y=640+230*math.cos(a)*.9,840+330*math.sin(a)*.7; isik_(k,x+90,y-240,420,.8); y_=yuru(t,110,2.2); jon(k,x,y+210,.72,yaw=.3,bas=10,aysol=y_['aysol'],aysag=y_['aysag'],kalca=y_['kalca'],I=dict(goz=-.2,kas=.5,bakis=(.4,1),agiz=.1),sol=(-190,120),sag=(196,20),dirsek=(1,1),ela=(None,180)); mum(k,x+.72*200,y+210-.72*(780-20)-34,t,.9); efekt(k,'TAP TAP TAP',600,270,90,'#ffffff',t-.15,-5)
def f_tunel(k):
    R(k,0,0,W,H,'#0c0f22'); cx,cy=640,800
    for i in range(9,0,-1):
        s=(i/9)**1.7; w_,h_=760*s,1250*s; P=[(cx-w_,cy+h_*.62),(cx-w_,cy-h_*.2),(cx-w_*.8,cy-h_*.62),(cx,cy-h_*.86),(cx+w_*.8,cy-h_*.62),(cx+w_,cy-h_*.2),(cx+w_,cy+h_*.62)]; k.dol(P,koyu('#7a80b0',.22+.62*s),ham=True); k.cizgi(P+[P[0]],5+10*s,.9,.9,ham=True); [k.cizgi([(cx+a*w_,cy+h_*q),(cx+a*w_*.86,cy+h_*q*.86)],4+6*s,.9,.9,ham=True) for a in(-1,1) for q in(-.1,.12,.34)]
    k.c.drawCircle(cx,cy,30,k.boya('#05060f')); k.dol([(cx-20,cy+30),(cx+20,cy+30),(1900,H),(-620,H)],'#3a3a5f',ham=True); [k.cizgi([(cx-(y-cy)*.62,y),(cx+(y-cy)*.62,y)],4+(y-800)/90,.9,.9,ham=True) for y in(880,980,1110,1290,1520,1800)]
def s8(k,t,L):
    fon(k,'tunel',f_tunel); y_=yuru(t,130,1.7); s=.80+.12*t/L; x=640; isik_(k,x+170,760,700,.9); golge(k,x,1440,170); jon(k,x,1440,s+.1,yaw=.1+.5*Z(t*2),aysol=(-62+y_['aysol'][0]*.25,y_['aysol'][1]),aysag=(62+y_['aysag'][0]*.25,y_['aysag'][1]),kalca=y_['kalca'],I=dict(goz=.15,kas=.8,agiz=.15,bakis=(.8*Z(t*2),0),ter=t),sol=(-150,170),sag=(200,40),dirsek=(1,1),elt=('acik','yumruk'),ela=(150,180)); mum(k,x+(s+.1)*204,1440-(s+.1)*740-30,t,1.05); [ (k.c.drawCircle(xx,yy,13,k.boya(k.mur)),k.c.drawCircle(xx,yy,9,k.boya('#ff5a3a'))) for xx,yy in((180,560),(214,560),(960,640),(990,640)) if (t*2+xx)%2.4>.3]; efekt(k,'DRIP...',330,330,100,'#8fd0ff',t-.4,-6)
def s9(k,t,L):
    t2=w(64)-w(59)
    if t<t2: kam(k,1.02+.05*t,620,1000); fon(k,'mahzen',f_mahzen); isik_(k,620,900,620,.7); golge(k,640,1440,330); sandik(k,640,1430,620,300); kutu(k,310,1080,970,1140,'#b8804a','#7a4a26',13); k.yaz('NO. 1',600,1300,70,'#2a1810'); golge(k,190,1330,90); etiket(k,640,300,'THE GREAT BOX',None,70,min(1.06,yay(t,.2,2.4,8)),-3); mesale(k,240,560,t,1.1); mesale(k,840,560,t+.4,1.1)
    else:
        q=t-t2; kam(k,1.02+.06*q,620,900); fon(k,'z9',lambda g:isin(g,600,900,'#3a2f5f','#4a3d76',28,'#ffb86a',900)); kutu(k,-20,1130,W+20,1300,'#b8804a','#b8804a',16); [k.cizgi([(0,y),(W,y+6)],7,.8,.8,c='#7a4a26') for y in(1170,1225,1262)]; kutu(k,-20,1300,W+20,1990,'#8a5a34','#6b4526',14); r=np.random.default_rng(3)
        for i in range(6): z=min(1.,yay(q,.05+.09*i,2.6,9)); x=150+i*160; y=1130; k.c.save(); k.c.translate(x,y-560*(1-z)); kutu(k,-15,-190,15,6,'#c0c8d8','#7a849c',9); kutu(k,-44,-222,44,-186,'#d8dfec','#8f98b0',10); k.c.restore()
        k.c.save(); k.c.translate(800,760+10*Z(q*4)); k.c.rotate(-24); kutu(k,-18,-60,18,330,'#b8743e','#7a4a26',11); kutu(k,-130,-150,130,-50,'#8f98b0','#5f6880',14); k.c.restore(); efekt(k,'READY...',430,420,130,'#ffe03a',q-.5,-6)
def kutu_yan(k,x,y,w_,h,t): sandik(k,x,y,w_,h)
def s10(k,t,L):
    u=S(.25,1.25,t); kam(k,1.03+.05*u,620,950); fon(k,'mahzen',f_mahzen); mesale(k,240,560,t,1.1); isik_(k,240,560,520,.6); golge(k,640,1440,350); R(k,0,0,0,0,'#000000'); jon(k,440,1420,.98,yaw=.4,egim=10-16*u,bas=6,I=dict(kizgin=.3*(1-u),kas=.4+.5*u,goz=-.3+.6*u,agiz=.05+.3*u,bakis=(.6,.9),ter=t),sol=(60+40*u,300-190*u),sag=(210,280-230*u),dirsek=(1,1),ela=(200,200))
    k.c.save(); k.c.translate(960,1146); k.c.rotate(-0+34*u); kutu(k,-640,-60,10,0,'#b8804a','#7a4a26',13); [k.cizgi([(-640+i*160,-60),(-640+i*160,0)],8,.8,.8,ham=True) for i in(1,2,3)]; k.c.restore(); isik_(k,690,1130,300*u+1,.8*u,(200,60,60)); sandik(k,660,1440,620,296); efekt(k,'CREEEAK',640,300,130,'#ffe03a',t-.35,-7)
def tabut(k,x,y,s,yuz_,yaw,saç=None,ac=0,sz=1.0,goz_yan=0):
    "sandigin icinde yatan Kont, ustten yakin"
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); kutu(k,-470,-720,470,900,'#9a6a3e','#7a4a26',20); kutu(k,-400,-650,400,860,'#4a2f24',None,14); r=np.random.default_rng(3); [k.dol([(a,b_-16),(a+30,b_-26),(a+54,b_),(a+26,b_+18)],['#6b4632','#5a3a28','#7a5238'][i%3]) for i,(a,b_) in enumerate(zip(r.uniform(-390,340,90),r.uniform(-630,830,90)))]; k.nokta((-400,-650,400,860),24,lambda a,b_:.35*max(0,(a+100)/500),'#1c100c',.8)
    D=KADRO[yuz_[0]]; G=[(-120,250),(-300,330),(-350,560),(-360,900),(360,900),(350,560),(300,330),(120,250)]; k.dol(G,D['renk'][0]); k.kes(G); k.dol([(120,200),(400,200),(400,920),(150,920),(190,520)],D['renk'][1]); k.dol([(-120,250),(120,250),(0,640)],'#f0f0f8',ham=True); k.dol([(-26,300),(26,300),(40,500),(0,600),(-40,500)],D['kravat']); k.bit(); k.cizgi(G,20,kapali=True); [k.cizgi(q,13,.8,.8,ham=True) for q in ([(-120,250),(-190,400),(-120,460),(0,640)],[(120,250),(190,400),(120,460),(0,640)])]
    P=[(-70,120),(-64,280),(64,280),(70,120)]; k.dol(P,D['ten'][2],ham=True); c.save(); c.rotate(ac); c.scale(.86*sz,.86*sz); c.translate(-562,-900); ky=k.kal; k.kal=1.15; ks=k.sade; k.sade=False; sac_arka(k,D); bas(k,D,yuz_[1],yaw); k.kal=ky; k.sade=ks; c.restore(); c.restore()
def s11(k,t,L):
    t2=w(82)-w(72)-.15; u=S(t2-.5,t2+.35,t); z=1.0+.10*t/L; fon(k,'ts',lambda q:tas(q,0,0,W,H,'#3a4058',4,96,'#161a2c')); I=dict(goz=-.9,kir=1,agiz=.02,gul=.15); k.c.save(); k.c.translate(600,800); k.c.scale(z,z); k.c.translate(-600,-800); tabut(k,600,800,1.0,('drakula',I),0)
    if u>0: x=130+950*u; k.c.save(); k.c.clipRect(skia.Rect(0,0,x,H)); tabut(k,600,800,1.0,('drakulag',I),0); k.c.restore(); u<1 and [k.cizgi([(x,-40),(x,1960)],w_,.9,.9,ham=True,c=c_) for w_,c_ in((26,None),(12,'#fff3b8'))]
    k.c.restore(); efekt(k,'YOUNGER?!',600,210,130,'#ffe03a',t-(w(75)-w(72)),-5)
def s12(k,t,L):
    t2=w(88)-w(84); g=t>t2; kam(k,1.04+.03*t/L,620,930); fon(k,'mahzen',f_mahzen); mesale(k,240,560,t,1.1); isik_(k,240,560,520,.6); golge(k,660,1440,350); q=Z(t*9)
    if not g: jon(k,450,1420,.98,yaw=.35,egim=16+2*q,bas=10,I=dict(kas=.6,goz=.1,agiz=.12,bakis=(.8,1),ter=t),sol=(150+20*q,330),sag=(250-20*q,330),dirsek=(1,1),ela=(-20,-10))
    else: jon(k,480,1420,.98,yaw=0,bas=-4,I=dict(kas=.9,goz=.35,agiz=.4,ter=t),sol=(-220,70),sag=(220,70),dirsek=(-1,1),elt=('acik','acik'),ela=(130,-130))
    k.c.save(); k.c.translate(965,1160); k.c.rotate(76); kutu(k,-560,-50,0,0,'#b8804a','#7a4a26',13); k.c.restore(); sandik(k,670,1440,600,270); not g and [k.cizgi([(600+i*70,1150-20*abs(q)),(590+i*80,1100-26*abs(q))],12,.2,.2,c='#ffffff') for i in range(3)]; efekt(k,'NO KEY!',620,280,170,'#ff8a5c',t-t2,-7)
def s13(k,t,L):
    z=1.15+.35*S(0,L,t); g=S(.55,1.05,t); fon(k,'z13',lambda q:isin(q,600,860,'#4a0d17','#6a1424',30,'#ff5a4a',900)); k.c.save(); k.c.translate(600,840); k.c.scale(z,z); k.c.translate(-600,-840); tabut(k,600,800,1.0,('drakulag',dict(goz=-.9,kir=1,agiz=.02,gul=.15+1.5*g,kizgin=.7*g)),0); k.c.restore(); [k.cizgi([(600+math.cos(a)*560,860+math.sin(a)*760),(600+math.cos(a)*820,860+math.sin(a)*1100)],34,.05,1,c=None) for a in np.linspace(0,6.28,25)[:-1]] if g>.5 else None; efekt(k,'GRIN...',760,1290,130,'#ff8a8a',t-.8,-5)
def s14(k,t,L):
    t2=w(100)-w(95); u=S(t2-.25,t2+.12,t); fon(k,'z14',lambda q:isin(q,620,800,'#e07a1c','#f2982e',32,'#fff0a0',950)); kam(k,1.04+.04*u,620,900); r=np.random.default_rng(int(t*14)); a=-28+88*u; golge(k,440,1440,200)
    kx,ky=620,1440-.98*780; hx,hy=560+(60+130*u)*.98*1,ky+(-170+210*u)*.98
    k.c.save(); jon(k,440,1440,1.0,yaw=.35,egim=-10+22*u,aysol=(-130,0),aysag=(130,0),I=dict(kizgin=1,goz=.2,agiz=.6,bakis=(.8,.5),ter=t),sol=(150+30*u,-110+210*u),sag=(236+30*u,-150+220*u),dirsek=(1,1),ela=(180,180)); k.c.restore()
    O=(440+math.sin(math.radians(-10+22*u))*330,1440-450-math.cos(math.radians(-10+22*u))*330); h1=(O[0]+150+30*u,O[1]-110+210*u); h2=(O[0]+236+30*u,O[1]-150+220*u); an=24+86*u; k.c.save(); k.c.translate((h1[0]+h2[0])/2,(h1[1]+h2[1])/2); k.c.rotate(an); kurek(k,0,-330,0,.92); k.c.restore(); [elcik(k,h,180+an*.3,'yumruk',KADRO['jonathan'],i,1.12) for h,i in((h1,1),(h2,-1))]
    if u>.05: [k.cizgi([(620+520*math.cos(q),900+560*math.sin(q)) for q in np.linspace(-1.5,-1.5+1.7*u,14)],w_,.02,.8,ham=True,c=c_) for w_,c_ in((70,None),(46,'#ffffff'))] if 0 else None
    efekt(k,'WHOOSH!',560,270,160,'#ffffff',t-t2,-9)
def s15(k,t,L):
    t2=w(104)-w(101); u=S(.25,.62,t); g=S(t2,t2+.2,t); fon(k,'z15',lambda q:isin(q,600,860,'#120a20','#221034',30,'#c9281e',900)); z=1.25+.55*S(t2,L,t); k.c.save(); k.c.translate(600,770); k.c.scale(z,z); k.c.translate(-600,-770); tabut(k,600,800,1.0,('drakulag',dict(goz=(-.9 if g<=0 else -.2+.9*g),kir=g<=.02,agiz=.02,gul=1.2,kizgin=1,bakis=(-.5*(1-g),.1))),-.9+.9*u if t<t2 else 0,ac=-9*(1-u)); k.c.restore()
    if g>0: [k.cizgi([(600+math.cos(a)*(470-60*g),760+math.sin(a)*(600-60*g)),(600+math.cos(a)*900,760+math.sin(a)*1200)],44,.03,1,c='#c9281e') for a in np.linspace(0,6.28,29)[:-1]]
    efekt(k,'!!!',880,1230,230,'#ff3a2a',t-t2,0)
def s16(k,t,L):
    a=w(112)-w(110); d=t-a; kam(k,1.05+.05*S(a,a+.1,t),620,900); fon(k,'z16',lambda q:isin(q,560,1000,'#1f5c6b','#2a7585',30,'#e8f8ff',950)); kutu(k,-20,1130,W+20,1210,'#b8804a','#b8804a',15); kutu(k,-20,1210,W+20,1990,'#8a5a34','#6b4526',14); [k.cizgi([(0,y),(W,y)],9,.9,.9,ham=True) for y in(1420,1640)]; u=min(1,t/a); q=max(0,d); kurek(k,860-300*u-260*q,600+330*u-500*q+500*q*q,-150-60*u-300*q,1.25)
    if d>0: [k.dol([(560+math.cos(p)*(30+500*d+20*i%3),1110+math.sin(p)*(30+420*d)-12),(560+math.cos(p)*(70+640*d),1110+math.sin(p)*(70+560*d)),(560+math.cos(p)*(30+500*d)+16,1110+math.sin(p)*(30+420*d)+12)],'#ffe03a',ham=True) for i,p in enumerate(np.linspace(-3.0,-.14,11))] if d<.6 else None
    efekt(k,'CLANG!',560,380,200,'#ffe03a',d,-8)
def s17(k,t,L):
    a=w(115)-w(113)+.15; u=S(a-.3,a,t)**2; d=t-a; kam(k,1.04,620,900,dy=16*math.exp(-9*max(0,d))*Z(50*max(0,d))*(d>0)); fon(k,'mahzen',f_mahzen); mesale(k,240,560,t,1.1); isik_(k,240,560,520,.6); golge(k,700,1440,350); sandik(k,690,1440,620,290); jon(k,300,1430,.94,yaw=.4,egim=-10*S(a,a+.3,t),I=dict(kas=.9,goz=.4,agiz=.5,bakis=(.8,.5),ter=t),sol=(-210,60),sag=(180,50),dirsek=(-1,1),elt=('acik','acik'),ela=(130,-140)); k.c.save(); k.c.translate(1000,1156); k.c.rotate(62*(1-u)); kutu(k,-640,-62,10,0,'#b8804a','#7a4a26',14); [k.cizgi([(-640+i*160,-62),(-640+i*160,0)],8,.8,.8,ham=True) for i in(1,2,3)]; k.c.restore()
    if 0<d<.8: [k.c.drawCircle(690+sg*(330+240*d+50*i),1160-50*i-60*d,max(3,(60-12*i)*(1-d/.8)),k.boya('#d8d0e8',.9*(1-d/.8))) for sg in(-1,1) for i in range(3)]
    efekt(k,'SLAM!',620,330,220,'#ffe03a',d,-7)
def f_avlu(k,ak=0):
    R(k,0,0,W,H,'#f7c86a' if not ak else '#f0a070'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.45*(1-y/850)),'#e0803a' if not ak else '#b8506a',.9); daire(k,830,360,96,'#fff6c8',10)
    k.dol([(0,900),(200,660),(400,840),(620,600),(860,820),(1080,680),(1080,1262),(0,1262)],'#9a6a8a',ham=True); k.cizgi([(0,900),(200,660),(400,840),(620,600),(860,820),(1080,680)],12,.8,.8,ham=True); [k.dol([(x-60,1262),(x,1262-200-(x*53)%130),(x+60,1262)],['#3f6a5a','#2f5548'][(x//60)%2],ham=True) or k.cizgi([(x-60,1262),(x,1262-200-(x*53)%130),(x+60,1262)],9,.8,.8,ham=True) for x in range(20,1100,84)]
    tas(k,-10,300,190,1262,'#7a6f9a',3,84); k.cizgi([(190,300),(190,1262)],14,.9,.9,ham=True); [kutu(k,-10+i*78,240,38+i*78,310,'#7a6f9a',None,11) for i in range(3)]; R(k,0,1262,W,H,'#c99a5f'); k.cizgi([(0,1262),(W,1262)],12,.9,.9,ham=True); r=np.random.default_rng(6); [k.dol([(x,y),(x+44*s,y-14*s),(x+76*s,y+4*s),(x+30*s,y+18*s)],'#a87840') for x,y,s in [(r.uniform(-20,1040),1290+q*q*600,.7+q) for q in r.uniform(0,1,46)]]; [k.dol([(300+a,1262),(330+a,1262),(80+a*2.4,H),(-20+a*2.4,H)],'#a87840',.6,ham=True) for a in(0,330)]
def teker(k,x,y,r_,a):
    c=k.c; c.save(); c.translate(x,y); [ (lambda p:(p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(ww),c.drawCircle(0,0,r_-24,p)))(k.boya(cc)) for ww,cc in((48,k.mur),(27,'#8a5530'))]; [k.cizgi([(0,0),((r_-36)*math.cos(a+q),(r_-36)*math.sin(a+q))],24,.9,.9,ham=True) or k.cizgi([(0,0),((r_-36)*math.cos(a+q),(r_-36)*math.sin(a+q))],10,.9,.9,ham=True,c='#c98a4a') for q in np.linspace(0,6.283,9)[:-1]]; daire(k,0,0,34,'#8f98b0',10); c.restore()
def nota(k,x,y,s,c_): k.cizgi([(x,y),(x+4*s,y-70*s),(x+44*s,y-52*s)],16*s,.9,.5); k.cizgi([(x,y),(x+4*s,y-70*s),(x+44*s,y-52*s)],8*s,.9,.5,c=c_); k.c.save(); k.c.translate(x-12*s,y); k.c.rotate(-20); k.c.scale(1.4,1); daire(k,0,0,18*s,c_,6*s); k.c.restore()
def s18(k,t,L):
    kam(k,1.03,620,900); fon(k,'avlu',f_avlu); x=1190-560*S(0,1.5,t)-30*t; y=1360+5*Z(t*24); a=-t*5; insan(k,'cingene',x-60,y-60,.80,dict(yaw=-.2,bas=6*Z(t*5),I=dict(gul=1,agiz=.4+.3*Z(t*9),mutlu=1),sol=(-230,20-60*max(0,Z(t*7))),sag=(110,250),dirsek=(-1,-1),ela=(150,None))); insan(k,'cingene2',x+230,y-60,.80,dict(yaw=-.1,bas=-6*Z(t*5),I=dict(gul=1,agiz=.4-.3*Z(t*9)),sol=(-60,230),sag=(210,-90),dirsek=(1,1),ela=(None,180)))
    q=max(0,Z(t*7)); hx,hy=x-60-.8*230,y-60-.8*(780-20+60*q); k.cizgi([(hx,hy),(hx-60,hy-120),(hx-190,hy-130+160*q),(hx-300,hy+120*q-20)],18,.9,.1); k.cizgi([(hx,hy),(hx-60,hy-120),(hx-190,hy-130+160*q),(hx-300,hy+120*q-20)],8,.9,.1,c='#c98a4a')
    kutu(k,x-260,y-270,x+470,y-110,'#a8693a','#6b3f1f',15); [k.cizgi([(x-260,y-270+i*54),(x+470,y-270+i*54)],8,.9,.9,ham=True) for i in(1,2)]; k.cizgi([(x-260,y-170),(x-420,y-130)],24,.9,.9); [teker(k,x+q_,y-30,130,a) for q_ in(-110,320)]; [nota(k,220+i*150+20*Z(t*4+i),620-((t*120+i*110)%330),1.,['#ffe03a','#ffffff','#ff8a5c'][i%3]) for i in range(4)]; efekt(k,'CRACK!',330,430,130,'#ffffff',(t-w(119)+w(117)),-9)
def s19(k,t,L):
    kam(k,1.03,620,900); fon(k,'avlu2',f_avlu,1); x=470+58*t; t2=w(127)-w(122); g=S(t2,t2+.3,t)
    for i,(ad,px) in enumerate((('cingene',-330),('cingene2',330))): v=yuru(t+.3*i,120,1.5); golge(k,x+px,1440,140); insan(k,ad,x+px,1440,.92,dict(aysol=v['aysol'],aysag=v['aysag'],kalca=v['kalca'],yaw=.4,I=dict(kizgin=.35,goz=-.2,agiz=.2,ter=t+i),sol=(-40,130) if i else (60,170),sag=(60,170) if not i else (-60,170),dirsek=(1,1) if not i else (-1,-1)))
    y=1060+8*abs(Z(t*9.4)); sandik(k,x,y,640,250); kutu(k,x-340,y-300,x+340,y-250,'#b8804a','#7a4a26',12)
    if g>0: R(k,x-190,y-172,x+190,y-172+78*g,k.mur); g>.5 and [ (k.dol([(x+a*88-46,y-130),(x+a*88,y-150),(x+a*88+46,y-130),(x+a*88,y-108)],'#fff3e0'),k.c.drawCircle(x+a*88+14*Z(t*3),y-130,15,k.boya('#e0281e'))) for a in(-1,1)]
    efekt(k,'HEAVY!',300,330,110,'#ffffff',t-.3,-7) if t<t2 else efekt(k,'HEH HEH',x,560,120,'#ff8a8a',t-t2-.2,5)
def s20(k,t,L):
    t2=w(142)-w(133); kam(k,1.02+.05*t/L,620,900); fon(k,'holg',f_hol,1); g=S(t2-.5,t2+.1,t)
    for i,(ad,px) in enumerate((('gelin1',250),('gelin2',690),('gelin3',985))): z=min(1,yay(t,t2-.55+.18*i,1.4,6)) if t>t2-.55+.18*i else 0; z>0 and (golge(k,px,1360,110),insan(k,ad,px,1360+420*(1-z)*0,.82,dict(yaw=(.45,0,-.45)[i],bas=5*Z(t*2+i),I=dict(gul=1,kizgin=.4,goz=-.35,bakis=((.8,.2),(0,.3),(-.8,.2))[i],agiz=.02,kir=kirp(t,2.2)),sol=(-120,310) if i!=2 else (-190,120),sag=(120,310) if i!=0 else (190,120),dirsek=(1 if i!=2 else -1,-1 if i!=0 else 1),elt=('acik' if i==2 else 'yumruk','acik' if i==0 else 'yumruk'),ela=(120 if i==2 else None,-120 if i==0 else None))))
    jon(k,490,1520,.98,yaw=.7*Z(t*2.6)*(1-g),bas=3*Z(t*3),I=dict(kas=.4+.5*g,goz=0+.4*g,agiz=.05+.35*g,bakis=(.9*Z(t*2.6)*(1-g),-.2),ter=t if g>.3 else 0),sol=(-100,300-160*g),sag=(100,300-160*g),dirsek=(1,-1)); t<t2-.6 and etiket(k,610,300,'ALONE',None,100,min(1.06,yay(t,w(136)-w(133),2.4,8)),-3); efekt(k,'ALMOST...',620,250,110,'#ff9ab8',t-t2-.05,-5)
def f_asagi(k):
    "duvardan asagi bakis: derinlik"
    R(k,0,0,W,H,'#3f7a5a'); cx,cy=640,1080; r=np.random.default_rng(4); [k.c.drawCircle(cx+q*math.cos(a),cy+q*math.sin(a)*1.2,18,k.boya(k.mur)) or k.c.drawCircle(cx+q*math.cos(a),cy+q*math.sin(a)*1.2,13,k.boya(['#5f9a6a','#4f8a5a','#78b07a'][i%3])) for i,(q,a) in enumerate(zip(r.uniform(20,420,260),r.uniform(0,6.28,260)))]; k.cizgi([(300,1020),(480,1100),(640,1060),(820,1150),(1000,1100)],52,.9,.9); k.cizgi([(300,1020),(480,1100),(640,1060),(820,1150),(1000,1100)],34,.9,.9,c='#6fc3e8')
    P=[(0,0),(W,0),(W,300),(860,1000),(420,1000),(0,300)]; k.kes(yol([(-10,-10),(W+10,-10),(W+10,H),(W+10,1500),(850,1000),(430,1000),(-10,1500),(-10,H)])); R(k,0,0,W,H,'#8a80aa')
    for i in range(16): u=(i/15)**1.9; y=1000-1010*u; k.cizgi([(430-440*u*1.1,y),(850+440*u*1.1,y)],4+11*u,.9,.9,ham=True,c='#3a3258'); 
    for i in range(16): u0,u1=(i/15)**1.9,((i+1)/15)**1.9; [k.cizgi([(640+(j-(i%2)*.5)*(70+160*u0),1000-1010*u0),(640+(j-(i%2)*.5)*(70+160*u1),1000-1010*u1)],4+9*u0,.9,.9,ham=True,c='#3a3258') for j in range(-4,6)]
    k.bit(); [k.dol([(640+a*210,1000),(640+a*(W),1510),(640+a*W,-10),(640+a*640,-10)],'#5a5080',.55,ham=True) for a in(-1,1)] if 0 else None; k.cizgi([(-10,1500),(430,1000),(850,1000),(W+10,1500)],16,.9,.9,ham=True); k.nokta((0,0,W,1000),26,lambda x,y:max(0,.42*(y/1000-.35)),'#2a2348',.9)
def s21(k,t,L):
    z=1.0+.25*S(0,L,t); k.c.translate(640,1050); k.c.scale(z,z); k.c.translate(-640,-1050); fon(k,'asagi',f_asagi); [elcik(k,(x,300+4*Z(t*20)),0,'yumruk',KADRO['jonathan'],a,2.3) or kutu(k,x-70,150,x+70,290,'#6b4a34','#432c1e',14) for x,a in((420,1),(860,-1))]; efekt(k,'WOOOO!',640,620,140,'#ffffff',t-.2,-6)
def s22(k,t,L):
    t2=w(154)-w(150); kam(k,1.14-.04*t/L,560,1000,dy=-70*t/L); fon(k,'duvar2',f_duvar,12); tirman(k,690,1150+230*t/L,.92,t,I=dict(kizgin=.5,kas=.2,goz=-.1,agiz=.1,bakis=(-.4,.9),ter=t)); kese_=[(560,0)]; efekt(k,'ALL THE WAY!',600,300,100,'#ffe03a',t-t2,-6); [k.cizgi([(250-60*i,700+90*i),(330-60*i,690+90*i),(300-60*i,712+90*i)],10,.1,.1,c='#ffffff') for i in range(3)]
def ok_tabela(k,x,y,s_,c_,yon,ac=0): 
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); w_=max(180,len(s_)*20); P=[(-w_,-62),(w_-40,-62),(w_+40,0),(w_-40,62),(-w_,62)]; P=[(yon*a,b_) for a,b_ in P]; k.dol(P,c_,ham=True); k.cizgi(P+[P[0]],14,.9,.9,ham=True); k.yaz(s_,-yon*16,0,50,'#ffffff',10); c.restore()
def s23(k,t,L):
    kam(k,1.03,620,900); fon(k,'holg',f_hol,1); kutu(k,805,500,845,1440,'#8a5530','#5f3a1c',12); z=min(1.05,yay(t,.05,2,8)); ok_tabela(k,830,560,'3 VAMPIRES','#a8183a',1,-3+2*Z(t*6)); ok_tabela(k,830,740,'THE WALL','#2f7f86',-1,3); golge(k,370,1440,170); g=t>w(162)-w(159); jon(k,360,1440,.96,yaw=.45 if not g else -.45,I=dict(kas=.6,goz=.1 if not g else -.4,gul=.6*g,agiz=.1+.1*g,bakis=(.8,-.6) if not g else (-.8,0),ter=t),sol=(-120,310) if not g else (-215,110),sag=(90,150),dirsek=(1 if not g else -1,-1),elt=('yumruk','isaret' if 0 else 'yumruk'),aysol=(-62,0),aysag=(62,0))
def s24(k,t,L):
    kam(k,1.05+.15*t/L,700,800); fon(k,'duvar',f_duvar); tirman(k,700,1330,1.1,t*.4,yaw=0,bas=0,I=dict(kas=1,goz=.2,agiz=.25,gul=.4,bakis=(0,0),ter=t)); efekt(k,'?',330,420,320,'#ffe03a',t-.1,-12)
SB=[(s1,0),(s2,w(10)),(s3,w(16)),(s4,w(25)),(s5,w(36)),(s6,w(42)),(s7,w(47)),(s8,w(51)),(s9,w(59)),(s10,w(68)),(s11,w(72)),(s12,w(84)),(s13,w(90)),(s14,w(95)),(s15,w(101)),(s16,w(110)),(s17,w(113)),(s18,w(117)),(s19,w(122)),(s20,w(133)),(s21,w(144)),(s22,w(150)),(s23,w(159)),(s24,w(166))]; SB=[(f,max(0,a-.06)) for f,a in SB]
A.HT=17.0/A.SURE
if __name__=='__main__': calis(SB)
