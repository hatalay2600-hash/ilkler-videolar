cd /home/claude/otomat; q=$1; o=$2; shift 2
for s in "$@"; do t=$SECONDS; timeout 1500 python3 s.py $s $q $o 2>&1 | grep -E "Error|line " ; echo $s $((SECONDS-t))s; done
python3 - <<'P'
import cv2,numpy as np,os
L=[]
for a in('otomat','kesit','tapinak','atolye','modern'):
    p=f'/home/claude/otomat/video/public/{a}.jpg'
    if os.path.exists(p): i=cv2.imread(p);L.append(cv2.resize(i,(int(i.shape[1]*900/i.shape[0]),900)))
if L: cv2.imwrite('/tmp/o.jpg',np.hstack(L))
P
