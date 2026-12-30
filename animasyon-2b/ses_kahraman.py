import sesmotor as Q
from sesmotor import al,koy,dongu,alcak
D=6.; Q.basla(D); koy(alcak(dongu('MACHMisc_MachineHum_LOOP',D),900),0,.30,.05,.2); koy(dongu('AMBHome_RoomTone_LOOP',D),0,.2,.05,.2)
koy(al('CLOTHFlp_FlagFlapping_LOOP',0,1.2,0,.4),.75,.18,.02,.2); koy(al('WHSH_WhooshSmall',0,.9),.78,.3); koy(al('PAPRHndl_PaperCrumple',0),1.05,.25)
koy(al('WHSH_WhooshMedium',0,1.2),1.98,.5); koy(al('impact-light-firm',0,.8),2.08,.55); koy(al('click-snap-medium'),2.14,.45); koy(al('HMNBrth_MaleBreathing',0,1.25,0,.9),2.1,.6,.01,.2)
[koy(al('METLFric_MetalScrape',0,1.5+.2*i,0,.12),2.45+.10*i,.10) for i in range(0)]; koy(al('mechanical-ratchet-light',0,1.8),2.45,.35); koy(al('shimmer-short-bright',0,1.3),2.45,.25)
[koy(al('WATRLap_WaterLapping_LOOP',0,1.6,0,.12),z,.35,.01,.06) for z in(3.0,3.7,4.6,5.3)]; koy(al('click-snap-soft'),4.0,.25); Q.bitir('/home/claude/cizgiroman/ses.wav',-15)
