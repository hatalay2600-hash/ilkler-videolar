"""Uzun Ingilizce 1. bolum ortak parcalar: kisi, hayvan, esya, mekan (cizgi roman, yatay)"""
from film_ates2 import *
from insan import yavru
EX=dict(duz=dict(goz=-.1,agiz=.05),mutlu=dict(gul=.9,agiz=.35,goz=0,kas=.4),uzgun=dict(gul=-.9,kas=.9,goz=-.3),saskin=dict(goz=.5,kas=1,agiz=.55),kizgin=dict(kizgin=.9,gul=-.7,goz=-.2),merak=dict(goz=.2,kas=.7,agiz=.12),odak=dict(goz=-.3,kas=.1,agiz=.06),bilmis=dict(gul=.5,goz=-.6,kas=.5),uyku=dict(goz=-.8,kir=True),igrenc=dict(gul=-1,goz=-.5,kizgin=.5,agiz=.25))
def P_(e,t=0,bak=(.7,.2),ph=0,**i): d=dict(EX[e],bakis=bak); d.setdefault('kir',kirp(t,.9+.37*(ph%3),2.6+.3*(ph%4))); d.update(i); return d
def kisi(k,ad,x,y=1388,s=.95,yon=1,e='duz',t=0,bak=(.7,.2),on=None,I=None,gg=140,ph=0,**p):
    gg and golge(k,x,y+4,gg*s); d=dict(yon=yon,yaw=.4,sol=(-130,380),sag=(130,380),I=P_(e,t,bak,ph,**(I or {}))); d.update(p); insan(k,ad,x,y,s,d,on)
def oturan(k,ad,x,y=1388,s=.98,yon=1,e='duz',t=0,bak=(.7,.4),on=None,I=None,b=1.,ph=0,**p): golge(k,x+30*yon,y+6,210*s); d=otur(b,yon=yon,yaw=.45,I=P_(e,t,bak,ph,**(I or {}))); d.update(p); insan(k,ad,x,y,s,d,on)
ACIK=dict(elt=('acik','acik'))
def omuz(t=0): return dict(sol=(-225,205+8*q(t*4)),sag=(225,205+8*q(t*4)),elt=('acik','acik'),ela=(110,-110))
def yurur(t,adim=140,hiz=1.35,kol=1): w=yuru(t,adim,hiz); d={a:w[a] for a in('aysol','aysag','kalca')}; kol and d.update(sol=(-105+70*q(t*hiz*6.28),372),sag=(115-70*q(t*hiz*6.28),368)); return d
def yakin(k,ad,x=1420,y=2240,s=1.8,**p): kisi(k,ad,x,y,s,gg=0,**p)
def mz(k,t,a,b,cx=1450,cy=950): kam(k,1+.05*t,cx,cy); isin(k,cx,cy-60,a,b,28,None); k.nokta((0,190,W,1690),26,lambda x,y:max(0,.42*(1-math.hypot(x-cx,y-cy+60)/1050)),'#ffffff',.5)
def yer(k,t,ad,alt=None,x=1450,y=400,b=110,ac=-3,t0=.1): z=yay(t,t0); z>.03 and etiket(k,x,y,ad,alt,b,z,ac)
def pop(k,t,t0,x,y,f): 
    z=yay(t,t0)
    if z>.03: k.c.save(); k.c.translate(x,y); k.c.scale(z,z); f(); k.c.restore()
def cokgen(k,P,c,w=13,ham=False): k.dol(P,c,ham=ham); k.cizgi(P+[P[0]] if ham else P,w,.9,.9,ham=True) if ham else k.cizgi(P,w,kapali=True)
def ip(k,P,w=16,c='#d8b878'): k.cizgi(P,w+12,.9,.9); k.cizgi(P,w,.9,.9,c=c)
def kar_(k,t,n=70,sd=3,ru=.4):
    r=np.random.default_rng(sd)
    for x,y,z in zip(r.uniform(0,W+300,n),r.uniform(0,1500,n),r.uniform(5,15,n)): Y=190+(y+t*(120+z*22))%1500; X=(x-(ru*t*(200+z*30)))%(W+100); k.c.drawCircle(X+14*q(t*3+x),Y,z+3,k.boya(k.mur,.35)); k.c.drawCircle(X+14*q(t*3+x),Y,z,k.boya('#ffffff'))
