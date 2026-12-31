"""Facebook gun 13 TR: Berlin Duvari'ni kim yikti (kapisma). python3 film_berlin.py dene 1 1"""
from motor import *
import insan as I
I.KADRO.update(
 ber1=dict(I.KADRO['genc27'],**dict(sac='kabarik',srenk='#5a3218',isik='#b87a45',biyik=1,ust='kazak',kazakr=('#3f62a8','#2b4680'),pant='#2a3a5a',kravat=None)),
 ber2=dict(I.KADRO['kadin'],**dict(sac='dalga',srenk='#d9a83a',isik='#fff0b0',kadin=1,ust='kazakk',kazakr=('#c9281e','#8a1a14'),kravat=None)),
 ber3=dict(I.KADRO['genc27'],**dict(sac='dagin',srenk='#2a1c18',isik='#7a5a45',genc=1,ust='kazak',kazakr=('#4f8f5a','#2f6040'),pant='#3b4358',kravat=None)),
 ber4=dict(I.KADRO['kazici'],**dict(sac='kasket',srenk='#6b3a1c',isik='#c98350',sakal=1,ust='yelek',renk=('#8a6a45','#5c4a30'),kravat='#3a3a44')),
 ber5=dict(I.KADRO['kadin'],**dict(sac='orgu',srenk='#1c1418',isik='#5b6b98',kadin=1,ust='kazakk',kazakr=('#7a3a8a','#4f2260'),kravat=None)),
)
TR=os.environ.get('DIL','tr')=='tr'
ayar('berlin',['1989.','REAGAN','GORBAÇOV.','KAPIYI','KENDİSİ','MEMUR.'],dil=os.environ.get('DIL','tr'))
def cekic(k,u): p,ac=u; k.c.save(); k.c.translate(*map(float,p)); k.c.rotate(ac+180); k.cizgi([(0,-40),(0,330)],30,.9,.9,c='#a0632f'); k.dol([(-105,-40),(105,-40),(105,-140),(-105,-140)],'#3a3f4c',ham=True); k.cizgi([(-105,-40),(105,-40),(105,-140),(-105,-140),(-105,-40)],12,.9,.9,ham=True); k.cizgi([(-80,-120),(80,-120)],8,.5,.5,c='#8a90a0',ham=True); k.c.restore()
GRAF=['#e8401e','#ffde3a','#3fb0e8','#ff6ab0','#5fd06a','#ffffff']
def duvar(k,y0,y1,x0=0,x1=W,s=1.,graf=True,r=None):
    r=r or np.random.default_rng(7); w=int(150*s); x=x0
    while x<x1:
        kutu(k,x,y0,x+w-6,y1,'#c8c4bc','#a8a49c',9); k.nokta((x,y0,x+w,y1),14,lambda a,b:.18,'#8a867e',.6)
        if graf:
            for j in range(3):
                c=GRAF[r.integers(0,len(GRAF))]; yy=r.uniform(y0+60,y1-60); P=[(x+12+i*(w-30)/6,yy+r.uniform(-28,28)) for i in range(7)]
                k.cizgi(P,r.uniform(9,16)*s,.9,.9,c=c)
        x+=w
    k.dol([(x0,y0-38*s),(x1,y0-38*s),(x1,y0+4),(x0,y0+4)],'#d8d4cc'); k.cizgi([(x0,y0-38*s),(x1,y0-38*s)],8,.9,.9); k.cizgi([(x0,y0+4),(x1,y0+4)],8,.9,.9)
