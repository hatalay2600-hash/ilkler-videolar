import sys; sys.argv=['x']
from film import C,T0,SURE
from sesmotor import *
import sesmotor
basla(SURE); T={c[0]:t for c,t in zip(C,T0)}; DD=dict(C)
fis=lambda s,h=1.8:(lambda x:x-alcak(x,2600))(dongu('RAINVege_ForestRain_LOOP',s,h))
def cit(t0,d,n,g,sd=0):
    r=np.random.default_rng(sd); [koy(al('foley-wood-touch',0,float(r.uniform(1.6,2.6))),t0+float(r.uniform(0,d)),g*float(r.uniform(.4,1)),0,.03,float(r.uniform(-.3,.3))) for _ in range(n)]
def pat(t,g,h=1.): koy(al('impact-deep-soft',0,h),t,g); koy(al('celebration-fireworks',0,.8*h,0,.9),t,g*.55,0,.4); koy(al('impact-light-firm',0,.7*h),t,g*.8)
t=0; cit(0,6,46,.17,1); koy(alcak(dongu('RAINVege_ForestRain_LOOP',6.,.7),700),0,.14,.03,.2); [koy(al('swish-soft',0,.9),z,.36) for z in(.50,2.80)]; [koy(al('WOODImpt_LargeWoodDrop',0,1.7,0,.3),z,.36,0,.15) for z in(1.07,3.35)]; koy(fis(.85),1.08,.16,.3,.02); koy(fis(.65),3.36,.18,.2,.02); pat(1.9,.85,1.15); pat(4.0,1.,.95)
koy(al('VOXFem_Female01Hurt',0,1.05),2.0,.26); koy(al('VOXLaff_Female02Laugh',0,1.28),2.75,.24); koy(al('VOXLaff_Female01Laugh',1,.85),4.55,.2); koy(al('TOONBoing_BounceCartoony',0),2.02,.18); [koy(al('foley-wood-touch',0,.75),4.3+i*.13,.34) for i in range(9)]; koy(al('UIMisc_BelltreeUp',0),4.15,.14); koy(al('WHSH_WhooshMedium',0),5.75,.40)
t=T['sim']; koy(fis(2.1),t+.1,.24,.1,.02); cit(t+.1,2.,24,.18,2); koy(al('foley-glass-touch'),t+.35,.18); koy(al('foley-glass-touch',0,1.15),t+1.0,.15); pat(t+2.15,1.05,.72); koy(al('cinematic-metal-big',0,1.2,0,.9),t+2.15,.22,0,.4); [koy(al('GLASImpt_GlassBottleDrop',i),t+2.45+i*.22,.20) for i in range(2)]
t=T['yuz']; koy(al('HMNBrth_FemaleBreathing',1,.7,0,.9),t+.2,.32,0,.2); koy(al('tone-ding-high'),t+1.12,.20); koy(al('VOXLaff_Male') if bul('VOXLaff_Male') else al('VOXLaff_Female01Laugh',2,.72),t+1.15,.26); koy(al('WHSH_WhooshMedium',1),T['song']-.24,.40)
t=T['song']; r=np.random.default_rng(3); [ (koy(al('impact-light-firm',0,float(r.uniform(1.1,1.7))),t+.5+i*.085+float(r.uniform(0,.03)),float(r.uniform(.35,.6)),0,.05,float(r.uniform(-.25,.25))),koy(al('foley-wood-touch',0,float(r.uniform(.9,1.6))),t+.5+i*.085,.4)) for i in range(31)]; koy(fis(2.7),t+.45,.13,.1,.2); koy(al('VOXLaff_Female02Laugh',2,1.28),t+1.2,.22,pan=-.2); koy(al('VOXLaff_Female01Laugh',0),t+2.4,.16,pan=.3); [koy(al('foley-wood-touch',0,.75),t+1.25+i*.15,.26) for i in range(13)]; koy(fis(.7),t+3.2,.22,.1,.05); koy(al('WHSH_WhooshLarge') if bul('WHSH_WhooshLarge') else al('WHSH_WhooshMedium',0,.7),t+3.95,.55); koy(fis(.65),t+3.95,.42,.02,.05)
t=T['uc']; koy(fis(1.5,1.4),t,.40,.05,.5); koy(alcak(dongu('RAINVege_ForestRain_LOOP',1.5,1.),1200),t,.34,.05,.4); [koy(al('tone-ding-high',0,.8+.09*i),t+i*.243,.12) for i in range(6)]
t=T['sehir']; koy(alcak(dongu('AMBUrbn_CityEuroDaytime_LOOP',6.9),900),t,.10,.05,.1)
for i,(t0,g,h) in enumerate(((.35,1.,.8),(1.25,.6,1.),(1.55,.65,.92),(2.15,.6,1.1),(2.45,.55,1.),(2.75,.55,.9),(3.55,1.05,.7),(4.3,.5,1.1),(4.6,.5,.95),(5.1,.45,1.05),(5.5,.5,.9))): pat(t+t0,g,h); cit(t+t0+.35,.9,12,.13,20+i); (i in(0,1,3,7)) and koy(al('swish-soft',0,1.5),t+t0-.45,.2)
koy(al('UIMisc_BelltreeUp',0),t+3.55,.24); [koy(al('VOXLaff_Female02Laugh',k,h),t+z,.2) for z,k,h in((1.0,0,1.28),(4.1,2,1.2))]; koy(al('VOXLaff_Female01Laugh',2,.95),t+2.9,.17); [koy(al('foley-wood-touch',0,2.1),t+3.8+i*.055,.10,pan=(-.4,.4)[i%2]) for i in range(46)]
bitir(); print(SURE)