def f_kar2(k,gece=0): f_tepe(k,*(('#2a3a6a','#141f48','#4a5c94','#33437a','#c9d6f0','#7f92c4') if gece else ('#cfe4f5','#9cc0de','#a8c0dc','#8098bc','#f4f9ff','#b4c8e4'))); [cam(k,x,y,s,1,'#3a6a62') for x,y,s in((140,1240,1.4),(2520,1250,1.6),(2260,1215,1.),(420,1210,.9))]
def f_deniz(k,g0='#9fdcf0',g1='#5fb4d8',su='#3f93c4',kum='#f0d49a',kum2='#c49a5c',ada=0):
    R(k,0,0,W,H,g0); k.nokta((0,190,W,760),25,lambda x,y:max(0,.40*(1-(y-190)/500)),g1,.9); k.c.drawCircle(2140,420,96,k.boya('#fff4c0')); [k.c.drawRoundRect(skia.Rect(x-w,y-34,x+w,y+34),34,34,k.boya('#ffffff',.8)) for x,y,w in((520,420,260),(1330,340,320),(2380,600,200))]
    ada and (k.dol([(2050,770),(2160,680),(2290,700),(2400,770)],'#4f8a5a'),k.cizgi([(2050,770),(2160,680),(2290,700),(2400,770)],11,.6,.6)); R(k,0,770,W,1240,su); k.cizgi([(0,770),(W,770)],12,.9,.9,ham=True); r=np.random.default_rng(4); [k.cizgi([(x,y),(x+50+y*.05,y-10),(x+100+y*.1,y)],8,.3,.3,c='#bfe6f7') for x,y in zip(r.uniform(-50,W,46),r.uniform(800,1190,46))]
    Pk=[(0,1210),(360,1180),(800,1216),(1300,1186),(1800,1218),(2300,1184),(W,1212)]; k.dol(Pk+[(W+90,H+60),(-90,H+60)],kum); k.cizgi(Pk,34,.9,.9,c='#ffffff'); k.cizgi([(x,y-18) for x,y in Pk],11,.9,.9); k.nokta((0,1360,W,H),24,lambda x,y:.42*max(0,(y-1400)/290),kum2,.95); [tas(k,r.uniform(0,W),r.uniform(1470,1670),r.uniform(12,30),'#d8cbb0','#a08c68',sd=i) for i in range(16)]
def f_orman2(k,g0='#bfe8d8',g1='#7fc4a8'):
    R(k,0,0,W,H,g0); k.nokta((0,190,W,900),25,lambda x,y:max(0,.40*(1-(y-190)/700)),g1,.9)
    for x,w,h_ in((180,190,760),(620,150,560),(1050,170,700),(1660,190,620),(2080,150,780),(2480,200,640)): P=[(x-w,1240),(x-w*.9,1240-h_*.6),(x-w*.5,1240-h_*.95),(x+w*.2,1240-h_),(x+w*.8,1240-h_*.7),(x+w,1240)]; k.dol(P,'#8fa89a'); k.kes(P); k.dol([(x+w*.1,300),(x+w*1.4,300),(x+w*1.4,1300),(x-w*.1,1300)],'#66806f'); k.dol([(x-w*1.2,1240-h_*.86),(x-w*.2,1240-h_*.70),(x+w*.4,1240-h_*.84),(x+w*1.2,1240-h_*.6),(x+w,200),(x-w,200)],'#4f8f58'); k.bit(); k.cizgi(P,14,.8,.8)
    R(k,0,1230,W,H,'#6f9a52'); k.cizgi(egri([(0,1236),(900,1222),(1800,1242),(W,1228)]),14,.8,.8,ham=True); k.nokta((0,1380,W,H),24,lambda x,y:.42*max(0,(y-1420)/280),'#3f6a36',.95)
    for x,s in((330,1.),(2330,1.1)): k.cizgi([(x,1300),(x+20,1080),(x+60,860*1.)],44,.9,.7); k.cizgi([(x,1300),(x+20,1080),(x+60,866)],24,.9,.7,c='#8a6a44'); [k.dol([(x+60,860),(x+60+a*120*s,770+abs(a)*20),(x+60+a*230*s,880+abs(a)*70),(x+60+a*110*s,830+abs(a)*20)],'#3f8a4a') or k.cizgi([(x+60,860),(x+60+a*120*s,770+abs(a)*20),(x+60+a*230*s,880+abs(a)*70)],11,.6,.2) for a in(-1.1,-.6,.1,.7,1.15)]
