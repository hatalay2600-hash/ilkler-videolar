from ortak_ses import *; import film_mandalina as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
BAH='birds-chirping-02-182502'; MAR='street-market-gap-france-483561'; KAF='people-talking-at-cafe-ambience-482990'; RT='room-tone-ambience-medium-control-low-hu-144046'
for i,(f,v) in enumerate([(BAH,.28),(MAR,.20),(KAF,.20),(RT,.25),(MAR,.22),('paris-traffic-512142',.25),(MAR,.22),(RT,.28),(BAH,.28),(RT,.25),(RT,.28),(RT,.28),(RT,.25)]): oda(SB,i,f,v)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:])]
koy(al('foley-fabric-touch'),T[0]+.6,.3); koy(al('glass-tap-kenney'),T[1]+.4,.25); koy(al('WOODImpt_LargeWoodDrop_OS',0,1.1),T[4]+.5,.25)
koy(al('05-horn-461679',0,1,0,1.5),T[5]+.4,.10); koy(al('WOODImpt_LargeWoodDrop_OS',0,.9),T[6]+.8,.25)
[koy(al('coins-kenney',0,1+.05*i),T[7]+.4+.6*i,.16) for i in range(3)]; koy(al('coins-kenney',0,.8),T[8]+.6,.2)
koy(al('foley-paper-touch'),T[10]+.3,.3); koy(al('coins-kenney',0,.9),T[11]+.4,.25)
bitir(ad)
