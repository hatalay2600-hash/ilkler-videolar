"""Gun 14 EN-2 kapagi. python3 kapak_g14c.py"""
import json,glob
from film_yasa import *
from kalem import Kagit
import skia
F='/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf'
def yazi(k,satirlar,y):
    if not hasattr(Kagit,'_kalin'): Kagit(1).yaz('A',0,0,10)
    eski=Kagit._kalin; Kagit._kalin=skia.Typeface.MakeFromFile(F)
    try: return baslik(k,satirlar,y)
    finally: Kagit._kalin=eski
k=Kagit(2); f_arsiv(k); k.c.drawRect(skia.Rect(0,0,W,H),k.boya('#1f5a2a',.45))
kitap(k,540,880,1.0,1,0)
insan(k,'kirmizi',230,1620,.55,dict(yaw=.5,I=dict(gul=.8,agiz=.6),sag=(280,-300),sol=(-130,190)))
insan(k,'mavi',860,1620,.55,dict(yon=-1,yaw=-.5,I=dict(kizgin=1,agiz=.7),sag=(280,-300),sol=(-130,190)))
k.c.save(); k.c.translate(680,980); k.c.rotate(-10); k.cizgi([(-230,-60),(230,-60),(230,60),(-230,60),(-230,-60)],12,.9,.9,c='#c9281e',ham=True); k.yaz('PARTY: ILLEGAL',0,20,48,'#c9281e',0); k.c.restore()
toz(k,540,700,1.3,12)
kb=yazi(k,[('THE 1954 LAW','#f2e4c4'),('IS BACK','#ff5a3a')],400)
k.y.makeImageSnapshot().save('yasa/kapak.png'); json.dump(kb,open('/tmp/kutu_yasa.json','w'))
