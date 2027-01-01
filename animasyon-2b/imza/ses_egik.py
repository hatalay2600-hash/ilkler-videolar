from ortak_ses import *; import film_egik as F
SB=kur(F,F.SB); b=F.bs; T=SB; K=lambda a,t,g,*p,**q:koy(al(a,*p,**q),t,g)
dis='WINDVege_LightWindTreesBirds_LOOP'
for i in range(len(F.SB)):
    if i in(0,3,5,8,10,11,14,15): oda(SB,i,dis,.22); i in(0,8,11,14) and oda(SB,i,'WATRLap_WaterLapping_LOOP',.13)
    elif i==17: oda(SB,i,'AMBUndwtr_Underwater_LOOP',.2)
    else: oda(SB,i,'AMBHome_RoomTone_LOOP',.24)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.2) for i,t in enumerate(T[1:-1])]
boing=lambda t,g=.25,k=0,h=1.2:K('TOONBoing_BounceCartoony_OS',t,g,k,h)
K('WOODImpt_LargeWoodDrop_OS',.32,.6,0,1.1); [K('tone-ding-high',.36+.05*i,.12,0,.6+.15*i) for i in range(4)]; K('props-shop-bell',1.1,.15,0,1.5)
t=T[1]; K('SWSH_Swoosh_OS',t+.15,.4,1,.6); K('WOODImpt_LargeWoodDrop_OS',t+.45,1.,1,.8); [K('tone-ding-high',t+.45+.02*i,.22,0,.4+.17*i) for i in range(5)]; boing(t+.5)
t=T[2]; [K('WOODFric_CreaksCreepy_OS',t+.1+.8*i,.3,0,1.1,0,.7) for i in range(3)]; K('VOXEfrt_Male01Effort_OS',t+.25,.16); K('VOXEfrt_Male02Effort_OS',t+1.2,.14)
t=T[3]; K('WOODFric_CreaksCreepy_OS',t+.3,.45,0,.8,0,1.3); K('foley-glass-touch',t+2.2,.4); K('HMNBurp_Burp_OS',b('a few')+.25,.34,0,1.2); K('WATRBubl_WaterBubbles_LOOP',t+2.4,.2,0,1.4,0,1.2); boing(b('a few')+.3,.2,1)
t=T[4]; K('SWSH_Swoosh_OS',t+.45,.3,2,1.2); K('UIAlert_WoodError_OS',b('carpenter'),.25); K('UIAlert_WoodError_OS',b('bricklayer?'),.25,0,.8)
t=T[5]; K('SWSH_Swoosh_OS',t+.2,.45,0,.5); K('tone-ding-high',b('beam'),.3); K('METLHndl_ElectricBoxOpen_OS',b('hook'),.3); K('CHAINMvmt_ChainsCreepy_OS',b('hook')+.1,.2,0,1.3,0,.7)
t=T[6]; [K('FOODTware_SpoonDrop_OS',t+.3+.9*i,.16,i%2,1.2,0,.4) for i in range(3)]; K('SWSH_Swoosh_OS',b('kept')-.1,.3,1,1.3)
t=T[7]; K('OBJBag_ToolBagDrop_OS',t+.05,.5,0,1.1); K('WOODImpt_LargeWoodDrop_OS',b('barrels,'),.6,0,1.2); K('OBJBag_CanvasCaseDrop_OS',b('sacks'),.6); K('HMNBrth_MaleBreathing_OS',b('pepper.'),.3,0,1.6,0,.3)
t=T[8]; [K('VOXEfrt_Male02Effort_OS',t+.2+.8*i,.13,0,1.+.1*i) for i in range(3)]; [K('WOODFric_CreaksCreepy_OS',t+.1+.7*i,.28,0,1.4,0,.5) for i in range(4)]
t=T[9]; x=b('window.')+.05; [K('SWSH_Swoosh_OS',x-3.1+.775*i,.34,i%4,.6) for i in range(4)]; K('WOODFric_CreaksCreepy_OS',t+.1,.2,0,1.2,0,1.); K('GLASBrk_WindowPaneSmallBreak_OS',x,1.1); K('GLASBrk_GlassBottleBreak_OS',x+.05,.7); K('WOODImpt_LargeWoodDrop_OS',x,.7); K('VOXScrm_FemaleScream_OS',x+.15,.08,0,1.1,0,.5)
t=T[10]; K('WOODFric_CreaksCreepyReverb_OS',b('tipped')-.1,.6,0,.9,0,1.6); [K('VOXEfrt_Male01Effort_OS',b('tipped')+.5*i,.13,0,1.+.1*i) for i in range(3)]
t=T[11]; [K('WOODFric_CreaksCreepy_OS',t+.2+.8*i,.2,0,1.4,0,.5) for i in range(3)]; K('tone-ding-high',b('clear'),.3,0,1.2); K('MUSCStngr_AcousticGuitarPositive_OS',b('clear')+.1,.13)
t=T[12]; [K('foley-paper-slide',t+.5+.42*i,.3,0,1.4) for i in range(10)]; K('click-button-firm',b('wooden')+.2,.6,0,.7)
t=T[13]; K('click-clap-firm',t+.35,1.1); K('VOXLaff_Male02Laugh_OS',t+.5,.13)
t=T[14]; [K('tone-ding-high',t+.3+.22*i,.16,0,[.8,1.,1.2,.9,1.35,1.1,1.5,1.2,1.0][i%9]) for i in range(9)]; [K('WOODFric_CreaksCreepy_OS',t+.1+.9*i,.2,0,1.4,0,.5) for i in range(2)]; K('VOXLaff_Male01Laugh_OS',t+1.6,.1)
t=T[15]; K('WOODFric_CreaksCreepyReverb_OS',t+.3,.45,0,.8,0,1.6); K('click-toggle-firm',b('sideways?')+.5,.5)
t=T[16]; boing(t+.1,.18,2,.8); K('MUSCStngr_BanjoHumorous_OS',t+.15,.12)
t=T[17]; K('WATRBubl_WaterBubbles_LOOP',t+.1,.3,0,.8,0,2.6); K('WOODFric_CreaksCreepy_OS',t+.4,.4,0,.9,0,1.2); g=b('giving'); K('WEAPAxe_WoodCutAxe_OS',g+.02,.8,0,.8); K('WOODImpt_LargeWoodDrop_OS',g+.12,.7,0,.8); K('MUSCStngr_LossMallet_OS',g,.14)
bitir('egik')
