"""Mekanlar ve esyalar (sabit arka planlar bir kez cizilir)."""
from insan import *; import eski_kahraman as EK
R=lambda k,x0,y0,x1,y1,c: k.c.drawRect(skia.Rect(x0,y0,x1,y1),k.boya(c))
def kutu(k,x0,y0,x1,y1,c,g=None,w=11,gx=None):
    R(k,x0,y0,x1,y1,c); g and R(k,gx if gx else x0+(x1-x0)*.72,y0,x1,y1,g); q=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]; k.cizgi(q,w,.9,.9,ham=True)
def daire(k,x,y,r,c,w=9): k.c.drawCircle(x,y,r,k.boya(k.mur)); k.c.drawCircle(x,y,r-w,k.boya(c))
def isin(k,cx,cy,c0,c1,n=26,nk=None,nr=950):
    R(k,0,0,W,H,c0); [k.dol([(cx,cy),(cx+2600*math.cos(2*math.pi*i/n),cy+2600*math.sin(2*math.pi*i/n)),(cx+2600*math.cos(2*math.pi*(i+1)/n),cy+2600*math.sin(2*math.pi*(i+1)/n))],c1,ham=True) for i in range(0,n,2)]
    nk and k.nokta((0,0,W,H),26,lambda x,y:max(0,.46*(1-math.hypot(x-cx,y-cy)/nr)),nk,.9)
def lamba(k,x,y,s,t=0,yan=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); c.drawCircle(0,0,190,k.boya(k.mur)); c.drawCircle(0,0,178,k.boya('#2a343a')); c.drawCircle(0,0,168,k.boya('#ffb52e' if yan else '#7d6a48')); c.drawCircle(0,0,150,k.boya('#ffe27a' if yan else '#9a8a66')); c.drawCircle(0,0,105+7*math.sin(t*14)*yan,k.boya('#fffbe0' if yan else '#b8ab8a'))
    for i in range(14): a=2*math.pi*i/14+t*.5; k.cizgi([(118*math.cos(a),118*math.sin(a)),(164*math.cos(a),164*math.sin(a))],13,.3,.3,c='#e0651d')
    p=k.boya(k.mur); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(7); c.drawCircle(0,0,168,p); [c.drawCircle(179*math.cos(2*math.pi*(i+.5)/8),179*math.sin(2*math.pi*(i+.5)/8),6,k.boya('#cfd8da')) for i in range(8)]; c.restore()