def f_bugday(k): 
    f_tepe(k,'#fbe3a8','#f0b868','#d8a05a','#b57f42','#e8c05a','#a87c2c',(560,430,100,'#fff8d8')); r=np.random.default_rng(8)
    for x,y in zip(r.uniform(0,W,150),np.sort(r.uniform(1150,1330,150))): h=70+(y-1150)*.35; k.cizgi([(x,y),(x+8,y-h)],8,.6,.2,c='#a87c2c'); k.cizgi([(x+6,y-h+6),(x+12,y-h-34)],17,.3,.3,c='#ffe08a')
def f_koy(k): # duz damli bitisik evler, catilarda insanlar yurur
    R(k,0,0,W,H,'#f7d9a8'); k.nokta((0,190,W,700),25,lambda x,y:max(0,.40*(1-(y-190)/480)),'#e8a868',.9); P=[(-40,760),(400,600),(900,720),(1500,560),(2100,700),(W+40,600),(W+40,900),(-40,900)]; k.dol(P,'#c98a6a',ham=True); k.cizgi(P[:6],12,.6,.6,ham=True); R(k,0,800,W,H,'#d8b878')
    r=np.random.default_rng(6)
    for y,h,n in((880,110,8),(1010,140,7),(1170,170,6)):
        w=W/n
        for i in range(n+1): x=i*w-w*.4+(y%3)*20; dy=r.uniform(-24,24); c=['#e8cfa0','#dcbc88','#f0dab0'][int(r.integers(3))]; A_=[(x,y+dy),(x+w*.12,y+dy-h*.34),(x+w*1.0,y+dy-h*.34),(x+w*.9,y+dy)]; k.dol([(x,y+dy),(x+w*.9,y+dy),(x+w*.9,y+h+60),(x,y+h+60)],koyu(c,.80),ham=True); k.dol(A_,c,ham=True); k.cizgi(A_+[A_[0]],11,.9,.9,ham=True); k.cizgi([(x,y+dy),(x,y+h+50)],10,.9,.9,ham=True); k.cizgi([(x+w*.9,y+dy),(x+w*.9,y+h+50)],10,.9,.9,ham=True); hx=x+w*(.35+.25*r.random()); k.dol([(hx,y+dy-h*.12),(hx+12,y+dy-h*.24),(hx+72,y+dy-h*.24),(hx+60,y+dy-h*.12)],'#3a2418',ham=True); [k.cizgi([(hx+a,y+dy-h*.14),(hx+a+8,y+dy-h*.62)],8,.9,.9,ham=True) for a in(14,42)]; [k.cizgi([(hx+14+3*j,y+dy-h*(.24+.12*j)),(hx+44+3*j,y+dy-h*(.24+.12*j))],6,.9,.9,ham=True) for j in range(3)]
    R(k,0,1330,W,H,'#e8cfa0'); k.cizgi([(0,1330),(W,1330)],14,.9,.9,ham=True); k.nokta((0,1400,W,H),24,lambda x,y:.36*max(0,(y-1430)/270),'#b08a54',.95)
