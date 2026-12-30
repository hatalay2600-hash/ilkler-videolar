"""En kucuk ornek, buradan kopyala. Dikey: python3 film_ornek.py dene 0.5,2.5 2   Yatay: YON=yatay python3 film_ornek.py dene 0.5,2.5 1
Kurallar: arka plan 0..W genisligini TAMAMEN doldurur (W yatayda 2667); zemin 1240-1330'da baslar, H'ye iner; ayaklar y 1400-1440."""
from motor import *
ayar('ornek_konu',['YAPIYORUZ'],dil=os.environ.get('DIL','tr'))
def f_sokak2(k):
    R(k,0,0,W,H,'#5fc3d6'); k.nokta((0,0,W,900),24,lambda x,y:max(0,.42*(1-y/800)),'#2f8fb0',.9); k.c.drawCircle(W*.72,400,110,k.boya('#fff3b8')); r=np.random.default_rng(4); x=-40
    while x<W:
        w=r.uniform(260,380); y=r.uniform(480,720); c,g=[('#f0c98a','#c9985a'),('#e08a5a','#b5603a'),('#d9c2e0','#a78bb5')][r.integers(0,3)]; kutu(k,x,y,x+w,1240,c,g,12)
        [kutu(k,x+40+i*110,y+70+j*170,x+100+i*110,y+170+j*170,'#4a3a4a',None,8) for i in range(int((w-60)//110)) for j in range(int((1080-y)//170))]; x+=w+4
    R(k,0,1240,W,H,'#d8bd88'); k.cizgi([(0,1240),(W,1240)],12,.9,.9,ham=True); [k.cizgi([(W/2+(i-9)*150,1240),(W/2+(i-9)*330,H)],7,.8,.8,ham=True,c='#a88a5a') for i in range(19)]
def s1(k,t,L):
    kam(k,1.05-.05*t/L); fon(k,'sokak',f_sokak2); q=math.sin(t*3)
    [(golge(k,W/2+dx,1430,150),insan(k,ad,W/2+dx,1430,.95,dict(yaw=y,I=dict(gul=.7,agiz=.2,bakis=(y,0)),sag=(260,-40+30*q),sol=(-120,310),dirsek=(1,1)))) for ad,dx,y in(('romali',330,-.4),)+((('titus',-330,.4),('vespa',-900,.4)) if YATAY else ())]
def s2(k,t,L): kam(k,1); fon(k,'isin',lambda q:isin(q,W/2,800,'#c9281e','#e04a34',30,'#ffd98a',950)); efekt(k,'BUM!',W*.55,300,170,'#ffe03a',t,-6); golge(k,W/2+200,1430,150); insan(k,'fulon',W/2+200,1430,1.,dict(yaw=.3,I=dict(kas=.6,goz=.4),sag=(270,-40),sol=(-120,310),dirsek=(1,1)))
SB=[(s1,0),(s2,bs('yapıyoruz'))]
if __name__=='__main__': calis(SB)
