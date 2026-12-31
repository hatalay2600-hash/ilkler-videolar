from ortak_ses import *; import film_jilet as F
SB=kur(F,F.SB); b=F.bs; T=SB; K=lambda a,t,g,*p,**q:koy(al(a,*p,**q),t,g)
def clk(t,g=.4,h=1.): K('foley-glass-touch',t,g*.6,0,1.6*h,0,.25); K('OBJCoin_CoinDrop_OS',t,g*.5,0,1.5*h,0,.25)
for i in range(len(F.SB)): oda(SB,i,'AMBHome_RoomTone_LOOP',.24) if i not in(5,17,18) else oda(SB,i,'WINDVege_LightWindTreesBirds_LOOP' if i>5 else 'CRWDConv_Restaurant_LOOP',.2)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.2) for i,t in enumerate(T[1:-1])]
K('VOXEfrt_Male02Effort_OS',.75,.15); K('SWSH_Swoosh_OS',.98,.5,1,.7); K('FGHTImpt_PunchRegular_OS',1.15,.7,0,.6); K('impact-light-firm',1.15,1.,0,.5); [K('CERMImpt_CeramicSmallImpact_OS',1.17+.13*i,.45,0,.8+.12*i) for i in range(5)]
[clk(T[1]+.03+.06*i,.42,.8+.12*(i%6)) for i in range(36)]
[sna(T[2]+.45+.1*i,.3,.8) for i in(0,1)]; K('UIAlert_WoodError_OS',T[2]+.5,.25); clk(T[2]+.1)
clk(T[3]+.62,.7); K('VOXLaff_Male02Laugh_OS',T[3]+.8,.08)
K('MUSCStngr_BanjoHumorous_OS',T[4]+.05,.12); [sna(T[4]+z,.25,1+.2*i) for i,z in enumerate((.05,.3,.55))]
K('props-shop-bell',T[5]+.1,.35); K('SWSH_Swoosh_OS',T[5]+.45,.3,2); K('tone-ding-high',b('blades',1),.25); K('foley-paper-touch',b('throw'),.6); K('mechanical-latch-heavy',b('throw'),.25)
K('SWSH_Swoosh_OS',T[6]+.05,.5,3,1.4); K('MUSCStngr_AcousticGuitarPositive_OS',T[6]+.02,.14)
K('METLFric_ScratchCreepy_OS',T[7]+.3,.06,0,1.3,0,.2); [sna(T[7]+.2+.4*i,.2,.7) for i in range(3)]
K('foley-paper-touch',T[8]+.3,.5); K('foley-paper-touch',b('dog,')-.05,.4,0,.8); K('METLFric_ScratchCreepy_OS',b('dog,'),.05,0,2,0,.15); K('VOXScrm_MaleScream_OS',b("man's")-.05,.14,0,1.05,0,.8); K('impact-light-firm',b('garbage'),.4)
K('DOORWood_FrontDoorOpen_OS',T[9]+.05,.3,0,1.5,0,.7); K('SWSH_Swoosh_OS',b('tiny')-.3,.35,0,1.2); [sna(b('slot')+z,.3,1.4) for z in(0,.2)]
[K('METLFric_ScratchCreepy_OS',T[10]+.1+.16*i,.10,0,1.1,0,.13) for i in range(4)]
K('foley-paper-slide',T[11]+.12,.5,0,1.3); clk(T[11]+.5,.9)
[clk(T[12]+.4+z,.35,.9) for z in(.0,.9)]; K('mechanical-latch-heavy',b('box'),.2); K('UIAlert_WoodError_OS',b('box')+.2,.25)
clk(T[13]+.45,.5,1.2); clk(T[13]+1.2,.4,1.1); K('VOXLaff_Female01Laugh_OS',T[13]+.5,.07)
[clk(T[14]+.1+.12*i,.26,.9+.08*(i%5)) for i in range(int((T[15]-T[14])/.12))]; K('tone-ding-high',b('fifty'),.3)
[clk(T[15]+.05+.05*i,.24,.8+.1*(i%6)) for i in range(28)]; K('impact-light-firm',b('fifteen'),.7,0,.6)
K('WOODFric_CreaksCreepy_OS',T[16]+.1,.16,0,1.2,0,.8); [K('foley-paper-touch',T[16]+.15+.14*i,.18,0,1.8) for i in range(9)]
K('props-shop-bell',b('next'),.25,0,1.3); [clk(b('next')+.1*i,.3,1.6) for i in range(3)]; K('VOXLaff_Male02Laugh_OS',b('deal'),.11)
K('SWSH_Swoosh_OS',b('before')-.3,.3,1,.8); K('foley-wood-touch',b('before'),.8); K('UIAlert_CasualPopsError_OS',b('before')+.5,.2)
K('MUSCStngr_VictoryOrchestral_OS',T[19]+.02,.22); [K('pops-bubble' if Q.bul('pops-bubble') else 'click-snap-medium',T[19]+.05+.1*i,.3,0,1+.1*i) for i in range(5)]
K('WOODFric_CreaksCreepy_OS',T[20]+.1,.3,0,.9,0,.8); clk(T[20]+.5,.4)
bitir('jilet')
