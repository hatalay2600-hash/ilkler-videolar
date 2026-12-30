import sesmotor as Q,numpy as np,subprocess
from sesmotor import al,koy,dongu,alcak
import film as F
SB=[a for _,a in F.SB]+[F.SURE]; b=F.bs; Q.basla(F.SURE)
def oda(i,ad,g,h=1.,lp=0): x=dongu(ad,SB[i+1]-SB[i]+.15,h); koy(alcak(x,lp) if lp else x,SB[i],g,.08,.12)
for i in(0,2,3,6,7,9,11): oda(i,'MACHMisc_MachineHum_LOOP',.22,1,1200); oda(i,'AMBHome_RoomTone_LOOP',.2)
oda(1,'AMBUrbn_CityAmerican_LOOP',.42); oda(4,'AMBHome_RoomTone_LOOP',.3); oda(5,'AMBUrbn_CityAmerican_LOOP',.25); oda(8,'AMBHome_RoomTone_LOOP',.3); oda(10,'WATRBubl_WaterBubbles_LOOP',.26); oda(12,'AMBHome_RoomTone_LOOP',.3); oda(13,'AMBHome_RoomTone_LOOP',.3); oda(14,'AMBHome_RoomTone_LOOP',.3); oda(15,'AMBHome_RoomTone_LOOP',.3)
for i,t in enumerate(SB[1:-1]): koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.20)
sna=lambda t,g=.28,h=1.:koy(al('click-snap-medium',0,h),t,g)
adim=lambda t0,d,ar,g=.16,tip='FEETHmn_ShoeWoodWalk_OS':[koy(al(tip,i%4),t0+z,g) for i,z in enumerate(np.arange(.05,d,ar))]
# 0 sok
koy(al('CLOTHMvmt_ClothingMovement_OS',0),.0,.3); koy(al('GORESqsh_BloodSquishSlimy_OS',0,1.3,0,.3),.62,.22); koy(al('TOONBoing_BounceCartoony_OS',0),.66,.20); sna(b('soba')-.1,.35); sna(b('ateş.')-.1,.35); [koy(al('METLFric_ScratchCreepy_OS',0,1.8,0,.12),t+.12,.12) for t in(b('soba'),b('ateş.'))]; koy(alcak(dongu('AMBForst_Forest_LOOP',.6),900),b('ateş.'),.0)
# 1 sokak
koy(dongu('VEHCar_CarEngineSlow_LOOP',SB[2]-SB[1]),SB[1],.24,.1,.2); koy(al('impact-light-firm'),SB[1]+.15,.35)
# 2 lab
adim(SB[2],1.3,.29); sna(SB[2]+.2); koy(al('GLASImpt_GlassBottleDrop_OS',0,1.6,0,.2),SB[2]+1.6,.10); koy(al('shimmer-short-bright'),SB[2]+1.65,.12)
# 3 soru
[sna(SB[3]+z,.3,1+.15*i) for i,z in enumerate((.05,.3,.5))]; koy(al('MUSCStngr_BanjoHumorous_OS',0),SB[3]+.05,.14,0,.5)
# 4 silme
[koy(al('CLOTHMvmt_ClothingMovement_OS',i%3,1.3,0,.25),SB[4]+.1+.24*i,.3) for i in range(7)]; adim(SB[4]+1.8,.8,.28)
# 5 cocuk
adim(SB[5],SB[6]-SB[5],.185,.24,'FEETHmn_ShoeConcreteRun_OS'); koy(al('HMNBrth_MaleBreathing_OS',0,1.3,0,1.2),SB[5]+.1,.10); koy(al('PAPRHndl_PaperCrumple_OS',0),SB[5]+.3,.2)
# 6 misir
p0=b('mısırlar')-.05; koy(al('PAPRHndl_PaperCrumple_OS',1),SB[6]+.4,.22); r=np.random.default_rng(1); [koy(al('click-snap-medium' if i%2 else 'PLASImpt_PlasticCupDrop_OS',i%3,r.uniform(.9,1.6),0,.12),p0+i*.045+r.uniform(0,.03),r.uniform(.15,.32),pan=r.uniform(-.7,.7)) for i in range(34)]; koy(al('VOXLaff_Male02Laugh_OS',0),p0+.7,.10)
# 7 yumurta
koy(al('CERMImpt_CeramicSmallImpact_OS',0),SB[7]+1.05,.28); e=b('iyice'); [koy(al('CERMImpt_CeramicSmallImpact_OS',i%3,1.5,0,.1),e+.13*i,.12+.015*i) for i in range(int((SB[8]-e)/.13))]
# 8 patlama
t=SB[8]; koy(al('impact-light-firm',0,.55),t,.8); koy(al('GORESqsh_BloodSquishSlimy_OS',1,.9,0,.6),t+.02,.5); koy(al('GLASBrk_WindowPaneSmallBreak_OS',0,1.3,0,.5),t+.03,.18); koy(al('FGHTImpt_PunchHarder_OS',0,.7),t,.5); [koy(al('GORESqsh_BloodSquishSlimy_OS',i%2,1.5,0,.2),t+.7+.35*i,.12) for i in range(2)]
# 9 dalga
koy(al('LASRGun_LaserShootUI_OS',0,.35),SB[9],.08); koy(alcak(dongu('MACHFan_Fan_LOOP',SB[10]-SB[9]),500),SB[9],.18,.2,.2); sna(b('görünmeyen'))
# 10 su
[koy(al('WATRLap_WaterLapping_LOOP',0,1.5+.1*(i%3),.3*i%2,.16),SB[10]+z,.12+.04*i/8) for i,z in enumerate(np.linspace(.3,3.3,16))]; koy(al('UIMisc_BelltreeUp_OS',0),b('ısınıyor.')-.5,.10)
# 11 kutu
koy(al('METLImpt_MetalHitSurface_OS',0,.8),SB[11]+.45,.4); [koy(al('METLImpt_HammerAnvil_OS',i%2,1.2,0,.35),SB[11]+.9+.68*i,.10) for i in range(4)]; [koy(al('mechanical-ratchet-light',0,1.),SB[11]+1.1+.35*i,.22) for i in range(6)]
# 12 dev
t=SB[12]; koy(al('impact-light-firm',0,.45),t+.38,.9); koy(al('METLImpt_BucketDrop_OS',0,.6),t+.38,.45); koy(al('CREAHmn_GiantEffort_OS',0) if 0 else al('METLImpt_MetalHitSurface_OS',1,.5),t+.39,.35); adim(t+.5,.5,.25); koy(al('mechanical-ratchet-light',0,1.4),b('İnsan'),.3); t=b('üç'); koy(al('impact-light-firm',0,.7),t,.5)
# 13 kapi
t=SB[13]; koy(al('METLFric_ScratchCreepy_OS',0,.8,0,.6),t,.14); koy(al('METLImpt_MetalHitSurface_OS',2,.7),t+.45,.5); [koy(al('METLImpt_MetalObjDrop_OS',i%3,.8,0,.2),t+.7+.36*i,.14) for i in range(4)]; koy(al('VOXEfrt_Male02Effort_OS',0),t+.5,.2); koy(al('VOXEfrt_Male01Effort_OS',0),t+1.4,.17)
# 14 kucul
[koy(al('TOONBoing_BounceCartoony_OS',0,1.1+.25*i),t,.28) for i,t in enumerate((b('küçüldü,',0),b('küçüldü,',1)))]; t=b('üstüne'); koy(al('SWSH_Swoosh_OS',1),t-.05,.3); koy(al('PLASImpt_PlasticObjDrop_OS',0,.8),t+.36,.4); koy(al('CERMImpt_CeramicSmallImpact_OS',1),t+.37,.2)
# 15
koy(al('tone-ding-high'),SB[15]+.05,.5); [koy(al('PLASImpt_PlasticCupDrop_OS',i%3,1.5,0,.1),SB[15]+.35+.16*i,.12) for i in range(8)]; koy(al('MUSCStngr_AcousticGuitarPositive_OS',0),SB[15]+.3,.14,0,.4)
fon=Q.M.copy(); v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','ses.wav','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32); v=(v/np.abs(v).max())[:len(fon)]; e=np.abs(v); k=4800; z=np.array([e[i:i+k].max() for i in range(0,len(e),k)]); z=np.convolve(np.pad(z,3,mode='edge'),np.ones(7)/7,'valid'); z=np.interp(np.arange(len(fon)),np.arange(len(z))*k,z)
rm=lambda x:np.sqrt((x**2).mean()+1e-9); print('konusma/efekt dB',20*np.log10(rm(v)/rm(fon.mean(1)))); fon*=(1-.42*np.clip(z*2.5,0,1))[:,None]*.30; fon[:len(v)]+=.82*v[:,None]; print('sonra',20*np.log10(rm(.82*v)/rm(fon.mean(1)-.82*np.pad(v,(0,len(fon)-len(v)))))); Q.M=fon; Q.bitir('son.wav',-14)
