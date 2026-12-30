from ortak_ses import *; import film_dr7 as F
SB=kur(F,F.SB); w=F.w; T=SB; ka=lambda a,i=0,h=1.,ss=0,t=None:al(a,i,h,ss,t)
for i in range(24): oda(SB,i,'WINDVege_LightWindTreesBirds_LOOP' if i in(4,17,18,20,21,23) else 'AMBHome_RoomTone_LOOP',.2)
[koy(ka('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:-1])]
adim(0,.5,.16,.25,'FEETHmn_ShoeConcreteRun_OS'); [koy(ka('DOORHdwr_FrontDoorKnob_OS',0,1+.05*i,0,.5),.6+.42*i,.32) for i in range(6)]
koy(ka('METLFric_ScratchCreepy_OS',0,1.2,0,.4),T[1]+.3,.12); koy(ka('MECHLock_DoorLockKey_OS',0),T[1]+.55,.5); koy(ka('CHAINMvmt_ChainsCreepy_OS',1,1.5,0,.8),w(20),.18); koy(ka('shimmer-short-soft'),T[2]+.05,.2)
koy(ka('foley-paper-slide'),T[3],.25); koy(ka('WATRLap_WaterLapping_LOOP',0,1,0,2.4),T[3]+.2,.16,.2,.3)
[koy(ka('FEETHmn_ShoeDirtWalk_OS',i%5),T[4]+.2+.42*i,.24) for i in range(4)]; adim(T[5],.8,.35,.22,'FEETHmn_ShoeWoodWalk_OS'); sna(w(46)); koy(ka('WOODFric_CreaksCreepy_OS',1,1,0,1),T[5]+.9,.12)
adim(T[6],T[7]-T[6],.24,.28,'FEETHmn_ShoeConcreteWalk_OS'); adim(T[7],T[8]-T[7],.36,.24,'FEETHmn_ShoeConcreteWalk_OS'); koy(ka('WATRPlmb_FaucetDrip',0,1,0,1.5) if Q.bul('WATRPlmb_FaucetDrip') else ka('click-tap-soft'),T[7]+.45,.2)
koy(ka('impact-medium-soft',0,.8),T[8]+.1,.3); [koy(ka('impact-light-firm',0,1.5+.05*i),w(64)+.18+.09*i,.2) for i in range(6)]
koy(ka('WOODFric_CreaksCreepyReverb_OS',0,1,0,1.6),T[9]+.3,.32); koy(ka('bass-rumble-medium'),T[10],.28); koy(ka('shimmer-medium-soft'),w(82)-.5,.2)
koy(ka('CLOTHMvmt_ClothingMovement_OS',0),T[11]+.1,.3); koy(ka('CLOTHMvmt_ClothingMovement_OS',1),T[11]+.9,.3); sna(w(88)); koy(ka('bass-rumble-long',0,1,0,1.8),T[12]+.4,.35,.2,.2)
koy(ka('METLFric_ScratchCreepy_OS',0,1.4,0,.3),T[13]+.1,.14); koy(ka('SWSH_Swoosh_OS',0,.8),w(100)-.15,.55); koy(ka('cinematic-drum-big'),w(104),.45)
koy(ka('mechanical-latch-heavy',0,1.2),w(112),.45); koy(ka('impact-light-firm',0,1.3),w(112),.4); t=w(115)+.15; koy(ka('cinematic-slam-big'),t,.4); koy(ka('impact-medium-soft',0,.6),t,.6)
koy(ka('WOODFric_CreaksCreepy_OS',0,1.3,0,1.6),T[17]+.2,.22); [koy(ka('impact-light-soft',0,.8+.05*(i%2)),T[17]+.2+.22*i,.13) for i in range(12)]; koy(ka('SWSH_Swoosh_OS',3,2.),w(119),.5); koy(ka('click-snap-medium',0,.9),w(119)+.08,.5)
adim(T[18],T[19]-T[18],.34,.26); koy(ka('WOODFric_CreaksCreepy_OS',1,1.1,0,1.4),T[18]+.5,.16); sna(w(127)); koy(ka('WOODFric_CreaksCreepyReverb_OS',1,1,0,1.2),T[19]+.2,.2); [sna(w(142)-.5+.18*i,.24,.9+.1*i) for i in range(3)]
koy(ka('WINDVege_LightWindTreesBirds_LOOP',0,.8,0,1.3),T[20],.3,.1,.2); [koy(ka('FEETHmn_ShoeDirtWalk_OS',i%5),T[21]+.2+.4*i,.24) for i in range(6)]; sna(T[22]+.05); koy(ka('impact-light-soft'),T[22]+.05,.3); koy(ka('pop-large-in'),T[23]+.1,.3)
bitir('dr7')