def f_gece(k):
    R(k,0,0,W,H,'#1c2a55'); k.nokta((0,0,W,1000),22,lambda x,y:max(0,.5*(1-y/900)),'#0e1638',.9)
    r=np.random.default_rng(3); [k.c.drawCircle(r.uniform(0,W),r.uniform(30,560),r.uniform(2,5),k.boya('#ffffff',.8)) for _ in range(60)]
    # Brandenburg Kapisi uzakta
    gx=760; kutu(k,gx-250,520,gx+250,575,'#8f8a9e','#6f6a80',8); [kutu(k,gx-240+i*92,575,gx-210+i*92,820,'#9f9aae','#7f7a90',7) for i in range(6)]
    kutu(k,gx-270,500,gx+270,530,'#8f8a9e',None,7); k.dol([(gx-60,500),(gx-40,440),(gx+40,440),(gx+60,500)],'#4a465a'); k.cizgi([(gx-60,500),(gx-40,440),(gx+40,440),(gx+60,500)],7,.9,.9)
    # uzak binalar
    x=-30
    while x<W:
        w_=r.uniform(120,200); y_=r.uniform(600,760)
        if not (gx-300<x<gx+260): kutu(k,x,y_,x+w_,880,'#2f3a68','#232d55',8); [kutu(k,x+20+i*50,y_+30+j*70,x+44+i*50,y_+66+j*70,'#ffd86a' if r.random()<.5 else '#1a2148',None,4) for i in range(int((w_-30)//50)) for j in range(int((880-y_-40)//70))]
        x+=w_+6
    R(k,0,880,W,H,'#3a3f52'); k.nokta((0,880,W,H),20,lambda a,b:.25,'#24283a',.7)
    duvar(k,900,1300)
    R(k,0,1300,W,H,'#5a5e70'); k.nokta((0,1300,W,H),18,lambda a,b:.3,'#3a3e50',.8); k.cizgi([(0,1300),(W,1300)],10,.9,.9)
    [k.cizgi([(W/2+(i-6)*170,1300),(W/2+(i-6)*360,H)],6,.7,.7,c='#464a5c',ham=True) for i in range(13)]
def kalabalik_ust(k,t):
    for j,(x,ad,ph) in enumerate(((150,'ber3',0),(330,'ber2',1.3),(560,'ber1',.6),(780,'ber5',2.),(960,'ber4',.9))):
        q=math.sin(t*4+ph); golge(k,x,862,70,.3)
        insan(k,ad,x,862,.22,dict(yaw=.2-.1*j,I=dict(gul=.9,agiz=.5),sag=(160,-260+30*q),sol=(-170,-230-30*q)))
def vuran(k,x,ad,t,ph,yon=1):
    a=(math.sin(t*5+ph)+1)/2; golge(k,x,1440,120)
    insan(k,ad,x,1440,.36,dict(yon=yon,yaw=.6*yon,I=dict(kizgin=.5,agiz=.5,kas=.6),sag=(150+70*a,-250+170*a),sol=(-140,170)),on={1:lambda kk,u:cekic(kk,(u[0],u[1]))})
    if a>.88: [k.cizgi([(x+yon*(190+i*14),1150+i*18),(x+yon*(230+i*22),1120+i*26)],7,.9,.9,c='#d8d4cc') for i in range(3)]
def s1(k,t,L):
    kam(k,1.06-.06*t/L,cx=560,cy=900); fon(k,'gece',f_gece); kalabalik_ust(k,t)
    for cx,cy in((610,1040),(700,1000)):
        k.dol([(cx-40,cy-30),(cx+30,cy-50),(cx+50,cy+10),(cx+10,cy+50),(cx-45,cy+25)],'#5a5e70'); k.cizgi([(cx-40,cy-30),(cx+30,cy-50),(cx+50,cy+10),(cx+10,cy+50),(cx-45,cy+25),(cx-40,cy-30)],7,.9,.9)
        [k.cizgi([(cx,cy),(cx+math.cos(a_)*110,cy+math.sin(a_)*110)],6,.8,.8) for a_ in(.3,1.4,2.6,3.9,5.1)]
    for i in range(6):
        v=((t*1.3+i/6)%1); x_=600+((i*53)%120); k.dol([(x_-14,0),(x_+14,-6),(x_+10,16),(x_-12,14)] if False else [(x_-14,1060+v*360),(x_+14,1054+v*360),(x_+10,1076+v*360),(x_-12,1074+v*360)],'#d8d4cc'); 
    vuran(k,480,'ber1',t,0); vuran(k,760,'ber4',t,1.7,-1)
    golge(k,960,1440,100); insan(k,'ber5',960,1440,.32,dict(yaw=-.5,yon=-1,I=dict(gul=1,agiz=.6),sag=(150,-260+40*math.sin(t*6)),sol=(-160,180)))
    etiket(k,560,250,'9 KASIM 1989 · BERLİN' if TR else 'NOV 9, 1989 · BERLIN',None,70)

SB=[(s1,0)]
if __name__=='__main__': calis(SB)
