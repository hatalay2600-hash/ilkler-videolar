from motor import *
DIL_=os.environ.get('DIL','tr'); ayar('hannibal' if DIL_=='tr' else 'hannibal_en',['HANNİBAL','FİLİYLE','ALPLERİ','218.','DENİZDEN','DAĞI','KAYA','UÇURUMA','SİRKE','YARISI','BEŞTE','AZINI.','FİLLERİN','HANNIBAL','ELEPHANTS','ALPS','SEA','VINEGAR','HALF','FIFTH'],dil=DIL_)
TR=DIL_=='tr'
GRI,GRIG,GRIK='#9aa0aa','#6f7581','#4f5460'
def fil(k,x,y,s,t,yon=1,adim=1.,binici=None):
    c=k.c; c.save(); c.translate(x,y); c.scale(s*yon,s); q=math.sin(t*6.283*adim*.8)
    if binici: binici(k)
    for i,(lx,ph,ar) in enumerate(((-190,0,1),(150,math.pi,1),(-130,math.pi,0),(210,0,0))):
        a=math.sin(t*6.283*adim*.8+ph)*22; cc=GRIG if ar else GRI; L=egri([(lx-62+a*.3,-340),(lx-56+a*.6,-180),(lx-58+a,-30),(lx-50+a,0),(lx+50+a,0),(lx+58+a,-30),(lx+52+a*.6,-180),(lx+62+a*.3,-340)]); k.dol(L,cc,ham=True); k.cizgi(L,12,.9,.9,ham=True); [k.cizgi([(lx-40+a+j*26,-4),(lx-40+a+j*26,-22)],8,.9,.9,ham=True) for j in range(4)]; k.cizgi([(lx-30+a*.8,-120),(lx+10+a*.8,-112)],6,.6,.6,ham=True)
    G=[(-300,-380),(-270,-500),(-150,-590),(40,-600),(200,-560),(290,-470),(300,-330),(240,-250),(-200,-240),(-290,-300)]; G=egri(G+[G[0]]); k.dol(G,GRI,ham=True); k.kes(yol(G)); k.dol([(-320,-330),(320,-330),(320,-200),(-320,-200)],GRIG,ham=True); k.nokta((-320,-600,320,-240),14,lambda X,Y:max(0,.3*(Y+600)/360),GRIK,.7); k.bit(); k.cizgi(G,14,.9,.9,ham=True)
    # sirt ortusu
    O=[(-180,-570),(120,-585),(150,-400),(-160,-390)]; k.dol(O,'#c9281e',ham=True); k.cizgi(O+[O[0]],11,.9,.9,ham=True); [k.cizgi([(-150+i*60,-395),(-150+i*60,-360)],10,.9,.9,c='#f2c14a',ham=True) for i in range(6)]
    k.cizgi([(-300,-360),(-345,-260+10*q),(-330,-200+14*q)],11,.9,.9,ham=True)
    # bas, hortum, kulak, fildisi
    B=egri([(220,-560),(330,-620),(440,-560),(460,-430),(420,-330),(330,-300),(250,-380),(220,-560)]); k.dol(B,GRI,ham=True); k.cizgi(B,13,.9,.9,ham=True)
    H=egri([(440,-430),(500,-300),(520,-170),(500,-60),(450+20*q,-20),(420+20*q,-50)]); k.cizgi(H,74,.95,.6); k.cizgi(H,52,.95,.5,c=GRI); [k.cizgi([(H[j][0]-22,H[j][1]),(H[j][0]+22,H[j][1])],6,.6,.6) for j in range(4,len(H)-4,4)]
    k.cizgi([(420,-340),(500,-310),(560,-360)],26,.9,.9); k.cizgi([(420,-340),(500,-310),(560,-360)],14,.9,.9,c='#fff6e0')
    K=egri([(250,-560),(170,-600),(110,-540),(110,-400),(170,-330),(250,-350),(270,-450)]); k.dol(K,GRIG,ham=True); k.cizgi(K,12,.9,.9,ham=True)
    c.drawCircle(395,-500,15,k.boya(k.mur)); k.cizgi([(372,-528),(415,-530)],7,.9,.9,ham=True)
    c.restore()
