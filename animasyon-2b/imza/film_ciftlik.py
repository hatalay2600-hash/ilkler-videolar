"""Leo & Biscuit: ciftlik bolumu (cocuk cizgi roman). YON=yatay python3 film_ciftlik.py dene 0.6,1.4 2"""
from leo_ciftlik import *
import json, leo_minik as LM
S_=json.load(open(f'{YER}/ciftlik/satirlar.json')); D_=json.load(open(f'{YER}/ciftlik/diyalog.json'))
A.d='ciftlik'; A.KW=json.load(open(f'{YER}/ciftlik/kelime.json')); A.SURE=S_[-1]['son']+1.4; A.FIL=['','','']; A.FON={}; A.h={}; A.halit=False; A.HT=99; A.HX=0
A.sari={'COW','HEN','DUCK','SHEEP','PIG','HORSE','LAMB','MILK','EGG','WOOL','MUD','FARM','BALL','CHICKS','COOL','FAST'}
T=lambda i:S_[i]['bas']; E=lambda i:S_[i]['son']
def bul(m): return next(i for i,s in enumerate(S_) if s['metin'].startswith(m))
gk=lambda k,x,y,w:golge(k,x,y,w,.28)
def kamA(k,z,cx,Y,ek):
    "dunyadaki (cx,Y) noktasi ekranda yatay ortaya, dikeyde ek'e gelir; kenar disi asla gorunmez"
    z=max(1.,z); h=1333.4/z; cx=min(max(cx,h),W-h); ek=min(max(ek,1690-z*(H-Y)),190+z*Y)
    k.c.translate(W/2,ek); k.c.scale(z,z); k.c.translate(-cx,-Y)
def ag(Ta,kim,g=.6):
    "o anda bu kisi (ya da koro) konusuyor/soyluyorsa agiz acikligi"
    for s in S_:
        if s['bas']-.02<=Ta<=s['son'] and (s['kim']==kim or (s['kim']=='C' and kim!='H')): return g*(.35+.65*abs(q(Ta*11.3+len(kim))))
    return 0.
def adim(t,h=3.4,g=56): f=(t*h)%1; u=lambda p:(lambda z:(g*(1-4*z),0) if z<.5 else (g*(-1+4*(z-.5)),52*math.sin(math.pi*(z-.5)*2)))((f+p)%1); return u(0),u(.5)
def leo(k,x,y,s,t,Ta,**P):
    I=dict(gul=1,agiz=ag(Ta,'L'),kas=.6,bakis=P.pop('bak',(.6,0))); I.update(P.pop('I',{})); gk(k,x,y-10,150*s); minik(k,'leo',x,y,s,dict(P,I=I),t)
def kopek(k,x,y,s,t,Ta,camur=None,**P):
    cm=Ta>T(bul('Oh no, Biscuit'))-.6 if camur is None else camur; gk(k,x,y-20,160*s)
    if cm: o=LM.BIS; LM.BIS=('#e6c9a0','#c49a6a','#ffffff'); biscuit(k,x,y,s,P,t); LM.BIS=o; c=k.c; sx=s*P.get('yon',1); [c.drawCircle(x+a*sx,y-P.get('zip',0)+b*s,r*s,k.boya('#8a5a32',.85)) for a,b,r in((-40,-140,34),(60,-110,26),(110,-300,22),(30,-330,18),(-90,-90,20))]
    else: biscuit(k,x,y,s,P,t)
def kon(k,t,c1='#ffe03a',n=26,y0=-80):
    "yavas dusen konfeti (sabit tohum)"
    for i in range(n):
        x=(i*263.7)%W; y=y0+((t*170+i*137)%1500); a=t*2+i
        c=k.c; c.save(); c.translate(x+30*q(t*1.5+i),y); c.rotate(math.degrees(a)%360); k.dol([(-14,-8),(14,-8),(14,8),(-14,8)],('#ff5c8a','#ffe03a','#7fe0ff','#7ed957','#b57bff','#ff8a3c')[i%6],ham=True); c.restore()
def notalar(k,t,x,y,n=3):
    for i in range(n):
        u=((t*.8+i/n)%1); X=x+60*q(t*2+i*2)+i*60-60; Y=y-u*300; a=1-u
        if a>.1: c=k.c; c.save(); c.translate(X,Y); c.rotate(10*q(t*3+i)); k.c.drawCircle(0,0,22,k.boya(k.mur)); k.c.drawCircle(0,0,13,k.boya(('#ff5c8a','#3f9fff','#ffe03a')[i%3])); k.cizgi([(16,0),(16,-70),(46,-56)],10,.9,.9,ham=True); c.restore()
def kelebek(k,t,x0,y0,c1='#ff8ab8',f=0):
    x=x0+220*q(t*.6+f); y=y0+60*q(t*1.3+f); w=abs(q(t*14+f)); c=k.c; c.save(); c.translate(x,y)
    for a in(-1,1): W_=[(0,0),(a*50*w+a*6,-46),(a*60*w+a*8,0),(a*40*w+a*5,34)]; k.dol(W_,c1); k.cizgi(W_,8,kapali=True)
    k.cizgi([(0,-20),(0,24)],12,.8,.8); c.restore()
def kus(k,t,x0,y0,f=0): x=x0+(t*120+f*300)%900; y=y0+20*q(t*2+f); w=18*q(t*9+f); k.cizgi([(x-34,y-w),(x,y),(x+34,y-w)],9,.4,.4)
def soru(k,x,y,t,b=150): z=min(1.1,yay(t,0,2.5,6)); z>.05 and k.yaz('?',x,y+10*q(t*4),b*z,'#ffe03a',b*.2,ac=10*q(t*3))
def kart(k,s,x,y,b,t,c1='#ffe03a',ac=-3): z=min(1.06,yay(t,0,2.6,7)); z>.05 and k.yaz(s,x,y,b*z,c1,b*.2,ac=ac)
def sweater(k,x,y,s,c1='#ff5c8a'):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); Sw=[(-90,-110),(-40,-120),(0,-96),(40,-120),(90,-110),(150,-40),(110,-10),(80,-40),(80,110),(-80,110),(-80,-40),(-110,-10),(-150,-40)]; k.dol(Sw,c1,ham=True); k.cizgi(Sw+[Sw[0]],12,.9,.9,ham=True); [k.cizgi([(-80,y_),(80,y_)],10,.9,.9,ham=True,c='#ffffff') for y_ in(10,50)]; c.restore()
def balon_ic(k,x,y,w,h,ciz):
    for i,(a,b,r) in enumerate(((x-w*.55,y+h*.75,22),(x-w*.45,y+h*.62,32))): daire(k,a,b,r,'#ffffff',9)
    B=[(x-w/2,y),(x-w/2+40,y-h/2),(x,y-h/2-20),(x+w/2-40,y-h/2),(x+w/2,y),(x+w/2-40,y+h/2),(x,y+h/2+20),(x-w/2+40,y+h/2)]; k.dol(B,'#ffffff'); k.cizgi(B,14,kapali=True); ciz()
def kova(k,x,y,s=1.):
    c=k.c; c.save(); c.translate(x,y); c.scale(s,s); B=[(-70,-150),(70,-150),(54,0),(-54,0)]; k.dol(B,'#b9d3e6',ham=True); k.dol([(-68,-150),(68,-150),(64,-120),(-64,-120)],'#ffffff',ham=True); k.cizgi(B+[B[0]],13,.9,.9,ham=True); k.cizgi([(-70,-150),(0,-240),(70,-150)],10,.6,.6); c.restore()
