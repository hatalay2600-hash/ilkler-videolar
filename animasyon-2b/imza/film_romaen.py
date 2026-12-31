from motor import *
ayar('romaen',['TOGA','PEE','SOAP','JAR','MONEY','AMMONIA','STOMPED','WHITE','TAXED','DISGUSTING','SMELL','SNIFF','ROME'],dil='en'); SARI_='#e8c23a'
def sutun(k,x,y0,y1,w=70,c='#f2e6cc',g='#cdb88f'):
    R(k,x-w/2,y0,x+w/2,y1,c); R(k,x+w*.16,y0,x+w/2,y1,g); [k.cizgi([(x-w*.28+i*w*.19,y0+20),(x-w*.28+i*w*.19,y1-10)],5,.8,.8,ham=True,c='#a8906a') for i in range(4)]; k.cizgi([(x-w/2,y0),(x-w/2,y1)],10,.9,.9,ham=True); k.cizgi([(x+w/2,y0),(x+w/2,y1)],10,.9,.9,ham=True); [kutu(k,x-w*.78,y,x+w*.78,y+34,c,g,9) for y in(y0-34,y1-20)]
def cati(k,x0,x1,y,h=80): k.dol([(x0-20,y),(x0+30,y-h),(x1-30,y-h),(x1+20,y)],'#c9562c',ham=True); [k.cizgi([(x0-20+(x1-x0+40)*i/9,y),(x0+30+(x1-x0-60)*i/9,y-h)],6,.8,.8,ham=True) for i in range(1,9)]; k.cizgi([(x0-20,y),(x0+30,y-h),(x1-30,y-h),(x1+20,y),(x0-20,y)],11,.9,.9,ham=True); R(k,x0-20,y,x1+20,y+16,'#8a3518'); k.cizgi([(x0-20,y+16),(x1+20,y+16)],8,.9,.9,ham=True)
def f_sokakr(k,ak=0):
    gk,nk,z=[('#5fc3d6','#2f8fb0','#e8d3a0'),('#e0603f','#8a2a55','#b98a78')][ak]; R(k,0,0,W,H,gk); k.nokta((0,0,W,900),24,lambda x,y:max(0,.42*(1-y/800)),nk,.9); k.c.drawCircle(300,400,110,k.boya('#fff3b8' if not ak else '#ffd27a'))
    # uzakta kolezyum
    for r_ in range(3):
        y=690+100*r_; w=250-12*(2-r_); R(k,300-w,y,300+w,y+100,'#e0b27a' if not ak else '#a8604f'); [ (k.c.drawRoundRect(skia.Rect(300-w+20+j*(2*w-20)/8,y+24,300-w+56+j*(2*w-20)/8,y+130),18,18,k.boya('#8a5a35' if not ak else '#5a2f3a')) if y+130<1000 else R(k,300-w+20+j*(2*w-20)/8,y+30,300-w+56+j*(2*w-20)/8,y+96,'#8a5a35' if not ak else '#5a2f3a')) for j in range(8)]; k.cizgi([(300-w,y),(300+w,y)],9,.8,.8,ham=True)
    k.cizgi([(74,890),(74,1000)],9,.8,.8,ham=True)
    D='#f0c98a' if not ak else '#c98a68'; Dg='#c9985a' if not ak else '#8f5648'
    for x0,x1,y in((-60,200,560),(640,1140,420)):
        R(k,x0,y,x1,1240,D); R(k,x0+(x1-x0)*.7,y,x1,1240,Dg); k.cizgi([(x0,y),(x0,1240)],12,.9,.9,ham=True); k.cizgi([(x1,y),(x1,1240)],12,.9,.9,ham=True); cati(k,x0,x1,y); n=max(1,int((x1-x0)/150))
        for i in range(n):
            for j in range(2): x=x0+40+i*(x1-x0-30)/n; yy=y+70+j*200; kutu(k,x,yy,x+74,yy+110,'#5a3a2a' if not ak else '#ffd27a',None,9); k.dol([(x-26,yy-6),(x,yy-6),(x,yy+116),(x-26,yy+116)],'#3f7f6a',ham=True); k.dol([(x+74,yy-6),(x+100,yy-6),(x+100,yy+116),(x+74,yy+116)],'#2f5f50',ham=True); [k.cizgi([(a_,yy-6),(a_+26,yy-6),(a_+26,yy+116),(a_,yy+116),(a_,yy-6)],7,.9,.9,ham=True) for a_ in(x-26,x+74)]
        kutu(k,x0+(x1-x0)*.40,950,x0+(x1-x0)*.40+120,1240,'#7a3f2a','#542818',11)
    for i in range(4): x=670+i*120; k.dol([(x,900),(x+120,900),(x+120,960),(x+60,985),(x,960)],['#c9281e','#fff4e0'][i%2],ham=True); k.cizgi([(x,900),(x,960),(x+60,985),(x+120,960),(x+120,900)],8,.8,.8,ham=True)
    k.cizgi(egri([(200,640),(420,720),(640,560)]),6,.9,.9,ham=True); [(k.dol([(x,y),(x+66,y+4),(x+62,y+100),(x+8,y+104)],c_,ham=True),k.cizgi([(x,y),(x+66,y+4),(x+62,y+100),(x+8,y+104),(x,y)],8,.8,.8,ham=True)) for x,y,c_ in((250,672,'#ffffff'),(350,706,'#e87a8a'),(470,690,'#ffffff'))]
    R(k,0,1240,W,H,z); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True); r=np.random.default_rng(3)
    for i in range(9):
        y=1255+i*i*7+i*28; x=-60-r.uniform(0,80)
        while x<W: w=r.uniform(90,170)*(1+i*.12); h_=24+i*8; k.dol([(x+8,y+4),(x+w-10,y),(x+w-4,y+h_-4),(x+w*.5,y+h_),(x+4,y+h_-5)],['#d8bd88','#cfb07a','#e0c898'][r.integers(0,3)] if not ak else ['#a8776a','#9a6a60','#b58878'][r.integers(0,3)]); k.cizgi([(x+8,y+4),(x+w-10,y),(x+w-4,y+h_-4),(x+w*.5,y+h_),(x+4,y+h_-5)],6,kapali=True,c='#7a5a35'); x+=w
