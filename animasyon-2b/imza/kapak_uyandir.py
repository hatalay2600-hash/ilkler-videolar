from film_uyandir import *
import os; YER_=os.path.dirname(os.path.abspath(__file__))
k=Kagit(1); isin(k,540,1100,'#0f8f86','#17a89c',28,'#ffe27a',1000)
k.c.save(); k.c.translate(0,0); uyan(k,225,1640,.94,yaw=.55,egim=-6,I=dict(goz=-.2,kas=.5,bakis=(.8,-.2),agiz=.02,kizgin=.4),sol=(130,-60),sag=(228,-90),dirsek=(1,1),on={1:lambda k,u:tup(k,(26,-803),(440,-900),40)}); k.c.restore()
insan(k,'uykucu',690,2830,2.05,dict(yaw=-.25,sallan=.6,I=dict(goz=1.0,kas=1,agiz=.75,bakis=(-.5,.35),ter=.4),sol=(-60,480),sag=(60,480)))
z=[(560+(150 if i%2 else 230)*math.cos(math.pi*i/9),1075+(150 if i%2 else 230)*math.sin(math.pi*i/9)) for i in range(18)]
c=k.c; c.save(); c.translate(676,1092); c.scale(.46,.46); c.translate(-560,-1075); k.dol(z,'#ffe03a',ham=True); k.cizgi(z+[z[0]],20,.9,.9,ham=True); c.restore(); bezelye(k,676,1092,56); [k.cizgi([(560-60*i*0-90,1055+i*22-20),(560-190,1040+i*26-26)],13,.2,.6,c='#ffffff') for i in(0,1,2)] if 0 else None
Kagit._kalin=skia.Typeface.MakeFromFile(YER_+'/font/ekapak.ttf')
k.yaz('HUMAN',540,330,184,'#ffffff',40,ac=-3); k.yaz('ALARM CLOCK',540,490,118,'#ffe03a',34,ac=-3)
k.kaydet('uyandir/kapak.png'); cv2.imwrite('/tmp/a.jpg',cv2.resize(cv2.imread('uyandir/kapak.png'),(540,960)))
