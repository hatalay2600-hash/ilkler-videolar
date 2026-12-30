from film import *
k=Kagit(2); c=k.c; isin(k,540,1000,'#6b1fa0','#8d35c9',30,'#ffd64a',1200); D=KADRO['arkadas']
lamba(k,890,1330,1.15,0) if 0 else None
c.save(); c.translate(560,1180); c.scale(1.06,1.06); c.translate(-562,-860); gvd(k,0,0,('#2f7d5b','#1c4f39','#e8e0cc')); EK.boyun(k); bas(k,D,dict(goz=1.,kas=1,agiz=.95,bakis=(0,0)),0)
Y=[(340,600),(400,520),(500,560),(600,500),(700,560),(780,560),(790,660),(772,760),(800,880),(760,930),(716,850),(640,690),(560,640),(470,690),(430,860),(400,980),(366,900),(350,760)]; k.dol(Y,'#fffdf2'); k.cizgi(Y,14,kapali=True); M=[(480,570),(560,530),(660,560),(690,620),(640,680),(560,690),(490,650)]; k.dol(M,'#ffb81e'); k.cizgi(M,11,kapali=True); k.cizgi([(520,580),(570,556),(620,566)],14,.1,.1,c='#fff0b0'); c.restore()
r=np.random.default_rng(5)
for i in range(16):
    a=2*math.pi*i/16+r.uniform(-.1,.1); q=r.uniform(470,560); x,y=555+q*math.cos(a),1060+q*.95*math.sin(a)
    if 600<y<1560: (daire(k,x,y,r.uniform(18,34),'#ffb81e' if i%2 else '#fffdf2',8) if i%3 else misir(k,x,y,1.7,a))
k.yaz('YÜZÜNDE',540,360,150,'#ffffff',34,ac=-3); k.yaz('PATLADI!',540,520,176,'#ffe03a',38,ac=-3); etiket(k,560,1540,'MİKRODALGA NASIL BULUNDU?',None,50,1,-2,'#ff8a5c')
cv2.imwrite('kapak.png',cv2.cvtColor(k.y.makeImageSnapshot().resize(W,H,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)).toarray(colorType=skia.kRGBA_8888_ColorType),cv2.COLOR_RGBA2BGR)); cv2.imwrite('/tmp/a.jpg',cv2.resize(cv2.imread('kapak.png'),(720,1280)))
