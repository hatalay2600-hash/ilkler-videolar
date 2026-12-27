from cz_arsiv import *; from hareket import *; import toon, copy
for o in list(bpy.data.objects):
    if o.type=='MESH': bpy.data.objects.remove(o)
S.render.film_transparent=True; S.render.image_settings.color_mode='RGBA'; kam((-.35,-5.1,1.05),(0,0,.80),92)
def tip(ek,**k): t=copy.deepcopy(ERKEK); t['hedef']+=ek; t.update(k); return t
L=[('usta',dict()),
 ('cirak',dict(T=tip([('mouth/mouth-scale-horiz-incr',.25),('mouth/mouth-trans-down',.7),('nose/nose-trans-up',.45),('nose/nose-point-up',.15),('mouth/mouth-laugh-lines-out',-.9),('head/head-round',.6),('ears/l-ear-scale-incr',.6),('ears/r-ear-scale-incr',.6)],kafa=1.74,goz=1.85,bacak=.74,tepe=1.16),ten=(.88,.53,.36),goz=(.03,.09,.05),sac=(.24,.085,.018),tunik=(.035,.17,.23),pant=(.17,.10,.05),kus=(.50,.26,.04),sakal=False,tohum=5)),
 ('bilge',dict(T=tip([(M+'caucasian-male-old',.75),('nose/nose-hump-incr',.8),('nose/nose-scale-vert-incr',.7),('stomach/stomach-tone-decr',.6),('universal' and M+'universal-male-old-averagemuscle-maxweight',.35)],kafa=1.58,goz=1.6,acik=1.0),ten=(.80,.44,.29),goz=(.05,.09,.16),sac=(.62,.60,.56),tunik=(.17,.035,.10),pant=(.06,.05,.05),kus=(.60,.40,.10),tohum=9))]
import sys
for ad,kw in L:
    for o in list(bpy.data.objects):
        if o.type=='MESH': bpy.data.objects.remove(o)
    k=Kisi(**kw); g=dict(usta=('konus',20),cirak=('selam',18),bilge=('dusun',28))[ad]; k.koy(don=dict(usta=6,cirak=-8,bilge=14)[ad],**HZ[g[0]][0](k,g[1])); cizgi.kur(); hazir(k); cz(f'/home/claude/toon/ck_{ad}.png',900,1370)
