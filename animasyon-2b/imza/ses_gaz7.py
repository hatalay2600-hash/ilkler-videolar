from ortak_ses import *; import film_gaz7 as F
SB=kur(F,F.SB); b=F.bs; T=SB; ka=lambda a,i=0,h=1.,ss=0,t=None:al(a,i,h,ss,t)
for i in (0,1,20): oda(SB,i,'AMBForst_Night_LOOP',.2)
for i in range(2,20):
    if i not in(11,13): oda(SB,i,'AMBHome_RoomTone_LOOP',.2)
oda(SB,11,'CRWDConv_Restaurant_LOOP',.18); oda(SB,13,'WATRLap_WaterLapping_LOOP',.25)
[koy(ka('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.18) for i,t in enumerate(SB[1:-1])]
t=b('ok'); koy(ka('WOODFric_CreaksCreepy_OS',0,1.5,0,.7),.3,.14); koy(ka('SWSH_Swoosh_OS',1,1.7),t+.05,.4); koy(ka('impact-light-soft',0,1.2),t+.6,.25)
sna(T[2]+.35); koy(ka('impact-light-firm',0,.9),T[2]+.4,.2)
koy(ka('impact-medium-soft'),T[3]+.2,.3); koy(ka('writing-pen-write',0,1,0,1.6),T[4]+.4,.25)
koy(ka('OBJBook_BookOpen_OS',0),b('açıyor.')-.15,.4); koy(ka('impact-medium-soft',0,.8),b('açıyor.'),.35); sna(T[6]+.2)
koy(ka('CRWDConv_Restaurant_LOOP',0,1,1,1.7),T[7],.16,.1,.3); sna(b('yüz')); adim(T[8],T[9]-T[8],.33,.2); koy(ka('PAPRHndl_BookPageTurns_OS',0,1.1,0,.8),T[8]+.7,.25)
[koy(ka('props-page-turn',0,1+.05*i),T[9]+.15+.62*i,.28) for i in range(4)]; [koy(ka('pop-medium-in'),T[9]+z,.18) for z in(.02,.64,1.2)]
sna(T[10]+.12); koy(ka('OBJCoin_CoinDrop_OS',0,1.1,0,.5),b('sarrafı'),.16)
t=b('elini'); koy(ka('CLOTHMvmt_ClothingMovement_OS',1),t,.3); [koy(ka('OBJCoin_CoinDrop_OS',0,.9+.12*i,0,.4),t+.6+.25*i,.17) for i in range(7)]
[koy(ka('OBJCoin_CoinDrop_OS',0,.75+.03*i,0,.25),T[12]+.15+.12*i,.13) for i in range(7)]; t=b('altını'); [koy(ka('OBJCoin_CoinDrop_OS',0,1.2+.05*i,0,.35),t+.25+.08*i,.17) for i in range(8)]; koy(ka('shimmer-short-bright'),t+.2,.2)
[koy(ka('WATRSplsh_',i) if Q.bul('WATRSplsh_') else ka('WATRLap_WaterLapping_LOOP',0,1.3,.2*i,.3),T[13]+.3+.42*i,.28) for i in range(4)]
koy(ka('props-book-close'),T[14]+.6,.5); koy(ka('OBJBook_BookClose_OS',0),T[14]+.6,.35)
koy(ka('shimmer-medium-soft'),T[15]+.05,.3); sna(b('yani'),.22); koy(ka('PAPRHndl_BookPageTurns_OS',0,1.3,0,1.),T[16]+.1,.28); sna(b('Sadece')+.3)
koy(ka('CHAINMvmt_ChainsCreepy_OS',0,1.2,0,.9),T[17]+.4,.2); koy(ka('impact-light-soft'),b('sonraki'),.25)
[koy(ka('FGHTImpt_PunchRegular_OS',i%2,.95+.08*(i%3)),T[18]+.2+.36*i,.24) for i in range(7)]; [koy(ka('props-book-close',0,1.2),T[18]+.5+.8*i,.18) for i in range(3)]
sna(T[19]+.2); koy(ka('SWSH_Swoosh_OS',2,1.6),T[20]+.05,.35); koy(ka('impact-light-firm',0,1.1),T[20]+.35,.45)
bitir('gaz7')
