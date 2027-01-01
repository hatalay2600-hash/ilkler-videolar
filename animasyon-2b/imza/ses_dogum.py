"""Dogum gunu son miks: Kokoro+muzik + ev ortam sesi, kopek, harf inisleri (boing), poof, parti patlangaci, alkis."""
import sesmotor as Q,numpy as np,json,subprocess
from sesmotor import al,koy,dongu
S=json.load(open('dogum/satirlar.json')); B=lambda m,k0=0:next(s for i,s in enumerate(S) if i>=k0 and s['metin'].startswith(m))
sure=S[-1]['son']+1.4; Q.basla(sure)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','dogum/karisim.wav','-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2); koy(x,0,1.0)
koy(dongu('AMBHome_RoomTone_LOOP',sure),0,.08,1,2)
koy(al('ANMLDog_DogBark_OS',0,1.35),1.1,.18); koy(al('TOONBoing_BounceCartoony_OS',0,1.1),1.0,.22)
for s in S:
    if s['kim']=='Y': koy(al('TOONBoing_BounceCartoony_OS',len(s['metin']),1.25),s['bas']-.08,.16)
for m,dt in(('Cake! A yummy',-.1),('Party hats',-.1),('D-R-U-M',-.3),('S-T-A-R',-.3),('B-E-D',.95)): koy(al('MAGSpel_MagicSpell_OS',0),B(m)['bas']+dt,.14)
koy(al('celebration-popper',0),1.2,.2); koy(al('celebration-confetti',0),B('Party hats')['bas']+.3,.12)
koy(al('celebration-applause-small',0),B('Now you are one')['son']-.5,.14)
koy(al('ANMLDog_DogBark_OS',1,1.4),B('I think Biscuit')['son']+.1,.16); koy(al('pop-large-out',0),B('Open it')['bas']+.6,.2)
hs=B('Now you are one')['bas']+1.2; koy(al('ANMLDog_DogBark_OS',2,1.6),hs,.14)
Q.bitir('dogum/son.wav',-14)