def f_sokak(k):
    R(k,0,0,W,1330,'#f2b04a'); k.nokta((0,0,W,760),24,lambda x,y:max(0,.42*(1-y/760)),'#d9622b',.9); k.c.drawCircle(300,430,130,k.boya('#fff0b0'))
    for x,w,h in((-20,170,520),(140,130,420),(850,150,480),(980,140,600)): R(k,x,1120-h,x+w,1120,'#b8562f'); [R(k,x+16+j*36,1140-h+i*56,x+34+j*36,1166-h+i*56,'#f7d27a') for i in range(6) for j in range(int(w/36)-0) if (i*3+j*5+x)%4]
    # su kulesi
    k.dol([(70,640),(250,640),(240,760),(80,760)],'#8a3b26',ham=True); k.dol([(55,640),(160,560),(265,640)],'#5f2719',ham=True); k.cizgi([(70,640),(80,760),(240,760),(250,640),(55,640),(160,560),(265,640)],9,.9,.9,ham=True); [k.cizgi([(x,760),(x2,1130)],9,.9,.9,ham=True) for x,x2 in((90,50),(160,160),(230,270))]
    # fabrika
    B=(330,560,1010,1300); kutu(k,*B,'#a33a2a','#6f2219',13,gx=860); r=np.random.default_rng(1)
    for i in range(24):
        for j in range(17):
            if r.random()<.33: X,Y_=340+j*40+(i%2)*18,575+i*30; X<985 and k.cizgi([(X,Y_),(X+26,Y_)],5,.9,.9,ham=True,c='#7d2a1e' if X<840 else '#4d1610')
    for i in range(6): X=330+i*113; k.dol([(X,560),(X,470),(X+113,560)],'#c4d8dc' if i%2==0 else '#c4d8dc',ham=True); k.cizgi([(X,560),(X,470),(X+113,560)],11,.9,.9,ham=True); k.cizgi([(X+28,520),(X+28,556)],5,.8,.8,ham=True); k.cizgi([(X+56,538),(X+56,556)],5,.8,.8,ham=True)
    for i in range(2):
        for j in range(4):
            if i==1 and j in(1,2): continue
            x,y=372+j*158,740+i*230; kutu(k,x,y,x+106,y+150,'#ffe08a','#f0b04a',9); k.cizgi([(x+53,y),(x+53,y+150)],7,.9,.9,ham=True); [k.cizgi([(x,y+q),(x+106,y+q)],7,.9,.9,ham=True) for q in(50,100)]
    kutu(k,545,1010,780,1300,'#3b5a63','#263d45',12); k.cizgi([(662,1010),(662,1300)],9,.9,.9,ham=True); daire(k,640,1160,11,'#ffd54a',4); daire(k,686,1160,11,'#ffd54a',4)
    kutu(k,400,612,940,704,'#fff4d6','#e8d3a0',12); k.yaz('RADAR FABRİKASI',670,658,46,'#1c2b4a')
    for x,h,w in((420,260,54),(900,330,64)): kutu(k,x,560-h,x+w,540,'#8f3324','#5a1c14',10); R(k,x-8,560-h-6,x+w+8,560-h+22,'#e8d3a0'); k.cizgi([(x-8,560-h-6),(x+w+8,560-h-6),(x+w+8,560-h+22),(x-8,560-h+22),(x-8,560-h-6)],8,.9,.9,ham=True)
    R(k,0,1300,W,1370,'#cdbfa6'); k.cizgi([(0,1300),(W,1300)],10,.9,.9,ham=True); k.cizgi([(0,1370),(W,1370)],12,.9,.9,ham=True); [k.cizgi([(x,1300),(x-26,1370)],6,.8,.8,ham=True) for x in range(60,1100,150)]; R(k,0,1370,W,H,'#4a4d58'); k.nokta((0,1370,W,H),22,lambda x,y:.34*max(0,(y-1450)/470),'#2b2d36'); [k.dol([(x,1660),(x+150,1660),(x+130,1690),(x-20,1690)],'#f2e6c0',ham=True) for x in(60,400,740,1060)]
    k.cizgi([(985,1370),(985,300)],20,.9,.9,ham=True,c='#3a2418'); k.cizgi([(890,360),(1080,350)],16,.9,.9,ham=True,c='#3a2418'); [k.cizgi([(0,250+i*30),(500,380+i*26),(985,352+i*4)],5,.8,.8) for i in range(2)]
def araba(k,x,y,t):
    c=k.c; c.save(); c.translate(x,y+4*math.sin(t*22)); G=[(-300,0),(-310,-70),(-280,-120),(-170,-140),(-120,-225),(-20,-262),(90,-250),(160,-150),(270,-128),(318,-80),(322,0)]; k.dol(G,'#2f7f86'); k.kes(G); k.dol([(-330,-46),(330,-46),(330,20),(-330,20)],'#1b545c',ham=True); k.cizgi([(-280,-104),(0,-128),(270,-112)],10,.1,.1,c='#8fd3d3'); k.bit(); k.cizgi(G,14,kapali=True)
    for Q in([(-112,-150),(-86,-212),(-24,-240),(-18,-150)],[(6,-150),(4,-240),(78,-230),(130,-150)]): k.dol([(*q,1) for q in Q],'#d8f0f2',ham=True); k.cizgi([*Q,Q[0]],9,.9,.9,ham=True); k.cizgi([(Q[0][0]+34,-164),(Q[0][0]+62,-205)],8,.2,.2,c='#ffffff')
    k.cizgi([(-6,-150),(-6,-20)],7,.8,.8,ham=True); k.cizgi([(-60,-112),(-30,-112)],9,.9,.9,ham=True); daire(k,300,-84,24,'#fff0a0'); [kutu(k,q,-34,q+70,-10,'#d8dde0',None,8) for q in(-336,268)]
    for wx in(-190,190):
        k.dol([(wx-92,-8),(wx-70,-84),(wx,-108),(wx+70,-84),(wx+92,-8)],'#1b545c'); k.cizgi([(wx-92,-8),(wx-70,-84),(wx,-108),(wx+70,-84),(wx+92,-8)],12,.8,.8); daire(k,wx,6,66,'#23232b',4); daire(k,wx,6,38,'#e8e0cc'); [k.cizgi([(wx,6),(wx+32*math.cos(t*9+q),6+32*math.sin(t*9+q))],7,.9,.9,ham=True) for q in(0,2.09,4.19)]
    c.restore()
