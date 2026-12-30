from kalem import *
TEN,TENG,TENG2='#f6c39a','#d98d66','#b5654a'; ONL,ONLG='#f4efe4','#9fb4c8'
def zemin(k):
    k.c.drawRect(skia.Rect(0,0,W,H),k.boya('#0f3b4c')); cx,cy=860,520
    for i in range(26):
        if i%2: continue
        a,b=2*math.pi*i/26,2*math.pi*(i+1)/26; k.dol([(cx,cy),(cx+2300*math.cos(a),cy+2300*math.sin(a)),(cx+2300*math.cos(b),cy+2300*math.sin(b))],'#165a68',ham=True)
    k.nokta((0,0,W,H),26,lambda x,y:max(0,.46*(1-math.hypot(x-cx,y-cy)/950)),'#f3d35a',.9)
    k.nokta((0,900,W,H),24,lambda x,y:.40*min(1,max(0,(y-900)/800)),'#08202c')
def makine(k):
    "sag arkada radar lambasi ve pano"
    k.dol([(690,230),(1100,200),(1100,1500),(724,1500)],'#5b6b72',ham=True); k.dol([(690,230),(735,226),(769,1500),(724,1500)],'#3a474e',ham=True); k.cizgi([(690,230,1),(1100,200,1)],12,.6,.6,ham=True); k.cizgi([(690,230),(724,1500)],12,.7,.7,ham=True)
    k.c.drawCircle(905,505,190,k.boya('#2a343a')); k.c.drawCircle(905,505,172,k.boya('#ffb52e'))
    k.c.drawCircle(905,505,150,k.boya('#ffe27a')); k.c.drawCircle(905,505,105,k.boya('#fffbe0'))
    for i in range(14): a=2*math.pi*i/14; k.cizgi([(905+118*math.cos(a),505+118*math.sin(a)),(905+166*math.cos(a),505+166*math.sin(a))],13,.3,.3,c='#e0651d')
    p=k.boya(k.mur); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(13); k.c.drawCircle(905,505,190,p); p.setStrokeWidth(7); k.c.drawCircle(905,505,168,p)
    for i in range(8): a=2*math.pi*(i+.5)/8; k.c.drawCircle(905+179*math.cos(a),505+179*math.sin(a),7,k.boya('#cfd8da'))
    for i,(x,y) in enumerate(((850,800),(990,790))):
        k.c.drawCircle(x,y,56,k.boya(k.mur)); k.c.drawCircle(x,y,46,k.boya('#f7efd8')); 
        for j in range(9): a=math.pi*(.9+.15*j+.02); k.cizgi([(x+32*math.cos(a),y+32*math.sin(a)),(x+41*math.cos(a),y+41*math.sin(a))],4,.8,.8,ham=True)
        a=math.pi*(1.95 if i==0 else 1.8); k.cizgi([(x,y),(x+34*math.cos(a),y+34*math.sin(a))],7,1,.2,c='#d3291f',ham=True); k.c.drawCircle(x,y,6,k.boya(k.mur))
    for i in range(4): x=828+62*i; k.c.drawCircle(x,930,17,k.boya(k.mur)); k.c.drawCircle(x,930,11,k.boya(['#ff5a3c','#ffd54a','#6fe08a','#ff5a3c'][i]))
    for i in range(6): k.cizgi([(820,1000+30*i),(1075,990+30*i)],9,.7,.7,ham=True)
def dalga(k,t=0):
    for i,(r,w) in enumerate(((250,16),(330,13),(415,10))):
        P=[]; 
        for a in np.linspace(math.pi*.80,math.pi*1.36,22): rr=r+(18 if len(P)%2 else -18); P.append((905+rr*math.cos(a),505+rr*math.sin(a)))
        k.cizgi(P,w+13,.4,.4,ham=True); k.cizgi(P,w,.4,.4,c='#fff3a0',ham=True)
