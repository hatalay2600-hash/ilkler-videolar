from dene import *; from hareket import *
import os
S.render.film_transparent=True; S.render.image_settings.color_mode='RGBA'
kam((-.9,-5.1,1.05),(0,0,.80),92)
UZ=dict(yuru=24,selam=40,konus=44,sasir=34,gul=36); W=sys.argv[1:] or list(UZ)
for a in W:
    os.makedirs(f'arsiv/usta/{a}',exist_ok=True)
    for f in range(UZ[a]):
        y=f'/home/claude/toon/arsiv/usta/{a}/{f:03d}.png'
        if os.path.exists(y): continue
        g=HZ[a][0]; k.koy(don=68 if a=='yuru' else 0,**(g(k,f) if a=='yuru' else g(k,f,UZ[a]))); ciz(y,600,914,8)
print('BITTI')
