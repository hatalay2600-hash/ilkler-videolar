import sys,os,json,subprocess,cv2,glob
from mekan2 import *
KW=json.load(open('kelime.json')); SURE=KW[-1][2]+.35; F=24; PC=KADRO['percy']
def bs(s,n=0):
    L=[KW[i][1] for i in range(len(KW)) if ' '.join(q[0] for q in KW[i:i+len(s.split())])==s]; return L[n]
FON={}
def fon(k,ad,f,*a,dx=0):
    if ad not in FON: q=Kagit(2); f(q,*a); FON[ad]=q.y.makeImageSnapshot()
    k.c.save(); k.c.scale(.5,.5); k.c.drawImage(FON[ad],dx*2,0); k.c.restore()
def kam(k,z,cx=540,cy=900,dx=0,dy=0,ac=0): k.c.translate(cx+dx,cy+dy); k.c.rotate(ac); k.c.scale(z,z); k.c.translate(-cx,-cy)
kirp=lambda t,*L:any(a<=t<a+.12 for a in L)
def golge(k,x,y,w): k.c.save(); k.c.translate(x,y); k.c.scale(1,.16); k.c.drawCircle(0,0,w,k.boya(k.mur,.45)); k.c.restore()
# ---- sahneler: (k, tc, L)
def s_sok(k,t,L):
    kam(k,1.03+.02*t/L); fon(k,'z1',lambda q:(EK.zemin(q),EK.makine(q))); a=S(1.75,2.05,t); k.c.save(); k.c.translate(70*a,0); lamba(k,905,505,1,t); el_=yay(t,.02,1.3,6); sk=min(1.2,yay(t,.62)); q=int(t*12)
    bk=S(1.8,1.95,t); by=(.7)*(1-bk); bx=.75*(1-bk)+(-.8 if 2.7<t<3.75 else .6 if 1.9<t<2.6 else -.7)*bk
    I=dict(kas=.05+.95*sk-.45*bk,goz=max(-.9,-.8+1.75*sk-.9*bk),agiz=max(.02,.02+.98*sk*(1-.75*bk)+.2*bk*max(0,math.sin(t*11))),bakis=(bx,by),sok=sk*(1-.4*bk),ter=t if t>.9 else 0,kir=kirp(t,1.8,3.7))
    EK.govde(k,t) if 0 else gvd(k,t); EK.boyun(k); k.c.save(); n=math.sin(t*2.1)*1.2+(.5*math.sin(q*2.6) if .8<t<1.7 else 0)+5*bk*(-1 if bx<0 else 1)*S(1.9,2.1,t); k.c.translate(575,1150); k.c.rotate(n); k.c.translate(-575,-1150); bas(k,PC,I,.25*bx*bk); k.c.restore()
    k.c.save(); k.c.translate(868,1400+430*(1-el_)+6*math.sin(t*3)); k.c.scale(-1,1); el(k,0,0,-9+12*(1-el_)+1.3*math.sin(q*2.1),1.02,1.2+t*.9); k.c.restore(); k.c.restore()
    if t<1.8: efekt(k,'ŞLAP!',250,330,128,'#ffb347',t-.62,-10)
    for i,(s_,t0,y) in enumerate((('soba',bs('soba')-.12,330),('ateş',bs('ateş.')-.12,700))):
        z=min(1.08,yay(t,t0,2.6,8)); 
        if z>.05:
            k.c.save(); k.c.translate(222,y); k.c.rotate((-4,3)[i]); k.c.scale(z,z); k.dol([(-148,-158),(168,-158),(168,178),(-148,178)],k.mur,ham=True); kutu(k,-160,-170,156,166,('#9ad6e8','#ffd98a')[i],None,14)
            if i==0: kutu(k,-80,-50,80,110,'#4a4a55','#2e2e38',11); kutu(k,-50,-10,50,60,'#ff9a3c',None,9); [k.cizgi([(q,-6),(q,56)],7,.9,.9,ham=True) for q in(-20,14)]; kutu(k,-20,-150,20,-50,'#5b5b66',None,9); [k.cizgi([(q,110),(q,140)],14,.9,.9,ham=True) for q in(-60,60)]
            else: al=[(-70,110),(-90,30),(-50,-30),(-44,20),(-10,-120+10*math.sin(t*16)),(30,-20),(56,-60),(88,30),(66,110),(0,134)]; k.dol(al,'#e0501d'); k.cizgi(al,11,kapali=True); k.dol([(-36,110),(-40,50),(0,-20),(36,46),(34,110),(0,124)],'#ffd54a')
            u=S(t0+.22,t0+.38,t); u>0 and [k.cizgi([(-130,-130*g),(-130+260*u,-130*g+260*u*g)],w,.7,.5,c=c,ham=True) for w,c in((46,None),(28,'#d3291f')) for g in(1,-1)]; k.c.restore()
def gvd(k,t,*A):
    O=[(60,1960),(70,1640),(110,1440),(210,1330),(390,1250),(470,1200),(690,1200),(780,1250),(960,1330),(1045,1440),(1080,1640),(1090,1960)]; EK.govde(k,-9,*A)
def s_sokak(k,t,L):
    kam(k,1.05+.05*t/L,640,900); fon(k,'sokak',f_sokak)
    for j,(x,y) in enumerate(((447,290),(932,215))):
        for i in range(4): u=(t*.45+i*.25+j*.1)%1; r=26+46*u; X,Y=x+120*u+14*math.sin(u*6+i),y-210*u; a=1-u; k.c.drawCircle(X,Y,r+6,k.boya(k.mur,a)); k.c.drawCircle(X,Y,r,k.boya('#fff4e0',a)); 
    golge(k,330+t*330,1530,300); araba(k,330+t*330,1500,t); w=yuru(t,120,1.5); insan(k,'baska',1010-t*70,1385,.42,dict(**{q:w[q] for q in('aysol','aysag','kalca')},yon=-1,yaw=.6,sol=(-90+110*math.sin(6.28*w['f']),300),sag=(90-110*math.sin(6.28*w['f']),300),dirsek=(1,1),I=dict(gul=.4)))
    etiket(k,640,250,'1945','AMERİKA',110,min(1.08,yay(t,.12,2.6,8)))
