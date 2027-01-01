from ortak_ses import *; import film_percin as F
SB=kur(F,F.SB); b=F.bs; T=SB; K=lambda a,t,g,*p,**q:koy(al(a,*p,**q),t,g)
for i in range(len(F.SB)): oda(SB,i,'WINDVege_LightWindTreesBirds_LOOP',.22) if i in(2,3,4,14,19,20) else (oda(SB,i,'AMBFarm_FarmGeneric_LOOP',.2) if i==10 else oda(SB,i,'AMBHome_RoomTone_LOOP',.24))
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.2) for i,t in enumerate(T[1:-1])]
boing=lambda t,g=.25,k=0,h=1.2:K('TOONBoing_BounceCartoony_OS',t,g,k,h); tak=lambda t,g=1.,h=1.:(K('METLImpt_HammerAnvil_OS',t,g*.7,0,h,0,.4),K('foley-wood-touch',t,g*.6,0,.7)); nal=lambda t0,d,g=.24:[K('FEETHmn_ShoeConcreteWalk_OS',t0+z,g,i%4,.8) for i,z in enumerate(np.arange(0,d,.19))]
K('CLOTHMvmt_ClothingMovement_OS',.05,.5); K('SWSH_Swoosh_OS',.35,.35,1,1.3)
t=T[1]; [K('METLImpt_MetalObjDrop_OS',t+.1+.5*i,.18,i%2,1.8,0,.2) for i in range(2)]; K('tone-ding-high',b('dots'),.35,0,1.3); K('shimmer-short-bright',b('dots')+.05,.35)
t=T[2]; K('ANMLHors_HorseNeigh_OS',t+.3,.34,0,1.05,0,1.1)
t=T[3]; nal(t+.05,2.6); K('WHSH_WhooshSmall_OS',b('1871.'),.35); K('VOXWhsp_x' if 0 else 'WINDVege_WindTreesBirdsFlies_LOOP',t,.15,0,1,0,2.7)
t=T[4]; K('SWSH_Swoosh_OS',t+.42,.4,0,.8); K('WEAPAxe_WoodCutAxe_OS',t+.62,.9); K('PAPRRip_PaperTear_OS',b('ripping'),1.,0,.9); boing(b('ripping')+.2,.25,1); K('VOXMale_Male01Hurt_OS',b('ripping')+.25,.14)
t=T[5]; K('props-shop-bell',t+.1,.5); K('DOORWood_FrontDoorClose_OS',t+.3,.3); adim(t+.3,1.5,.36,.22,'FEETHmn_ShoeWoodWalk_OS'); [K('OBJCoin_CoinDrop_OS',b('three')-.08+.13*i,.45,0,1.+.1*i,0,.5) for i in range(3)]
t=T[6]; K('impact-light-firm',b('strong,'),.6,0,.7)
t=T[7]; K('CLOTHMvmt_ClothingMovement_OS',t+.1,.4,1); K('PAPRRip_PaperTear_OS',t+.5,.5,1,.7); K('PAPRRip_PaperTear_OS',t+1.2,.6,2,.8); [sna(t+.4+.35*i,.25,1+.2*i) for i in range(3)]
t=T[8]; [K('foley-paper-slide',t+.05+.28*i,.34,0,1.6) for i in range(5)]
t=T[9]; K('tone-ding-high',b('copper'),.45); K('shimmer-short-bright',b('copper')+.05,.4); [K('OBJCoin_CoinDrop_OS',b('copper')+.1*i,.16,0,.7+.08*i,0,.3) for i in range(4)]
t=T[10]; nal(t+.1,.5,.2); K('ANMLHors_HorseNeigh_OS',t+.9,.12,0,1.2,0,.8); [tak(b('straps')+.18*i,.25,1.5) for i in range(3)]
t=T[11]; [(tak(t+z,1.,.9+.1*i),K('SWSH_Swoosh_OS',t+z-.14,.25,i)) for i,z in enumerate((.42,1.02,1.62))]
t=T[12]; [K('click-snap-firm',t+.12+.16*i,.45,0,.9+.1*i) for i in range(5)]
t=T[13]; K('CLOTHMvmt_ClothingMovement_OS',t+.02,.5); K('MUSCStngr_AcousticGuitarPositive_OS',t+.12,.2); K('VOXLaff_Male02Laugh_OS',t+.3,.1)
t=T[14]; oda(SB,14,'CRWDConv_Restaurant_LOOP',.4); [K('OBJCoin_CoinDrop_OS',t+.2+.3*i,.25,0,1.+.1*i,0,.4) for i in range(5)]
t=T[15]; [K('foley-paper-slide',t+.1+.24*i,.28,0,1.5) for i in range(9)]; K('foley-paper-touch',b('man'),.4); K('WHSH_WhooshMedium_OS',b('man')+.1,.4)
t=T[16]; K('foley-paper-touch',t+.1,.5,0,.9); K('UIMisc_BelltreeUp_OS',b('Levi'),.2); K('MUSCStngr_VictoryMallet_OS',b('Levi'),.12)
t=T[17]; x=b('May')+.25; K('impact-light-firm',x,1.1,0,.5); K('foley-wood-touch',x,.8,0,.6); K('MUSCStngr_VictoryOrchestral_OS',x+.1,.12,0,1,0,1.6); K('SWSH_Swoosh_OS',x-.25,.3,2)
t=T[18]; [K('tone-ding-high',b('rivets',1)+.1*i,.2,0,1.3+.1*i) for i in range(2)]; K('METLFric_ScratchCreepy_OS',b('until')+.1,.06,0,1.2,0,.3); K('UIAlert_WoodError_OS',b('people'),.3)
t=T[19]; [K('METLFric_ScratchCreepy_OS',t+.1+.27*i,.09,0,.9,0,.24) for i in range(5)]; K('ANMLHors_HorseNeighAmbient_OS',t+.5,.16,0,1.1,0,1.)
t=T[20]; K('ANMLHors_HorseNeigh_OS',t+.35,.16,0,.75,0,.9); K('MUSCStngr_BanjoHumorous_OS',t+.2,.18)
bitir('percin')
