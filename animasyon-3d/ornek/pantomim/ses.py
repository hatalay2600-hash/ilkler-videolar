import sys; sys.argv=['x']
from sesmotor import *
import sesmotor
import numpy as np
SURE=16.9; DAL=eval(__import__('re').search(r'DAL=(\(.*?\))',open('/home/claude/kayik/deneme.py').read()).group(1)); basla(SURE)
exec(open('/home/claude/toon/deneme.py').read().split('kk=lambda')[1].join(['kk=lambda','']).split('def yum')[0].strip()) if 0 else None
hz=lambda t:float(np.interp(t,(0,1.25,1.7,2.4,3.3,3.62,3.95,4.3,4.75,5.15,99),(0,0,70,210,400,400,60,400,380,0,0)))
koy(alcak(dongu('RAINVege_ForestRain_LOOP',SURE,.6),600),0,.10,.1,.3); koy(dongu('AMBForst_ForestBirds',SURE),0,.09,.1,.4)
koy(al('WOODFric_CreaksCreepy',0,.9,0,1.),1.15,.30,.05,.3); koy(al('WOODFric_CreaksCreepy',1,1.2,0,.7),5.05,.26,.05,.2)
t=1.5; k=0; ph=0.
for n in range(int(1.4*240),int(5.15*240)):
    ph+=hz(n/240)/240
    if ph>58: ph=0; koy(al('foley-wood-touch',0,.75+.1*(k%2)),n/240,.42,0,.05); koy(al('FEETHmn_ShoeMetalWalk',k%3,1.1,0,.15),n/240,.20,0,.06); k+=1
koy(alcak(dongu('RAINVege_ForestRain_LOOP',2.9,1.3),2400),2.2,.22,.8,.5)
[koy(al('swish-soft',0,1.+.1*i),3.5+i*.27,.18) for i in range(6)]; [koy(al('swish-soft',0,1.5),5.1+i*.24,.12) for i in range(3)]
koy(al('CLOTHMvmt_ClothingMovement',0,1.6,0,.25),6.62,.5); koy(al('CLOTHMvmt_ClothingMovement',0,1.75,0,.25),6.95,.5); koy(al('foley-wood-touch',0,1.8),7.45,.22)
koy(al('swish-soft',0,.8),7.72,.3); koy(al('foley-wood-touch',0,1.),8.06,.4); koy(al('BIRDFowl_Duck',0),8.22,.42); koy(al('WOODFric_CreaksCreepy',2,.8,0,.7),8.65,.34,.05,.2)
[koy(al('foley-wood-touch',0,.75+.1*(i%2)),8.78+i*.155,.42,0,.05) for i in range(8)]; [koy(al('swish-soft',0,1.+.1*(i%4)),8.8+i*.25,.2) for i in range(5)]
koy(alcak(dongu('RAINVege_ForestRain_LOOP',1.5,1.3),2400),8.7,.22,.4,.4)
koy(al('WHSH_WhooshMedium',0,1.1),9.98,.34); koy(al('impact-deep-soft',0,1.),10.32,.8); koy(al('foley-wood-touch',0,.6),10.33,.6); koy(al('BIRDFowl_Duck',0,1.15),10.42,.4)
koy(al('WOODFric_CreaksCreepy',0,.8,0,1.),10.9,.36,.05,.3)
su_=[a for a in('WATRSplsh_WaterSplash','WATRSplsh','WATRMvmt','WATR') if bul(a)]
koy(al(su_[0],0),DAL[0]-.02,1.); koy(al('WATRBubl_WaterBubbles',0,.9),DAL[0]+.3,.45); koy(al(su_[0],0,1.2),DAL[1]-.02,.7); koy(al('swish-soft',0,.9),13.26,.25)
koy(al('WATRBubl_WaterBubbles',0,1.4),13.86,.4); koy(al('foley-wood-touch',0,1.4),13.78,.25); koy(al('WOODFric_CreaksCreepy',1,.9,0,.8),15.0,.3,.05,.2)
koy(al(su_[0],0,.95),DAL[2]-.02,.9); koy(al('WATRBubl_WaterBubbles',0,.8),DAL[2]+.35,.4); koy(al('BIRDFowl_Duck',0,1.1),16.25,.4)
bitir()