def f_lab(k,ton=0):
    A,B_,C_=[('#2f6f78','#1f4f58','#174048'),('#7a5a8c','#5a3f6d','#452f55'),('#b5653a','#8a4526','#6b331b')][ton]
    R(k,0,0,W,1330,A); [R(k,x,0,x+46,1330,B_) for x in range(-20,1100,180)]; k.nokta((0,0,W,900),24,lambda x,y:max(0,.40*(1-y/900)),C_,.95)
    # pencere
    kutu(k,70,250,400,700,'#f7cf6a','#eaa23c',14,gx=300); [k.cizgi([(180+110*i-0,250),(180+110*i,700)],10,.9,.9,ham=True) for i in(0,1)]; [k.cizgi([(70,y),(400,y)],10,.9,.9,ham=True) for y in(400,550)]; k.dol([(90,690),(160,560),(200,620),(280,500),(390,690)],'#c7733a',.8,ham=True)
    # raf
    for y in(420,620):
        R(k,470,y,1060,y+22,'#5a3520'); k.cizgi([(470,y),(1060,y),(1060,y+22),(470,y+22),(470,y)],9,.9,.9,ham=True); r=np.random.default_rng(y+ton)
        x=490
        while x<1030:
            q=r.integers(0,4); h=r.integers(70,130); w=int(r.integers(34,60))
            if q==0: kutu(k,x,y-h,x+w,y,['#c9462c','#e0a03a','#3f7fa6','#4f8f5a'][r.integers(0,4)],'#2a2030' if 0 else None,8); k.cizgi([(x,y-h+22),(x+w,y-h+22)],6,.9,.9,ham=True)
            elif q==1: k.dol([(x,y),(x,y-h*.5),(x+w*.35,y-h*.7),(x+w*.35,y-h),(x+w*.65,y-h),(x+w*.65,y-h*.7),(x+w,y-h*.5),(x+w,y)],'#bfeadf',ham=True); R(k,x+3,y-h*.35,x+w-3,y-2,['#f2c14a','#e0603f','#6fc3e0'][r.integers(0,3)]); k.cizgi([(x,y),(x,y-h*.5),(x+w*.35,y-h*.7),(x+w*.35,y-h),(x+w*.65,y-h),(x+w*.65,y-h*.7),(x+w,y-h*.5),(x+w,y),(x,y)],8,.9,.9,ham=True)
            elif q==2: k.dol([(x,y-14),(x,y-60),(x+w*.5,y-88),(x+w,y-60),(x+w,y-14)],'#ffd98a'); k.cizgi([(x,y-14),(x,y-60),(x+w*.5,y-88),(x+w,y-60),(x+w,y-14)],8,.9,.9); R(k,x+4,y-18,x+w-4,y,'#3a3a44'); k.cizgi([(x+w*.3,y-20),(x+w*.5,y-60),(x+w*.7,y-20)],5,.8,.8,c='#e0651d')
            else: kutu(k,x,y-60,x+w+20,y,'#8f9aa0','#5b6b72',8); daire(k,x+22,y-32,14,'#f7efd8',5); x+=20
            x+=w+14
    R(k,0,1330,W,H,'#a9743f'); [k.cizgi([(540+(x-540)*.7,1330),(540+(x-540)*1.7,H)],7,.9,.9,ham=True,c='#7a4d26') for x in range(-300,1400,120)]; k.nokta((0,1330,W,H),22,lambda x,y:.36*max(0,(y-1430)/490),'#6b3f1c'); R(k,0,1300,W,1332,'#4a2c18'); k.cizgi([(0,1300),(W,1300)],9,.9,.9,ham=True); k.cizgi([(0,1332),(W,1332)],11,.9,.9,ham=True)