def f_alpler(k):
    R(k,0,0,W,H,'#8fd3ee'); k.nokta((0,0,W,700),22,lambda x,y:max(0,.45*(1-y/700)),'#4fa6d0',.9); r=np.random.default_rng(7)
    for i in range(5): x=r.uniform(0,W); y=r.uniform(80,380); [k.c.drawCircle(x+d*60,y+(d%2)*-30,70+d%3*14,k.boya('#ffffff')) for d in range(4)]
    def dag(x0,x1,tepe,yt,c,g,kar=1):
        P=[(x0,1300),(tepe,yt),(x1,1300)]; k.dol(P,c,ham=True); k.kes(yol(P)); k.dol([(tepe,yt-20),(x1+40,1300),(tepe+(x1-tepe)*.2,1300)],g,ham=True)
        if kar: Q=[(tepe-(tepe-x0)*.34,yt+(1300-yt)*.34)]+[(tepe-(tepe-x0)*.34+j*(tepe-x0)*.68/6*1.0,yt+(1300-yt)*(.34-.06*(j%2))) for j in range(1,7)]; Q+=[(tepe+(x1-tepe)*.34,yt+(1300-yt)*.34),(tepe,yt-40)]; k.dol(Q,'#ffffff',ham=True); k.cizgi(Q[:-1],8,.7,.7,ham=True)
        k.bit(); k.cizgi(P,12,.9,.9,ham=True)
    dag(-300,700,200,260,'#9aa8c8','#7a86a8'); dag(380,1400,860,180,'#a8b4d2','#7f8aaa'); dag(-200,900,420,420,'#7f8fb0','#5f6c8c')
    # on yamac: kayalik patika, zikzak yol
    Y=[(-50,1500),(-50,760),(220,700),(520,820),(820,700),(1130,760),(1130,1500)]; k.dol(Y,'#e8eef6',ham=True); k.kes(yol(Y)); k.nokta((0,700,W,1500),18,lambda x,y:.2,'#a8b8cc',.8)
    for j in range(40): x=r.uniform(0,W); y=r.uniform(820,1450); kk=r.uniform(30,80); P=[(x-kk,y),(x-kk*.4,y-kk*.8),(x+kk*.5,y-kk*.7),(x+kk,y)]; k.dol(P,'#8a8f9c',ham=True); k.dol([(x,y-kk*.75),(x+kk*.5,y-kk*.7),(x+kk,y)],'#6a6f7c',ham=True); k.cizgi(P+[P[0]],7,.9,.9,ham=True)
    k.bit(); k.cizgi(Y[1:-1],12,.9,.9,ham=True)
    for (a,b_) in(((1150,900),(-60,1060)),((-60,1060),(1150,1250))): P=[(a[0],a[1]-40),(b_[0],b_[1]-40),(b_[0],b_[1]+40),(a[0],a[1]+40)]; k.dol(P,'#cfc2a8',ham=True); k.cizgi([P[0],P[1]],8,.8,.8,ham=True); k.cizgi([P[3],P[2]],8,.8,.8,ham=True)
    R(k,0,1500,W,H,'#e8eef6'); k.nokta((0,1500,W,H),18,lambda x,y:.25,'#a8b8cc',.8); [ (lambda x,y,kk:(k.dol([(x-kk,y),(x-kk*.3,y-kk*.7),(x+kk,y)],'#8a8f9c',ham=True),k.cizgi([(x-kk,y),(x-kk*.3,y-kk*.7),(x+kk,y),(x-kk,y)],8,.9,.9,ham=True)))(r.uniform(0,W),r.uniform(1560,1900),r.uniform(40,90)) for _ in range(10)]
def mizrak(k,u): p,ac=u; k.c.save(); k.c.translate(*map(float,p)); k.c.rotate(ac+180); k.cizgi([(0,-260),(0,420)],18,.9,.9); k.cizgi([(0,-260),(0,420)],9,.9,.9,c='#8a5a30'); k.dol([(-22,-260),(0,-330),(22,-260)],'#d8d8de',ham=True); k.cizgi([(-22,-260),(0,-330),(22,-260),(-22,-260)],8,.9,.9,ham=True); k.c.restore()
def asker(k,ad,x,y,s,t,yon=1,f0=0.):
    a=math.sin((t+f0)*6.283*1.1); P=dict(aysol=(-50+60*a,-30*max(0,a)),aysag=(50-60*a,-30*max(0,-a)),egim=8,yon=yon,yaw=.2,I=dict(kas=.4),sol=(-120,300+30*a),sag=(170,160),dirsek=(1,1)); golge(k,x,y,150*s/.95); insan(k,ad,x,y,s,P,on={1:mizrak})
TIP=['kart1','kart2','kart3','kart4','kart2','kart1','kart3']
def s1(k,t,L):
    kam(k,1.0+.04*t/L,cx=600,cy=1000); fon(k,'alp',f_alpler)
    # ust yol (sagdan sola uzaklasan) kucuk askerler, alt yol buyuk; yol boyunca filler
    # uzak yol (sagdan sola, kucuk), orta yol (soldan saga)
    for i in range(22):
        u=(i/22+t*.012)%1; x=1150-1210*u; yy=900+160*u
        if i%6==3: fil(k,x,yy+12,.30,t,-1)
        else: asker(k,TIP[i%7],x,yy+14,.075,t,-1,i*.37)
    for i in range(14):
        u=(i/14+t*.018)%1; x=-60+1210*u; yy=1060+190*u
        if i%5==2: fil(k,x,yy+18,.5,t,1,binici=lambda k:insan(k,'kart2',-30,-560,.30,dict(yaw=.3,sol=(-140,250),sag=(150,240))))
        else: asker(k,TIP[(i+3)%7],x,yy+20,.13,t,1,i*.53)
    # on: buyuk fil ve yaninda yuruyen askerler
    golge(k,560,1438,260); fil(k,560,1438,.80,t,1,binici=lambda k:insan(k,'kart3',-40,-570,.30,dict(yaw=.3,I=dict(kas=.3),sol=(-160,250),sag=(170,120),dirsek=(1,1)),on={1:mizrak}))
    for i,(x,ad) in enumerate([(1000,'kart1'),(300,'kart2')]): asker(k,ad,x,1450,.2,t,1,i*.6)

