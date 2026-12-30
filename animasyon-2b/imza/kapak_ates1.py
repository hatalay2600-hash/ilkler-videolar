import sys; sys.argv=['x']
from film_ates1 import *
# yatay kapak: karanlikta sirada bekleyen eller ve tek ates; yazi solda
k=Kagit(1.5); R(k,0,0,W,H,'#0f1f4a')
for w_,c_ in((1500,'#1c2c60'),(1150,'#3a2f6a'),(860,'#7a3a5c'),(620,'#c8502e'),(420,'#f08a34'),(270,'#ffc85a')): n=36; k.dol([(1850+w_*(1 if i%2 else .95)*math.cos(math.pi*i/n),820+w_*(1 if i%2 else .95)*math.sin(math.pi*i/n)) for i in range(2*n)],c_,ham=True)
k.nokta((0,190,W,1700),27,lambda x,y:max(0,min(.44,(math.hypot(x-1850,y-820)-560)/1300)),'#081230',.95); yagmur_(k,.3,60,3,1.2,1700,0,1500)
k.cizgi([(1800,1900),(1836,1400),(1850,1010)],120,.9,.9); k.cizgi([(1800,1900),(1836,1400),(1850,1016)],86,.9,.9,c='#8a5630'); k.cizgi([(1816,1600),(1846,1100)],15,.2,.2,c='#c98a58'); Q=[(1794,1090),(1788,970),(1912,970),(1906,1090)]; k.dol(Q,'#2a1a18'); k.cizgi(Q,20,kapali=True); alev(k,1850,985,2.9,.35,.0)
bel(k,1830,1430,180,(1960,1980),4.6,'tasiyan','yumruk',-1)
def uzan(x,y,ac,kol,s,ad,ayna=1): bel(k,x,y,ac,kol,s,ad,'acik',ayna)
uzan(1340,1230,-105,(200,2060),3.6,'yagmur'); uzan(2400,930,105,(2960,1390),3.6,'atesdede',-1); uzan(2390,490,75,(2960,250),3.3,'cirak',-1)
k.yaz('WHO',720,470,330,'#ffffff',60,ac=-4); k.yaz('TAKES IT?',760,770,215,'#ffd64a',48,ac=-4)
c=k.y.makeImageSnapshot(skia.IRect(0,int(190*1.5),int(2667*1.5),int(1690*1.5))).resize(1920,1080,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); cv2.imwrite('ates1/kapak.png',cv2.cvtColor(c.toarray(colorType=skia.kRGBA_8888_ColorType),cv2.COLOR_RGBA2BGR))
