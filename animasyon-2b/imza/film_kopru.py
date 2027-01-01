"""Facebook gun 14 TR-1: Kopru zammi ve gecis garantisi (kapisma, Halit kosede YOK). python3 film_kopru.py dene 1 1"""
from motor import *
import insan as I
from kapis import tl40, elde, el_para, el_para_a
def _k(n,b,**a): I.KADRO[n]=dict(I.KADRO[b],**a)
_k('sofor1','kazici',sac='kasket',srenk='#3a2418',isik='#8a5a40',biyik=1,kravat=None,ust='kazak',kazakr=('#c9281e','#8a1a14'),pant='#3a3a44')
_k('sofor2','genc27',sac='kabarik',srenk='#2a1c18',isik='#7a5a45',kazakr=('#3f8f9a','#2a6470'),pant='#2a2a3a')
_k('memur','mudur',sac='yatik',srenk='#4a3a30',isik='#9a8a7a',biyik=1,gozluk=1,renk=('#2f3a5a','#1f2840'))
_k('muteahhit','kazici',sac='kasket',kasket=('#f2c14a','#c99a20','#a87a10'),srenk='#5a3218',isik='#b87a45',sakal=1,ust='yelek',kravat='#3a3a44',pant='#4a4a3c')
_k('gisememur','kadin',sac='topuz',srenk='#3a2218',isik='#8a5a40',kazakr=('#2f6fa8','#1f4f80'))
_k('yatirimci','singer',sac='yatik',srenk='#c9c4ba',isik='#ffffff',sakal=0,biyik=0,gozluk=1)
_k('kizgin','terzi1',sac='bere',srenk='#2a1c18',isik='#6b5548',sakal=1,pant='#2f4a6b')
ayar('kopru',['59','75','27','290','85','23','SOYGUN','30','SEN'],dil='tr',halit=False)
def B(s_,n=0): return [w[1] for w in A.KW if w[0].strip('.,?!:')==s_][n]
LAC=('#13203f','#1c2d55')
# ---------- cizimler ----------
def araba2(k,x,y,s=1.,c=('#c9281e','#8a1a14'),t=0,yon=1,far=False):
    q=k.c; q.save(); q.translate(x,y); q.scale(s*yon,s)
    G=[(-150,-20),(-150,-70),(-110,-80),(-70,-130),(60,-132),(110,-82),(150,-74),(156,-20)]
    k.dol(G,c[0]); k.dol([(-150,-46),(156,-46),(156,-20),(-150,-20)],c[1],ham=True); k.cizgi(G+[(-150,-20)],10,.9,.9,ham=True)
    for Q in([(-58,-84),(-34,-122),(0,-122),(0,-84)],[(12,-84),(12,-122),(52,-122),(92,-84)]): k.dol(Q,'#cfe8f0',ham=True); k.cizgi(Q+[Q[0]],7,.9,.9,ham=True)
    if far: k.dol([(150,-66),(420,-110),(420,-10),(150,-40)],'#fff3a0',.35,ham=True)
    daire(k,148,-62,10,'#fff3a0',4)
    for wx in(-92,96): daire(k,wx,-14,30,'#23232b',4); daire(k,wx,-14,14,'#c8c8d0',3); k.cizgi([(wx,-14),(wx+12*math.cos(t*14),-14+12*math.sin(t*14))],5,.9,.9,ham=True)
    q.restore()