from harita2 import harita_ciz
def kaya(k,x,y,r,c='#8a8f9c',g='#5f6470',cat=0):
    P=[(x+r*math.cos(a)*(1+.18*math.sin(a*3)),y+r*.8*math.sin(a)*(1+.12*math.cos(a*5))) for a in np.linspace(0,6.283,14)[:-1]]; k.dol(P,c); k.kes(P); k.dol([(x,y-r),(x+r*1.2,y-r),(x+r*1.2,y+r),(x-r*.2,y+r)],g); k.nokta((x-r,y-r,x+r,y+r),12,lambda X,Y:.25,'#3f4450',.7); k.bit(); k.cizgi(P,12,kapali=True)
    if cat: [k.cizgi([(x+r*a_*.1,y-r*.6),(x+r*a_*.3,y-r*.1),(x+r*a_*.05,y+r*.3),(x+r*a_*.4,y+r*.7)][:1+int(3*cat)+1],9,.9,.9,ham=True) for a_ in(-3,1,4)]
def ates(k,x,y,s,t):
    for j in range(5): k.cizgi([(x-60*s+j*30*s,y),(x+j*30*s-30*s,y-30*s)],22*s,.9,.9,c='#6b3f1f')
    for i,(c_,w_) in enumerate((('#e8401e',1.),('#ffb03a',.66),('#fff3a0',.35))):
        P=[(x-90*s*w_,y)]+[(x+(-90+180*j/8)*s*w_,y-(140+90*math.sin(t*9+j*1.7+i))*s*w_*(1-abs(j-4)/5)) for j in range(1,8)]+[(x+90*s*w_,y)]; k.dol(P,c_); i==0 and k.cizgi(P,10*s+4,kapali=True)
def at(k,x,y,s,t,yon=1,egim=0,kos=0):
    c=k.c; c.save(); c.translate(x,y); c.rotate(egim); c.scale(s*yon,s); q=math.sin(t*9); C,G='#8a5a35','#5f3a1e'
    for lx,ph in((-150,0),(140,1.5),(-110,3),(170,4.5)):
        a=math.sin(t*9+ph)*(30 if kos else 8); k.cizgi([(lx,-260),(lx+a*.4,-130),(lx+a,0)],44,.9,.9); k.cizgi([(lx,-260),(lx+a*.4,-130),(lx+a,0)],30,.9,.9,c=G if ph>2 else C); k.dol([(lx+a-24,-18),(lx+a+24,-18),(lx+a+26,6),(lx+a-26,6)],'#2a1c14',ham=True)
    B=egri([(-230,-280),(-180,-380),(60,-400),(220,-350),(240,-260),(150,-210),(-180,-210),(-235,-240),(-230,-280)]); k.dol(B,C,ham=True); k.kes(yol(B)); k.dol([(-260,-280),(260,-280),(260,-190),(-260,-190)],G,ham=True); k.bit(); k.cizgi(B,13,.9,.9,ham=True)
    N=[(160,-370),(250,-520),(330,-560),(380,-500),(300,-440),(240,-280)]; k.dol(N,C); k.cizgi(N,12,kapali=True); k.cizgi([(170,-380),(240,-520),(300,-560)],26,.8,.8,c='#2a1c14')
    c.drawCircle(330,-520,12,k.boya(k.mur)); k.cizgi([(-230,-300),(-290,-220+20*q),(-280,-150+20*q)],30,.9,.9,c='#2a1c14'); k.dol([(-60,-410),(60,-410),(70,-330),(-70,-330)],'#c9281e',ham=True); k.cizgi([(-60,-410),(60,-410),(70,-330),(-70,-330),(-60,-410)],9,.9,.9,ham=True)
    c.restore()
def gemi(k,x,y,s,t):
    c=k.c; c.save(); c.translate(x,y+6*math.sin(t*2+x)); c.scale(s,s); H_=[(-300,-60),(300,-60),(240,40),(-240,40)]; k.dol(H_,'#7a4a28',ham=True); k.cizgi(H_+[H_[0]],12,.9,.9,ham=True); [k.cizgi([(-220+i*45,30),(-260+i*45,110)],8,.9,.9,ham=True) for i in range(11)]
    k.cizgi([(0,-60),(0,-430)],16,.9,.9); Y=[(-170,-400),(170,-400),(190,-110),(-190,-110)]; k.dol(Y,'#fff4e0'); k.kes(Y); [R(k,-200,-400+i*60,200,-370+i*60,'#c9281e') for i in range(5)]; k.bit(); k.cizgi(Y,12,kapali=True); c.restore()