def tup(k,u): 
    c=k.c; c.translate(float(u[0][0]),float(u[0][1])-52); c.rotate(-8); kutu(k,-24,-14,24,24,'#39454c',None,8); P=[(-34,-14),(-40,-70),(-24,-118),(0,-130),(24,-118),(40,-70),(34,-14)]; k.dol(P,'#ffe27a'); k.dol([(-14,-20),(-16,-70),(0,-96),(16,-70),(14,-20)],'#e0651d'); k.cizgi(P,10,kapali=True); k.cizgi([(-22,-50),(-22,-86)],8,.2,.2,c='#ffffff')
def konsol(k,x,y,t,s=1.): k.c.save(); k.c.translate(x,y); k.c.scale(s,s); kutu(k,-210,-620,210,0,'#5b6b72','#3a474e',14); lamba(k,0,-400,.82,t); [daire(k,-90+90*i,-170,36,'#f7efd8',7) for i in range(3)]; [k.cizgi([(-90+90*i,-170),(-90+90*i+24*math.cos(-1.2+.5*math.sin(t*5+i)),-170+24*math.sin(-1.2+.5*math.sin(t*5+i)))],6,.9,.3,c='#d3291f',ham=True) for i in range(3)]; [daire(k,-120+60*i,-90,14,['#ff5a3c','#ffd54a','#6fe08a','#ff5a3c','#ffd54a'][(i+int(t*4))%5],4) for i in range(5)]; [k.cizgi([(-150,-46+16*i),(150,-46+16*i)],6,.8,.8,ham=True) for i in range(2)]; k.c.restore()
def s_lab(k,t,L):
    kam(k,1.10-.05*t/L,700,900); fon(k,'lab',f_lab); konsol(k,255,1300,t,.98)
    insan(k,'arkadas',985,1330,.60,dict(yon=-1,yaw=.4,sag=(150,250),sol=(60,300),I=dict(gul=.2,bakis=(.3,.9),kir=kirp(t,1.1)),bas=6)); d=1.35; u=S(0,d,t); x=1150-440*u; yr=1-S(d-.25,d,t); w=yuru(t,135*yr,1.75)
    P=dict(yon=-1,yaw=.55 if t<1.5 else -.15,I=dict(gul=.7,goz=-.6,bakis=(0,.05) if t>1.6 else (.6,.2),kir=kirp(t,1.55),agiz=0),egim=3*yr)
    if yr>.05: P.update({q:w[q] for q in('aysol','aysag','kalca')}); P.update(aysol=(w['aysol'][0]-20*(1-yr),*w['aysol'][1:]))
    kl=S(1.35,1.7,t); P.update(sag=(110+70*kl,290-250*kl),sol=(-95+90*yr*math.sin(6.28*w['f']),315),dirsek=(1,-1 if kl<.4 else 1),elt=('yumruk','yumruk'),ela=(None,180)); golge(k,x,1420,150); insan(k,'percy',x,1420,.88,P,{1:tup}); 
    etiket(k,650,270,'PERCY SPENCER','MÜHENDİS',74,min(1.08,yay(t,.15,2.6,8)))
def s_soru(k,t,L):
    kam(k,1.0+.10*t/L,650,800); fon(k,'z4',lambda q:isin(q,680,760,'#7d1a4a','#a8285e',30,'#ffb0d0',900)); k.c.save(); k.c.translate(690,1010+10*math.sin(t*4)); k.c.scale(-1,1); el(k,0,0,-6+1.5*math.sin(t*5),1.62,1.6+t*1.6); k.c.restore()
    [efekt(k,'?',x,y,b,'#ffe03a',t-a,r) for x,y,b,a,r in((250,360,300,.05,-14),(930,300,210,.3,12),(170,760,190,.5,-20))]
def s_baska(k,t,L):
    kam(k,1.05); fon(k,'kor',f_koridor); g=S(1.72,1.95,t); x=690+360*S(1.8,2.6,t)*1.1; q=math.sin(t*17); w=yuru(t,130*g,1.8); golge(k,x,1430,150)
    P=dict(yaw=-.35+.9*g,egim=14*(1-g),kalca=(-14*(1-g),14),bas=10*(1-g),I=dict(kizgin=1-g,goz=-.6,bakis=(-.2,.95) if g<.5 else (.7,0),agiz=.18*(1-g),gul=.5*g),sol=(-90,330),sag=(100+20*q*(1-g),420-0*g-80*g),dirsek=(1,-1),ela=(None,20))
    if g>.3: P.update({v:w[v] for v in('aysol','aysag','kalca')})
    def bez(k,u): u[0][0]+=0; X,Y=map(float,u[0]); D=[(X-50,Y+20),(X-66,Y+70),(X-30,Y+100),(X+4,Y+84),(X+40,Y+104),(X+60,Y+50),(X+40,Y+10)]; k.dol(D,'#ffffff'); k.dol([(X-20,Y+50),(X+10,Y+40),(X+20,Y+80),(X-10,Y+90)],'#6a3417'); k.cizgi(D,9,kapali=True)
    insan(k,'baska',x,1430,.92,P,{1:bez}); 
    if g<.4: X,Y=x+34,1072; D=[(X-26,Y-30),(X+26,Y-34),(X+34,Y+20),(X+20,Y+60),(X+10,Y+26),(X-6,Y+80),(X-16,Y+30),(X-32,Y+20)]; k.dol(D,'#5a2c14'); k.cizgi(D,8,kapali=True); efekt(k,'FIŞ FIŞ',330,470,104,'#bfeaff',t-.35,-10)
