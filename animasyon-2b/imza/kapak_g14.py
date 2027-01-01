"""Gun 14 kapaklari. python3 kapak_g14.py kopru"""
import sys,json,os
from film_kopru import *
from kalem import Kagit
import skia
FONT={'fira':'/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Black.ttf'}
def yazi(k,satirlar,y,font):
    if not hasattr(Kagit,'_kalin'): Kagit(1).yaz('A',0,0,10)
    eski=Kagit._kalin; Kagit._kalin=skia.Typeface.MakeFromFile(FONT[font])
    try: return baslik(k,satirlar,y)
    finally: Kagit._kalin=eski
def kaydet(k,ad,kb): k.y.makeImageSnapshot().save(f'{ad}/kapak.png'); json.dump(kb,open(f'/tmp/kutu_{ad}.json','w'))
def kopru_k():
    k=Kagit(2)
    C=['#2a1248','#3d1756','#561d60','#762366','#962c62','#b43a58','#cf4d4a','#e2653c','#ee8236','#f4a03a','#f7bb48']
    [R(k,0,i*96,W,i*96+96,C[i]) for i in range(11)]; k.c.drawCircle(540,1000,160,k.boya('#ffd27a'))
    for x in range(0,W,38):
        h=60+(x*37)%90; kutu(k,x,1090-h,x+32,1090,'#3a1a40',None,4)
    kopru(k,1020,120,960,560,True,3.0); deniz(k,1090,True,0); sahil(k,1330)
    insan(k,'sofor1',300,1470,.64,dict(yaw=.5,I=dict(kizgin=1,agiz=.8),sag=(280,-170),sol=(-130,200)))
    insan(k,'sofor2',790,1470,.64,dict(yon=-1,yaw=-.5,I=dict(sok=1,agiz=.9),sag=(280,-120),sol=(-130,200)),on=elde(el_para))
    kb=yazi(k,[('GEÇMESEN DE','#ffffff'),('ÖDÜYORSUN','#ffde3a')],330,'fira')
    etiket(k,540,1510,'75 ₺ · 1.290 ₺',None,70,1,-2,'#ff8f1f'); kaydet(k,'kopru',kb)
for f in sys.argv[1:]: {'kopru':kopru_k}[f]()
