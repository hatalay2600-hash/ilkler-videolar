"""Ciftlik bolumu son miks: Kokoro+muzik karisimi + gercek ciftlik ortam sesi ve hayvan kayitlari (Oculus Audio Pack, CC BY 4.0)"""
import sesmotor as Q,numpy as np,json,subprocess
from sesmotor import al,koy,dongu
S=json.load(open('ciftlik/satirlar.json')); bul=lambda m:next(s for s in S if s['metin'].startswith(m))
sure=S[-1]['son']+1.4; Q.basla(sure)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','ciftlik/karisim.wav','-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2); koy(x,0,1.0)
koy(dongu('AMBFarm_FarmGeneric_LOOP',sure),0,.07,1,2); koy(dongu('WINDVege_LightWindTreesBirds_LOOP',sure),0,.05,1,2)
H=lambda m,dt=-.35:bul(m)['bas']+dt
koy(al('BIRDFowl_Chicken_OS',0),.9,.16); koy(al('BIRDFowl_Chicken_OS',0,1.1),H('Buk-buk! I am'),.2); koy(al('BIRDFowl_Chicken_OS',0,1.2),H('Is your ball in the hen')+.9,.22)
koy(al('BIRDFowl_Duck_OS',0),H('Quack, quack! I am'),.2); koy(al('BIRDFowl_Duck_OS',0,1.1),H('Biscuit, the ball is not in the pond')-1.2,.12)
koy(al('ANMLFarm_Sheep_OS',0),H('Baa! I am a sheep'),.18); koy(al('ANMLFarm_Sheep_OS',1,1.35),H('Here it is!'),.2)
koy(al('ANMLFarm_PigSqueal_OS',0),H('Oink, oink!'),.14); koy(al('ANMLFarm_PigSqueal_OS',1,1.1),H('Oh no, Biscuit')-.5,.1)
koy(al('ANMLHors_HorseNeigh_OS',0),H('Neigh!'),.18); koy(al('ANMLHors_HorseNeighAmbient_OS',0),H('Hop on')+2.5,.1)
for m,d in(('Biscuit, look!',.6),('Biscuit, your ball is not here',1.4),('Bye bye, Leo',.4)): koy(al('ANMLDog_DogBark_OS',0,1.35),H(m,d),.18)
koy(al('TOONBoing_BounceCartoony_OS',0,1.1),.5,.25); koy(al('TOONBoing_BounceCartoony_OS',1,1.2),H('Here it is!',-.15),.3)
for m in('Moo, moo','Cluck, cluck','Quack, quack, paddle','Baa, baa','Splish','Clip, clop','Moo, buk-buk'): koy(al('SWSH_Swoosh_OS',0),H(m,-.5),.12)
Q.bitir('ciftlik/son.wav',-14)
