from ortak_ses import *; import film_yasa as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
RT='room-tone-ambience-medium-control-low-hu-144046'; GEC='city-streets-by-night-ambient-atmosphere-270881'; TRF='paris-traffic-512142'; KAL='crowd-cheering-365132'; DEN='ocean-waves-531015'
P=[(RT,.3),(RT,.3),(RT,.28),(KAL,.1),(RT,.3),(DEN,.2),(TRF,.22),(TRF,.22),(RT,.26),(RT,.26),(RT,.26),(RT,.3)]
for i,(f,v) in enumerate(P): oda(SB,i,f,v)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:])]
koy(al('foley-fabric-touch'),T[0]+.5,.26); koy(al('page-turn-kenney'),T[1]+.1,.32); koy(al('impact-medium-hard'),T[1]+.6,.3)
koy(al('foley-paper-touch'),T[5]+.2,.3); koy(al('foley-paper-touch'),T[7]+.3,.28); koy(al('foley-fabric-touch'),T[10]+.2,.28)
bitir(ad)