def f_ev(k,gece=0,oc=1.):
    "Catalhoyuk evi ici: tavan deligi, merdiven, firin, seki, boga boynuzu"
    D0,D1,Z=('#6a5a80','#4a3f66','#8a7490') if gece else ('#f0dcb8','#d8b888','#d8b070'); R(k,0,0,W,H,D0); k.nokta((0,190,W,1230),25,lambda x,y:max(0,.10+.30*abs(x-W/2)/1400),D1,.9); R(k,0,190,W,300,'#7a5236'); [k.cizgi([(x,190),(x,300)],30,.9,.9,c='#5f3c26',ham=True) for x in range(60,W,190)]; k.cizgi([(0,300),(W,300)],15,.9,.9,ham=True)
    k.dol([(1840,186),(2220,186),(2180,304),(1880,304)],'#1f2f60' if gece else '#a9dcf5',ham=True); k.cizgi([(1840,186),(1880,304),(2180,304),(2220,186)],14,.9,.9,ham=True); gece or k.dol([(1890,304),(2170,304),(2330,1240),(1700,1240)],'#fff6d0',.35,ham=True)
    R(k,0,1230,W,H,Z); k.cizgi([(0,1230),(W,1230)],14,.9,.9,ham=True); k.nokta((0,1380,W,H),24,lambda x,y:.40*max(0,(y-1420)/280),koyu(Z,.7),.95)
    [k.dol([(x+a*70,y),(x+a*130,y-60),(x+a*110,y-140),(x+a*80,y-60),(x+a*20,y-10)],'#fff4e0') or k.cizgi([(x+a*70,y),(x+a*130,y-60),(x+a*110,y-140),(x+a*80,y-60),(x+a*20,y-10)],11,kapali=True) for x,y in((820,640),) for a in(-1,1)]; k.dol([(760,620),(880,620),(860,760),(820,800),(780,760)],'#c9704a'); k.cizgi([(760,620),(880,620),(860,760),(820,800),(780,760)],12,kapali=True)
    kutu(k,480,1080,1080,1260,koyu(D0,.93),koyu(D0,.8),14); [k.dol([(540+i*160,1080),(560+i*160,1040),(680+i*160,1040),(690+i*160,1080)],c_) or k.cizgi([(540+i*160,1080),(560+i*160,1040),(680+i*160,1040),(690+i*160,1080)],10,kapali=True) for i,c_ in enumerate(('#c9566a','#d9a03a','#5f8fa8'))]
    [k.cizgi([(1950+a,1300),(1990+a,150)],32,.9,.9,ham=True) for a in(0,150)]; [k.cizgi([(1950+a,1296),(1990+a,150)],16,.9,.9,ham=True,c='#a8713f') for a in(0,150)]; [(k.cizgi([(1955+i*5.6,1200-i*150),(2100+i*5.6,1200-i*150)],28,.9,.9,ham=True),k.cizgi([(1957+i*5.6,1200-i*150),(2098+i*5.6,1200-i*150)],13,.9,.9,ham=True,c='#c98a50')) for i in range(7)]
def firin(k,x,y,s,t,g=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); P=[(-230,0),(-220,-150),(-130,-270),(0,-310),(130,-270),(220,-150),(230,0)]; k.dol(P,'#e0a878'); k.kes(P); k.dol([(40,-340),(260,-340),(260,20),(110,20),(150,-140)],'#b87a50'); k.bit(); k.cizgi(P,16,.9,.9); A_=[(-110,0),(-104,-100),(0,-170),(104,-100),(110,0)]; k.dol(A_,'#3a1a18'); k.kes(A_); g>.03 and alev(k,0,-6,.95*g,t); k.bit(); k.cizgi(A_,14,.9,.9); k.cizgi([(-250,2),(250,2)],16,.9,.9,ham=True); c.restore()
# --- hayvan ve esya
def dort(k,x,y,s,yon,t,B,G,boy=(230,150),bacak=170,boyun=(120,-120),kafa=(110,54),kos=0,kuyruk=0,ek=None,egik=0):
    "yandan dort ayakli hayvan; boy=(govde yarim boyu, govde yuksekligi)"
    c=k.c; c.save(); c.translate(x,y); c.scale(s*yon,s); a,h=boy; f=lambda i:(q(t*kos+i)*bacak*.42 if kos else 0)
    for i,(bx,ka) in enumerate(((-a*.74,1),(a*.66,1),(-a*.56,0),(a*.80,0))): u=f((0,3.6,3.1,.5)[i]); C=G if ka else B; k.cizgi([(bx,-bacak),(bx+u*.4,-bacak*.5),(bx+u,-4-abs(min(0,u))*.10)],h*.30+15,.95,.6); k.cizgi([(bx,-bacak),(bx+u*.4,-bacak*.5),(bx+u,-8-abs(min(0,u))*.10)],h*.30-7,.95,.6,c=C); k.cizgi([(bx+u-10,-6),(bx+u+16,-6)],20,.6,.6)
    kuyruk and (k.cizgi([(-a*.95,-bacak-h*.7),(-a*1.25,-bacak-h*.5+10*q(t*5)),(-a*1.3,-bacak+h*.1)],kuyruk+12,.7,.3),k.cizgi([(-a*.95,-bacak-h*.7),(-a*1.25,-bacak-h*.5+10*q(t*5)),(-a*1.3,-bacak+h*.1)],kuyruk,.7,.3,c=G))
    nx,ny=a*.80,-bacak-h*.62; hx,hy=nx+boyun[0],ny+boyun[1]+egik; N=[(nx-h*.42,ny-h*.30),(hx-kafa[1]*.9,hy-kafa[1]*.4),(hx+kafa[1]*.2,hy+kafa[1]*.9),(nx+h*.34,ny+h*.42)]; k.dol(N,B); k.cizgi(N,13,kapali=True)
    Bd=[(-a,-bacak-h*.62),(-a*.72,-bacak-h),(0,-bacak-h*.94),(a*.8,-bacak-h),(a*1.02,-bacak-h*.55),(a*.8,-bacak-h*.02),(0,-bacak+h*.06),(-a*.8,-bacak-h*.04)]; k.dol(Bd,B); k.kes(Bd); k.dol([(-a*1.2,-bacak-h*.34),(0,-bacak-h*.22),(a*1.2,-bacak-h*.36),(a*1.2,20),(-a*1.2,20)],G); k.bit(); k.cizgi(Bd,14,kapali=True); k.dol(N,B); 
    L_,K_=kafa; Hd=[(hx-K_*1.0,hy-K_*.7),(hx+K_*.1,hy-K_),(hx+L_*.8,hy-K_*.25),(hx+L_,hy+K_*.30),(hx+L_*.8,hy+K_*.62),(hx,hy+K_*.8),(hx-K_*.9,hy+K_*.5)]; k.dol(Hd,B); k.kes(Hd); k.dol([(hx-K_,hy+K_*.35),(hx+L_*1.1,hy+K_*.12),(hx+L_,hy+K_*1.4),(hx-K_,hy+K_*1.4)],G); k.bit(); k.cizgi(Hd,13,kapali=True); ex,ey=hx+L_*.16,hy-K_*.28; k.c.drawCircle(ex,ey,K_*.24+4,k.boya(k.mur)); k.c.drawCircle(ex,ey,K_*.24,k.boya('#ffffff')); k.c.drawCircle(ex+K_*.06,ey,K_*.14,k.boya(k.mur)); k.c.drawCircle(hx+L_*.88,hy+K_*.12,5,k.boya(k.mur)); E_=[(hx-K_*.75,hy-K_*.6),(hx-K_*.95,hy-K_*1.6),(hx-K_*.25,hy-K_*.95)]; k.dol(E_,G); k.cizgi(E_,11,kapali=True); ek and ek(k,hx,hy,a,h,bacak); c.restore()