def f_hane(k):
    R(k,0,0,W,1240,'#c9623a'); R(k,0,0,W,250,'#8a2f1c'); R(k,0,250,W,280,'#f2c14a'); k.cizgi([(0,250),(W,250)],9,.9,.9,ham=True); k.cizgi([(0,280),(W,280)],9,.9,.9,ham=True); k.nokta((0,280,W,900),24,lambda x,y:max(0,.38*(1-(y-280)/620)),'#8a3518',.9); r=np.random.default_rng(1)
    for i in range(30): x,y=r.uniform(0,W),r.uniform(320,1200); k.cizgi([(x,y),(x+44,y)],6,.8,.8,c='#9a4424',ham=True)
    for x in(90,540,990): p=skia.Path(); p.moveTo(x-150,1240); p.lineTo(x-150,620); p.arcTo(skia.Rect(x-150,470,x+150,770),180,180,False); p.lineTo(x+150,1240); p.close(); k.c.drawPath(p,k.boya('#5fc3d6' if x==540 else '#6b2a1a')); q=k.boya(k.mur); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(13); k.c.drawPath(p,q)
    k.kes([(392,1238),(392,620),(440,520),(540,472),(640,520),(688,620),(688,1238)]); k.c.drawCircle(600,640,60,k.boya('#fff3b8')); R(k,380,1000,700,1240,'#e0b27a'); [kutu(k,x,y,x+90,1240,'#f0c98a','#c9985a',8) for x,y in((400,900),(560,840),(640,940))]; k.bit(); [sutun(k,x,470,1230,74) for x in(315,765)]
    k.cizgi(egri([(0,360),(270,410),(540,350),(820,410),(W,350)]),8,.9,.9,ham=True)
    for x,y,c_,g_ in((60,376,'#ffffff','#c3cfe0'),(200,398,'#8d2a6b','#5f1848'),(420,372,'#ffffff','#c3cfe0'),(620,364,'#e0b040','#a87a20'),(800,400,'#ffffff','#c3cfe0'),(950,376,'#5b7f9c','#3a566e')): Q=[(x,y),(x+110,y+6),(x+116,y+170),(x+80,y+156),(x+50,y+176),(x+6,y+164)]; k.dol(Q,c_,ham=True); k.dol([(x+70,y+4),(x+110,y+6),(x+116,y+170),(x+80,y+156)],g_,ham=True); k.cizgi(Q+[Q[0]],9,.8,.8,ham=True)
    R(k,0,1240,W,H,'#d8b98a'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True)
    for i in range(8):
        for j in range(-7,13): f=lambda X,Y:540+(X-540)*(1+(Y-1240)/520); y0,y1=1240+85*i,1325+85*i; (i+j)%2==0 and k.dol([(f(j*140-140,y0),y0),(f(j*140,y0),y0),(f(j*140,y1),y1),(f(j*140-140,y1),y1)],'#b98f5c',ham=True)
def f_saray(k):
    R(k,0,0,W,1240,'#7d1f3a'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.4*(1-y/900)),'#4f0f22',.9); R(k,0,180,W,250,'#f2c14a'); [k.cizgi([(0,y),(W,y)],9,.9,.9,ham=True) for y in(180,250)]; [k.cizgi([(x,240),(x,196),(x+40,196),(x+40,224),(x+20,224),(x+20,212)],8,.9,.9,c='#8a2f1c',ham=True) for x in range(10,1080,64)]
    for s_ in(0,1): Q=[(0,250),(330,250),(300,420),(180,640),(60,800),(0,840)]; Q=[(W-x,y) if s_ else (x,y) for x,y in Q]; k.dol(Q,'#c9281e',ham=True); [k.cizgi([(W-a if s_ else a,254),(W-b_ if s_ else b_,c_)],8,.3,.3) for a,b_,c_ in((60,20,800),(130,70,760),(200,130,680),(270,210,560))]; k.cizgi(Q,12,.9,.9,ham=True)
    [sutun(k,x,330,1230,100,'#fff4e0','#d8c0a0') for x in(110,970)]
    daire(k,540,470,120,'#f2c14a',10); daire(k,540,470,96,'#c9281e',7); [k.cizgi([(540,470),(540+78*math.cos(a),470+78*math.sin(a))],15,.3,.1,c='#f2c14a') for a in np.linspace(0,6.28,13)[:-1]]
    R(k,0,1240,W,H,'#f0e6da'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True)
    for i in range(8):
        for j in range(-7,13): f=lambda X,Y:540+(X-540)*(1+(Y-1240)/520); y0,y1=1240+85*i,1325+85*i; (i+j)%2==0 and k.dol([(f(j*140-140,y0),y0),(f(j*140,y0),y0),(f(j*140,y1),y1),(f(j*140-140,y1),y1)],'#a8607a',ham=True)
def kup(k,x,y,s=1.,dolu=.7,tit=0,t=0):
    c=k.c; c.save(); c.translate(x+tit*3*math.sin(t*50),y); c.scale(s,s); [ (k.cizgi([(a*120,-330),(a*190,-300),(a*180,-210),(a*140,-190)],40,.9,.9),k.cizgi([(a*120,-330),(a*190,-300),(a*180,-210),(a*140,-190)],20,.9,.9,c='#c9763f')) for a in(-1,1)]
    G=[(-90,-380),(-86,-340),(-140,-260),(-164,-150),(-120,-40),(-70,0),(70,0),(120,-40),(164,-150),(140,-260),(86,-340),(90,-380)]; k.dol(G,'#d98a4a'); k.kes(G); k.dol([(30,-400),(190,-400),(190,20),(30,20),(80,-150)],'#a85a2a'); R(k,-200,-250,200,-214,'#7a3318'); [k.cizgi([(q,-248),(q+18,-218),(q+36,-248)],9,.9,.9,c='#f2c14a',ham=True) for q in range(-190,190,36)]; k.cizgi([(-120,-200),(-134,-140),(-110,-70)],16,.1,.1,c='#ffc890'); k.bit(); k.cizgi(G,14,kapali=True); c.save(); c.translate(0,-382); c.scale(1,.26); daire(k,0,0,112,'#c9763f',12); daire(k,0,0,86,'#5a2c14',10); dolu and c.drawCircle(0,14,66,k.boya(SARI_)); c.restore(); c.restore()
