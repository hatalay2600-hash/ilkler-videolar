from ortak_ses import *; import film_tarife as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
GEC='city-streets-by-night-ambient-atmosphere-270881'; TRF='paris-traffic-512142'; RT='room-tone-ambience-medium-control-low-hu-144046'; KAL='crowd-cheering-365132'
P=[(GEC,.26),(TRF,.24),(RT,.26),(RT,.28),(RT,.25),(RT,.26),(RT,.26),(RT,.25),(KAL,.12),(TRF,.2),(RT,.26),(RT,.26),(TRF,.24),(RT,.26)]
for i,(f,v) in enumerate(P): oda(SB,i,f,v)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:])]
koy(al('ding-ding-small-bell-173932'),T[0]+.6,.14); koy(al('foley-paper-touch'),T[1]+1.6,.3); koy(al('glass-tap-kenney'),T[2]+.4,.22)
koy(al('foley-fabric-touch'),T[5]+.3,.28); koy(al('foley-paper-touch'),T[6]+.6,.3); koy(al('page-turn-kenney'),T[6]+1.8,.28)
koy(al('impact-light-hard'),T[9]+.3,.28); koy(al('car-horn-182474'),T[12]+.6,.14); koy(al('coins-kenney'),T[13]+.5,.14)
bitir(ad)