def at(k,x,y,s,yon,t,kos=9,B='#b5703f',G='#8a4e28',egik=0):
    def yele(k,hx,hy,a,h,b): M=[(hx-40,hy-52),(hx-80,hy-20),(hx-130,hy+70),(a*.60,-b-h*.98),(a*.46,-b-h*.90),(hx-150,hy+20),(hx-100,hy-54)]; k.dol(M,'#3a2018'); k.cizgi(M,11,kapali=True)
    dort(k,x,y,s,yon,t,B,G,(230,170),190,(150,-150),(130,56),kos,34,yele,egik)
def ceylan(k,x,y,s,yon,t,kos=0,egik=0): dort(k,x,y,s,yon,t,'#d99a5a','#f2d0a0',(170,120),200,(100,-130),(84,40),kos,12,lambda k,hx,hy,a,h,b:[k.cizgi([(hx-14+i*14,hy-38),(hx-30+i*20,hy-110),(hx+4+i*22,hy-170)],15,.9,.2) for i in(0,1)],egik)
def keci(k,x,y,s,yon,t,kos=0,B='#e8dcc8',G='#b8a488',egik=0): dort(k,x,y,s,yon,t,B,G,(150,120),110,(80,-80),(80,40),kos,10,lambda k,hx,hy,a,h,b:(k.cizgi([(hx-10,hy-40),(hx-60,hy-110),(hx-110,hy-90)],22,.9,.2),k.cizgi([(hx-10,hy-40),(hx-60,hy-108),(hx-106,hy-90)],8,.9,.2,c='#a8906a'),k.cizgi([(hx+30,hy+34),(hx+24,hy+84)],16,.9,.1)),egik)
def kedi(k,x,y,s,yon=1,t=0,B='#d9954a',G='#b06a28',goz=1.,otur_=1):
    c=k.c; c.save(); c.translate(x,y); c.scale(s*yon,s); T=[(-90,-20),(-190,-30),(-230,-120+16*q(t*3)),(-190,-190+20*q(t*3))]; k.cizgi(T,46,.95,.6); k.cizgi(T,26,.95,.6,c=B); P=[(-100,0),(-120,-90),(-70,-210),(20,-250),(80,-190),(96,-80),(110,0)]; k.dol(P,B); k.kes(P); k.dol([(30,-260),(140,-260),(140,20),(60,20),(60,-120)],G); [k.cizgi([(-120,-60-44*i),(-60,-70-44*i)],13,.8,.2,c=G) for i in range(4)]; k.bit(); k.cizgi(P,14,kapali=True); [k.cizgi([(a,-90),(a,-6)],10,.4,.7) for a in(36,)]; k.dol([(10,-30),(110,-34),(130,0),(0,0)],'#fff0d8'); k.cizgi([(10,-30),(110,-34),(130,0),(0,0)],11,kapali=True)
    Hd=[(-50,-250),(-66,-330),(-60,-420),(0,-372),(70,-372),(126,-424),(136,-330),(120,-256),(36,-216)]; k.dol(Hd,B); k.kes(Hd); k.dol([(-20,-270),(36,-300),(96,-270),(80,-200),(0,-200)],'#fff0d8'); [k.cizgi([(16+a*18,-380),(20+a*12,-346)],10,.6,.2,c=G) for a in(-1,0,1)]; k.bit(); k.cizgi(Hd,14,kapali=True)
    for a in(0,72): (k.c.drawCircle(a,-316,20,k.boya(k.mur)),k.c.drawCircle(a,-316,15,k.boya('#c8f07a')),k.dol([(a-5,-316),(a,-330),(a+5,-316),(a,-302)],k.mur)) if goz>.5 else k.cizgi([(a-18,-314),(a,-306),(a+18,-314)],9,.3,.3)
    k.dol([(28,-288),(48,-288),(38,-274)],'#e0707a'); k.cizgi([(18,-262),(38,-270),(58,-262)],8,.3,.3); [k.cizgi([(38+a*46,-276+b),(38+a*120,-286+b*2.4)],6,.7,.1) for a in(-1,1) for b in(0,10)]; c.restore()
