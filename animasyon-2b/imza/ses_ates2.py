import math; from ortak_ses import *; import film_ates2 as F
SB=kur(F,F.SB); b=F.bs; T=lambda n:SB[n-1]
def ates(n,g):
    i=n-1; r=np.random.default_rng(i); koy(alcak(dongu('MACHFan_Fan_LOOP',SB[i+1]-SB[i]+.1),420),SB[i],g*.35,.1,.15); [koy(al('click-snap-soft',0,r.uniform(.5,1.4)),SB[i]+z,g*r.uniform(.3,1.)) for z in np.arange(.1,SB[i+1]-SB[i]-.1,.13) if r.random()<.6]
yag=lambda n,g:koy(dongu('RAINVege_ForestRain_LOOP',SB[n]-SB[n-1]+.15,1,0),SB[n-1],g,.1,.15)
tas_=lambda t,g=.4,h=.8:(koy(al('CERMImpt_CeramicSmallImpact_OS',int(t*7)%3,h,0,.25),t,g),koy(al('impact-light-firm',0,.8),t,g*.5))
nefes=lambda t,g=.4,h=.62:koy(al('HMNBrth_MaleBreathing_OS',0,h,0,1.4),t,g,.05,.4)
ruz=lambda n,g:koy(alcak(dongu('AMBSea_BeachWavesStonesBirds_LOOP',SB[n]-SB[n-1]+.15),260)*1.6,SB[n-1],g,.1,.15)
oda(SB,0,'AMBForst_Night_LOOP',.14); ates(1,.24); nefes(T(1)+1.7,.45,.6); koy(al('foley-wood-touch',0,.7),T(1)+1.95,.5)
oda(SB,1,'AMBForst_Night_LOOP',.16); koy(al('MACHFan_FanOff_OS',0,.8,0,1.2),T(2),.12,.05,.4)
ruz(3,.45); ruz(4,.35); ruz(18,.25); oda(SB,17,'AMBForst_ForestBirds_OS',.12); oda(SB,13,'AMBForst_ForestBirds_OS',.12); oda(SB,18,'AMBForst_ForestBirds_OS',.10); ates(19,.18)
[oda(SB,n-1,'AMBHome_RoomTone_LOOP',.25) for n in(5,6,7,8,9,12,13,15,16,17,20,23)]; ruz(10,.25); ruz(11,.25)
[koy(al('SWSH_Swoosh_OS',i%4,.9+.05*(i%3)),t-.06,.13) for i,t in enumerate(SB[1:-1])]
[tas_(T(4)+1.+math.pi/5.2*j,.5,.75+.07*(j%3)) for j in range(1,5) if T(4)+1.+math.pi/5.2*j<T(5)-.05]
koy(al('shimmer-short-bright'),T(5)+.15,.2); koy(al('impact-medium-firm'),T(5)+1.3,.22,0,.3)
nefes(T(6)+.2,.4,1.2); koy(al('pop-medium-in'),T(6)+1.05,.28)
tas_(T(7)+.77,.85,.7); koy(al('click-snap-firm'),T(8)+.02,.5); koy(al('foley-cloth-whoosh',0,1.3) if False else al('SWSH_Swoosh_OS',2,1.5),T(8)+.1,.2); koy(al('shimmer-short-bright',0,1.3),T(9)+.1,.14); koy(al('pop-small-in',0,.6),T(9)+1.5,.35)
[(tas_(T(10)+math.pi/5*j,.4,.8),koy(al('click-snap-soft',0,1.2),T(10)+math.pi/5*j+.05,.25)) for j in range(1,4)]
for t0 in(T(11),b('Again.',0),b('Nothing.',1),b('Again.',1)): [tas_(t0+.12+.3*j,.32,.85) for j in range(3 if t0<T(12)-1 else 2)]
ates(12,.35); nefes(T(12)+.1,.3,1.3); koy(al('pop-medium-in',0,.8),b('Barnham,')-.1,.35); koy(al('WATRFlow_CreekInWoods_LOOP',0,1,0,2.6),T(19),.10,.1,.3)
[koy(al('foley-wood-slide',0,1.5),T(14)+.1+.39*i,.2) for i in range(3)]; koy(al('CERMImpt_CeramicSmallImpact_OS',0,.7,0,.3),T(15)+.03,.4); [koy(al('CERMImpt_CeramicSmallImpact_OS',1+i,1.1,0,.25),b('cracked')+.04+.1*i,.4) for i in(0,1)]
[koy(al('shimmer-short-bright',0,1.+.15*i),T(16)+.2+.3*i,.2) for i in(0,1)]; koy(al('impact-light-firm'),T(17)+.5,.4)
adim(T(18),1.65,.37,.26); koy(al('impact-medium-firm'),T(19)+1.3,.2,0,.3)
[tas_(T(20)+.6+.45*i,.3,1.) for i in range(3)]; koy(al('click-snap-firm'),b('lighter.')-.08,.6); koy(alcak(dongu('MACHFan_Fan_LOOP',1.),700),b('lighter.')-.05,.2,.02,.2)
ates(21,.45); [koy(al('CLOTHMvmt_ClothingMovement_OS',i%2,1.1,0,.4),T(21)+.2+.4*i,.2) for i in range(4)]
yag(22,.5); ruz(22,.6); [tas_(T(22)+math.pi/6*j,.3,.8) for j in range(1,4)]
tas_(b('pain.')-.05,.9,.6); koy(al('cinematic-slam-big',0,1.2),b('pain.')-.03,.22,0,.4)
yag(24,.3); ates(24,.35)
bitir('ates2')