def koku(k,x,y,t,n=3,c='#b8d94a',s=1.):
    for i in range(n): u=(t*.6+i/n)%1; P=[(x+(i-(n-1)/2)*54*s+18*math.sin(j*1.3+t*5+i),y-(j*26+90*u)*s) for j in range(6)]; k.cizgi(P,(20*(1-u)+13)*s,.1,.1); k.cizgi(P,(10*(1-u)+4)*s,.1,.1,c=c)
def tekne(k,x,y,w,on=0,c=SARI_):
    h=w*.20
    if not on: k.c.save(); k.c.translate(x,y-h*1.3); k.c.scale(1,.24); daire(k,0,0,w/2+10,'#8f8272',12); k.c.drawCircle(0,0,w/2-14,k.boya(c)); k.c.restore()
    else: Q=[(x-w/2-10,y-h*1.3),(x-w/2+4,y-h*.55),(x-w*.40,y+h*.1),(x+w*.40,y+h*.1),(x+w/2-4,y-h*.55),(x+w/2+10,y-h*1.3)]; ust=[(x+(w/2+6)*math.cos(a),y-h*1.3+(w/2)*.24*math.sin(a)) for a in np.linspace(0,math.pi,20)]; V=np.vstack([egri(Q),np.array(ust)]); k.dol(V,'#c9bba6',ham=True); k.kes(yol(V)); k.dol([(x+w*.16,y-h*2),(x+w,y-h*2),(x+w,y+h),(x+w*.12,y+h)],'#96877a',ham=True); k.bit(); k.cizgi(np.vstack([V,V[:1]]),13,.9,.9,ham=True)
def sicra(k,x,y,t,w,hz=2.4,c=SARI_,g=1.):
    for j in range(2):
        u=((t*hz*2+j)%2)/1.; 
        if u<1:
            r=np.random.default_rng(int(t*hz*2+j)); 
            for i in range(9): a=r.uniform(-2.7,-.45); v=r.uniform(180,420)*g; X=x+(-1)**(int(t*hz*2+j))*w*.14+v*math.cos(a)*u; Y=y+v*math.sin(a)*u*1.2+420*u*u*g; q=r.uniform(8,20)*(1-u*.5); k.c.drawCircle(X,Y,q+5,k.boya(k.mur)); k.c.drawCircle(X,Y,q,k.boya(c))
def tepin(t,hz=2.4): a=math.sin(6.283*t*hz); return dict(aysol=(-52,-70*max(0,a)),aysag=(52,-70*max(0,-a)),kalca=(8*a,-10*abs(a)+16),etek=6*a,egim=3*a,ciplak_ayak=1)
def yikayan(k,ad,x,y,s,t,w,I=None,c=SARI_,**p):
    a=math.sin(6.283*t*2.4); tekne(k,x,y,w,0,c); P=dict(**tepin(t),I=I or dict(gul=.8,agiz=.25,goz=-.5),yaw=.2,sol=(-190,210+40*a),sag=(190,210-40*a),dirsek=(1,-1),elt=('yumruk','yumruk')); P.update(p); insan(k,ad,x,y-w*.10,s,P); tekne(k,x,y,w,1); sicra(k,x,y-w*.27,t,w,c=c)
TOGA=[(-150,-10),(-60,-34),(60,-30),(150,-6),(170,180),(150,420),(90,396),(30,428),(-40,398),(-100,430),(-160,404),(-172,180)]
def elbise(k,x,y,s=1.,leke=0,ac=0,dalga_=0,t=0,par=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); T=[(a+dalga_*12*math.sin(t*6+b*.012),b) for a,b in TOGA]; k.dol(T,'#fffdf5' if not leke else '#efe2bd'); k.kes(T); k.dol([(60,-60),(200,-60),(200,460),(70,460),(104,180)],'#c3cfe0' if not leke else '#cdb98a'); [k.cizgi([(q,10),(q*1.25+10,400)],9,.1,.5,c='#8fa0ba' if not leke else '#a08a58') for q in(-90,-30,40,100)]; leke and [k.dol([(a-r,b),(a,b-r*.8),(a+r,b),(a+r*.4,b+r),(a-r*.6,b+r*.8)],'#8a6a35',.8) for a,b,r in((-70,110,34),(40,210,44),(-40,310,30),(100,90,24))]; k.bit(); k.cizgi(T,14,kapali=True); k.cizgi([(-60,-32),(0,-4),(60,-28)],11,.7,.7)
    if par: [(k.dol([(a,b-q),(a+q*.22,b-q*.22),(a+q,b),(a+q*.22,b+q*.22),(a,b+q),(a-q*.22,b+q*.22),(a-q,b),(a-q*.22,b-q*.22)],'#ffe03a',ham=True),k.cizgi([(a,b-q),(a+q*.22,b-q*.22),(a+q,b),(a+q*.22,b+q*.22),(a,b+q),(a-q*.22,b+q*.22),(a-q,b),(a-q*.22,b-q*.22),(a,b-q)],7,.9,.9,ham=True)) for a,b,q in((-150,40,60*(.7+.3*math.sin(t*9))),(130,300,50*(.7+.3*math.sin(t*9+2))),(110,-30,40*(.7+.3*math.sin(t*9+4))))]
    c.restore()
