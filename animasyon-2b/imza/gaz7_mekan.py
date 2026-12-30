from motor import *
GN,GN2='#1b2a5e','#0f1a40'
def kemer(k,x,w,ust,alt,c,g=None,kal=12):
    h=w/2; y=ust+w*.55; P=[(x-h,alt)]+[(x-h,y),(x-h*.98,y-w*.18),(x-h*.62,ust+w*.18),(x,ust),(x+h*.62,ust+w*.18),(x+h*.98,y-w*.18),(x+h,y)]+[(x+h,alt)]
    k.dol(P,c,ham=True); 
    if g: k.kes(yol(P)); R(k,x+h*.45,ust,x+h+4,alt+4,g); k.bit()
    k.cizgi(P,kal,.9,.9,ham=True); return P
def cini(k,x0,x1,y,h=46,a='#1f8aa0',b='#ffd64a'):
    R(k,x0,y,x1,y+h,a); n=int((x1-x0)/h); [k.dol([(x0+(i+.5)*h,y+6),(x0+(i+1)*h-6,y+h/2),(x0+(i+.5)*h,y+h-6),(x0+i*h+6,y+h/2)],b,ham=True) for i in range(n)]; [k.c.drawCircle(x0+(i+.5)*h,y+h/2,7,k.boya('#c9281e')) for i in range(n)]; k.cizgi([(x0,y),(x1,y)],9,.9,.9,ham=True); k.cizgi([(x0,y+h),(x1,y+h)],9,.9,.9,ham=True)
def f_gece_avlu(k):
    "gece medrese avlusu: ay, kubbe, minare, revak, tas zemin"
    R(k,0,0,W,H,'#141f52'); k.nokta((0,0,W,1000),26,lambda x,y:max(0,.46*(y/900)),'#2f4aa0',.9); r=np.random.default_rng(5)
    for i in range(46): x,y=r.uniform(0,W),r.uniform(20,560); q=r.uniform(3,8); k.dol([(x,y-q*2),(x+q*.4,y-q*.4),(x+q*2,y),(x+q*.4,y+q*.4),(x,y+q*2),(x-q*.4,y+q*.4),(x-q*2,y),(x-q*.4,y-q*.4)],'#fff3b8',ham=True)
    daire(k,250,330,104,'#fff0b0',11); k.c.save(); k.c.clipPath(yol([(250+93*math.cos(a),330+93*math.sin(a)) for a in np.linspace(0,6.28,40)]),True); [k.c.drawCircle(x,y,q,k.boya('#e8cf80')) for x,y,q in((215,300,20),(285,365,28),(270,285,12),(225,380,14))]; k.bit()
    # minare + kubbe
    kutu(k,905,330,985,1000,'#3a4a8a','#263468',11); kutu(k,880,520,1010,560,'#4a5ca0','#2f3f78',10); [k.cizgi([(885+i*20,560),(885+i*20,600)],7,.8,.8,ham=True) for i in range(7)]; k.dol([(900,330),(945,190),(990,330)],'#1f8aa0',ham=True); k.cizgi([(900,330),(945,190),(990,330)],11,.9,.9,ham=True); k.cizgi([(945,190),(945,150)],9,.9,.9,c='#ffd64a',ham=True)
    D=[(470,760),(462,640),(520,540),(620,470),(660,430),(700,470),(800,540),(858,640),(850,760)]; k.dol(D,'#1f8aa0'); k.kes(D); k.dol([(720,430),(900,560),(900,780),(740,780),(770,600)],'#14606f'); [k.cizgi([(660,440),(x,770)],7,.3,.8) for x in(530,600,720,790)]; k.bit(); k.cizgi(D,13); k.cizgi([(660,430),(660,372)],10,.9,.9,c='#ffd64a',ham=True)
    # revak
    kutu(k,-20,740,W+20,1262,'#5a5a9a','#5a5a9a',12); r=np.random.default_rng(2)
    for i in range(70): x,y=r.uniform(0,W),r.uniform(800,1240); k.cizgi([(x,y),(x+46,y)],5,.8,.8,c='#434380',ham=True)
    cini(k,0,W,744)
    for x in(110,360,610,860,1110): kemer(k,x,216,822,1262,'#c8c0e0','#9a90c0',11); kemer(k,x,168,866,1262,'#20204a','#17173a',10)
    for x in(360,860): k.kes(yol([(x-78,1262),(x-78,960),(x,880),(x+78,960),(x+78,1262)])); [R(k,x-78,y,x+78,y+12,'#8a5a3a') for y in(1040,1130,1220)]; [kutu(k,x-72+i*18,y-52-(i*7)%22,x-56+i*18,y,['#8a2a3a','#2f6a8a','#b8862a','#3f7a5a'][(i*3+y)%4],None,5) for y in(1040,1130,1220) for i in range(8)]; k.bit()
    # zemin
    R(k,0,1262,W,H,'#4a4f92'); k.cizgi([(0,1262),(W,1262)],13,.9,.9,ham=True); f=lambda X,Y:540+(X-540)*(1+(Y-1262)/460)
    for i in range(8):
        y0,y1=1262+84*i,1346+84*i; k.cizgi([(0,y1),(W,y1)],6,.9,.9,ham=True,c='#2c2f66')
        for j in range(-7,13): X=j*150+(i%2)*75; k.cizgi([(f(X,y0),y0),(f(X,y1),y1)],6,.9,.9,ham=True,c='#2c2f66'); (i*5+j*3)%7==0 and k.dol([(f(X,y0),y0),(f(X+150,y0),y0),(f(X+150,y1),y1),(f(X,y1),y1)],'#5a60a8',.7,ham=True)
    k.nokta((0,1262,W,H),24,lambda x,y:.40*max(0,(y-1400)/520),'#23265a')
