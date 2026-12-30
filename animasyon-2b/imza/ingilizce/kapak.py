from film import *
Kagit._kalin=skia.Typeface.MakeFromFile('ekapak.ttf')
k=Kagit(2); c=k.c; isin(k,560,1000,'#1746a2','#2563c9',26,'#8fd0ff',1200)
golge(k,250,1725,190); insan(k,'percy',240,1720,1.06,dict(yaw=.5,bas=-4,egim=-5,I=dict(goz=1.,kas=1,agiz=.9,bakis=(.9,-.1),sok=.9,ter=.6),sol=(-95,320),sag=(215,60),dirsek=(1,1),elt=('yumruk','isaret'),ela=(None,None)))
c.save(); c.translate(800,1235); c.scale(-1,1); el(k,0,0,-8,1.55,2.6); c.restore()
k.yaz('HIS CHOCOLATE',540,370,150,'#ffffff',34,ac=2); k.yaz('JUST MELTED!',540,540,158,'#ff9a3c',32,ac=2)
cv2.imwrite('kapak.png',cv2.cvtColor(k.y.makeImageSnapshot().resize(W,H,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)).toarray(colorType=skia.kRGBA_8888_ColorType),cv2.COLOR_RGBA2BGR)); cv2.imwrite('/tmp/a.jpg',cv2.resize(cv2.imread('kapak.png'),(540,960)))
