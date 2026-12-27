import sys,cv2,numpy as np,glob; g=sys.argv[1]; ek=sys.argv[2:]
import karakterler as KR; from pathlib import Path; import re
slug=lambda s:re.sub('[^a-z0-9]+','-',s.lower().translate(str.maketrans('çğıöşüâî','cgiosuai')).replace('i̇','i')).strip('-')
R=[]
for ad,t in KR.K[g]:
    if ek and not any(e in slug(ad) for e in ek): continue
    p=f'/home/claude/toon/arsiv_tip/{slug(g)}/{slug(ad)}.png'; im=cv2.imread(p,-1)
    if im is None: continue
    A=im[...,3:]/255.; R.append((im[...,:3]*A+np.array([205,218,226])*(1-A)).astype(np.uint8))
n=min(4,len(R)); 
while len(R)%n: R.append(np.full_like(R[0],255))
r=np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]); cv2.imwrite('/tmp/r.jpg',cv2.resize(r,None,fx=min(1,2000/r.shape[1]),fy=min(1,2000/r.shape[1]),interpolation=cv2.INTER_AREA))
