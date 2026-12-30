import sys; DIL=sys.argv[1]; sys.argv=['x',DIL]
import sesmotor as Q, numpy as np, subprocess, json
from sesmotor import al,koy,dongu,alcak
import re
def ruzgar(d,k=0): return alcak(dongu('AMBSea_BeachWavesStonesBirds_LOOP',d),260)*1.6
def adim(t0,d,g=.16,ar=.33,tip='FEETHmn_ShoeDirtWalk'): 
    for i,z in enumerate(np.arange(.05,d-.1,ar)): koy(al(tip,i%4,1+.04*(i%3-1)),t0+z,g*(.8+.2*(i%2)),pan=(-.3,.3)[i%2])
if DIL!='sz':
    from film import CEK,SURE,bas
    Q.basla(SURE); L={c:(a,(CEK[i+1][1] if i+1<len(CEK) else SURE)-a) for i,(c,a) in enumerate(CEK)}
    def B(c): return L[c]
    kal=lambda c,g,k=0:koy(alcak(dongu('CRWDConv_Restaurant_LOOP',B(c)[1]),2600),B(c)[0],g,.08,.12)
    # her cekimin kendi ortami, hic susmaz
    gece={'su','donma'}; ic={'ic','mutfak'}
    for c,(a,d) in L.items():
        if c in gece: koy(dongu('AMBForst_Night_LOOP',d+.15),a,.16,.12,.15)
        elif c=='ic': koy(dongu('AMBHome_RoomTone_LOOP',d+.15),a,.30,.1,.15)
        elif c=='mutfak': koy(dongu('AMBHome_RoomTone_LOOP',d+.1),a,.25,.1,.1); koy(alcak(dongu('MACHHvac_HVAC_LOOP',d),700),a,.10,.1,.1)
        else: koy(ruzgar(d+.15),a,.20,.1,.15); koy(dongu('WINDVege_LightWindTreesBirds_LOOP',d+.15),a,.07,.1,.15)
    a,d=B('serbet'); kal('serbet',.30); [koy(al('CERMImpt_CeramicSmallImpact',i%3),a+z,.20,pan=p) for i,(z,p) in enumerate(((.25,.3),(1.5,-.3),(2.7,.4)))]; koy(al('VOXLaff_Male01Laugh',0),a+2.1,.14,pan=.4)
    a,d=B('dron'); koy(al('WHSH_WhooshMedium',0,.8),a-.15,.16); adim(a,d,.08)
    a,d=B('soru'); [koy(al('METLImpt_HammerAnvil',i%2,1.35),a+.42+1.333*i,.10) for i in range(int(d/1.333))]; [koy(al('GLASImpt_GlassBottleDrop',0,1.5,0,.25),a+.46+1.333*i,.10,0,.1) for i in range(int(d/1.333))]
    for c,g in(('kaz',.24),('golge',.10)):
        a,d=B(c)
        for i,z in enumerate(np.arange(.12,d-.15,.267)): koy(al('FEETHmn_ShoeDirtLand',i%3,.80+.07*(i%4)),a+z,g*(.7+.3*(i%3==0)),pan=(-.4,.1,.45)[i%3]); (i%2==0) and koy(al('METLImpt_MetalHitSurface',i%3,1.2,0,.18),a+z,g*.22,0,.1)
    adim(B('kaz')[0],B('kaz')[1],.10); koy(al('VOXEfrt_Male02Effort',0),B('kaz')[0]+.9,.13)
    a,d=B('duvar'); [koy(al('CERMImpt_CeramicSmallImpact',i%3,.62),a+z,.24,pan=(-.3,.35)[i%2]) for i,z in enumerate(np.arange(.15,d-.1,.44))]; koy(al('WOODFric_CreaksCreepy',0,1.2,0,.9),a+.5,.08,.05,.3)
    a,d=B('su'); koy(al('WOODFric_LargeWoodMetalDrag',0,1.1,0,.6),a+.05,.20,.02,.2); koy(dongu('WATRFlow_CreekInWoods_LOOP',d-.1),a+.25,.34,.35,.25); koy(alcak(dongu('CLOTHFlp_FlagFlapping_LOOP',d),500),a,.10,.1,.1)
    a,d=B('donma'); t=bas('sabaha buz' if DIL=='tr' else 'and by'); koy(alcak(dongu('WATRLap_WaterLapping_LOOP',t-a+.4),1500),a,.13,.1,.4); [koy(al('GLASBrk_WindowPaneSmallBreak',i%2,.70+.12*i,0,.5),t+.05+.26*i,.07+.012*i,.01,.25,pan=(-.4,.4)[i%2]) for i in range(5)]; koy(al('shimmer-short-bright'),t+.55,.10)
    a,d=B('kir'); 
    for i,z in enumerate(np.arange(.10,d-.1,.333)): koy(al('GLASImpt_GlassBottleDrop',i%2,.75+.08*(i%4),0,.35),a+z,.17,0,.15,pan=(-.4,.2,.45)[i%3]); koy(al('impact-light-firm'),a+z,.16)
    adim(a,d,.10)
    a,d=B('tasi'); adim(a,d,.22,.30); koy(al('HMNBrth_MaleBreathing',0,1,0,1.4),a+.3,.12,.1,.3)
    a,d=B('ic'); [koy(al('GLASImpt_GlassBottleDrop',i%2,.55,0,.4),a+.2+.5*i,.16,0,.2) for i in range(int(d/.5))]; [koy(al('VEGELeaf_MovementThroughBushes',i%2,1.2,0,.6),a+.1+.8*i,.14,.03,.2) for i in range(int(d/.8)+1)]; adim(a,d,.12)
    a,d=B('kapi'); kal('kapi',.42); [koy(al(n,i%2),a+z,.17,pan=p) for i,(n,z,p) in enumerate((('VOXLaff_Male01Laugh',.3,-.5),('VOXLaff_Male02Laugh',1.0,.5),('VOXLaff_Male01Laugh',2.4,.2),('VOXEfrt_Male01Effort',.12,.3)))]; [koy(al('click-clap-medium',0,.9+.05*(i%5)),a+.1+.13*i,.06,pan=(-.6,.6,0)[i%3]) for i in range(int(d/.13))]
    a,d=B('tasi2'); adim(a,d,.12); koy(al('MUSCStngr_AcousticGuitarPositive',0,.9),a,.10,0,.4)
    a,d=B('mutfak'); koy(al('DOORGlas_GlassDoorOpen',0,1.1),a+.05,.18); [koy(al('GLASImpt_GlassBottleDrop',i%2,1.5,0,.2),a+.9+.18*i,.10,0,.1) for i in range(3)]
    tm=SURE*.56; koy(al('click-snap-soft'),tm,.18); fon=Q.M.copy()
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'ses/{DIL}.wav','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32); v=v/np.abs(v).max(); v=v[:len(fon)]; e=np.abs(v); k=4800; z=np.array([e[i:i+k].max() for i in range(0,len(e),k)]); z=np.convolve(np.pad(z,3,mode='edge'),np.ones(7)/7,'valid'); z=np.interp(np.arange(len(fon)),np.arange(len(z))*k,z); fon*= (1-.45*np.clip(z*2.5,0,1))[:,None]; fon[:len(v)]+=.80*v[:,None]; Q.M=fon; Q.bitir(f'{DIL}_son.wav',-14)
else:
    from film_sz import C,T0,SURE
    Q.basla(SURE); T=dict(zip([c[0] for c in C],T0)); D=dict(C)
    koy(dongu('AMBHome_RoomTone_LOOP',SURE),0,.22,.02,.05); koy(alcak(dongu('CLOCKTick_ClockCreepy',SURE,1.) if 0 else dongu('AMBForst_Night_LOOP',SURE),1800),0,.05,.05,.05)
    a=T['baba']; [koy(al('PAPRHndl_BookPageTurns',i%3),a+.05+.62*i,.42) for i in range(5)]; koy(al('PAPRHndl_PaperCrumple',0),a+1.3,.30,pan=.3); koy(al('HMNBrth_MaleBreathing',0,.95,0,1.6),a+.7,.42,.05,.4); koy(al('OBJCoin_CoinDrop',0),a+2.1,.22,pan=.3)
    a=T['cocuk']; [koy(al('METLImpt_MetalObjDrop',i%3,1.5,0,.3),a+.15+.52*i,.20,0,.15) for i in range(4)]; koy(al('tone-ding-high'),a+.75,.30); [koy(al('mechanical-ratchet-light',0,1.1),a+.5+.8*i,.28) for i in range(2)]
    a=T['kadran']; [koy(al('mechanical-ratchet-light',0,1.+.05*i),a+.38+.128*i,.30) for i in range(7)]; [koy(al('mechanical-ratchet-light',0,1.05+.05*i),a+1.98+.16*i,.32) for i in range(5)]; koy(al('mechanical-latch-heavy'),a+2.42,.55); koy(al('tone-ding-mid'),a+2.85,.34)
    a=T['acil']; koy(al('WHSH_WhooshMedium',0,.7),a+.1,.45); koy(al('OBJLug_CaseOpen',0,.9),a+.05,.35); [koy(al('WHSH_WhooshSmall',i%2,.8+.08*i),a+.35+.27*i,.26,pan=(-.5,.5)[i%2]) for i in range(8)]; [koy(al('METLImpt_MetalObjDrop',i%3,1.8+.1*i,0,.25),a+.6+.27*i,.12,0,.15,pan=(.5,-.5)[i%2]) for i in range(7)]; koy(al('shimmer-short-bright'),a+2.9,.22); koy(dongu('MUSCChim_WindChimes_LOOP',2.2),a+2.9,.07,.4,.5)
    a=T['elde']; [koy(al('mechanical-ratchet-heavy',0,1.2),a+z,.42) for z in(.40,1.04,1.80)]; koy(al('mechanical-switch-heavy'),a+2.02,.60); koy(al('METLImpt_MetalHitSurface',0,1.1,0,.4),a+2.05,.32,0,.2); koy(al('tone-ding-mid',0,1.1),a+2.25,.26)
    a=T['topla']; koy(al('WHSH_WhooshMedium',0,1.3),a,.40); [koy(al('mechanical-latch-light',0,.9+.08*i),a+.25+.12*i,.34) for i in range(6)]; koy(al('OBJLug_CaseClose',0),a+D['topla']-.22,.60)
    a=T['sevinc']; koy(al('VOXLaff_Male01Laugh',0),a+.05,.42,pan=-.3); koy(al('VOXLaff_Male02Laugh',1,1.12),a+.55,.34,pan=.3); [koy(al('PAPRHndl_BookPageTurns',i%3,1.1),a+.05+.35*i,.30,pan=(-.5,.5)[i%2]) for i in range(6)]; koy(al('MUSCStngr_AcousticGuitarPositive',0),a+.1,.20)
    a=T['cep']; koy(al('click-button-firm'),a+.12,.40); koy(al('WHSH_WhooshSmall',0,.9),a+.42,.40); [koy(al('click-snap-medium',0,.9+.1*i),a+.6+.24*i,.34,pan=(-.4,.4)[i%2]) for i in range(6)]; koy(al('PLASImpt_PlasticObjDrop',0,1.2),a+.7,.16); koy(alcak(dongu('MACHMisc_MachineHum_LOOP',2.),900),a+1.2,.08,.4,.4)
    Q.bitir('sz_son.wav',-14)