def f_deniz(k,gece=0):
    R(k,0,0,W,H,'#8fd3ee'); k.nokta((0,0,W,800),22,lambda x,y:max(0,.4*(1-y/800)),'#4fa6d0',.9); k.c.drawCircle(820,360,100,k.boya('#fff3b8'))
    # uzak Alpler (Roma'nin arkasinda, kimse bakmiyor)
    for x0,tp,yt in((-200,150,620),(300,520,560),(700,980,640)): P=[(x0,900),(tp,yt),(x0+2*(tp-x0),900)]; k.dol(P,'#b7c2dc',ham=True); k.dol([(tp,yt),(tp-(tp-x0)*.3,yt+(900-yt)*.3),(tp+(tp-x0)*.3,yt+(900-yt)*.3)],'#ffffff',ham=True); k.cizgi(P,9,.9,.9,ham=True)
    R(k,0,900,W,1150,'#3f8fbf'); k.nokta((0,900,W,1150),16,lambda x,y:.3,'#2f6f9f',.8); [k.cizgi([(x,y),(x+60,y-10),(x+120,y)],7,.8,.8,c='#bfe6f6',ham=True) for x,y in zip(np.random.default_rng(2).uniform(0,W,30),np.random.default_rng(3).uniform(930,1140,30))]
    R(k,0,1150,W,H,'#d8bd88'); k.cizgi([(0,1150),(W,1150)],12,.9,.9,ham=True); r=np.random.default_rng(5)
    for i in range(8):
        for j in range(-6,12): f=lambda X,Y:540+(X-540)*(1+(Y-1150)/500); y0,y1=1150+95*i,1245+95*i; (i+j)%2==0 and k.dol([(f(j*140-140,y0),y0),(f(j*140,y0),y0),(f(j*140,y1),y1),(f(j*140-140,y1),y1)],'#c9a874',ham=True)
    for x in(80,1000): R(k,x-40,700,x+40,1150,'#f2e6cc'); k.cizgi([(x-40,700),(x-40,1150)],10,.9,.9,ham=True); k.cizgi([(x+40,700),(x+40,1150)],10,.9,.9,ham=True); kutu(k,x-70,670,x+70,710,'#f2e6cc','#cdb88f',9)
def f_buz(k,gece=0):
    R(k,0,0,W,H,'#9fc8e8' if not gece else '#1c2a55'); k.nokta((0,0,W,900),22,lambda x,y:max(0,.4*(1-y/900)),'#6f9fcf' if not gece else '#0f1a3a',.9)
    if gece: r=np.random.default_rng(9); [k.c.drawCircle(r.uniform(0,W),r.uniform(0,700),r.uniform(3,7),k.boya('#ffffff')) for _ in range(70)]; k.c.drawCircle(860,240,80,k.boya('#fff3c8'))
    # sol: dik kaya duvari, sag: ucurum
    D=[(-20,0),(560,0),(520,300),(600,620),(520,980),(640,1300),(-20,1300)]; k.dol(D,'#7f8aa6' if not gece else '#3a4468',ham=True); k.kes(yol(D)); k.nokta((0,0,700,1300),14,lambda x,y:.3,'#4f5878',.7); [k.cizgi([(r_*120,0),(r_*120+60,1300)],8,.6,.6,c='#5f6a88',ham=True) for r_ in range(6)]; k.bit(); k.cizgi(D[1:-1],12,.9,.9,ham=True)
    Y=[(-20,1240),(1100,1150),(1100,1300),(-20,1420)]; k.dol(Y,'#eef4fb' if not gece else '#b8c8e8',ham=True); k.cizgi([Y[0],Y[1]],11,.9,.9,ham=True); k.cizgi([(-20,1420),(1100,1300)],11,.9,.9,ham=True)
    U=[(-20,1420),(1100,1300),(1100,H),(-20,H)]; k.dol(U,'#5f6c8c' if not gece else '#2a3458',ham=True); k.nokta((0,1300,W,H),16,lambda x,y:.35,'#3f4a68',.8); [k.cizgi([(x,1340+i*90),(x+200,1360+i*90)],7,.6,.6,c='#8fa0c0',ham=True) for i in range(6) for x in(100,600)]
