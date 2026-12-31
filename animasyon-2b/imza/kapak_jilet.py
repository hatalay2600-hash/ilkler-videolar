from film_jilet import *
import json
k=Kagit(2); fayans(k,'#ff8f7a','#ffab98','#c9503c','#e8e0d8','#3a3a44',1); R(k,0,0,W,H,'#ff8f7a'); [R(k,x,y,x+100,y+82,'#ffab98') for i,y in enumerate(range(4,1930,86)) for j,x in enumerate(range(-20,1090,104)) if (i*3+j)%4==0]; [k.cizgi([(0,y),(W,y)],6,.95,.95,ham=True,c='#c9503c') for y in range(1,1930,86)]; [k.cizgi([(x,0),(x,H)],6,.95,.95,ham=True,c='#c9503c') for x in range(-22,1090,104)]
delik(k,540,1010,290,5); yigin(k,250,830,1660,760,170,11,.72); r=np.random.default_rng(8); [jil(k,float(a),float(b),.75,float(e),float(a)%3<1) for i,(a,b,e) in enumerate(zip(r.uniform(400,690,9),r.uniform(860,1120,9),r.uniform(-60,60,9)))]
Kagit._kalin=skia.Typeface.MakeFromFile('font/fira.ttf'); z=baslik(k,[("WHAT'S IN",'#ffffff'),('THE WALL?','#fff06a')],362,ac=-3); k.kaydet('jilet/kapak.png')
json.dump({"kanal":"ilkler","tarih":"2027-01-02","baslik":"The Bathroom Slot That Swallowed 1,500 Razor Blades 🪒 #shorts","yazi":"WHAT'S IN THE WALL?","duzen":"delikten-dokulen","font":"FiraSans-Black","renk":"mercan-beyaz-acik-sari","halit":False,"yazi_kutu":z},open('jilet/kapak.json','w'),ensure_ascii=False); print(z)