# ======================= SAHNELER =======================
def s_giris(k,t,L,Ta):   # 0: kosarak giris, top kacar
    kamA(k,1.0+.04*t/L,W/2,1500,1440); fon(k,'ciftlik',f_ciftlik)
    u=S(.3,1.2,t); inek(k,640,1262,.78,dict(yon=1,egik=-6+8*u,I=dict(bakis=(.8,0),agiz=.25*abs(q(t*9))*u,gul=.8)),t); cit(k,300,1000,1252)
    tavuk(k,1180,1046,.72,dict(yon=-1,zip=abs(q(t*7))*30,kanat=abs(q(t*14)),I=dict(saskin=1,agiz=.6*abs(q(t*10)),bakis=(-.6,.2))),t); efekt(k,'BUK-BUK!',1010,540,110,'#ffe03a',t-.4,6)
    X=-200+1250*min(t,1.5); a1,a2=adim(t); tx=X+520+300*t; ty=1450-abs(q(t*5.2))*260; gk(k,tx,1470,80); top(k,tx,ty,80,t*340)
    kopek(k,X-380,1540,1.0,t,Ta,yuru=1,zip=abs(q(t*12))*30,kulak=.2+.6*abs(q(t*12)),I=dict(bakis=(.8,-.1),dil=1.2))
    leo(k,X,1500,1.0,t,Ta,yaw=.5,don=7,aysol=a1,aysag=a2,zip=abs(q(t*10.7))*40,sol=(-200,-40),sag=(230,-120+30*q(t*10.7)),bak=(.9,-.1))
    [civciv(k,x+30*q(t*3+i),y,s_,t,6*q(t*8+i)) for i,(x,y,s_) in enumerate(((2050,1480,1.),(2160,1500,.85),(1960,1520,.75)))]
def s_halit1(k,t,L,Ta):   # Halit konusur: avluda kamera saga kayar, Leo ahiri gosterir
    kamA(k,1.15,1500+500*S(0,L,t),1520,1440); fon(k,'ciftlik',f_ciftlik); A_=k
    tavuk(k,1180,1046,.72,dict(yon=-1,kanat=.3*abs(q(t*3)),I=dict(bakis=(.6,.2))),t)
    leo(k,1650+120*t,1520,1.05,t,Ta,yaw=.4,sag=(250,-260+20*q(t*5)),sol=(-150,140),dirsek=(-1,1),zip=abs(q(t*4))*16,bak=(.9,-.4),I=dict(agiz=.4*abs(q(t*6)) if t<.8 else 0))
    kopek(k,1350+120*t,1560,1.0,t,Ta,poz='otur',kulak=.4*abs(q(t*5)),I=dict(bakis=(.8,-.4),dil=1))
    [civciv(k,2300+i*90+20*q(t*4+i),1560+i*10,.9,t,8*q(t*9+i)) for i in range(3)]; kus(k,t,1700,520); kus(k,t,1900,600,1)
def s_halit2(k,t,L,Ta):   # Leo ve Biscuit hayvanlari selamlar, inek moo der
    kamA(k,1.25-.08*t/L,1100,1520,1450); fon(k,'ciftlik',f_ciftlik)
    inek(k,640,1262,.78,dict(egik=4*q(t*2),I=dict(mutlu=t>1.2,agiz=.5*abs(q(t*8)) if .3<t<1.2 else 0)),t); cit(k,300,1000,1252); t>.3 and t<1.6 and efekt(k,'MOO!',560,620,120,'#ffffff',t-.3,-6)
    leo(k,1100,1520,1.1,t,Ta,yaw=-.3,sol=(-240,-200+40*q(t*9)),sag=(150,140),dirsek=(1,1),zip=abs(q(t*6))*20,bak=(-.8,-.3))
    kopek(k,1450,1560,1.,t,Ta,poz='otur',salla=1,kulak=.6*abs(q(t*7)),I=dict(mutlu=1,dil=1.2))
def s_soru(k,t,L,Ta):   # merak sorusu: Biscuit topu arar, yerde top yok
    kamA(k,1.55+.1*t/L,1500,1560,1560); fon(k,'ciftlik',f_ciftlik); y=1560; b=q(t*3)
    kopek(k,1500,y,1.2,t,Ta,egik=14*b,kulak=.3,I=dict(bakis=(b,.4),saskin=1,dil=0))
    soru(k,1500+300*(1 if (int(t*1.5)%2) else -1),900,(t*1.5)%1); soru(k,1820,800,t-.8,110)
    gk(k,2100,1490,90); k.cizgi([(2010,1470),(2060,1460)],10,.3,.3,c='#d9a560')
def s_ara(k,t,L,Ta):   # muzik girisi: genis avlu, hayvanlar kafa cikarir
    kamA(k,1.0,W/2,1540,1440); fon(k,'ciftlik',f_ciftlik); u=S(0,.8,t)
    inek(k,640,1262,.78,dict(egik=-8*q(t*4),I=dict(mutlu=1)),t); cit(k,300,1000,1252); tavuk(k,1180,1046-40*abs(q(t*5)),.72,dict(kanat=abs(q(t*10)),I=dict(mutlu=1)),t)
    koyun(k,2380,1330+400*(1-u),.6,dict(I=dict(mutlu=1)),t); domuz(k,1950,1360+500*(1-S(.3,1.1,t)),.55,dict(I=dict(mutlu=1)),t)
    leo(k,1300,1540,1.0,t,Ta,zip=abs(q(t*6))*50,sol=(-230,-160),sag=(230,-160),dirsek=(1,-1),I=dict(mutlu=1)); kopek(k,1620,1580,.95,t,Ta,zip=abs(q(t*6+1))*40,kulak=abs(q(t*6)),I=dict(mutlu=1))
    notalar(k,t,1300,700)
def dizi_dans(k,t,Ta,z=1.,cx=W/2,cy=1000,fonad='parti',hay=('inek','tavuk','koyun','domuz','at'),leo_s=1.05,renk=('#ffd84a','#ffb03a')):
    kamA(k,z,cx,1570,1450); fon(k,fonad,lambda q_:burst(q_,*renk)); b=t*(124/60)*math.pi; zz=abs(q(b)); sw=q(b)
    k.c.save(); k.c.translate(W/2,1600); k.c.scale(1,.22); [k.c.drawCircle(0,0,r_,k.boya(c1)) for r_,c1 in((1500,k.mur),(1480,'#7ed957'),(1200,'#a5e36b'),(900,'#c6ec8c'))]; k.c.restore()
    X={'inek':330,'tavuk':800,'koyun':2380,'domuz':1900,'at':2560}
    for i,h in enumerate(hay):
        zi=abs(q(b+i)); P=dict(zip=40*zi,egik=8*q(b+i),I=dict(mutlu=1,agiz=ag(Ta,'C',.5)))
        if h=='inek': inek(k,X[h]+40,1540,.62,P,t)
        if h=='tavuk': tavuk(k,X[h],1560,.75,dict(P,kanat=zi),t)
        if h=='koyun': koyun(k,X[h]-120,1540,.62,dict(P,yon=-1),t)
        if h=='domuz': domuz(k,X[h],1560,.55,dict(P,yon=-1),t)
    leo(k,W/2-120,1560,leo_s,t,Ta,zip=80*zz,ez=1-.12*(1-zz)**3,don=9*sw,sol=(-235,-110-60*sw),sag=(235,-110+60*sw),aysol=(-26*zz,20*zz),aysag=(26*zz,20*zz),I=dict(mutlu=zz>.5))
    kopek(k,W/2+260,1600,.95,t,Ta,poz='otur',egik=10*q(b),kulak=zz,zip=30*zz,I=dict(mutlu=1,dil=1.3)); kon(k,t)