def f_boga(k):
    R(k,0,0,W,H,'#a8d4ee'); k.nokta((0,0,W,800),22,lambda x,y:max(0,.4*(1-y/800)),'#6fa6d0',.9)
    for x0,tp,yt,c_ in((-300,200,200,'#9aa8c8'),(400,800,160,'#8f9cc0')): P=[(x0,1300),(tp,yt),(x0+2*(tp-x0),1300)]; k.dol(P,c_,ham=True); k.dol([(tp,yt),(tp-(tp-x0)*.28,yt+(1300-yt)*.28),(tp+(tp-x0)*.28,yt+(1300-yt)*.28)],'#ffffff',ham=True); k.cizgi(P,10,.9,.9,ham=True)
    R(k,0,1240,W,H,'#e8eef6'); k.nokta((0,1240,W,H),18,lambda x,y:.25,'#a8b8cc',.8); k.cizgi([(0,1240),(W,1240)],11,.9,.9,ham=True); r=np.random.default_rng(4); [kaya(k,r.uniform(0,W),r.uniform(1560,1900),r.uniform(30,60)) for _ in range(6)]
def f_ova(k):
    R(k,0,0,W,H,'#8fd3ee'); k.nokta((0,0,W,700),22,lambda x,y:max(0,.4*(1-y/700)),'#4fa6d0',.9)
    for x0,tp,yt in((-500,0,250),(0,350,320)): P=[(x0,1100),(tp,yt),(x0+2*(tp-x0),1100)]; k.dol(P,'#9aa8c8',ham=True); k.dol([(tp,yt),(tp-(tp-x0)*.3,yt+(1100-yt)*.3),(tp+(tp-x0)*.3,yt+(1100-yt)*.3)],'#ffffff',ham=True); k.cizgi(P,10,.9,.9,ham=True)
    R(k,0,800,W,H,'#9cc95a'); k.nokta((0,800,W,H),18,lambda x,y:.25,'#6f9a3a',.8); r=np.random.default_rng(6)
    for i in range(14): x=r.uniform(300,W); y=r.uniform(820,1000); [k.c.drawCircle(x+d*22,y-d%2*14,30,k.boya('#3f7a2a')) for d in range(3)]
    for i in range(8): k.cizgi([(r.uniform(400,W),850+i*60),(W+50,860+i*60)],8,.6,.6,c='#b9d97a',ham=True)
    Y=[(-50,700),(250,900),(500,1100),(720,1300),(900,1500),(1150,1700)]; k.cizgi(Y,90,.9,.9,c='#c9a874')
SC=lambda s_:float(B(s_))
def B(s_,n=0): return [w[1] for w in A.KW if w[0].startswith(s_)][n]
def s2(k,t,L):
    kam(k,1.12-.06*t/L,cx=640,cy=900); fon(k,'alp',f_alpler)
    for i in range(5): asker(k,TIP[i],620+i*120,1180+i*20,.16,t,1,i*.4)
    golge(k,560,1440,280); fil(k,560,1440,.95,t,1,binici=lambda k:insan(k,'hannibal',-40,-575,.34,dict(yaw=.4,I=dict(kas=.5,goz=.1),sag=(230,-60),sol=(-120,260),dirsek=(1,1),elt=('yumruk','isaret'))))
    etiket(k,560,250,'HANNİBAL' if TR else 'HANNIBAL',None,80)
def s3(k,t,L):
    kam(k,1.0+.05*t/L); fon(k,'deniz',f_deniz)
    for i,x in enumerate((300,700,1000)): gemi(k,x,960-i*10,.42-.06*i,t)
    for i,(x,ad,y_) in enumerate(((520,'roma1',-.6),(760,'roma2',-.4),(980,'roma1',-.3))):
        golge(k,x,1430,140)
        if i==1: insan(k,ad,x,1430,.36,dict(yaw=y_,yon=-1,I=dict(kas=.3,bakis=(-.6,-.3)),sag=(250,40+10*math.sin(t*2)),sol=(-120,300),dirsek=(1,1),elt=('yumruk','isaret')))
        else: insan(k,ad,x,1430,.36,dict(yaw=y_,yon=-1,I=dict(kas=.2,bakis=(-.6,-.2)),sag=(170,160),sol=(-120,300),dirsek=(1,1)),on={1:mizrak})
    etiket(k,560,250,'ROMA' if TR else 'ROME',None,90)
def s4(k,t,L):
    kam(k,1.15-.08*t/L,cx=540,cy=1100); fon(k,'deniz',f_deniz); q=math.sin(t*5)
    # Romalilar denize bakiyor, arkadaki daglar bos; zar oynayan iki asker
    golge(k,620,1430,150); insan(k,'roma2',620,1430,.38,dict(yaw=.3,egim=-6,I=dict(agiz=.9,goz=-.9),sag=(170,160),sol=(-150,-40+10*q),dirsek=(1,1),bas=-10),on={1:mizrak})
    golge(k,880,1430,150); insan(k,'roma1',880,1430,.38,dict(yaw=-.5,yon=-1,I=dict(gul=.5,agiz=.2,bakis=(-.6,0)),sag=(170,160),sol=(-120,300),dirsek=(1,1)),on={1:mizrak})
    efekt(k,'HAAA...' if TR else 'YAWN...',560,820,90,'#ffffff',t,-4)
    efekt(k,'?',260,560,190,'#ffe03a',t,-6)