def s_cocuk(k,t,L):
    fon(k,'kosu',f_kosu); r=np.random.default_rng(int(t*12)); [k.cizgi([(x,y),(x+w,y)],b,.05,.05,c='#fff0d0',ham=True) for x,y,w,b in [(r.uniform(-200,900),r.uniform(180,1320),r.uniform(200,520),r.uniform(5,16)) for _ in range(16)]]
    [k.cizgi([((x-t*1700)%1500-200,1450+i*90),((x-t*1700)%1500,1450+i*90)],14,.2,.2,c='#4f2e18',ham=True) for i,x in enumerate((100,700,400,1100,900))]
    w=yuru(t,190,2.7,1); x=420+300*S(0,.9,t)+20*math.sin(t*3); golge(k,x,1455,170); a=math.sin(6.28*w['f'])
    def tb(k,u): torba(k,float(u[0][0])+4,float(u[0][1])-128,.95,1,8*a)
    insan(k,'cocuk',x,1450+w['kalca'][1]*0,1.12,dict(aysol=w['aysol'],aysag=w['aysag'],kalca=(0,w['kalca'][1]-26),egim=15,yaw=.55,bas=-6,I=dict(gul=1,agiz=.45+.2*a,goz=0,kas=.4,bakis=(.5,0)),sol=(-120+90*a,300),sag=(190,170),dirsek=(1,1),ela=(None,180)),{1:tb}); r=np.random.default_rng(5); [tane(k,x-60-((t*420+i*70)%560),930+60*math.sin(i*2+t*9)+((t*420+i*70)%560)**2/900,1.3,t*9+i) for i in range(8)]
    efekt(k,'KOŞ!',800,330,150,'#ffe03a',t-.2,8)
def s_misir(k,t,L):
    p0=bs('mısırlar')-bs('Lambanın')-.05; kam(k,1.02+.03*S(p0,p0+.3,t),600,900); fon(k,'lab1',f_lab,1); konsol(k,250,1330,t,1.12); u=t-p0; sk=min(1.15,yay(t,p0+.1)); uz=S(0,.55,t); q=int(t*12); X,Y=760,1980
    [dalga(k,250,832,190+((t*330+i*110)%440),-.75,.55,11,'#fff3a0',12,18) for i in range(4)] if t>.3 else None
    def tb(k,uu): torba(k,float(uu[0][0])-6,float(uu[0][1])-126+(3*math.sin(t*60) if u>-.3 else 0),1.,-1,-10)
    insan(k,'percy',X,Y,1.5,dict(yon=-1,yaw=.45,egim=6+4*math.sin(t*2)-10*max(0,sk),I=dict(goz=-.5+1.2*sk,kas=.1+.9*sk,agiz=max(.02,.75*sk),gul=.6+.4*sk,bakis=(.9,.5),sok=sk*.8,kir=kirp(t,.2)),sag=(70+140*uz,270-40*uz),sol=(-110,300-190*min(1,sk)),dirsek=(1,1),ela=(None if sk<.3 else 200,180),elt=('saskin' if sk>.3 else 'yumruk','yumruk')),{1:tb})
    if u>0:
        r=np.random.default_rng(8); bx,by=420,1180
        for i in range(70):
            t0=i*.028+r.uniform(0,.03); a=r.uniform(-2.9,-.25); v=r.uniform(700,1500); d=u-t0; s_=r.uniform(.9,1.7)
            if d>0: x,y=bx+v*math.cos(a)*d,by+v*math.sin(a)*d+900*d*d; y<1980 and misir(k,x,y,s_,a+d*r.uniform(-9,9))
        [efekt(k,s,x,y,b,c,u-a,r_) for s,x,y,b,c,a,r_ in(('PAT!',760,300,150,'#ffe03a',.05,-9),('PIT!',220,430,110,'#ff8a5c',.35,8),('PAT!',900,480,110,'#bfeaff',.6,12))]
def caydanlik(k,x,y,s,t,tit=0):
    c=k.c; c.save(); c.translate(x+tit*3*math.sin(t*70),y); c.scale(s,s); G=[(-110,-20),(-120,-90),(-84,-160),(0,-176),(84,-160),(120,-90),(110,-20),(0,0)]; k.dol([(100,-60),(160,-90),(190,-170),(214,-160),(196,-70),(110,-20)],'#a9331f'); k.cizgi([(100,-60),(160,-90),(190,-170),(214,-160),(196,-70),(110,-20)],10,kapali=True); k.cizgi([(-104,-130),(-190,-120),(-180,-40),(-108,-40)],26,.9,.9); k.cizgi([(-104,-130),(-190,-120),(-180,-40),(-108,-40)],10,.9,.9,c='#e0603f'); k.dol(G,'#d3432b'); k.kes(G); k.dol([(30,-190),(140,-190),(140,20),(20,20),(56,-80)],'#96281a'); k.cizgi([(-84,-50),(-88,-100),(-60,-140)],15,.1,.1,c='#ffb09a'); k.bit(); k.cizgi(G,13,kapali=True); k.c.save(); k.c.translate(0,-168); k.c.scale(1,.28); daire(k,0,0,86,'#3a1410',12); k.c.restore(); c.restore()