def para(k,x,y,r,a=0): c=k.c; c.save(); c.translate(x,y); c.scale(max(.15,abs(math.cos(a))),1); daire(k,0,0,r,'#ffcf3a',max(5,r*.12)); p=k.boya('#c98a1a'); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(r*.09); c.drawCircle(0,0,r*.70,p); P=[(-r*.2,r*.42),(-r*.28,-r*.1),(-r*.05,-r*.44),(r*.24,-r*.26),(r*.30,0),(r*.2,r*.12),(r*.22,r*.42)]; k.dol(P,'#e0a02a'); k.cizgi(P,max(3,r*.07),kapali=True,c='#8a5a10'); k.cizgi([(-r*.62,-r*.34),(-r*.34,-r*.62)],r*.12,.2,.2,c='#fff6c8'); c.restore()
# --- sahneler
def f_raf(k):   # camasircinin dukkani: raflarda kumas ve testiler
    R(k,0,0,W,1240,'#5f8f6a'); k.nokta((0,0,W,1000),24,lambda x,y:max(0,.4*(1-y/1000)),'#2f5a44',.9); R(k,0,0,W,120,'#7a4a2a'); [k.cizgi([(x,0),(x,120)],8,.9,.9,ham=True) for x in range(60,1080,170)]; k.cizgi([(0,120),(W,120)],12,.95,.95,ham=True); r=np.random.default_rng(4)
    for y in(420,700,980):
        kutu(k,-20,y,1100,y+34,'#b9824a','#8a5a30',12); [k.dol([(x,y+34),(x+30,y+34),(x,y+80)],'#8a5a30',ham=True) for x in(120,540,940)]; x=30
        while x<1040:
            w=r.uniform(90,130); c_=['#fffdf5','#8d2a6b','#e8c23a','#4f7f9c','#d9643a','#c9d3e6'][r.integers(0,6)]
            if r.random()<.55: [ (kutu(k,x,y-34*(j+1),x+w,y-34*j,c_ if j%2==0 else koyu(c_,.86),None,9)) for j in range(int(r.integers(2,5)))]
            else: Q=[(x+20,y),(x+2,y-60),(x+30,y-120),(x+30,y-150),(x+w-30,y-150),(x+w-30,y-120),(x+w-2,y-60),(x+w-20,y)]; k.dol(Q,'#d9864a'); k.kes(Q); k.dol([(x+w*.6,y-170),(x+w+20,y-170),(x+w+20,y+10),(x+w*.55,y+10)],'#a8592a',ham=True); k.bit(); k.cizgi(Q,11,kapali=True); k.cizgi([(x+8,y-70),(x+w-8,y-70)],8,.4,.4,c='#7a3a1a')
            x+=w+18
    R(k,0,1240,W,H,'#c9a070'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.4,H)],8,.9,.9,ham=True,c='#94683c') for x in range(-300,1400,150)]
def f_avlu(k):   # acik avlu: kemerler, gok, havuz
    R(k,0,0,W,1240,'#8fd8f0'); k.nokta((0,0,W,700),24,lambda x,y:max(0,.4*(1-y/700)),'#3f9fc8',.9); [k.c.drawCircle(a,b,r_,k.boya('#ffffff')) for a,b,r_ in((820,150,60),(890,170,76),(970,160,56),(120,250,44),(180,240,58))]
    R(k,0,520,W,1240,'#f0d2a0'); R(k,0,520,W,570,'#c9562c'); [k.cizgi([(x,480),(x-20,570)],9,.9,.9,ham=True,c='#8a3518') for x in range(20,1100,56)]; k.cizgi([(0,570),(W,570)],12,.95,.95,ham=True); k.cizgi([(0,520),(W,520)],11,.95,.95,ham=True)
    for x in range(20,1080,210): P=[(x,1240),(x,820)]+[(x+80-80*math.cos(a),820-90*math.sin(a)) for a in np.linspace(0,math.pi,14)]+[(x+160,820),(x+160,1240)]; k.dol(P,'#7a3f2a',ham=True); k.dol([(x+30,1240),(x+30,860),(x+130,860),(x+130,1240)],'#5a2a1c',ham=True); k.cizgi(P,13,.9,.9,ham=True); [k.cizgi([(x+80-80*math.cos(a),820-90*math.sin(a)),(x+80-104*math.cos(a),820-116*math.sin(a))],7,.8,.8,ham=True) for a in np.linspace(.3,2.84,6)]
    [k.cizgi([(a,640),(b,660)],7,.9,.9,ham=True) for a,b in((0,1080),)]; [(k.dol([(x,644),(x+80,646),(x+74,760),(x+8,764)],c_,ham=True),k.cizgi([(x,644),(x+80,646),(x+74,760),(x+8,764),(x,644)],9,.9,.9,ham=True)) for x,c_ in((40,'#ffffff'),(170,'#8d2a6b'),(840,'#ffffff'),(960,'#e8c23a'))]
    R(k,0,1240,W,H,'#d9cbb0'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.4,H)],8,.9,.9,ham=True,c='#a8967a') for x in range(-300,1400,190)]; [k.cizgi([(0,y),(W,y)],8,.95,.95,ham=True,c='#a8967a') for y in(1330,1470,1660,1880)]
def f_teras(k):   # Roma'ya bakan teras, aksamustu
    R(k,0,0,W,1240,'#ffc67a'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.4*(1-y/900)),'#e8794a',.9); k.c.drawCircle(280,520,130,k.boya('#fff3b8')); T_=egri([(-40,760),(160,690),(380,740),(620,650),(860,720),(1120,660)]); k.dol(np.vstack([T_,[(1120,1240),(-40,1240)]]),'#c98a68',ham=True); k.cizgi(T_,11,.5,.5,ham=True); r=np.random.default_rng(8)
    for x in range(-30,1080,104): y=float(790+r.uniform(-30,70)); w=96; c_=['#f7e0b0','#e8b88a','#f0cfa0'][r.integers(0,3)]; kutu(k,x,y,x+w,1240,c_,koyu(c_,.82),10); Q=[(x-12,y),(x+w/2,y-52),(x+w+12,y)]; k.dol(Q,'#c9562c',ham=True); k.cizgi(Q+[Q[0]],10,.9,.9,ham=True); [kutu(k,x+a,y+34,x+a+22,y+76,'#7a3f2a',None,6) for a in(16,56)]
    for x in(790,870,950,1030): R(k,x-16,560,x+16,720,'#fff4dc'); k.cizgi([(x-16,560),(x-16,720)],7,.9,.9,ham=True); k.cizgi([(x+16,560),(x+16,720)],7,.9,.9,ham=True)
    Q=[(756,560),(910,480),(1070,560)]; k.dol(Q,'#fff4dc',ham=True); k.cizgi(Q+[Q[0]],11,.9,.9,ham=True); kutu(k,756,716,1070,744,'#e8d3a8',None,10)
    for x in range(20,1080,96): Q=[(x,1240),(x+10,1180),(x-6,1130),(x+12,1080),(x+44,1080),(x+62,1130),(x+46,1180),(x+56,1240)]; k.dol(Q,'#fff4dc'); k.cizgi(Q,10,.8,.8)
    kutu(k,-20,1040,1100,1086,'#fff4dc','#d8c8a0',13); R(k,0,1240,W,H,'#b9684a'); k.cizgi([(0,1240),(W,1240)],14,.95,.95,ham=True); [k.cizgi([(540+(x-540)*.8,1240),(540+(x-540)*2.4,H)],8,.9,.9,ham=True,c='#853f2a') for x in range(-300,1400,150)]; [k.cizgi([(0,y),(W,y)],8,.95,.95,ham=True,c='#853f2a') for y in(1320,1440,1610,1820)]