def s_sarki1(k,t,L,Ta):   # Leo soyler: Hello farm
    kamA(k,1.45,1250,1560,1560); fon(k,'ciftlik',f_ciftlik); b=t*4.3
    leo(k,1250,1560,1.15,t,Ta,yaw=.1,zip=abs(q(b))*40,sol=(-260,-260),sag=(260,-260),dirsek=(1,-1),don=5*q(b))
    kopek(k,1600,1600,1.,t,Ta,poz='otur',kulak=abs(q(b)),zip=abs(q(b+1))*30,I=dict(mutlu=1,dil=1.2)); notalar(k,t,1250,700); kus(k,t,900,500)
def s_sarki2(k,t,L,Ta): dizi_dans(k,t,Ta,1.0,W/2,1000)
def s_sarki3(k,t,L,Ta):   # Who lives here: Leo eli gozunde bakar, kamera kayar
    kamA(k,1.2,1000+900*S(0,L,t),1530,1440); fon(k,'ciftlik',f_ciftlik)
    inek(k,640,1262,.78,dict(egik=8*q(t*4),I=dict(mutlu=1,agiz=ag(Ta,'C',.4))),t); cit(k,300,1000,1252); tavuk(k,1180,1046,.72,dict(kanat=abs(q(t*8)),I=dict(agiz=ag(Ta,'C',.5))),t)
    X=900+900*S(0,L,t); a1,a2=adim(t,2.4,40); leo(k,X,1530,1.05,t,Ta,yaw=.6,sag=(110,-310),sol=(-160,130),dirsek=(-1,1),aysol=a1,aysag=a2,zip=abs(q(t*7.2))*20,bak=(1,-.2))
    kopek(k,X-320,1570,.95,t,Ta,yuru=1,zip=abs(q(t*10))*20,I=dict(bakis=(.9,-.2)))
def s_sarki4(k,t,L,Ta): dizi_dans(k,t,Ta,1.22,1500,1080,'parti2',renk=('#ff9fc4','#ff7fb0'))
# ---- INEK ----
def s_inek1(k,t,L,Ta):   # inek yakin plan: Moo hello
    kamA(k,1.75,1200,1560,1700); fon(k,'mera',f_mera); inek(k,1000,1560,1.05,dict(egik=-4+6*q(t*2),I=dict(agiz=ag(Ta,'iN'),gul=.9,bakis=(.5,0))),t); t<.9 and efekt(k,'MOO!',1550,720,130,'#ffffff',t,-6); kelebek(k,t,1700,800)
def s_inek_leo(k,t,L,Ta):
    kamA(k,1.6,1500,1560,1600); fon(k,'mera',f_mera); inek(k,700,1560,.95,dict(egik=4,I=dict(bakis=(.8,0))),t)
    leo(k,1650,1560,1.2,t,Ta,yaw=-.4,sol=(-250,-170+30*q(t*8)),sag=(150,140),dirsek=(1,1),zip=abs(q(t*5))*14,bak=(-.9,-.2)); kopek(k,2000,1600,1.,t,Ta,poz='otur',I=dict(bakis=(-.8,-.2)))
def s_inek2(k,t,L,Ta):   # ot yer, sonra sut kovasi
    kamA(k,1.5-.1*t/L,1300,1560,1580); fon(k,'mera',f_mera); y_=abs(q(t*3))
    inek(k,950,1560,1.0,dict(egik=10+10*y_ if t<1.6 else 0,I=dict(agiz=ag(Ta,'iN'),gul=.9,mutlu=t>1.6 and ag(Ta,'iN')<.05)),t)
    [k.cizgi([(1260+i*30,1600),(1270+i*30+10*q(t*3+i),1540)],10,.3,.2,c='#4f9a34') for i in range(6)]
    if t>1.6: u=yay(t,1.6,2.2,6); kova(k,1750,1620,1.2*min(1,u)); k.c.save(); k.c.translate(1750,1450); k.c.scale(1.2*min(1,u),1.2*min(1,u)); k.dol([(-60,-40),(60,-40),(56,-10),(-56,-10)],'#ffffff'); k.c.restore(); kart(k,'MILK!',1800,820,150,t-1.8)
    leo(k,2150,1580,1.0,t,Ta,yaw=-.5,sol=(-150,140),sag=(150,140),bak=(-.9,0))
def s_inek_sarki(k,t,L,Ta,cx=1150):
    kamA(k,1.55,cx,1560,1650); fon(k,'mera',f_mera); b=t*(124/60)*math.pi; zz=abs(q(b))
    inek(k,950,1560,1.0,dict(zip=40*zz,egik=10*q(b),I=dict(agiz=ag(Ta,'iN'),gul=1,mutlu=ag(Ta,'iN')<.05)),t); notalar(k,t,1500,780); kelebek(k,t,1800,700,'#7fe0ff')
def s_inek_koro(k,t,L,Ta):
    kamA(k,1.15,1300,1570,1450); fon(k,'mera',f_mera); b=t*(124/60)*math.pi; zz=abs(q(b))
    inek(k,800,1560,.85,dict(zip=30*zz,egik=10*q(b),I=dict(agiz=ag(Ta,'C',.5),mutlu=1)),t); kova(k,1300,1620,1.0)
    leo(k,1650,1570,1.05,t,Ta,zip=70*zz,sol=(-235,-130-60*q(b)),sag=(235,-130+60*q(b)),dirsek=(1,-1),don=8*q(b),I=dict(mutlu=zz>.5))
    kopek(k,2050,1600,.95,t,Ta,zip=40*zz,kulak=zz,I=dict(mutlu=1,dil=1.3)); [kalp(k,500+i*480+20*q(t*3+i),700-((t*160+i*120)%400),.9,('#ff5c8a','#ff8ab8')[i%2],10*q(t*2+i)) for i in range(4)]
def s_inek_gag(k,t,L,Ta):   # Biscuit inegin arkasini koklar, kuyruk burnuna deger, hapsirir
    kamA(k,1.5,1300,1580,1560); fon(k,'mera',f_mera); inek(k,1500,1560,1.0,dict(yon=1,I=dict(bakis=(-.6,.2),mutlu=t>2)),t)
    v=t-1.1; kopek(k,1060-80*S(1.1,1.5,t),1600,1.05,t,Ta,yon=1,egik=-14+18*S(1.1,1.4,t),ez=1-.18*math.exp(-max(0,v)*6)*(v>0),I=dict(saskin=v>0,goz=.2 if 0<v<.4 else 1,dil=0 if v>0 else 1,bakis=(.8,0)))
    v>0 and v<1.2 and efekt(k,'ACHOO!',900,760,110,'#ffffff',v,8)
    leo(k,500,1560,1.0,t,Ta,yaw=.5,sol=(-150,140),sag=(240,-60),bak=(.8,0),I=dict(agiz=ag(Ta,'L'),gul=.4,kas=.9))
# ---- TAVUK ----
def s_tavuk1(k,t,L,Ta):
    kamA(k,1.7,1350,1580,1500); fon(k,'kumes',f_kumes); u=yay(t,1.0,2.2,6)
    tavuk(k,1250,1580,1.4,dict(zip=24*abs(q(t*6))*(t<1),kanat=abs(q(t*9))*(t<1),I=dict(agiz=ag(Ta,'tV'),gul=.8,saskin=t>1.,bakis=(.3,.4) if t>1 else (.5,0))),t)
    t>1. and yumurta(k,1050,1560,1.2*min(1,u)); t>1 and kart(k,'EGG!',1700,1000,140,t-1.1); t<.9 and efekt(k,'BUK-BUK!',1650,720,110,'#ffe03a',t,-6)
