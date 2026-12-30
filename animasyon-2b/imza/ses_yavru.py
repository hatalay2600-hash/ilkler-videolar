from ortak_ses import *; import film_yavru as F
SB=kur(F,F.SB); b=F.bs; T=SB
ruz=lambda i,g:koy(alcak(dongu('AMBSea_BeachWavesStonesBirds_LOOP',SB[i+1]-SB[i]+.15),260)*1.6,SB[i],g,.1,.15)
def ates(i,g):
    r=np.random.default_rng(i); koy(alcak(dongu('MACHFan_Fan_LOOP',SB[i+1]-SB[i]+.1),500),SB[i],g*.35,.1,.15); [koy(al('click-snap-soft',0,r.uniform(.5,1.4)),SB[i]+z,g*r.uniform(.3,1.)) for z in np.arange(.1,SB[i+1]-SB[i]-.1,.13) if r.random()<.6]
for i in(3,6,8,10): ruz(i,.34)
ates(0,.26); oda(SB,0,'AMBForst_Night_LOOP',.12); ates(9,.30); ates(12,.10); ruz(12,.30)
oda(SB,1,'AMBFarm_FarmGeneric_LOOP',.12); [oda(SB,i,'AMBHome_RoomTone_LOOP',.25) for i in(2,4,5,7,11,14)]; oda(SB,13,'AMBForst_Night_LOOP',.22); ruz(15,.2)
[koy(al('SWSH_Swoosh_OS',i%4,.9+.05*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:-1])]
sna(.15,.2); koy(al('ANMLDog_DogAttention_OS',0,1.35),1.9,.07)
[koy(al('FEETHmn_ShoeDirtLand_OS',i%3,.8),T[1]+.1+.42*i,.26) for i in range(3)]; koy(al('METLImpt_MetalHitSurface_OS',0,1.3,0,.2),b('mezarda')-.05,.2); koy(al('shimmer-short-bright'),b('mezarda')+.05,.16)
[sna(b(w)-.1,.3,1+.12*i) for i,w in enumerate(('kadın,','adam','köpekleri.'))]; koy(al('ANMLDog_DogBark_OS',0,1.5,0,.4),b('köpekleri.')+.1,.14)
koy(al('ANMLDog_DogAttention_OS',0,1.4),T[3]+.6,.16); sna(b('yedi')-.1)
[sna(T[4]+z,.28,1+.2*i) for i,z in enumerate((.05,.4,.8))]; koy(al('MUSCStngr_BanjoHumorous_OS',0,.9),T[4]+.05,.08,0,.5)
sna(T[5]+.15); koy(al('shimmer-short-bright'),T[5]+.75,.2)
adim(T[6],1.,.2,.10,'FEETHmn_ShoeSnowWalk_OS'); koy(al('FEETHmn_ShoeSnowLand_OS',0,.8),b('ağır')+.3,.4)
[koy(al('SWSH_Swoosh_OS',2,1.1),b(w)-.08,.2) for w in('Avlanamaz,','bekçilik','ayağa')]; [koy(al('METLFric_ScratchCreepy_OS',0,1.8,0,.12),b(w)+.4,.12) for w in('Avlanamaz,','bekçilik','ayağa')]; adim(T[7],1.1,.13,.14,'FEETHmn_ShoeSnowRun_OS')
adim(T[8],T[9]-T[8],.36,.30,'FEETHmn_ShoeSnowWalk_OS'); ruz(8,.35)
[koy(al('CLOTHMvmt_ClothingMovement_OS',i%3,1.2,0,.25),T[9]+.2+.33*i,.22) for i in range(5)]; sna(b('ısıtmış,')); koy(al('CLOTHFlp_FlagFlapping_LOOP',0,.8,0,.5),b('ısıtmış,'),.12,.02,.3); koy(al('WATRFlow_CreekInWoods_LOOP',0,1.3,0,1.4),b('su'),.16,.05,.3)
adim(T[10],1.7,.17,.24,'FEETHmn_ShoeSnowRun_OS'); [koy(al('ANMLDog_DogBark_OS',i%2,1.45,0,.4),T[10]+.35+.6*i,.20) for i in range(2)]; koy(al('FEETHmn_ShoeSnowLand_OS',1,.8),b('sonra')+.3,.4)
[koy(al('click-snap-soft',0,.8-.1*i),T[11]+.05+.32*i,.35) for i in range(3)]
koy(al('MUSCStngr_LossPiano_OS',0,.85),T[12]+.1,.16,.05,.8)
koy(al('MUSCChim_WindChimes_LOOP',0,.9,0,2.8),T[13],.10,.3,.8); [koy(al('shimmer-short-bright',0,1+.1*i),T[13]+.15+.3*i,.10) for i in range(5)]
koy(al('ANMLDog_DogAttention_OS',0,1.35),T[14]+.4,.16); koy(al('MUSCStngr_AcousticGuitarPositive_OS',0,.9),T[14]+.05,.14,0,.6)
adim(T[15],1.3,.13,.24,'FEETHmn_ShoeSnowWalk_OS'); koy(al('ANMLDog_DogBark_OS',0,1.5,0,.4),T[15]+1.25,.22)
bitir('yavru')
