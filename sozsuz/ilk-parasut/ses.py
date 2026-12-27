import sys; sys.argv=['x']
from film import C,T0,SURE
from sesmotor import *
import sesmotor
basla(SURE); T={c[0]:t for c,t in zip(C,T0)}; DD=dict(C)
def ruz(sure,f=900,hiz=1.): return alcak(dongu('RAINVege_ForestRain_LOOP',sure,hiz),f)
t=0; koy(ruz(3.4,500,.7),0,.38,.05,.05); [koy(al('WOODFric_CreaksCreepy',i,1.,.0,.8),.15+i*.9,.20,.05,.2) for i in range(2)]; koy(al('HMNBrth_FemaleBreathing',0,.8,0,.9),.35,.34,0,.2); koy(al('WATRBubl_WaterBubbles',0,.8,0,.22),1.18,.34,0,.08)
t=T['ip']; [koy(al('foley-card-slide',0,.8),t+.05+i*.15,.40) for i in range(6)]; koy(al('impact-light-firm',0,.8),t+.92,.8); koy(al('swish-soft',0,.8),t+.92,.55); koy(al('WHSH_WhooshMedium',0,.8),t+1.0,.45)
t=T['dus']; x=ruz(DD['dus']+.45,2200,1.2); koy(x*np.linspace(.35,1.,len(x),dtype=np.float32)[:,None],t,.85,.05,.04); koy(al('VOXScrm_Male') if bul('VOXScrm_Male') else al('VOXEfrt_Male') if bul('VOXEfrt_Male') else al('WHSH_WhooshMedium',1),t+.25,.42)
t=T['alt']; koy(dongu('AMBForst_ForestBirds',DD['alt']),t,.16,.03,.03); koy(al('VOXFem_Female01Hurt',1),t+.15,.34,pan=.1); koy(al('swish-soft',0,.6),t+.4,.3)
t=T['ac']; koy(ruz(.42,2400,1.3),t,.8,.02,.04); koy(al('impact-deep-soft',0,1.2),t+.40,.85); koy(al('CLOTHMvmt_ClothingMovement',0,.7),t+.36,.9); koy(al('WHSH_WhooshMedium',1,.8),t+.38,.5); koy(ruz(1.1,500,.8),t+.45,.36,.1,.05)
t=T['sal']; koy(ruz(3.3,520,.8),t,.36,.05,.05); [koy(al('WHSH_WhooshMedium',i%2,.62),t+.2+i*1.013,.42,.15,.3,(-.35,.35)[i%2]) for i in range(3)]; [koy(al('WOODFric_CreaksCreepy',i,1.1,0,.8),t+.3+i*.95,.24,.05,.2) for i in range(3)]; [koy(al('BIRDFowl_Duck',0,.72),t+z,.34) for z in(.75,1.35)]
t=T['kos']; koy(dongu('AMBForst_ForestBirds',DD['kos']+DD['kon']),t,.13,.03,.03); [koy(al('FEETHmn_ShoeMetalRun',i%4,.8+.1*(i%3)),t+i*.09,.20,pan=(-.3,0,.3)[i%3]) for i in range(22)]; koy(al('VOXFem_Female01Hurt',0,1.05),t+.3,.26); koy(al('VOXLaff_Female02Laugh',0,1.28),t+1.1,.18); koy(al('WHSH_WhooshMedium',0,.7),t+.5,.34)
t=T['kon']; koy(al('WHSH_WhooshMedium',1,.8),t+.02,.4); [(koy(al('impact-deep-soft',0,k),t+z,g),koy(al('WOODImpt_LargeWoodDrop',0,1.2*k,0,.5),t+z,g*.6,0,.2)) for z,g,k in((.35,.85,1.),(.70,.5,1.2),(1.05,.3,1.4))]; koy(al('WOODFric_LargeWoodMetalDrag',0,1.1,0,.6),t+.8,.26,.03,.2); koy(al('CLOTHMvmt_ClothingMovement',0,.7),t+.9,.6)
t=T['son']; koy(al('TOONBoing_BounceCartoony',0),t+.05,.20); [koy(al(a,k,h),t+z,g) for a,k,h,z,g in(('VOXLaff_Female01Laugh',1,.95,.2,.25),('VOXLaff_Female02Laugh',2,1.28,.5,.24),('VOXLaff_Female01Laugh',2,1.05,1.0,.22))]; koy(al('UIMisc_BelltreeUp',0),t+.1,.16); [koy(al('foley-wood-touch',0,2.0+.35*np.random.default_rng(i).random()),t+.15+i*.05,.16*(1 if i<30 else .6),pan=(-.4,0,.4)[i%3]) for i in range(42)]; koy(dongu('AMBForst_ForestBirds',2.4),t,.12,.03,.05)
bitir(); print(SURE)