def s_tavuk_leo(k,t,L,Ta):
    kamA(k,1.6,1400,1580,1520); fon(k,'kumes',f_kumes); tavuk(k,900,1580,1.2,dict(I=dict(bakis=(.7,0),mutlu=1)),t); yumurta(k,700,1560,1.0)
    leo(k,1700,1570,1.15,t,Ta,yaw=-.4,sol=(-220,-220),sag=(220,-220),dirsek=(1,-1),zip=40*S(0,.3,t)*(1-S(.5,.9,t)),bak=(-.9,0),I=dict(saskin=1))
def s_civciv(k,t,L,Ta):
    kamA(k,1.6,1300,1640,1520); fon(k,'kumes',f_kumes); tavuk(k,1150,1580,1.25,dict(kanat=.5*S(0,.4,t),I=dict(agiz=ag(Ta,'tV'),mutlu=ag(Ta,'tV')<.05)),t)
    for i in range(3): u=S(.3+i*.25,.7+i*.25,t); x=1150+(i-1)*260+80; civciv(k,x,1640-120*abs(q(t*6+i))*u,1.3*u+.01,t,8*q(t*7+i)); u>.3 and k.yaz('PEEP!',x,1260-40*i,60,'#ffe03a',12,ac=-6) if t<2.0 else None
def s_tavuk_sarki(k,t,L,Ta,ek=0):
    kamA(k,1.3,1300,1640,1480); fon(k,'kumes',f_kumes); b=t*(124/60)*math.pi; n=3+3*ek; tavuk(k,700,1580,1.1,dict(zip=30*abs(q(b)),kanat=abs(q(b)),I=dict(agiz=ag(Ta,'tV'),gul=1)),t)
    for i in range(n):
        x=1050+i*230 if i<3 else 1050+(i-3)*230+115; y=1640 if i<3 else 1840; s_=1. if i<3 else .9; z=yay(t,.3*i+(0 if i<3 else .2)-(.0 if not ek or i>=3 else 1.),2.4,6) if not(ek and i<3) else 1
        civciv(k,x,y-60*abs(q(b+i)),s_*min(1.05,max(.01,z)),t,8*q(b+i)); z>.3 and daire(k,x+20,y-300,44,('#ff5c8a','#3f9fff','#7ed957','#ff8a3c','#b57bff','#ffc928')[i],10); z>.3 and k.yaz(str(i+1),x+20,y-292,62,'#ffffff',12)
def s_tavuk_koro(k,t,L,Ta,ek=0):   # civcivler tavugun pesinde yuruyus; Leo da katilir
    kamA(k,1.1,1300+300*S(0,L,t),1620,1450); fon(k,'kumes',f_kumes); X=600+700*S(0,L,t); b=t*(124/60)*math.pi
    tavuk(k,X+500,1600,1.0,dict(yon=1,zip=20*abs(q(b)),kanat=abs(q(b)),I=dict(agiz=ag(Ta,'C',.5),mutlu=1)),t)
    for i in range(3+3*ek): civciv(k,X+300-i*130,1640-40*abs(q(b+i)),.9,t,8*q(b+i))
    a1,a2=adim(t,2.1,46); leo(k,X+300-(3+3*ek)*130-150,1600,1.,t,Ta,yaw=.6,aysol=a1,aysag=a2,zip=30*abs(q(b)),sol=(-110,-60),sag=(110,-60),dirsek=(1,-1),I=dict(mutlu=1))
    notalar(k,t,X+500,800)
def s_tavuk_gag(k,t,L,Ta):   # Biscuit kumese kafasini sokar, tavuk firlar, tuyler
    kamA(k,1.55,W*.60,1640,1500); fon(k,'kumes',f_kumes); X=W*.60; v=t-.8
    if v<0: kopek(k,X-200,1640,1.0,t,Ta,egik=-20*S(0,.6,t),yon=1,I=dict(bakis=(.6,-.4)))
    else:
        kopek(k,X-300-80*S(0,.3,v),1640,1.0,t,Ta,ez=1-.15*math.exp(-v*5),I=dict(saskin=1,dil=0)); tavuk(k,X+80*v,1250-500*S(0,.6,v)+260*S(.6,1.6,v),.9,dict(kanat=abs(q(t*16)),I=dict(saskin=1,agiz=.6)),t)
        [k.dol([(X-100+i*60+v*90*math.cos(i),1300-v*80+v*60*math.sin(i*2)),(X-80+i*60+v*90*math.cos(i),1290-v*80+v*60*math.sin(i*2)),(X-90+i*60+v*90*math.cos(i),1340-v*80+v*60*math.sin(i*2))],'#ffffff') for i in range(6)] if v<1.4 else None
        v<1.3 and efekt(k,'BUK-BUK!!',1700,700,110,'#ffe03a',v,6)
    leo(k,X+620,1640,1.0,t,Ta,yaw=-.6,sol=(-150,-220),sag=(150,-220),dirsek=(1,-1),bak=(-.9,0),I=dict(saskin=v>0 and v<1,gul=.6))
# ---- ORDEK ----
def s_ordek1(k,t,L,Ta):
    kamA(k,1.65,1250,1660,1600); fon(k,'gol',f_gol); ordek(k,1250,1660+8*q(t*2),1.5,dict(yuz=1,egik=6*q(t*2),kanat=.4*abs(q(t*6))*(t<1),I=dict(agiz=ag(Ta,'oR'),gul=.8,bakis=(.4,0))),t); t<.9 and efekt(k,'QUACK!',1700,800,120,'#ffe03a',t,-6); kelebek(k,t,800,900,'#ffe03a')
def s_ordek_leo(k,t,L,Ta):
    kamA(k,1.45,1750,1600,1520); fon(k,'gol',f_gol); ordek(k,1350,1660,1.1,dict(yuz=1,I=dict(bakis=(.7,-.2))),t)
    leo(k,2150,1600,1.1,t,Ta,yaw=-.5,sol=(-230,-120),sag=(150,140),dirsek=(1,1),bak=(-.9,.2)); kopek(k,2450,1620,.95,t,Ta,poz='otur',I=dict(bakis=(-.9,.2)))
def s_ordek2(k,t,L,Ta):   # ayaklarini gosterir (su ustu kuyruk + perdeli ayak), sonra dalar
    kamA(k,1.5,1850,1640,1560); fon(k,'gol',f_gol); v=t-1.4
    if v<0: ordek(k,2150,1640,1.3,dict(yuru=1,I=dict(agiz=ag(Ta,'oR'),gul=.9)),t); k.c.save(); k.c.translate(2480,1560); k.c.scale(1.6,1.6); F=[(-60,0),(60,0),(40,-40),(10,-20),(0,-50),(-10,-20),(-40,-40)]; k.dol(F,'#ff9f1c'); k.cizgi(F,8,kapali=True); k.c.restore(); kart(k,'PADDLES!',2150,1000,120,t-.3)
    else:
        ordek(k,2150-650*S(0,.5,v),1680-160*math.sin(math.pi*min(1,v*2)),1.3,dict(yuz=1,egik=-30*S(0,.3,v)*(1-S(.6,1,v)),I=dict(mutlu=1)),t)
        for i in range(8): a=i*.8; r=200*min(1,v*1.5); k.c.drawCircle(1500+r*math.cos(a),1600-r*.6*abs(math.sin(a))-120*S(0,.4,v)*(1-S(.4,.9,v)),max(1,18*(1-v*.6)),k.boya('#bff0ff'))
        v>.4 and v<1.4 and efekt(k,'SPLASH!',1500,980,130,'#7fe0ff',v,-6)