def govde(k,t=9.):
    O=[(60,1960),(70,1640),(110,1440),(210,1330),(390,1250),(470,1200),(690,1200),(780,1250),(960,1330),(1045,1440),(1080,1640),(1090,1960)]
    k.dol(O,ONL); k.kes(O)
    k.dol([(800,1240),(1000,1330),(1090,1440),(1100,1960),(860,1960),(900,1700),(860,1500)],ONLG); k.nokta((740,1240,1090,1960),15,lambda x,y:max(0,min(.42,(x-790)/500)),'#6f88a3',.9)
    k.dol([(60,1960),(70,1640),(115,1440),(150,1500),(140,1700),(170,1960)],ONLG); k.bit()
    # gomlek, kravat
    k.dol([(455,1190),(700,1190),(730,1330),(620,1960),(540,1960),(420,1330)],'#dfe9f2',ham=True); k.dol([(600,1300),(720,1230),(735,1330),(628,1960),(590,1960)],'#a8bfd6',ham=True)
    KR=[(545,1300,1),(612,1300,1),(632,1370,1),(660,1700,1),(600,1960,1),(545,1960,1),(515,1700,1),(528,1370,1)]; k.dol(KR,'#c9281e'); k.kes(KR); k.dol([(592,1290),(680,1290),(680,1960),(600,1960),(612,1600)],'#7d1218',ham=True); [k.cizgi([(500,1440+90*i),(670,1380+90*i)],20,.8,.8,c='#f2b53a',ham=True) for i in range(7)]; k.bit(); k.cizgi(KR,8,kapali=True); k.cizgi([(528,1372),(580,1385),(632,1370)],8,.3,.3)
    for s_ in(1,-1):
        Y=[(575+s_*q,y) for q,y in((8,1296),(75,1200),(135,1165),(168,1230),(120,1385))]; k.dol(Y,'#ffffff' if s_<0 else '#cfdcea',ham=True); k.cizgi([(*q,1) for q in Y]+[(*Y[0],1)],9,.6,.6)
    # yaka
    for s_ in(1,-1):
        L=[(575+s_*q,y) for q,y in((150,1190),(255,1262),(300,1420),(225,1440),(262,1500),(60,1960),(35,1960),(130,1400))]; k.dol(L,ONL if s_<0 else '#c3d0dd',ham=True); k.cizgi([(*q,1) for q in L[:6]],11,.4,.5); k.cizgi([L[0],L[7],L[6]],11,.5,.6)
    k.cizgi([(40,1965)]+O[1:6],15,.7,.3); k.cizgi(O[6:11]+[(1095,1965)],17,.3,.7); k.cizgi([(196,1960),(180,1760),(205,1590)],12,.8,.05,.1); k.cizgi([(960,1960),(985,1760),(950,1570)],14,.8,.05,.1)
    [k.cizgi(q,9,.6,.05,.15) for q in ([(130,1445),(190,1480),(215,1540)],[(1010,1450),(940,1490),(915,1560)],[(1025,1500),(960,1550),(945,1620)])]
    # cep ve erimis cikolata
    C=[(745,1545,1),(925,1530,1),(930,1720,1),(845,1765,1),(752,1735,1)]; k.dol(C,'#cbd7e2'); k.cizgi(C,9,kapali=True)
    ce=.42+.58*S(1.6,5.4,t); E=[(738,1530),(800,1505),(870,1512),(935,1520),(940,1590),(925,1640),(915,1700),(902,1640),(880,1610),(868,1690),(862,1800),(848,1850),(834,1800),(832,1690),(815,1620),(796,1650),(790,1740),(778,1765),(766,1735),(762,1640),(745,1590)]; E=[(X_,1600+(Y_-1600)*ce if Y_>1600 else Y_) for X_,Y_ in E]; k.dol(E,'#5a2c14'); k.cizgi(E,10,kapali=True); [k.cizgi(q,9,.2,.2,c='#c98350') for q in ([(765,1545),(810,1530),(860,1534)],[(846,1600+60*ce),(845,1600+130*ce),(847,1600+190*ce)],[(775,1600+50*ce),(774,1600+100*ce)])]
