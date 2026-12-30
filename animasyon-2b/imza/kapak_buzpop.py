from film_buzpop import *
import json
k=Kagit(2); isin(k,600,1100,'#f0762a','#ff9340',28,'#fff0b0',1000); X,Y,s=350,1675,1.42; bx=770
[k.yaz('*',a,b,170,'#ffffff',12) for a,b in((930,640),(130,820),(960,1560),(120,1420))]
golge(k,X,Y+12,240); golge(k,bx,Y+16,260); buz(k,bx,Y-40,2.65,4); [soguk(k,bx+a,1560,1.2,.3) for a in(0,)] if 0 else None
insan(k,'frank',X,Y,s,dict(yaw=.35,egim=-9,bas=-4,I=dict(sok=1,kas=1,goz=1,agiz=.42,bakis=(.8,.3),ter=.3),aysol=(-110,0),aysag=(90,0),kalca=(-20,10),sol=hed(600,1300,X,Y,s),sag=hed(610,1190,X,Y,s),elt=('acik','acik'),ela=(-90,-90)))
agz=(292,944); tx,ty=640,985; P=[(agz[0]-30,agz[1]-8),((agz[0]+tx)/2,(agz[1]+ty)/2-26),(tx+6,ty-30),(tx+24,ty+20),((agz[0]+tx)/2,(agz[1]+ty)/2+26),(agz[0]-18,agz[1]+32)]; k.dol(P,'#ef7f86'); k.cizgi(P,13,kapali=True); k.cizgi([(agz[0]+14,agz[1]+12),(tx-12,ty+2)],8,.2,.2,c='#c0505c')
Kagit._kalin=skia.Typeface.MakeFromFile('font/luckiest.ttf')
z=baslik(k,[('OOPS...','#ffffff'),('FROZEN!','#9fe8ff')],372,ac=3); k.kaydet('buzpop/kapak.png')
json.dump({"kanal":"ilkler","tarih":"2026-12-31","baslik":"He Left One Glass on the Porch and Changed Summer 🧊 #shorts","yazi":"OOPS... FROZEN!","duzen":"boydan","font":"luckiest-guy","renk":"turuncu-beyaz-buzmavi","halit":False,"yazi_kutu":z},open('buzpop/kapak.json','w'),ensure_ascii=False); print(z)
