import sys; sys.argv=['x']
from kayik import *
t=bul('Kayıkçı Kadın'); t['esya']=[('kurek','R')]; k,_=portre(t,120,100,True,1,12); P=rahat(k); [bacak(P,q,-84,34,9) for q in'LR']
u=(.80,.62,.1); elle(k,P,'R',2.2,2.5,2.2,(1,-.6,-.3),(.1,.3,1),(-u[0],-u[1],u[2]),.95); elle(k,P,'L',2.5,-.9,1.6,(1,-.4,-.1),(.1,1,.3),(-1,0,.3),.95)
P['head']=[('z',-5),('x',-3)]; k.koy(don=12,P=P,yuz={},bak=(0,0),kay=0); kam((0,-14,1.15),(0,0,1.12),14*36/1.25)
cv2.imwrite('/home/claude/kayik/kp_kadin.png',cila(k,dict(gul=1.1,dis=1,ac=.85,acik=.7,kkalk=1.),(0,0),1200,1200))