def boyun(k):
    B=[(458,1010),(690,1010),(700,1180),(740,1240),(575,1330),(415,1240),(452,1170)]; k.dol(B,TENG); k.dol([(450,1040),(560,1130),(700,1050),(705,1190),(745,1245),(610,1318),(580,1240),(470,1190)],TENG2); k.tara([(455,1060),(700,1060),(702,1200),(575,1300),(452,1180)],.7,15,6,sd=2); k.cizgi([(458,1060),(455,1165),(420,1235)],11,.5,.3); k.cizgi([(690,1060),(700,1175),(738,1235)],13,.5,.3)
def bas(k,I,sk=1.,t=9.):
    "I: kas(0-1), goz(0-1), agiz(0-1), bakis(x,y), terleme"
    dj=70*I['agiz']
    Y=[(352,640),(338,740),(348,850),(366,935),(398,1010+dj*.3),(468,1075+dj*.8),(562,1105+dj),(652,1080+dj*.8),(722,1010+dj*.3),(752,930),(770,840),(782,740),(772,620),(680,470),(440,470)]
    # kulak
    for s_,x in((-1,338),(1,778)):
        E=[(x-s_*6,730),(x+s_*34,712),(x+s_*52,760),(x+s_*40,830),(x+s_*14,880),(x-s_*8,866)]; k.dol(E,TEN if s_<0 else TENG); k.cizgi(E,11,.4,.4); k.cizgi([(x+s_*10,760),(x+s_*32,768),(x+s_*22,815),(x+s_*8,838)],7,.2,.3)
    yp=k.dol(Y,TEN); k.kes(yp)
    k.dol([(700,560),(690,700),(722,800),(712,900),(690,985),(640,1040+dj*.8),(585,1080+dj),(560,1130+dj),(760,1130+dj),(820,900),(810,560)],TENG)
    k.nokta((590,600,790,1180),13,lambda x,y:max(0,min(.40,(x-640)/330)),'#c0553f',.55)
    k.dol([(440,905),(395,880),(372,905),(392,950),(430,950)],'#f4a07c',.75,bul=9); k.dol([(352,560),(780,560),(780,640),(700,612),(560,640),(430,628),(352,690)],TENG,.9)
    k.bit(); k.cizgi(Y[0:13],20,.35,.45,.62)
    # goz yuvasi, burun
    BU=[(548,770),(556,845),(530,895),(536,928),(572,940),(612,934),(640,912),(628,880),(600,840),(596,770)]
    k.dol([(600,770),(612,840),(648,888),(652,922),(622,944),(580,950),(600,900),(592,840)],TENG2,.85); k.cizgi([(560,790),(556,840),(532,892),(534,924),(558,934)],9,.1,.5); k.cizgi([(604,780),(612,840),(645,885),(648,920),(624,938)],11,.1,.6); k.dol([(548,926),(566,918),(582,932),(566,940)],k.mur); k.dol([(600,934),(618,920),(634,926),(626,940)],k.mur); k.cizgi([(566,868),(576,860),(590,868)],7,.1,.1,c='#fff1dc')
    g_=I['goz']; bx,by=I['bakis']
    for s_,x in((-1,452),(1,672)):
        y=775; r=54+10*g_; G=[(x-r,y+8),(x-r*.62,y-40-20*g_),(x,y-54-26*g_),(x+r*.64,y-38-20*g_),(x+r,y+10),(x+r*.55,y+38+8*g_),(x,y+46+10*g_),(x-r*.55,y+38+8*g_)]
        if I.get('kir'): k.dol([(px+(px-x)*.1,py) for px,py in [(x-52,y-20),(x,y-52),(x+52,y-18),(x+50,y+22),(x,y+40),(x-50,y+22)]],TENG,.7); k.cizgi([(x-54,y+10),(x-20,y+28),(x+22,y+28),(x+56,y+8)],15,.3,.3); g_=-.5; kx=70*I['kas']; k.dol([(x-s_*62,668-kx*.55),(x-s_*22,640-kx),(x+s_*34,632-kx),(x+s_*82,672-kx*.65),(x+s_*32,662-kx),(x-s_*20,674-kx),(x-s_*60,700-kx*.5)],'#1c1218'); continue
        k.dol([(px+(px-x)*.22,py+(py-y)*.24) for px,py in G],TENG,.8); gp=k.dol(G,'#fffdf5'); k.kes(gp); k.dol([(x-r,y-90),(x+r,y-90),(x+r,y-26-20*g_),(x,y-38-24*g_),(x-r,y-22-18*g_)],'#b9c6d4'); ix,iy=x+bx*20,y+by*18
        k.c.drawCircle(ix,iy,27,k.boya(k.mur)); k.c.drawCircle(ix,iy,21,k.boya('#3f86a8')); k.c.drawCircle(ix,iy,11,k.boya(k.mur)); k.c.drawCircle(ix-9,iy-11,8,k.boya('#ffffff')); k.c.drawCircle(ix+9,iy+9,4,k.boya('#ffffff')); k.bit()
        k.cizgi(G[:5],16,.25,.35); k.cizgi([G[4],G[5],G[6],G[7],G[0]],6,.2,.2); k.cizgi([(x-r*.7,y+66+8*g_),(x,y+80+8*g_),(x+r*.6,y+68+8*g_)],7,.05,.05); k.cizgi([(x-s_*10,y-92-24*g_),(x+s_*40,y-84-24*g_),(x+s_*r,y-52-14*g_)],6,.1,.05)
        kx=70*I['kas']; K_=[(x-s_*62,668-kx*.55),(x-s_*22,640-kx),(x+s_*34,632-kx),(x+s_*82,672-kx*.65),(x+s_*32,662-kx),(x-s_*20,674-kx),(x-s_*60,700-kx*.5)]; k.dol(K_,'#1c1218'); k.cizgi([(x-s_*40,664-kx*.8),(x,650-kx),(x+s_*40,650-kx)],5,.1,.1,c='#6b7fa8')
    [k.cizgi([(440,560-18*i),(560,548-20*i),(690,562-18*i)],8,.05,.05) for i in range(0,2)] if I['kas']>.5 else None; [k.cizgi([(562+18*s_,690),(562+14*s_,665)],7,.1,.1) for s_ in(-1,1)]
    # agiz
    m=I['agiz']; ay=992+30*m; aw=70+18*m; ah=14+78*m; A=[(562-aw,ay-ah*.25),(562-aw*.55,ay-ah*.78),(562,ay-ah*.72),(562+aw*.55,ay-ah*.80),(562+aw,ay-ah*.22),(562+aw*.72,ay+ah*.62),(562,ay+ah),(562-aw*.72,ay+ah*.62)]
    ap=k.dol(A,'#4a0d17'); k.kes(ap); k.dol([(562-aw,ay-ah),(562+aw,ay-ah),(562+aw*.9,ay-ah*.40),(562,ay-ah*.30),(562-aw*.9,ay-ah*.40)],'#fffdf5'); k.dol([(562-aw*.6,ay+ah*1.1),(562-aw*.45,ay+ah*.40),(562,ay+ah*.28),(562+aw*.45,ay+ah*.40),(562+aw*.6,ay+ah*1.1)],'#e0514e'); k.cizgi([(562,ay+ah*.42),(560,ay+ah*.9)],6,.1,.3,c='#a32a34'); k.bit(); k.cizgi(A,12,kapali=True); k.cizgi([(530,ay+ah+24),(562,ay+ah+32),(600,ay+ah+22)],9,.05,.05)
    for s_ in(-1,1): k.cizgi([(562+s_*98,905),(562+s_*128,950),(562+s_*126,1010)],10,.1,.1)
    # sac: tek kara kutle, mavi isiklar
    SA=[(330,770),(306,650),(318,520),(392,408),(520,352),(655,356),(770,428),(824,545),(816,660),(792,770),(776,690),(762,600),(700,540),(610,528),(520,548),(470,500),(440,560),(384,610),(356,680),(346,760)]
    k.dol(SA,k.mur); k.kes(SA)
    for q,w in (([(470,498),(520,440),(620,408),(730,452)],20),([(500,520),(570,470),(670,456),(758,520)],15),([(545,532),(620,500),(700,512),(766,572)],10),([(448,498),(420,450),(440,420)],13),([(420,560),(378,520),(376,470)],14),([(380,600),(342,580),(332,540)],11),([(350,690),(326,660),(320,630)],7),([(800,640),(806,580),(790,530)],9)): k.cizgi(q,w,.05,.05,c='#4b78b8')
    k.bit()
    for q in ([(470,392),(452,300),(490,236)],[(530,368),(540,278),(604,226)],[(600,364),(650,292),(730,276)],[(400,430),(346,362),(338,292)]): u=max(0,min(1.2,sk)); k.cizgi([q[0]]+[(q[0][0]+(p_[0]-q[0][0])*u,q[0][1]+(p_[1]-q[0][1])*u) for p_ in q[1:]],30,1,.02,.05) if u>.1 else None
    # ter
    for x,y,z in ((290,540+(t*90)%60,1.2),(258,680+(t*70)%50,.9)) if I['ter'] else (): D=[(x,y-34*z),(x+17*z,y+4*z),(x,y+24*z),(x-17*z,y+4*z)]; k.dol(D,'#bfeaff'); k.cizgi(D,7,kapali=True); k.cizgi([(x-6*z,y),(x-4*z,y+10*z)],5,.3,.3,c='#ffffff')
