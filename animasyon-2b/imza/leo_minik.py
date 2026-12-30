"""LEO & BISCUIT: imza cizgi romanin COCUK versiyonu. Yuvarlak hat, kocaman parlak goz, seker renk, yumusak 'BOING!' yazilari; korkutucu, sivri, karanlik sey yok.
minik(k,ad,x,yer_y,s,P)  P: sol/sag=(x,y) el (omuz ortasina gore), aysol/aysag, zip (yukari), ez (1=normal, <1 basik), don (aci), yaw -1..1, I(goz,mutlu,agiz,gul,kas,bakis,yanak,saskin)"""
from motor import *
c_=lambda *a:a
KISI=dict(
 leo=dict(ten=('#ffd2ab','#f0a57c'),sac='#8a5230',saci='#c98350',ust=('#ff9f1c','#e07a10'),alt=('#3f86e0','#2a62b0'),pabuc='#ff4b3e',boy=1.,bas=1.,tip='leo'),
 anne=dict(ten=('#ffd8b8','#f2ae88'),sac='#b5482a',saci='#ef8350',ust=('#fff3d6','#e6cfa4'),alt=('#b08be8','#8a63c8'),pabuc='#ff7fa8',boy=1.75,bas=.86,tip='anne'),
 rosie=dict(ten=('#ffd9bf','#f2b094'),sac='#ff7a35',saci='#ffb066',ust=('#ff7fb8','#e0559a'),alt=('#ff7fb8','#e0559a'),pabuc='#8a5be0',boy=1.02,bas=1.02,tip='rosie'),
 toby=dict(ten=('#ffdcae','#f0b57c'),sac='#ffc928',saci='#fff08a',ust=('#ffffff','#e2d6ee'),alt=('#3f86e0','#2a62b0'),pabuc='#ff4b3e',boy=1.04,bas=1.02,tip='toby'))