def isik(k,x,y,r,g=1.):
    p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial((x,y),r,[skia.Color(255,214,90,int(200*g)),skia.Color(255,170,60,int(110*g)),skia.Color(255,150,40,0)],[0,.45,1])); p.setBlendMode(skia.BlendMode.kScreen); k.c.drawCircle(x,y,r,p); k.nokta((x-r,y-r,x+r,y+r),24,lambda a,b:max(0,.42*(1-math.hypot(a-x,b-y)/(r*.85))),'#ffe27a',.55)
def fener(k,x,y,s=1.,sl=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(sl); c.scale(s,s); k.cizgi([(0,0),(0,40)],9,.9,.9); p=k.boya(k.mur); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(10); c.drawCircle(0,20,24,p); k.dol([(-46,84),(0,38),(46,84)],'#c98a2a',ham=True); k.cizgi([(-46,84),(0,38),(46,84),(-46,84)],10,.9,.9,ham=True)
    B=[(-42,84),(42,84),(54,130),(42,200),(-42,200),(-54,130)]; k.dol(B,'#ffe27a',ham=True); k.dol([(-16,186),(-22,150),(0,104),(22,150),(16,186)],'#ff8a2a'); k.dol([(-8,184),(-10,160),(0,136),(10,160),(8,184)],'#fffbe0'); [k.cizgi([(a,84),(a*1.28,130),(a,200)],8,.9,.9,ham=True) for a in(-20,20)]; k.cizgi(B+[B[0]],11,.9,.9,ham=True); kutu(k,-50,200,50,222,'#c98a2a','#8a5a1a',9); c.restore()
def ok(k,x,y,a,L=250,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); k.cizgi([(-L,0),(0,0)],15,.95,.95,ham=True); k.cizgi([(-L,0),(-6,0)],6,.95,.95,c='#e8c88a',ham=True); [ (k.dol([(-L-6,0),(-L-34,e*26),(-L+34,e*26),(-L+62,0)],'#e0402a',ham=True),k.cizgi([(-L-6,0),(-L-34,e*26),(-L+34,e*26),(-L+62,0)],7,.9,.9,ham=True)) for e in(-1,1)]; c.restore()
def yay_(k,x,y,a,s=1.,ger=0.):
    "yay: tutamak (x,y); kiris solda; ger = kirisin cekilmesi"
    c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); P=[(-70,-250),(-20,-215),(10,-130),(-14,0),(10,130),(-20,215),(-70,250)]; k.cizgi([(-66,-246),(-66-ger,0),(-66,246)],7,.9,.9,ham=True); k.cizgi(P,34,.45,.45); k.cizgi(P,19,.45,.45,c='#b8622a'); [k.cizgi([(-22,v),(0,v)],22,.9,.9,c='#7a2a1a') for v in(-20,0,20)]; c.restore()
