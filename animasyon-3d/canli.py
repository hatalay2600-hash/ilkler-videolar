"""Canli eller: ara kare, gecikmeli bilek, oynayan parmak. ciz(k,ad,fn,n,...) hepsinin ortak kare uretici."""
import os,math,numpy as np,cv2
BUY=float(os.environ.get('BUY','1.25')); ADIM=.5   # 12 kare/sn tanimlar 24 kare/sn cizilir
def poz(k,fn,i,n):
    k.faz=2*math.pi*i/n*max(1,round(n/12)); k.hiz={}; k._el=None; k.kareno=('a',i); k.sonh={}; fn(k,i-.8); a=dict(k.sonh); k.sonh={}; k.kareno=('b',i); k._el=None; fn(k,i); b=dict(k.sonh); k.hiz={q:(b[q]-a[q])/.8 for q in b if q in a}; k.kareno=('c',i); k._el=None; r=fn(k,i); k.hiz={}; return r
def ciz(k,ad,fn,n,W,H,don,cila,OUT,kar=None,buy=None):
    import bpy,json; from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector
    ek={}; b=buy or BUY; ku=max(1.25,2/b); top=int(round(n/ADIM))
    for j in (kar if kar is not None else range(top)):
        y=f'{OUT}/{ad}/{j:03d}.png'
        if os.path.exists(y) and kar is None: continue
        P,yz,bak,ky=poz(k,fn,j*ADIM,n); k.koy(don=don,P=P,yuz={},bak=(0,0),kay=ky); sc=bpy.context.scene; bpy.context.view_layer.update()
        for q in 'LR':
            M,f,wr,eb=k.elno[q]; a=M[:3,:3]@wr+M[:3,3]; m=a+(M[:3,:3]@f+M[:3,3]-a)*eb; u=wc(sc,sc.camera,Vector(map(float,k.son[0](m[None])[0]))); ek[f'{j}{q}']=(round(u.x*W*b,1),round((1-u.y)*H*b,1))
        json.dump(ek,open(f'{OUT}/el_{ad}.json','w')); cv2.imwrite(y,cila(k,yz,bak,int(W*b),int(H*b),ku),[cv2.IMWRITE_PNG_COMPRESSION,1])
