import sesmotor as Q,numpy as np,subprocess
from sesmotor import al,koy,dongu,alcak
def kur(F,SBx): Q.basla(F.A.SURE); return [a for _,a in SBx]+[F.A.SURE]
def oda(SB,i,ad,g,h=1.,lp=0): x=dongu(ad,SB[i+1]-SB[i]+.15,h); koy(alcak(x,lp) if lp else x,SB[i],g,.08,.12)
sna=lambda t,g=.28,h=1.:koy(al('click-snap-medium',0,h),t,g)
adim=lambda t0,d,ar,g=.16,tip='FEETHmn_ShoeDirtWalk_OS':[koy(al(tip,i%4),t0+z,g) for i,z in enumerate(np.arange(.05,d,ar))]
def bitir(ad,hedef=.30):
    fon=Q.M.copy(); v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{ad}/ses.wav','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32); v=(v/np.abs(v).max())[:len(fon)]; e=np.abs(v); k=4800; z=np.array([e[i:i+k].max() for i in range(0,len(e),k)]); z=np.convolve(np.pad(z,3,mode='edge'),np.ones(7)/7,'valid'); z=np.interp(np.arange(len(fon)),np.arange(len(z))*k,z)
    rm=lambda x:np.sqrt((x**2).mean()+1e-9); fon*=(1-.42*np.clip(z*2.5,0,1))[:,None]; g=min(1.2,rm(.82*v)/rm(fon.mean(1))*10**(-12.5/20)); fon*=g; print(ad,'fon carpani',round(g,2)); fon[:len(v)]+=.82*v[:,None]; Q.M=fon; Q.bitir(f'{ad}/son.wav',-14)