def s1(k,t,L):
    kam(k,1.08-.05*t/L,640,850); fon(k,'hane',f_hane); yikayan(k,'fulon',700,1440,.98,t,560,dict(gul=1,agiz=.4+.2*math.sin(t*9),goz=-.3,kas=.3,kir=kirp(t,1.2,2.3)),sol=(-60,240+30*math.sin(t*15)),sag=(70,240-30*math.sin(t*15)),dirsek=(1,-1)); elbise(k,700,1240,.55,1,0,1,t) if 0 else None; (koku(k,440,900,t,2),koku(k,985,900,t+.4,2)) if t>.6 else None
    [k.cizgi(q,60,.9,.9,ham=0,c=None) or k.cizgi(q,42,.9,.9,c='#fffdf5') for q in ([(520,1330+8*math.sin(t*15)),(610,1300),(700,1330),(800,1296),(880,1330+8*math.sin(t*15+2))],)]; tekne(k,700,1440,560,1)
    etiket(k,330,250,'ROME','2,000 YEARS AGO',88,min(1.08,yay(t,.1,2.6,8)),-4); efekt(k,'SPLAT!',860,1010,130,'#ffe03a',t-.9,9)
def yakin(k,ad,x,yb,I,yaw=0,s=2.25,**p): insan(k,ad,x,yb+1000*s-0,s,dict(I=I,yaw=yaw,**({'sol':(-150,330),'sag':(150,330)}|p)))
def s2(k,t,L):
    kam(k,1+.05*t/L,600,800); fon(k,'z2',lambda q:isin(q,600,800,'#2f7f86','#3f9aa0',28,'#ffe27a',900)); sk=min(1.15,yay(t,.55)); yakin(k,'romali',640,360,dict(kas=.1+.9*sk,goz=-.7+1.6*sk,agiz=max(.02,.75*sk),bakis=(-.2+.2*sk,.6*(1-sk)),ter=t if t>.8 else 0),-.1,2.3,sol=(-84,140),sag=(84,140),dirsek=(1,-1)); elbise(k,640,1190,1.45,0,0,1,t); [elcik(k,(640+a*200,1160),0,'yumruk',KADRO['romali'],-a,2.5) for a in(-1,1)]; koku(k,430,1130,t,2,s=1.2); koku(k,860,1130,t+.3,2,s=1.2); efekt(k,'WHAT?!',300,300,170,'#ffe03a',t-.6,-9)
def sabun(k,x,y,s,t): c=k.c; c.save(); c.translate(x,y); c.scale(s,s); kutu(k,-110,-60,110,60,'#f6e6c0','#d6bd84',14); k.dol([(-110,-60),(-70,-100),(150,-100),(110,-60)],'#fff6da',ham=True); k.dol([(110,-60),(150,-100),(150,20),(110,60)],'#b89a5a',ham=True); [k.cizgi(q,13,.9,.9,ham=True) for q in ([(-110,-60),(-70,-100),(150,-100),(110,-60)],[(150,-100),(150,20),(110,60)])]; k.yaz('SOAP',0,2,52,'#8a5a2a'); [(daire(k,a,b,r,'#dff4fb',7),k.c.drawCircle(a-r*.3,b-r*.3,r*.2,k.boya('#ffffff'))) for a,b,r in((-130,-110+10*math.sin(t*4),30),(170,-130+10*math.sin(t*3+1),40),(60,-160+8*math.sin(t*5),26),(-170,30+9*math.sin(t*4+2),22))]; c.restore()
def s3(k,t,L):
    kam(k,1.03,640,900); fon(k,'raf',f_raf); t1=bs('laundrymen')-bs('They knew'); g=S(t1,t1+.3,t); q=math.sin(t*9)*g*(t<L-.3); golge(k,760,1430,170); insan(k,'fulon',760,1430,.98,dict(yaw=.5*q-.3*(1-g),bas=4*q,I=dict(gul=.4*(1-g),kizgin=.7*g,goz=-.6,bakis=(-.8,-.2),agiz=.12*g,kir=kirp(t,.9)),sol=(-60+20*g,250-0*g),sag=(60-20*g,240),dirsek=(1,-1)),{} ); z=min(1.06,yay(t,.1,2.6,8)); sabun(k,300,620+12*math.sin(t*3),1.25*z,t)
    u=S(t1+.35,t1+.55,t); u>0 and [k.cizgi([(110,430*1 if e>0 else 830),(110+380*u,(430+400*u) if e>0 else (830-400*u))],w,.7,.5,c=c_,ham=True) for w,c_ in((64,None),(40,'#d3291f')) for e in(1,-1)]; efekt(k,'NOPE!',760,290,160,'#ff8a5c',t-t1-.4,8)
def s4(k,t,L):
    tk=bs('jar')-bs('They put'); kam(k,1.04+.0*t,600,900,dy=10*math.exp(-9*max(0,t-tk))*math.sin(50*max(0,t-tk))*(t>tk)); fon(k,'sr',f_sokakr); u=S(tk-.45,tk,t)**2; golge(k,640,1440,220*u); 
    [insan(k,ad,x,1400,.86,dict(yon=yo,yaw=.5,egim=4+8*(1-u),I=dict(kizgin=.6*(1-u),gul=u,goz=-.5,bakis=(.8,.4),kir=kirp(t,.5),agiz=.2*(1-u)),sag=(170-40*u,40+230*u),sol=(150-250*u,60+250*u),dirsek=(1,1 if u<.5 else -1),elt=('acik','acik') if u<.5 else ('yumruk','yumruk'),ela=(180,180) if u<.5 else (None,None))) for ad,x,yo in(('fulon2',310,1),('fulon',930,-1))]; kup(k,620,1440-470*(1-u),1.15,.0,0,t); 
    t>tk and [k.c.drawCircle(620+sg*(170+330*(t-tk)+40*i),1430-24*i,max(4,(44-9*i)*(1-(t-tk)/.7)),k.boya('#fff0d0',max(0,1-(t-tk)/.7))) for sg in(-1,1) for i in range(3)]; efekt(k,'THUD!',600,300,190,'#ffe03a',t-tk,-7)
