import sesmotor as Q,numpy as np,math
from sesmotor import al,koy,dongu
Q.basla(17.4); st=lambda n:2**(n/12); B=math.pi/7.4; SB=(0,2.9,5.8,8.8,11.8)
nota=lambda t,n,g=.2:koy(al('tone-ding-high',0,st(n),0,.5),t,g,0,.15)
koy(dongu('WINDVege_LightWindTreesBirds_LOOP',17.4),0,.22,.1,.3)
[koy(al('SWSH_Swoosh_OS',i),t-.06,.22) for i,t in enumerate(SB[1:])]
# sozsuz neseli ezgi: her sahnede baska perde
E=[0,4,7,12,7,4,2,5,9,14,9,5]
for j,(a,b) in enumerate(zip(SB[:4],SB[1:])): [nota(t,E[i%12]+(0,2,-3,-7)[j]-5,.10 if j!=3 else .06) for i,t in enumerate(np.arange(a+.05,b-.15,B/2))]
isim=lambda t,n:[nota(t+.12+.07*i,7+3*i,.2) for i in range(n)]
isim(0,3); isim(2.9,4); isim(7.35,5); isim(9.7,3)
koy(al('TOONBoing_BounceCartoony_OS',0,1.1),.45,.45); koy(al('ANMLDog_DogBark_OS',0,1.35),1.15,.3); koy(al('ANMLDog_DogBark_OS',1,1.35),2.1,.25)
koy(al('UIMisc_BelltreeUp_OS',0),3.5,.2); koy(al('VOXLaff_Female02Laugh_OS',0,1.4),4.4,.22,0,.3); [koy(al('click-snap-medium',0,1.1),t,.2) for t in(3.8,4.1)]
koy(al('SWSH_Swoosh_OS',2,.7),6.0,.4); koy(al('VOXLaff_Female01Laugh_OS',0,1.42),6.1,.4,0,.3); koy(al('SWSH_Swoosh_OS',1,1.4),6.95,.3); koy(al('TOONBoing_BounceCartoony_OS',1,1.2),7.5,.5)
koy(al('TOONBoing_BounceCartoony_OS',0,.9),9.4,.85); koy(al('impact-light-firm',0,1.4),9.4,.25); koy(al('click-snap-medium',0,.8),10.3,.35)
M=[7,7,11,14,12,9,12,16,14,11,7,14,19]
for i,n in enumerate(M):
    t=11.82+i*B
    if t<17.1: nota(t,n,.26); nota(t+B/2,n-12+7*(i%2),.12); nota(t,-5 if i%4<2 else 0,.14); koy(al('click-snap-medium',0,.9),t+B/2,.2); koy(al('FEETHmn_ShoeDirtWalk_OS',i%4,.9),t,.2)
koy(al('VOXLaff_Female01Laugh_OS',1,1.4),12.4,.3); koy(al('VOXLaff_Female02Laugh_OS',1,1.3),14.2,.26); koy(al('UIMisc_BelltreeUp_OS',0),11.85,.2); koy(al('ANMLDog_DogBark_OS',0,1.35),15.4,.26)
Q.bitir('leo/son2.wav',-15)
