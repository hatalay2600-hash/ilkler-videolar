import sys; sys.argv=['x']
from film_sz import *
from kapak import bant
o=cv2.imread(HK+'acil/090.png'); o=cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC); z=1.12; o=cv2.warpAffine(o,np.float32([[z,0,W*.5*(1-z)],[0,z,H*.5*(1-z)+170]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o=np.clip(o.astype(np.float32)*1.15,0,255).astype(np.uint8)
f=o.astype(np.float32); hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype(np.float32); l=f.max(2)/255
yy=np.mgrid[:H,:W][0]/H; altin=np.clip((l-.42)/.25,0,1); altin=cv2.GaussianBlur(altin,(0,0),2.)[...,None]; gri=f.mean(2,keepdims=True)/255
yeni=np.clip(gri**.75*np.float32([215,190,60])+np.float32([70,52,8])*(1-.5*yy[...,None]),0,255); o=np.clip(f*altin+yeni*(1-altin),0,255).astype(np.uint8)
koy(o,yaz('1642',290,(255,255,255),e=24),540,400); bant(o,'CALCULATOR',100,1560,(24,22,20),(255,206,70),0); cv2.imwrite('kapak_sz2.png',o); cv2.imwrite('/tmp/a.jpg',cv2.resize(o,(720,1280)))