def s_ordek_sarki(k,t,L,Ta):
    kamA(k,1.35,1300+200*q(t*.6),1680,1560); fon(k,'gol',f_gol); b=t*(124/60)*math.pi; X=1100+300*q(t*.8)
    ordek(k,X,1680+10*q(b),1.25,dict(yuz=1,yon=1 if math.cos(t*.8)>0 else -1,egik=8*q(b),I=dict(agiz=ag(Ta,'oR'),gul=1)),t); [ordek(k,X-300-i*170,1720+8*q(b+i),.55,dict(yuz=1),t) for i in range(2)]; notalar(k,t,X,860)
def s_ordek_koro(k,t,L,Ta):
    kamA(k,1.15,1650,1600,1460); fon(k,'gol',f_gol); b=t*(124/60)*math.pi; zz=abs(q(b))
    ordek(k,1200,1680,1.0,dict(yuz=1,kanat=zz,I=dict(agiz=ag(Ta,'C',.5),mutlu=1)),t)
    leo(k,2150,1600,1.05,t,Ta,zip=60*zz,sol=(-235,-130-60*q(b)),sag=(235,-130+60*q(b)),dirsek=(1,-1),I=dict(mutlu=zz>.5)); kopek(k,2450,1620,.95,t,Ta,zip=60*abs(q(b+1)),kulak=zz,I=dict(mutlu=1))
    [k.c.drawCircle(1500+60*i+30*q(t*5+i),1500-((t*300+i*80)%300),14,k.boya('#bff0ff')) for i in range(6)]
def s_ordek_gag(k,t,L,Ta):   # Biscuit suya bakar, yansimasi; top yok
    kamA(k,1.5,1800,1500,1420); fon(k,'gol',f_gol); kopek(k,1650,1490,1.1,t,Ta,egik=-18,yon=1,I=dict(bakis=(.2,.9),dil=0))
    k.c.save(); k.c.translate(1650,1560); k.c.scale(1,-.55); k.c.saveLayerAlpha(None,90); biscuit(k,0,0,1.1,dict(egik=-18),t); k.c.restore(); k.c.restore(); [k.cizgi([(1450+i*90,1600+i*30),(1550+i*90,1600+i*30)],8,.4,.4,c='#bff0ff') for i in range(4)]
    soru(k,1650,980,t-.4,120); leo(k,2250,1620,1.0,t,Ta,yaw=-.5,sol=(-250,-120+60*q(t*6)),sag=(150,140),dirsek=(1,1),bak=(-.8,0))
# ---- KOYUN ----
def s_koyun1(k,t,L,Ta):
    kamA(k,1.7,1300,1600,1620); fon(k,'otlak',f_otlak); koyun(k,1150,1600,1.35,dict(egik=6*q(t*2),I=dict(agiz=ag(Ta,'kY'),gul=.9)),t); t<.9 and efekt(k,'BAA!',1750,760,130,'#ffffff',t,-6)
def s_koyun_leo(k,t,L,Ta):   # Leo yune sarilir
    kamA(k,1.8,1300,1640,1660); fon(k,'otlak',f_otlak); koyun(k,1150,1600,1.3,dict(I=dict(mutlu=1)),t)
    leo(k,1280,1640,1.15,t,Ta,yaw=-.2,sol=(-220,40),sag=(120,30),dirsek=(1,1),ez=1-.03*q(t*6),I=dict(mutlu=ag(Ta,'L')<.05,gul=1)); [bulut(k,1650+60*i,750-30*i+10*q(t*2+i),.35) for i in range(2)]
def s_koyun2(k,t,L,Ta):   # yun -> kazak balonu
    kamA(k,1.5,1350,1610,1560); fon(k,'otlak',f_otlak); koyun(k,1000,1600,1.2,dict(I=dict(agiz=ag(Ta,'kY'),gul=.9,bakis=(.6,-.4))),t)
    u=yay(t,.4,2.4,6); u>.05 and balon_ic(k,1750,980,520*min(1,u),360*min(1,u),lambda:sweater(k,1750,990,1.1*min(1,u)))
    leo(k,2150,1620,.95,t,Ta,yaw=-.4,sol=(-150,140),sag=(150,140),bak=(-.6,-.5),I=dict(saskin=t>1))
def s_koyun_sarki(k,t,L,Ta):
    kamA(k,1.4,1300,1600,1580); fon(k,'otlak',f_otlak); b=t*(124/60)*math.pi; koyun(k,1100,1600-50*abs(q(b)),1.2,dict(egik=8*q(b),ez=1-.08*abs(q(b+1.5)),I=dict(agiz=ag(Ta,'kY'),gul=1)),t); notalar(k,t,1700,760); kelebek(k,t,1900,900,'#b57bff')
def s_koyun_koro(k,t,L,Ta):
    kamA(k,1.1,1330,1600,1450); fon(k,'otlak',f_otlak); b=t*(124/60)*math.pi; zz=abs(q(b))
    koyun(k,800,1600-60*zz,.95,dict(egik=8*q(b),I=dict(agiz=ag(Ta,'C',.5),mutlu=1)),t); koyun(k,2250,1600-60*abs(q(b+1)),.75,dict(yon=-1,I=dict(mutlu=1)),t)
    leo(k,1450,1600,1.0,t,Ta,zip=70*zz,sol=(-235,-130-60*q(b)),sag=(235,-130+60*q(b)),dirsek=(1,-1),I=dict(mutlu=zz>.5)); kopek(k,1800,1620,.9,t,Ta,zip=60*abs(q(b+1)),kulak=zz,I=dict(mutlu=1))
    [yildiz(k,400+i*600,500+40*q(t*3+i),50,('#ffe03a','#ff8ab8','#7fe0ff','#7ed957')[i],t+i) for i in range(4)]
# ---- DOMUZ ----
def s_domuz1(k,t,L,Ta):
    kamA(k,1.65,1250,1690,1640); fon(k,'agil',f_agil); domuz(k,1150,1690,1.25,dict(camur=.9,egik=6*q(t*2),zip=20*abs(q(t*4)),I=dict(agiz=ag(Ta,'dO'),gul=1)),t); t<.9 and efekt(k,'OINK!',1700,820,130,'#ff8ab8',t,-6)
    [k.c.drawCircle(1150+300*math.cos(i*1.3+t),1680-200*abs(math.sin(i*2+t*3)),12,k.boya('#8a5a32')) for i in range(5)]
def s_domuz_leo(k,t,L,Ta):
    kamA(k,1.55,1500,1660,1560); fon(k,'agil',f_agil); domuz(k,1000,1690,1.0,dict(camur=.9,I=dict(bakis=(.7,0))),t)
    leo(k,1850,1640,1.1,t,Ta,yaw=-.4,sol=(-200,-100),sag=(200,-100),dirsek=(1,-1),bak=(-.9,0),I=dict(kas=.9,gul=.3)); soru(k,2150,1000,t-.2,110)