def el(k,x,y,a=0,z=1.,t=9.):
    "erimis cikolatayi tutan sol el; dort parmak onde, basparmak ustte"
    c=k.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(z,z)
    KOL=[(-150,560),(-112,250),(-95,130),(110,120),(140,260),(200,560)]; k.dol(KOL,ONL); k.kes(KOL); k.dol([(40,110),(230,120),(230,560),(70,560),(90,300)],ONLG); k.bit(); k.cizgi([(-150,560),(-112,250),(-98,140)],14,.7,.4); k.cizgi([(200,560),(140,260),(112,130)],17,.7,.4); MA=[(-128,150),(0,128),(140,146),(150,206),(5,190),(-134,212)]; k.dol(MA,'#ffffff'); k.dol([(60,134),(140,146),(150,206),(70,196)],ONLG); k.cizgi(MA,11,kapali=True); [k.cizgi(q,9,.5,.05,.1) for q in ([(-90,300),(-20,330),(20,390)],[(120,330),(60,350),(30,400)])]
    k.dol([(-92,150),(-120,60),(-128,-40),(-100,-110),(60,-130),(112,-60),(116,50),(98,150)],TENG); k.cizgi([(-92,150),(-122,60),(-128,-40)],12,.3,.4)
    # cikolata
    B=[(-70,-60,1),(-88,-330,1),(-60,-352),(60,-362,1),(92,-346),(98,-60,1)]; k.dol(B,'#6a3417'); k.dol([(38,-358),(94,-346),(98,-60),(30,-60)],'#43200d',ham=True)
    for i in range(3):
        for j in range(2): X,Y_=-66+76*j,-330+92*i; k.dol([(X,Y_,1),(X+62,Y_-3,1),(X+64,Y_+72,1),(X+2,Y_+76,1)],'#8a4a24' if j==0 else '#5e2d13'); k.cizgi([(X,Y_+74),(X,Y_),(X+60,Y_-3)],7,.3,.3,c='#c98350' if j==0 else '#8a4a24',ham=True); k.cizgi([(X+2,Y_+76,1),(X+64,Y_+72,1),(X+62,Y_-3,1)],8,.4,.4)
    k.cizgi(B,13,.8,.8); U=[(-96,-318),(-80,-366),(-20,-352),(20,-384),(70,-360),(108,-352),(104,-300),(92,-262),(82,-300),(50,-318),(38,-250),(26,-226),(12,-256),(10,-318),(-30,-326),(-44,-280),(-58,-262),(-70,-286),(-80,-300)]; k.dol(U,'#7a3e1d'); k.cizgi(U,11,kapali=True); k.cizgi([(-66,-340),(-24,-332),(20,-356),(60,-340)],9,.1,.1,c='#dd9a62')
    # parmaklar
    for i,(y0,x0,x1,h) in enumerate(((-78,-118,112,60),(-18,-128,122,62),(42,-122,116,58),(98,-104,96,48))):
        F=[(x1,y0-h*.42),(x1+22,y0),(x1,y0+h*.46),(x0+70,y0+h*.52),(x0+8,y0+h*.44),(x0-20,y0+2),(x0+6,y0-h*.44),(x0+70,y0-h*.52)]; fp=k.dol(F,TEN); k.kes(fp); k.dol([(x0-20,y0+h*.18),(x0+100,y0+h*.30),(x1+30,y0+h*.02),(x1+30,y0+h),(x0-20,y0+h)],TENG); k.bit(); k.cizgi(F[2:]+F[:1],11,.5,.5); k.cizgi([F[0],F[1],F[2]],13,.6,.6); T=[(x0-14,y0-4),(x0+2,y0-h*.30),(x0+34,y0-h*.26),(x0+36,y0+h*.12),(x0+4,y0+h*.22)]; k.dol(T,'#ffe3cc'); k.cizgi(T,6,.4,.4); k.cizgi([(x0+116,y0-h*.36),(x0+110,y0-h*.05)],7,.1,.1); k.cizgi([(x0+130,y0-h*.30),(x0+126,y0-h*.06)],5,.1,.1)
    TH=[(100,-30),(134,-80),(132,-150),(100,-200),(62,-196),(58,-150),(66,-110),(52,-60)]; tp=k.dol(TH,TEN); k.kes(tp); k.dol([(104,-20),(108,-90),(100,-150),(108,-210),(160,-200),(160,-20)],TENG); k.bit(); k.cizgi(TH,13,.2,.3); T=[(70,-160),(72,-192),(98,-196),(108,-164),(88,-150)]; k.dol(T,'#ffe3cc'); k.cizgi(T,6,.4,.4); k.cizgi([(84,-112),(104,-106)],6,.1,.1)
    f_=.30+.70*S(1.2,4.2,t); D=[(X_,-120+(Y_+120)*f_) for X_,Y_ in [(-30,-120),(20,-124),(24,-60),(14,20),(8,84),(-2,104),(-12,84),(-12,10),(-22,-50)]]; k.dol(D,'#6a3417'); k.cizgi(D,9,kapali=True); k.cizgi([(-6,-96),(-4,-96+66*f_),(-2,-96+136*f_)],7,.1,.1,c='#dd9a62')
    c.restore()