def kopru(k,y=900,x0=170,x1=910,ust=380,gece=True,t=0,arac=True):
    "asma kopru: iki kule, ana kablo, askilar, tabliye"
    kc='#c8ccd8' if not gece else '#8a90a8'
    for xx in(x0,x1):
        kutu(k,xx-30,ust,xx-12,y+40,kc,None,7); kutu(k,xx+12,ust,xx+30,y+40,kc,None,7)
        for yy in(ust+30,ust+250,y-60): kutu(k,xx-30,yy,xx+30,yy+22,kc,None,6)
        gece and k.c.drawCircle(xx,ust-8,9,k.boya('#ff4a3a',.9))
    mid=(x0+x1)/2; sag=y-60
    C=[(x,ust+(sag-ust)*(1-((x-mid)/((x1-x0)/2))**2)) for x in np.linspace(x0,x1,30)]
    L=[(-200,y-20)]+[(x0,ust)]; Rr=[(x1,ust),(W+200,y-20)]
    for P in(C,L,Rr): k.cizgi(P,9,.9,.9,ham=True,c='#e8402a' if not gece else '#d8d8e8')
    for x,yy in C[1:-1:1]: k.cizgi([(x,yy),(x,y-8)],3,.5,.5,ham=True,c='#d8d8e8' if gece else '#8a8aa0')
    kutu(k,-20,y-10,W+20,y+26,'#5a6078' if gece else '#9aa0b0',None,8)
    if gece: [k.c.drawCircle(x,y-14,5,k.boya('#ffe07a')) for x in range(20,W,70)]
    if arac:
        for i in range(6):
            u=(t*.22+i/6)%1; xx=-100+(W+200)*u
            araba2(k,xx,y-10,.22,[('#ffde3a','#c9a820'),('#e8401e','#a82a10'),('#ffffff','#b0b8c8'),('#3f62a8','#2b4680')][i%4],t,far=gece)
def deniz(k,y0,gece=True,t=0):
    c0,c1=('#0f2a4a','#174070') if gece else ('#2f8fc8','#1f6fa8')
    R(k,0,y0,W,H,c0); k.nokta((0,y0,W,H),20,lambda x,y:.25,c1,.8)
    for j in range(9):
        yy=y0+60+j*95; d=(t*40+j*37)%200
        [k.cizgi([(x+d-200,yy),(x+d-140,yy-10),(x+d-80,yy)],6,.2,.2,c='#ffffff' if not gece else '#6f9ad0',ham=True) for x in range(0,W+200,260)]
