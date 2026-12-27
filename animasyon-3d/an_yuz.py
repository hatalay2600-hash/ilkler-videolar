import sys; et=sys.argv[1]; sys.argv=['x']
if et=='v1':
    import anime_v1; sys.modules['anime']=anime_v1
from an_dene import *
R=[]
for ad in KIS:
    sil(); k=Anime(**KIS[ad]); sahne_hazir(); zc=(k.C0[1]+.5*k.HH-k.yer)*.1
    for don,yz in((0,dict(gul=.3)),(32,dict(gul=.9,kkalk=.3)),(-32,dict(gul=.5,ac=.5,kkalk=.4)),(75,{})):
        kam((0,-3.0,zc),(0,0,zc-.03),210); k.koy(don=don,P=rahat(k),yuz=yz,bak=(0,0)); a=kare(k,yz,(0,0),430,560); A=a[...,3:]/255.; R.append((a[...,:3]*A+np.array([225,205,170])*(1-A)).astype(np.uint8))
cv2.imwrite(f'/tmp/yuz_{et}.png',np.vstack([np.hstack(R[:4]),np.hstack(R[4:])]))