def tezgah(k,x0,x1,y,yk=1400,c='#8a5a30',g='#5f3a1c'):
    R(k,x0+20,y+40,x1-20,yk,g); [k.cizgi([(x,y+40),(x,yk)],7,.9,.9,ham=True) for x in np.arange(x0+20,x1-10,(x1-x0-40)/4)]; k.cizgi([(x0+20,yk),(x1-20,yk)],11,.9,.9,ham=True); kutu(k,x0,y,x1,y+42,c,None,11); k.cizgi([(x0+16,y+13),(x1-20,y+13)],6,.3,.3,c='#c98f58')
def f_koridor(k):
    R(k,0,0,W,H,'#e8b45a'); R(k,0,900,W,1330,'#b8562f'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.38*(1-y/900)),'#c9722b',.9); k.cizgi([(0,900),(W,900)],12,.9,.9,ham=True)
    for x in(60,560): kutu(k,x,330,x+340,1330,'#5b8a86','#3d625f',13); [k.cizgi([(x+q,330),(x+q,1330)],10,.9,.9,ham=True) for q in(113,226)]; [[k.cizgi([(x+q+30,420+i*26),(x+q+84,420+i*26)],8,.8,.8,ham=True) for i in range(4)] for q in(0,113,226)]; [daire(k,x+q+92,860,11,'#ffd54a',4) for q in(0,113,226)]
    R(k,0,1330,W,H,'#cdbf9f'); k.cizgi([(0,1330),(W,1330)],12,.9,.9,ham=True)
    for i in range(8):
        for j in range(-6,12): y0,y1=1330+75*i,1405+75*i; f=lambda X,Y:540+(X-540)*(1+(Y-1330)/500); (i+j)%2==0 and k.dol([(f(j*150-150,y0),y0),(f(j*150,y0),y0),(f(j*150,y1),y1),(f(j*150-150,y1),y1)],'#a8926a',ham=True)
def f_kosu(k): R(k,0,0,W,H,'#ef7f3a'); [k.dol([(0,y),(W,y-q),(W,y-q+w),(0,y+w*.5)],'#f7a552' if i%2 else '#d9602b',ham=True) for i,(y,q,w) in enumerate(((140,40,60),(330,20,90),(560,10,50),(760,0,110),(980,-10,60),(1150,-14,80)))]; k.nokta((0,0,W,1300),26,lambda x,y:.30*max(0,1-abs(y-650)/650),'#ffd98a',.8); R(k,0,1390,W,H,'#7a4d2f'); k.cizgi([(0,1390),(W,1390)],14,.9,.9,ham=True); k.nokta((0,1390,W,H),24,lambda x,y:.36*max(0,(y-1420)/480),'#4f2e18')
def f_mutfak(k,kapi=False):
    R(k,0,0,W,1330,'#8fd0c4'); 
    for i in range(12):
        for j in range(10): x,y=j*112-8,520+i*70; k.c.drawRect(skia.Rect(x,y,x+104,y+62),k.boya('#a8e0d4' if (i+j)%3 else '#c8f0e6')) if y<1100 else None
    k.nokta((0,0,W,520),24,lambda x,y:max(0,.4*(1-y/520)),'#4fa89a',.9)
    if not kapi:
        for x in(40,300,700): kutu(k,x,180,x+240 if x!=700 else 1060,470,'#f2e2b8','#d6bd84',12); k.cizgi([(x+120 if x!=700 else 880,180),(x+120 if x!=700 else 880,470)],8,.9,.9,ham=True); daire(k,x+100 if x!=700 else 860,430,9,'#c9462c',3); daire(k,x+140 if x!=700 else 900,430,9,'#c9462c',3)
        kutu(k,560,210,680,470,'#ffe9a8',None,9); [k.cizgi([(570,240+26*i),(670,240+26*i)],5,.6,.6,ham=True) for i in range(8)]
    R(k,0,1330,W,H,'#e8dcc0')
    for i in range(8):
        for j in range(-6,12): y0,y1=1330+75*i,1405+75*i; f=lambda X,Y:540+(X-540)*(1+(Y-1330)/500); (i+j)%2==0 and k.dol([(f(j*150-150,y0),y0),(f(j*150,y0),y0),(f(j*150,y1),y1),(f(j*150-150,y1),y1)],'#c9462c',ham=True)
    k.cizgi([(0,1330),(W,1330)],12,.9,.9,ham=True)
