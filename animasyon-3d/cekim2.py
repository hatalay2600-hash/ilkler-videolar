"""Isikli sahne icin cekim: renk + normal + alev ucu. python3 cekim2.py planlar.py cikti [id ...] ; plan modulu C sozlugu verir"""
import sys,os,json,math,importlib.util
A=sys.argv[1:]; sys.argv=['x']
from tip3 import *; import karakterler as KR
from bpy_extras.object_utils import world_to_camera_view as wcv
from mathutils import Vector
KISI={ad:t for g in KR.K.values() for ad,t in g}
sp=importlib.util.spec_from_file_location('plan',A[0]); pl=importlib.util.module_from_spec(sp); sp.loader.exec_module(pl); C=pl.C; cik=A[1]; sec=A[2:]
EXR=f'/tmp/tip{os.getpid()}.exr'
def ara(a,b,t):
    if isinstance(a,dict): return {q:ara(a.get(q,0 if not isinstance(b.get(q),(tuple,list)) else tuple(0 for _ in b[q])),b.get(q,0 if not isinstance(a.get(q),(tuple,list)) else tuple(0 for _ in a[q])),t) for q in set(a)|set(b)}
    if isinstance(a,(tuple,list)): return tuple(x*(1-t)+y*t for x,y in zip(a,b))
    return a*(1-t)+b*t
def kirpma(sn,to): t=(sn+to)%3.3; return max(0,1-abs(t-2.9)/.09)
def kare(c,fps=12):
    t=dict(KISI[c['kim']]); t.update(c.get('degis',{})); 
    if c.get('esya') is False: t.pop('esya',None)
    elif c.get('esya'): t['esya']=c['esya']
    W,H=c.get('boyut',(900,900)); boy=c.get('boydan',False); t['poz']={}; k,_=portre(t,W//4,H//4,boy,1); s=bpy.context.scene; cam=s.camera
    if 'kay' in c: cam.location.x+=c['kay'][0]; cam.location.z+=c['kay'][1]
    n=c.get('kare') or round(c['sure']*fps); d=f"{cik}/{c['id']}"; os.makedirs(d,exist_ok=True); U=[]; to=sum(map(ord,c['id']))%33/10
    for i in range(n):
        sn=i/fps; y=f'{d}/{i:03d}'
        q=c['f'](sn); don=q.get('don',t.get('don',10)); ky=0
        if q.get('yuru') is not None:
            r=HZ['yuru'][0](k,q['yuru']); P=r['P']; ky=r['kay']
            if q.get('kol'): P.update(poz(k,q['kol'])) if False else [P.update(yuz_kol(k,a,b[0],b[1])) for a,b in q['kol'].items()]
        else: P=poz(k,{a:b for a,b in q.items() if a in('R','L','bas','egil')})
        if q.get('ek'): [P.__setitem__(a.replace('_','.'),b) for a,b in q['ek'].items()]
        z=dict(q.get('ifade',{})); z['kir']=max(z.get('kir',0),kirpma(sn,to)*(1-c.get('kirpma_yok',0)))
        k.koy(don=don,P=P,yuz={},bak=(0,0),kay=ky)
        if hasattr(k,'alev'):
            _,m=k.mat(P); T=m[k.alev[0]]; w=(T@np.r_[k.alev[1],1])[:3]; bpy.context.view_layer.update(); v=wcv(s,cam,Vector(k.son[0](w[None])[0])); U.append([v.x*W,(1-v.y)*H])
        else: U.append(None)
        if os.path.exists(y+'.webp') and os.path.exists(y+'.png'): continue
        a=cila(k,z,q.get('bak',(0,0)),W,H); cv2.imwrite(y+'.webp',a if c.get('bgr',1) else a,[cv2.IMWRITE_WEBP_QUALITY,101])
        f=OpenEXR.File(EXR); Q={q2:ch for p in f.parts for q2,ch in p.channels.items()}; ks=[q2 for q2 in Q if 'Normal' in q2]; N=Q[ks[0]].pixels
        if N.ndim==2: N=np.stack([Q[q2].pixels for q2 in sorted(ks)],-1)
        N=cv2.resize(cv2.GaussianBlur(N[...,:3].astype(np.float32),(0,0),3),(W,H),interpolation=cv2.INTER_AREA); cv2.imwrite(y+'.png',(np.clip(N*.5+.5,0,1)*255).astype(np.uint8))
    json.dump(dict(uc=U,n=n,W=W,H=H),open(f'{d}/bilgi.json','w')); print('tamam',c['id'],n,flush=True)
for c in C:
    if not sec or c['id'] in sec: kare(c)
