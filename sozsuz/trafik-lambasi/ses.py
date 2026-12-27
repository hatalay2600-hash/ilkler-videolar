import sys; sys.argv=['x']
from film import C,T0,SURE
from sesmotor import *
import sesmotor
basla(SURE); T={c[0]:t for c,t in zip(C,T0)}; DD=dict(C)
def tis(sure,g=1.):
    "gaz tislamasi: yaprak yagmuru kaydinin tizleri"
    x=dongu('RAINVege_ForestRain_LOOP',sure,1.6); return (x-alcak(x,3200))*g
def nal(t0,d,hiz,g,pan=0,tk=1.):
    for i,z in enumerate(np.arange(0,d,hiz)): koy(al('foley-wood-touch',0,1.5+.18*(i%3)),t0+z,g*(.7+.3*(i%2)),0,.03,pan); koy(al('FEETHmn_ShoeMetalWalk',i%3,1.35,0,.22),t0+z,g*.8,0,.08,pan)
for a in('koku','sis','puf','isli','fener','dur','gec','son'): koy(alcak(dongu('AMBUrbn_CityEuroDaytime_LOOP',DD[a]),700),T[a],.10,.03,.03)
for a in('kaos','bekle','polis','kur'): koy(dongu('AMBUrbn_CityEuroDaytime_LOOP',DD[a]),T[a],.17,.03,.03)
t=T['koku']; koy(tis(DD['koku']+DD['sis']+.62),t,.55,.05,.02); koy(al('HMNBrth_FemaleBreathing',0,.72,0,1.2),t+.25,.30,0,.2)
t=T['sis']; [koy(al('METLImpt_MetalHitSurface',i%3,1.3,0,.25),t+.25+i*.21,.10+.03*i,0,.1) for i in range(7)]
t=T['puf']; [koy(al('FEETHmn_ShoeMetalRun',i%3,1.),t+.05+i*.2,.34) for i in range(9)]; koy(al('cinematic-metal-big'),t+.62,.55); koy(al('impact-deep-soft'),t+.62,.95); koy(al('celebration-fireworks',0,.7,0,1.1),t+.62,.35,0,.4); koy(al('METLImpt_MetalObjDrop',0),t+1.75,.42); koy(al('METLImpt_MetalObjDrop',1,1.15),t+2.05,.30)
t=T['isli']; koy(al('METLImpt_MetalObjDrop',2,1.3),t+.35,.16); koy(al('TOONBoing_BounceCartoony',0),t+.75,.22); koy(al('HMNBrth_FemaleBreathing',1,.7,0,1.),t+1.25,.35,0,.3)
i0,i1=int((T['puf']+.45)*SR),int((T['puf']+2.4)*SR); rv=sesmotor.M[i0:i1][::-1].copy(); rv=np.stack([np.interp(np.arange(0,len(rv)-1,1.3),np.arange(len(rv)),rv[:,k]) for k in(0,1)],1).astype(np.float32); koy(rv,T['geri'],.75,.1,.05); koy(al('WHSH_WhooshMedium',0,.8),T['geri']+.1,.35)
t=T['kaos']; nal(t,3.2,.105,.17,-.2); nal(t+.12,1.6,.12,.30,.1); nal(t+1.0,2.1,.13,.24,.3); koy(al('ANMLHors_HorseNeigh',0),t+.42,.42); koy(dongu('WOODFric_LargeWoodMetalDrag',2.8,1.5),t+.1,.13,.1,.2); koy(al('WHSH_WhooshMedium',1),t+.35,.4); koy(al('VOXMale_Male01Hurt',0,1.05) if bul('VOXMale_Male01Hurt') else al('TOONBoing_BounceCartoony',0),t+.48,.2)
t=T['bekle']; nal(t,2.4,.11,.16); nal(t+.35,1.7,.115,.30,-.1); koy(al('WHSH_WhooshMedium',0),t+.75,.32); koy(dongu('WOODFric_LargeWoodMetalDrag',1.8,1.5),t+.4,.12,.1,.2)
t=T['polis']; nal(t,2.1,.1,.24); koy(al('ANMLHors_HorseNeigh',1 if len(bul('ANMLHors_HorseNeigh'))>1 else 0,1.1),t+.7,.32); koy(al('props-shop-bell'),t+.15,.16)
t=T['tren']; [koy(al('swish-soft',0,.6),t+z,.30+.0*z) for z in(0,.22,.45,.70,.98,1.32,1.72)]; koy(alcak(dongu('TRNElec_TrainPassby',2.2,.8),900),t,.42,.05,.7); koy(al('METLImpt_MetalHitSurface',0,.9),t+1.2,.35); koy(al('CHAINMvmt_ChainsCreepy',0,1.2,0,1.),t+1.3,.12,.1,.3); koy(tis(1.3),t+2.1,.42,.05,.9); koy(al('tone-ding-high'),t+2.45,.24); koy(dongu('AMBForst_Forest_LOOP',3.6),t,.12,.03,.03)
t=T['kur']; [(koy(al('impact-deep-soft',0,k),t+z,g),koy(al('cinematic-metal-big',0,1.5*k,0,.8),t+z,g*.4,0,.3),koy(al('METLImpt_MetalHitSurface',1,k),t+z,g*.5)) for z,g,k in((.33,.7,1.),(1.08,.4,1.3),(1.43,.45,1.5))]; koy(al('CHAINMvmt_ChainsCreepy',0,1.4,0,.5),t+1.5,.16,.02,.1); koy(al('METLImpt_MetalHitSurface',0,1.2),t+1.93,.28); koy(al('VOXLaff_Female02Laugh',0,1.28),t+2.1,.22)
t=T['fener']; koy(al('tone-ding-high',0,.9),t+.45,.28); koy(tis(2.05),t+.45,.10,.05,.05); koy(al('METLImpt_MetalHitSurface',0,1.1),t+1.5,.34); koy(al('CHAINMvmt_ChainsCreepy',0,1.4,0,.4),t+1.3,.16,.02,.1); koy(al('tone-ding-high',0,.68),t+1.55,.34)
t=T['dur']; nal(t,1.0,.11,.28,-.3); nal(t+1.0,.75,.19,.24); koy(al('METLImpt_MetalHitSurface',2,.9),t+.72,.40); koy(al('ANMLHors_HorseNeigh',0,.95),t+1.35,.30,pan=-.2); koy(al('WOODFric_CreaksCreepy',0,1.2,0,.6),t+1.3,.16,.03,.2)
t=T['gec']; [koy(al('FEETHmn_ShoeMetalWalk',i%4,.9+.1*(i%3)),t+.1+i*.235,.26,pan=(-.3,.0,.3)[i%3]) for i in range(16)]; koy(al('VOXLaff_Female02Laugh',2,1.28),t+.7,.22); koy(al('VOXLaff_Female01Laugh',1,.9),t+1.9,.15); koy(al('UIMisc_BelltreeUp',0),t+.1,.10)
t=T['son']; nal(t,2.0,.14,.12,.4); koy(tis(1.9),t+.5,.55,.8,.02); koy(al('HMNBrth_FemaleBreathing',0,.72,0,1.),t+1.35,.28,0,.1); [koy(al('METLImpt_MetalHitSurface',i%3,1.3,0,.25),t+1.5+i*.22,.10,0,.1) for i in range(4)]
bitir(); print(SURE)
