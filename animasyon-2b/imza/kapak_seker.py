from film_seker import *
import json
k=Kagit(2); isin(k,560,1050,'#6a3fc0','#7f56d6',28,'#ffd9f0',1000)
kulah(k,710,1640,1.27,3,0,1); X,Y,s=345,1600,.90; golge(k,X,Y+10,200)
insan(k,'jul',X,Y,s,dict(yaw=.35,egim=-6,bas=-5,I=dict(sok=1,kas=1,goz=.7,agiz=.35,bakis=(.8,-.4)),sol=(-120,250),sag=(170,140),elt=('acik','acik'),ela=(None,140)))
fincan(k,520,1640,.50,.4)
Kagit._kalin=skia.Typeface.MakeFromFile('font/kalin.ttf')
z=baslik(k,[('TOO BIG','#ffffff'),('FOR TEA?','#7ff0e0')],365,ac=-2); k.kaydet('seker/kapak.png')
json.dump({"kanal":"ilkler","tarih":"2027-01-01","baslik":"Tea Used to Come With a Hammer 🍬 #shorts","yazi":"TOO BIG FOR TEA?","duzen":"kisi-dev-nesne","font":"montserrat","renk":"mor-beyaz-turkuaz","halit":False,"yazi_kutu":z},open('seker/kapak.json','w'),ensure_ascii=False); print(z)
