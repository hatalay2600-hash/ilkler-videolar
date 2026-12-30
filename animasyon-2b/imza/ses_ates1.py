from ortak_ses import *; import film_ates1 as F
SB=kur(F,F.SB); b=F.bs; T=lambda n:SB[n-1]
def ates(n,g):
    i=n-1; r=np.random.default_rng(i); koy(alcak(dongu('MACHFan_Fan_LOOP',SB[i+1]-SB[i]+.1),420),SB[i],g*.35,.1,.15); [koy(al('click-snap-soft',0,r.uniform(.5,1.4)),SB[i]+z,g*r.uniform(.3,1.)) for z in np.arange(.1,SB[i+1]-SB[i]-.1,.13) if r.random()<.6]
yag=lambda n,g:koy(dongu('RAINVege_ForestRain_LOOP',SB[n]-SB[n-1]+.15,1,0),SB[n-1],g,.1,.15)
tas_=lambda t,g=.4,h=.8:(koy(al('CERMImpt_CeramicSmallImpact_OS',int(t*7)%3,h,0,.25),t,g),koy(al('impact-light-firm',0,.8),t,g*.5))
nefes=lambda t,g=.4,h=.62:koy(al('HMNBrth_MaleBreathing_OS',0,h,0,1.4),t,g,.05,.4)
ruz=lambda n,g:koy(alcak(dongu('AMBSea_BeachWavesStonesBirds_LOOP',SB[n]-SB[n-1]+.15),260)*1.6,SB[n-1],g,.1,.15)
for n,g in((1,.10),(2,.07),(4,.16),(5,.22),(6,.25),(7,.30),(8,.50),(13,.16)): yag(n,g)
for n,g in((1,.26),(2,.10),(5,.30),(6,.22),(7,.22),(8,.14),(9,.12),(10,.34),(12,.40),(13,.28),(17,.28),(18,.42),(19,.16),(21,.22)): ates(n,g)
for n in(3,11,14,16): oda(SB,n-1,'AMBForst_Night_LOOP',.16)
for n in(1,2,17,19,21): oda(SB,n-1,'AMBForst_Night_LOOP',.08)
ruz(9,.30); ruz(2,.3); ruz(22,.30); ruz(27,.25)
[oda(SB,n-1,'AMBForst_ForestBirds_OS',.10) for n in(25,31,36)]; [oda(SB,n-1,'AMBHome_RoomTone_LOOP',.25) for n in(15,20,23,24,26,28,29,30,32,33,34,35,37)]
[koy(al('SWSH_Swoosh_OS',i%4,.9+.05*(i%3)),t-.06,.13) for i,t in enumerate(SB[1:-1])]
[koy(al('foley-wood-slide',0,1.2),T(3)+.15+.37*i,.22) for i in range(7)]; koy(al('UIAlert_WoodError_OS'),T(3)+1.2,.16)
koy(al('cinematic-thunder-big',0,.8),T(4)+.05,.16,.05,.6); [koy(al('props-drip',0,1+.1*i),T(4)+.2+.27*i,.18) for i in range(4)]
nefes(T(6)+1.5,.34,1.); koy(al('CLOTHMvmt_ClothingMovement_OS',0,1.1,0,.5),b('takes')-.1,.3); koy(al('CLOTHMvmt_ClothingMovement_OS',1,1.,0,.6),T(8)+.1,.3)
adim(T(9),SB[9]-T(9),.42,.26); adim(T(2),1.9,.31,.10)
[koy(al('foley-wood-touch',0,.9),T(10)+.6,.3)]; nefes(T(11)+.15,.4,1.25)
koy(al('cinematic-thunder-massive'),T(12)-.02,.34,0,.6); adim(T(13),1.05,.2,.30,'FEETHmn_ShoeDirtRun_OS')
nefes(T(14)+.9,.42); koy(al('MACHFan_FanOff_OS',0,.8,0,1.),T(14)+1.3,.10,.05,.4)
[koy(al('GORESqsh_BloodSquishSlimy_OS',i%2,1.1,0,.25),T(15)+.12+.42*i,.10) for i in range(2)]
[koy(al('pop-small-in',0,.7+.08*i),T(16)+.08*i,.12) for i in range(8)]
[nefes(T(17)+.3+1.5*i,.30,.6) for i in range(2)]; [koy(al('foley-wood-touch',0,.8),t,.4) for t in(T(18)+1.0,)]; koy(al('FEETHmn_ShoeWoodLand_OS',0,.8),T(18)+1.8,.3)
koy(al('click-snap-firm',0,.8),T(19)+.6,.3); [nefes(T(20)+.35+1.2*i,.55,.52+.06*(i%2)) for i in range(3)]; [koy(al('CLOCKTick_ClockCreepy_OS',0,1,0,.15),T(20)+.2+.9*i,.12) for i in range(4)]
nefes(T(21)+.1,.36,.6); koy(al('pop-medium-in'),T(21)+.6,.3); koy(al('cinematic-slam-big'),T(23)+.10,.40,0,.5); [tas_(T(23)+.25+.12*i,.3,1+.15*i) for i in range(3)]
koy(al('pop-medium-out'),T(24)+.2,.3)
for n in(25,26):
    d=np.pi/6; [tas_(T(n)+d*j,.42 if n==26 else .32,.75) for j in range(1,int((SB[n]-T(n))/d)+1)]
koy(al('pop-small-in',0,.7),T(27)+.55,.3); koy(al('pop-medium-in',0,.8),T(28)+.7,.3)
tas_(T(29)+1.3,.8,.6); koy(al('GOREBone_BonesBreaking_OS',0,.8,0,.4),T(29)+1.3,.22); koy(al('PAPRRip_PaperTear_OS',0,.7,0,1.2),T(30)+.25,.34,.03,.2)
koy(al('WATRFlow_CreekInWoods_LOOP',0,1,0,3.3),T(31),.14,.1,.3); koy(al('WATRFlow_CreekInWoods_LOOP',0,1,2,4.3),T(36),.10,.1,.3); koy(al('shimmer-short-bright'),T(32)+.05,.18)
[tas_(b('Chip,',i)+.08,.75,.8+.1*i) for i in(0,1)]; [koy(al('foley-wood-slide',0,.8),b('turn.',i),.26) for i in(0,1)]
koy(al('foley-fabric-touch',0,.9),T(34)+.4,.4); koy(al('shimmer-short-bright',0,1.1),T(34)+1.4,.2); koy(al('impact-medium-firm'),T(35)+.02,.36,0,.3); adim(T(36),4.1,.44,.12)
[koy(al('click-tap-firm',0,.8),T(37)+.12*i,.3) for i in range(3)]; koy(al('UIAlert_Notification_OS'),T(37)+1.15,.16); koy(al('click-button-firm'),T(37)+2.3,.45)
bitir('ates1')
