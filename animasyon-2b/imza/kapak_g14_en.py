"""Gun 14 EN kapagi. python3 kapak_g14_en.py"""
import json
from film_tarife import *
from kalem import Kagit
import skia
def yazi(k,satirlar,y):
    if not hasattr(Kagit,'_kalin'): Kagit(1).yaz('A',0,0,10)
    eski=Kagit._kalin; Kagit._kalin=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Black.ttf')
    try: return baslik(k,satirlar,y)
    finally: Kagit._kalin=eski
k=Kagit(2); R(k,0,0,W,H,'#f4efe4'); k.nokta((0,0,W,H),22,lambda x,y:.14,'#e0d4bc',.7)
for i in range(12): a=i*math.pi/6; k.dol([(540,900),(540+1500*math.cos(a),900+1500*math.sin(a)),(540+1500*math.cos(a+.26),900+1500*math.sin(a+.26))],'#ffe3c8',ham=True)
akcaagac(k,540,1000,4.2,'#e8402a')
araba2(k,540,1290,1.9,('#ffffff','#b0b8c8'),0)
fiyat_etiketi(k,330,1420,'+35%',1.15,-8,'#ffde3a')
insan(k,'alici',860,1580,.5,dict(yon=-1,yaw=-.5,I=dict(sok=1,agiz=.8),sag=(150,-260),sol=(-130,190)))
kb=yazi(k,[('35% ON YOUR','#1c1c28'),('NEXT CAR','#c9281e')],330)
k.y.makeImageSnapshot().save('tarife/kapak.png'); json.dump(kb,open('/tmp/kutu_tarife.json','w'))
