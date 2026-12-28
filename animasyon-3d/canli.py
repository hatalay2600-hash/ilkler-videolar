"""Canli eller: ara kare, gecikmeli bilek, oynayan parmak. ciz(k,ad,fn,n,...) hepsinin ortak kare uretici."""
import os,math,numpy as np,cv2
from toon import B as B_
BUY=float(os.environ.get('BUY','1.25')); ADIM=.5   # 12 kare/sn tanimlar 24 kare/sn cizilir
def poz(k,fn,i,n):
    k.faz=2*math.pi*i/n*max(1,round(n/12)); k.hiz={}; k._el=None; k.kareno=('a',i); k.sonh={}; fn(k,i-.8); a=dict(k.sonh); k.sonh={}; k.kareno=('b',i); k._el=None; fn(k,i); b=dict(k.sonh); k.hiz={q:(b[q]-a[q])/.8 for q in b if q in a}; k.kareno=('c',i); k._el=None; r=fn(k,i); k.hiz={}; return r
def ciz(k,ad,fn,n,W,H,don,cila,OUT,kar=None,buy=None):
    import bpy,json; from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector
    ek={}; b=buy or BUY; ku=max(1.25,2/b); top=int(round(n/ADIM))
    for j in (kar if kar is not None else range(top)):
        y=f'{OUT}/{ad}/{j:03d}.png'
        if os.path.exists(y) and kar is None: continue
        P,yz,bak,ky=poz(k,fn,j*ADIM,n); k.koy(don=getattr(k,'donek',None) or don,P=P,yuz={},bak=(0,0),kay=ky); sc=bpy.context.scene; bpy.context.view_layer.update()
        for q in 'LR':
            M,f,wr,eb=k.elno[q]; a=M[:3,:3]@wr+M[:3,3]; m=a+(M[:3,:3]@f+M[:3,3]-a)*eb; u=wc(sc,sc.camera,Vector(map(float,k.son[0](m[None])[0]))); ek[f'{j}{q}']=(round(u.x*W*b,1),round((1-u.y)*H*b,1))
        mm,m_=k.mat(P); hp=(m_['root'] if 'root' in m_ else np.eye(4))@np.r_[(k.J[B_['upperleg01.L']['head']]+k.J[B_['upperleg01.R']['head']])/2,1]; u=wc(sc,sc.camera,Vector(map(float,k.son[0](hp[None,:3])[0]))); ek[f'{j}H']=(round(u.x*W*b,1),round((1-u.y)*H*b,1))
        hb,hr=__import__('tip3')._olcu(k)[:2]; kc=m_['head']@np.r_[hb,1]; cm=sc.camera.matrix_world.inverted(); pr=lambda x:(lambda u:(u.x*W*b,(1-u.y)*H*b))(wc(sc,sc.camera,Vector(map(float,k.son[0](np.array(x)[None,:3])[0])))); dz=lambda x:(cm@Vector(map(float,k.son[0](np.array(x)[None,:3])[0]))).z
        u0=pr(kc); u1=pr(kc+np.r_[0,hr[1],0,0]); ek[f'{j}K']=(round(u0[0],1),round(u0[1],1),round(math.hypot(u1[0]-u0[0],u1[1]-u0[1]),1))
        for q in 'LR':
            M,f,wr,eb=k.elno[q]; a=M[:3,:3]@wr+M[:3,3]; m=a+(M[:3,:3]@f+M[:3,3]-a)*eb; ek[f'{j}{q}o']=round(dz(m)-dz(kc),2)
        json.dump(ek,open(f'{OUT}/el_{ad}.json','w')); cv2.imwrite(y,cila(k,yz,bak,int(W*b),int(H*b),ku),[cv2.IMWRITE_PNG_COMPRESSION,1])

def yuz_kontrol(OUT,ad):
    "elin yuzu kapattigi kareleri bulur (izinli olanlar haric bos olmali)"
    import json; e=json.load(open(f'{OUT}/el_{ad}.json')); L=[]
    for a in e:
        if a[-1]!='K': continue
        j=a[:-1]; x,y,r=e[a]
        for q in 'LR':
            h=e[j+q]; d=math.hypot((h[0]-x)/(r*.95),(h[1]-y)/(r*1.05))
            if d<1 and e[j+q+'o']>0: L.append((int(j),q,round(d,2)))
    return sorted(L)
