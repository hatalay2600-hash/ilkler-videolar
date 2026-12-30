from ortak_ses import *; import film_dikis as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
RT='room-tone-ambience-medium-control-low-hu-144046'
for i in(0,4,5,11): oda(SB,i,RT,.30)
oda(SB,0,'clock-ticking-237210',.08)
oda(SB,1,'crowd-cheering-365132',.18,.8); oda(SB,2,'crowd-cheering-365132',.12,.7)
oda(SB,3,RT,.25); oda(SB,6,'ocean-waves-531015',.30); oda(SB,7,'citystreet3-36734',.25); oda(SB,8,'citystreet3-36734',.22)
oda(SB,9,'college-hallway-ambience-274213',.22); oda(SB,10,'people-talking-at-cafe-ambience-482990',.15); oda(SB,12,RT,.25); oda(SB,13,RT,.25)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:-1])]
[koy(al('METLImpt_MetalHitSurface_OS',i%2,1.6,0,.2),.2+.17*i,.05) for i in range(int(T[1]/.17))]
adim(T[1],T[2]-T[1],.3,.14,'FEETHmn_ShoeWoodRun_OS'); koy(al('door-knocking-angry-194365'),T[1]+.05,.2)
[koy(al(['GLASBrk_WindowPaneSmallBreak_OS','WOODImpt_LargeWoodDrop_OS','METLImpt_MetalObjDrop_OS'][i%3],0,.9),T[2]+.1+.32*i,.30) for i in range(int((T[3]-T[2])/.32))]
[koy(al('coins-kenney',0,1+.1*i),T[3]+.3+.5*i,.18) for i in range(3)]
koy(al('page-turn-kenney'),T[4]+.4,.3); koy(al('door-closes-kenney'),T[5]+.6,.2); koy(al('05-horn-461679',0,1,0,1.5),T[6]+.3,.10)
koy(al('METLImpt_HammerAnvil_OS',0,1.4),T[9]+.4,.3); koy(al('METLImpt_HammerAnvil_OS',0,1.4),T[9]+1.4,.3)
[koy(al('coins-kenney',0,1+.05*(i%4)),T[11]+.3+.55*i,.16) for i in range(int((T[12]-T[11])/.55))]
koy(al('coins-kenney',0,.8),T[10]+1.,.3); koy(al('crowd-cheering-365132',0,1,0,2.),T[12]+.2,.12,.1,.4)
bitir(ad)