def dev(k,x,y,w,h,u=0.):
    "ilk firin (u=0) -> bugunun mikrodalgasi (u=1); x,y sol alt"
    c=['#b9c4c9','#7f8d94']; kutu(k,x,y-h,x+w,y,c[0],c[1],13,gx=x+w*.80); m=min(w,h); q=.5
    if u<.5:
        [k.c.drawCircle(x+a*w,y-b*h,5,k.boya(k.mur)) for a in(.05,.95) for b in(.03,.25,.5,.75,.97)]; kutu(k,x+w*.12,y-h*.92,x+w*.74,y-h*.62,'#39454c','#242d33',10); daire(k,x+w*.43,y-h*.77,m*.17,'#ffd54a',6); [k.cizgi([(x+w*.14,y-h*(.55-.03*i)),(x+w*.72,y-h*(.55-.03*i))],7,.8,.8,ham=True) for i in range(5)]; [daire(k,x+w*(.22+.21*i),y-h*.35,m*.075,'#f7efd8',5) for i in range(3)]; [daire(k,x+w*(.22+.21*i),y-h*.25,m*.045,['#ff5a3c','#ffd54a','#6fe08a'][i],4) for i in range(3)]; kutu(k,x+w*.12,y-h*.19,x+w*.74,y-h*.04,'#9aa8ae',None,8); k.cizgi([(x+w*.89,y-h*.88),(x+w*.89,y-h*.62)],16,.9,.9,ham=True)
    else:
        kutu(k,x+w*.06,y-h*.88,x+w*.70,y-h*.14,'#2a343a','#1b2328',9); k.dol([(x+w*.12,y-h*.8),(x+w*.3,y-h*.8),(x+w*.18,y-h*.22),(x+w*.12,y-h*.22)],'#5b7079',.8,ham=True); kutu(k,x+w*.76,y-h*.86,x+w*.94,y-h*.68,'#123a2a',None,6); k.yaz('0:07',x+w*.85,y-h*.78,min(h*.12,w*.055),'#7dffb0'); [k.c.drawCircle(x+w*(.79+.06*i),y-h*(.56-.12*j),h*.035,k.boya(k.mur)) for i in range(3) for j in range(3)]; daire(k,x+w*.85,y-h*.18,h*.07,'#c9462c',5)
def kase(k,x,y,s=1.,dolu=1):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); r=np.random.default_rng(4)
    if dolu: [misir(k,float(px),float(py),1.,a) for px,py,a in [(r.uniform(-80,80),-70-r.uniform(0,58)*(1-abs(i-9)/14),r.uniform(0,6)) for i in range(18)]]
    P=[(-104,-66,1),(104,-66,1),(76,0),(40,14),(-40,14),(-76,0)]; k.dol(P,'#ffffff'); k.kes(P); [k.dol([(q,-70),(q+26,-70),(q*.7+18,20),(q*.7,20)],'#c9281e',ham=True) for q in range(-104,104,52)]; k.bit(); k.cizgi(P,11,kapali=True); c.restore()
