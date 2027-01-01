"""LEO: Biscuit'in dogum gunu (cocuk cizgi roman). Konusan harf bloklari, pasta, sapka, davul, yildiz, hediye kutusu, kopek yatagi + parti mekanlari."""
from leo_minik import *
q=math.sin
HRENK={'A':'#ffc928','B':'#3f9fff','C':'#ff4b5c','D':'#7ed957','E':'#ff8a3c','H':'#b57bff','K':'#2fd0c0','M':'#ff6fb8','R':'#ff5c4a','S':'#4fb0ff','T':'#3f7fff','U':'#ffb000'}
def harf(k,h,x,y,s,P,t=0):
    "zipzip harf karakteri: kalin 3B gorunen harf, ustunde yuz, kucuk kol-bacak, spor ayakkabi. P: zip, ez, egik, I(agiz,mutlu,saskin,bakis), sallan"
    c=k.c; I=P.get('I',{}); c.save(); c.translate(x,y-P.get('zip',0)); ez=P.get('ez',1.); c.scale(s*(2-ez if ez<1 else 1),s*ez); c.rotate(P.get('egik',0))
    c1=HRENK.get(h,'#ff5c8a'); sw=q(t*6+ord(h))
    for a in(-1,1): boru(k,[(a*60,-70),(a*66,-36),(a*70+8*sw*a,-10)],(26,22),'#ffffff','#e4dcd0',9); F=[(a*70-34,-14),(a*70+40,-14),(a*70+44,8),(a*70-38,8)]; k.dol(F,'#ff4b3e'); k.cizgi(F,10,kapali=True); k.cizgi([(a*70-20,-8),(a*70+26,-8)],6,.9,.9,c='#ffffff')
    if not hasattr(Kagit,'_kalin'): k.yaz(' ',-9999,-9999,10)
    fn=skia.Font(Kagit._kalin,330); w=fn.measureText(h); p=skia.TextBlob.MakeFromString(h,fn)
    for d,col,st in((18,koyu(c1,.62),0),(0,c1,1)):
        c.save(); c.translate(-w/2+d*.6,-70+d*.4)
        pe=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=30,Color=skia.Color(18,14,22),StrokeJoin=skia.Paint.kRound_Join); c.drawTextBlob(p,0,0,pe)
        c.drawTextBlob(p,0,0,k.boya(col)); c.restore()
    c.save(); c.translate(-w/2,-70); k.c.clipRect(skia.Rect(-20,-260,w+20,-150)); c.drawTextBlob(p,0,0,k.boya('#ffffff',.22)); c.restore()
    for a in(-1,1): k.cizgi([(a*w*.42,-170),(a*(w*.42+70),-190-30*max(0,P.get('kol',0)*a)+30*sw*a),(a*(w*.42+96),-230-40*P.get('kol',0)+30*sw*a)],18,.9,.9); daire(k,a*(w*.42+96),-232-40*P.get('kol',0)+30*sw*a,20,'#ffffff',9)
    ey=-200
    for a in(-1,1): goz(k,a*44,ey,34,I,a)
    g=I.get('agiz',0)
    if g>.06: M=[(-34,ey+52),(34,ey+52),(22,ey+52+54*g),(-22,ey+52+54*g)]; k.dol(M,'#8a1c3a'); k.cizgi(M,10,kapali=True)
    else: k.cizgi([(-30,ey+50),(0,ey+70),(30,ey+50)],11,.5,.5)
    [c.drawCircle(a*74,ey+46,14,k.boya('#ff8f9a',.6)) for a in(-1,1)]
    c.restore()
