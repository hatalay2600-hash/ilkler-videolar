"""Yatay YouTube kapagi: HE FELL ASLEEP. YON=yatay python3 kapak_b1.py"""
from bol_ortak import *; import cv2
ayar('b0',[],dil='en')
import inspect,motor
k=Kagit(2) if 'Kagit' in globals() else motor.Kagit(2)
k.c.save(); 0
t=1.3
isin(k,1950,1000,'#1d4f9a','#2a66b8',26,None); k.nokta((0,190,W,1690),27,lambda x,y:max(0,.45*(1-math.hypot(x-1900,y-950)/1300)),'#8fd0ff',.9)
k.dol([(-50,1330),(700,1290),(1500,1330),(2750,1280),(2750,1800),(-50,1800)],'#eaf4ff'); k.cizgi([(-50,1330),(700,1290),(1500,1330),(2750,1280)],20,.9,.9)
for i,(ad,x,y,s,yn) in enumerate((('yagmur',2430,2250,1.75,-1),('atesdede',1560,2250,1.8,-1),('siyahsac',2010,2330,2.05,-1))): yakin(k,ad,x,y,s,yon=yn,e='kizgin',t=t,ph=i,I=dict(agiz=.85,kas=-.2,kir=0),bak=(.9,.5),sag=(250,190) if ad=='atesdede' else (60,150),sol=(-60,150) if ad!='atesdede' else (-140,378),elt=('yumruk','isaret' if ad=='atesdede' else 'yumruk'),**({'ela':(None,-60)} if ad=='atesdede' else {}))
kar_(k,t,70,5,.5)
k.c.save(); k.c.translate(560,1560); k.c.rotate(-76); insan(k,'tasiyan',0,1450,1.9,dict(yaw=.25,I=dict(kir=1,goz=-.6,agiz=.45,gul=.5),sol=(-60,150),sag=(150,300))) ; k.c.restore()
zz(k,820,1120,1.9,150)
k.c.restore(); k.c.save(); 0
k.yaz('HE FELL',640,400,250,'#ffffff',56,ac=-4); k.yaz('ASLEEP',700,650,290,'#ffe03a',60,ac=-4); k.c.restore()
im=k.y.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); im=cv2.cvtColor(im,cv2.COLOR_RGBA2BGR); im=im[380:3380]; print(im.shape); im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/kapak.png',im); cv2.imwrite('/tmp/kp1.jpg',im)
