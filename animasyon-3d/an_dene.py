from dene import *
def sil():
    for o in list(bpy.data.objects):
        if o.type=='MESH': bpy.data.objects.remove(o)
sil()
from anime import *; from hareket import *
KIS=dict(usta=dict(T=ANIME,ten=(.93,.62,.45),goz=(.30,.10,.02),sac=(.055,.022,.014),tunik=(.62,.20,.02)),
 kiz=dict(T=ANIME_K,ten=(.95,.68,.53),goz=(.03,.22,.30),sac=(.20,.035,.018),tunik=(.42,.045,.09),pant=(.30,.25,.2),kus=(.62,.38,.06),sakal=False,tohum=4))
if __name__=='__main__':
  j=0
  for ad in KIS:
    sil(); k=Anime(**KIS[ad]); sahne_hazir(); zc=(k.C0[1]+.42*k.HH-k.yer)*.1
    for cam,h,f,don in ((((-.9,-5.1,1.05),(0,0,.86),84),'konus',20,0),(((-.35,-3.0,zc),(0,0,zc-.03),125),'konus',0,0),(((0,-3.0,zc),(0,0,zc-.03),125),'gul',20,-40),(((0,-3.0,zc),(0,0,zc-.03),125),'konus',4,150)):
        kam(*cam); q=HZ[h][0](k,f); q['yuz']['kir']=0 if h=='konus' else q['yuz']['kir']; k.koy(don=don,**q); a=kare(k,q['yuz'],q['bak'],500,670); A=a[...,3:]/255.; cv2.imwrite(f'/tmp/an{j}.png',(a[...,:3]*A+np.array([215,190,150])*(1-A)).astype(np.uint8)); j+=1
