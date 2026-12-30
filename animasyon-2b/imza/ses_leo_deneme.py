import sesmotor as Q,numpy as np,math,subprocess
from sesmotor import al,koy
Q.basla(11.); st=lambda n:2**(n/12); B=math.pi/7.4
def nota(t,n,g=.2): koy(al('tone-ding-high',0,st(n),0,.5),t,g,0,.15)
[koy(al('FEETHmn_ShoeDirtWalk_OS',i%4,1.25),t,.16) for i,t in enumerate(np.arange(.08,1.75,.147))]
[koy(al('TOONBoing_BounceCartoony_OS',i%4,1.2),t,.14) for i,t in enumerate((.68,1.36))]
koy(al('ANMLDog_DogBark_OS',0,1.3),.9,.30); koy(al('ANMLDog_DogBark_OS',1,1.3),2.05,.28)
[nota(t,n,.10) for t,n in zip(np.arange(0,2.5,.2122),(-5,-1,2,7,2,-1,-5,-1,2,7,11,7))]
koy(al('SWSH_Swoosh_OS',1),2.62,.25); koy(al('SWSH_Swoosh_OS',2,1.4),2.95,.2); koy(al('TOONBoing_BounceCartoony_OS',0),3.2,.85); koy(al('UIMisc_BelltreeUp_OS',0),3.28,.2); koy(al('ANMLDog_DogBark_OS',0,1.4),4.1,.32)
koy(al('SWSH_Swoosh_OS',0),4.92,.22); koy(al('VOXLaff_Female01Laugh_OS',0,1.42),5.05,.5); koy(al('VOXLaff_Female02Laugh_OS',1,1.0),6.1,.3); koy(al('SWSH_Swoosh_OS',3),7.3,.25)
M=[(0,7),(1,7),(2,11),(3,14),(4,12),(5,9),(6,12),(7,16),(8,14)]
[ (nota(7.42+i*B,n,.26),nota(7.42+i*B+B/2,n-12+7*(i%2),.12),nota(7.42+i*B,-5 if i%4<2 else 0,.14)) for i,n in M if 7.42+i*B<10.8]
[koy(al('snap-soft' if False else 'click-snap-medium',0,.9),7.42+B*i,.22) for i in range(8)]
koy(al('VOXLaff_Female01Laugh_OS',1,1.4),8.6,.28); koy(al('UIMisc_BelltreeUp_OS',0),10.1,.16)
Q.bitir('leo/son.wav',-15)
