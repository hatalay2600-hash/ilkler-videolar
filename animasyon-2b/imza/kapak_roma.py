from film_roma import *
import json; Y_=os.path.dirname(os.path.abspath(__file__)) if 'os' in globals() else '.'
k=Kagit(2); isin(k,560,1050,'#d42f72','#ea4f8e',28,'#ffd9a0',1000)
insan(k,'vespa',880,2030,1.32,dict(yaw=-.45,I=dict(gul=1,agiz=.45,mutlu=1,kas=.5),sol=(-140,330),sag=(150,330)))
insan(k,'titus',470,640+2350,2.35,dict(yaw=.15,bas=-4,I=dict(kas=-.1,kizgin=.5,goz=.5,agiz=.05,gul=-.8,bakis=(.5,.9)),sol=(-150,330),sag=(150,330)))
k.c.save(); k.c.translate(0,0); el_para(k,760,1330,0,1.15) if 0 else None; k.c.restore()
c=k.c; uzuv(k,(1150,1720),(960,1540),(735,1250),[190,176,156,140,124],*KADRO['vespa']['ten'][:2],kivrim=False); para(k,640,1085,120,.0); c.save(); c.translate(715,1228); c.rotate(152); c.scale(2.5,2.5); elcik(k,(0,0),0,'yumruk',KADRO['vespa'],1); c.restore()
koku(k,560,930,.3,3,s=1.7) if 0 else None; [koku(k,x,y,.3+i*.4,2,s=1.5) for i,(x,y) in enumerate(())]
Kagit._kalin=skia.Typeface.MakeFromFile('font/comicrelief-bold.ttf'); z=baslik(k,[('PARA','#ffffff'),('KOKAR MI?','#ffe95a')],372,ac=-3); k.kaydet('roma/kapak.png')
json.dump({"kanal":"ilkler","tarih":"2026-12-31","baslik":"Romalılar Sabunu Bilirdi Ama Bununla Yıkardı 🏺 #shorts","yazi":"PARA KOKAR MI?","duzen":"yakin-nesne","font":"comic-relief","renk":"pembe-beyaz-limon","halit":False,"yazi_kutu":z},open('roma/kapak.json','w'),ensure_ascii=False); print(z)