def fare(k,x,y,s,yon,t): c=k.c; c.save(); c.translate(x,y-4*abs(q(t*16))); c.scale(s*yon,s); k.cizgi([(-60,-16),(-120,-26),(-170,-8+10*q(t*9))],12,.8,.2); P=[(-70,0),(-76,-40),(-20,-70),(50,-50),(92,-14),(70,0)]; k.dol(P,'#a8a0b0'); k.cizgi(P,11,kapali=True); daire(k,22,-62,20,'#e8b8c0',7); k.c.drawCircle(58,-30,6,k.boya(k.mur)); k.c.drawCircle(92,-14,8,k.boya('#e0707a')); c.restore()
def mizrak(k,x0,y0,x1,y1,w=22,uc=1,c_='#b98048'):
    k.cizgi([(x0,y0),(x1,y1)],w+14,.95,.95,ham=True); k.cizgi([(x0,y0),(x1,y1)],w,.95,.95,ham=True,c=c_); d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d; T=[(x1-uy*w*.6,y1+ux*w*.6),(x1+ux*w*3.4,y1+uy*w*3.4),(x1+uy*w*.6,y1-ux*w*.6)]
    if uc==1: k.dol(T,koyu(c_,1.15) if 0 else '#e0b078',ham=True); k.cizgi(T,10,.8,.8,ham=True)
def ucu(k,x,y,s,ac=0,c1='#b9b2c6'): balta(k,x,y,s,ac,1.,c1)
def kabuk(k,x,y,s,ac=0,delik=1.):
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); P=[(0,-150),(70,-110),(104,-20),(80,70),(20,140),(-40,120),(-92,40),(-90,-60),(-50,-130)]; k.dol(P,'#f7dcb8'); k.kes(P); k.dol([(20,-170),(140,-170),(140,170),(0,170),(60,30)],'#d9a878'); [k.cizgi([(-90,-70+i*50),(0,-40+i*50),(96,-76+i*50)],10,.4,.4,c='#c98a5a') for i in range(5)]; k.bit(); k.cizgi(P,15,kapali=True); delik>.03 and k.c.drawCircle(0,-84,26*delik,k.boya(k.mur)); c.restore()
def igne(k,x,y,s,ac=0,kirik=0.):
    c=k.c; c.save(); c.translate(x,y); c.rotate(ac); c.scale(s,s); A_=[(-26,-330),(0,-356),(26,-330),(24,-60),(-22,-40)]; B_=[(-22,-40),(24,-60),(18,150),(0,330),(-16,150)]
    for P,dx,r in((A_,-60*kirik,-16*kirik),(B_,70*kirik,20*kirik)): c.save(); c.translate(dx,abs(dx)*.4); c.rotate(r); k.dol(P,'#fff2d8',ham=True); k.dol([(4,-340),(26,-330),(24,-60),(18,150),(0,330)] if P is B_ else [(4,-350),(26,-330),(24,-60),(4,-50)],'#d8bc90',ham=True); k.cizgi(P+[P[0]],12,.9,.9,ham=True); P is A_ and (k.c.drawOval(skia.Rect(-11,-318,11,-268),k.boya(k.mur))); c.restore()
    c.restore()
