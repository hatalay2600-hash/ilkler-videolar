from motor import *
import json
def tas(k,x0,y0,x1,y1,c,sd=1,h=74,koy='#2c2740'):
    R(k,x0,y0,x1,y1,c); r=np.random.default_rng(sd); y=y0; i=0
    while y<y1:
        x=x0-(i%2)*70
        while x<x1:
            w=r.uniform(120,180); a,b_=max(x,x0),min(x+w,x1); q=r.random()
            if b_-a>8: k.dol([(a,y),(b_,y),(b_,min(y+h,y1)),(a,min(y+h,y1))],'#ffffff' if q<.3 else '#000000',.05+.09*(q%.3),ham=True); k.cizgi([(b_,y),(b_,min(y+h,y1))],6,.8,.8,c=koy,ham=True)
            x+=w
        k.cizgi([(x0,y),(x1,y)],6,.8,.8,c=koy,ham=True); y+=h; i+=1
def sivri(x,w,ust,alt): y=ust+w*.62; h=w/2; return [(x-h,alt),(x-h,y),(x-h*.94,y-w*.2),(x-h*.62,ust+w*.18),(x,ust),(x+h*.62,ust+w*.18),(x+h*.94,y-w*.2),(x+h,y),(x+h,alt)]
def zemin_d(k,y,c='#4a4268',nk='#1f1838'):
    R(k,0,y,W,H,c); f=lambda X,Y:640+(X-640)*(1+(Y-y)/500); k.cizgi([(0,y),(W,y)],12,.9,.9,ham=True)
    for i in range(8): y1=y+80+84*i; y0=y if not i else y1-84; k.cizgi([(0,y1),(W,y1)],7,.9,.9,ham=True); [k.cizgi([(f(j*170+(i%2)*85,y0),y0),(f(j*170+(i%2)*85,y1),y1)],7,.9,.9,ham=True) for j in range(-5,12)]
    k.nokta((0,y,W,H),24,lambda x,y_:.4*max(0,(y_-1450)/470),nk)
def isik_(k,x,y,r,g=1.,c=(255,190,90)):
    p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial((x,y),r,[skia.Color(*c,int(190*g)),skia.Color(*c,int(90*g)),skia.Color(*c,0)],[0,.45,1])); p.setBlendMode(skia.BlendMode.kScreen); k.c.drawCircle(x,y,r,p)