def s5(k,t,L):
    kam(k,1.04+.04*t/L,640,900); fon(k,'sr',f_sokakr); q=math.sin(t*16)
    for ad,x,y,s,i in(('romali2',250,1330,.70,1),('romali',430,1360,.76,2)): a=math.sin(t*15+i*2); insan(k,ad,x,y,s,dict(yaw=.5,egim=6+3*a,kalca=(8*a,30),aysol=(-26,0),aysag=(30,0),diz=(1,-1),I=dict(kizgin=.5,agiz=.2+.1*a,goz=.1,bakis=(.8,.2),ter=t+i,kas=.4),sol=(-20,400),sag=(24,410),dirsek=(1,-1)))
    golge(k,800,1440,190); insan(k,'romali3',800,1390,.90,dict(yaw=-.25,bas=-7+3*math.sin(t*3),I=dict(mutlu=1,gul=.9,agiz=.05,kas=.4),sol=(-34,440),sag=(34,440),dirsek=(1,-1))); kup(k,800,1450,1.12,.6,.5,t); efekt(k,'PSSSS',720,280,140,SARI_,t-.35,-7); efekt(k,'HURRY!',250,560,80,'#ffffff',t-.6,-8)
def s6(k,t,L):
    kam(k,1+.10*t/L,640,800); fon(k,'z6',lambda q:isin(q,650,800,'#4a1f86','#6632ad',30,'#ffd64a',950)); kup(k,650,1330+8*math.sin(t*4),1.9,1,0,t); [para(k,650+330*math.cos(t*1.6+i*1.05),760+250*math.sin(t*1.6+i*1.05),54,t*4+i) for i in range(6)]; [efekt(k,'?',x,y,b,'#ffe03a',t-a,r) for x,y,b,a,r in((180,330,260,.05,-14),(900,280,220,.35,12))]
def s7(k,t,L):
    kam(k,1.04,600,900); fon(k,'srk',f_sokakr,1); w=yuru(t,120,1.6); X=70+105*t; insan(k,'romalik',965,1330,.74,dict(yon=-1,yaw=.4,egim=-10,bas=-8,I=dict(kizgin=.9,goz=-.8,bakis=(.8,.1),agiz=.06,kir=kirp(t,1.,2.2)),sag=(40,-62),sol=(-110,300),dirsek=(1,-1),ela=(None,190)))
    zy=w['kalca'][1]; Y=1420; golge(k,X,Y+20,140); golge(k,X+440,Y+20,140); pass
    for ad,x,f0 in(('fulon2',X,0),('fulon',X+440,.5)): v=yuru(t+f0/1.6,120,1.6); insan(k,ad,x,Y,.90,dict(**{q:v[q] for q in('aysol','aysag','kalca')},yaw=.5,I=dict(kizgin=.3,goz=-.6,agiz=.12,ter=t+f0,kir=kirp(t,.7+f0)),sag=(60,40),sol=(-120,310),dirsek=(1,-1),ela=(None,180)))
    [k.cizgi([(X-80,Y-672+zy),(X+540,Y-672-zy)],w_,.9,.9,c=c_,ham=True) for w_,c_ in((36,None),(20,'#a87840'))]; [elcik(k,(x+52,Y-648),180,'yumruk',KADRO[ad],-1,1.05) for ad,x in(('fulon2',X),('fulon',X+440))]
    sl=6*math.sin(t*7); k.c.save(); k.c.translate(X+245,Y-672); k.c.rotate(sl); [k.cizgi([(0,0),(a*92,180)],16,.9,.9,ham=True) or k.cizgi([(0,0),(a*92,180)],7,.9,.9,c='#e8d3a0',ham=True) for a in(-1,1)]; kup(k,0,520,.92,1,0,t); koku(k,0,120,t,3); k.c.restore(); efekt(k,'PHEW!',830,300,140,'#b8d94a',t-1.0,8)
def gaz(k,x,y,s,t,i,kiz=1):
    c=k.c; c.save(); c.translate(x,y+8*math.sin(t*5+i)); c.scale(s,s); N=[(-46,10,40),(-20,-34,44),(30,-32,42),(54,8,38),(10,24,50),(-30,34,34),(40,34,32)]; [c.drawCircle(a,b,r+9,k.boya(k.mur)) for a,b,r in N]; [c.drawCircle(a,b,r,k.boya('#b8e04a')) for a,b,r in N]; [c.drawCircle(a+8,b+8,r*.7,k.boya('#93bd2f')) for a,b,r in N[3:4]]
    [(c.drawCircle(a,-8,15,k.boya('#ffffff')),c.drawCircle(a+3,-5,8,k.boya(k.mur)),k.cizgi([(a-20*(1 if a<0 else -1),-32),(a+16*(1 if a<0 else -1),-22)],9,.8,.8)) for a in(-20,24)]; k.cizgi([(-16,24),(2,32),(22,22)],9,.3,.3); p=math.sin(t*16+i); [ (daire(k,a*(78+16*p*a),14,24,'#d9f27a',7)) for a in(-1,1)]; c.restore()
def yag(k,x,y,s,t,i,kork):
    c=k.c; c.save(); c.translate(x+kork*5*math.sin(t*40+i),y); c.scale(s,s); P=[(-60,10),(-40,-40),(0,-54),(46,-36),(62,14),(36,50),(0,40),(-34,54)]; k.dol(P,'#7a5a2a'); k.kes(P); k.dol([(14,-60),(80,-60),(80,70),(10,70),(34,0)],'#533a16'); k.bit(); k.cizgi(P,10,kapali=True); k.cizgi([(-36,-10),(-20,-32)],9,.2,.2,c='#d8b060'); [(c.drawCircle(a,-6,14,k.boya('#ffffff')),c.drawCircle(a-2,-6+2*kork,6,k.boya(k.mur))) for a in(-16,20)]; k.dol([(-14,16),(18,16),(14,16+18*kork+4),(-10,16+18*kork+4)],k.mur); c.restore()