def s5(k,t,L):
    kam(k,1.0+.05*t/L,cx=640); fon(k,'boga',f_boga)
    golge(k,700,1440,260); fil(k,720,1440,.75,t*.2,-1); golge(k,470,1440,150); insan(k,'kart2',470,1440,.42,dict(yaw=.3,I=dict(kas=.6,bakis=(.2,-.6)),sag=(190,-120),sol=(-150,300),dirsek=(1,1),elt=('yumruk','acik'),bas=-6))
    efekt(k,'?',600,420,240,'#ffe03a',t,-4); efekt(k,'?',820,560,150,'#ff5c48',t,6)
def s6(k,t,L):
    kam(k,1.05,cx=540,cy=1100,dx=-40*t/L); fon(k,'buz',f_buz); q=math.sin(t*8)
    k.cizgi([(560,1000),(1100,940)],10,.9,.9,c='#8a5a30')
    for i in range(5):
        x=600+i*120-60*(t/L); y=1240-(x)*.08
        sl=(i==2); P=dict(aysol=(-60,-10),aysag=(60+ (60*q if sl else 0),-30 if sl else 0),egim=-10 if not sl else 18*q,yaw=-.3,yon=-1,I=dict(kas=.7,sok=.6 if sl else 0,ter=.4),sol=(-140,140),sag=(190,120),dirsek=(1,1))
        golge(k,x,y,120); insan(k,TIP[i],x,y,.24,P)
    efekt(k,'KAYGAN!' if TR else 'ICE!',800,520,110,'#bfeaff',t,-6)
def s7(k,t,L):
    kam(k,1.0+.04*t/L,cx=540,cy=900); fon(k,'buz',f_buz); u=(t/L)
    k.dol([(-20,300),(560,280),(540,340),(-20,360)],'#6a7490',ham=True); k.cizgi([(-20,300),(560,280),(540,340)],10,.9,.9,ham=True)
    for i,x in enumerate((140,330)): insan(k,'dagli',x,296,.22,dict(yaw=.4,egim=25,I=dict(kizgin=.8,kas=.8),sag=(260,120),sol=(200,160),dirsek=(1,1),aysol=(-80,0),aysag=(60,-20)))
    for j in range(3):
        v=((u*1.6+j*.33)%1); x=380+v*420+j*60; y=360+v*v*900; kaya(k,x,y,60+j*14)
    for i in range(4): x=600+i*120; asker(k,TIP[i],x,1240-x*.08,.24,t*.3,-1,i)
    efekt(k,'GÜM!' if TR else 'BOOM!',760,900,150,'#ffe03a',t,-8)
def s8(k,t,L):
    kam(k,1.05,cx=540,cy=1100); fon(k,'buz',f_buz); u=min(1,t/L*1.3)
    at(k,780+60*u,1190+380*u*u,.48,t,1,egim=35*u,kos=1); k.cizgi([(640,1140),(760+60*u,1060+380*u*u)],9,.9,.9,c='#8a5a30')
    insan(k,'kart1',600,1200,.26,dict(yaw=.5,egim=-22,I=dict(sok=.9,kas=.8,ter=.5),sag=(250,40),sol=(220,70),dirsek=(1,1),aysol=(-110,0),aysag=(40,-10)))
    efekt(k,'EYVAH!' if TR else 'NO!',780,600,120,'#ff5c48',t,-6)
def s9(k,t,L):
    kam(k,1.0+.04*t/L,cx=540,cy=1100); fon(k,'buzg',f_buz,1)
    ates(k,640,1400,1.5,t); k.c.save(); k.c.translate(640,1300); [k.c.drawCircle(0,0,r_,k.boya('#ffb03a',.06)) for r_ in(380,280,180)]; k.c.restore()
    for i,(x,y_,ad) in enumerate(((440,.5,'kart1'),(860,-.5,'kart3'),(1000,-.6,'kart4'))): golge(k,x,1440,140); insan(k,ad,x,1440,.34,dict(yaw=y_,yon=1 if x<640 else -1,egim=8,I=dict(kas=.6,goz=-.2),sag=(230,60+10*math.sin(t*3+i)),sol=(160,90),dirsek=(1,1),elt=('acik','acik')))
    golge(k,960,1180,130); fil(k,960,1180,.32,0,-1)
    for i in range(30): x=(i*137+t*40)%W; y=(i*211+t*120)%1300; k.c.drawCircle(x,y,6,k.boya('#ffffff',.9))
def s10(k,t,L):
    kam(k,1.15-.1*t/L,cx=600,cy=1000); fon(k,'boga',f_boga)
    kaya(k,640,1100,330)
    for i,x in enumerate((240,1000)): golge(k,x,1440,140); insan(k,TIP[i],x,1440,.34,dict(yaw=.6*(1-2*i),yon=1 if i==0 else -1,I=dict(sok=.7,kas=.6,bakis=(0,-.6)),sag=(190,-60),sol=(-150,300),dirsek=(1,1),elt=('yumruk','acik')))
    efekt(k,'DUR!' if TR else 'STOP!',640,520,130,'#ff5c48',t,-6)
