import sys; sys.argv=['x','tr']
from film import *
KP='/root/x'
def govde(c,i,z,cx,cy,dy=0): o=kareler(c)[i]; o=cv2.warpAffine(o,np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); return renk(o)
def bas_(o,ad,x,y,z,ac=0):
    f=glob.glob('/root/.claude/skills/synced/*/animasyon-uret/sablon/video/public/halit/')[0]+f'kafa_{ad}.png'; s=cv2.imread(f,-1); s=s[:804]; k=cv2.dilate(s[...,3],np.ones((17,17),np.uint8)); g=np.zeros_like(s); g[...,:3]=255; g[...,3]=k; koy(o,g,x,y,z,ac); koy(o,s,x,y,z,ac)
def bant(o,s,b,y,yr,zr,ac=0,e=22): t=yaz(s,b,yr,e=0); p=np.zeros((t.shape[0]+2*e-20,t.shape[1]+4*e,4),np.uint8); p[...,:3]=zr[::-1]; p[...,3]=255; koy(o,p,540,y,1,ac); koy(o,t,540,y+4,1,ac)
if __name__=='__main__':
    o=govde('kir',4,1.45,.42,.52,-60); koy(o,yaz('ÇÖLDE',165,(255,255,255),e=18),540,362); koy(o,yaz('BUZ!',250,(120,215,255),e=26),540,560); bant(o,'BUZDOLABI YOKKEN',74,1560,(20,20,24),(255,214,74),-2); cv2.imwrite('kapak_tr.png',o)
    o=ozel('donma',3,9.,(9,0.)); o=cv2.convertScaleAbs(renk(o),alpha=1.12); koy(o,yaz('HOW DID IT',110,(255,255,255),e=14),540,330); koy(o,yaz('FREEZE?',196,(255,150,60),e=22),540,490); bant(o,'IN THE DESERT',92,1450,(255,255,255),(196,52,30),2); cv2.imwrite('kapak_en.png',o)
    cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(cv2.imread(f'kapak_{q}.png'),(720,1280)) for q in('tr','en')]))