def hedef(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); [k.cizgi([(0,-60),(a*110,230)],22,.9,.9,ham=True) or k.cizgi([(0,-60),(a*110,230)],10,.9,.9,c='#a8703a',ham=True) for a in(-1,1)]; [daire(k,0,0,r,cc,8) for r,cc in((128,'#fff4e0'),(98,'#e0402a'),(68,'#fff4e0'),(38,'#e0402a'))]; c.restore()
# ---------- gunduz mekanlari ve esyalar ----------
KR_=['#8a2a3a','#2f6a8a','#b8862a','#3f7a5a','#6a3f8a','#c9562c']
def raf(k,x0,x1,ys,sd=1,h=96):
    r=np.random.default_rng(sd)
    for y in ys:
        x=x0+8
        while x<x1-26: w=r.uniform(20,36); q=h*r.uniform(.68,1); c=KR_[r.integers(0,6)]; kutu(k,x,y-q,x+w,y,c,koyu(c,.65),6); k.cizgi([(x+4,y-q*.75),(x+w-4,y-q*.75)],5,.9,.9,ham=True,c='#ffd98a'); x+=w+3
        kutu(k,x0,y,x1,y+18,'#8a5530',None,8)
def zemin_tas(k,y,c,c2,cz):
    R(k,0,y,W,H,c); f=lambda X,Y:540+(X-540)*(1+(Y-y)/480); k.cizgi([(0,y),(W,y)],13,.9,.9,ham=True)
    for i in range(8):
        y0,y1=y+84*i,y+84*(i+1)
        for j in range(-7,13): (i+j)%2==0 and k.dol([(f(j*150-150,y0),y0),(f(j*150,y0),y0),(f(j*150,y1),y1),(f(j*150-150,y1),y1)],c2,ham=True)
        k.cizgi([(0,y1),(W,y1)],5,.9,.9,ham=True,c=cz)
def f_oda(k,ton=0):
    "medrese odasi: kemerli kitaplik, kafesli pencere, cini kusak"
    A_,N_,B_=[('#f0c06a','#d98a3a','#c98a4a'),('#e8906a','#b8504a','#b0603a'),('#7fb8b0','#3f8a8a','#5f9a94')][ton]
    R(k,0,0,W,1262,A_); k.nokta((0,0,W,900),24,lambda x,y:max(0,.42*(1-y/850)),N_,.9); R(k,0,0,W,90,'#6b3f24'); [kutu(k,x,60,x+54,170,'#8a5530','#5f3a1c',9) for x in range(20,1080,176)]; k.cizgi([(0,90),(W,90)],10,.9,.9,ham=True); cini(k,0,W,190,54)
    for x in(210,870):
        kemer(k,x,330,300,1262,B_,koyu(B_,.8),13); P=kemer(k,x,264,346,1262,'#4a2a1c',None,10); k.kes(yol(P)); raf(k,x-132,x+132,(640,770,900,1030,1160,1262),int(x)); k.bit()
    kemer(k,540,270,360,980,'#8a5530',None,13); P=kemer(k,540,214,404,960,'#9fdcf0',None,10); k.kes(yol(P)); k.dol([(420,960),(420,830),(500,790),(560,840),(640,780),(660,960)],'#6fae6a',ham=True); [k.cizgi([(433+i*54-300,380),(433+i*54+300,980)],7,.9,.9,ham=True,c='#7a4526') or k.cizgi([(433+i*54+300,380),(433+i*54-300,980)],7,.9,.9,ham=True,c='#7a4526') for i in range(-4,9)]; k.bit(); k.cizgi(P,10,.9,.9,ham=True); kutu(k,395,972,685,1004,'#8a5530',None,9)
    zemin_tas(k,1262,'#d8a868','#c08a4a','#8a5a2a'); H_=[(250,1330),(830,1330),(1040,1760),(40,1760)]; k.dol(H_,'#b0243a',ham=True); k.cizgi(H_+[H_[0]],12,.9,.9,ham=True); H2=[(290,1350),(790,1350),(972,1730),(108,1730)]; k.cizgi(H2+[H2[0]],13,.9,.9,ham=True,c='#ffc83a'); [k.dol([(x,1460),(x+70,1530),(x,1600),(x-70,1530)],c_,ham=True) for x,c_ in((330,'#1f8aa0'),(540,'#ffc83a'),(750,'#1f8aa0'))]