def s_yumurta(k,t,L):
    e0=bs('iyice')-bs('Sonra'); u=S(e0-.7,e0+.5,t); kam(k,1.04+.12*S(e0,L,t),660,820); fon(k,'lab2',f_lab,2); insan(k,'percy',585,1385,.80,dict(yaw=.5,I=dict(kas=.25+.4*u,goz=-.4+.3*u,bakis=(.6,.5),kir=kirp(t,.8,2.4),gul=.3),sol=(-60,330),sag=(130,190),dirsek=(1,1),ela=(None,None),elt=('yumruk','isaret'))); 
    k.cizgi([(690,1010),(690,380),(760,380)],26,.9,.9,ham=True); k.cizgi([(690,1010),(690,380),(760,380)],12,.9,.9,c='#8f9aa0',ham=True); lamba(k,770,500,.55,t); [dalga(k,770,500,125+((t*260+i*70)%210),1.1,2.05,9,'#fff3a0',9,12) for i in range(3)]
    ho=S(.35,.8,t); yk=1-S(.95,1.2,t)
    insan(k,'arkadas',1010-50*u,1385,.86,dict(yon=-1,yaw=.5,egim=6+27*u,kalca=(-30*u,14*u),bas=6*u,I=dict(kas=.3+.5*u,goz=-.6+.7*u,bakis=(.8,.8),gul=.2,kir=kirp(t,1.5)),sag=(150,260+20*u),sol=(10,330),dirsek=(1,-1)),{} )
    tezgah(k,470,1100,1010,1420); caydanlik(k,765,1012,.9,t,S(e0,L,t))
    if t<1.25: y=560+330*S(.45,1.15,t)*1.0 if 0 else 640+240*S(.55,1.1,t); X=765; P=[(X-34,y+14),(X-28,y-26),(X,y-52),(X+28,y-26),(X+34,y+14),(X,y+44)]; k.dol(P,'#fff4e0'); k.dol([(X+6,y-44),(X+28,y-26),(X+34,y+14),(X,y+44),(X+14,y)],'#e8c9a0'); k.cizgi(P,10,kapali=True)
    if t>e0: efekt(k,'TIK TIK',330,520,100,'#ffe03a',t-e0,-8); [k.cizgi([(765+a*70,830),(765+a*95,790-10*math.sin(t*30))],9,.6,.1) for a in(-1,0,1)]
def s_patla(k,t,L):
    kam(k,1+.10*math.exp(-5*t),540,850); fon(k,'z9',lambda q:isin(q,540,820,'#e0501d','#ff8a2e',34,'#ffe27a',1000)); D=KADRO['arkadas']; sk=min(1.2,yay(t,0,2.4,5)); n=3*math.sin(t*9)*math.exp(-1.5*t); q=S(.75,1.0,t)
    k.c.save(); k.c.translate(590,1010); k.c.scale(1.02,1.02); k.c.translate(-562,-960); gvd(k,t,0,('#2f7d5b','#1c4f39','#e8e0cc')); EK.boyun(k); k.c.translate(575,1150); k.c.rotate(n-5*(1-sk)); k.c.translate(-575,-1150); bas(k,D,dict(kir=q>.5 and int(t*6)%4!=0,goz=.9,kas=1,agiz=.75*(1-q)+.05,bakis=(0,0)),0)
    # yumurta: yuzde sari-beyaz leke, akar
    a=S(.25,1.6,t); Y=[(330,640),(380,560),(470,600),(560,520),(660,590),(760,560),(800,660),(770,760),(790,860+70*a),(752,900+130*a),(716,850),(690,800),(640,830),(610,960+120*a),(566,980+160*a),(540,930),(520,830),(460,800),(420,880+90*a),(390,960+110*a),(362,900),(352,780)]; z=min(1.05,yay(t,.0,3,8)); Y=[(562+(x-562)*z,730+(y-730)*z) for x,y in Y]; k.dol(Y,'#fffdf2'); k.kes(Y); k.dol([(x+26,y+22) for x,y in Y],'#e3e6ea',.0+.0); k.bit(); k.cizgi(Y,13,kapali=True)
    M=[(470,640),(540,590),(640,610),(690,680),(660,750),(600,770+90*a),(570,840+110*a),(540,770),(470,740)]; M=[(562+(x-562)*z,730+(y-730)*z) for x,y in M]; k.dol(M,'#ffb81e'); k.cizgi(M,11,kapali=True); k.cizgi([(500,650),(550,622),(610,632)],14,.1,.1,c='#fff0b0')
    [ (k.c.drawCircle(x+dx,y,30,k.boya('#fffdf5')),daire(k,x+dx,y,34,'#fffdf5',8),k.c.drawCircle(x+dx,y+4,12,k.boya(k.mur))) for x,y,dx in((452,775,0),(672,775,0)) ] if not(q>.5 and int(t*6)%4==1) else [k.cizgi([(x-40,772),(x,786),(x+40,772)],15,.3,.3) for x in(452,672)]
    k.c.restore(); r=np.random.default_rng(3)
    for i in range(34):
        an=r.uniform(0,6.28); v=r.uniform(600,1500); d=t; x,y=590+v*math.cos(an)*d,760+v*math.sin(an)*d*1.1+500*d*d; rr=r.uniform(14,40)
        if i%3==0: k.dol([(x-rr,y),(x,y-rr),(x+rr*.8,y+rr*.7)],'#fff4e0',ham=True); k.cizgi([(x-rr,y),(x,y-rr),(x+rr*.8,y+rr*.7),(x-rr,y)],8,.9,.9,ham=True)
        else: daire(k,x,y,rr*.8,'#ffb81e' if i%3==1 else '#fffdf2',6)
    efekt(k,'BUM!',560,250,230,'#ffe03a',t-.02,-7)
def s_dalga(k,t,L):
    kam(k,1.02+.04*t/L); fon(k,'z10',lambda q:isin(q,300,560,'#101c3f','#1c2f66',28,'#5a7fd6',1200)); [dalga(k,300,560,230+((t*300+i*150)%1200),-1.5,1.9,20-.5*i,['#fff3a0','#8ff0e0'][i%2],24,44) for i in range(8)]; lamba(k,300,560,1.05,t); golge(k,800,1440,170); q=math.sin(t*3)
    insan(k,'percy',800,1440,.92,dict(yon=-1,yaw=.4,I=dict(kizgin=.4,goz=-.8+.2*q,bakis=(.8*q,.1),kir=kirp(t,1.3)),sag=(150+30*q,90),sol=(-90,320),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,170),bas=3*q)); etiket(k,765,270,'GÖRÜNMEZ','AMA ISITIYOR',74,min(1.08,yay(t,bs('görünmeyen')-bs('Lambadan'),2.6,8)))
