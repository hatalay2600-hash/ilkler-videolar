import sys
from film_gaz7 import *; import dr7_mekan as DM
def font(f): Kagit._kalin=skia.Typeface.MakeFromFile('font/'+f)
import json
from motor import baslik
def kutula(a,q): d=json.load(open(a+'/kk.json')); d['yazi_kutu']=[float(v) for v in q]; json.dump(d,open(a+'/kk.json','w'),ensure_ascii=False)
# --- Gazali: kitap duvarinin ardindan bakan Gazali
font('ekapak.ttf'); k=Kagit(2); isin(k,540,820,'#f27a5e','#ff967a',26,'#ffe9c8',1000)
r=np.random.default_rng(5); insan(k,'gazali',540,2625,1.94,dict(yaw=.12,I=dict(kas=.5,goz=.15,agiz=.02,gul=.4,bakis=(.35,.3)),sol=(-120,310),sag=(120,310)))
R(k,0,1560,W,H,'#2a1810'); CC=['#1f7a5a','#2f4a86','#7a3f8a','#b8862a','#0f8f86','#8a2a3a']
for i in range(7):
    y=1960-i*112
    for j,(x,w_) in enumerate(((190+r.uniform(-40,40),470),(840+r.uniform(-40,40),520)) if i%2 else ((540+r.uniform(-30,30),560),(30,430),(1060,420))):
        if i==6 and x!=x: continue
        if i>=4 and 240<x<840: continue
        c=CC[(i*2+j)%6]; kutu(k,x-w_/2,y-112,x+w_/2,y,c,koyu(c,.65),15); R(k,x-w_/2+26,y-100,x-w_/2+52,y-12,'#ffd98a'); R(k,x+w_/2-60,y-100,x+w_/2-34,y-12,'#ffd98a')
for s_,x in((1,300),(-1,790)): elcik(k,(x,1406),0,'yumruk',KADRO['gazali'],s_,2.2)
kutula('gaz7',baslik(k,[('3 YIL','#ffffff'),('SABRETTİ','#ffe04a')],355,enb=165))
_e=etiket; etiket(k,540,1575,'İMAM GAZALİ',"BÖLÜM 7 • MAKÂSIDÜ'L-FELÂSİFE",76,1.,-2,'#fff3dc'); k.kaydet('gaz7/kapak.png')
# --- Dracula: yarisi yasli yarisi genc yuz
font('kalin.ttf'); k=Kagit(2); x0=540
for yan,ad,bg,nk in((0,'drakula','#e9e4f4','#a89cd0'),(1,'drakulag','#2b7a3e','#7be05a')):
    k.c.save(); k.c.clipRect(skia.Rect(0 if not yan else x0,0,x0 if not yan else W,H)); R(k,0,0,W,H,bg); k.nokta((0,0,W,H),28,lambda x,y:max(0,.46*(math.hypot(x-540,y-900)/1100-.25)),nk,.95)
    D=KADRO[ad]; k.c.save(); k.c.translate(540,1000); k.c.scale(1.22,1.22); k.c.translate(-562,-800); G=[(430,1080),(180,1180),(40,1400),(0,1900),(1130,1900),(1090,1400),(950,1180),(700,1080)]; k.dol(G,D['renk'][0]); k.dol([(450,1080),(680,1080),(562,1420)],'#f0f0f8',ham=True); k.dol([(536,1110),(590,1110),(606,1290),(562,1400),(518,1290)],D['kravat']); k.cizgi(G,18,kapali=True); k.dol([(490,1000),(494,1130),(630,1130),(634,1000)],D['ten'][2],ham=True); k.kal=1.5; k.sade=False; bas(k,D,dict(goz=-.35 if not yan else .1,kizgin=.8,gul=.2+.9*yan,agiz=.02,bakis=(0,0)),0); k.kal=1.; k.c.restore(); k.c.restore()
k.cizgi([(x0,540),(x0-14,900),(x0+10,1300),(x0,H)],26,.9,.9,ham=True); k.cizgi([(x0,540),(x0-14,900),(x0+10,1300),(x0,H)],11,.9,.9,ham=True,c='#ffffff')
kutula('dr7',baslik(k,[('HE GOT','#ffffff'),('YOUNGER','#c8ff3a')],365,enb=165)); etiket(k,540,1545,'DRACULA','PART 7',92,1.,-2,'#ffffff'); k.kaydet('dr7/kapak.png')
import cv2; A_=[cv2.imread(q+'/kapak.png') for q in('gaz7','dr7')]; cv2.imwrite('/tmp/a.jpg',np.hstack([np.hstack([cv2.resize(q,(540,960)),np.vstack([cv2.resize(q[240:1680],(300,400)),np.zeros((560,300,3),np.uint8)])]) for q in A_]))
