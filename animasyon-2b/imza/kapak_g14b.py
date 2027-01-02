"""Gun 14 TR-2 kapagi. python3 kapak_g14b.py"""
import json
from film_tavuk import *
from kalem import Kagit
import skia
def yazi(k,satirlar,y):
    if not hasattr(Kagit,'_kalin'): Kagit(1).yaz('A',0,0,10)
    eski=Kagit._kalin; Kagit._kalin=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf')
    try: return baslik(k,satirlar,y)
    finally: Kagit._kalin=eski
k=Kagit(2); R(k,0,0,W,H,'#fff1c8'); k.nokta((0,0,W,H),22,lambda x,y:.16,'#f2d890',.8)
for i in range(14): a=i*math.pi/7; k.dol([(540,1000),(540+1600*math.cos(a),1000+1600*math.sin(a)),(540+1600*math.cos(a+.22),1000+1600*math.sin(a+.22))],'#ffe08a',ham=True)
insan(k,'sanayici',250,1520,.62,dict(yaw=.5,I=dict(kizgin=1,agiz=.7),sag=(300,-60),sol=(280,-40)))
insan(k,'yetistirici',830,1520,.62,dict(yon=-1,yaw=-.5,I=dict(kizgin=1,agiz=.7),sag=(300,-60),sol=(280,-40)))
tavuk(k,540,1190,1.5,0.3)
kb=yazi(k,[('FİLETO İKİ','#1c1c28'),('KATINA ÇIKTI','#c9281e')],400)
k.y.makeImageSnapshot().save('tavuk/kapak.png'); json.dump(kb,open('/tmp/kutu_tavuk.json','w'))
