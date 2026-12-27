import sys,os; IS=sys.argv[1:]; sys.argv=['x']
from an_dene import *
def calis(ad,liste):
    sil(); k=Anime(**KIS[ad]); sahne_hazir(); kam((-.9,-5.1,1.05),(0,0,.84),90)
    for a,n in liste:
        os.makedirs(f'arsiv_an/{ad}/{a}',exist_ok=True)
        for f in range(0,n,2):
            y=f'arsiv_an/{ad}/{a}/{f:03d}.png'
            if os.path.exists(y): continue
            g=HZ[a][0]; q=g(k,f) if a=='yuru' else g(k,f,n); k.koy(don=68 if a=='yuru' else 0,**q); cv2.imwrite(y,kare(k,q['yuz'],q['bak'],620,900))
calis('usta',[('yuru',24),('selam',40),('konus',44)]); calis('kiz',[('yuru',24),('sasir',34),('gul',36),('selam',40)]); print('BITTI')
