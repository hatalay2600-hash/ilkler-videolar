import sys; from film_roma import *; import cv2
def yaz_(k,ad): cv2.imwrite(ad,cv2.cvtColor(k.y.makeImageSnapshot().resize(W,H,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)).toarray(colorType=skia.kRGBA_8888_ColorType),cv2.COLOR_RGBA2BGR))
k=Kagit(2); isin(k,540,1000,'#e8b21e','#f7cf3e',30,'#fff6c8',1100); koku(k,190,1250,.3,2,s=1.6); koku(k,930,1250,.8,2,s=1.6)
insan(k,'romali',540,560+1000*2.0,2.0,dict(I=dict(kas=1,goz=.8,agiz=.8,bakis=(0,.5),ter=.3),sol=(-88,120),sag=(88,120),dirsek=(1,-1))); elbise(k,540,1220,1.25,1); [elcik(k,(540+a*176,1190),0,'yumruk',KADRO['romali'],-a,2.2) for a in(-1,1)]
k.yaz('ÇİŞLE',540,345,190,'#ffffff',40,ac=-3); k.yaz('YIKIYORLARDI!',540,505,112,'#ffe03a',32,ac=-3); etiket(k,540,1590,'ROMA',None,92,1,-3,'#e0503a'); yaz_(k,'roma/kapak.png')
import film_yavru as Y
k=Kagit(2); Y.R(k,0,0,W,H,'#14305a'); k.nokta((0,0,W,1400),26,lambda x,y:max(0,.42*(1-math.hypot(x-540,y-950)/900)),'#4a80c8',.9); Y.yildiz(k,70,4,900); [Y.cam(k,x,y,s) for x,y,s in((90,1180,1.5),(250,1130,1.),(990,1180,1.5),(850,1120,1.))]; k.dol([(-40,1220),(300,1180),(700,1210),(1120,1170),(1120,1960),(-40,1960)],'#f4f9ff'); k.cizgi([(-40,1220),(300,1180),(700,1210),(1120,1170)],14,.6,.6); k.nokta((0,1300,W,H),24,lambda x,y:.3*max(0,(y-1400)/520),'#b8cce6')
golge(k,560,1400,420); yavru(k,620,1390,2.15,'yat',.3,battaniye=Y.BT,goz=.72,uzgun=1,bak=(0,-.2)); Y.kar(k,1.2,60)
k.yaz('HASTA YAVRU',540,360,128,'#ffffff',36,ac=-2); k.yaz('BIRAKILMADI',540,520,128,'#ffb347',36,ac=-2); etiket(k,540,1570,'14.000 YIL ÖNCE',None,70,1,-2,'#8fdcf5'); yaz_(k,'yavru/kapak.png')
cv2.imwrite('/tmp/b.jpg',np.hstack([cv2.resize(cv2.imread(f'{q}/kapak.png'),(600,1067)) for q in('roma','yavru')]))