def f_bogaz(k):
    R(k,0,0,W,H,LAC[0]); [R(k,0,i*90,W,i*90+90,('#13203f','#172649','#1b2c53','#203260','#26396c','#2c4078','#334784','#3a4e8e','#40559a','#465ba2','#4c61a8')[i]) for i in range(11)]
    r=np.random.default_rng(4); [k.c.drawCircle(r.uniform(0,W),r.uniform(0,700),r.uniform(1.5,4),k.boya('#ffffff',.8)) for _ in range(80)]
    k.c.drawCircle(860,220,70,k.boya('#fff3c8')); k.c.drawCircle(885,205,60,k.boya(LAC[0]))
    for i,(yb,c) in enumerate(((1000,'#1a2a48'),(1050,'#22355a'))):
        P=[(0,yb)]+[(x,yb-70-50*math.sin(x/170+i)) for x in range(0,W+60,60)]+[(W,yb+60),(0,yb+60)]; k.dol(P,c,ham=True)
    for x in range(10,W,38):
        h=r.uniform(40,120); kutu(k,x,1010-h,x+30,1010,'#2a3a60',None,4); [kutu(k,x+6,1010-h+10+j*22,x+14,1010-h+20+j*22,'#ffd86a',None,0) for j in range(int(h//26)) if r.random()<.6]
    for x in(230,760): k.c.drawCircle(x,940,34,k.boya('#2a3a60')); kutu(k,x-50,944,x+50,1010,'#2a3a60',None,4); kutu(k,x+70,830,x+78,1010,'#2a3a60',None,3); k.dol([(x+70,830),(x+74,800),(x+78,830)],'#2a3a60',ham=True)
def f_gunduz(k):
    [R(k,0,i*110,W,i*110+110,('#7fc4ee','#8ccbef','#99d2f1','#a6d9f3','#b3e0f5','#c0e6f6','#cdebf7','#d8eff8','#e0f2f8')[i]) for i in range(9)]
    k.c.drawCircle(180,230,80,k.boya('#fff3b8'))
    for i,(yb,c) in enumerate(((1020,'#7aa070'),(1060,'#5f8a58'))):
        P=[(0,yb)]+[(x,yb-90-60*math.sin(x/200+i*2)) for x in range(0,W+60,60)]+[(W,yb+60),(0,yb+60)]; k.dol(P,c,ham=True); k.cizgi(P[:-2],7,.9,.9,ham=True)
def sahil(k,y=1180):
    kutu(k,-20,y,W+20,H,'#8a8f9c',None,10); k.nokta((0,y,W,H),18,lambda a,b:.3,'#5a606a',.8)
    [kutu(k,x,y-70,x+20,y,'#3a3f4c',None,5) for x in range(30,W,120)]; kutu(k,-20,y-80,W+20,y-58,'#3a3f4c',None,6)
    [kutu(k,x,y+260,x+90,y+300,'#b8bcc8',None,5) for x in range(40,W,200)]
def tabela(k,x,y,ust,eski,yeni,u,s=1.,c='#2f8f4a'):
    "gise fiyat tabelasi: eski fiyat ustu cizilip yenisi cikar"
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s)
    kutu(k,-260,-10,-236,330,'#8a90a0',None,7); kutu(k,236,-10,260,330,'#8a90a0',None,7)
    kutu(k,-300,-260,300,30,c,None,12); k.yaz(ust,0,-190,52,'#ffffff',0)
    k.yaz(eski,0,-70,110,'#ffffff' if u<.5 else '#c8e6d0',0)
    if u>.3: k.cizgi([(-170,-100),(-170+340*min(1,(u-.3)/.2),-100-10*min(1,(u-.3)/.2))],16,.9,.9,c='#e8401e',ham=True)
    if u>.45: z=min(1,(u-.45)/.1); q.save(); q.translate(0,-20); q.rotate(-6); q.scale(z,z); kutu(k,-190,-70,190,70,'#ffde3a',None,11); k.yaz(yeni,0,34,112,'#c9281e',0); q.restore()
    q.restore()
def f_gise(k):
    [R(k,0,i*120,W,i*120+120,('#9fd3f0','#a9d8f1','#b3ddf2','#bde2f3','#c7e7f4','#d1ecf5','#dbf0f6')[i]) for i in range(7)]
    for x in(-40,300,640,980): kutu(k,x,520,x+230,1130,'#c9ccd6','#aeb2c0',8)
    kutu(k,-20,230,W+20,400,'#2f6fa8',None,12); k.nokta((0,230,W,400),16,lambda a,b:.2,'#1f4f80',.8)
    for i,x in enumerate((150,420,690,960)):
        kutu(k,x-70,260,x+70,330,'#1c1c28',None,6); k.yaz('GİŞE' if i!=2 else 'HGS',x,312,40,'#ffffff',0)
        k.c.drawCircle(x,370,18,k.boya(k.mur)); k.c.drawCircle(x,370,12,k.boya('#5fd06a' if i%2 else '#e8401e'))
    for x in(-40,300,640,980): kutu(k,x+70,400,x+110,1130,'#8a90a0',None,6)
    R(k,0,1130,W,H,'#4a4f5c'); k.nokta((0,1130,W,H),18,lambda a,b:.3,'#343844',.8); k.cizgi([(0,1130),(W,1130)],10,.9,.9)
    [k.dol([(x,1700),(x+130,1700),(x+130,1726),(x,1726)],'#ffffff',ham=True) for x in range(30,W,260)]
def kabin(k,x,y):
    kutu(k,x-130,y-520,x+130,y,'#e8e0d0','#d0c8b8',10); kutu(k,x-100,y-470,x+100,y-250,'#bfe3f2',None,9)
    kutu(k,x-150,y-560,x+150,y-510,'#c9281e',None,9); k.yaz('GİŞE',x,y-522,40,'#ffffff',0)
def bariyer(k,x,y,a=0):
    kutu(k,x-30,y-160,x+30,y,'#ffde3a',None,8); q=k.c; q.save(); q.translate(x,y-130); q.rotate(-a)
    [kutu(k,20+i*60,-14,80+i*60,14,('#e8401e','#ffffff')[i%2],None,5) for i in range(7)]; q.restore()
def f_ofis(k):
    R(k,0,0,W,H,'#e8dcc4'); k.nokta((0,0,W,1240),22,lambda x,y:.12,'#cbb894',.6)
    kutu(k,90,240,990,760,'#9fd3f0',None,12); q=k.c; q.save(); q.clipRect(skia.Rect(100,250,980,750)); q.translate(0,-300); q.scale(1,.8); kopru(k,900,200,880,420,False,0,False); q.restore()
    k.cizgi([(540,240),(540,760)],12,.9,.9,ham=True)
    R(k,0,1240,W,H,'#8a5a30'); k.nokta((0,1240,W,H),18,lambda a,b:.3,'#5f3a1c',.8); k.cizgi([(0,1240),(W,1240)],10,.9,.9)
def masa(k,y=1300,yazi=True):
    kutu(k,120,y,960,y+60,'#a86a30','#8a5a20',10); yazi and (kutu(k,400,y+80,680,y+160,'#fffdf5',None,8),k.yaz('HAZİNE',540,y+140,52,'#2f3a5a',0)); kutu(k,170,y+60,210,y+260,'#8a5a20',None,8); kutu(k,870,y+60,910,y+260,'#8a5a20',None,8)
def belge(k,x,y,s,yazi,ac=0):
    q=k.c; q.save(); q.translate(x,y); q.rotate(ac); q.scale(s,s); kutu(k,-150,-200,150,200,'#fffdf5',None,10); k.yaz(yazi,0,-130,min(40,340/max(1,len(yazi))),'#1c1c28',0)
    [k.cizgi([(-110,-70+j*45),(110,-70+j*45)],6,.6,.6,c='#8a7a6a',ham=True) for j in range(6)]; q.restore()
def el_belge(k): belge(k,60,-40,.55,'SÖZLEŞME')
def para_deste(k,x,y,s=1.,n=3):
    for i in range(n): tl40(k,x+i*8,y-i*26,s,ac=-3+i*3)
def cuval(k,x,y,s=1.,yazi='₺'):
    q=k.c; q.save(); q.translate(x,y); q.scale(s,s); P=[(-130,0),(-160,-130),(-80,-220),(-100,-270),(100,-270),(80,-220),(160,-130),(130,0)]
    k.dol(P,'#c9a24a'); k.cizgi(P,12,kapali=True); k.cizgi([(-90,-228),(90,-228)],12,.9,.9,c='#7a4a22'); k.yaz(yazi,0,-80,120,'#7a4a22',0); q.restore()
def el_tabela_tr(yazi,c='#fffdf5',ayna=False,b=84):
    def f(k):
        ayna and k.c.scale(-1,1); w=max(170,len(yazi)*b*.36); k.cizgi([(0,0),(0,-330)],16,.9,.9,c='#8a5a30'); kutu(k,-w,-560,w,-330,c,None,12); k.yaz(yazi,0,-415,b,'#c9281e',0)
    return f
def el_kagit_uzun(k,t):
    "arkasina sakladigi uzun fatura yere kadar sarkar"
    k.dol([(-50,-40),(50,-40),(60,360),(-40,380)],'#fffdf5'); k.cizgi([(-50,-40),(50,-40),(60,360),(-40,380),(-50,-40)],8,.9,.9)
    [k.cizgi([(-30,0+j*40),(40,0+j*40)],5,.5,.5,c='#8a7a6a',ham=True) for j in range(8)]
def anahtar(k,x,y,s=1.,ac=0):
    q=k.c; q.save(); q.translate(x,y); q.rotate(ac); q.scale(s,s); daire(k,0,0,60,'#f2c14a',12); k.c.drawCircle(0,0,22,k.boya('#e8dcc4'))
    kutu(k,50,-14,260,14,'#f2c14a',None,8); kutu(k,200,14,222,60,'#f2c14a',None,6); kutu(k,236,14,258,48,'#f2c14a',None,6); q.restore()
# ---------- sahneler ----------
def s1(k,t,L):  # hic gecmedigin koprunun parasini sen oduyorsun
    kam(k,1.0+.05*t/L,cx=540,cy=900); fon(k,'bogaz',f_bogaz); kopru(k,900,t=t); deniz(k,1010,True,t)
    kutu(k,0,1180,W,H,'#6b4a34',None,10); k.nokta((0,1180,W,H),18,lambda a,b:.3,'#4a2f1e',.8)  # balkon
    [kutu(k,x,1120,x+24,1250,'#3a2a20',None,5) for x in range(20,W,110)]; kutu(k,0,1100,W,1130,'#3a2a20',None,6)
    golge(k,540,1430,150); insan(k,'sofor2',540,1430,.55,dict(yaw=.2,I=dict(sok=.9,agiz=.6),sag=(200,-120+30*math.sin(t*5)),sol=(-160,120)))
    for i in range(4):
        u=(t*.6+i*.25)%1; x=540+60+u*360; y=1120-u*520-60*math.sin(u*3.14)
        tl40(k,x,y,.5,ac=20*math.sin(t*3+i))
def s2(k,t,L):  # 59 -> 75
    kam(k,1.0+.04*t/L,cx=540,cy=900); fon(k,'bogaz',f_bogaz); kopru(k,900,t=t); deniz(k,1010,True,t)
    sahil(k); tabela(k,540,1260,'15 TEMMUZ · FSM','59 ₺','75 ₺',t/L,1.0)
    efekt(k,'%27',860,560,110,'#ffde3a',t,-6) if t>L*.6 else None
def s3(k,t,L):  # surpriz ne
    u=min(1,t/L); kam(k,1.0+.12*u,cx=540,cy=700); fon(k,'bogaz',f_bogaz); kopru(k,900,t=t); deniz(k,1010,True,t)
    q=k.c; q.save(); q.translate(540,560); q.rotate(4*math.sin(t*3)); kutu(k,-150,-120,150,120,'#c9281e',None,12); kutu(k,-24,-120,24,120,'#ffde3a',None,6); kutu(k,-150,-24,150,24,'#ffde3a',None,6); k.yaz('?',0,-150,120,'#ffffff',22); q.restore()
    sahil(k); golge(k,300,1430,120); insan(k,'sofor1',300,1430,.48,dict(yaw=.5,I=dict(bakis=(.6,-.6),agiz=.2,kas=.6),sag=(90,-300+20*math.sin(t*4)),sol=(-130,190)))
    golge(k,800,1430,120); insan(k,'gisememur',800,1430,.48,dict(yon=-1,yaw=-.5,I=dict(bakis=(-.6,-.6),gul=.3),sag=(200,-180),sol=(-130,190)))
def s4(k,t,L):  # osmangazi canakkale 1170 -> 1290
    kam(k,1.0+.04*t/L,cx=540,cy=900); fon(k,'gunduz',f_gunduz); kopru(k,880,60,1020,300,False,t); deniz(k,1010,False,t)
    sahil(k); tabela(k,540,1260,'OSMANGAZİ · ÇANAKKALE','1.170 ₺','1.290 ₺',t/L,1.0,'#2f5fb8')
    efekt(k,'%10',860,540,110,'#ffde3a',t,-6) if t>L*.6 else None
def s5(k,t,L):  # devletin sozu: el sikisma
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'ofis',f_ofis); masa(k)
    q=math.sin(t*6)*12
    golge(k,330,1430,140); insan(k,'memur',330,1430,.55,dict(yaw=.5,I=dict(gul=.6),sag=(300,-90+q),sol=(-120,190)))
    golge(k,760,1430,140); insan(k,'muteahhit',760,1430,.55,dict(yon=-1,yaw=-.5,I=dict(gul=.9),sag=(300,-90-q),sol=(-120,190)))
    belge(k,540,1240,.5,'SÖZLEŞME',-4); etiket(k,540,560,'GEÇİŞ GARANTİSİ',None,64,1,-3,'#ffde60')
def s6(k,t,L):  # arac gecmezse Hazine oder
    kam(k,1.0+.04*t/L,cx=540,cy=900); fon(k,'gunduz',f_gunduz); kopru(k,760,60,1020,260,False,t*.3,True); deniz(k,880,False,t)
    kutu(k,0,1150,W,H,'#8a909a',None,10); k.nokta((0,1150,W,H),18,lambda a,b:.3,'#5a606a',.8)
    kutu(k,230,330,850,520,'#1c1c28',None,12); k.yaz('SÖZ: 40.000 ARAÇ',540,410,54,'#5fd06a',0); n=int(18000+9000*min(1,t/L)); k.yaz(f'GEÇEN: {n:,}'.replace(',','.'),540,490,54,'#ff6a4a',0)
    x=200+260*min(1,t/L)
    golge(k,x,1440,120); insan(k,'memur',x,1440,.46,dict(yaw=.4,I=dict(ter=t,kas=.5,agiz=.3),sag=(260,20),sol=(-120,190)),on=elde(el_para))
    golge(k,860,1440,120); insan(k,'muteahhit',860,1440,.46,dict(yon=-1,yaw=-.5,I=dict(gul=1),sag=(260,-140+20*math.sin(t*6)),sol=(-120,190)))
def grafik2(k,t,son):
    R(k,0,0,W,H,'#f4ead8'); k.nokta((0,0,W,H),22,lambda x,y:.12,'#d9c8a8',.6)
    kutu(k,50,300,1030,1250,'#ffffff',None,10); k.yaz('GEÇİŞ GARANTİSİ ÖDEMESİ',540,380,48,'#1c1c28',0); k.cizgi([(90,1150),(990,1150)],10,.9,.9)
    Y=[('2018',3.4),('2021',14.2),('2022',36.4),('2023',56.8),('2024',60.2),('2025',85)]
    for i,(yl,v) in enumerate(Y):
        if i>0 and not son: continue
        u=min(1,max(0,(t-(.15*i if son else 0))/.6)); x=150+i*150; h=680*v/85*u
        kutu(k,x-55,1150-h,x+55,1150,'#e8401e' if yl=='2025' else '#3f62a8',None,9); k.yaz(yl,x,1215,40,'#1c1c28',0)
        u>.9 and k.yaz(f'{v:g}'.replace('.',','),x,1150-h-24,46,'#1c1c28',0)
    k.yaz('milyar ₺',880,470,40,'#7a6a5a',0)
def s7(k,t,L):  # 2018 3,4 milyar
    kam(k,1.08-.06*min(1,t/L),cx=300,cy=900); grafik2(k,t,False)
    z=1+.08*math.sin(t*5); k.c.save(); k.c.translate(150,1080); k.c.scale(z,z); k.cizgi([(0,-200),(0,-60)],14,.9,.9,c='#e8401e',ham=True); k.dol([(-30,-80),(30,-80),(0,-30)],'#e8401e',ham=True); k.c.restore()
    t>.4 and etiket(k,600,760,'3,4 MİLYAR ₺',None,70,1,-3,'#c8f0c0')
def s8(k,t,L):  # 2025 85 milyar
    kam(k,1.0+.06*min(1,t/L),cx=700,cy=800); grafik2(k,t,True)
    t>1.1 and efekt(k,'85 MİLYAR!',540,560,96,'#e8401e',t,-5)
def s9(k,t,L):  # kendi gisesi 23,6 milyar
    kam(k,1.0+.05*t/L,cx=540,cy=900); R(k,0,0,W,H,'#203260'); k.nokta((0,0,W,H),22,lambda x,y:.2,'#2c4078',.8)
    u=min(1,t/.8)
    kutu(k,180,1150-620*u,420,1150,'#e8401e',None,10); k.yaz('85',300,1150-620*u-30,80,'#ffffff',24); k.yaz('GARANTİYE',300,1230,44,'#ffffff',14)
    kutu(k,660,1150-172*u,900,1150,'#5fd06a',None,10); k.yaz('23,6',780,1150-172*u-30,80,'#ffffff',24); k.yaz('GİŞEDEN',780,1230,44,'#ffffff',14)
    k.yaz('milyar ₺ · 2025',540,420,52,'#ffde3a',14); R(k,0,1290,W,H,'#4a4f5c'); k.nokta((0,1290,W,H),18,lambda a,b:.3,'#343844',.8)
    cuval(k,170,1450,.5+.05*math.sin(t*5)); golge(k,560,1430,110); insan(k,'gisememur',560,1430,.38,dict(yon=-1,yaw=-.4,I=dict(kir=.6,agiz=.2),sag=(40,-260+30*math.sin(t*4)),sol=(-130,190)))
def s10(k,t,L):  # sofor kiziyor
    kam(k,1.02,cx=540,cy=1000,dx=-20*min(1,t/L)); fon(k,'gise',f_gise); kabin(k,820,1430); bariyer(k,620,1430,0)
    araba2(k,260,1440,1.25,t=0)
    q=math.sin(t*7)
    golge(k,470,1440,110); insan(k,'sofor1',470,1440,.46,dict(yaw=.5,I=dict(kizgin=1,agiz=.6+.3*q),sag=(230,-250+50*q),sol=(-130,190)))
    k.c.save(); k.c.clipRect(skia.Rect(722,962,918,1178)); insan(k,'gisememur',820,1420,.36,dict(yon=-1,yaw=-.5,I=dict(sok=.7,agiz=.2),sag=(120,-60),sol=(-100,160))); k.c.restore()
    t>.5 and efekt(k,'GEÇMEYENİ DE Mİ?',540,620,64,'#ffffff',t,-4)
def s11(k,t,L):  # arkadaki korna
    kam(k,1.02,cx=540,cy=1000); fon(k,'gise',f_gise); kabin(k,980,1430)
    araba2(k,640,1440,1.1); araba2(k,170,1440,1.05,('#3f8f9a','#2a6470'),t=0)
    q=math.sin(t*9)
    golge(k,830,1440,100); insan(k,'sofor1',830,1440,.42,dict(yon=-1,yaw=-.5,I=dict(sok=.8,agiz=.4),sag=(150,-200),sol=(-130,190)))
    golge(k,390,1440,100); insan(k,'sofor2',390,1440,.42,dict(yaw=.5,I=dict(gul=.9,agiz=.5+.3*q),sag=(260,-190+30*q),sol=(-120,60)))
    if (t%.6)<.35: efekt(k,'DIIIT!',230,1050,80,'#ffde3a',t,-8)
    t>1.2 and etiket(k,540,600,'1 SAAT → 6 DAKİKA',None,62,1,-3,'#c8f0c0')
def s12(k,t,L):  # 30 yillik ozellestirme
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'ofis',f_ofis)
    insan(k,'memur',800,1480,.5,dict(yon=-1,yaw=-.4,I=dict(kas=.4,agiz=.2),sag=(260,-250+40*math.sin(t*3)),sol=(-130,190)))
    masa(k); belge(k,480,1130,.9,'ÖZELLEŞTİRME',2)
    t>.6 and (k.c.save(),k.c.translate(480,1130),k.c.rotate(-12),k.c.scale(min(1,.4+(t-.6)*3),min(1,.4+(t-.6)*3)),kutu(k,-200,-70,200,70,'#ffffff',None,0),k.cizgi([(-200,-70),(200,-70),(200,70),(-200,70),(-200,-70)],12,.9,.9,c='#c9281e',ham=True),k.yaz('30 YIL',0,34,100,'#c9281e',0),k.c.restore())
    etiket(k,540,560,'15 TEMMUZ · FSM',None,62,1,-3,'#ffde60')
