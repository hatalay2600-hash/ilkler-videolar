import sys; sys.argv=['x']
from film import C,T0,SURE
from sesmotor import *
import sesmotor
basla(SURE); T={c[0]:t for c,t in zip(C,T0)}
koy(dongu('WATRLap_WaterLapping',SURE),0,.24,.02,.02); koy(dongu('AMBForst_Forest_LOOP',SURE),0,.13,.02,.02); [koy(al('AMBForst_ForestBirds',i%3),t,.12,.1,.4) for i,t in enumerate((.3,9.5,20.5))]
t=T['cagir']; koy(al('VOXEfrt_Female01Effort'),t+.25,.26); t=T['cocuk']; koy(al('VOXLaff_Female02Laugh',1,1.28),t+.05,.26)
t=T['su']; koy(al('BOATRow_RowboatOarRowing',0),t,.55); koy(al('HMNBrth_FemaleBreathing',0,1.1,0,1.5),t+.3,.45,0,.3); koy(al('BOATRow_RowboatOarRowing',2,1.2),t+.9,.3)
t=T['kutuk']; koy(al('BIRDFowl_Duck'),t+.55,.42); koy(alcak(dongu('WATRFlow_CreekInWoods',2.3),2500),t,.20,.3,.3); koy(al('WOODFric_CreaksCreepy',0,1,0,1.6),t+.2,.10,.2,.4)
t=T['fikir']; koy(al('tone-ding-high'),t+.98,.30); koy(al('CLOTHMvmt_ClothingMovement',0),t+.8,.22)
t=T['otur']; [koy(al('WOODFric_CreaksCreepy',i%2,1.2,.1,.6),t+.1+.45*i,.22,.03,.1) for i in range(3)]; [koy(al('BOATRow_RowboatOarRowing',i,1.1,0,.6),t+.05+.5*i,.32,0,.2) for i in range(3)]; koy(al('VOXFem_Female01Hurt',2,1.05),t+1.42,.30); koy(al('props-splash'),t+1.76,.95); koy(al('impact-deep-soft'),t+1.76,.35); koy(al('WATRBubl_WaterBubbles',0,1,0,.8),t+1.95,.32,.05,.3); koy(al('BIRDFowl_Duck',0,1.12),t+2.15,.36,pan=-.4)
for sh,n in(('yont1',2),('yont2',2),('yont3',2)):
    for i in range(n+1):
        z=(i*12+5)/12
        if z<dict(C)[sh]-.1: koy(al('foley-wood-touch',0,.7),T[sh]+z,.55); koy(al('impact-light-firm'),T[sh]+z,.42); koy(al('WOODImpt_LargeWoodDrop',0,1.7,0,.35),T[sh]+z,.30,0,.2); koy(al('swish-soft'),T[sh]+z-.16,.2)
koy(al('BIRDFowl_Duck',0,.95),T['yont3']+1.0,.26,pan=-.3)
t=T['indir']; koy(al('WOODFric_LargeWoodMetalDrag',0,1.1,0,.7),t,.36,.03,.15); koy(al('props-splash',0,.8),t+.55,.7); koy(al('WOODFric_CreaksCreepy',1,1.1,0,.7),t+.8,.14,.05,.2)
for sh in('cek','don'):
    for i,z in enumerate(np.arange(.12,dict(C)[sh]-.3,16/14)): koy(al('BOATRow_RowboatOarRowing',i%5),T[sh]+z,.62)
    koy(alcak(dongu('WATRFlow_CreekInWoods',dict(C)[sh]),2200),T[sh],.22,.2,.2)
koy(al('VOXLaff_Female01Laugh',1),T['cek']+1.5,.20); koy(al('VOXLaff_Female02Laugh',0,1.28),T['don']+.4,.26); koy(al('BIRDFowl_Duck'),T['don']+1.9,.28)
t=T['bugun']; koy(al('WHSH_WhooshMedium',0),t-.18,.36); koy(alcak(dongu('WATRFlow_CreekInWoods',3.6),2600),t,.28,.05,.05); [koy(al('BOATRow_RowboatOarRowing',i%5,1.25),t+z,.50,pan=(-.3,.3)[i%2]) for i,z in enumerate(np.arange(.1,3.2,8/15))]; koy(al('VOXLaff_Female01Laugh',2),t+1.0,.22); koy(al('VOXLaff_Female02Laugh',2,1.28),t+1.6,.22); koy(al('BIRDFowl_Duck',0,1.05),t+2.75,.34,pan=-.3)
bitir(); print(SURE)
