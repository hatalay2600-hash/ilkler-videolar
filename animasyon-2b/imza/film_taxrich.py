"""Facebook gun 13 EN-2: Tax the rich - who's right? python3 film_taxrich.py dene 1 1"""
from kapis_en import *
ayar('taxrich',['RICH,','EVERYTHING,','RIGHT?','THIRTY-EIGHT','THREE','LOWER','REALLY','ARGUMENT?'],dil='en')
def B(s_,n=0): return [w[1] for w in A.KW if w[0].strip('.,?!:')==s_][n]
def bar(k,x,y0,w,h,c,ust,alt,alt_c='#1c1c28'):
    kutu(k,x-w/2,y0-h,x+w/2,y0,c,None,10); k.yaz(ust,x,y0-h-30,70,'#ffffff',22); k.yaz(alt,x,y0+70,46,alt_c,0)
def tahta(k): R(k,0,0,W,H,'#f4ead8'); k.nokta((0,0,W,H),22,lambda x,y:.12,'#d9c8a8',.6); kutu(k,60,330,800,1250,'#ffffff',None,10); k.cizgi([(110,1150),(750,1150)],10,.9,.9)
def f_cati(k):
    R(k,0,0,W,H,'#2a2a55'); k.nokta((0,0,W,900),22,lambda x,y:.25,'#151535',.8)
    r=np.random.default_rng(4); [k.c.drawCircle(r.uniform(0,W),r.uniform(20,500),r.uniform(2,4),k.boya('#ffffff',.8)) for _ in range(40)]
    x=-30
    while x<W: w=r.uniform(120,200); h=r.uniform(380,700); bina(k,x,1100,w,h,'#3a3a70','#2a2a58',r=r); x+=w+8
    kutu(k,0,1100,W,1240,'#8a6a45',None,10); [k.cizgi([(x,960),(x,1100)],10,.9,.9,c='#d8d4cc') for x in range(20,W,90)]; k.cizgi([(0,960),(W,960)],12,.9,.9,c='#d8d4cc')
    R(k,0,1240,W,H,'#c8b088'); [k.cizgi([(0,y),(W,y)],5,.5,.5,c='#a08a60',ham=True) for y in range(1300,H,90)]; k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def yat(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s)
    k.dol([(-420,0),(420,0),(330,120),(-360,120)],'#ffffff'); k.cizgi([(-420,0),(420,0),(330,120),(-360,120),(-420,0)],10,.9,.9)
    kutu(k,-220,-110,200,0,'#e8eef4',None,9); [kutu(k,-190+i*90,-85,-130+i*90,-35,'#3f62a8',None,5) for i in range(4)]; kutu(k,-100,-190,120,-110,'#e8eef4',None,8)
    c.restore()
def f_liman(k):
    R(k,0,0,W,H,'#ffd9a0'); k.c.drawCircle(780,420,140,k.boya('#fff0b0'))
    R(k,0,900,W,1240,'#3f8fbf'); k.nokta((0,900,W,1240),18,lambda x,y:.25,'#2f6f9f',.8); yat(k,560,1080,1.0)
    kutu(k,700,520,1040,900,'#fffdf5','#e8e0d0',10); k.dol([(680,520),(870,430),(1060,520)],'#c9281e'); [kutu(k,730+i*100,580,790+i*100,660,'#9fd3f0',None,5) for i in range(3)]
    R(k,0,1240,W,H,'#d8c8a0'); [k.cizgi([(x,1240),(x+(x-W/2)*.6,H)],6,.6,.6,c='#b0a080',ham=True) for x in range(0,W+1,120)]; k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def s1(k,t,L):
    kam(k,1.04-.04*t/L,cx=600,cy=1000); fon(k,'sehir',f_sehir)
    golge(k,600,1440,170); insan(k,'protestocu',600,1440,.56,dict(yaw=.4,I=dict(kizgin=.7,agiz=.4+.3*math.sin(t*7)),sag=(160,-160+30*math.sin(t*5)),sol=(-130,200)),on=elde(el_tabela('TAX THE RICH')))
    golge(k,900,1440,120); insan(k,'yegen',900,1440,.42,dict(yon=-1,yaw=-.4,I=dict(kizgin=.5),sag=(200,-330+30*math.sin(t*6)),sol=(-130,200)))
def s2(k,t,L):
    kam(k,1.04-.04*t/L,cx=600,cy=1000); fon(k,'cati',f_cati)
    golge(k,600,1440,170); insan(k,'takimli',600,1440,.56,dict(yaw=.4,I=dict(kizgin=.4,agiz=.4),sag=(220,-150),sol=(-130,200)),on=elde(el_form))
    efekt(k,'WE ALREADY PAY!',540,560,90,'#ffde3a',t,-4)
