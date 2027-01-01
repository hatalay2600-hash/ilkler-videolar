from film_percin import *
import json
k=Kagit(2); dokuma(k,-60,-60,W+60,H+60,('#5b9ad6','#4a86c0','#2f6298')); c=k.c
# at cepten cikar
c.save(); c.translate(0,0); beygir(k,150,1930,1.40,1,0,yuz='saskin',bas_=-4); c.restore()
Y=1290; G=[(-40,Y),(150,Y+6),(540,Y+30),(930,Y+6),(1120,Y),(1120,H+40),(-40,H+40)]; k.dol(G,KOT[0],ham=True); k.kes(yol(G)); [k.cizgi([(a,Y),(a+340,H+40)],4,.9,.9,ham=True,c=KOT[1]) for a in range(-400,1120,28)]; k.nokta((500,Y,W,H),28,lambda x,y:.3*(x-500)/580,KOT[2],.6); k.bit(); k.cizgi(G[:5],26,.95,.95,ham=True); dikis(k,[(-40,Y+52),(150,Y+58),(540,Y+82),(930,Y+58),(1120,Y+52)],w=14); dikis(k,[(-40,Y+92),(150,Y+98),(540,Y+122),(930,Y+98),(1120,Y+92)],w=14)
[perc(k,x,Y+150+d,92) for x,d in((270,20),(810,20))]; [piril_(k,x+62,Y+100,64) for x in(270,810)]
Kagit._kalin=skia.Typeface.MakeFromFile('font/anton.ttf'); z=baslik(k,[('HORSES HAD','#ffffff'),('THEM FIRST','#ffb26b')],350,ac=0,enb=180); k.kaydet('percin/kapak.png')
json.dump({"kanal":"ilkler","tarih":"2027-01-03","baslik":"Those Copper Dots on Denim Pockets Belonged to a Horse 🐴 #shorts","yazi":"HORSES HAD THEM FIRST","duzen":"cepten-cikan-at","font":"anton","renk":"kot-mavisi-beyaz-bakir","halit":False,"yazi_kutu":z},open('percin/kapak.json','w'),ensure_ascii=False); print(z)
