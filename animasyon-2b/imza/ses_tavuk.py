from ortak_ses import *; import film_tavuk as F
SB=kur(F,F.SB); T=SB; ad=F.A.d
KOY='birds-1-34180'; RT='room-tone-ambience-medium-control-low-hu-144046'; MAR='street-market-gap-france-483561'; TRF='paris-traffic-512142'
import glob,os
def var(n,alt): return n if glob.glob(f'/home/claude/sesler/wav/{n}*') else alt
KOY=var(KOY,RT); MAR=var(MAR,RT)
P=[(KOY,.24),(MAR,.22),(KOY,.22),(MAR,.22),(RT,.26),(RT,.26),(MAR,.2),(KOY,.22),(TRF,.22),(RT,.26),(KOY,.22),(MAR,.2)]
for i,(f,v) in enumerate(P): oda(SB,i,f,v)
[koy(al('SWSH_Swoosh_OS',i%4,1+.06*(i%3)),t-.06,.16) for i,t in enumerate(SB[1:])]
koy(al('door-closes-kenney'),T[0]+.9,.25)
koy(al('foley-paper-touch'),T[2]+.5,.28); koy(al('foley-paper-touch'),T[4]+1.2,.28); koy(al('page-turn-kenney'),T[5]+.3,.26)
[koy(al('coins-kenney',0,1-.05*i),T[7]+.3+.5*i,.12) for i in range(3)]; koy(al('foley-fabric-touch'),T[9]+.2,.28); koy(al('foley-fabric-touch'),T[10]+.3,.28)
bitir(ad)