def boru(k,p,w,c1,c2,mur=15):
    Q=egri([np.float64(q) for q in p]); d=np.gradient(Q,axis=0); l=np.hypot(*d.T); l[l==0]=1; n=np.stack([-d[:,1]/l,d[:,0]/l],1); r=np.linspace(w[0],w[1],len(Q))[:,None]/2; a=math.atan2(n[-1][1],n[-1][0]); uc=[Q[-1]+r[-1][0]*np.array([math.cos(a-z),math.sin(a-z)]) for z in np.linspace(0,math.pi,10)]
    if np.dot(uc[5]-Q[-1],d[-1])<0: uc=[Q[-1]+r[-1][0]*np.array([math.cos(a+z),math.sin(a+z)]) for z in np.linspace(0,math.pi,10)]
    V=np.vstack([Q+n*r,uc,(Q-n*r)[::-1]]); k.dol(V,c1,ham=True); s=1 if n[len(n)//2][0]>0 else -1; k.dol(np.vstack([Q+n*r*s,(Q+n*r*s*.25)[::-1]]),c2,ham=True); k.cizgi(V,mur,.9,.9,ham=True)
def goz(k,x,y,r,I,ayna):
    b=I.get('bakis',(0,0)); g=I.get('goz',1.); c=k.c
    if I.get('mutlu') or g<.18: Q=[(x-r*.8,y+r*.25),(x-r*.4,y-r*.35),(x,y-r*.5),(x+r*.4,y-r*.35),(x+r*.8,y+r*.25)] if I.get('mutlu') else [(x-r*.8,y),(x,y+r*.3),(x+r*.8,y)]; k.cizgi(Q,16,.5,.5); return
    sa=1.12 if I.get('saskin') else 1.; c.save(); c.translate(x,y); c.scale(sa,sa*g); c.save(); c.scale(.86,1); c.drawCircle(0,0,r+9,k.boya(k.mur)); c.drawCircle(0,0,r,k.boya('#ffffff')); c.restore()
    px,py=b[0]*r*.28,b[1]*r*.28; q=.80 if I.get('saskin') else 1.; c.drawCircle(px,py+r*.06,r*.66*q,k.boya('#5a3216')); c.drawCircle(px,py+r*.06,r*.50*q,k.boya('#1c1016')); c.save(); c.clipRect(skia.Rect(-r,py+r*.2,r,r)); c.drawCircle(px,py+r*.06,r*.60*q,k.boya('#a8642c',.75)); c.restore()
    c.drawCircle(px-r*.22,py-r*.26,r*.26,k.boya('#ffffff')); c.drawCircle(px+r*.24,py+r*.28,r*.12,k.boya('#ffffff')); c.restore()
def yuz(k,D,I,yaw,t=0):
    "bas merkezi 0,0; yaricap ~200"
    T,TG=D['ten']; tip=D['tip']; sx=yaw*34
    H=dict(leo=[(-196,6),(-168,-120),(-70,-186),(70,-186),(168,-120),(196,6),(170,116),(80,178),(-80,178),(-170,116)],rosie=[(-200,0),(-142,-142),(0,-200),(142,-142),(200,0),(142,142),(0,196),(-142,142)],anne=[(-160,-30),(-120,-160),(0,-204),(120,-160),(160,-30),(136,90),(60,172),(0,190),(-60,172),(-136,90)],toby=[(-104,-150),(0,-176),(104,-150),(150,-20),(206,120),(150,182),(0,196),(-150,182),(-206,120),(-150,-20)])[tip]
    # arka sac
    if tip=='anne': w=14*math.sin(t*4); A=[(96,-150),(210,-150),(262,-40),(250+w,120),(272+w*2,250),(204+w,214),(166,60),(120,-60)]; k.dol(A,D['sac']); k.kes(A); k.dol([(190,-150),(300,-100),(300,260),(210,240),(224,60)],koyu(D['sac'],.75)); k.bit(); k.cizgi(A,15,kapali=True); k.cizgi([(190,-110),(218,0),(216,130)],9,.1,.1,c=D['saci']); daire(k,140,-146,30,'#ffd84a',9)
    if tip=='rosie':
        for a in(-1,1):
            for i in range(3): y=70+74*i+4*math.sin(t*5+i); P=[(a*(196+10*i)-46,y),(a*(196+10*i),y-44),(a*(196+10*i)+46,y),(a*(196+10*i),y+46)]; k.dol(P,D['sac']); k.cizgi(P,13,kapali=True)
            daire(k,a*222,282,26,'#ffd84a',9)
    if tip!='anne' or True:
        for a in(-1,1):
            if yaw*a<.7: q=(a*(196 if tip!='anne' else 158)+sx*.2,26); daire(k,*q,40,T,14); k.c.drawCircle(q[0],q[1]+4,15,k.boya(TG))
    hp=k.dol(H,T); k.kes(hp); k.dol([(96,-220),(260,-220),(260,240),(20,240),(130,120),(150,-20)],TG,.55); k.nokta((60,40,230,220),19,lambda x,y:max(0,.42*min(1,(x-70)/130)),TG,.9); k.bit(); k.cizgi(H,19,kapali=True)
    # yanak
    for a in(-1,1): k.c.save(); k.c.translate(a*118+sx,74); k.c.scale(1.25,.85); k.c.drawCircle(0,0,32*(1+.15*I.get('gul',0)),k.boya('#ff8f8a',.62)); k.c.restore(); [k.cizgi([(a*118+sx-14+i*14,66),(a*118+sx-20+i*14,84)],5,.3,.3,c='#e8605c') for i in range(3)]
    r=62 if tip!='anne' else 50; ey=-6
    for a in(-1,1): goz(k,a*(76 if tip!='anne' else 62)+sx,ey,r,I,a)
    if tip=='anne' and not I.get('mutlu'): [k.cizgi([(a*98+sx,ey-34),(a*124+sx,ey-52)],11,.8,.2) for a in(-1,1)]
    ka=I.get('kas',.3)
    for a in(-1,1): X=a*(80 if tip!='anne' else 64)+sx; Y=ey-r-26-26*ka; k.cizgi([(X-a*34,Y+6+I.get('uzgun',0)*-14),(X,Y-10),(X+a*34,Y+8+I.get('uzgun',0)*16)],17,.4,.3,c=koyu(D['sac'],.72))
    nx=sx*1.5; N=[(nx-30,58),(nx,38),(nx+30,58),(nx+22,78),(nx-22,78)] if tip!='anne' else [(nx-14,60),(nx,48),(nx+14,60),(nx,72)]; k.dol(N,TG if tip!='toby' else '#ff9a8a'); k.cizgi(N,11,kapali=True); k.cizgi([(nx-10,52),(nx+4,50)],7,.3,.3,c='#ffffff')
    g,a=I.get('gul',.5),I.get('agiz',0.); mx,my=sx*1.2,112
    if a>.06:
        w,h=50+22*g-14*a*(g<.3),18+66*a; M=[(mx-w,my-10*g),(mx,my+4),(mx+w,my-10*g),(mx+w*.66,my+h*.7),(mx,my+h),(mx-w*.66,my+h*.7)]; mp=k.dol(M,'#8a1c3a'); k.kes(mp); k.dol([(mx-w,my+h*.62),(mx,my+h*.44),(mx+w,my+h*.62),(mx+w,my+h+20),(mx-w,my+h+20)],'#ff6f86'); g>.3 and k.dol([(mx-34,my-16),(mx+34,my-16),(mx+30,my+16),(mx-30,my+16)],'#ffffff',ham=True); k.bit(); k.cizgi(M,14,kapali=True)
    else: k.cizgi([(mx-46,my-14*g+6),(mx,my+18*g),(mx+46,my-14*g+6)],16,.4,.4)
    # on sac
    if tip=='leo':
        w=10*math.sin(t*6); B=[(-196,-20),(-206,-96),(-150,-180),(-40,-222),(80,-212),(172,-150),(200,-50),(192,-18),(158,-84),(96,-128),(30,-108),(-30,-136),(-96,-112),(-160,-74)]; bp=k.dol(B,D['sac']); k.kes(bp); k.dol([(80,-240),(240,-200),(240,0),(170,-40),(130,-130)],koyu(D['sac'],.72)); k.cizgi([(-150,-120),(-90,-180),(-10,-196)],15,.1,.1,c=D['saci']); k.cizgi([(-120,-110),(-70,-150),(-20,-164)],9,.1,.1,c=D['saci']); k.bit(); k.cizgi(B,17,kapali=True)
        C=[(-14,-214),(-22,-262),(6,-308),(56,-306),(72,-268),(42,-246)]; C=[(x+w*max(0,(-214-y)/90),y) for x,y in C]; k.cizgi(C,42,.9,.45); k.dol([(-34,-206),(14,-214),(10,-190),(-30,-184)],D['sac']); k.cizgi(C,18,.9,.2,c=D['sac'])
    elif tip=='anne': B=[(-164,-20),(-176,-130),(-90,-214),(30,-226),(140,-170),(170,-60),(160,-20),(120,-110),(30,-150),(-60,-120),(-120,-60)]; bp=k.dol(B,D['sac']); k.kes(bp); k.cizgi([(-130,-110),(-60,-176),(30,-196)],15,.1,.1,c=D['saci']); k.dol([(90,-230),(200,-170),(180,0),(130,-90)],koyu(D['sac'],.75)); k.bit(); k.cizgi(B,16,kapali=True); [daire(k,a*160,78,15,'#ffd84a',7) for a in(-1,1)]
    elif tip=='rosie': B=[(-202,-10),(-190,-120),(-90,-206),(50,-214),(170,-140),(204,-10),(150,-84),(70,-96),(0,-140),(-70,-96),(-150,-84)]; k.dol(B,D['sac']); k.cizgi([(-150,-120),(-80,-176),(10,-186)],14,.1,.1,c=D['saci']); k.cizgi(B,16,kapali=True); k.cizgi([(-168,-128),(-60,-218),(70,-220),(172,-124)],30,.9,.9); k.cizgi([(-160,-132),(-60,-214),(70,-216),(164,-128)],15,.8,.8,c='#ff5c9e')
    elif tip=='toby': B=[(-112,-120,1),(-150,-210,1),(-84,-190,1),(-62,-270,1),(-14,-204,1),(20,-290,1),(46,-202,1),(98,-256,1),(92,-184,1),(156,-196,1),(112,-118,1),(0,-140)]; k.dol(B,D['sac'],ham=True); k.cizgi(B+[B[0]],16,.9,.9,ham=True)
def minik(k,ad,x,y,s,P,t=0):
    D=KISI[ad]; T,TG=D['ten']; U,UG=D['ust']; A_,AG=D['alt']; b=D['boy']; tip=D['tip']; c=k.c; z=P.get('zip',0); ez=P.get('ez',1.); I=P.get('I',{}); c.save(); c.translate(x,y-z); c.scale(s*P.get('yon',1)*(2-ez if ez<1 else 1/max(1,ez)**.6),s*ez); ks=k.kal; k.kal=1.
    bac=120*(b if b>1.2 else 1)*(1.35 if b>1.2 else 1); gv=170*(b if b>1.2 else 1)*(.92 if b>1.2 else 1); kw=62 if b<1.2 else 60; bx=P.get('kay',0); don=P.get('don',0)
    for i,(dx,anah) in enumerate(((-34,'aysol'),(34,'aysag'))):
        f=P.get(anah,(0,0)); X,Y=dx*(1.05 if b<1.2 else .9)+f[0],-f[1]; boru(k,[(dx+bx*.4,-bac-26),((dx+X)/2+bx*.2-f[0]*.12,-bac*.5-f[1]*.5),(X,Y-34)],(kw+8,kw-8 if tip!='anne' else kw+22),*((A_,AG) if tip not in('rosie',) else (T,TG)))
        F=[(X-38,Y-34),(X-46,Y-6),(X-20,Y+6),(X+56,Y+6),(X+74,Y-14),(X+52,Y-44),(X+10,Y-56)]; k.dol(F,D['pabuc']); k.kes(F); k.dol([(X-60,Y-8),(X+90,Y-8),(X+90,Y+20),(X-60,Y+20)],'#ffffff',ham=True); k.bit(); k.cizgi(F,14,kapali=True); k.cizgi([(X+18,Y-40),(X+40,Y-34)],7,.3,.3,c='#ffffff')
    c.save(); c.translate(bx,-bac); c.rotate(don); g=gv; w0,w1=(84,98) if b<1.2 else (74,82)
    O=(0,-g+18); kol_=(gv*.62 if b<1.2 else gv*.60)
    def kol(i):
        a=-1 if i==0 else 1; h=P.get('sol' if i==0 else 'sag',(a*120,150 if b<1.2 else 260)); S0=np.float64((a*(w0-14),O[1]+14)); H_=np.float64((h[0],O[1]+h[1])); L_=max(kol_*.62,min(kol_*1.15,np.hypot(*(H_-S0))*.54)); m,H_=ik(S0,H_,L_,L_,P.get('dirsek',(-1,1))[i]); m2=S0+(m-S0)*.8; boru(k,[S0,m,H_],(40,34),T,TG,14); u=S0+(m-S0)*.72; boru(k,[S0,S0+(m-S0)*.5,u],(54,50),U,UG,14); e=(H_-m)/max(1,np.hypot(*(H_-m))); H2=H_+e*16; k.c.drawCircle(*map(float,H2),36,k.boya(k.mur)); k.c.drawCircle(*map(float,H2),25,k.boya(T)); n=np.array([-e[1],e[0]])*a; bp=H2+n*-24+e*4; k.c.drawCircle(*map(float,bp),17,k.boya(k.mur)); k.c.drawCircle(*map(float,bp),9,k.boya(T)); k.c.drawCircle(*map(float,H2+(bp-H2)*.55),12,k.boya(T))
    on=P.get('kolon',(1,1)); [kol(i) for i in(0,1) if not on[i]]
    B=[(-w0+14,-g),(w0-14,-g),(w0+4,-g+50),(w1,-20),(w1-8,14),(-w1+8,14),(-w1,-20),(-w0-4,-g+50)]
    if tip=='rosie': B=[(-w0+18,-g),(w0-18,-g),(w0,-g+60),(w1+40,10),(w1+30,40),(-w1-30,40),(-w1-40,10),(-w0,-g+60)]
    bp=k.dol(B,U); k.kes(bp)
    if tip=='toby': [k.dol([(-140,-g+26+i*50),(140,-g+26+i*50),(140,-g+50+i*50),(-140,-g+50+i*50)],'#ff8a3c',ham=True) for i in range(4)]
    if tip=='rosie': r_=np.random.default_rng(3); [k.c.drawCircle(float(X),float(Y),9,k.boya('#ffffff')) for X,Y in ((-50,-140),(10,-110),(56,-146),(-70,-70),(-10,-50),(60,-70),(-90,0),(-30,8),(40,0),(96,-4))]
    k.dol([(w0*.42,-g-10),(200,-g-10),(200,60),(w1*.35,60),(w1*.62,-60)],UG,.75 if tip!='toby' else .35); k.bit(); k.cizgi(B,16,kapali=True)
    if tip!='rosie': q=[(-w1,-12),(w1,-12),(w1-4,30),(-w1+4,30)]; k.dol(q,A_); k.cizgi([(-w1,-12),(0,-6),(w1,-12)],13,.8,.8); k.cizgi([(-w1,-12),(-w1-2,26)],14,.8,.8); k.cizgi([(w1,-12),(w1+2,26)],14,.8,.8)
    if tip=='leo': daire(k,4,-g*.50,38,'#fff8e0',11); k.cizgi([(4,-g*.5-20),(4,-g*.5),(20,-g*.5+8)],9,.8,.8)
    if tip=='anne': k.cizgi([(-34,-g+4),(0,-g+58),(34,-g+4)],12,.6,.6); [daire(k,0,-g+96+i*46,10,'#ffd84a',5) for i in range(3)]
    [kol(i) for i in(0,1) if on[i]]
    hb=(.98 if b<1.2 else .78)*D['bas']; c.translate(0,-g-150*hb); c.rotate(P.get('bas',0)); c.scale(hb,hb); yuz(k,D,I,P.get('yaw',0),t); c.restore(); c.restore(); k.kal=ks
BIS=('#fffaf0','#e6d5bd','#ffffff'); KUL=('#f0c48c','#cf9a5c')
def biscuit(k,x,y,s,P,t=0):
    "poz: ayak|otur; yuru 0..1, zip, ez, I(goz,mutlu,dil,bakis,saskin), egik"
    c=k.c; I=P.get('I',{}); c.save(); c.translate(x,y-P.get('zip',0)); ez=P.get('ez',1); c.scale(s*P.get('yon',1),s*ez); q=math.sin; yu=P.get('yuru',0); hz=P.get('hiz',3.); w=q(t*16)*P.get('salla',1); ot=P.get('poz')=='otur'
    boru(k,[(-104,-120 if not ot else -60),(-160,-170+(60 if ot else 0)),(-176+22*w,-230+(60 if ot else 0))],(34,26),BIS[0],BIS[1],13); f=lambda p:(40*yu*q(6.283*(t*hz+p)),30*yu*max(0,math.cos(6.283*(t*hz+p))))
    def bacak(px,ph): d=f(ph); boru(k,[(px,-110),(px+d[0]*.4,-60),(px+d[0],-20-d[1])],(48,44),BIS[0],BIS[1],13)
    if not ot: bacak(-60,.5); bacak(64,0)
    G=[(-130,-120),(-90,-186),(20,-190),(104,-180),(118,-110),(80,-64),(-80,-60)] if not ot else [(-110,-40),(-96,-130),(-30,-220),(50,-230),(90,-140),(96,-30),(60,0),(-80,0)]; gp=k.dol(G,BIS[0]); k.kes(gp); k.dol([(-160,-100),(140,-90),(140,20),(-160,20)] if not ot else [(20,-240),(140,-240),(140,20),(0,20),(56,-120)],BIS[1],.8); k.bit(); k.cizgi(G,16,kapali=True)
    if not ot: bacak(-96,0); bacak(96,.5)
    else: bacak(26,.25); bacak(70,.25); F=[(-110,-4),(-96,-50),(-40,-56),(-10,-10),(-20,8),(-90,8)]; k.dol(F,BIS[0]); k.cizgi(F,13,kapali=True)
    hx,hy=(104,-240) if not ot else (40,-296); hy+=6*q(t*4); T_=[(hx-64,hy+80),(hx,hy+108),(hx+60,hy+84)]; k.cizgi(T_,44,.9,.9); k.cizgi(T_,24,.9,.9,c='#ff4b3e'); daire(k,hx,hy+122,22,'#ffd84a',8)
    c.translate(hx,hy); c.rotate(P.get('egik',0)); H=[(-122,0),(-96,-88),(0,-120),(96,-88),(122,0),(96,76),(0,104),(-96,76)]; hp=k.dol(H,BIS[0]); k.kes(hp); k.dol([(50,-130),(160,-130),(160,130),(20,130),(80,60),(90,-20)],BIS[1],.7); k.dol([(-110,-90),(-20,-110),(-10,-10),(-60,40),(-120,20)],KUL[0]); k.bit(); k.cizgi(H,17,kapali=True)
    ku=P.get('kulak',0)
    for a in(-1,1): E=[(a*84,-84),(a*140,-96-20*ku),(a*(176+14*ku),-20-70*ku),(a*(160+20*ku),50-110*ku),(a*122,40-70*ku),(a*108,-20)]; k.dol(E,KUL[0]); k.kes(E); k.dol([(a*140,-60),(a*200,-40),(a*190,80),(a*130,70)],KUL[1]); k.bit(); k.cizgi(E,15,kapali=True)
    [goz(k,a*50,-16,38,I,a) for a in(-1,1)]; [k.cizgi([(a*34,-74-10*I.get('saskin',0)),(a*52,-82-10*I.get('saskin',0)),(a*70,-72-10*I.get('saskin',0))],11,.3,.3) for a in(-1,1)]
    M=[(-52,40),(0,22),(52,40),(40,80),(0,92),(-40,80)]; k.dol(M,'#ffffff')
    if I.get('dil',1)>0: L=I.get('dil',1); D_=[(-20,58),(20,58),(24,86+20*L),(2,102+22*L),(-20,86+20*L)]; k.dol(D_,'#ff6f86'); k.cizgi(D_,11,kapali=True); k.cizgi([(2,70),(2,86+14*L)],6,.3,.3,c='#c93a5a')
    k.cizgi([(-44,54),(-22,72),(0,56),(22,72),(44,54)],13,.3,.3); N=[(-28,26),(0,14),(28,26),(16,48),(0,54),(-16,48)]; k.dol(N,k.mur); k.cizgi([(-12,26),(6,24)],8,.2,.2,c='#ffffff'); c.restore()
def kalp(k,x,y,s,c1='#ff5c8a',ac=0): c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); H=[(0,34,1),(-44,-4),(-40,-40),(-16,-44),(0,-22,1),(16,-44),(40,-40),(44,-4)]; k.dol(H,c1); k.cizgi(H,11,kapali=True); k.cizgi([(-28,-22),(-18,-32)],8,.3,.3,c='#ffffff'); c.restore()
def yildiz(k,x,y,r,c1='#ffe03a',ac=0): P=[(x+(r if i%2==0 else r*.52)*math.sin(ac+math.pi*i/5),y-(r if i%2==0 else r*.52)*math.cos(ac+math.pi*i/5)) for i in range(10)]; k.dol(P,c1); k.cizgi(P,max(6,r*.2),kapali=True)
def bulut(k,x,y,s,c1='#ffffff'): Q=[(-150,40),(-170,-10),(-120,-50),(-70,-46),(-30,-100),(50,-96),(80,-50),(140,-54),(172,-4),(150,40)]; Q=[(x+a*s,y+b*s) for a,b in Q]; k.dol(Q,c1); k.cizgi(Q,14,kapali=True); k.cizgi([(x-110*s,y+12*s),(x-20*s,y+22*s),(x+60*s,y+12*s)],8,.2,.2,c='#a9dcf5')
def biscuit_ayi(k,x,y):
    for a in(-1,1): daire(k,x+a*62,y-120,36,'#c98350',12); daire(k,x+a*62,y-120,18,'#ffb8c8',1)
    daire(k,x,y-50,100,'#c98350',14); daire(k,x,y-22,46,'#f6d9b0',9); [k.c.drawCircle(x+a*38,y-74,11,k.boya(k.mur)) for a in(-1,1)]; k.c.drawCircle(x,y-38,13,k.boya(k.mur)); k.cizgi([(x-18,y-14),(x,y-4),(x+18,y-14)],9,.4,.4)