def s_domuz2(k,t,L,Ta):   # ter yok -> gunes sicak, camur serin: bilgi karti
    kamA(k,1.4,1300,1690,1580); fon(k,'agil',f_agil); u=S(1.2,1.9,t); domuz(k,1000,1690,1.1,dict(camur=.9,don=0,egik=-20*u,I=dict(agiz=ag(Ta,'dO'),gul=.9,mutlu=u>.5 and ag(Ta,'dO')<.05)),t)
    X,Y=1850,780; daire(k,X,Y,90*min(1,yay(t,0,2,6)),'#ffe03a',12); [k.cizgi([(X+120*math.cos(a),Y+120*math.sin(a)),(X+160*math.cos(a),Y+160*math.sin(a))],12,.6,.6,c='#ff8a3c') for a in np.arange(0,6.2,.785)] if t>.2 else None
    kart(k,"PIGS CAN'T SWEAT!",1600,1060,92,t-.5,'#ffffff',-2); t>1.6 and kart(k,'MUD = COOL!',1600,1180,92,t-1.7,'#7fe0ff',2)
def s_domuz_sarki(k,t,L,Ta):   # camurda yuvarlanir
    kamA(k,1.35,1250,1690,1600); fon(k,'agil',f_agil); b=t*(124/60)*math.pi; domuz(k,1150+80*q(b*.5),1690,1.1,dict(camur=1,egik=18*q(b),zip=30*abs(q(b)),I=dict(agiz=ag(Ta,'dO'),gul=1)),t)
    [k.c.drawCircle(1150+(i-3)*120+30*q(t*4+i),1660-220*abs(q(b+i*.7)),16,k.boya('#7a4a26')) for i in range(7)]; notalar(k,t,1700,820)
def s_domuz_koro(k,t,L,Ta):
    kamA(k,1.1,1300,1650,1460); fon(k,'agil',f_agil); b=t*(124/60)*math.pi; zz=abs(q(b))
    domuz(k,1100,1690,.85,dict(camur=1,zip=40*zz,egik=10*q(b),I=dict(agiz=ag(Ta,'C',.5),mutlu=1)),t)
    leo(k,2000,1600,1.0,t,Ta,zip=60*zz,sol=(-235,-130-60*q(b)),sag=(235,-130+60*q(b)),dirsek=(1,-1),I=dict(mutlu=zz>.5)); kopek(k,600,1620,.9,t,Ta,camur=False,zip=50*abs(q(b+1)),kulak=zz,I=dict(mutlu=1))
    [k.c.drawCircle(1100+(i-4)*110,1650-260*abs(q(b+i)),14,k.boya('#7a4a26')) for i in range(9)]
def s_domuz_atla(k,t,L,Ta):   # Come on Biscuit -> Biscuit atlar, SPLASH, camurlu
    kamA(k,1.3,1300,1660,1520); fon(k,'agil',f_agil); domuz(k,1550,1690,.95,dict(camur=1,yon=-1,I=dict(agiz=ag(Ta,'dO'),gul=1,mutlu=ag(Ta,'dO')<.05)),t)
    j=T(bul('Oh no, Biscuit'))-.6-(Ta-t); v=t-j; p=S(j-.6,j,t)
    if v<0: kopek(k,500+700*p,1640-380*math.sin(math.pi*p)*(p>0),1.0,t,Ta,camur=False,zip=0,kulak=p,I=dict(mutlu=p>0,saskin=p<=0,dil=1.2))
    else:
        kopek(k,1200,1660,1.0,t,Ta,camur=True,poz='otur',ez=1-.2*math.exp(-v*5),I=dict(saskin=v<1.2,mutlu=v>1.2,dil=1.4))
        [k.c.drawCircle(1200+260*math.cos(i*.9)*min(1,v*2),1600-320*abs(math.sin(i*.9))*min(1,v*2)+300*max(0,v-.5)**2,max(1,22*(1-v*.5)),k.boya('#7a4a26')) for i in range(9)]; v<1 and efekt(k,'SPLAT!',1250,820,140,'#ff8a3c',v,-6)
    leo(k,600 if v<0 else 520,1600,1.0,t,Ta,yaw=.5,sol=(-200,-200),sag=(200,-200),dirsek=(1,-1),bak=(.9,0),I=dict(saskin=v>0,gul=1,mutlu=v>1.2))
# ---- AT ----
def s_at1(k,t,L,Ta):
    kamA(k,1.5,1300,1650,1900); fon(k,'patika',f_patika); u=S(.0,.5,t)*(1-S(.9,1.4,t)); at(k,1100,1650,1.05,dict(egik=-12*u,zip=60*u,I=dict(agiz=ag(Ta,'aT'),gul=.9,bakis=(.5,0))),t); t<1 and efekt(k,'NEIGH!',1800,620,130,'#ffffff',t,-6)
    t>1.5 and [k.cizgi([(1900+i*20,1500-i*40),(2200+i*20,1500-i*40)],12,.5,.5,c='#ffffff') for i in range(3)] or None
def s_at_leo(k,t,L,Ta):
    kamA(k,1.4,1450,1650,1660); fon(k,'patika',f_patika); at(k,1000,1650,.95,dict(I=dict(bakis=(.7,0))),t)
    leo(k,1900,1640,1.1,t,Ta,yaw=-.4,sol=(-230,-200),sag=(230,-200),dirsek=(1,-1),zip=30*abs(q(t*6)),bak=(-.8,-.4),I=dict(gul=1)); kopek(k,2250,1660,.9,t,Ta,poz='otur',I=dict(bakis=(-.8,-.3)))
def leo_atta(k,x,y,s,t,Ta,yon=1,P=None,hp=None):
    "at + eyerde oturan Leo: once Leo, ustune at govdesi, sonra yakin bacak"
    hp=hp or {}; z=hp.get('zip',0); sx=-10*s*yon; sy=y-z-570*s; sL=.9*s/.95; X=x+sx
    P=dict(P or {}); I=dict(gul=1,agiz=ag(Ta,'L'),kas=.6); I.update(P.pop('I',{})); minik(k,'leo',X,sy+150*sL,sL,dict(P,yaw=.5*yon,I=I),t)
    at(k,x,y,s,dict(hp,yon=yon),t)
    D=LM.KISI['leo']; boru(k,[(X+10*yon*s,sy+20*s),(X+40*yon*s,sy+110*s),(X+30*yon*s,sy+190*s)],(62*sL,52*sL),*D['alt']); F=[(X+(30-40)*yon*s,sy+180*s),(X+(30+60)*yon*s,sy+186*s),(X+(30+50)*yon*s,sy+220*s),(X+(30-40)*yon*s,sy+222*s)]; k.dol(F,D['pabuc']); k.cizgi(F,12,kapali=True)
def s_at2(k,t,L,Ta):   # Leo ata biner; sonra at ayakta uyur (Zzz)
    kamA(k,1.25,1350,1650,1700); fon(k,'patika',f_patika); v=t-1.0
    if v<0: at(k,1100,1650,.95,dict(I=dict(agiz=ag(Ta,'aT'),gul=.9)),t); p=S(0,.9,t); leo(k,1900-800*p,1640-560*math.sin(math.pi*min(1,p)*.6),1.,t,Ta,zip=0,sol=(-200,-250),sag=(200,-250),dirsek=(1,-1),I=dict(gul=1))
    else:
        uy=Ta>T(bul('Hop on'))+1.4; leo_atta(k,1100,1650,.95,t,Ta,hp=dict(I=dict(agiz=ag(Ta,'aT'),gul=.9,goz=.1 if uy and ag(Ta,'aT')<.05 else 1)),P=dict(sol=(-200,-120),sag=(200,-120),dirsek=(1,-1),I=dict(mutlu=1)))
        uy and [k.yaz('Z',1500+70*i,800-60*i-20*q(t*2+i),70+20*i,'#ffffff',14,ac=-10) for i in range(3)]; uy and kart(k,'SLEEPS STANDING UP!',1900,1200,74,t-1.6,'#ffe03a',-2)
