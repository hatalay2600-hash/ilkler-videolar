"""HALIT BASROLDE (sessiz komedi): boydan govde + gercek yuz portresi. Bas govdeyle doner, ifade ani degisirken goz kirpar, saskinlikta kafa uzar.
python3 halit_rol.py <oyun modulu> <klip> <cikti klasoru> [kareler]   modulde: ROL={klip:(fn(k,i,n)->P,..., n, (W,H), don, ifade)}  ifade: [[sn,'duz|gulen|saskin|uzgun|merakli',agiz]]  agiz: None|A|O|U|M|'bagir'
TERS=1: sondan baslar (ikinci islem). Cikti: %03d.png (24 kare/sn) + nokta_<klip>.json (kalca, agiz, tepe)"""
import sys,os,json,math; A_=sys.argv[1:]; sys.argv=['x']
import numpy as np,cv2,bpy,importlib
import halit3d as H3
from tip3 import *; from tip3 import _olcu; import canli,karakterler as KR
from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector
KIYAFET=[('gomlek','#efe6d2'),('aski','#7a3f22'),('papyon','#a5282c'),KR.pn('#4b5a6e','#3a261c')]   # krem gomlek, pantolon askisi, papyon
B0=1.6
def kisi(kiyafet=None): return KR.e(sac='#1d1a1c',ten='#f0bd97',kiyafet=kiyafet or KIYAFET,yas=.36,kas=.52,kilo=.88,kafa=3.15,poz=KR.D(),ifade=KR.D(),don=14)
def bukum(q,yaw,pit):
    "duz portreyi hafif 3 boyutlu dondurur: yakin yerler (burun, agiz) daha cok kayar"
    h,w=q.shape[:2]; cx,cy=350.,400.; yy,xx=np.mgrid[:h,:w].astype(np.float32); u=(xx-cx)/232; v=(yy-cy)/300; d=np.sqrt(np.clip(1-u*u*.92-v*v*.75,0,1)); bu=np.exp(-((u/.24)**2+((yy-430)/90)**2))*.22; d=d+bu
    sx=xx-math.sin(yaw)*150*d; sy=yy-math.sin(pit)*130*d; k=1+.10*abs(math.sin(yaw)); sx=cx+(sx-cx)*k
    return cv2.remap(q,sx,sy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def yuz(sn,I,to=1.7):
    j=max([0]+[i for i,u in enumerate(I) if u[0]<=sn]); ad=I[j][1]; ag=I[j][2] if len(I[j])>2 else None; o=H3.YUZ[ad].copy()
    if ag=='bagir': ag=['A','O','A','a'][int(sn*9)%4]
    if ag:
        s=H3.AG[ag] if ad!='gulen' else H3.AG[{'M':'gM','U':'gU'}.get(ag,'gO')]; H3.ust(o,s,212,487)
    g=max(0,1-abs((sn+to)%2.9-2.5)/.085)*(ad!='saskin'); q=sn-I[j][0]
    if j and I[j-1][1]!=ad: g=max(g,1.15*max(0,1-abs(q-.02)/.10))
    if j+1<len(I) and I[j+1][1]!=ad: g=max(g,1.15*max(0,1-abs(sn-I[j+1][0]-.02)/.10))
    if g>.25: H3.kapak(o,min(1,g*1.25),ad)
    uz=1.+(.13*math.exp(-7*q)*math.cos(q*17)+.035 if ad=='saskin' else -.05*math.exp(-7*q)*math.cos(q*15) if j else 0)   # squash & stretch
    return o,uz
def ciz(mod,klip,out,kar=None):
    fn,n,(W,H),don,I=mod.ROL[klip]; t=kisi(getattr(mod,'KIYAFET',None)); k,_=portre(t,W//5,H//5,True,1,don); k.ciz_yuz=lambda *a,**z:None; sc=bpy.context.scene; cam=sc.camera
    ust=k.uz([0,1.12,0])[1]*k.HH+k.C0[1]-k.yer; kam((0,-14,ust*.05),(0,0,ust*.05),14*36/(ust*.1*1.10)*H/max(W,H)*.86); cam=sc.camera
    c0,r0,*_x=_olcu(k)
    for o,X,w,u in k.parc:
        z=float(np.asarray(X)[:,1].min()) if len(X) else -99
        if (isinstance(w,str) and w in('bas','head')) or o.name.split('.')[0] in('sac','kapak','yuz','kulak','perc','top','bukle') or z>c0[1]-r0[1]*.80: o.hide_render=True
    if os.environ.get('LISTE'): print([(o.name,w if isinstance(w,str) else type(w).__name__,round(float(np.asarray(X)[:,1].min()),2) if len(X) else None,o.hide_render) for o,X,w,u in k.parc],c0,r0)
    cam.data.shift_y+=.05   # tepe payi
    os.makedirs(f'{out}/{klip}',exist_ok=True); w_,h_=int(W*B0),int(H*B0); top=int(round(n*2)); L=kar if kar else list(range(top)); L=L[::-1] if os.environ.get('TERS') else L; T=int(os.environ.get('TERS','0'))
    for j in L:
        y=f'{out}/{klip}/{j:03d}.png'
        if os.path.exists(y) and not kar: continue
        P,_,_,ky=canli.poz(k,fn,j*.5,n); bas=dict(P['head']) if isinstance(P['head'],list) else {}; hz=bas.get('z',0); P['head']=[('x',bas.get('x',0)*.55),('y',bas.get('y',0)),('z',hz)]
        k.koy(don=getattr(k,'donek',None) or don,P=P,yuz={},bak=(0,0),kay=ky); bpy.context.view_layer.update(); a=cila(k,{},(0,0),w_,h_,1.25).astype(np.float32)
        mm,ml=k.mat(P); M=ml['head']; D3=lambda v:np.array(k.son[0](np.array(v,float)[None,:3])[0]); kb=lambda v:D3((M@np.r_[v,1])[:3]); pr=lambda x:(lambda u:np.array([u.x*w_,(1-u.y)*h_]))(wc(sc,cam,Vector(map(float,x)))); ci=cam.matrix_world.inverted()
        c3,c4=kb(c0-[0,r0[1]*.92,-r0[2]*.5]),kb(c0+[0,r0[1]*.9,r0[2]*.5]); ce,te=pr(kb(c0-[0,r0[1]*.92,0])),pr(kb(c0+[0,r0[1]*.9,0])); v=te-ce; an=math.atan2(v[0],-v[1]); s=np.linalg.norm(v)/520*H3.BAS*1.02
        il=ci.to_3x3()@Vector(map(float,kb(c0+[0,0,1])-kb(c0))); yaw=math.atan2(il.x,il.z); pit=math.atan2(il.y,math.hypot(il.x,il.z)); yw=max(-.60,min(.60,yaw*.72)); pt=max(-.35,min(.35,(pit-0)*.7))
        sn=j/24; q,uz=yuz(sn,I); q[...,:3]*=q[...,3:]/255; q=bukum(q,yw,pt); ca,sa=math.cos(an),math.sin(an); cx,cy=350,672; R=np.float32([[ca,-sa],[sa,ca]])@np.diag([s/math.sqrt(uz),s*uz]).astype(np.float32); g=ce+np.array([math.sin(yw)*s*10,-6*s]); tr=g-R@np.float32([cx,cy]); M2=np.c_[R,tr].astype(np.float32); q=np.clip(cv2.warpAffine(q,M2,(w_,h_),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC),0,255)
        # yuzun onune gecen el/kol: basin ustunde kalan govde pikselleri
        on=np.zeros((h_,w_),np.float32)
        for e in 'LR':
            Me,f,wr,eb=k.elno[e]; el=Me[:3,:3]@wr+Me[:3,3]; m=el+(Me[:3,:3]@f+Me[:3,3]-el)*eb; dz=(ci@Vector(map(float,D3(m)))).z-(ci@Vector(map(float,kb(c0)))).z
            if dz>.0:
                p=pr(D3(m)); b=pr(D3(el)); c_=b+(b-p)*1.6; r=int(150*s); cv2.circle(on,tuple(map(int,p)),r,1.,-1); cv2.line(on,tuple(map(int,b)),tuple(map(int,c_)),1.,int(150*s))
                if math.hypot(*(p-ce))>190*s: cv2.ellipse(on,(int(ce[0]),int(ce[1])),(int(120*s),int(150*s)),0,0,360,0.,-1)   # boyun one gecmesin
        ko=np.abs(np.arange(w_)-ce[0])[None]<9999; al0=(a[...,3]>120)&(on>0); sinir=(np.arange(h_)[:,None]<ce[1]-26*s); on=cv2.GaussianBlur((al0&sinir).astype(np.float32),(0,0),.7)[...,None]
        go=cv2.GaussianBlur(np.roll(q[...,3],int(30*s),0),(0,0),4*s+1)/255; go[:max(0,int(ce[1]-90*s))]=0; a[...,:3]*=1-go[...,None]*np.float32([.34,.32,.17])
        al=q[...,3:]/255*(1-on); qr=q[...,:3]*(1-on); A0=a[...,3:]/255; oa=al+A0*(1-al); rgb=(qr+a[...,:3]*A0*(1-al))/np.maximum(oa,1e-4); o=np.concatenate([rgb,oa*255],2).clip(0,255).astype(np.uint8); cv2.imwrite(y,o,[cv2.IMWRITE_PNG_COMPRESSION,1])
        hp=(ml['root'] if 'root' in ml else np.eye(4))@np.r_[(k.J[B['upperleg01.L']['head']]+k.J[B['upperleg01.R']['head']])/2,1]; nk=lambda x,y_:(M2@np.float32([x,y_,1])).round(1).tolist()
        json.dump(dict(kalca=pr(D3(hp[:3])).round(1).tolist(),agiz=nk(350+150*math.sin(yw)*.9,545),tepe=nk(340,24),yaw=round(yw,2)),open(f'{out}/{klip}/{j:03d}.json','w'))
if __name__=='__main__': sys.path.insert(0,os.getcwd()); ciz(importlib.import_module(A_[0]),A_[1],A_[2],[int(q) for q in A_[3:]] or None); print('tamam',A_[1])
