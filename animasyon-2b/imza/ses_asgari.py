from ortak_ses import *; import film_asgari as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
KAF='people-talking-at-cafe-ambience-482990'; RT='room-tone-ambience-medium-control-low-hu-144046'; FAB='steam-train-leaving-moor-st-station-125211'; MAR='street-market-gap-france-483561'
P=[(RT,.28),(RT,.28),(KAF,.22),(KAF,.22),(RT,.25),(RT,.25),(RT,.25),(RT,.25),(RT,.28),(RT,.25),(RT,.25),(RT,.25),(KAF,.24),(MAR,.24),(MAR,.22),(KAF,.20)]
for i,(f,v) in enumerate(P): oda(SB,i,f,v)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:])]
koy(al('page-turn-kenney'),T[1]+.3,.3); koy(al('glass-tap-kenney'),T[2]+.5,.25)
[koy(al('WOODImpt_LargeWoodDrop_OS',0,1.2),T[3]+.15+i*.9,.35) for i in range(2)]; koy(al('glass-knock-kenney'),T[3]+.2,.3)
koy(al('foley-paper-touch'),T[5]+.3,.25); koy(al('foley-paper-touch'),T[7]+.3,.25)
[koy(al('coins-kenney',0,1-.05*i),T[8]+.4+.7*i,.14) for i in range(3)]
koy(al('foley-fabric-touch'),T[9]+.4,.3); koy(al('foley-paper-touch'),T[10]+.3,.3); koy(al('glass-knock-kenney'),T[12]+.4,.3)
bitir(ad)