def s_at_sarki(k,t,L,Ta,ilk=1):   # takip cekimi: at patikada tirisa kalkar
    X=700+1400*S(0,L,t) if ilk else 2000-1300*S(0,L,t); yon=1 if ilk else -1
    kamA(k,1.05,X+300*yon,1680,1450); fon(k,'patika',f_patika); b=t*(124/60)*math.pi; z=30*abs(q(b*2))
    leo_atta(k,X,1680,.8,t,Ta,yon=yon,hp=dict(yuru=1,hiz=2.1,zip=z,I=dict(agiz=ag(Ta,'aT'),gul=1)),P=dict(sol=(-230,-200),sag=(230,-200),dirsek=(1,-1),I=dict(mutlu=1)))
    kopek(k,X-560*yon,1720,.8,t,Ta,yuru=1,yon=yon,zip=abs(q(t*12))*30,I=dict(mutlu=1,dil=1.3)); notalar(k,t,X,700)
    [k.c.drawCircle(X-(250+i*90)*yon,1700-30*i+10*q(t*8+i),16+8*i,k.boya('#f2d9aa',.7)) for i in range(4)]
def s_at_koro(k,t,L,Ta):
    kamA(k,1.0,W/2,1700,1460); fon(k,'patika',f_patika); b=t*(124/60)*math.pi; X=1300+200*q(t*.9)
    leo_atta(k,X,1700,.78,t,Ta,yon=1 if math.cos(t*.9)>0 else -1,hp=dict(yuru=1,hiz=2.1,zip=30*abs(q(b*2)),I=dict(agiz=ag(Ta,'C',.5),mutlu=1)),P=dict(sol=(-230,-200-40*q(b)),sag=(230,-200+40*q(b)),dirsek=(1,-1),I=dict(mutlu=1)))
    kopek(k,X-500,1730,.8,t,Ta,zip=50*abs(q(b)),I=dict(mutlu=1)); kon(k,t,n=16)
# ---- FINAL ----
def s_final1(k,t,L,Ta):   # Thank you farm friends: avlu, diger aci (ahir tarafi)
    kamA(k,1.2,1900,1560,1460); fon(k,'ciftlik',f_ciftlik); leo(k,1500,1560,1.1,t,Ta,yaw=.2,sol=(-260,-280),sag=(260,-280),dirsek=(1,-1),zip=50*S(0,.4,t)*(1-S(.5,.9,t)),I=dict(gul=1))
    kopek(k,1850,1600,1.0,t,Ta,zip=40*abs(q(t*6)),I=dict(mutlu=1)); domuz(k,2300,1560,.6,dict(yon=-1,camur=.8,I=dict(mutlu=1)),t); koyun(k,1050,1540,.6,dict(I=dict(mutlu=1)),t); kus(k,t,1600,500); kus(k,t,1800,560,1)
def s_dans_yakin(k,t,L,Ta):
    kamA(k,1.5,1330,1600,1600); fon(k,'parti_y',lambda q_:burst(q_,'#7fe0ff','#4fc0f0')); b=t*(124/60)*math.pi; zz=abs(q(b)); sw=q(b)
    leo(k,1200,1600,1.2,t,Ta,zip=80*zz,don=9*sw,sol=(-235,-110-60*sw),sag=(235,-110+60*sw),dirsek=(1,-1),I=dict(mutlu=zz>.5)); kopek(k,1600,1620,1.05,t,Ta,poz='otur',egik=12*sw,kulak=zz,zip=40*abs(q(b+1)),I=dict(mutlu=1,dil=1.3)); kon(k,t); notalar(k,t,1700,900)
def s_dans_tren(k,t,L,Ta):
    "hepsi arka arkaya halay gibi yuruyerek gecer"
    kamA(k,1.0,W/2,1600,1440); fon(k,'parti_t',lambda q_:burst(q_,'#c6ec8c','#9edd68')); b=t*(124/60)*math.pi; X=-300+1300*t/max(L,1)*1.6
    k.c.save(); k.c.translate(W/2,1640); k.c.scale(1,.22); [k.c.drawCircle(0,0,r_,k.boya(c1)) for r_,c1 in((1500,k.mur),(1480,'#ffe08a'),(1200,'#fff3b8'))]; k.c.restore()
    a1,a2=adim(t,2.07,46); leo(k,X+1100,1600,.95,t,Ta,yaw=.6,aysol=a1,aysag=a2,zip=30*abs(q(b)),sol=(-120,-80),sag=(140,-240),dirsek=(1,-1),I=dict(mutlu=1))
    kopek(k,X+800,1620,.8,t,Ta,yuru=1,zip=30*abs(q(b+1)),I=dict(mutlu=1)); domuz(k,X+400,1620,.5,dict(yuru=1,zip=20*abs(q(b+2)),camur=.8,I=dict(mutlu=1)),t); koyun(k,X+20,1620,.5,dict(yuru=1,zip=20*abs(q(b+3)),I=dict(mutlu=1)),t)
    tavuk(k,X-260,1620,.6,dict(kanat=abs(q(b)),zip=30*abs(q(b+4)),I=dict(mutlu=1)),t); ordek(k,X-520,1620,.65,dict(yuru=1,kanat=abs(q(b+1)),I=dict(mutlu=1)),t); inek(k,X-1000,1620,.55,dict(yuru=1,zip=20*abs(q(b+5)),I=dict(mutlu=1)),t); kon(k,t,n=18)
def s_dans(k,t,L,Ta,v=0):
    if v==2: return s_dans_yakin(k,t,L,Ta)
    if v==4: return s_dans_tren(k,t,L,Ta)
    R_=(('#ffd84a','#ffb03a'),('#7fe0ff','#4fc0f0'),('#ff9fc4','#ff7fb0'),('#c6ec8c','#9edd68'),('#ffe08a','#ffc94a'))[v%5]; Z=(1.0,1.2,1.08,1.25,.95)[v%5]; C=((W/2,1000),(1100,1080),(1600,1050),(1500,1100),(W/2,980))[v%5]
    dizi_dans(k,t,Ta,Z,C[0],C[1],'parti%d'%(v%5),renk=R_)
def s_cevap1(k,t,L,Ta):   # But wait where is the ball: Leo ve Biscuit etrafa bakar, saman balyasi kipirdar
    kamA(k,1.45,1550,1580,1520); fon(k,'ciftlik',f_ciftlik); b=q(t*2.5)
    leo(k,1150,1560,1.1,t,Ta,yaw=.6*b,sol=(-200,-180),sag=(200,-180),dirsek=(1,-1),bak=(b,0),I=dict(kas=.9,gul=.3)); kopek(k,1400,1600,1.0,t,Ta,poz='otur',egik=12*b,I=dict(bakis=(b,0),saskin=1))
    w=8*q(t*30)*S(.6,1,t); k.c.save(); k.c.translate(1507,1300); k.c.rotate(w); k.c.translate(-1507,-1300); balya(k,1507,1300,1.0); k.c.restore()
def s_cevap2(k,t,L,Ta):   # kuzu baliyanin arkasindan topla firlar
    kamA(k,1.55,1550,1600,1540); fon(k,'ciftlik',f_ciftlik); u=yay(t,0,2,5)
    kuzu(k,1500,1330-200*min(1,u)+160,1.0,dict(I=dict(agiz=ag(Ta,'kZ'),gul=1,mutlu=ag(Ta,'kZ')<.05)),t); balya(k,1507,1300,1.0)
    tx,ty=1500+400,1330-200*min(1,u)-40*abs(q(t*4)); top(k,tx,ty,70,t*90)
    efekt(k,'BAA!',1950,780,120,'#ff8ab8',t,-6); kopek(k,1100,1600,1.0,t,Ta,poz='otur',kulak=.8,I=dict(saskin=t<1.2,mutlu=t>1.2,dil=1.2))