def rahle_masa(k,x0,x1,y,yk=1505):
    kutu(k,x0+24,y+36,x1-24,yk,'#8a5530','#5f3a1c',12); n=max(1,int((x1-x0)/190)); w=(x1-x0-60)/n
    for i in range(n): cx=x0+30+w*(i+.5); q=[(cx,y+62),(cx+w*.34,(y+yk)/2+14),(cx,yk-30),(cx-w*.34,(y+yk)/2+14)]; k.dol(q,'#1f8aa0',ham=True); k.cizgi(q+[q[0]],9,.9,.9,ham=True); k.c.drawCircle(cx,(y+yk)/2+14,13,k.boya('#ffd64a'))
    kutu(k,x0,y,x1,y+40,'#b8743e',None,12); k.cizgi([(x0+18,y+12),(x1-30,y+12)],6,.3,.3,c='#f0b878')
def kitap(k,x,y,w,h,c='#8a2a3a',ad=None,ac=0,b=None,alt=None,kl=.10):
    "kapali kitap, merkezden"
    cv=k.c; cv.save(); cv.translate(x,y); cv.rotate(ac); d=w*kl; k.dol([(w/2,-h/2),(w/2+d,-h/2+d*.7),(w/2+d,h/2+d*.7),(w/2,h/2)],'#f4e6c0',ham=True); k.dol([(-w/2,h/2),(w/2,h/2),(w/2+d,h/2+d*.7),(-w/2+d,h/2+d*.7)],'#d8c690',ham=True); [k.cizgi([(w/2+d*q,-h/2+d*.7*q),(w/2+d*q,h/2+d*.7*q),(-w/2+d*q,h/2+d*.7*q)],max(3,w*.008),.9,.9,ham=True,c='#a8925a') for q in(.33,.66)]; k.cizgi([(w/2,-h/2),(w/2+d,-h/2+d*.7),(w/2+d,h/2+d*.7),(-w/2+d,h/2+d*.7),(-w/2,h/2)],max(7,w*.024),.9,.9,ham=True)
    kutu(k,-w/2,-h/2,w/2,h/2,c,koyu(c,.68),max(8,w*.03)); m=w*.07; q=[(-w/2+m,-h/2+m),(w/2-m,-h/2+m),(w/2-m,h/2-m),(-w/2+m,h/2-m)]; k.cizgi(q+[q[0]],max(4,w*.018),.9,.9,ham=True,c='#ffd64a')
    S_=[(0,-h*.30),(w*.12,-h*.16),(w*.22,0),(w*.12,h*.16),(0,h*.30),(-w*.12,h*.16),(-w*.22,0),(-w*.12,-h*.16)]; (k.dol(S_,'#ffd64a',.95 if not ad else .28),k.cizgi(S_,max(4,w*.016),kapali=True,c=None if not ad else '#ffd64a')); [k.dol([(a*(w/2-m*1.4),e*(h/2-m*1.4)),(a*(w/2-m*4.2),e*(h/2-m*1.4)),(a*(w/2-m*1.4),e*(h/2-m*4.2))],'#ffd64a',ham=True) for a in(-1,1) for e in(-1,1)]
    if ad: b=b or w*.15; [k.yaz(s_,0,(i-(len(ad)-1)/2)*b*1.15,b,'#fff3b8',b*.18) for i,s_ in enumerate(ad)]
    cv.restore()
