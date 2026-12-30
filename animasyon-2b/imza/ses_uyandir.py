from ortak_ses import *; import film_uyandir as F
SB=kur(F,F.SB); T=SB; W=lambda ad,t,g,**p:koy(al(ad,**p),t,g)
for i in(0,2,3,4,5): oda(SB,i,'AMBForst_Night_LOOP',.30)
oda(SB,1,'AMBHome_RoomTone_LOOP',.30); oda(SB,6,'CRWDConv_Restaurant_LOOP',.30); oda(SB,7,'WINDVege_LightWindTreesBirds_LOOP',.35); oda(SB,8,'CRWDConv_Restaurant_LOOP',.16); oda(SB,9,'AMBHome_RoomTone_LOOP',.25); oda(SB,10,'AMBHome_RoomTone_LOOP',.25)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.2) for i,t in enumerate(SB[1:-1])]
hor=lambda t,g=.30:koy(al('HMNBrth_MaleBreathing_OS',0,.62,0,.9),t,g,.05,.2)
tok=lambda t,h=1.3,g=.6:(koy(al('foley-glass-touch',0,h),t,g),koy(al('notification-failure-knock',0,h*1.2,0,.12),t,g*.5))
puff=lambda t:(koy(al('SWSH_Swoosh_OS',2,1.9),t,.42),koy(al('HMNBrth_FemaleBreathing_OS',0,1.8,0,.25),t,.3))
koy(al('HMNBrth_FemaleBreathing_OS',0,1.1,0,.6),.3,.4,.05,.1); puff(.95)
t=T[1]; hor(t-.0,.35); tok(t+.22); koy(al('TOONBoing_BounceCartoony_OS',0,1.6),t+.62,.4); koy(al('VOXScrm_MaleScream_OS',0,1.25,0,.8),t+.68,.24,0,.3)
t=T[2]; koy(al('DOORHdwr_GlassDoorKnob_OS',0,1.1),t,.35); koy(al('OBJCoin_CoinDrop_OS',0,1.1,0,.8),t+1.08,.6); koy(al('VOXLaff_Female01Laugh_OS',0,1.05,0,.8),t+1.2,.22,0,.3)
t=T[3]; adim(t,2.3,.227,.24,'FEETHmn_ShoeDirtWalk_OS'); [(puff(t+z-.12),tok(t+z,1.1+.12*i)) for i,z in enumerate((.25,.55,.85,1.15,1.45))]
t=T[4]; hor(t,.35); hor(t+.95,.3); [koy(al('METLFric_ScratchCreepy_OS',0,1.5,0,.16),t+.42+.17*i,.30) for i in range(8)]
t=T[5]; koy(al('VOXEfrt_Male02Effort_OS',0),t+.1,.35); koy(al('props-splash',0,.8),t+.62,.95); koy(al('WATRFall_Waterfall_LOOP',0,1.1,0,.6),t+.60,.45,.02,.3); koy(al('VOXScrm_FemaleScream_OS',0,1.2,0,.5),t+.80,.14,0,.2); [koy(al('props-drip',0,1+.1*i),t+1.35+.22*i,.45) for i in range(4)]
t=T[6]; [koy(al('tone-ding-high' if False else 'MUSCStngr_VictoryOrchestral_OS',0,1,0,.02),t,0)]; koy(alcak(dongu('phone-ring-classic',.02),900),t,0); koy(al('TRNElec_TrainPassby_OS',0,1.3,0,1.6),t+.1,.22,.1,.5); adim(t,2.1,.11,.26); [koy(al('notification-alert-clear',0,.5),t+.15,.45)]
t=T[7]; koy(al('BIRDFowl_Chicken_OS',0),t+.1,.18); koy(al('HMNBrth_FemaleBreathing_OS',0,.75,0,1.),t+.1,.42,.1,.2); koy(al('HMNBrth_FemaleBreathing_OS',0,.8,0,.9),t+1.1,.32,.1,.2)
t=T[8]; koy(al('props-shop-bell'),t+.05,.35); koy(al('time-alarm',0,1.),t+.75,.60,0,.1); koy(al('foley-wood-touch',0,.8),t+1.1,.5)
t=T[9]; [koy(al('phone-ring-modern',0,1.,0,d),t+a,.42,0,.03) for a,d in((0.,.93),(1.4,.53))]; [(koy(al('impact-light-firm',0,.9),t+v,.55),koy(al('phone-vibrate-table',0,1,0,.3),t+v-.4,.3)) for v in(.95,1.95)]
t=T[10]; puff(t-.05); tok(t+.05,1.1,.7); koy(al('TOONBoing_BounceCartoony_OS',1,1.6),t+.34,.4); koy(al('VOXScrm_MaleScream_OS',0,1.4,0,.8),t+.40,.24,0,.3); koy(al('MUSCStngr_AcousticGuitarPositive_OS',0),t+1.25,.35,0,.4); puff(t+2.36); koy(al('pops-bubble',0,.8) if Q.bul('pops-bubble') else al('impact-light-firm',0,.8),t+2.9,.5)
Q.bitir('uyandir/son.wav',-14)