def damla(k,x,y,s,t,i,isi):
    j=isi*9; x+=j*math.sin(t*37+i*2); y+=j*math.cos(t*41+i*3); c=k.c; c.save(); c.translate(x,y); c.rotate(math.sin(t*(6+14*isi)+i)*16*(.3+isi)); c.scale(s,s); P=[(0,-62),(30,-14),(42,22),(26,52),(0,60),(-26,52),(-42,22),(-30,-14)]; kr=tuple(int(a+(b-a)*isi) for a,b in((111,255),(195,110),(224,70))); k.dol(P,'#%02x%02x%02x'%kr); k.kes(P); k.dol([(10,-60),(50,0),(50,70),(0,70),(24,30)],k.mur,.18); k.bit(); k.cizgi(P,9,kapali=True); k.cizgi([(-22,10),(-16,-14)],8,.2,.2,c='#ffffff')
    [(c.drawCircle(e,8,10,k.boya('#ffffff')),c.drawCircle(e+2,10,5.5,k.boya(k.mur))) for e in(-13,13)]; m=4+12*isi; k.dol([(-10,28),(10,28),(7,28+m),(-7,28+m)],k.mur); c.restore()
def s_su(k,t,L):
    kam(k,1.0+.04*t/L,560,800); fon(k,'z11',lambda q:(isin(q,560,760,'#1f6b5c','#2a8570',30,'#a8f0c8',1000))); isi=S(.9,L-.5,t)
    R(k,0,1150,W,H,'#c9462c'); [R(k,x,1150,x+70,H,'#e8dcc0') for x in range(-20,1100,140)]; [k.c.drawRect(skia.Rect(0,y,W,y+70),k.boya('#7d1218',.35)) for y in range(1150,1920,140)]; k.cizgi([(0,1150),(W,1150)],13,.9,.9,ham=True); golge(k,700,1215,400)
    T=[(380,1180),(1060,1180),(960,1260),(480,1260)]; k.dol([(330,1130),(560,1080),(880,1080),(1080,1130),(1010,1210),(400,1210)],'#fffdf5'); k.cizgi([(330,1130),(560,1080),(880,1080),(1080,1130),(1010,1210),(400,1210)],13,kapali=True)
    G=[(470,1120),(480,960),(600,870),(780,870),(910,950),(930,1100),(800,1160),(600,1160)]; k.dol(G,'#d9822b'); k.kes(G); k.dol([(740,850),(960,850),(960,1200),(720,1200),(800,1020)],'#a3561a'); k.cizgi([(540,980),(620,920),(700,912)],18,.1,.1,c='#ffd08a'); k.bit(); k.cizgi(G,14,kapali=True); B=[(880,1010),(980,940),(1030,900),(1060,930),(1010,980),(930,1070)]; k.dol(B,'#c9722b'); k.cizgi(B,12,kapali=True); daire(k,1046,896,24,'#fff4e0',8); daire(k,1066,926,22,'#fff4e0',8)
    [dalga(k,1080,120,240+((t*330+i*150)%1050),1.7,2.75,15,'#fff3a0',18,24) for i in range(6)]
    # buyutec
    k.c.save(); mx,my=440,640; k.cizgi([(mx+150,my+190),(mx+290,my+380)],58,.9,.9,ham=True); k.cizgi([(mx+150,my+190),(mx+286,my+374)],34,.9,.9,c='#c9462c',ham=True); k.c.drawCircle(mx,my,300,k.boya(k.mur)); k.c.drawCircle(mx,my,284,k.boya('#e8d8a0')); k.c.drawCircle(mx,my,262,k.boya(k.mur)); p=skia.Path(); p.addCircle(mx,my,254); k.kes(p); R(k,0,0,W,H,'#f0b46a'); k.nokta((mx-260,my-260,mx+260,my+260),30,lambda x,y:.25,'#d98a3a'); [dalga(k,1080,120,560+((t*330+i*120)%700),1.7,2.75,12,'#fff3a0',16,24) for i in range(6)]
    [damla(k,mx+dx,my+dy,1.12,t,i,isi) for i,(dx,dy) in enumerate(((-150,-90),(0,-150),(150,-80),(-70,20),(90,40),(-170,110),(0,150),(170,140)))]; k.bit(); k.cizgi([(mx-190,my-90),(mx-120,my-180),(mx-40,my-216)],20,.1,.1,c='#ffffff'); k.c.restore()
    # termometre
    x=960; kutu(k,x-34,330,x+34,760,'#ffffff',None,12); daire(k,x,790,62,'#d3291f',11); R(k,x-14,740-360*isi,x+14,770,'#d3291f'); [k.cizgi([(x+10,380+60*i),(x+30,380+60*i)],7,.9,.9,ham=True) for i in range(6)]; isi>.55 and [k.cizgi([(620+90*i+12*math.sin(t*6+i),840-60*S(.55,1,isi)),(600+90*i,790-60*isi),(626+90*i,740-60*isi)],15,.1,.1,c='#ffffff') for i in range(3)]