def pasta(k,x,y,s=1.,t=0,mum=3,yanik=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s)
    T=[(-250,0),(-250,-40),(250,-40),(250,0)]; k.dol([(-290,10),(290,10),(270,-20),(-270,-20)],'#ffffff'); k.cizgi([(-290,10),(290,10),(270,-20),(-270,-20),(-290,10)],12,.9,.9)
    for i,(w,h,c1,c2) in enumerate(((230,150,'#ff9fc4','#ff6fa8'),(170,130,'#fff3d6','#ffd9a0'))):
        y0=-20-i*150; B=[(-w,y0),(-w,y0-h),(w,y0-h),(w,y0)]; k.dol(B,c1,ham=True); k.dol([(w*.35,y0-h),(w,y0-h),(w,y0),(w*.35,y0)],c2,.6,ham=True)
        D=[(-w-8,y0-h-10)]+[(-w+j*w/5,y0-h+30+18*(j%2)) for j in range(11)]+[(w+8,y0-h-10),(w+8,y0-h-30),(-w-8,y0-h-30)]; k.dol(D,'#ffffff' if i==0 else '#ff6fa8'); k.cizgi(D,11,kapali=True); k.cizgi(B+[B[0]],14,.9,.9,ham=True)
        [k.c.drawCircle(-w+30+j*(2*w-60)/6,y0-h*.45,10,k.boya(('#ffe03a','#7fe0ff','#7ed957')[j%3])) for j in range(7)]
    for j in range(mum):
        mx=(j-(mum-1)/2)*80; my=-300; k.dol([(mx-14,my),(mx+14,my),(mx+14,my-110),(mx-14,my-110)],('#7fe0ff','#ffe03a','#ff8ab8')[j%3],ham=True); k.cizgi([(mx-14,my),(mx-14,my-110),(mx+14,my-110),(mx+14,my),(mx-14,my)],9,.9,.9,ham=True)
        if yanik>.05: f=yanik*(1+.12*q(t*20+j)); F=[(mx,my-118),(mx-18*f,my-150*f+24),(mx,my-118-70*f),(mx+18*f,my-150*f+24)]; k.dol(F,'#ffb000'); k.dol([(mx,my-124),(mx-8*f,my-142),(mx,my-118-40*f),(mx+8*f,my-142)],'#fff08a'); k.cizgi(F,8,kapali=True)
        else: [k.c.drawCircle(mx+10*q(t*3+i),my-130-i*40-(t*60)%40,10+4*i,k.boya('#e8e2f0',max(0,.7-.2*i))) for i in range(3)]
    c.restore()
def sapka(k,x,y,s=1.,ac=0,c1='#ff5c8a',c2='#ffe03a'):
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); P=[(-70,0),(0,-200),(70,0)]; k.dol(P,c1,ham=True); k.kes([(p[0],p[1],1) for p in P]); [k.cizgi([(-80,-20-i*55),(80,-60-i*55)],18,.9,.9,ham=True,c=c2) for i in range(4)]; k.bit(); k.cizgi(P+[P[0]],13,.9,.9,ham=True)
    daire(k,0,-206,26,c2,10); [k.cizgi([(-60+i*30,0),(-50+i*30,18)],10,.9,.9,c='#ffffff') for i in range(5)]; c.restore()
def davul(k,x,y,s=1.,t=0,vur=0):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); B=[(-150,0),(-150,-170),(150,-170),(150,0)]; k.dol(B,'#ff4b3e',ham=True); k.kes([(p[0],p[1],1) for p in B]); [k.cizgi([(-150+i*60,-170),(-120+i*60,0)],12,.9,.9,ham=True,c='#ffe03a') for i in range(6)]; k.bit(); k.cizgi(B+[B[0]],14,.9,.9,ham=True)
    for yy in(0,-170): c.save(); c.translate(0,yy); c.scale(1,.28); k.c.drawCircle(0,0,158,k.boya(k.mur)); k.c.drawCircle(0,0,146,k.boya('#fffaf0' if yy else '#d9cbb8')); c.restore()
    v=vur*20; [k.cizgi([(a*60,-260-v*a),(a*20,-176+v*(a>0))],16,.8,.8,c='#c98350') or daire(k,a*64,-268-v*a,18,'#ffe03a',8) for a in(-1,1)]; c.restore()
