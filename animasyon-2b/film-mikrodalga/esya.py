from kalem import *
TEN,TENG,TENG2="#f6c39a","#d98d66","#b5654a"; ONL,ONLG="#f4efe4","#9fb4c8"
S=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def yay(x,s0,f=2.6,sn=5.5): u=max(0,x-s0); return 0 if u<=0 else 1-math.exp(-sn*u)*math.cos(2*math.pi*f*u)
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