def acik(k,x,y,s=1.,cev=0.,yazi=1,t=0,c='#8a2a3a'):
    "acik kitap, izleyiciye egik; cev 0-1 sayfa cevrilir"
    cv=k.c; cv.save(); cv.translate(x,y); cv.scale(s,s); k.dol([(-250,40),(-232,-150),(0,-128),(232,-150),(250,40),(0,66)],c,ham=True); k.cizgi([(-250,40),(-232,-150),(0,-128),(232,-150),(250,40),(0,66),(-250,40)],13,.9,.9,ham=True)
    for a in(-1,1):
        P=[(0,-136,1),(a*110,-176),(a*218,-156,1),(a*234,24,1),(a*120,6),(0,48,1)]; k.dol(P,'#fff6dc' if a<0 else '#ecdcb0'); k.cizgi(P,9,kapali=True)
        if yazi: [k.cizgi([(a*34,-116+i*26),(a*110,-136+i*26),(a*(196-(i*37)%50),-122+i*26)],7,.6,.6,c='#6a4a3a' if (i+a)%4 else '#c9281e') for i in range(6)]
    k.cizgi([(0,-136),(0,48)],8,.8,.8,ham=True)
    if 0<cev<1: q=math.cos(math.pi*cev); z=math.sin(math.pi*cev); P=[(0,-136,1),(q*110,-176-90*z),(q*218,-156-110*z,1),(q*234,24-100*z,1),(q*120,6-60*z),(0,48,1)]; k.dol(P,'#fffdf0'); k.cizgi(P,9,kapali=True)
    cv.restore()
def kalem(k,x,y,a=30,s=1.): c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); P=[(0,0),(-13,-34),(-13,-230),(13,-230),(13,-34)]; k.dol(P,'#d9a45a',ham=True); k.dol([(0,0),(-13,-34),(13,-34)],k.mur,ham=True); k.dol([(4,-34),(13,-34),(13,-230),(4,-230)],'#a8703a',ham=True); k.cizgi(P+[P[0]],8,.9,.9,ham=True); [k.cizgi([(-13,v),(13,v)],5,.9,.9,ham=True) for v in(-90,-150)]; c.restore()
def dolu(P_,s): return None
def akce(k,x,y,r,a=0,sahte=0):
    c=k.c; c.save(); c.translate(x,y); c.scale(max(.18,abs(math.cos(a))),1); daire(k,0,0,r,'#ffcf3a' if not sahte else '#9aa0a8',max(5,r*.12)); p=k.boya('#c98a1a' if not sahte else '#5f666e'); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(r*.1); c.drawCircle(0,0,r*.66,p); [k.cizgi([(-r*.34,v*r),(r*.34,v*r)],max(3,r*.1),.8,.8,c='#a86a10' if not sahte else '#4a5058',ham=True) for v in(-.24,0,.24)]; k.cizgi([(-r*.62,-r*.34),(-r*.34,-r*.62)],r*.13,.2,.2,c='#fffbe0' if not sahte else '#dfe4ea'); sahte and k.cizgi([(r*.1,-r*.95),(-r*.1,-r*.5),(r*.16,-r*.2)],max(4,r*.09),.9,.2); c.restore()