def s3(k,t,L):
    kam(k,1.0+.07*t/L,cx=540,cy=1000); fon(k,'isin',lambda q:isin(q,W/2,760,'#7a3a8a','#9a5aaa',26,'#e0b0f0',950))
    q=math.sin(t*6)
    golge(k,300,1440,150); insan(k,'protestocu',300,1440,.5,dict(yaw=.5,I=dict(kizgin=.6,agiz=.3+.3*q),sag=(260,-200+50*math.sin(t*4)),sol=(-130,200)),on=elde(el_tabela('3.3%','#bfd8ff')))
    golge(k,800,1440,150); insan(k,'takimli',800,1440,.5,dict(yon=-1,yaw=-.5,I=dict(kizgin=.6,agiz=.3-.3*q),sag=(260,-200+50*math.sin(t*4)),sol=(-130,200)),on=elde(el_tabela('38.4%','#ffd0d0',True)))
def s4(k,t,L):
    kam(k,1.0+.07*t/L,cx=540,cy=1000); fon(k,'isin2',lambda q:isin(q,W/2,760,'#ff8f1f','#ffab4a',28,'#ffe0a0',950))
    e=10*math.sin(t*2.5); k.c.save(); k.c.translate(540,900); k.c.rotate(e); k.cizgi([(-360,0),(360,0)],18,.9,.9)
    for sx,lab,c in((-300,'RICH','#3f62a8'),(300,'EVERYONE','#c9281e')): k.cizgi([(sx,0),(sx,160)],8,.9,.9); kutu(k,sx-150,160,sx+150,260,c,None,10); k.yaz(lab,sx,232,52,'#ffffff',16)
    k.c.restore(); k.dol([(510,900),(570,900),(600,1300),(480,1300)],'#8a6a45'); k.cizgi([(510,900),(570,900),(600,1300),(480,1300),(510,900)],10,.9,.9)
    efekt(k,'?',540,420,180,'#ffffff',t,4)
def s5(k,t,L):
    kam(k,1.0+.06*t/L,cx=560,cy=900); tahta(k); u=min(1,t/.8); bar(k,280,1150,200,206*2.0*u,'#3f62a8','20.6%','INCOME'); etiket(k,430,250,'TOP 1% · 2023',None,64)
    golge(k,920,1440,150); insan(k,'takimli',920,1440,.48,dict(yon=-1,yaw=-.4,I=dict(gul=.4),sag=(260,-220+40*math.sin(t*4)),sol=(-130,200)))
def s6(k,t,L):
    kam(k,1.0+.06*t/L,cx=560,cy=900); tahta(k); bar(k,280,1150,200,206*2.0,'#3f62a8','20.6%','INCOME'); u=min(1,t/.8); bar(k,580,1150,200,384*2.0*u,'#c9281e','38.4%','TAXES'); etiket(k,430,250,'TOP 1% · 2023',None,64)
    golge(k,920,1440,150); insan(k,'takimli',920,1440,.48,dict(yon=-1,yaw=-.4,I=dict(gul=.8,agiz=.4),sag=(260,-300+40*math.sin(t*4)),sol=(-130,200)))
def s7(k,t,L):
    kam(k,1.0+.06*t/L,cx=560,cy=900); tahta(k); u=min(1,t/.6); bar(k,280,1150,200,123*2.0,'#5fd06a','12.3%','INCOME'); bar(k,580,1150,200,33*2.0*u,'#c9281e','3.3%','TAXES'); etiket(k,430,250,'BOTTOM 50%',None,64)
    golge(k,920,1440,150); insan(k,'iscien',920,1440,.48,dict(yon=-1,yaw=-.4,I=dict(gul=.4),sag=(170,-40+60*math.sin(t*3)),sol=(-130,200)))
def s8(k,t,L): kam(k,1.0+.07*t/L,cx=540,cy=1000); fon(k,'skor',lambda q:isin(q,W/2,760,'#1f3a6b','#2b4f8a',26,'#8fb0e0',950)); skor(k,1,0); golge(k,540,1440,150); insan(k,'takimli',540,1440,.52,dict(yaw=.3,I=dict(gul=1,agiz=.5),sag=(200,-330),sol=(-200,-330)))
def s9(k,t,L):
    kam(k,1.06-.05*t/L,cx=560,cy=1000); fon(k,'liman',f_liman)
    golge(k,600,1440,170); insan(k,'milyarder',600,1440,.56,dict(yaw=.4,I=dict(gul=.9),sag=(200,-60),sol=(-130,200)))
    etiket(k,540,250,'THE VERY TOP',None,70)
