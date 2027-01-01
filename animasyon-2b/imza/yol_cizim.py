"""Kopru/yol/gise ortak cizimleri (film_kopru.py dan). from yol_cizim import *"""
from motor import *
from kapis import tl40, elde
LAC=("#13203f","#1c2d55")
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