def s8(k,t,L):
    t1=bs('And ammonia')-bs('Old pee'); t2=bs('grease.')-bs('Old pee'); fon(k,'z8',lambda q:isin(q,600,760,'#1f5c6b','#2a7585',30,'#c8f27a',1000)); u=S(t1-.2,t1+.35,t)
    if u<1: k.c.save(); k.c.translate(-1100*u,0); kup(k,640,1300,1.7,1,0,t); [gaz(k,640+(i-1)*230+30*math.sin(t*2+i),640-130*S(.2+.18*i,1.2+.18*i,t)-90*(i==1),1.05*S(.2+.18*i,.6+.18*i,t)+.01,t,i) for i in range(3)]; etiket(k,640,250,'AMMONIA',None,88,min(1.06,yay(t,bs('ammonia.')-bs('Old pee'),2.6,8)),-3,'#b8e04a'); k.c.restore()
    if u>0:
        k.c.save(); k.c.translate(1150*(1-u),0); elbise(k,640,300,2.35,1 if t<t2+.35 else 0,0,.6,t,t>t2+.4); p=t-t2
        for i,(x,y) in enumerate(((470,560),(760,700),(560,920),(840,980))):
            d=p-.10*i; 
            if d<0: yag(k,x,y,1.25,t,i,S(t1+.3,t1+.8,t)); v=S(t1+.2+.1*i,t2+.10*i,t); gaz(k,x-420*(1-v)-90*v,y-200*(1-v)-20*v,1.,t,i)
            else: d<.35 and [k.cizgi([(x+math.cos(a)*(40+200*d),y+math.sin(a)*(40+200*d)),(x+math.cos(a)*(100+320*d),y+math.sin(a)*(100+320*d))],17,.6,.1,c='#ffe03a') for a in np.linspace(0,6.28,9)[:-1]]; gaz(k,x+40*math.sin(t*3+i),y-10-200*d,1.*max(.05,1-d*1.4),t,i) if d<.65 else None
        efekt(k,'POW! BAM!',620,1210,120,'#ffe03a',p,-6); k.c.restore()
def s9(k,t,L):
    kam(k,1.10-.08*t/L,640,950); fon(k,'hane',f_hane); u=S(0,.5,t); [yikayan(k,ad,x,y,s,t+f0,w,dict(gul=1,agiz=.35+.2*math.sin(t*9+f0*9),goz=-.4,mutlu=(int(t*2+f0*3)%3==0))) for ad,x,y,s,w,f0 in(('fulon2',260,1200,.66,330,.0),('romali',940,1200,.66,330,.21),('fulon',620,1440,.92,460,.10))]; u<1 and elbise(k,620+300*(1-u),1100*u-100,.6,1,200*(1-u)); efekt(k,'HOP! HOP!',620,350,120,'#ffe03a',t-.55,-6)
def s10(k,t,L):
    t1=bs('Bright')-bs('Then a'); kam(k,1.03,640,900); fon(k,'avlu',f_avlu); g=float(t>=t1-.04)
    if g<1:
        elbise(k,640,640,1.35,0,0,1,t); kutu(k,560,300,720,372,'#c9bba6','#96877a',12); r=np.random.default_rng(int(t*12)); W_=[(585,366),(575,700),(520,960),(500,1330),(790,1330),(760,960),(705,700),(698,366)]; k.dol(W_,'#8fdcf5',.82); k.cizgi(W_[:4],12,.8,.4); k.cizgi(W_[4:],12,.4,.8); [k.cizgi([(x,y),(x+r.uniform(-8,8),y+r.uniform(80,180))],11,.1,.1,c='#ffffff') for x,y in [(r.uniform(560,730),r.uniform(380,1150)) for _ in range(12)]]; [daire(k,640+r.uniform(-260,260),1340+r.uniform(-90,20),r.uniform(12,34),'#c8f2ff',6) for _ in range(12)]; efekt(k,'SPLASH!',300,420,130,'#c8f2ff',t-.1,-10)
    if g>0: k.c.save(); k.c.translate(0,-0); k.c.scale(1,1); k.c.saveLayerAlpha(None,int(255*g)); isin(k,640,760,'#2f9ab0','#48b4c8',26); [insan(k,ad,x,1420,.86,dict(yon=yo,yaw=.5,I=dict(gul=1,agiz=.4,goz=-.1,kas=.6,bakis=(.8,0)),sag=(150,-10),sol=(-110,310),dirsek=(1,1),ela=(None,180))) for ad,x,yo in(('romalik',300,1),('fulon2',980,-1))]; elbise(k,640,620,1.45*min(1.08,yay(t,t1-.12,2.6,8)),0,0,1,t,1); efekt(k,'SPARKLING!',620,290,120,'#ffe03a',t-t1,-5); k.c.restore(); k.c.restore()
def s11(k,t,L):
    t1=bs('taxed')-bs('Emperor'); kam(k,1.08-.06*t/L,640,900); fon(k,'saray',f_saray); golge(k,740,1430,180); q=math.sin(t*2.5); insan(k,'vespa',740,1430,.98,dict(yaw=-.4+.5*S(t1,t1+.3,t),I=dict(gul=.5+.5*S(t1,t1+.3,t),kas=.2+.6*S(t1-.1,t1+.2,t),goz=-.6+.4*S(t1,t1+.2,t),bakis=(-.8,.3) if t<t1 else (0,0),kir=kirp(t,.8),agiz=.3*S(t1,t1+.3,t)),sol=(-180,170-40*q*(t>t1)),sag=(130,300-260*S(t1,t1+.3,t)),dirsek=(-1,-1 if t<t1 else 1),elt=('acik','yumruk'),ela=(110,None if t<t1 else 180)))
    golge(k,330,1400,140); insan(k,'fulon',330,1400,.72,dict(yaw=.5,egim=8,I=dict(kizgin=.3,kas=.6,goz=-.3,agiz=.1,bakis=(.8,-.5),ter=t),sag=(180,170),sol=(-90,320),dirsek=(1,1),elt=('yumruk','acik'),ela=(None,-110))); [para(k,470+130*S(0,1,u)+0,900-260*math.sin(math.pi*u),34,t*9+i) for i,u in enumerate([((t-t1)*.9+j/4)%1 for j in range(4)])] if t>t1 else None
    etiket(k,560,250,'VESPASIAN','EMPEROR',74,min(1.08,yay(t,.1,2.6,8))) if t<t1-.05 else efekt(k,'PEE TAX!',560,280,130,SARI_,t-t1,-6)