def s_cevap3(k,t,L,Ta):   # Biscuit ve kuzu topla oynar
    kamA(k,1.3,1400,1620,1480); fon(k,'ciftlik',f_ciftlik); p=(t*.9)%1; tx=1150+500*p if int(t*.9)%2==0 else 1650-500*p; ty=1500-300*math.sin(math.pi*p)
    kopek(k,1000,1600,1.0,t,Ta,zip=40*abs(q(t*6)),kulak=abs(q(t*6)),I=dict(mutlu=1,dil=1.3)); kuzu(k,1850,1600,.9,dict(yon=-1,zip=40*abs(q(t*6+1)),I=dict(mutlu=1)),t); gk(k,tx,1560,70); top(k,tx,ty,70,t*200)
    leo(k,1450,1640,1.05,t,Ta,sol=(-230,-230),sag=(230,-230),dirsek=(1,-1),zip=30*abs(q(t*5)),I=dict(gul=1)); [kalp(k,1400+200*q(i+t),800-((t*120+i*90)%300),.9) for i in range(3)]
def s_bye(k,t,L,Ta):   # herkes el sallar, genis avlu
    kamA(k,1.0+.02*t/L,W/2,1620,1440); fon(k,'ciftlik',f_ciftlik); sw=q(t*7)
    inek(k,640,1262,.78,dict(egik=8*sw,I=dict(mutlu=1,agiz=ag(Ta,'C',.4))),t); cit(k,300,1000,1252); tavuk(k,1180,1046,.72,dict(kanat=abs(sw),I=dict(mutlu=1)),t)
    at(k,2500,1500,.55,dict(yon=-1,I=dict(mutlu=1)),t); domuz(k,1950,1560,.5,dict(yon=-1,camur=.8,I=dict(mutlu=1,agiz=ag(Ta,'C',.4))),t); koyun(k,2250,1600,.5,dict(yon=-1,I=dict(mutlu=1)),t); kuzu(k,1700,1640,.5,dict(yon=-1,I=dict(mutlu=1)),t)
    ordek(k,350,1600,.6,dict(kanat=abs(sw),I=dict(mutlu=1)),t); [civciv(k,2050+i*70,1700,.7,t,8*q(t*8+i)) for i in range(3)]
    leo(k,1250,1620,1.0,t,Ta,sol=(-150,140),sag=(230,-260+40*sw),dirsek=(-1,1),I=dict(gul=1)); kopek(k,1500,1650,.9,t,Ta,poz='otur',salla=1,I=dict(mutlu=1))
def s_kapanis(k,t,L,Ta):   # Halit kapanis: gun batimina dogru genis, hepsi oturur
    kamA(k,1.0+.05*t/L,1500,1640,1440); fon(k,'ciftlik',f_ciftlik); k.c.saveLayerAlpha(None,int(70*S(0,L,t))); R(k,0,0,W,H,'#ff9a5c'); k.c.restore()
    leo(k,1300,1620,1.0,t,Ta,poz=None,sol=(-150,140),sag=(230,-240+40*q(t*6)),dirsek=(-1,1),I=dict(mutlu=1)); kopek(k,1550,1650,.9,t,Ta,poz='otur',I=dict(mutlu=1)); kuzu(k,1800,1650,.6,dict(yon=-1,I=dict(mutlu=1)),t)
    inek(k,640,1262,.78,dict(I=dict(mutlu=1)),t); cit(k,300,1000,1252); [kalp(k,1300+300*i,700+30*q(t*2+i),.8+.1*i) for i in range(3)]
# ======================= SIRA =======================
I_=bul; Lr=[]
def ek(f,a): Lr.append((f,a))
ek(s_giris,0); ek(s_halit1,T(1)); ek(s_halit2,T(1)+3.4); ek(s_soru,9.3); ek(s_ara,E(1)+.2)
ek(s_sarki1,T(2)-.2); ek(s_sarki2,T(3)-.15); ek(s_sarki3,T(4)-.15); ek(s_sarki4,T(5)-.15)
i=bul('Moo! Hello'); ek(s_inek1,T(i)-.25); ek(s_inek_leo,T(i+1)-.1); ek(s_inek2,T(i+2)-.1); ek(s_inek_sarki,T(i+3)-.4); ek(s_inek_koro,T(i+4)-.1); ek(lambda k,t,L,Ta:s_inek_sarki(k,t,L,Ta,1350),T(i+5)-.2); ek(s_inek_koro,T(i+6)-.1); ek(s_inek_gag,T(i+7)-.2)
i=bul('Buk-buk! I am'); ek(s_tavuk1,T(i)-.3); ek(s_tavuk_leo,T(i+1)-.1); ek(s_civciv,T(i+2)-.1); ek(s_tavuk_sarki,T(i+3)-.4); ek(s_tavuk_koro,T(i+4)-.1); ek(lambda k,t,L,Ta:s_tavuk_sarki(k,t,L,Ta,1),T(i+5)-.2); ek(lambda k,t,L,Ta:s_tavuk_koro(k,t,L,Ta,1),T(i+6)-.1); ek(s_tavuk_gag,T(i+7)-.2)
i=bul('Quack, quack! I am'); ek(s_ordek1,T(i)-.3); ek(s_ordek_leo,T(i+1)-.1); ek(s_ordek2,T(i+2)-.1); ek(s_ordek_sarki,T(i+3)-.4); ek(s_ordek_koro,T(i+4)-.1); ek(s_ordek_gag,T(i+5)-.2)
i=bul('Baa! I am a sheep'); ek(s_koyun1,T(i)-.3); ek(s_koyun_leo,T(i+1)-.1); ek(s_koyun2,T(i+2)-.1); ek(s_koyun_sarki,T(i+3)-.4); ek(s_koyun_koro,T(i+4)-.1)
i=bul('Oink, oink!'); ek(s_domuz1,T(i)-.3); ek(s_domuz_leo,T(i+1)-.1); ek(s_domuz2,T(i+2)-.1); ek(s_domuz_sarki,T(i+3)-.4); ek(s_domuz_koro,T(i+4)-.1); ek(s_domuz_atla,T(i+5)-.2)
i=bul('Neigh!'); ek(s_at1,T(i)-.4); ek(s_at_leo,T(i+1)-.1); ek(s_at2,T(i+2)-.1); ek(s_at_sarki,T(i+3)-.4); ek(s_at_koro,T(i+4)-.1); ek(lambda k,t,L,Ta:s_at_sarki(k,t,L,Ta,0),T(i+5)-.2); ek(s_at_koro,T(i+6)-.1)
i=bul('Thank you, farm'); ek(s_final1,T(i)-.3); [ek((lambda v:lambda k,t,L,Ta:s_dans(k,t,L,Ta,v))(j),T(i+1+j)-.05) for j in range(6)]
i=bul('But wait'); ek(s_cevap1,T(i)-.4); ek(s_cevap2,T(i+1)-.25); ek(s_cevap3,T(i+2)-.1); ek(s_bye,T(i+3)-.2); ek(s_kapanis,T(i+5)-.2)
Lr.sort(key=lambda x:x[1]); Lr=[x for j,x in enumerate(Lr) if j==0 or x[1]-Lr[j-1][1]>.5]
SB=[((lambda f,a:lambda k,t,L:f(k,t,L,a+t))(f,a),a) for f,a in Lr]
if __name__=='__main__': calis(SB)
