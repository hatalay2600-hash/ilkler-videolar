from ortak_ses import *; import film_taxrich as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
CITY='citystreet3-36734'; NGT='city-streets-by-night-ambient-atmosphere-270881'; RT='room-tone-ambience-medium-control-low-hu-144046'; SEA='ocean-waves-531015'; KAF='people-talking-at-cafe-ambience-482990'
P=[(CITY,.28),(NGT,.25),(RT,.25),(RT,.25),(RT,.25),(RT,.25),(RT,.25),('crowd-cheering-365132',.12),(SEA,.26),(SEA,.26),(RT,.25),('crowd-cheering-365132',.12),(NGT,.25),(KAF,.20)]
for i,(f,v) in enumerate(P): oda(SB,i,f,v)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:])]
koy(al('foley-paper-touch'),T[1]+.4,.3); koy(al('bell-hit-kenney'),T[7]+.2,.25); koy(al('bell-hit-kenney'),T[11]+.2,.25)
[koy(al('coins-kenney',0,1+.05*i),T[9]+.5+.6*i,.14) for i in range(3)]; koy(al('glass-tap-kenney'),T[13]+.5,.25)
bitir(ad)