def s11(k,t,L):
    kam(k,1.0+.06*t/L,cx=540,cy=1100); fon(k,'boga2',f_boga)
    kaya(k,560,1060,300); ates(k,560,1380,2.0,t)
    u=t/L; ici=u>.45
    insan(k,'kart3',880,1440,.36,dict(yaw=-.4,yon=-1,I=dict(kas=.6),sag=(250,-60),sol=(220,20),dirsek=(1,1)))
    k.c.save(); k.c.translate(790,1150); k.c.rotate(-70 if ici else -25); k.dol(egri([(-40,-90),(40,-90),(60,0),(40,120),(-40,120),(-60,0)],True),'#c97a3a'); k.cizgi(egri([(-40,-90),(40,-90),(60,0),(40,120),(-40,120),(-60,0)],True),10,.9,.9); k.c.restore()
    if ici:
        k.cizgi(egri([(720,1110),(690,1140),(660,1180),(640,1220)]),20,.8,.2,c='#c9a24a')
        for j in range(4): v=((t*1.5+j/4)%1); k.c.drawCircle(500+j*60+30*math.sin(t*3+j),1000-v*500,50+30*v,k.boya('#ffffff',.6*(1-v)))
        efekt(k,'TSSS!',420,560,140,'#ffffff',t,-6)
    insan(k,'kart1',250,1440,.34,dict(yaw=.4,I=dict(kas=.5),sag=(250,80),sol=(200,120),dirsek=(1,1)))
    efekt(k,'SİRKE' if TR else 'VINEGAR',800,700,90,'#e8c23a',t,6) if not ici else None
def s12(k,t,L):
    kam(k,1.0,cx=540,cy=1100,ac=0); fon(k,'boga2',f_boga); a=math.sin(t*7)
    kaya(k,560,1060,300,cat=min(1,t/L*2)); 
    for i,(x,yo) in enumerate(((300,1),(820,-1))):
        golge(k,x,1440,150); P=dict(yon=yo,yaw=.3,I=dict(kas=.8,kizgin=.4),sag=(200,-200+260*max(0,a*yo)),sol=(150,-150+260*max(0,a*yo)),dirsek=(1,1),egim=10)
        insan(k,TIP[i+1],x,1440,.36,P,on={1:lambda k,u:(k.c.save(),k.c.translate(*map(float,u[0])),k.c.rotate(u[1]+180),k.cizgi([(0,-40),(0,300)],18,.9,.9,c='#8a5a30'),k.dol([(-120,-40),(120,-40),(100,-90),(-100,-90)],'#c9c9d2',ham=True),k.cizgi([(-120,-40),(120,-40),(100,-90),(-100,-90),(-120,-40)],8,.9,.9,ham=True),k.c.restore())})
    efekt(k,'KRAK!' if TR else 'CRACK!',560,560,170,'#ffe03a',t,-8)
def s13(k,t,L):
    kam(k,1.0+.05*t/L,cx=540,cy=900); fon(k,'ova',f_ova)
    for i in range(16):
        u=(i/16+t*.03)%1; x=-30+1150*u; y=700+1000*u*0.82
        if i%5==1: fil(k,x,y,.12+.5*u,t,1)
        else: asker(k,TIP[i%7],x,y,.03+.17*u,t,1,i*.3)
    etiket(k,780,300,'İTALYA' if TR else 'ITALY',None,90)
def s14(k,t,L):
    kam(k,1.0); P=None
    if 'harita' not in A.FON:
        q=Kagit(2); A._P=harita_ciz(q,2.8,33.6,51.2); A.FON['harita']=q.y.makeImageSnapshot()
    k.c.save(); k.c.scale(.5,.5); k.c.drawImage(A.FON['harita'],0,0); k.c.restore(); P=A._P
    yolu=[(-0.98,37.6),(-0.6,39.4),(0.8,41.3),(2.6,42.5),(4.6,43.9),(6.0,44.9),(6.9,45.0),(7.7,45.1),(9.2,45.2)]; Q=egri([P(a,b) for a,b in yolu]); n=max(2,int(len(Q)*min(1,t/L*1.6))); k.cizgi(Q[:n],30,.9,.9); k.cizgi(Q[:n],18,.9,.9,c='#c9281e')
    for ad,(a,b) in(('Kartaca Yeni' if False else ('KARTAGENA' if TR else 'CARTAGENA'),(-0.98,37.6)),('ALPLER' if TR else 'ALPS',(6.6,45.3))): x,y=P(a,b); daire(k,x,y,18,'#ffe03a',7); k.yaz(ad,x+(160 if a<0 else -40),y-50,56,'#ffffff',14)
    for i,(a_,b_) in enumerate(((6.8,46.9),)): pass
    etiket(k,540,250,'46.000 → 26.000',None,96)