def s_kutu(k,t,L):
    kam(k,1.05-.03*t/L,560,850); fon(k,'lab',f_lab); x0,y0,x1,y1=130,380,720,930; kp=S(.0,.5,t); [k.cizgi([(q,930),(q,1330)],30,.9,.9,ham=True) for q in(180,670)]; R(k,x0,y0,x1,y1,'#1c2b4a'); k.nokta((x0,y0,x1,y1),24,lambda x,y:.28,'#35508a')
    # sekerek giden isin
    vx,vy=520,410; n=int(min(t,9)*60)
    for j in range(3):
        P=[]; 
        for i in range(0,34): s_=max(0,t*1.9-.0-i*.018)+j*1.7; px=(s_*vx)%(2*(x1-x0-70)); py=(s_*vy)%(2*(y1-y0-70)); a,b=x1-x0-70,y1-y0-70; P.append((x0+35+(px if px<a else 2*a-px),y0+35+(py if py<b else 2*b-py)))
        q=np.array(P); q=q+np.stack([0*q[:,0],10*np.sin(np.arange(len(q))*1.3+t*20)],1); t>.25+.1*j and (k.cizgi(q,28,.2,.05,ham=True),k.cizgi(q,15,.2,.05,c=['#fff3a0','#8ff0e0','#ffb0d0'][j],ham=True))
    c=k.c; kase(k,425,905,1.15,1); [kutu(k,*b,'#b9c4c9','#7f8d94',12) for b in((x0-34,y0-34,x1+34,y0),(x0-34,y1,x1+34,y1+34),(x0-34,y0-34,x0,y1+34),(x1,y0-34,x1+34,y1+34))]; [daire(k,a,b,12,'#5b6b72',4) for a in(x0-17,x1+17) for b in(y0-17,(y0+y1)/2,y1+17)]; ly=y0-110-420*(1-kp); lamba(k,425,ly,.52,t); kutu(k,385,ly+88,465,ly+118,'#39454c',None,10)
    q=math.sin(t*9); golge(k,880,1440,160)
    def anahtar(k,u): X,Y=map(float,u[0]); c.save(); c.translate(X,Y+26); c.rotate(-60+22*q); k.cizgi([(0,30),(0,-120)],34,.9,.9,ham=True); k.cizgi([(0,30),(0,-116)],17,.9,.9,c='#cfd8da',ham=True); p=k.boya(k.mur); k.dol([(-36,-120),(-30,-170),(-14,-176),(-12,-146),(12,-146),(14,-176),(30,-170),(36,-120),(0,-100)],'#cfd8da',ham=True); k.cizgi([(-36,-120),(-30,-170),(-14,-176),(-12,-146),(12,-146),(14,-176),(30,-170),(36,-120),(0,-100),(-36,-120)],9,.9,.9,ham=True); c.restore()
    insan(k,'percy',890,1440,.92,dict(yon=-1,yaw=.55,egim=6+2*q,I=dict(kizgin=.5,goz=-.6,bakis=(.8,-.1),gul=.4,kir=kirp(t,1.7)),sag=(185,120+22*q),sol=(120,240),dirsek=(1,1),ela=(None,90)),{1:anahtar}); efekt(k,'TAK!',860,330,130,'#ffe03a',t-.5,9)
def s_dev(k,t,L):
    k0=bs('üç')-bs('İlk'); kam(k,1.06-.05*S(0,1,t),700,900); fon(k,'z13',lambda q:(isin(q,700,700,'#c9462c','#e0603f',32,'#ffd98a',1000),R(q,0,1420,W,H,'#6b2a1a'),q.cizgi([(0,1420),(W,1420)],13,.9,.9,ham=True),q.nokta((0,1420,W,H),24,lambda x,y:.36*max(0,(y-1440)/470),'#3a130a'))); d=min(1.02,1-(1-S(0,.42,t))); y=1440-900*(1-S(0,.40,t)**2); golge(k,690,1440,190*S(0,.4,t)); dev(k,545,y,300,840)
    if t>.40: [k.cizgi([(545+a*20,1440),(545+a*150-60,1500+b)],9,.8,.05) for a,b in((0,10),(4,24),(9,40),(14,18))]; u=t-.4; u<.7 and [k.c.drawCircle(690+sg*(170+260*u+30*i),1430-20*i-60*u,(34-6*i)*(1-u/.7)+4,k.boya('#fff0d0',1-u/.7)) for sg in(-1,1) for i in range(3)]
    a=S(.5,1.,t); xx_=1190-215*a; w=yuru(t,110*(1-a),1.6); golge(k,xx_,1440,120); insan(k,'percy',xx_,1440,.84,dict(yon=-1,yaw=.4,I=dict(gul=.9,goz=-.5,kas=.3,bakis=(.7,-.6),kir=kirp(t,2.2)),sag=(165,40) if t<k0 else (120,300),sol=(-90,320),dirsek=(1,1 if t<k0 else -1),elt=('yumruk','acik'),ela=(None,180) if t<k0 else (None,None),**({q:w[q] for q in('aysol','aysag','kalca')} if a<.95 else {})))
    b0=bs('İnsan')-bs('İlk'); u=S(b0,b0+.4,t); 
    if u>0: x=505; y1=1430-830*u; k.cizgi([(x,1430),(x,y1)],24,.9,.9,ham=True); k.cizgi([(x,1430),(x,y1)],11,.9,.9,c='#ffe03a',ham=True); [k.cizgi([(x-34,yy),(x+34,yy)],22,.9,.9,ham=True) for yy in(1430,y1)]; [k.cizgi([(x-28,yy),(x+28,yy)],9,.9,.9,c='#ffe03a',ham=True) for yy in(1430,y1)]; u>.9 and etiket(k,300,760,'1,80 m',None,74,min(1.06,yay(t,b0+.35,2.6,8)),-5)
    etiket(k,650,250,'1947','İLK FIRIN',100,min(1.08,yay(t,.2,2.6,8))) if t<k0-.05 else efekt(k,'340 KİLO!',600,300,150,'#ffe03a',t-k0,-6)