def hediye(k,x,y,w=300,h=240,c1='#3f9fff',c2='#ffe03a',kapak=0,t=0):
    c=k.c; B=[(x-w/2,y),(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y)]; k.dol(B,c1,ham=True); k.dol([(x+w*.2,y-h),(x+w/2,y-h),(x+w/2,y),(x+w*.2,y)],koyu(c1,.82),ham=True); k.cizgi(B+[B[0]],15,.9,.9,ham=True)
    k.dol([(x-26,y),(x-26,y-h),(x+26,y-h),(x+26,y)],c2,ham=True); k.cizgi([(x-26,y),(x-26,y-h)],9,.9,.9,ham=True); k.cizgi([(x+26,y),(x+26,y-h)],9,.9,.9,ham=True)
    ky=y-h-kapak*260; ka=kapak*24; c.save(); c.translate(x,ky); c.rotate(ka); L=[(-w/2-20,0),(-w/2-20,-60),(w/2+20,-60),(w/2+20,0)]; k.dol(L,koyu(c1,1.05) if False else c1,ham=True); k.cizgi(L+[L[0]],15,.9,.9,ham=True); k.dol([(-26,0),(-26,-60),(26,-60),(26,0)],c2,ham=True)
    for a in(-1,1): Fy=[(0,-60),(a*110,-150),(a*130,-80)]; k.dol(Fy,c2); k.cizgi(Fy,12,kapali=True)
    daire(k,0,-64,26,c2,10); c.restore()
def yatak(k,x,y,s=1.,yazi=True):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); O=[(-300,0),(-320,-120),(-250,-190),(250,-190),(320,-120),(300,0)]; k.dol(O,'#b57bff'); k.dol([(60,-200),(330,-200),(330,10),(40,10)],'#8a5be0',.6); k.cizgi(O,15,kapali=True)
    Y=[(-240,-40),(-230,-130),(230,-130),(240,-40),(200,-10),(-200,-10)]; k.dol(Y,'#ffe3f0'); k.cizgi(Y,12,kapali=True); [k.c.drawCircle(-180+i*60,-80+18*(i%2),9,k.boya('#ff8ab8')) for i in range(7)]
    for i in range(3): k.cizgi([(-200+i*200,-20),(-220+i*200,-6)],8,.5,.5)
    yazi and k.yaz('BISCUIT',0,-150,54,'#ffe03a',12); [kemik(k,a*230,-160,.5) for a in(-1,1)]; c.restore()
def kemik(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); B=[(-60,-14),(60,-14),(60,14),(-60,14)]; k.dol(B,'#fffaf0',ham=True); [daire(k,a*66,b*18,22,'#fffaf0',9) for a in(-1,1) for b in(-1,1)]; k.dol(B,'#fffaf0',ham=True); k.cizgi([(-52,-14),(52,-14)],9,.9,.9,ham=True); k.cizgi([(-52,14),(52,14)],9,.9,.9,ham=True); c.restore()
def balon(k,x,y,s=1.,c1='#ff5c8a',t=0,f=0):
    c=k.c; c.save(); c.translate(x+14*q(t*1.3+f),y+10*q(t*1.7+f)); c.scale(s,s); k.cizgi([(0,90),(12,170),(-8,250),(6,330)],6,.4,.4); B=[(0,90),(-70,20),(-80,-60),(-40,-120),(0,-130),(40,-120),(80,-60),(70,20)]; k.dol(B,c1); k.dol([(-44,-80),(-30,-104),(-12,-96),(-30,-64)],'#ffffff',.6); k.cizgi(B,13,kapali=True); k.dol([(-14,100),(14,100),(0,86)],c1,ham=True); c.restore()
def bayrak_dizi(k,x0,x1,y,sark=80,n=12):
    P_=[(x0+(x1-x0)*i/24,y+sark*math.sin(math.pi*i/24)) for i in range(25)]; k.cizgi(P_,9,.5,.5)
    for i in range(n):
        u=(i+.5)/n; X=x0+(x1-x0)*u; Y=y+sark*math.sin(math.pi*u); T=[(X-44,Y),(X+44,Y),(X,Y+90)]; k.dol(T,('#ff5c8a','#ffe03a','#7fe0ff','#7ed957','#b57bff','#ff8a3c')[i%6],ham=True); k.cizgi(T+[T[0]],10,.9,.9,ham=True)
