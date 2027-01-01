from ortak_ses import *; import film_hamur as F
SB=kur(F,F.SB); T=SB; K=lambda a,t,g,*p,**q:koy(al(a,*p,**q),t,g)
for i in(0,1,3,5): oda(SB,i,'AMBHome_RoomTone_LOOP',.24); koy(dongu('FIREBurn_CampfireCrackles_LOOP',.9 if i==5 else SB[i+1]-SB[i]),SB[i],.26,.05,.1) if Q.bul('FIREBurn_CampfireCrackles_LOOP') else None
for i in(2,7,8,9,11): oda(SB,i,'AMBHome_RoomTone_LOOP',.26)
for i in(4,6,10): oda(SB,i,'MACHMisc_MachineHum_LOOP',.2 if i!=6 else .10,.8,800)
oda(SB,12,'WINDVege_LightWindTreesBirds_LOOP',.26)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.2) for i,t in enumerate(T[1:-1])]
boing=lambda t,g=.3,k=0,h=1.2:K('TOONBoing_BounceCartoony_OS',t,g,k,h); pop=lambda t,g=.5,h=1.:K('appear-poof',t,g,0,h); yum=lambda t,g=.16,h=1.3,d=.35:K('GORESqsh_BloodSquishSlimy_OS',t,g,0,h,0,d)
t=T[0]; K('METLFric_ScratchCreepy_OS',t+.1,.05,0,.8,0,.3); pop(t+.60,.95,.7); K('boom-hit-soft',t+.6,.55); K('VOXScrm_FemaleScream_OS',t+.72,.10,0,1.1,0,.5); [K('HMNBrth_FemaleBreathing_OS',t+1.45+.35*i,.3,0,1.5,0,.25) for i in range(3)]
t=T[1]; [K('CLOTHMvmt_ClothingMovement_OS',t+.1+.27*i,.45,i%3,1.2,0,.25) for i in range(4)]; [K('props-drip',t+.25+.3*i,.4,0,1.1) for i in range(4)]; K('PAPRRip_PaperTear_OS',t+1.25,1.); K('PAPRRip_PaperTear_OS',t+1.3,.6,1,.8); K('UIAlert_WoodError_OS',t+1.75,.25)
t=T[2]; [(K('foley-paper-slide',t+.08+1.15*i,.5,0,.7),yum(t+.15+1.15*i,.12,.8,.8),K('SWSH_Swoosh_OS',t+.1+1.15*i,.3,i,.6),K('UIMisc_BelltreeUp_OS',t+.6+1.15*i,.14,0,1.2)) for i in(0,1)]
t=T[3]; K('MUSCStngr_AcousticGuitarPositive_OS',t+.02,.24); K('shimmer-short-bright',t+.15,.45); K('VOXLaff_Female01Laugh_OS',t+.35,.12,0,1.1,0,.9)
t=T[4]; [K('METLImpt_CanDrop_OS',t+.1+.37*i,.35,i%3,1.1,0,.3) for i in range(6)]; [K('OBJCoin_CoinDrop_OS',t+.08+.17*i,.35,0,.9+.08*(i%5),0,.3) for i in range(12)]; K('VOXLaff_Male02Laugh_OS',t+.5,.12); K('props-shop-bell',t+.3,.35)
t=T[5]; K('WOODFric_LargeWoodMetalDrag_OS' if Q.bul('WOODFric_LargeWoodMetalDrag_OS') else 'SWSH_Swoosh_OS',t+.2,.4,0,1.2,0,.7); K('SWSH_Swoosh_OS',t+.4,.4,1,.6); boing(t+1.02,.35); K('UIMisc_BelltreeUp_OS',t+1.1,.25); K('MUSCStngr_LevelUpMallet_OS',t+1.05,.16); K('METLImpt_BucketDrop_OS',t+2.18,.6,0,1.2,0,.6)
t=T[6]; K('MUSCStngr_LossMallet_OS',t+.1,.3); [K('props-drip',t+.5+.42*i,.35,0,1.2) for i in range(5)]; K('VOXMale_GroanCreepy_OS' if 0 else 'HMNBrth_MaleBreathing_OS',t+1.,.35,0,.9,0,1.); K('METLImpt_CanDrop_OS',t+1.6,.2,0,.9)
t=T[7]; [K('METLFric_ScratchCreepy_OS',t+.1+.3*i,.05,0,.6,0,.25) for i in range(4)]; K('VOXEfrt_Male01Effort_OS',t+.15,.14,0,1.5); K('VOXEfrt_Male02Effort_OS',t+.75,.14,0,1.5); K('tone-ding-high',t+1.55,.5); K('METLImpt_CanDrop_OS',t+1.4,.15,1,1.4)
t=T[8]; yum(t+.55,.55,.9,.5); yum(t+.62,.4,1.3,.4); yum(t+1.78,.45,1.1,.5); boing(t+.6,.2,1,.8)
t=T[9]; pop(t+.28,.45,1.3); boing(t+.3,.35,2,1.3); [K('VOXLaff_Female02Laugh_OS',t+.45+.13*i,.13,0,1.35+.12*i,0,1.3) for i in range(3)]; K('MUSCStngr_VictoryMallet_OS',t+.35,.2)
t=T[10]; K('SWSH_Swoosh_OS',t+.1,.3,2,1.1); K('tone-ding-high',t+1.16,.5); K('shimmer-short-bright',t+1.2,.4); [boing(t+1.6+.13*i,.28,i%3,1.1+.15*i) for i in range(3)]; K('VOXLaff_Male02Laugh_OS',t+1.9,.1)
t=T[11]; [(pop(t+a,.5,1.1+.1*i),yum(t+a,.2,1.3)) for i,a in enumerate((.05,.3,.55,.8,1.05))]; [boing(t+.25+.38*i,.16,i%3,1.3) for i in range(5)]; K('MUSCStngr_LevelUpMallet_OS',t+.1,.14)
t=T[12]; yum(t+.2,.2); K('VOXScrm_FemaleScream_OS',t+.35,.09,0,1.2,0,.5); K('UIAlert_CasualPopsError_OS',t+.4,.25); K('foley-paper-slide',t+1.4,.5,0,.8); yum(t+1.45,.15,.8,.8); K('UIMisc_BelltreeUp_OS',t+2.0,.22); K('VOXLaff_Female02Laugh_OS',t+2.45,.16,0,1.35,0,1.); K('MUSCStngr_AcousticGuitarPositive_OS',t+2.2,.2)
Q.bitir('hamur/son.wav',-15)
