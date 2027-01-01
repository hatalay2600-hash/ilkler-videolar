from film_egik import *
import json
k=Kagit(2); R(k,0,0,W,H,'#ffe27a'); k.nokta((0,0,W,1400),30,lambda x,y:max(0,.40*(1-y/1400)),'#ffb02e',.9); R(k,0,1560,W,H,'#c8a88a'); gok_=0
evs(k,-130,300,1560,620,'#5a7a8a','basamak',4,2,0,wn=11); evs(k,930,300,1560,560,'#7a5a8a','boyun',4,2,0,wn=11); evs(k,190,430,1566,640,'#d3452f','can',3,2,0,wn=17,ac=9,kapi_=1); R(k,0,1562,W,H,'#c8a88a'); kutu(k,560,800,800,842,'#a8693a','#744322',15); k.cizgi([(0,1562),(W,1562)],16,.95,.95,ham=True)
ip(k,776,842,776,930,20); [k.cizgi([(776,926),(776+a*104,1000)],13,.9,.9,ham=True) for a in(-1,1)]; piyano(k,776,1190,.56,-5); golge(k,760,1700,170); insan(k,'alici',760,1710,.50,dict(yaw=-.05,bas=-6,I=dict(sok=1,kas=1,goz=1,agiz=.7,bakis=(0,-.9)),sol=(-170,-20),sag=(170,-20),elt=('acik','acik'),ela=(170,-170)))
Kagit._kalin=skia.Typeface.MakeFromFile('font/ekapak.ttf'); z=baslik(k,[('LEANING','#ffffff'),('ON PURPOSE','#5ff0c0')],365,ac=2,enb=190); k.kaydet('egik/kapak.png')
json.dump({"kanal":"ilkler","tarih":"2027-01-02","baslik":"Crooked Amsterdam Houses Are Hiding a Clever Trick 🏠 #shorts","yazi":"LEANING ON PURPOSE","duzen":"egik-bina-asili-piyano","font":"ekapak","renk":"sari-beyaz-nane","halit":False,"yazi_kutu":z},open('egik/kapak.json','w'),ensure_ascii=False); print(z)