def f_salon(k):
    "parti salonu: nane yesili duvar, puantiye, pencere, kanepe, bayrak dizileri, balonlar, parkeli zemin"
    R(k,0,0,W,1240,'#bff0dc'); [k.c.drawCircle(x+(60 if (y//120)%2 else 0),y,16,k.boya('#9fe3c6')) for x in range(40,int(W),120) for y in range(40,1200,120)]
    k.nokta((0,0,W,600),26,lambda x,y:max(0,.3*(1-y/600)),'#7fd4b0',.8)
    X=W*.22; k.dol([(X-260,280),(X+260,280),(X+260,800),(X-260,800)],'#7fd4ff',ham=True); k.kes([(X-260,280,1),(X+260,280,1),(X+260,800,1),(X-260,800,1)]); bulut(k,X-60,420,.8); k.c.drawCircle(X+140,400,70,k.boya('#fff08a')); k.dol([(X-300,720),(X-100,640),(X+100,700),(X+300,620),(X+300,820),(X-300,820)],'#8ee06a'); k.bit()
    [k.cizgi(p,26,.9,.9,ham=True) for p in([(X-260,280),(X+260,280),(X+260,800),(X-260,800),(X-260,280)],[(X,280),(X,800)],[(X-260,540),(X+260,540)])]; [k.cizgi(p,12,.9,.9,ham=True,c='#fffaf0') for p in([(X-260,280),(X+260,280),(X+260,800),(X-260,800),(X-260,280)],[(X,280),(X,800)],[(X-260,540),(X+260,540)])]
    bayrak_dizi(k,-40,W*.48,150); bayrak_dizi(k,W*.48,W+40,150)
    S_=[(1300,1240),(1300,880),(1380,820),(2120,820),(2200,880),(2200,1240)]; k.dol(S_,'#ff8a5c'); k.dol([(1380,1000),(2120,1000),(2120,1240),(1380,1240)],'#ff6f45',ham=True); k.cizgi(S_,15,kapali=True); [kutu(k,x,930,x+300,1120,'#ffb088','#ff8a5c',12) for x in(1420,1780)]; [kutu(k,x,880,x+80,1240,'#ff6f45','#e05530',12) for x in(1240,2180)]
    daire(k,1560,880,60,'#7fe0ff',11); daire(k,1960,880,60,'#ffe03a',11)
    k.dol([(2330,1240),(2330,760),(2600,760),(2600,1240)],'#c98350',ham=True); k.cizgi([(2330,1240),(2330,760),(2600,760),(2600,1240)],13,.9,.9,ham=True); [R(k,2360,y,2570,y+20,'#8f5426') for y in(900,1060)]; [kutu(k,2370+i*60,900-h,2420+i*60,900,c1,koyu(c1,.8),9) for i,(h,c1) in enumerate(((110,'#ff5c4a'),(140,'#3f9fff'),(100,'#7ed957')))]
    for i,(x,y,c1) in enumerate(((700,600,'#ff5c8a'),(820,500,'#ffe03a'),(930,620,'#7fe0ff'),(2420,560,'#b57bff'),(2520,460,'#ff8a3c'))): balon(k,x,y,1.0,c1,0,i)
    R(k,0,1240,W,H,'#e8b378'); [k.cizgi([(0,y),(W,y)],8,.9,.9,ham=True,c='#c98a50') for y in range(1300,int(H),90)]; [k.cizgi([(x+((y//90)%2)*160,y),(x+((y//90)%2)*160,y+90)],8,.9,.9,ham=True,c='#c98a50') for x in range(0,int(W),320) for y in range(1240,int(H),90)]
    k.dol([(0,1196),(W,1196),(W,1246),(0,1246)],'#fffaf0',ham=True); [k.cizgi([(0,y),(W,y)],13,.9,.9,ham=True) for y in(1196,1246)]
    k.c.save(); k.c.translate(W*.5,1560); k.c.scale(1,.28); [k.c.drawCircle(0,0,r_,k.boya(c1)) for r_,c1 in((800,k.mur),(780,'#ff9fc4'),(620,'#fff3d6'),(460,'#7fe0ff'),(300,'#fff3d6'))]; k.c.restore()
def f_masa(k):
    "parti masasi yakin: sari duvar, cicekli perde, uzun masa ortusu; masaya pasta konur"
    R(k,0,0,W,1240,'#ffe8a0'); [k.dol([(x,0),(x+60,0),(x+60,1240),(x,1240)],'#ffdc80',ham=True) for x in range(0,int(W),120)]
    bayrak_dizi(k,-40,W/2,120,60,10); bayrak_dizi(k,W/2,W+40,120,60,10)
    for x,c1 in((300,'#ff6fa8'),(2370,'#ff6fa8')): Q=[(x-160,80),(x+160,80),(x+120,1100),(x-200,1100)]; k.dol(Q,c1); k.cizgi(Q,14,kapali=True); [cicek(k,x-100+i*70,300+i*180,'#ffffff') for i in range(4)]
    for i,(x,y,c1) in enumerate(((620,520,'#7fe0ff'),(2050,480,'#ffe03a'),(2180,600,'#7ed957'))): balon(k,x,y,1.1,c1,0,i)
    k.yaz('HAPPY DAY!',W/2,360,120,'#ff5c8a',22,ac=-2,font='rom')
    R(k,0,1240,W,H,'#e8b378'); [k.cizgi([(0,y),(W,y)],8,.9,.9,ham=True,c='#c98a50') for y in range(1300,int(H),90)]
    M=[(500,1060),(2170,1060),(2270,1500),(400,1500)]; k.dol(M,'#ffffff'); k.kes(M); [k.dol([(x,1040),(x+80,1040),(x+120,1520),(x+40,1520)],'#ff9fc4') for x in range(420,2300,160)]; k.bit(); k.cizgi(M,15,kapali=True)
    [k.cizgi([(x,1500),(x+10,1600)],28,.9,.9,c='#c98350') for x in(500,2170)]
    for i,x in enumerate((700,900,1800,2000)): B=[(x-50,1120),(x+50,1120),(x+40,1040),(x-40,1040)]; k.dol(B,('#7fe0ff','#ffe03a','#7ed957','#b57bff')[i]); k.cizgi(B,11,kapali=True)
def f_kose(k):
    "aksam: sicak lambali oturma kosesi, pencerede yildizli gok, kilim"
    R(k,0,0,W,1240,'#ffcf9a'); k.nokta((0,0,W,1240),26,lambda x,y:.18,'#ffb27a',.7)
    X=W*.62; k.dol([(X-280,460),(X+280,460),(X+280,980),(X-280,980)],'#2a3a7a',ham=True); k.kes([(X-280,460,1),(X+280,460,1),(X+280,980,1),(X-280,980,1)]); [yildiz(k,X-200+i*90,540+70*(i%3),20+6*(i%2),'#ffe03a') for i in range(6)]; k.c.drawCircle(X+170,550,60,k.boya('#fff3b8')); k.c.drawCircle(X+195,535,52,k.boya('#2a3a7a')); k.bit()
    [k.cizgi(p,26,.9,.9,ham=True) for p in([(X-280,460),(X+280,460),(X+280,980),(X-280,980),(X-280,460)],[(X,460),(X,980)])]
    L=W*.18; k.cizgi([(L,1240),(L,820)],18,.9,.9,c='#8f5426'); A_=[(L-150,840),(L-90,640),(L+90,640),(L+150,840)]; k.dol(A_,'#ffe08a'); k.cizgi(A_,14,kapali=True); k.c.save(); k.c.saveLayerAlpha(None,70); k.dol([(L-150,840),(L+150,840),(L+360,1240),(L-360,1240)],'#fff3b8',ham=True); k.c.restore(); k.c.restore()
    bayrak_dizi(k,-40,W+40,520,50,16); [kalp(k,300+i*420,380+30*(i%2),.9,('#ff5c8a','#ffffff')[i%2]) for i in range(6)]
    R(k,0,1240,W,H,'#d99b62'); [k.cizgi([(0,y),(W,y)],8,.9,.9,ham=True,c='#b57a44') for y in range(1300,int(H),90)]
    Kl=[(700,1380),(1980,1380),(2080,1820),(600,1820)]; k.dol(Kl,'#ff8a5c'); k.kes(Kl); [k.cizgi([(600,y),(2100,y)],22,.9,.9,ham=True,c=('#ffe03a','#7fe0ff','#ff5c8a')[i%3]) for i,y in enumerate(range(1420,1820,70))]; k.bit(); k.cizgi(Kl,14,kapali=True)