def lab(k):
    R(k,0,0,W,1240,'#e6f0f2'); [R(k,x,180,x+300,700,'#9fd8ea') for x in(80,700)]; [k.cizgi([(x,180),(x+300,180),(x+300,700),(x,700),(x,180)],12,.9,.9,ham=True) for x in(80,700)]
    kutu(k,380,300,700,620,'#2a3a4a',None,11); [k.cizgi([(410,560-i*40),(450+i*40,560-i*60*(i%2+1)*.5)],8,.9,.9,c='#5fe0a0',ham=True) for i in range(6)]
    R(k,0,1240,W,H,'#c9d6dc'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True); tezgah(k,520,1080,1150,1400)
def s15(k,t,L):
    kam(k,1.0+.04*t/L); fon(k,'lab',lab)
    fil(k,800,1150,.30,0,-1); k.cizgi([(720,1000),(900,940)],6,.8,.8,c='#c9281e')
    golge(k,330,1440,150); insan(k,'bilimci',330,1440,.40,dict(yaw=.4,I=dict(kas=.3,bakis=(.5,0)),sag=(230,-40+20*math.sin(t*3)),sol=(-150,300),dirsek=(1,1),elt=('yumruk','isaret')))
    golge(k,600,1440,140); insan(k,'kazici',600,1440,.38,dict(yaw=-.3,I=dict(kas=.2),sag=(150,180),sol=(-150,180),dirsek=(1,-1)))
    etiket(k,540,250,'2026',None,120)
def gost(k,x,y,w,h,v,c,yazi):
    kutu(k,x,y,x+w,y+h,'#ffffff',None,12); R(k,x+12,y+h-12-(h-24)*v,x+w-12,y+h-12,c); k.cizgi([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],12,.9,.9,ham=True); k.yaz(yazi,x+w/2,y-50,70,'#ffffff',16)
def s16(k,t,L):
    kam(k,1.0); fon(k,'buz2',f_buz); u=min(1,t/L*1.5)
    golge(k,600,1300,150); insan(k,'kart2',600,1300,.40,dict(yaw=.2,I=dict(uzgun=.6,ter=.6,sok=.3),sag=(130,160),sol=(-130,160),dirsek=(1,-1),elt=('acik','acik'),egim=6))
    gost(k,820,500,160,600,1-.2*u,'#ff8a3a',(('-%%%d' if TR else '-%d%%')%round(20*u)))
def s17(k,t,L):
    kam(k,1.0+.04*t/L,cx=640); fon(k,'ova2',f_ova); u=min(1,t/L*1.5)
    for i in range(3): golge(k,620-i*150,1180+i*120,200); fil(k,620-i*150,1180+i*120,.40+i*.1,t,-1)
    gost(k,830,420,160,500,1-.04*u,'#5fe0a0',(('-%%%d' if TR else '-%d%%')%round(4*u)))
def s18(k,t,L):
    kam(k,1.0+.04*t/L,cx=640,cy=1000); fon(k,'boga3',f_boga)
    golge(k,660,1440,260); fil(k,660,1440,.85,t,1)
    for i in range(3): x=200+i*60; k.dol([(x-20,1452+i*4),(x+20,1452+i*4),(x+24,1466+i*4),(x-24,1466+i*4)],'#c9d6e8',ham=True)
    a=math.sin(t*6.283*1.1); golge(k,400,1450,110); insan(k,'kart1',400,1450,.30,dict(aysol=(-50+60*a,-30*max(0,a)),aysag=(50-60*a,-30*max(0,-a)),egim=6,yaw=.5,I=dict(gul=.8,agiz=.2,mutlu=1),sol=(-120,300+30*a),sag=(170,160),dirsek=(1,1)),on={1:mizrak})
    for i in range(20): x=(i*157+t*260)%W; y=(i*97)%1200+200; k.cizgi([(x,y),(x-60,y+8)],6,.6,.6,c='#ffffff',ham=True)
if TR: SB=[(s1,0),(s2,B('Kartacalı')),(s3,B('Roma')),(s4,B('dağdan')),(s5,B('Peki')),(s6,B('Yol')),(s7,B('Yukarıdan')),(s8,B('Atlar')),(s9,B('Askerler')),(s10,B('İnişte')),(s11,B('Anlatılana')),(s12,B('çatlayınca')),(s13,B('On')),(s14,B('ama')),(s15,B('2026')),(s16,B('Askerler',1)),(s17,B('Filler')),(s18,B('Ben'))]
else: SB=[(s1,0),(s2,B('Hannibal')),(s3,B('Rome')),(s4,B('Nobody')),(s5,B('So')),(s6,B('The')),(s7,B('Mountain')),(s8,B('Horses')),(s9,B('Soldiers')),(s10,B('On')),(s11,B('The',1)),(s12,B('when')),(s13,B('In')),(s14,B('but')),(s15,B('In',1)),(s16,B('The',2)),(s17,B('The',3)),(s18,B('If'))]
if __name__=='__main__': calis(SB)
