from ortak_ses import *; import film_hannibal as F
SB=kur(F,F.SB); B=F.B; T=SB; ad=F.A.d
W1,W2='winter-wind-01c-117513','wind-artic-cold-117136'; FIRE='1103campfire1-62487'
for i in(0,1,4,5,6,7,9,10,11,15,17): oda(SB,i,W1 if i%2 else W2,.30)
for i in(2,3): oda(SB,i,'WATRWave_OceanWaves_LOOP',.25)
oda(SB,8,FIRE,.35); oda(SB,8,W2,.15); oda(SB,10,FIRE,.25); oda(SB,12,'WINDVege_LightWindTreesBirds_LOOP',.3); oda(SB,16,'WINDVege_LightWindTreesBirds_LOOP',.3)
oda(SB,13,W2,.12); oda(SB,14,'AMBHome_RoomTone_LOOP',.3)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:-1])]
adim(0,T[2],.42,.10,'FEETHmn_ShoeSnowWalk_OS'); adim(T[5],T[6]-T[5],.5,.12,'FEETHmn_ShoeSnowWalk_OS'); adim(T[17],T[18]-T[17],.45,.12,'FEETHmn_ShoeSnowWalk_OS')
[koy(al('WOODImpt_LargeWoodDrop_OS',i%2,.6),T[6]+.4+.6*i,.35) for i in range(3)]
koy(al('ANMLHors_HorseNeigh_OS',0),T[7]+.1,.22); koy(al('FEETHmn_ShoeDirtLand_OS',0,.8),T[7]+.9,.3)
koy(al('FGHTImpt_PunchHardest_OS',0,.6),T[9]+.15,.3)
t=B('sirke') if F.TR else B('vinegar'); koy(al('WATRFlow_CreekInWoods_LOOP',0,1.3,0,1.2),t,.18,.1,.3)
[koy(al('METLImpt_HammerAnvil_OS',i%2,.7),T[11]+.25+.38*i,.22) for i in range(4)]; koy(al('GOREBone_SkullCracking_OS',0,.6),T[11]+1.3,.18)
koy(al('UIClick_KeyboardTyping_OS',0),T[14]+.3,.15)
bitir(ad)
