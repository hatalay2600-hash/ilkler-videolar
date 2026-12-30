import sys; sys.argv=['x','yok']
import film_ciftlik as FC, cv2
from film_ciftlik import *
FC.A.KW=[]
def kapak(k,t,L):
    kamA(k,1.0,W/2,1600,1440); fon(k,'kapak',lambda q_:burst(q_,'#9be86a','#c6f28e',W/2,700,30))
    k.c.save(); k.c.translate(W/2,1700); k.c.scale(1,.25); [k.c.drawCircle(0,0,r_,k.boya(c1)) for r_,c1 in((1700,k.mur),(1680,'#f2c98a'),(1300,'#ffe3a6'))]; k.c.restore()
    inek(k,-120,2050,1.55,dict(egik=-8,I=dict(gul=1,agiz=.75,bakis=(.6,-.1))),.3)
    domuz(k,2450,1880,1.0,dict(yon=-1,camur=.6,egik=8,I=dict(gul=1,agiz=.6,bakis=(-.7,-.1))),.3)
    tavuk(k,1760,1080,.85,dict(yon=-1,kanat=1,zip=0,I=dict(saskin=1,agiz=.6)),.3)
    leo(k,1180,1830,1.6,.3,999,yaw=.15,sol=(-300,-150),sag=(300,-170),dirsek=(1,-1),zip=0,I=dict(gul=1,agiz=.9,kas=.8,bakis=(0,-.2)))
    kopek(k,1660,1820,1.25,.3,999,camur=True,zip=30,kulak=1,I=dict(mutlu=1,dil=1.4))
    for i,(s,x,c1,a) in enumerate((('MOO!',780,'#ffffff',-8),('BAA!',1330,'#ff8ab8',4),('OINK!',1900,'#ffe03a',-5))): k.yaz(s,x,470+30*(i%2),200,c1,40,ac=a,font='rom')
SB=[(kapak,0)]
cv2.imwrite('ciftlik/kapak.png',FC.dizi(SB,0.0))