def kese(k,x,y,s=1.,on=0):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s)
    if not on: c.save(); c.translate(0,-330); c.scale(1,.30); daire(k,0,0,132,'#7a4a2a',13); daire(k,0,0,104,'#2a160e',8); c.restore()
    else:
        G=[(-128,-326),(-150,-270),(-120,-240),(-190,-140),(-206,-50),(-150,4),(150,4),(206,-50),(190,-140),(120,-240),(150,-270),(128,-326)]; u=[(128*math.cos(a),-330+40*math.sin(a)) for a in np.linspace(0,math.pi,16)]; V=np.vstack([egri(G),np.array(u)]); k.dol(V,'#b8763e',ham=True); k.kes(yol(V)); k.dol([(60,-360),(260,-360),(260,30),(60,30),(110,-120)],'#7f4a22',ham=False); [k.cizgi(q,10,.1,.6) for q in ([(-60,-236),(-90,-140),(-80,-40)],[(20,-236),(24,-130),(10,-30)],[(80,-236),(120,-150),(130,-60)])]; k.bit(); k.cizgi(np.vstack([V,V[:1]]),14,.9,.9,ham=True); k.cizgi([(-124,-244),(0,-222),(124,-244)],26,.9,.9); k.cizgi([(-124,-244),(0,-222),(124,-244)],13,.9,.9,c='#e8c88a'); [k.cizgi([(a*10,-222),(a*50,-170),(a*36,-120)],11,.9,.4) for a in(-1,1)]
    c.restore()
def f_carsi(k):
    R(k,0,0,W,H,'#6fc3d0'); k.nokta((0,0,W,700),24,lambda x,y:max(0,.42*(1-y/700)),'#2f8fa8',.9); [k.c.drawCircle(x,y,q,k.boya('#ffffff',.9)) for x,y,q in((170,250,60),(240,230,76),(320,256,56),(810,170,50),(880,156,64),(950,180,48))]
    kutu(k,-20,430,420,1262,'#f0c98a','#c9985a',13); kutu(k,640,360,W+20,1262,'#e8a86a','#b8743e',13); kemer(k,530,300,470,1262,'#f6dca8','#d8b070',13); kemer(k,530,210,570,1262,'#ffe8b8',None,10); k.dol([(430,1262),(430,1000),(480,930),(530,860),(580,930),(630,1000),(630,1262)],'#e0b878',ham=True); D=[(470,900),(476,830),(530,770),(584,830),(590,900)]; k.dol(D,'#1f8aa0'); k.cizgi(D,9)
    cini(k,-20,420,470); cini(k,640,W+20,400)
    for x,y in((60,580),(230,580),(740,520),(910,520)): kemer(k,x+45,96,y,y+190,'#5a3422',None,9)
    for x0,x1,y,c1 in((-30,400,860,'#c9281e'),(660,1110,820,'#2f7f6a')):
        n=6; w=(x1-x0)/n; [k.dol([(x0+i*w,y),(x0+(i+1)*w,y),(x0+(i+1)*w+(20 if x0>0 else 20)-20,y+110),(x0+(i+.5)*w,y+140),(x0+i*w,y+110)],c1 if i%2 else '#fff4e0',ham=True) for i in range(n)]; [k.cizgi([(x0+i*w,y+110),(x0+(i+.5)*w,y+140),(x0+(i+1)*w,y+110)],8,.8,.8,ham=True) for i in range(n)]; k.cizgi([(x0,y),(x1,y)],12,.9,.9,ham=True); [k.cizgi([(x0+i*w,y),(x0+i*w,y+110)],7,.8,.8,ham=True) for i in range(n+1)]
    for i in range(6): x=700+i*66; [k.c.drawCircle(x+20,1150-j*30,26,k.boya(k.mur)) or k.c.drawCircle(x+20,1150-j*30,19,k.boya(['#e0402a','#f0a02a','#8fb04a'][(i+j)%3])) for j in range(2)]
    kutu(k,660,1160,W+20,1262,'#8a5530','#5f3a1c',11); [kutu(k,20+i*92,1040-(i%2)*40,92+i*92,1262,['#c9763f','#2f6a8a','#b8862a','#8a2a5a'][i],None,10) for i in range(4)]
    zemin_tas(k,1262,'#e8c890','#d8b070','#a8803a')