def f_oda(k):
    "Leo'nun odasi"
    R(k,0,0,W,1240,'#ffe08a'); [k.dol([(x,0),(x+90,0),(x+90,1240),(x,1240)],'#ffd35c',ham=True) for x in range(0,int(W),180)]; k.nokta((0,0,W,700),26,lambda x,y:max(0,.40*(1-y/700)),'#ffb03a',.8)
    R(k,0,1240,W,H,'#ff9f7a'); [k.dol([(W/2+(i-12)*170,1240),(W/2+(i-11.5)*170,1240),(W/2+(i-11.5)*380,H),(W/2+(i-12)*380,H)],'#ffb291',ham=True) for i in range(24)]; k.dol([(0,1196),(W,1196),(W,1246),(0,1246)],'#fffaf0',ham=True); [k.cizgi([(0,y),(W,y)],13,.9,.9,ham=True) for y in(1196,1246)]
    X=W*.30; k.dol([(X-250,300),(X+250,300),(X+250,830),(X-250,830)],'#7fd4ff',ham=True); k.kes([(X-250,300,1),(X+250,300,1),(X+250,830,1),(X-250,830,1)]); k.c.drawCircle(X+120,420,80,k.boya('#fff08a')); bulut(k,X-90,470,.8); k.dol([(X-300,760),(X-120,660),(X+60,730),(X+300,640),(X+300,860),(X-300,860)],'#8ee06a'); k.bit(); [k.cizgi(q,30,.9,.9,ham=True) for q in([(X-250,300),(X+250,300),(X+250,830),(X-250,830),(X-250,300)],[(X,300),(X,830)],[(X-250,560),(X+250,560)])]; [k.cizgi(q,14,.9,.9,ham=True,c='#ffffff') for q in([(X-250,300),(X+250,300),(X+250,830),(X-250,830),(X-250,300)],[(X,300),(X,830)],[(X-250,560),(X+250,560)])]
    for a in(-1,1): Q=[(X+a*330,250),(X+a*170,250),(X+a*200,480),(X+a*250,700),(X+a*350,860)]; k.dol(Q,'#ff6fa8'); k.cizgi(Q,15,kapali=True); [k.cizgi([(X+a*(300-i*50),280),(X+a*(310-i*22),700)],8,.2,.2,c='#d9437f') for i in range(2)]
    k.cizgi([(X-380,250),(X+380,250)],34,.9,.9,ham=True); k.cizgi([(X-376,250),(X+376,250)],16,.9,.9,ham=True,c='#ffd84a')
    X=W*.74; [ (R(k,X-300,y,X+300,y+34,'#c98350'),k.cizgi([(X-300,y),(X+300,y),(X+300,y+34),(X-300,y+34),(X-300,y)],13,.9,.9,ham=True)) for y in(560,860)]
    for i,(h,c1) in enumerate(((150,'#ff5c4a'),(180,'#3f9fff'),(130,'#7ed957'),(165,'#b57bff'))): x=X-280+i*62; kutu(k,x,560-h,x+54,560,c1,koyu(c1,.8),11)
    daire(k,X+60,480,78,'#ff5c8a',14); k.cizgi([(X-10,470),(X+60,500),(X+130,470)],13,.5,.5,c='#ffffff'); yildiz(k,X+220,470,80)
    for i,(h,c1) in enumerate((('L','#ff5c4a'),('E','#3f9fff'),('O','#7ed957'))): x=X-250+i*150; kutu(k,x,722,x+130,860,c1,koyu(c1,.82),13); k.yaz(h,x+60,792,100,'#ffffff',18)
    x=W*.035; biscuit_ayi(k,x+250,1010); top(k,x+90,1000,80,-20); yildiz(k,x+170,930,66,'#7ed957',.3); kutu(k,x,1040,x+390,1330,'#3f9fff','#2a78d0',15); k.dol([(x-16,1030),(x+406,1030),(x+406,1090),(x-16,1090)],'#ffd84a',ham=True); k.cizgi([(x-16,1030),(x+406,1030),(x+406,1090),(x-16,1090),(x-16,1030)],14,.9,.9,ham=True); k.yaz('TOYS',x+180,1210,96,'#ffffff',18)
    k.c.save(); k.c.translate(W*.52,1500); k.c.scale(1,.30); [k.c.drawCircle(0,0,r_,k.boya(c1)) for r_,c1 in((720,k.mur),(700,'#59d0c2'),(560,'#fff3b8'),(420,'#ff8ab8'),(280,'#fff3b8'))]; k.c.restore()
def top(k,x,y,r,a=0): c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.drawCircle(0,0,r,k.boya(k.mur)); c.save(); p=skia.Path(); p.addCircle(0,0,r-13); c.clipPath(p,True); c.drawPaint(k.boya('#ff4b3e')); k.dol([(-r,-r*.34),(r,-r*.34),(r,r*.34),(-r,r*.34)],'#ffe03a',ham=True); k.cizgi([(-r,-r*.34),(r,-r*.34)],12,.9,.9,ham=True); k.cizgi([(-r,r*.34),(r,r*.34)],12,.9,.9,ham=True); c.restore(); yildiz(k,0,0,r*.36,'#ffffff'); c.restore(); k.cizgi([(x-r*.6,y-r*.4),(x-r*.3,y-r*.7)],14,.3,.3,c='#ffffff')