def s13(k,t,L):  # 2031'e kadar devir
    kam(k,1.0+.05*t/L,cx=540,cy=1000); fon(k,'ofis',f_ofis)
    yil=2027+min(4,int(t/L*5)); kutu(k,780,300,1000,560,'#fffdf5',None,10); kutu(k,780,300,1000,370,'#c9281e',None,10); k.yaz(str(yil),890,500,80,'#1c1c28',0)
    golge(k,320,1430,130); insan(k,'memur',320,1430,.5,dict(yaw=.5,I=dict(gul=.3),sag=(300,-120),sol=(-130,190)))
    golge(k,760,1430,130); insan(k,'yatirimci',760,1430,.5,dict(yon=-1,yaw=-.5,I=dict(gul=1),sag=(300,-120),sol=(-130,190)))
    anahtar(k,540-20+10*math.sin(t*4),1100,.9,-10)
def s14(k,t,L):  # bir taraf kopruyu gosteriyor, faturayi saklar
    kam(k,1.0+.05*t/L,cx=540,cy=900); fon(k,'gunduz',f_gunduz); kopru(k,760,60,1020,260,False,t*.3); deniz(k,880,False,t)
    kutu(k,0,1150,W,H,'#c9b48a',None,10); k.nokta((0,1150,W,H),18,lambda a,b:.3,'#a8925f',.8)
    golge(k,480,1440,140); insan(k,'memur',480,1440,.55,dict(yaw=.3,I=dict(gul=1),sag=(320,-330+20*math.sin(t*3)),sol=(-60,120)))
    q=k.c; q.save(); q.translate(360,1100); kutu(k,-40,0,40,300+40*math.sin(t*2),'#fffdf5',None,6); [k.cizgi([(-24,30+j*38),(24,30+j*38)],5,.5,.5,c='#8a7a6a',ham=True) for j in range(7)]; k.yaz('FATURA',0,-14,34,'#c9281e',0); q.restore()
    etiket(k,760,540,'KÖPRÜ YAPTIK!',None,70,1,-3,'#c8f0c0')