def s10(k,t,L):
    kam(k,1.02,cx=560,cy=1000); fon(k,'liman',f_liman)
    golge(k,600,1440,170); insan(k,'milyarder',600,1440,.56,dict(yaw=.4,I=dict(gul=.7),sag=(240,-200),sol=(-130,200)))
    etiket(k,540,250,'~1,500 RETURNS',None,64); fiyat(k,540,420,'$78M+ EACH',b=74,ac=-3)
    for i in range(4): v=((t*.8+i/4)%1); kese(k,820+20*math.sin(i+v*3),760+v*500,.5)
def s11(k,t,L):
    kam(k,1.0+.06*t/L,cx=560,cy=900); tahta(k); u=min(1,t/.8); bar(k,280,1150,200,263*2.4,'#3f62a8','26.3%','TOP 1%'); bar(k,580,1150,200,236*2.4*u,'#ffb03a','23.6%','TOP .001%')
    etiket(k,430,250,'AVERAGE TAX RATE',None,60)
    golge(k,920,1440,150); insan(k,'protestocu',920,1440,.48,dict(yon=-1,yaw=-.4,I=dict(sok=.8,agiz=.5),sag=(260,-220+40*math.sin(t*4)),sol=(-130,200)))
def s12(k,t,L): kam(k,1.0+.07*t/L,cx=540,cy=1000); fon(k,'skor',lambda q:isin(q,W/2,760,'#1f3a6b','#2b4f8a',26,'#8fb0e0',950)); skor(k,1,1); golge(k,540,1440,150); insan(k,'protestocu',540,1440,.52,dict(yaw=.3,I=dict(gul=1,agiz=.5),sag=(200,-330),sol=(-200,-330)))
def s13(k,t,L):
    kam(k,1); fon(k,'cati',f_cati); v=math.sin(t*4)*20
    golge(k,330,1440,150); insan(k,'doktor',330+v*.3,1440,.5,dict(yaw=.5,I=dict(kizgin=.8,kas=.8),sag=(300,-80),sol=(-130,200)))
    golge(k,780,1440,150); insan(k,'milyarder',780+v*.3,1440,.5,dict(yon=-1,yaw=-.5,I=dict(gul=.6,kas=.4),sag=(300,-80),sol=(-130,200)))
    kese(k,555+v*.3,1170,.7); etiket(k,330,640,'RICH',None,60,1,-4,'#bfe3f2'); etiket(k,780,640,'REALLY RICH',None,56,1,4,'#ffd860')
def s13b(k,t,L):
    kam(k,1.12-.06*t/L,cx=640,cy=1050); fon(k,'cati',f_cati); v=math.sin(t*5)*30
    golge(k,380,1440,150); insan(k,'doktor',380+v*.3,1440,.52,dict(yaw=.5,I=dict(kizgin=1,kas=1,agiz=.6),sag=(300,-60),sol=(-130,200)))
    golge(k,800,1440,150); insan(k,'milyarder',800+v*.3,1440,.52,dict(yon=-1,yaw=-.5,I=dict(gul=1,agiz=.4),sag=(300,-60),sol=(-130,200)))
    kese(k,590+v*.3,1160,.75); efekt(k,'REALLY RICH!',560,560,100,'#ffde3a',t,-5)
def s14(k,t,L):
    kam(k,1.02,cx=600,cy=950); fon(k,'sofra',f_sofra); q=math.sin(t*6)
    golge(k,330,1440,140); insan(k,'protestocu',330,1440,.48,dict(yaw=.4,I=dict(kizgin=.5,agiz=.3+.3*q),sag=(200,-200),sol=(-130,200)),on=elde(el_tabela('23.6%','#ffe0a0')))
    golge(k,790,1440,140); insan(k,'takimli',790,1440,.48,dict(yon=-1,yaw=-.4,I=dict(kizgin=.5,agiz=.3-.3*q),sag=(200,-200),sol=(-130,200)),on=elde(el_tabela('38.4%','#ffd0d0',True)))
    masa_on(k)
SB=[(s1,0),(s2,B('They')),(s3,B('Both')),(s4,B('So')),(s5,B('In')),(s6,B('and',1)),(s7,B('The')),(s8,B('Point')),(s9,B('But')),(s10,B('About')),(s11,B('paid',2)),(s12,B('Point',1)),(s13,B('If')),(s13b,B("It's")),(s14,B('So',1))]
if __name__=='__main__': calis(SB)
