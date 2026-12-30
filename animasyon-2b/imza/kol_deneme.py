import sys,importlib; from motor import *
E_=[('salla',(-122,385),(210,-60)),('gogus',(-10,140),(20,150)),('bel',(-130,300),(130,300)),('kutu',(-104,240),(104,240)),('capraz',(110,160),(-110,190)),('yanak',(-80,-60),(80,-60)),('tut',(120,220),(190,200)),('isaret',(-122,385),(330,30)),('yukari',(-170,-300),(170,-300)),('omuz',(-230,150),(230,150)),('dusun',(60,250),(40,-10)),('cal',(-10,300),(205,170)),('alkis',(0,90),(10,95)),('karin',(-40,300),(40,310))]
k=Kagit(1); k.c.drawColor(skia.Color(240,225,190)); 
for i,(n,a,b) in enumerate(E_): x,y=150+(i%4)*262,470+(i//4)*480; insan(k,('romali','baba14','postaci','anne14','memur','percy','may')[i%7] if 0 else ('baba14','postaci','anne14','memur','nine','mudur','baba14')[i%7],x,y,.44,dict(sol=a,sag=b,dirsek=(1,-1),I=dict(gul=.5))); k.yaz(n,x,y+50,34,'#ffffff',8)
k.kaydet(sys.argv[1])
