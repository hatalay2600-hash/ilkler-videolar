import sys; sys.argv=['x']
from paten import *; import paten
O='/home/claude/paten/'
t=bul('Kemik Patenci'); t['esya']=[('buyukkemik','R')]; k,_=portre(t,120,100,False,1,-6); P=rahat(k)
elle(k,P,'R',2.55,.35,1.5,(1,-.7,-.2),(-.1,1,.25),(.75,.25,.35),.95); elle(k,P,'L',2.6,.7,1.5,(1,-.8,-.2),(.25,1,.35),(-.6,.1,.6),.03)
P['head']=[('z',5),('x',-3)]; k.koy(don=-6,P=P,yuz={},bak=(0,0),kay=0)
from tip3 import kam
ust=(k.uz([0,1.0,0])[1]*k.HH+k.C0[1]-k.yer)*.1; kam((0,-5,ust-.18),(0,0,ust-.22),5*36/.86)
cv2.imwrite(O+'kp_adam.png',cila(k,dict(gul=.9,dis=1,ac=.75,acik=.9,kkalk=1.),(6,0),1200,1200))
t=bul('Kemik Patenci'); t['esya']=[('kemik','L')]; k,_=portre(t,120,100,True,1,72); P=rahat(k); bacak(P,'L',-30,6,3,8); bacak(P,'R',34,30,3)
f=None; k.koy(don=72,P=P,yuz={},bak=(0,0),kay=.05); kam((0,-14,.42),(.42,0,.42),14*36/.95); cv2.imwrite(O+'kp_ayak.png',cila(k,{},(0,0),1300,1300))
