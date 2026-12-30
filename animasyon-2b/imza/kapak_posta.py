from film_posta import *
Kagit._kalin=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf')
k=Kagit(2); c=k.c; isin(k,540,1050,'#2f9e5b','#43b870',28,'#f4ffb0',1100)
X,Y=540,1500; c.save(); c.clipRect(skia.Rect(0,0,W,Y-330)); may(k,X,Y+440,1.95,yaw=.12,bas=-5,I=dict(goz=.5,kas=.9,gul=.7,agiz=.4,bakis=(-.2,-.3)),sol=(-124,388),sag=(124,388)); c.restore()
P=[(X-370,Y-330),(X+370,Y-330),(X+440,Y+40),(X+400,Y+150),(X-400,Y+150),(X-440,Y+40)]; k.dol(P,'#c98f4a'); k.kes(P); k.dol([(X+120,Y-360),(X+460,Y-360),(X+460,Y+200),(X+60,Y+200)],'#96632c'); k.bit(); k.cizgi(P,18,kapali=True); k.cizgi([(X-370,Y-330),(X+370,Y-330)],44,.95,.95,ham=True); k.cizgi([(X-366,Y-330),(X+366,Y-330)],22,.95,.95,ham=True,c='#e8c07a'); k.cizgi([(X-150,Y-330),(X-190,Y+150)],46,.95,.95,ham=True) if 0 else 0; k.yaz('U.S. MAIL',X,Y-130,130,'#ffffff',30)
[(uzuv(k,(X+a*200,Y-380),(X+a*250,Y-440),(X+a*230,Y-350),[90,90,86,80,76],'#d9433a','#9a2620'),c.save(),c.translate(X+a*225,Y-350),c.scale(2.,2.),elcik(k,(0,0),0,'yumruk',KADRO['may'],a),c.restore()) for a in(-1,1)] if 0 else 0
pul(k,X+290,Y-420,1.35,'53¢',12)
import json; j=json.load(open('posta/kapak.json')); j['yazi_kutu']=baslik(k,[('THEY MAILED','#ffffff'),('A REAL KID','#ffe03a')],350); json.dump(j,open('posta/kapak.json','w'),ensure_ascii=False)
k.kaydet('posta/kapak.png'); cv2.imwrite('/tmp/a.jpg',cv2.resize(cv2.imread('posta/kapak.png'),(540,960)))