def f_nehir(k):
    R(k,0,0,W,H,'#ffd08a'); k.nokta((0,0,W,700),24,lambda x,y:max(0,.45*(1-y/700)),'#f08a5a',.9); daire(k,790,330,96,'#fff3b8',10)
    k.dol([(0,760),(160,600),(330,720),(520,560),(740,720),(920,620),(1080,730),(1080,900),(0,900)],'#b87a8a',ham=True); k.cizgi([(0,760),(160,600),(330,720),(520,560),(740,720),(920,620),(1080,730)],11,.8,.8,ham=True)
    R(k,0,820,W,H,'#2f9ab8'); k.cizgi([(0,820),(W,820)],10,.9,.9,ham=True); r=np.random.default_rng(3); [k.cizgi([(x,y),(x+w*.5,y-12),(x+w,y)],8,.1,.1,c='#bff0f8') for x,y,w in zip(r.uniform(0,1000,50),r.uniform(850,1500,50),r.uniform(50,130,50))]; k.nokta((0,1000,W,H),24,lambda x,y:.4*max(0,(y-1000)/500),'#1b6a8a',.9)
    for x in(60,130,960,1030): [k.cizgi([(x+i*16,860),(x+i*16+(i-1)*24,700-i*20)],11,.9,.1,c='#3f7a3a') for i in range(3)]; k.cizgi([(x+8,700),(x+8,630)],24,.8,.8,c='#7a4526')
    B=[(0,1330),(200,1300),(420,1330),(600,1390),(760,1500),(900,1700),(960,H),(0,H)]; k.dol(B,'#e0b06a',ham=False); k.kes(B); k.nokta((0,1300,W,H),24,lambda x,y:.4*max(0,(y-1500)/420),'#b87a3a'); [k.c.drawOval(skia.Rect(x,y,x+60,y+22),k.boya('#c08a4a')) for x,y in((330,1420),(480,1500),(420,1640),(620,1620),(700,1780),(480,1820))]; k.bit(); k.cizgi(B[:-1],15,.8,.8)
def tepeden_talebe(k,x,y,s,c,i,t):
    "arkadan gorunen oturan talebe"
    cv=k.c; cv.save(); cv.translate(x,y+3*math.sin(t*2.3+i*1.7)); cv.scale(s,s); G=[(-92,120),(-86,20),(-50,-26),(50,-26),(86,20),(92,120)]; k.dol(G,c); k.kes(G); k.dol([(30,-40),(120,-40),(120,140),(40,140)],koyu(c,.66)); k.bit(); k.cizgi(G,13); k.dol([(-22,-44),(22,-44),(24,-10),(-24,-10)],'#d58a62',ham=True); S__=[(-62,-60),(-66,-110),(-30,-156),(30,-156),(66,-110),(62,-60),(0,-46)]
    if i%5==3: k.dol(S__,'#a8324a'); k.cizgi(S__,12,kapali=True); k.cizgi([(-62,-70),(0,-56),(62,-70)],22,.9,.9,c='#7a5533')
    else: k.dol(S__,'#fffaf0' if i%3 else '#ffe0a0'); k.kes(S__); k.dol([(20,-170),(80,-170),(80,-40),(30,-40)],'#cfc6b4'); k.bit(); k.cizgi(S__,12,kapali=True); k.cizgi([(-60,-100),(0,-120),(56,-140)],7,.2,.2); k.cizgi([(-56,-70),(10,-86),(62,-106)],7,.2,.2)
    cv.restore()
def takvim(k,x,y,s1,s2,z=1.,ac=-4):
    if z<=.03: return
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(z,z); kutu(k,-150,-130,150,140,'#fffaf0','#e6dcc4',14); R(k,-143,-123,143,-46,'#c9281e'); k.cizgi([(-150,-46),(150,-46)],10,.9,.9,ham=True); k.yaz(s2,0,-85,54,'#ffffff'); k.yaz(s1,0,46,150,k.mur); [daire(k,a,-130,15,'#d8d8de',5) for a in(-80,80)]; c.restore()
