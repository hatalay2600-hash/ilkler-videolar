from esya import *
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
def govde(k,t=9.,cep=1,kr=('#c9281e','#7d1218','#f2b53a')):
    O=[(60,1960),(70,1640),(110,1440),(210,1330),(390,1250),(470,1200),(690,1200),(780,1250),(960,1330),(1045,1440),(1080,1640),(1090,1960)]
    k.dol(O,ONL); k.kes(O)
    k.dol([(800,1240),(1000,1330),(1090,1440),(1100,1960),(860,1960),(900,1700),(860,1500)],ONLG); k.nokta((740,1240,1090,1960),15,lambda x,y:max(0,min(.42,(x-790)/500)),'#6f88a3',.9)
    k.dol([(60,1960),(70,1640),(115,1440),(150,1500),(140,1700),(170,1960)],ONLG); k.bit()
    # gomlek, kravat
    k.dol([(455,1190),(700,1190),(730,1330),(620,1960),(540,1960),(420,1330)],'#dfe9f2',ham=True); k.dol([(600,1300),(720,1230),(735,1330),(628,1960),(590,1960)],'#a8bfd6',ham=True)
    KR=[(545,1300,1),(612,1300,1),(632,1370,1),(660,1700,1),(600,1960,1),(545,1960,1),(515,1700,1),(528,1370,1)]; k.dol(KR,kr[0]); k.kes(KR); k.dol([(592,1290),(680,1290),(680,1960),(600,1960),(612,1600)],kr[1],ham=True); [k.cizgi([(500,1440+90*i),(670,1380+90*i)],20,.8,.8,c=kr[2],ham=True) for i in range(7)]; k.bit(); k.cizgi(KR,8,kapali=True); k.cizgi([(528,1372),(580,1385),(632,1370)],8,.3,.3)
    for s_ in(1,-1):
        Y=[(575+s_*q,y) for q,y in((8,1296),(75,1200),(135,1165),(168,1230),(120,1385))]; k.dol(Y,'#ffffff' if s_<0 else '#cfdcea',ham=True); k.cizgi([(*q,1) for q in Y]+[(*Y[0],1)],9,.6,.6)
    # yaka
    for s_ in(1,-1):
        L=[(575+s_*q,y) for q,y in((150,1190),(255,1262),(300,1420),(225,1440),(262,1500),(60,1960),(35,1960),(130,1400))]; k.dol(L,ONL if s_<0 else '#c3d0dd',ham=True); k.cizgi([(*q,1) for q in L[:6]],11,.4,.5); k.cizgi([L[0],L[7],L[6]],11,.5,.6)
    k.cizgi([(40,1965)]+O[1:6],15,.7,.3); k.cizgi(O[6:11]+[(1095,1965)],17,.3,.7); k.cizgi([(196,1960),(180,1760),(205,1590)],12,.8,.05,.1); k.cizgi([(960,1960),(985,1760),(950,1570)],14,.8,.05,.1)
    [k.cizgi(q,9,.6,.05,.15) for q in ([(130,1445),(190,1480),(215,1540)],[(1010,1450),(940,1490),(915,1560)],[(1025,1500),(960,1550),(945,1620)])]
    # cep ve erimis cikolata
    C=[(745,1545,1),(925,1530,1),(930,1720,1),(845,1765,1),(752,1735,1)]; k.dol(C,'#cbd7e2'); k.cizgi(C,9,kapali=True)
    if not cep: return
    ce=.42+.58*S(1.6,5.4,t); E=[(738,1530),(800,1505),(870,1512),(935,1520),(940,1590),(925,1640),(915,1700),(902,1640),(880,1610),(868,1690),(862,1800),(848,1850),(834,1800),(832,1690),(815,1620),(796,1650),(790,1740),(778,1765),(766,1735),(762,1640),(745,1590)]; E=[(X_,1600+(Y_-1600)*ce if Y_>1600 else Y_) for X_,Y_ in E]; k.dol(E,'#5a2c14'); k.cizgi(E,10,kapali=True); [k.cizgi(q,9,.2,.2,c='#c98350') for q in ([(765,1545),(810,1530),(860,1534)],[(846,1600+60*ce),(845,1600+130*ce),(847,1600+190*ce)],[(775,1600+50*ce),(774,1600+100*ce)])]
def boyun(k):
    B=[(458,1010),(690,1010),(700,1180),(740,1240),(575,1330),(415,1240),(452,1170)]; k.dol(B,TENG); k.dol([(450,1040),(560,1130),(700,1050),(705,1190),(745,1245),(610,1318),(580,1240),(470,1190)],TENG2); k.tara([(455,1060),(700,1060),(702,1200),(575,1300),(452,1180)],.7,15,6,sd=2); k.cizgi([(458,1060),(455,1165),(420,1235)],11,.5,.3); k.cizgi([(690,1060),(700,1175),(738,1235)],13,.5,.3)
def balon(k,x,y,w,h,kx,ky,satir,b=60):
    n=17; P=[(x+w*(1. if i%2 else .80)*math.cos(math.pi*i/n),y+h*(1. if i%2 else .78)*math.sin(math.pi*i/n)) for i in range(2*n)]; a=math.atan2(ky-y,kx-x); nx,ny=-math.sin(a)*36,math.cos(a)*36; T=[(x+nx+math.cos(a)*h*.4,y+ny+math.sin(a)*h*.4),(kx,ky),(x-nx+math.cos(a)*h*.4,y-ny+math.sin(a)*h*.4)]
    p=k.boya(k.mur); p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(20); p.setStrokeJoin(skia.Paint.kMiter_Join); [k.c.drawPath(yol(q),p) for q in(P,T)]; [k.dol(q,'#ffffff',ham=True) for q in(P,T)]
    for i,s_ in enumerate(satir): k.yaz(s_,x,y+(i-(len(satir)-1)/2)*b*1.08,b,k.mur,font='rom')
