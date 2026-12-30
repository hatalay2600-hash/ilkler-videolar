from film_roma import *
import json
k=Kagit(2); isin(k,540,1000,'#e8b21e','#f7cf3e',30,'#fff6c8',1100); koku(k,190,1250,.3,2,s=1.6); koku(k,930,1250,.8,2,s=1.6)
insan(k,'romali',540,660+1000*2.0,2.0,dict(I=dict(kas=1,goz=.8,agiz=.8,bakis=(0,.5),ter=.3),sol=(-88,120),sag=(88,120),dirsek=(1,-1))); elbise(k,540,1320,1.25,1); [elcik(k,(540+a*176,1290),0,'yumruk',KADRO['romali'],-a,2.2) for a in(-1,1)]
z=baslik(k,[('ÇİŞLE','#ffffff'),('YIKIYORLARDI!','#ffe03a')],380,ac=-3); etiket(k,540,1590,'ROMA',None,92,1,-3,'#e0503a'); k.kaydet('roma/kapak.png')
json.dump({"kanal":"ilkler","tarih":"2026-12-31","baslik":"","yazi":"ÇİŞLE YIKIYORLARDI!","duzen":"boydan","font":"montserrat","renk":"sari-beyaz","halit":False,"yazi_kutu":z},open('roma/kapak.json','w'),ensure_ascii=False); print(z)