def s15(k,t,L):  # soygun diyor ama her hafta geciyor
    kam(k,1.0,cx=540,cy=900); fon(k,'gunduz',f_gunduz); kopru(k,1080,-100,1180,560,False,0,False); deniz(k,1140,False,t)
    u=min(1,t/L); x=-120+1300*u
    araba2(k,x,1070,1.2,('#ffde3a','#c9a820'),t*3)
    q=k.c; q.save(); q.translate(x+10,830); q.rotate(-5+4*math.sin(t*6)); k.cizgi([(0,160),(0,0)],14,.9,.9,c='#8a5a30'); kutu(k,-170,-130,170,10,'#fffdf5',None,12); k.yaz('SOYGUN!',0,-40,76,'#c9281e',0); q.restore()
    R(k,0,1300,W,H,'#174070'); k.nokta((0,1300,W,H),20,lambda a,b:.25,'#0f2a4a',.8)
    etiket(k,540,520,'HER HAFTA',None,70,1,-3,'#ffde60')
def s16(k,t,L):  # sen olsan
    kam(k,1.0+.06*t/L,cx=540,cy=1000); fon(k,'gise',f_gise)
    q=math.sin(t*4)
    golge(k,300,1440,140); insan(k,'sofor2',300,1440,.5,dict(yaw=.5,I=dict(gul=.5,agiz=.3+.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela_tr('İYİ Kİ VAR','#c8f0c0')))
    golge(k,790,1440,140); insan(k,'sofor1',790,1440,.5,dict(yon=-1,yaw=-.5,I=dict(kizgin=.7,agiz=.3-.3*q),sag=(170,-160),sol=(-130,190)),on=elde(el_tabela_tr('SOYGUN','#ffd0e0',True)))
    efekt(k,'?',540,520,200,'#ffffff',t,4)
SB=[(s1,0),(s2,B('Bu')),(s3,B('Peki')),(s4,B('Osmangazi')),(s5,B('Özel')),(s6,B('Söz')),(s7,B('Bu',1)),(s8,B("2025'te")),(s9,B('Aynı')),(s10,B('Gişedeki')),(s11,B('Arkadaki')),(s12,B('Bu',2)),(s13,B("2031'e")),(s14,B('Bir')),(s15,B('Öbür')),(s16,B('Sen'))]
if __name__=='__main__': calis(SB)
