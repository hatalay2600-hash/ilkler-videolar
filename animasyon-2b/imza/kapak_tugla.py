from film_tugla import *
import json
k=Kagit(2); R(k,0,0,W,H,'#1f5fc4'); k.nokta((-400,-100,W+400,H+400),30,lambda x,y:.34*(y/H),'#123c86',.9)
x0,y0,w,h=250,715,580,800; b=34; kutu(k,x0-b,y0-b,x0+w+b,y0+h+b,'#fffdf5','#d8dce8',20); R(k,x0,y0,x0+w,y0+h,'#ffe58a'); k.kes([(x0,y0,1),(x0+w,y0,1),(x0+w,y0+h,1),(x0,y0+h,1)])
insan(k,'ing',540,2290,1.62,dict(yaw=-.05,I=dict(kas=.9,goz=.35,sok=.6,agiz=.25,bakis=(.1,.8)),sol=(-150,300),sag=(150,300))); k.bit()
ortu(k,x0,1120,x0+w,y0+h,n=1,bh=78,bw=165,w=12); [ortu(k,x0+a,1042,x0+a+165,1120,n=1,bh=78,bw=165,w=12) for a in(0,415)]
k.cizgi([(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h),(x0,y0)],18,.95,.95,ham=True); kutu(k,x0-64,y0+h+26,x0+w+64,y0+h+88,'#fffdf5','#d8dce8',17)
Kagit._kalin=skia.Typeface.MakeFromFile('font/anton.ttf'); z=baslik(k,[('TAX ON','#ffffff'),('DAYLIGHT','#ff9a3c')],368,ac=0,enb=196); k.kaydet('tugla/kapak.png')
json.dump({"kanal":"ilkler","tarih":"2027-01-01","baslik":"England Taxed Daylight, So People Grabbed Bricks 🧱 #shorts","yazi":"TAX ON DAYLIGHT","duzen":"pencereden-yuz","font":"anton","renk":"lacivert-beyaz-turuncu","halit":False,"yazi_kutu":z},open('tugla/kapak.json','w'),ensure_ascii=False); print(z)
