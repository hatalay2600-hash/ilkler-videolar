from ortak_ses import *; import film_romaen as F
SB=kur(F,F.SB); b=F.bs; T=SB
for i in(0,2,8,9): oda(SB,i,'AMBHome_RoomTone_LOOP',.25)
for i in(3,4,14): oda(SB,i,'CRWDConv_Restaurant_LOOP',.20); oda(SB,i,'AMBForst_ForestBirds_OS',.08) if 0 else None
for i in(1,5,7,12,13): oda(SB,i,'AMBHome_RoomTone_LOOP',.2)
oda(SB,6,'AMBForst_Night_LOOP',.25); oda(SB,10,'AMBHome_RoomTone_LOOP',.3); oda(SB,11,'AMBHome_RoomTone_LOOP',.3)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.2) for i,t in enumerate(SB[1:-1])]
sl=lambda t0,t1,g:[koy(al('WATRLap_WaterLapping_LOOP',0,1.2+.1*(i%3),.25*(i%3),.18),t,g,.01,.06) for i,t in enumerate(np.arange(t0,t1,.208))]
sl(0,T[1],.34); sna(.15); koy(al('GORESqsh_BloodSquishSlimy_OS',0,1.4,0,.2),.95,.12)
koy(al('TOONBoing_BounceCartoony_OS',0),T[1]+.55,.25); koy(al('CLOTHMvmt_ClothingMovement_OS',0),T[1]+.1,.3)
koy(al('WATRBubl_WaterBubbles_LOOP',0,1.2,0,1.2),T[2]+.1,.14,.05,.3); sna(T[2]+.12); t=b('laundrymen'); [koy(al('METLFric_ScratchCreepy_OS',0,1.8,0,.12),t+.35+.14*i,.14) for i in(0,1)]; koy(al('impact-light-firm',0,1.2),t+.45,.3)
t=b('jar'); koy(al('VOXEfrt_Male02Effort_OS',0),T[3]+.15,.14); koy(al('impact-light-firm',0,.5),t,.9); koy(al('CERMImpt_CeramicSmallImpact_OS',0,.5),t,.4)
koy(al('WATRPlmb_FaucetWaterRun_LOOP',0,1.25,0,1.6),T[4]+.25,.30,.1,.2)
[koy(al('OBJCoin_CoinDrop_OS',0,1+.1*i,0,.5),T[5]+.2+.45*i,.16) for i in range(5)]; [sna(T[5]+z,.3,1+.2*i) for i,z in enumerate((.05,.35))]
adim(T[6],T[7]-T[6],.31,.22); koy(al('WOODFric_CreaksCreepy_OS',0,1.2,0,1.2),T[6]+.3,.12); sl(T[6]+.2,T[7],.08); koy(al('UIAlert_CasualPopsError_OS',0),T[6]+1.,.16)
koy(al('WATRBubl_WaterBubbles_LOOP',0,.9,0,2.),T[7],.22,.1,.3); [sna(T[7]+.25+.2*i,.3,1.1+.15*i) for i in range(3)]; t=b('grease.'); [(koy(al('FGHTImpt_PunchRegular_OS',i%2,1.2),t+.1*i,.36),koy(al('GORESqsh_BloodSquishSlimy_OS',i%2,1.6,0,.15),t+.02+.1*i,.16)) for i in range(4)]
koy(al('SWSH_Swoosh_OS',1),T[8]+.05,.3); sl(T[8]+.3,T[9],.42); koy(al('VOXLaff_Male02Laugh_OS',0),T[8]+.9,.09)
koy(al('WATRFall_Waterfall_LOOP',0,1.1,0,2.2),T[9],.30,.05,.3); koy(al('shimmer-short-bright'),b('Bright'),.4); koy(al('UIMisc_BelltreeUp_OS',0),b('Bright')-.1,.12)
koy(al('MUSCStngr_VictoryOrchestral_OS',0),T[10]+.05,.14,0,.6); t=b('taxed'); [koy(al('OBJCoin_CoinDrop_OS',0,1+.08*(i%4),0,.4),t+.2*i,.18) for i in range(8)]; koy(al('mechanical-latch-heavy'),t,.25)
sna(T[11]+.1); koy(al('impact-light-firm',0,.9),b('disgusting.'),.35); koy(al('VOXEfrt_Male01Effort_OS',0),b('disgusting.')+.05,.12)
koy(al('OBJCoin_CoinDrop_OS',0,.8,0,.8),T[12]+.4,.22); t=b('Does it'); [koy(al('HMNBrth_MaleBreathing_OS',0,1.7,0,.16),t+.1+.24*i,.30) for i in range(3)]; sna(t)
koy(al('tone-ding-high'),T[13]+.05,.35); koy(al('MUSCStngr_AcousticGuitarPositive_OS',0),T[13]+.1,.14,0,.4)
koy(al('CLOTHMvmt_ClothingMovement_OS',1),T[14]+.2,.25); t=b('sniff'); [koy(al('HMNBrth_MaleBreathing_OS',0,1.6,0,.18),t+.26*i,.30) for i in range(3)]
bitir('romaen')