def mesale(k,x,y,t,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); q=math.sin; kutu(k,-14,20,14,170,'#6b4630','#3a241a',9); k.cizgi([(-34,34),(34,34)],22,.9,.9); A=[(-34,24),(-46,-20),(-24,-60+6*q(t*13)),(-18,-40),(-4,-122+14*q(t*11)),(14,-70),(28,-84+8*q(t*15)),(44,-22),(32,24)]; k.dol(A,'#e0401d'); k.cizgi(A,11,kapali=True); k.dol([(-22,20),(-26,-20),(-4,-74+9*q(t*12)),(22,-22),(20,20)],'#ff9a2e'); k.dol([(-11,18),(-10,-14),(0,-42+6*q(t*17)),(11,-12),(10,18)],'#fff0a0'); c.restore()
def f_hol(k,gece=0):
    D1,N1=('#6a5f8a','#2a2348') if not gece else ('#4a4a86','#1a1a44'); tas(k,0,0,W,1262,D1,3); k.nokta((0,0,W,760),26,lambda x,y:max(0,.5*(1-y/760)),N1,.9); R(k,0,0,W,96,'#2a1a1c'); [kutu(k,x,60,x+64,210,'#5a3a2a','#3a241a',10) for x in(40,480,960)]; kutu(k,-20,90,W+20,150,'#6b4630','#6b4630',12)
    P=sivri(150,210,330,860); PP=[(150+(a-150)*1.18,595+(b_-595)*1.07) for a,b_ in P]; k.dol(PP,'#8f86a8',ham=True); k.cizgi(PP,12,.9,.9,ham=True); k.dol(P,'#ffb347' if not gece else '#2f4aa0',ham=True); k.kes(yol(P)); k.nokta((40,330,260,860),20,lambda x,y:max(0,.5*(1-(y-330)/500)),'#ff6a4a' if not gece else '#16245a',.9); k.c.drawCircle(150,800 if not gece else 470,96 if not gece else 50,k.boya('#fff3b8')); k.dol([(40,860),(40,790),(100,740),(150,800),(210,730),(270,800),(270,870)],'#5a3a6a' if not gece else '#1a1a40',ham=True); k.bit(); [k.cizgi(q,10,.9,.9,ham=True) for q in ([(150,330),(150,860)],[(45,560),(255,560)],[(45,700),(255,700)])]; k.cizgi(P+[P[0]],12,.9,.9,ham=True)
    D=sivri(690,620,230,1262); DD=[(690+(a-690)*1.2,1262+(b_-1262)*1.085) for a,b_ in D]; k.dol(DD,'#a89fc0' if not gece else '#7a7ab0',ham=True); k.kes(yol(DD)); k.dol([(900,150),(1100,150),(1100,1262),(1000,1262),(1000,640)],'#7a7096' if not gece else '#55558a',ham=True); [k.cizgi([(300,y),(400,y)],8,.9,.9,ham=True) or k.cizgi([(980,y),(1080,y)],8,.9,.9,ham=True) for y in range(560,1262,100)]; [k.cizgi([(690+300*math.cos(a),560+300*math.sin(a)),(690+420*math.cos(a),560+440*math.sin(a))],8,.9,.9,ham=True) for a in np.linspace(-2.8,-.34,8)]; k.bit(); k.cizgi(DD,14,.9,.9,ham=True)
    kapi_ic(k); tas(k,0,1262,W,1330,'#544a72' if not gece else '#3a3a6a',8,68); k.cizgi([(0,1262),(W,1262)],12,.9,.9,ham=True); zemin_d(k,1330); f=lambda X,Y:640+(X-640)*(1+(Y-1330)/500)
    HA=[(f(430,1330),1330),(f(900,1330),1330),(f(900,H),H),(f(430,H),H)]; k.dol(HA,'#b0243a',ham=True); [k.cizgi([(f(x,1330),1330),(f(x,H),H)],w,.9,.9,ham=True,c=c_) for x,w,c_ in((430,13,None),(900,13,None),(455,16,'#ffc83a'),(875,16,'#ffc83a'))]
    [k.dol([(f(665,y),y-46),(f(720,y),y),(f(665,y),y+46),(f(610,y),y)],'#ffc83a',ham=True) for y in(1420,1590,1780)]; k.nokta((0,1330,W,H),24,lambda x,y:.4*max(0,(y-1450)/470),'#1f1838')
def kapi_ic(k):
    D=sivri(690,620,230,1262); k.dol(D,'#8a5230',ham=True); k.kes(yol(D)); R(k,690,200,1010,1262,'#74431f'); R(k,900,200,1010,1262,'#55301a'); r=np.random.default_rng(4)
    for x in range(390,1000,62): k.cizgi([(x,240),(x,1262)],8,.9,.9,ham=True,c='#33190c')
    for _ in range(60): x,y=r.uniform(390,990),r.uniform(330,1200); k.cizgi([(x,y),(x+r.uniform(-4,4),y+r.uniform(50,120))],5,.1,.1,c='#4a2812' if r.random()<.6 else '#b8764a')
    for y in(520,1130): kutu(k,376,y,1004,y+66,'#4a4a5c','#33333f',11); [daire(k,x,y+33,14,'#a8a8bc',5) for x in range(420,1000,72)]
    k.cizgi([(690,230),(690,1262)],15,.95,.95,ham=True); k.bit(); k.cizgi(D,16,.9,.9,ham=True)
