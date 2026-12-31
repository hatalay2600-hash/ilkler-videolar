"""uzun bolum sesleri icin ortak yardimcilar: baslat(F) sonra T('c5') = sahne basi, D('c5') = sahne suresi"""
import math; from ortak_ses import *; import ortak_ses as O
def baslat(F):
    global SB,AD,b; SB=kur(F,F.SB); AD=[f.__name__ for f,_ in F.SB]; b=F.bs; koy(dongu('AMBForst_Night_LOOP',F.A.SURE),0,.05,.05,.05); koy(dongu('AMBHome_RoomTone_LOOP',F.A.SURE),0,.09,.05,.05); [koy(al('SWSH_Swoosh_OS',i%4,.9+.05*(i%3)),t-.06,.10) for i,t in enumerate(SB[1:-1])]
T=lambda a:SB[AD.index(a)]
D=lambda a:SB[AD.index(a)+1]-SB[AD.index(a)]
def ort(ses,g,*ad,lp=0,h=1.):
    for a in ad: x=dongu(ses,D(a)+.15,h); koy(alcak(x,lp) if lp else x,T(a),g,.1,.14)
def ates(g,*ad):
    for a in ad:
        r=np.random.default_rng(AD.index(a)); koy(alcak(dongu('MACHFan_Fan_LOOP',D(a)+.1),420),T(a),g*.35,.1,.15); [koy(al('click-snap-soft',0,r.uniform(.5,1.4)),T(a)+z,g*r.uniform(.3,1.)) for z in np.arange(.1,D(a)-.1,.13) if r.random()<.55]
orman=lambda g,*a:ort('AMBForst_ForestBirds_OS',g,*a); gece=lambda g,*a:ort('AMBForst_Night_LOOP',g,*a); deniz=lambda g,*a:ort('AMBSea_BeachWavesStonesBirds_LOOP',g,*a); acik=lambda g,*a:ort('WATRWave_OceanWaves_LOOP',g,*a); oda_=lambda g,*a:ort('AMBHome_RoomTone_LOOP',g,*a); yag=lambda g,*a:ort('RAINVege_ForestRain_LOOP',g,*a); ruz=lambda g,*a:ort('AMBSea_BeachWavesStonesBirds_LOOP',g*1.6,*a,lp=260)
def e_(s,t,g=.3,h=1.,k=0,sur=None,fo=.08): koy(al_(s,k,h,0,sur),t,g,0,fo)
tas_=lambda t,g=.35,h=.8:(e_('CERMImpt_CeramicSmallImpact_OS',t,g,h,0,.25),e_('impact-light-firm',t,g*.5,.8))
pat=lambda t,g=.26,h=1.:e_('pop-medium-in',t,g,h); isil=lambda t,g=.18,h=1.:e_('shimmer-short-bright',t,g,h); tok=lambda t,g=.35,h=1.:e_('foley-wood-touch',t,g,h); kum=lambda t,g=.25,h=1.:e_('CLOTHMvmt_ClothingMovement_OS',t,g,h,int(t*7)%4,.45)
yuru_=lambda a,ar=.40,g=.24,tip='FEETHmn_ShoeDirtWalk_OS':adim(T(a),D(a)-.05,ar,g,tip)
nefes=lambda t,g=.35,h=.7:e_('HMNBrth_MaleBreathing_OS',t,g,h,0,1.3,.4)
hat=lambda t,g=.3:e_('impact-medium-firm',t,g*.8,1.,0,.35)
def al_(s,k,h,ss,sur):
    if s.startswith('INSGuitar'):
        import glob,sesmotor as Q; d=s.split('_'); f=[x for x in glob.glob(Q.SFX+'/**/'+s+'*',recursive=True)]; assert f,s; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f[0]]+(['-t',str(sur)] if sur else [])+['-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); return x/max(1e-6,np.abs(x).max())
    return al(s,k,h,ss,sur)
import subprocess