def s12(k,t,L):
    t1=bs('disgusting.')-bs('His son'); kam(k,1.04+.05*S(t1,L,t),600,850); fon(k,'saray',f_saray); insan(k,'vespa',900,1430,.88,dict(yon=-1,yaw=.4,I=dict(goz=-.7,gul=.3,bakis=(.8,0),kir=kirp(t,1.0)),sol=(-120,310),sag=(120,310))); q=math.sin(t*15)*S(t1-.1,t1+.1,t); golge(k,480,1430,170); insan(k,'titus',480,1430,.96,dict(yaw=.5,egim=6*S(t1-.2,t1,t),bas=2*q,I=dict(kizgin=1,goz=-.4,agiz=.25+.45*S(t1-.1,t1+.1,t)*(.6+.4*math.sin(t*13)),bakis=(.8,.1)),sag=(230,150+14*q),sol=(-110,310),dirsek=(1,1),elt=('yumruk','isaret'),ela=(None,-95)))
    etiket(k,340,270,'TITUS','HIS SON',86,min(1.08,yay(t,.1,2.6,8))); t>t1 and balon(k,770,380,235,118,600,590,['GROSS','MONEY!'],56)
def balon(*a): EK.balon(*a)
def el_para(k,x,y,t,s=1.): c=k.c; c.save(); c.translate(x,y); c.scale(s,s); c.rotate(62); KADRO_=KADRO['vespa']; uzuv(k,(0,560),(10,300),(0,70),[190,180,160,140,120],*KADRO_['ten'][:2],kivrim=False); c.save(); c.rotate(180); c.scale(2.5,2.5); elcik(k,(0,-10),0,'yumruk',KADRO_); c.restore(); c.restore()
def s13(k,t,L):
    t1=bs('Does it')-bs('So his'); kam(k,1.02+.05*t/L,640,850); fon(k,'z13',lambda q:isin(q,560,860,'#c9281e','#e04a34',30,'#ffd98a',950)); u=S(.35,1.0,t); ko=math.sin(t*22)*(t>t1); yakin(k,'titus',800,330,dict(kas=.3+.4*(t>t1),goz=-.5,bakis=(-.9,.6),agiz=.02,kizgin=.4*(t<t1),kir=kirp(t,.8)),-.35,2.2); x=-60+520*u; el_para(k,x-10,850,t,1.); para(k,x+96,742,96,.25*math.sin(t*3)); t>t1 and [k.cizgi([(x+190,640+34*i+6*ko),(x+240,630+34*i)],14,.1,.4,c='#ffffff') for i in range(3)]; t>t1 and balon(k,290,350,250,135,110,640,['DOES IT','SMELL?'],64); efekt(k,'SNIFF SNIFF',740,1190,92,'#c8f2ff',t-t1-.1,6)
def s14(k,t,L):
    kam(k,1+.05*t/L,640,850); fon(k,'z14',lambda q:isin(q,640,860,'#e0a02a','#f2bd4a',30,'#fff6c8',950)); u=min(1.1,yay(t,.05)); yakin(k,'titus',660,350,dict(kas=.7*u,goz=-.3,mutlu=t>.45,gul=.6*u,agiz=.02,bakis=(-.6,.4)),-.15,2.2); [para(k,x,y+10*math.sin(t*6+i),60,t*5+i) for i,(x,y) in enumerate(((170,560),(140,900),(960,1180)))]; efekt(k,'NO SMELL!',600,270,140,'#ffffff',t-.05,-5)
def s15(k,t,L):
    kam(k,1.02+.04*t/L,640,900); fon(k,'teras',f_teras); t1=bs('sniff')-bs("I'd still"); u=S(t1-.35,t1,t); q=math.sin(t*20)*(u>.9); golge(k,730,1430,170); insan(k,'romali',730,1430,1.02,dict(yaw=-.4,egim=-3+7*u,bas=8*u,I=dict(kizgin=.4,kas=.3*(1-u),goz=-.55-.25*u,bakis=(-.8+1.2*(t>t1+.75),.4*(1-(t>t1+.75))),agiz=.02+.1*(t>t1+.75),gul=0,kir=kirp(t,.8)),sol=((557+30*u-730)/1.02,(772-92*u-634)/1.02),sag=((742-730)/1.02,(772-92*u-634)/1.02),onde=lambda k,O:(k.c.save(),k.c.scale(1/1.02,1/1.02),k.c.translate(-730,-1430),elbise(k,650+15*u,800-92*u,.80,0,4*q*.3,1,t),k.c.restore()),dirsek=(1 if u<.3 else -1,-1),elt=('yumruk','yumruk')),{}); t>t1 and [k.cizgi([(560+34*i,640+4*q),(568+34*i,596)],12,.1,.4,c='#ffffff') for i in range(3)]; efekt(k,'SNIFF?',330,420,140,'#c8f2ff',t-t1,-10)
SB=[(s1,0),(s2,bs('Yes,')),(s3,bs('They knew')),(s4,bs('They put')),(s5,bs('and anybody')),(s6,bs('So why')),(s7,bs('At night,')),(s8,bs('Old pee')),(s9,bs('They threw')),(s10,bs('Then a')),(s11,bs('Emperor')),(s12,bs('His son')),(s13,bs('So his')),(s14,bs("It didn't.")),(s15,bs("I'd still"))]; SB=[(f,max(0,a-.06)) for f,a in SB]
if __name__=='__main__': calis(SB)