def halka(k,x,y): c=k.c; [ (lambda p:(p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(w),c.drawCircle(x,y,46,p)))(k.boya(cc)) for w,cc in((30,k.mur),(14,'#ffc83a'))]; daire(k,x,y-46,19,'#a8a8bc',7)
def anahtar(k,x,y,s=1.,a=0,c1='#ffc83a',c2='#c98a1a'):
    c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); P=[(-14,40),(-14,210),(-60,210),(-60,176),(-38,176),(-38,150),(-60,150),(-60,120),(-14,120)]; kutu(k,-14,36,14,220,c1,c2,9); k.dol([(-14,206),(-58,206),(-58,176),(-36,176),(-36,154),(-58,154),(-58,124),(-14,124)],c1,ham=True); k.cizgi([(-14,206),(-58,206),(-58,176),(-36,176),(-36,154),(-58,154),(-58,124),(-14,124)],9,.9,.9,ham=True)
    [ (lambda p:(p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(w),c.drawCircle(0,0,44,p)))(k.boya(cc)) for w,cc in((40,k.mur),(22,c1))]; k.cizgi([(-34,-24),(-10,-42)],8,.1,.1,c='#fff3b8'); c.restore()
def f_kilit(k):
    R(k,0,0,W,H,'#3a2f6a'); r=np.random.default_rng(4); R(k,0,0,W,H,'#4a3a5a')
    for x in range(-20,1100,170): R(k,x+84,0,x+168,H,'#40324f'); k.cizgi([(x,0),(x,H)],13,.9,.9,ham=True)
    for _ in range(70): x,y=r.uniform(0,W),r.uniform(0,1800); k.cizgi([(x,y),(x+r.uniform(-6,6),y+r.uniform(90,200))],7,.1,.1,c='#2a1f3a' if r.random()<.6 else '#6a5a86')
    for y in(150,1420): kutu(k,-20,y,W+20,y+120,'#5a6086','#5a6086',13); [daire(k,x,y+60,26,'#a8b0d8',8) for x in range(60,1100,190)]
    k.nokta((0,0,W,H),26,lambda x,y:max(0,.5*(math.hypot(x-600,y-820)-420)/700),'#16123a',.9); L_=[(330,470),(870,470),(900,560),(900,1160),(860,1240),(340,1240),(300,1160),(300,560)]; k.dol(L_,'#7a80a8',ham=True); k.dol([(700,470),(870,470),(900,560),(900,1160),(860,1240),(700,1240)],'#565c84',ham=True); k.cizgi(L_+[L_[0]],18,.9,.9,ham=True); [daire(k,x,y,30,'#c0c8ec',9) for x in(370,830) for y in(540,1170)]
    k.c.drawCircle(600,800,96,k.boya(k.mur)); k.dol([(560,840),(640,840),(680,1080),(520,1080)],k.mur,ham=True)
_AV=None
def f_harita(k):
    global _AV
    _AV=_AV or json.load(open('dr7/avrupa.json')); R(k,0,0,W,H,'#2f7fae'); k.nokta((0,0,W,H),24,lambda x,y:.30*max(0,1-abs(y-900)/1100),'#1f5f8a',.9); r=np.random.default_rng(2); [k.cizgi([(x,y),(x+30,y-12),(x+60,y)],6,.1,.1,c='#8fd0ec') for x,y in zip(r.uniform(0,1000,70),r.uniform(0,1900,70))]
    for h in _AV:
        P=[pr(a,b_) for a,b_ in h]; xs=[p[0] for p in P]; ys=[p[1] for p in P]
        if max(xs)<-50 or min(xs)>W+50 or max(ys)<-50 or min(ys)>H+50: continue
        p=yol(P); q=k.boya(k.mur); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(16); q.setStrokeJoin(skia.Paint.kRound_Join); k.c.drawPath(p,q)
    for h in _AV: P=[pr(a,b_) for a,b_ in h]; p=yol(P); k.c.drawPath(p,k.boya('#e8c98a')); q=k.boya('#e8c98a'); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(3); k.c.drawPath(p,q)
    k.nokta((0,0,W,H),24,lambda x,y:.16,'#a8763a',.35); [ (k.dol([(x-26,y+16),(x,y-28),(x+26,y+16)],'#a8763a',ham=True),k.cizgi([(x-26,y+16),(x,y-28),(x+26,y+16)],7,.9,.9,ham=True)) for x,y in [pr(*q) for q in((24.2,47.6),(25.6,46.6),(23.4,45.5),(25.2,45.6),(9,46.4),(11,46.8),(7.4,45.6),(0.4,42.7))]]
