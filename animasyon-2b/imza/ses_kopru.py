from ortak_ses import *; import film_kopru as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
GEC='city-streets-by-night-ambient-atmosphere-270881'; DEN='ocean-waves-531015'; TRF='paris-traffic-512142'; RT='room-tone-ambience-medium-control-low-hu-144046'
P=[(GEC,.26),(GEC,.26),(GEC,.24),(DEN,.24),(RT,.28),(TRF,.22),(RT,.25),(RT,.25),(RT,.25),(TRF,.24),(TRF,.24),(RT,.28),(RT,.28),(DEN,.22),(TRF,.24),(TRF,.22)]
for i,(f,v) in enumerate(P): oda(SB,i,f,v)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:])]
[koy(al('coins-kenney',0,1-.05*i),T[0]+.3+.6*i,.14) for i in range(3)]
koy(al('foley-paper-touch'),T[1]+1.4,.3); koy(al('foley-paper-touch'),T[3]+1.6,.3)
koy(al('foley-fabric-touch'),T[4]+.4,.3); [koy(al('coins-kenney',0,1.05),T[5]+.5+.8*i,.13) for i in range(3)]
koy(al('page-turn-kenney'),T[6]+.3,.3); koy(al('impact-light-hard'),T[7]+1.2,.3)
koy(al('car-door-handle-50697'),T[9]+.2,.3); koy(al('car-horn-182474'),T[10]+.1,.18); koy(al('car-horn-182474'),T[10]+1.3,.16)
koy(al('impact-medium-hard'),T[11]+.6,.32); koy(al('page-turn-kenney'),T[12]+.2,.3); koy(al('foley-paper-touch'),T[13]+.4,.3)
koy(al('05-horn-461679'),T[14]+1.0,.14)
bitir(ad)
