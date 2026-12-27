"""python3 toplu.py grup [ad parcasi ...]  -> /home/claude/toon/arsiv_tip/<grup>/NN.png (seffaf) ve onizleme"""
import sys,os,time,re; A=sys.argv[1:]; sys.argv=['x']
from tip3 import *; import karakterler as KR, traceback
def slug(s): return re.sub('[^a-z0-9]+','-',s.lower().translate(str.maketrans('çğıöşüâî','cgiosuai')).replace('i̇','i')).strip('-')
g=A[0]; sec=A[1:]; boy='--boy' in sec; sec=[q for q in sec if q[0]!='-']
for i,(ad,t) in enumerate(KR.K[g]):
    if sec and not any(q.lower() in slug(ad) for q in sec): continue
    d=f'/home/claude/toon/arsiv_tip/{slug(g)}'; os.makedirs(d,exist_ok=True); z=time.time()
    try: k,a=portre(t); cv2.imwrite(f'{d}/{slug(ad)}.png',a); 
    except Exception: print('HATA',ad); traceback.print_exc(limit=-3); continue
    if boy: cv2.imwrite(f'{d}/{slug(ad)}-boy.png',portre(t,520,900,True)[1])
print('BITTI',g)
