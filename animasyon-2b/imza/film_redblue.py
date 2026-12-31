"""Facebook gun 13 EN-1: Red states vs blue states, who pays? python3 film_redblue.py dene 1 1"""
from kapis_en import *
from harita2 import harita_ciz
ayar('redblue',['BLUE','RED','PAYS','BILLS?','TWO','TAKER,','BORROWED'],dil='en')
def B(s_,n=0): return [w[1] for w in A.KW if w[0].strip('.,?!:')==s_][n]
def harita(k):
    if 'us' not in A.FON:
        q=Kagit(2); A._P=harita_ciz(q,-79.6,27.0,50.0); A.FON['us']=q.y.makeImageSnapshot()
    fon(k,'us',None)
    return A._P
YER={'NJ':(-74.5,40.1),'MA':(-71.8,42.3),'NY':(-75.5,42.9),'KY':(-85.3,37.6),'WV':(-80.6,38.6),'DC':(-77.0,38.9)}
AD={'NJ':'NEW JERSEY','MA':'MASSACHUSETTS','NY':'NEW YORK','KY':'KENTUCKY','WV':'WEST VIRGINIA','DC':'WASHINGTON'}
def nokta(k,P,s_,c,t=1,yaz=True,dy=-70,lx=None,ly=None):
    x,y=P(*YER[s_]); z=min(1,t*3); k.c.drawCircle(x,y,34*z,k.boya(k.mur)); k.c.drawCircle(x,y,26*z,k.boya(c))
    lx is not None and z>.5 and k.cizgi([(x,y),(lx,ly)],6,.9,.9)
    yaz and z>.5 and etiket(k,lx if lx is not None else min(max(x,230),W-230),ly if ly is not None else y+dy,AD[s_],None,46,1,-2,c if c!='#ffffff' else '#ffde60')
def akis(k,P,a,b,t,yon=1):
    (x0,y0),(x1,y1)=P(*YER[a]),P(*YER[b])
    for i in range(3):
        v=((t*.9+i/3)%1); x=x0+(x1-x0)*v; y=y0+(y1-y0)*v-60*math.sin(v*math.pi); dolar(k,x,y,.42,ac=-10+20*v)
def s1(k,t,L):
    kam(k,1.04-.04*t/L,cx=600,cy=1000); fon(k,'sehir',f_sehir)
    golge(k,600,1440,170); insan(k,'mavi',600,1440,.56,dict(yaw=.4,I=dict(gul=.8,agiz=.4),sag=(250,-300),sol=(-130,200)),on=elde(el_tabela('WE PAY','#bfd8ff')))
    etiket(k,540,250,'BLUE STATES',None,72,1,-2,'#6ab0ff')
def s2(k,t,L):
    kam(k,1.04-.04*t/L,cx=600,cy=1000); fon(k,'kirsal',f_kirsal)
    q=math.sin(t*6); golge(k,560,1440,170); insan(k,'kirmizi',560,1440,.56,dict(yaw=.4,I=dict(kizgin=.7,agiz=.4+.3*q),sag=(270,-150+20*q),sol=(-130,200)))
    etiket(k,540,250,'RED STATES',None,72,1,-2,'#ff8a7a'); efekt(k,'WASTE!',760,560,110,'#c9281e',t,-6)
def sofra(k,t,konus=0,donmus=False):
    q=math.sin(t*6)
    for i,(x,ad,yo,s_) in enumerate(((300,'amca',1,.5),(560,'teyze',1,.46),(800,'yegen',-1,.5),(980,'kuzen',-1,.44))):
        golge(k,x,1440,120)
        if donmus: I_=dict(sok=1,agiz=.6); sg=(150,40)
        elif i==konus: I_=dict(kizgin=.8,agiz=.4+.4*q); sg=(260,-160+30*q)
        elif i==2: I_=dict(kizgin=.6,agiz=.3+.3*math.sin(t*6+2)); sg=(250,-120-30*q)
        else: I_=dict(gul=.4); sg=(150,40)
        insan(k,ad,x,1440,s_,dict(yon=yo,yaw=.4*yo,I=I_,sag=sg,sol=(-130,200)))
    masa_on(k)
def s3(k,t,L): kam(k,1.02,cx=600,cy=950); fon(k,'sofra',f_sofra); sofra(k,t); etiket(k,540,640,'THANKSGIVING',None,70,1,-3,'#ffde60')
def s4(k,t,L):
    kam(k,1); fon(k,'isin',lambda q:isin(q,W/2,760,'#7a3a8a','#9a5aaa',26,'#e0b0f0',950))
    for x,ad,yo in((300,'mavi',1),(780,'kirmizi',-1)): golge(k,x,1440,150); insan(k,ad,x,1440,.5,dict(yon=yo,yaw=.5*yo,I=dict(kizgin=.6),sag=(280,-80),sol=(-130,200)))
    dolar(k,540,1100,1.0,ac=8*math.sin(t*3)); efekt(k,'?',540,420,180,'#ffffff',t,4)