def balon(k,x,y,w,h,kx,ky,satir,b=60):
    n=17; P=[(x+w*(1. if i%2 else .80)*math.cos(math.pi*i/n),y+h*(1. if i%2 else .78)*math.sin(math.pi*i/n)) for i in range(2*n)]; a=math.atan2(ky-y,kx-x); nx,ny=-math.sin(a)*36,math.cos(a)*36; T=[(x+nx+math.cos(a)*h*.4,y+ny+math.sin(a)*h*.4),(kx,ky),(x-nx+math.cos(a)*h*.4,y-ny+math.sin(a)*h*.4)]
    p=k.boya(k.mur); p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(20); p.setStrokeJoin(skia.Paint.kMiter_Join); [k.c.drawPath(yol(q),p) for q in(P,T)]; [k.dol(q,'#ffffff',ham=True) for q in(P,T)]
    for i,s_ in enumerate(satir): k.yaz(s_,x,y+(i-(len(satir)-1)/2)*b*1.08,b,k.mur,font='rom')
S=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def yay(x,s0,f=2.6,sn=5.5): u=max(0,x-s0); return 0 if u<=0 else 1-math.exp(-sn*u)*math.cos(2*math.pi*f*u)
def tum(t=9.,yazili=True,k2=2):
    """0-1.1 sakin; 1.1-2 el kalkar, gozler kayar; 2.05 sok"""
    k=Kagit(k2); c=k.c; sk=min(1.25,yay(t,2.05)); el_=yay(t,.75,1.3,5); q=int(t*12)
    kir=1 if any(a<=t<a+.13 for a in(.35,1.62,3.9)) else 0
    kac=math.sin(q*1.7)*.02*(t>2.4); bx=(-.2+.0*t)*(1-S(.95,1.15,t))-.75*S(.95,1.15,t); by=.05+.7*S(.95,1.15,t)
    bk=S(4.0,4.12,t)*(1-S(5.2,5.35,t)); bx=bx*(1-bk)+.05*bk; by=by*(1-bk)+.05*bk; ag=.02+.06*max(0,math.sin(t*7))*(t<.9)+.98*sk*(t>2.05)+kac; I=dict(kas=-.12+.24*S(1.0,1.3,t)+.18*S(1.3,1.5,t)*(t<2.05)+.88*sk,goz=max(-.95,-.92+.17*S(1.,1.3,t)+.25*S(1.3,1.5,t)+1.75*sk),agiz=max(.02,ag),bakis=(bx,by),ter=t>2.25,kir=kir)
    c.save(); z=1.06-.03*S(0,2.,t)+.05*sk; ti=math.exp(-6*max(0,t-2.05))*(t>2.05); c.translate(540,900); c.scale(z,z); c.translate(-540,-900)
    zemin(k); makine(k); govde(k,t)
    n=math.sin(t*2.1)*1.2*(1-sk*.6)+(.55*math.sin(q*2.6) if 2.3<t<3.4 else 0)+1.6*bk*S(4.,4.3,t); c.save(); c.translate(575,1210); c.rotate(-3.5*S(.95,1.25,t)*(1-min(1,sk))+n+2.*sk*0); st=1-.07*S(1.85,2.05,t)*(t<2.05)+.05*sk; c.scale(1/st**.5,st); c.translate(-575,-1210); boyun_=1
    c.restore(); boyun(k); c.save(); c.translate(575,1150); c.rotate(-3.5*S(.95,1.25,t)*(1-min(1,sk))+n); c.scale(1/st**.5,st); c.translate(-575,-1150); bas(k,I,sk,t); c.restore()
    el(k,235,1500+620*(1-el_)+6*math.sin(t*3),-9+16*(1-el_)+1.5*math.sin(q*2.1)*(t>2.1),1.06,t); c.restore()
    if yazili and t>2.12:
        p=.6+.4*yay(t,2.12,3,7); balon(k,285,175,262*p,138*p,425,335,['ÇİKOLATAM','ERİMİŞ!'],50*p)
    if yazili and t>2.45: p=yay(t,2.45,3,7); p>.05 and k.yaz('CIZZZ!',775,1240,140*min(p,1.12),'#ffe03a',30,ac=-9+1.2*math.sin(q*2.3),egim=-.12)
    k.yaz('Halit ATALAY',[250,820][int(t//2)%2],[1850,70][int(t//2)%2],40,'#ffffff',0) if 0 else None
    return k
if __name__=='__main__':
    import sys,os,subprocess
    if len(sys.argv)<2: tum().kaydet('kare.png')
    elif sys.argv[1]=='dene':
        import cv2; L=[]
        for v in sys.argv[2].split(','): tum(float(v)).kaydet('/tmp/k.png'); L.append(cv2.resize(cv2.imread('/tmp/k.png'),(480,853),interpolation=cv2.INTER_AREA))
        cv2.imwrite('/tmp/a.jpg',np.hstack(L))
    else:
        D=6.; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','sessiz.mp4'],stdin=subprocess.PIPE)
        for i in range(int(D*24)): im=tum(i/24).y.makeImageSnapshot().resize(W,H,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); p.stdin.write(im.convert(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait(); print('bitti')
