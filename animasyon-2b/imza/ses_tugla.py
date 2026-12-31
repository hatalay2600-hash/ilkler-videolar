from ortak_ses import *; import film_tugla as F
SB=kur(F,F.SB); b=F.bs; T=SB; K=lambda a,t,g,*p,**q:koy(al(a,*p,**q),t,g)
def tas(t,g=.6,h=1.): K('impact-light-firm',t,g,0,.6*h); K('CERMImpt_CeramicSmallImpact_OS',t,g*.6,0,.6*h)
for i in(0,1,3,8,13): oda(SB,i,'AMBHome_RoomTone_LOOP',.25)
for i in(2,4,5,6,10,16,17): oda(SB,i,'WINDVege_LightWindTreesBirds_LOOP',.24)
for i in(7,14,15): oda(SB,i,'CRWDConv_Restaurant_LOOP',.22)
for i in(9,11,12): oda(SB,i,'AMBForst_Night_LOOP',.2,.8)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.2) for i,t in enumerate(T[1:-1])]
[ (tas(z,.6,1.+.08*i),K('METLFric_ScratchCreepy_OS',z-.25,.07,0,1.6,0,.16)) for i,z in enumerate((.36,1.08,1.80,2.52))]
K('foley-glass-touch',T[1]+.42,.9,0,1.4); [K('OBJCoin_CoinDrop_OS',b("It's expensive.")+.1*i,.2,0,1+.1*i,0,.5) for i in range(5)]; K('mechanical-latch-heavy',b("It's expensive."),.3)
[ (K('impact-light-firm',b('taxed')+.09*i,.55,0,.8+.04*i),K('foley-paper-touch',b('taxed')+.09*i,.4)) for i in range(6)]
[sna(T[3]+z,.18,1.6) for z in(.35,.55)]; K('FIREBurn_CampfireCrackles_LOOP' if Q.bul('FIREBurn_CampfireCrackles_LOOP') else 'click-snap-medium',T[3]+1.05,.3,0,1,0,1.); K('SWSH_Swoosh_OS',T[3]+1.0,.25,1,1.4)
[sna(b('nine')+.1+.12*i,.26,1+.08*i) for i in range(9)]; K('tone-ding-high',b('cheap.'),.35)
K('foley-wood-touch',b('tenth,')-.1,.6); K('UIAlert_WoodError_OS',b('paid'),.3); [K('OBJCoin_CoinDrop_OS',b('paid')+.05+.07*i,.22,0,1+.06*(i%5),0,.4) for i in range(11)]
adim(T[6],1.7,.33,.24); [sna(T[6]+.2+.27*i,.26,1+.06*i) for i in range(6)]; [K('writing-pencil-tick',T[6]+.3+.27*i,.4) for i in range(6)]
[tas(T[7]+.08+.13*i,.32,1+.1*(i%4)) for i in range(10)]; K('VOXEfrt_Male02Effort_OS',T[7]+.5,.12)
[tas(T[8]+.12+.09*i,.4,.9+.04*i) for i in range(7)]; tas(T[8]+.76,.9,.8)
t=T[9]+.42; tas(t,.6); [(K('impact-light-firm',t+z,.8,0,.7),K('foley-wood-touch',t+z,.6,0,.7)) for z in(.12,.34,.58)]; K('VOXEfrt_Male01Effort_OS',t+.1,.16)
t=b('fewer'); [K('pops-bubble' if Q.bul('pops-bubble') else 'click-snap-medium',t-.05+.08*i,.4,0,1.2-.08*i) for i in range(5)]; K('MUSCStngr_AcousticGuitarPositive_OS',t+.2,.13,0,1,0,1.5)
[K('props-drip',b('damp')+.2*i,.45,0,.8+.1*(i%3)) for i in range(6)]; K('HMNBrth_MaleBreathing_OS',b('stuffy,'),.3,0,.9,0,.6)
K('HMNBrth_MaleBreathing_OS',T[12]+.55,.4,0,1.5,0,.3); K('SWSH_Swoosh_OS',T[12]+.85,.6,2,1.3); K('props-splash',T[12]+.87,.2,0,1.8,0,.4); K('UIAlert_WoodError_OS',b('sick.'),.2)
n=int((b('years.')-T[13])/.07); [K('data-tick',T[13]+.1+.07*i,.24,0,1.1) for i in range(n)]; K('mechanical-latch-heavy',b('hundred'),.35); K('CLOTHMvmt_ClothingMovement_OS',T[13]+.4,.2)
t=b('died')+.1; tas(t,1.,.6); K('FGHTImpt_PunchRegular_OS',t,.6,0,.6); [tas(t+.35+.1*i,.35,.8+.1*(i%4)) for i in range(7)]; K('VOXLaff_Male02Laugh_OS',t+.6,.1); K('MUSCStngr_VictoryOrchestral_OS',t+.1,.15)
K('UIMisc_BelltreeUp_OS',T[15]+.2,.2); K('shimmer-short-bright',b('glass.'),.4); K('MUSCStngr_VictoryOrchestral_OS',T[15]+.1,.13,0,1.1,0,2.2)
sna(b('bricks',1) if 0 else T[16]+.6); [K('writing-marker-tick',T[16]+.55+.16*i,.4) for i in range(2)]
[sna(T[17]+.15+.32*i,.35,1+.12*i) for i in range(3)]; K('CLOTHMvmt_ClothingMovement_OS',T[17]+.05,.3,1)
bitir('tugla')