def comlek(k,x,y,s,c1='#c97a4a',c2='#9a5230',kirik=0): c=k.c; c.save(); c.translate(x,y); c.scale(s,s); P=[(-80,-260),(-150,-160),(-130,-50),(0,0),(130,-50),(150,-160),(80,-260)]; k.dol(P,c1); k.kes(P); k.dol([(20,-280),(200,-280),(200,20),(40,20),(90,-120)],c2); [k.cizgi([(-150,-200+i*30),(150,-200+i*30)],8,.3,.3,c=c2) for i in range(2)]; k.bit(); k.cizgi(P,15,.9,.9); k.c.drawOval(skia.Rect(-96,-296,96,-236),k.boya(k.mur)); k.c.drawOval(skia.Rect(-80,-286,80,-248),k.boya('#5a2c1c')); c.restore()
def sal(k,x,y,s,t,n=5): c=k.c; c.save(); c.translate(x,y+8*q(t*2.4)); c.rotate(2.4*q(t*2)); c.scale(s,s); [(k.c.drawRoundRect(skia.Rect(-320,-i*30-14,320,-i*30+34),24,24,k.boya(k.mur)),k.c.drawRoundRect(skia.Rect(-308,-i*30-4,308,-i*30+24),16,16,k.boya('#b98048' if i%2 else '#a06a38')),k.c.drawCircle(308,-i*30+10,16,k.boya('#e8c08a'))) for i in range(n)][::-1]; [ip(k,[(a,30),(a+8,-n*30+16)],14) for a in(-200,190)]; c.restore()
def harita_(k,ad,lon,lat,z,ulke=(),deniz='#4f9ac0',kara_='#e8c98a',vur_='#d9562c'):
    "gercek kiyi verisi; ad = onbellek adi"
    def f(k):
        from topo import kara
        R(k,0,0,W,H,deniz); k.nokta((0,190,W,1700),28,lambda x,y:.18+.12*q(x*.005)*q(y*.004),koyu(deniz,.8),.7); M=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2))*57.3; Pn=lambda lo,la:(1450+(lo-lon)*z,900-(M(la)-M(lat))*z); L_=[]
        for a_,hal in kara():
            for h_ in hal:
                Q=[Pn(lo,max(-60,min(80,la))) for lo,la in h_]
                if max(x for x,_ in Q)<-200 or min(x for x,_ in Q)>W+200 or max(y for _,y in Q)<0 or min(y for _,y in Q)>1900: continue
                L_.append((a_,Q))
        for v in(0,1): [(k.dol(Q,vur_ if v else kara_,ham=True),k.cizgi(Q+[Q[0]],12 if v else 6,.9,.9,ham=True,c=None if v else koyu(kara_,.55))) for a_,Q in L_ if (a_ in ulke)==bool(v)]
    fon(k,'h_'+ad,f)
def igneli(k,x,y,t,s=1.): y=y-14*abs(q(t*4)); P=[(x,y),(x-70*s,y-120*s),(x-70*s,y-190*s),(x,y-250*s),(x+70*s,y-190*s),(x+70*s,y-120*s)]; k.dol(P,'#ffe03a'); k.cizgi(P,16,kapali=True); daire(k,x,y-166*s,34*s,'#ffffff',9)
def el_izi(k,x,y,s,ac=0,c='#a8705a'):
    k.c.save(); k.c.translate(x,y); k.c.rotate(ac); k.c.scale(s,s); G_=[(-150,120),(-160,-20),(-120,-60),(-110,-250),(-70,-262),(-56,-80),(-44,-290),(0,-306),(10,-86),(30,-270),(72,-262),(62,-60),(92,-190),(130,-176),(110,20),(90,150),(-60,190)]; k.dol(G_,c); k.c.restore()
def sprey(k,x,y,r,n,sd=2,c='#b0301c',a=1.): 
    m=min(1,n/140); gg=np.random.default_rng(sd+9); k.dol([(x+r*.80*m*gg.uniform(.86,1.1)*math.cos(v),y+r*.74*m*gg.uniform(.86,1.1)*math.sin(v)) for v in np.linspace(0,6.1,17)],c,.82*a)
    g=np.random.default_rng(sd); A_=g.uniform(0,6.28,n); R_=r*np.sqrt(g.uniform(0,1,n)); [k.c.drawCircle(x+u*math.cos(v),y+u*.92*math.sin(v),z,k.boya(c,a*max(.15,1-u/r*.7))) for u,v,z in zip(R_,A_,g.uniform(4,20,n))]