def s_kapi(k,t,L):
    kam(k,1.04,700,900); fon(k,'mut_k',f_mutfak,True); q=int(t*12); z0=.45; it=S(0,z0,t); sr=(4*math.sin(q*2.9) if t>z0 else 0)
    # kapi ve duvar
    R(k,850,0,W,1330,'#4f8f86'); kutu(k,850,560,1090,1400,'#e8b45a',None,16); kutu(k,880,590,1090,1400,'#5a3520',None,12); R(k,892,602,W,1394,'#2a1a18')
    X=560-250*(1-it)+(14*math.sin(t*20)*.3 if t>z0 else 0)+sr; k.c.save(); k.c.translate(X+150,1420); k.c.rotate(1.2*math.sin(q*1.9)*(t>z0)); k.c.translate(-X-150,-1420); dev(k,X+30,1420,300,820); k.c.restore()
    if t>z0: [k.cizgi([(885,y),(885+40,y-26)],10,.7,.1,c='#ffe03a') for y in(700,820,960,1100)]; efekt(k,'SIĞMIYOR!',560,300,140,'#ffe03a',t-z0,-7)
    kq=8*math.sin(q*1.7); golge(k,X-90,1450,190); [insan(k,ad,X-100-130*i,1450-26*i,.80,dict(yaw=.55,egim=26+2*math.sin(q+i),kalca=(-50,44),aysol=(-190,0,6),aysag=(-10+kq,0),I=dict(kizgin=1,agiz=.35+.15*math.sin(q),goz=-.7,bakis=(.9,0),kir=(q//5)%3==i,ter=t),sol=(150,190),sag=(190,120),dirsek=(-1,-1),elt=('acik','acik'),ela=(-100,-100))) for i,ad in((1,'isci2'),(0,'isci'))]
def tezgah_m(k): R(k,0,1000,W,1056,'#fff4d6'); k.cizgi([(0,1000),(W,1000)],12,.9,.9,ham=True); k.cizgi([(0,1056),(W,1056)],12,.9,.9,ham=True); [kutu(k,x,1056,x+270,1400,'#f2e2b8','#d6bd84',12) for x in range(-20,1100,270)]; [daire(k,x+224,1130,12,'#c9462c',4) for x in range(-20,1100,270)]; R(k,0,1400,W,1430,'#7a5a30')
def s_kucul(k,t,L):
    kam(k,1.0+.04*t/L,640,850); fon(k,'mut',f_mutfak); g_=S(0,.3,t); [insan(k,ad,x,1385,.80,dict(yon=yo,yaw=.45,bas=6,I=dict(kas=.3+.6*min(1,max(0,t-.8)),goz=-.5+1.*S(.8,1.1,t),agiz=.06+.5*S(.8,1.1,t),bakis=(.8,.7 if t<2.6 else .3),kir=kirp(t,.4+.2*yo,2.4)),sol=(-100,320),sag=(100,320),dirsek=(1,-1))) for ad,x,yo in(('isci2',250,1),('isci',985,-1))]; tezgah_m(k); a,b,c_=[bs('küçüldü,',i)-bs('O koca') for i in(0,1)]+[bs('üstüne')-bs('O koca')]
    v=yay(t,a,2.6,8)*.5+yay(t,b,2.6,8)*.5; w=300+(330-300)*v; h=880+(230-880)*v; hp=S(c_-.05,c_+.35,t); y=1440+(1000-1440)*hp-260*math.sin(math.pi*hp); u=0 if v<.6 else 1; X=640; sq=1+.18*math.exp(-9*max(0,t-c_-.35))*math.sin(26*max(0,t-c_-.35)); golge(k,X,1450,200*(1-hp*.6)) if hp<.5 else None; k.c.save(); k.c.translate(X,y); k.c.scale(1/sq,sq); k.c.translate(-X,-y); dev(k,X-w/2,y,w,h,u); k.c.restore()
    for t0 in(a,b): d=t-t0; 0<d<.45 and [k.cizgi([(X+sx*(w/2+150-170*d),y-h/2+sy*(h/2+110-120*d)),(X+sx*(w/2+60-90*d),y-h/2+sy*(h/2+36-50*d))],20,.1,.8,c='#ffe03a') for sx in(-1,1) for sy in(-1,1)]
    [efekt(k,'PUF!',x,yy,130,c,t-t0,r) for x,yy,c,t0,r in((300,330,'#ffffff',a,-10),(770,400,'#ffe03a',b,9)) if t<c_+.2]; t>c_+.3 and efekt(k,'HOP!',640,560,130,'#ff8a5c',t-c_-.3,8)
def s_son(k,t,L):
    kam(k,1.0+.05*t/L,660,850); fon(k,'mut',f_mutfak); insan(k,'kadin',775,1385,.92,dict(yaw=-.35,egim=-2+2*math.sin(t*3),I=dict(gul=1,agiz=.35,goz=-.3,kas=.3,bakis=(-.5,.4),mutlu=t>1.0),sol=(-205,95-30*S(.1,.5,t)),sag=(120,330),dirsek=(-1,-1),ela=(180,None),bas=-3),{0:lambda k,u:kase(k,float(u[0][0])-10,float(u[0][1])-44,1.12,1)}); tezgah_m(k); dev(k,190,1000,350,240,1); cikolata(k,990,930,.85,6,.2+.8*t/L); r=np.random.default_rng(2); [misir(k,560+(r.uniform(-160,160))*min(1,t*2),600-420*((t*.8+i*.13)%1)*1.0+300*((t*.8+i*.13)%1)**2,1.1,t*4+i) for i in range(6)]
    efekt(k,'DİNG!',330,560,150,'#ffe03a',t-.05,-8)
SB=[(s_sok,0),(s_sokak,bs('Yıl')),(s_lab,bs('Percy')),(s_soru,bs('Peki')),(s_baska,bs('Başkası')),(s_cocuk,bs('O,')),(s_misir,bs('Lambanın')),(s_yumurta,bs('Sonra')),(s_patla,bs('Yumurta')+.42),(s_dalga,bs('Lambadan')),(s_su,bs('Bu dalgalar')),(s_kutu,bs('Dalgalar')),(s_dev,bs('İlk')),(s_kapi,bs('Ben olsam')),(s_kucul,bs('O koca')),(s_son,bs('Bugün'))]; SB=[(f,max(0,a-.06)) for f,a in SB]
HD=sorted(glob.glob('hal/h/*.webp')); _h={}
def halit(k,t):
    i=min(int(t*12),SURE and max(0,len(HD)-1)); 
    if not HD: return
    if i not in _h: _h.clear(); q=cv2.imread(HD[i],-1); q=q if q.shape[2]==4 else cv2.cvtColor(q,cv2.COLOR_BGR2BGRA); _h[i]=skia.Image.fromarray(cv2.cvtColor(q,cv2.COLOR_BGRA2RGBA),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType)
    c=k.c; x,y,r=250,1287,226; c.drawCircle(x,y,r+7,k.boya(k.mur)); c.drawCircle(x,y,r,k.boya('#ffc834')); c.drawCircle(x,y,r-12,k.boya('#1d3f6b')); c.save(); p=skia.Path(); p.addCircle(x,y,r-12); c.clipPath(p,True); k.nokta((x-r,y-r,x+r,y+r),20,lambda a,b:.30*max(0,(b-y+60)/r),'#122a4c'); c.restore(); z=ZZ=.40; hx,hy=x+4,y+r-6-1300*z/2
    c.save(); q=skia.Path(); q.addRect(skia.Rect(0,0,W,y+120)); q2=skia.Path(); q2.addCircle(x,y,r-12); c.clipPath(skia.Op(q,q2,skia.PathOp.kUnion_PathOp),True); c.translate(hx-750*z,hy-650*z); c.scale(z,z); c.drawImage(_h[i],0,0,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore(); pp=k.boya('#ffc834'); pp.setStyle(skia.Paint.kStroke_Style); pp.setStrokeWidth(12); c.save(); c.clipRect(skia.Rect(0,y+110,W,H)); c.drawCircle(x,y,r-6,pp); pp=k.boya(k.mur); pp.setStyle(skia.Paint.kStroke_Style); pp.setStrokeWidth(5); c.drawCircle(x,y,r-13,pp); c.restore()
buyuk=lambda s:s.replace('i','İ').replace('ı','I').upper().strip('.,?!')
SARI={'ÇİKOLATA','ERİMİŞTİ','SPENCER','ERİTTİ','MISIRLAR','PATLADI','DALGALAR','ISINIYOR','KUTUYA','KİLO','SOKAMAZDIM','KÜÇÜLDÜ','MİKRODALGA','GÖRÜNMEYEN'}
def kare(t,kk=2):
    k=Kagit(kk); c=k.c; j=max(i for i,(f,a) in enumerate(SB) if a<=t+1e-6); G=.24
    def ciz(j): f,a=SB[j]; b=SB[j+1][1] if j+1<len(SB) else SURE; c.save(); f(k,t-a,b-a); c.restore()
    ge=SB[j+1][1]-t if j+1<len(SB) else 9; d=t-SB[j][1]
    if d<G and j>0:
        f,a=SB[j-1]; c.save(); f(k,t-a,SB[j][1]-a); c.restore(); u=S(0,G,d); x=-420+1920*u; Q=[(-900,-10),(x,-10),(x-420,H+10),(-900,H+10)]; Q=[(W-q,y) for q,y in Q] if j%2 else Q; c.save(); c.clipPath(yol(Q),True); ciz(j); c.restore(); e=[Q[1],Q[2]]; k.cizgi(e,60,1,1,ham=True); k.cizgi(e,40,1,1,c='#fffdf5',ham=True)
    else: ciz(j)
    halit(k,t); q=int(t//2); s=['Halit ATALAY','ABONE OL','TAKİP ET'][q%3]; x,y=[(860,90),(780,1760),(270,1770),(830,1850),(240,80)][q%5]; a=.34*S(0,.25,t%2)*(1-S(1.75,2,t%2)); tm=SURE*.56
    a=0 if tm-.1<t<tm+2.2 else a; c.saveLayerAlpha(None,int(a*255)) if a>.01 else None; a>.01 and (k.yaz(s,x,y,42,'#ffffff',7),c.restore())
    g=S(tm,tm+.2,t)*(1-S(tm+1.9,tm+2.1,t))
    if g>0: [k.yaz(s,270,120+76*i-50*(1-g),56,cc,16) for i,(s,cc) in enumerate((('ABONE OL','#ff5c48'),('TAKİP ET','#ffd64a')))]
    for i,(w,a,b) in enumerate(KW):
        nx=KW[i+1][1] if i+1<len(KW) else 99
        if a-.04<=t<min(b+.16,nx-.04): s=buyuk(w); z=.84+.16*S(a-.04,a+.08,t); f=min(1,(W-150)/(len(s)*78)); k.yaz(s,540,1594,112*z*f,'#ffe03a' if s in SARI else '#ffffff',30,ac=-1.5)
    return k
def dizi(t): im=kare(t).y.makeImageSnapshot().resize(W,H,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); return cv2.cvtColor(im.toarray(colorType=skia.kRGBA_8888_ColorType),cv2.COLOR_RGBA2BGR)
if __name__=='__main__':
    if sys.argv[1]=='dene':
        L=[cv2.resize(dizi(float(q)),(432,768),interpolation=cv2.INTER_AREA) for q in sys.argv[2].split(',')]; n=int(sys.argv[3]) if len(sys.argv)>3 else 6; L+=[L[0]*0]*((-len(L))%n); cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
    elif sys.argv[1]=='kare': cv2.imwrite(sys.argv[3],dizi(float(sys.argv[2])))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE); [p.stdin.write(dizi(i/F).tobytes()) for i in range(a,min(b,round(SURE*F)))]; p.stdin.close(); p.wait(); print('bitti',a,b)
