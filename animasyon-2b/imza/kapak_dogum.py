import sys; sys.argv=['x','yok']
import film_dogum as FD, cv2
from film_dogum import *
FD.A.KW=[]
def kapak(k,t,L,Ta=999):
    kamA(k,1.0,W/2,1600,1440); fon(k,'kapakd',lambda q_:isin(q_,W/2,900,'#c9a2ff','#a57bff',30,'#ffffff',1400))
    zemin_halka(k,'#fff3b8','#ff9fc4'); kon(k,.7,30)
    pasta(k,520,1700,1.05,.3,3,1)
    for i,(h,x,y,a) in enumerate((('C',180,1120,-12),('A',380,1010,8),('K',2440,980,-8),('E',2560,1260,12))): harf(k,h,x,y,.55,dict(egik=a,kol=1,I=dict(mutlu=1)),.3)
    gk(k,1330,1790,260); biscuit(k,1330,1830,1.6,dict(poz='otur',kulak=.9,I=dict(mutlu=1,dil=1.5)),.3); sapka(k,1330+110,1830-640,1.15,16,'#7fe0ff','#ff5c8a')
    leo(k,2020,1800,1.25,.3,999,yaw=-.3,sol=(-290,-160),sag=(290,-170),I=dict(gul=1,agiz=.9,mutlu=0)); sapka(k,2032,1800-812,.8,-8,'#ff5c4a','#ffe03a')
    for s,x,y,b,c1,a in(('HAPPY BIRTHDAY,',W/2,540,165,'#ffe03a',-3),('BISCUIT!',W/2,750,215,'#ffffff',2)): k.yaz(s,x,y,b,c1,44,ac=a)
SB=[((lambda f:lambda k,t,L:f(k,t,L))(kapak),0)]
cv2.imwrite('dogum/kapak.png',FD.dizi(SB,0.0))