def mamut(k,x,y,s,yon,t):
    c=k.c; c.save(); c.translate(x,y); c.scale(s*yon,s); B,G='#8a5a3a','#5f3a26'
    for i,bx in enumerate((-190,150,-110,230)): u=26*q(t*2+i*1.6); k.cizgi([(bx,-200),(bx+u,-10)],118,.95,.8); k.cizgi([(bx,-200),(bx+u,-16)],88,.95,.8,c=G if i<2 else B)
    P=[(-290,-180),(-310,-330),(-200,-480),(0,-540),(160,-620),(310,-600),(380,-460),(330,-300),(260,-170),(0,-130)]; k.dol(P,B); k.kes(P); k.dol([(-330,-260),(0,-220),(360,-300),(360,0),(-330,0)],G); r=np.random.default_rng(2); [k.cizgi([(a,b),(a-6,b+60)],10,.8,.1,c=G) for a,b in zip(r.uniform(-280,300,40),r.uniform(-520,-220,40))]; k.bit(); k.cizgi(P,16,kapali=True); T=[(350,-430),(440,-330),(450,-150),(500,-60+20*q(t*2))]; k.cizgi(T,96,.95,.5); k.cizgi(T,68,.95,.5,c=B); [ (k.cizgi([(330+a,-330),(420+a,-190),(560+a,-210),(610+a,-330)],42,.95,.2),k.cizgi([(330+a,-330),(420+a,-190),(560+a,-210),(606+a,-326)],22,.95,.2,c='#fff4e0')) for a in(0,)]; k.dol([(150,-540),(250,-520),(240,-360),(170,-370)],G); k.cizgi([(150,-540),(250,-520),(240,-360),(170,-370)],13,kapali=True); k.c.drawCircle(316,-470,14,k.boya(k.mur)); k.c.drawCircle(320,-474,5,k.boya('#ffffff')); c.restore()
def panel(k,x0,x1,c0,c1,f,t=1.,t0=0.,y0=230,y1=1430):
    z=t-t0
    if z<=0: return
    dy=(1-min(1,z*5))*300; k.c.save(); k.c.clipRect(skia.Rect(x0,y0+dy,x1,y1+dy)); k.c.translate(0,dy); R(k,x0,y0,x1,y1,c0); k.nokta((x0,y0,x1,y1),24,lambda x,y:max(0,.40*(1-(y-y0)/800)),c1,.8); f(z); k.c.restore(); k.cizgi([(x0,y0+dy),(x1,y0+dy),(x1,y1+dy),(x0,y1+dy),(x0,y0+dy)],20,.9,.9,ham=True)
def sayfa(k): R(k,0,0,W,H,'#f3e3c0'); k.nokta((0,190,W,1700),26,lambda x,y:.22,'#d9b878',.8)

def f_acik(k): R(k,0,0,W,H,'#f7c48a'); k.nokta((0,190,W,800),25,lambda x,y:max(0,.40*(1-(y-190)/560)),'#e08a6a',.9); k.c.drawCircle(1450,800,190,k.boya('#fff0c0')); R(k,0,800,W,H,'#2f7fae'); k.cizgi([(0,800),(W,800)],13,.9,.9,ham=True); r=np.random.default_rng(7); [k.cizgi([(x,y),(x+60+(y-800)*.12,y-14),(x+120+(y-800)*.24,y)],7+(y-800)*.012,.3,.3,c='#8fd0ea') for x,y in zip(r.uniform(-100,W,90),r.uniform(830,1680,90))]; k.nokta((0,1100,W,H),24,lambda x,y:.40*max(0,(y-1150)/500),'#1c5a86',.95); [k.dol([(1300+a,820+i*50),(1600-a,820+i*50),(1560-a,834+i*50),(1340+a,834+i*50)],'#ffe8b0',.8) for i,a in enumerate((0,40,10,70,30))]; [ (k.dol(P,'#5a7a5a'),k.cizgi(P,10,.7,.7)) for P in([(120,800),(240,740),(380,756),(470,800)],[(2300,800),(2420,750),(2560,764),(2640,800)])]