def s5(k,t,L):
    kam(k,1); P=harita(k); etiket(k,540,250,'2023',None,80)
    nokta(k,P,'NJ','#ff6a5a',t,lx=560,ly=800); nokta(k,P,'MA','#ff6a5a',t,dy=-80); nokta(k,P,'DC','#ffffff',t,False)
def s6(k,t,L):
    kam(k,1); P=harita(k); nokta(k,P,'DC','#ffffff',1,True,dy=90)
    nokta(k,P,'NJ','#ff6a5a',1,False); nokta(k,P,'MA','#ff6a5a',1,False); akis(k,P,'NJ','DC',t); akis(k,P,'MA','DC',t+.5)
    etiket(k,540,250,'ONLY 2 STATES GAVE MORE',None,52)
def s7(k,t,L):
    kam(k,1); P=harita(k); nokta(k,P,'DC','#ffffff',1,False); nokta(k,P,'NY','#6ab0ff',t,True,dy=-80); akis(k,P,'DC','NY',t)
def s8(k,t,L):
    kam(k,1); P=harita(k); nokta(k,P,'DC','#ffffff',1,False); nokta(k,P,'KY','#ff8a7a',t,True,lx=330,ly=780); nokta(k,P,'WV','#ff8a7a',t,True,lx=700,ly=700); akis(k,P,'DC','KY',t); akis(k,P,'DC','WV',t+.3)
def s9(k,t,L): kam(k,1.03,cx=600,cy=950); fon(k,'sofra',f_sofra); sofra(k,t,donmus=True); efekt(k,'...',540,700,140,'#1c1c28',t,0)
def s10(k,t,L):
    kam(k,1.03-.03*t/L,cx=560,cy=950); fon(k,'dc',f_dc)
    golge(k,560,1440,170); insan(k,'senator',560,1440,.56,dict(yaw=.4,I=dict(gul=.9,agiz=.3),sag=(250,-150),sol=(-130,200)),on=elde(el_kart))
    for i in range(5): v=((t*.7+i/5)%1); dolar(k,760+90*math.sin(i*2+v*3),700+v*600,.45,ac=40*v)
    etiket(k,540,250,'EVERY STATE GETS MORE',None,54)
def s11(k,t,L):
    kam(k,1); fon(k,'borc',lambda q:(R(q,0,0,W,H,'#1c1c28'),q.nokta((0,0,W,H),22,lambda x,y:.2,'#3a3a4a',.7)))
    n=int(40_830_000_000_000+t*92_600); kutu(k,90,330,990,560,'#000000',None,10); k.yaz('NATIONAL DEBT',540,410,52,'#ffffff',0); k.yaz('$'+format(n,','),540,520,62,'#ff5a4a',0)
    golge(k,560,1440,170); insan(k,'senator',560,1440,.56,dict(yaw=.4,I=dict(sok=.6),sag=(200,-60),sol=(-130,200)),on=elde(el_kart))
def s12(k,t,L):
    kam(k,1); fon(k,'isin2',lambda q:isin(q,W/2,820,'#1f3a6b','#2b4f8a',26,'#8fb0e0',950))
    v=math.sin(t*4)*20
    golge(k,300,1440,150); insan(k,'mavi',300+v*.3,1440,.5,dict(yaw=.5,I=dict(kizgin=.8,kas=.8),sag=(300,-80),sol=(-130,200)))
    golge(k,790,1440,150); insan(k,'kirmizi',790+v*.3,1440,.5,dict(yon=-1,yaw=-.5,I=dict(kizgin=.8,kas=.8),sag=(300,-80),sol=(-130,200)))
    cek(k,545+v*.3,1100,.8,'BORROWED',ac=v*.1)
def s13(k,t,L):
    kam(k,1.0+.06*t/L,cx=540,cy=1000); R(k,0,0,W/2,H,'#2f5fb8'); R(k,W/2,0,W,H,'#c9281e'); k.nokta((0,0,W,H),22,lambda x,y:.22,'#1c1c28',.4); k.cizgi([(W/2,0),(W/2,H)],14,.9,.9)
    q=math.sin(t*4)
    golge(k,300,1440,150); insan(k,'mavi',300,1440,.52,dict(yaw=.5,I=dict(kizgin=.4,agiz=.3+.3*q),sag=(260,-220+40*q),sol=(-130,200)))
    golge(k,790,1440,150); insan(k,'kirmizi',790,1440,.52,dict(yon=-1,yaw=-.5,I=dict(kizgin=.4,agiz=.3-.3*q),sag=(260,-220-40*q),sol=(-130,200)))
    dolar(k,545,800,1.1,ac=8*math.sin(t*3)); efekt(k,'?',545,420,170,'#ffffff',t,4)
SB=[(s1,0),(s2,B('Red')),(s3,B('Your')),(s4,B('So')),(s5,B('In')),(s6,B('sent')),(s7,B('Even')),(s8,B('Kentucky')),(s9,B('But')),(s10,B('Almost')),(s11,B('because')),(s12,B('Red',1)),(s13,B('Red',2))]
if __name__=='__main__': calis(SB)