MERK=(57.,)
def pr(lo,la): u=(lo+9.5)/(33.5+9.5); m=lambda q:math.log(math.tan(math.pi/4+math.radians(q)/2)); sc=W/math.radians(43); return u*W,900-(m(la)-m(47.5))*sc*1.0
def f_duvar(k,sd=7):
    "satonun dis duvari, asagida ucurum"
    R(k,0,0,W,H,'#ffb06a'); k.nokta((0,0,420,1200),24,lambda x,y:max(0,.45*(1-y/1000)),'#e0603f',.9); daire(k,130,430,84,'#fff3b8',10)
    k.dol([(0,900),(120,700),(230,860),(360,640),(500,900),(500,1300),(0,1300)],'#8a4a7a',ham=True); k.cizgi([(0,900),(120,700),(230,860),(360,640),(500,900)],11,.8,.8,ham=True); k.dol([(0,1240),(160,1100),(330,1200),(520,1080),(520,H),(0,H)],'#4a2f66',ham=True); k.cizgi([(0,1240),(160,1100),(330,1200),(520,1080)],11,.8,.8,ham=True); [k.cizgi([(x,H),(x,1500-(x*37)%120)],20,.9,.1,c='#241a3c') or k.dol([(x-46,1700),(x,1440-(x*37)%120),(x+46,1700)],'#33244f',ham=True) for x in range(20,480,70)]
    P=[(330,0),(400,H),(W,H),(W,0)]; k.kes(yol(P)); tas(k,300,0,W,H,'#7a6f9a',sd,96); k.nokta((300,0,W,H),26,lambda x,y:max(0,.5*(x-650)/430),'#2a2348',.9); k.bit(); k.cizgi([(330,0),(400,H)],18,.9,.9,ham=True); r=np.random.default_rng(3); [k.dol([(x,y),(x+80,y-10),(x+92,y+26),(x+10,y+34)],'#a89fc0',ham=True) or k.cizgi([(x,y),(x+80,y-10),(x+92,y+26),(x+10,y+34),(x,y)],9,.9,.9,ham=True) for x,y in((420,420),(700,620),(500,900),(860,980),(560,1300),(800,1420),(460,1660),(760,150))]
def f_kont(k):
    "Kont'un odasi: tozlu esya, altin yigini, pencere"
    tas(k,0,0,W,1262,'#5f6a8f',5); k.nokta((0,0,W,900),26,lambda x,y:max(0,.5*(1-y/900)),'#252a4a',.9); P=sivri(300,300,260,940); PP=[(300+(a-300)*1.16,600+(b_-600)*1.08) for a,b_ in P]; k.dol(PP,'#8f96b8',ham=True); k.cizgi(PP,12,.9,.9,ham=True); k.dol(P,'#ffc07a',ham=True); k.kes(yol(P)); k.nokta((150,260,450,940),20,lambda x,y:max(0,.45*(1-(y-260)/600)),'#ff7a4a',.9); k.dol([(140,940),(140,820),(230,740),(320,820),(400,750),(460,800),(460,940)],'#7a4a7a',ham=True); k.bit(); k.cizgi(P+[P[0]],12,.9,.9,ham=True)
    for s_ in(0,1): Q=[(520,190),(560,190),(600,700),(570,960),(500,960),(470,700)] if s_ else [(40,190),(90,190),(130,700),(90,960),(20,960),(0,700)]; k.dol(Q,'#6a1c34'); k.cizgi(Q,11,kapali=True)
    kutu(k,650,470,1060,1262,'#5a3a2a','#3a241a',14); kutu(k,690,520,1020,860,'#6b4630','#4a2e20',9); kutu(k,690,900,1020,1200,'#6b4630','#4a2e20',9); [daire(k,850,y,14,'#c0a060',5) for y in(690,1050)]
    for x,y,r_ in((1060,470,190),(650,470,120),(0,190,170)): 
        for i in range(5): a=(.5+i/4*.5)*math.pi if x>800 else (i/4*.5)*math.pi; k.cizgi([(x,y),(x+r_*math.cos(a),y+r_*math.sin(a))],4,.9,.6,c='#d8dcf0',ham=True)
        for q in(.4,.7,.95): k.cizgi([(x+r_*q*math.cos(a),y+r_*q*math.sin(a)) for a in np.linspace(.5*math.pi if x>800 else 0,math.pi if x>800 else .5*math.pi,7)],4,.8,.8,c='#d8dcf0')
    zemin_d(k,1262,'#6a4a3a','#2a1814')
