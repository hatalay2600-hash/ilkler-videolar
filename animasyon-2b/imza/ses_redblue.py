from ortak_ses import *; import film_redblue as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
CITY='citystreet3-36734'; FARM='birds-1-34180'; RT='room-tone-ambience-medium-control-low-hu-144046'; KAF='people-talking-at-cafe-ambience-482990'
P=[(CITY,.25),(FARM,.28),(KAF,.20),(RT,.25),(RT,.22),(RT,.22),(RT,.22),(RT,.22),(RT,.30),(CITY,.22),(RT,.28),(RT,.25),(RT,.25)]
for i,(f,v) in enumerate(P): oda(SB,i,f,v)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:])]
koy(al('car-horn-182474',0,1,0,1.),T[0]+.8,.08); koy(al('glass-tap-kenney'),T[2]+.6,.25)
[koy(al('coins-kenney',0,1+.05*i),T[j]+.5+.6*i,.14) for j in(5,6,7) for i in range(2)]
koy(al('foley-paper-touch'),T[11]+.4,.3)
bitir(ad)
