import sys; A=sys.argv[1:]; sys.argv=['x']
from tip3 import *; import karakterler as KR, copy, os
O='/home/claude/kapakis/k'; os.makedirs(O,exist_ok=True)
bul=lambda ad:next(copy.deepcopy(t) for g in KR.K.values() for a,t in g if a==ad)
IS=[('sair','Duygusal Şair',dict(ac=.9,acik=.4,kkalk=.6,gul=.3),0,-22),('tuccar','Bronz Tüccarı',dict(kin=1.0,gul=-.6),0,30),('comlekci','Çömlekçi',dict(kin=1.0,gul=-.6),0,-30),('avci','Avcı',dict(),1,24),('kahveci','Kahveci',dict(),0,10)]
for n,ad,f,b,d in IS:
    if A and n not in A: continue
    t=bul(ad); t.setdefault('ifade',{}); t['ifade'].update(f)
    if n=='avci': t['esya']=[]; t['poz']=dict(R='avucyan',L='avucyan',egil=6); d=-14
    cv2.imwrite(f'{O}/{n}.png',portre(t,*((780,1350) if b else (1240,920)),bool(b),2,d)[1]); print(n)