def f_mahzen(k):
    tas(k,0,0,W,1262,'#4f5a78',9,82,'#1c2238'); k.nokta((0,0,W,1000),26,lambda x,y:max(0,.55*(1-y/1000)),'#161b34',.95)
    for x in(-60,540,1140): q=[(x+320*math.cos(a),700+560*math.sin(a)) for a in np.linspace(-math.pi,0,24)]; k.cizgi(q,84,.95,.95,ham=True); k.cizgi(q,60,.95,.95,ham=True,c='#7a86a8'); 
    for x in(240,840): kutu(k,x-50,690,x+50,1262,'#7a86a8','#56607f',13); kutu(k,x-74,660,x+74,712,'#8f9abc','#66708f',12)
    for x,y,s in((60,1262,1.),(1010,1262,1.),(980,1130,.9),(90,1130,.86)): sandik(k,x,y,230*s,130*s)
    zemin_d(k,1262,'#4a4458','#151226')
def sandik(k,x,y,w,h,c='#9a6a3e',g='#6b4526',nl=1):
    kutu(k,x-w/2,y-h,x+w/2,y,c,g,12); [k.cizgi([(x-w/2,y-h*q),(x+w/2,y-h*q)],7,.9,.9,ham=True) for q in(.33,.66)]; [kutu(k,x+a*w*.38-w*.045,y-h,x+a*w*.38+w*.045,y,koyu(c,.8),None,8) for a in(-1,1)]; nl and [k.c.drawCircle(x+a*w*.38,y-h*q,5,k.boya(k.mur)) for a in(-1,1) for q in(.16,.5,.83)]
def kurek(k,x,y,a=0,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); k.cizgi([(0,-20),(0,430)],40,.95,.95,ham=True); k.cizgi([(0,-20),(0,430)],22,.95,.95,ham=True,c='#b8743e'); k.cizgi([(-46,430),(46,430)],38,.9,.9,ham=True); k.cizgi([(-42,430),(42,430)],20,.9,.9,ham=True,c='#8a5530'); P=[(-84,-20,1),(84,-20,1),(88,-150),(50,-236),(0,-262),(-50,-236),(-88,-150)]; k.dol(P,'#a8b4cc'); k.kes(P); k.dol([(10,0),(120,0),(120,-280),(20,-280),(34,-130)],'#6f7a96'); k.bit(); k.cizgi(P,13,kapali=True); k.cizgi([(-54,-60),(-58,-150),(-30,-210)],10,.1,.1,c='#ffffff'); c.restore()
def mum(k,x,y,t,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); q=math.sin; kutu(k,-15,-70,15,20,'#fff6dc','#d8c8a0',8); k.cizgi([(-44,24),(44,24)],22,.8,.8); k.cizgi([(-40,24),(40,24)],10,.8,.8,c='#ffc83a'); P=[(-12,-76),(-14,-100),(0,-138+9*q(t*13)),(14,-100),(12,-76)]; k.dol(P,'#ffb52e'); k.cizgi(P,8,kapali=True); k.dol([(-6,-78),(-6,-96),(0,-112+6*q(t*13)),(6,-96),(6,-78)],'#fffbe0'); c.restore()