def misir(k,x,y,s=1.,a=0,yanik=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(math.degrees(a)); c.scale(s,s); P=[(-26,4),(-30,-16),(-14,-30),(2,-26),(18,-34),(32,-18),(26,0),(32,16),(14,28),(0,20),(-16,28),(-30,16)]; k.dol(P,'#fff6d8'); k.dol([(4,20),(14,26),(30,14),(24,0),(12,6)],'#f0cf82'); k.cizgi(P,8,kapali=True); k.cizgi([(-8,-8),(2,2),(12,-6)],6,.1,.1,c='#d9a441'); c.restore()
def tane(k,x,y,s=1.,a=0): c=k.c; c.save(); c.translate(x,y); c.rotate(math.degrees(a)); c.scale(s,s); P=[(-10,8),(-13,-6),(0,-14),(13,-6),(10,8),(0,12)]; k.dol(P,'#f2a81e'); k.cizgi(P,6,kapali=True); k.cizgi([(-5,-5),(2,-8)],4,.2,.2,c='#fff0b0'); c.restore()
def torba(k,x,y,s=1.,yazi=1,a=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); P=[(-70,-100,1),(-46,-112),(-20,-98),(8,-114),(38,-98),(70,-106,1),(82,20),(78,100),(0,112),(-78,100),(-84,20)]; k.dol(P,'#d8a868'); k.kes(P); k.dol([(26,-120),(100,-120),(100,120),(34,120),(44,10)],'#a87840'); k.bit(); k.cizgi(P,11,kapali=True); k.cizgi([(-60,-60),(-30,-40),(-34,0)],7,.1,.1); (c.scale(yazi,1),k.yaz('MISIR',0,24,42,'#c9281e',6,'#fff0d0',ac=-4)) if yazi else None; c.restore()
def cikolata(k,x,y,s=1.,a=0,er=1.):
    c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); kutu(k,-60,-90,60,60,'#6a3417','#43200d',11); [kutu(k,-50+54*j,-80+46*i,-6+54*j,-42+46*i,'#8a4a24',None,6) for i in range(3) for j in range(2)]
    P=[(-70,40),(70,40),(76,70),(60,78+50*er),(48,74),(20,80),(8,80+90*er),(-6,78),(-34,76),(-46,78+40*er),(-58,72),(-76,66)]; k.dol(P,'#5a2c14'); k.cizgi(P,9,kapali=True); c.restore()
def dalga(k,cx,cy,r,a0,a1,w=15,c='#fff3a0',gen=16,n=26,a=1.):
    P=[(cx+(r+(gen if i%2 else -gen))*math.cos(q),cy+(r+(gen if i%2 else -gen))*math.sin(q)) for i,q in enumerate(np.linspace(a0,a1,n))]; q=egri(P,n=6); k.cizgi(q,w+13,.3,.3,ham=True); k.cizgi(q,w,.3,.3,c=c,ham=True)
def etiket(k,x,y,s1,s2=None,b=76,z=1.,ac=-2,c='#ffde60'):
    if z<=.03: return
    cv=k.c; cv.save(); cv.translate(x,y); cv.rotate(ac); cv.scale(z,z); hasattr(Kagit,'_kalin') or Kagit(1).yaz('A',0,0,10); en_=lambda q,z:skia.Font(Kagit._kalin,z).measureText(q); w=max(en_(s1,b),en_(s2 or '',b*.52))/2+40; h=b*.72+(b*.42 if s2 else 0); k.dol([(-w+12,-h+14),(w+12,-h+14),(w+12,h+14),(-w+12,h+14)],k.mur,ham=True); kutu(k,-w,-h,w,h,c,None,12); k.yaz(s1,0,-b*.30 if s2 else 0,b,k.mur); s2 and k.yaz(s2,0,b*.55,b*.52,'#7d1218'); cv.restore()
def efekt(k,s,x,y,b,c,t,ac=-8):
    if t<0: return  # zamani gelmeden cizgi gibi gorunmesin
    "ekrana tasmaz: gercek genislik olculur, gerekirse kuculur"
    if not hasattr(Kagit,'_kalin'): Kagit(1).yaz('A',0,0,10)
    w=skia.Font(Kagit._kalin,b).measureText(s)*1.12/2+b*.24; f=min(1,(W/2-24)/w); b*=f; w*=f; x=min(max(x,w+22),W-w-22); z=min(1.10,yay(t,0,3,7)); z>.05 and k.yaz(s,x,y,b*z,c,b*.2,ac=ac+1.2*math.sin(int(t*12)*2.3),egim=-.12)
