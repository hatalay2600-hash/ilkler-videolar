from ortak_ses import *; import film_posta as F
SB=kur(F,F.SB); b=F.bs; T=SB; W=lambda ad,t,g,**p:koy(al(ad,**p),t,g)
for i in(0,1,3,5,6,7,10,16,17): oda(SB,i,'CRWDConv_Restaurant_LOOP',.13)
for i in(2,4,9,15): oda(SB,i,'AMBHome_RoomTone_LOOP',.25)
oda(SB,8,'WINDVege_LightWindTreesBirds_LOOP',.35); oda(SB,14,'WINDVege_LightWindTreesBirds_LOOP',.3)
for i in(11,12,13): oda(SB,i,'MACHMisc_MachineHum_LOOP',.25,.7,700)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.2) for i,t in enumerate(SB[1:-1])]
koy(al('impact-light-firm',0,.7),.62,.8); koy(al('foley-paper-touch',0,1),.63,.5); koy(al('VOXLaff_Female01Laugh_OS',0,1.45,0,.7),1.3,.14,0,.3)
[(koy(al('foley-paper-touch',0,1+.1*i),T[1]+z,.6),sna(T[1]+z,.25,.8+.1*i)) for i,z in enumerate((.05,.38,.78))]; koy(al('tone-ding-high'),b('Fifty-three'),.2)
koy(al('foley-paper-slide'),T[2]+.05,.5); [sna(t,.3) for t in(b('Her grandma')-.1,b('Her grandma')+.2)]; [koy(al('writing-pencil-tick',0,1),b('Her grandma')+.5+.16*i,.3) for i in range(9)]
sna(T[3]+.05,.3,.8); koy(al('CLOTHMvmt_ClothingMovement_OS',0),T[3]+.45,.35); koy(al('UIAlert_WoodError_OS',0),T[3]+.6,.3)
koy(al('TOONBoing_BounceCartoony_OS',0,1.1),T[4]+.08,.35); [sna(T[4]+z,.3,1+.2*i) for i,z in enumerate((.1,.35,.6))]; koy(al('MUSCStngr_BanjoHumorous_OS',0),T[4]+.05,.13,0,.5)
koy(al('foley-wood-touch',0,.8),T[5]+.12,.5); sna(b('fifty')); koy(al('mechanical-latch-heavy'),b('ship'),.25)
a=b('forty-eight'); [koy(al('data-tick',0,1.2),T[6]+.1+.06*i,.28) for i in range(int((a-T[6])/.06))]; koy(al('mechanical-latch-heavy',0,.8),T[6]+.05,.3); koy(al('tone-ding-high'),a+.05,.4)
koy(al('BIRDFowl_Chicken_OS',0),T[7]+.1,.55); koy(al('METLFric_ScratchCreepy_OS',0,2,0,.1),T[7]+.2,.05); sna(T[7]+.95)
koy(al('VOXLaff_Female02Laugh_OS',0,1.7,0,.6),b('mailed'),.14,0,.2); koy(al('CLOTHMvmt_ClothingMovement_OS',1),b('mailed')-.2,.3); sna(b('Ohio')-.1)
adim(T[9],T[10]-T[9],.31,.18,'FEETHmn_ShoeWoodWalk_OS'); koy(al('OBJCoin_CoinDrop_OS',0,1,0,.6),b('fifty',1) if 0 else T[9]+.9,.25); sna(T[9]+.35)
t=T[10]+.72; koy(al('PAPRHndl_PaperCrumple_OS',0,.8),t,.8); koy(al('impact-light-firm',0,.6),t,.7); koy(al('FEETHmn_ShoeWoodLand_OS',0),t,.5); koy(al('UIAlert_WoodError_OS',0),t+.7,.2)
koy(al('TRNElec_TrainPassby_OS',0,.8,0,2.),T[11]-.1,.35,.2,.5); [koy(al('SWSH_Swoosh_OS',i%4,.6),T[11]+.1+.17*i,.12) for i in range(8)]; [koy(alcak(dongu('time-alarm',.02),400),T[11],0)]
for i in range(int((T[14]-T[11])/.32)): koy(al('mechanical-latch-heavy',0,.9 if i%2 else .75),T[11]+.05+.32*i,.10)
[koy(al('foley-paper-touch',i%1,1+.1*(i%3)),T[13]+.12+.2*i,.35) for i in range(4)]; koy(al('foley-paper-slide',0,1.1),T[12]+.3,.35)
t=T[14]+.45; [koy(al('foley-wood-touch',0,.75),t+z,.95) for z in(0,.2,.4,.75,.95)]
koy(al('DOORWood_FrontDoorOpen_OS',0),T[15]-.12,.6); koy(al('VOXLaff_Female01Laugh_OS',0,1.4),T[15]+.35,.16,0,.3); koy(al('UIMisc_BelltreeUp_OS',0),T[15]+.2,.16); koy(al('MUSCStngr_AcousticGuitarPositive_OS',0),T[15]+.1,.13,0,.4)
t=b('No people.'); koy(al('impact-light-firm',0,.5),t,.9); koy(al('foley-paper-slide',0,.8),t-.4,.4); koy(al('writing-marker-tick',0,.8),t+.08,.4)
for i in range(3): koy(dongu('phone-vibrate-table',T[18]-T[17],1.7+.25*i),T[17]+.02*i,.16,.05,.1)
koy(al('WOODFric_CreaksCreepy_OS',0,1.4,0,.5),T[17]+.2,.1)
bitir('posta')
