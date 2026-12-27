"""Tip karakterlerini hareket.py hareketleriyle oynatir: oynat(tarif,'selam',kare_sayisi) -> seffaf kareler"""
from tip3 import *
def oynat(t,h,n,W=620,H=460,boydan=False,adim=2):
    k,_=portre(t,W,H,boydan); s=bpy.context.scene.camera; R=[]
    for f in range(0,n,adim):
        q=HZ[h][0](k,f,n) if h!='yuru' else HZ[h][0](k,f); y=dict(q['yuz']); y.pop('uz',0); k.koy(don=t.get('don',10) if h!='yuru' else 68,P=q['P'],yuz={},bak=(0,0),kay=q.get('kay',0)); R.append(cila(k,y,q['bak'],W,H))
    return R
if __name__=='__main__':
    import karakterler as KR,pickle; ad,g,h,n,b=sys.argv[1:6]; t=dict(dict(KR.K[g])[ad]); t.pop('esya',None) if h in('konus','gul') else 0
    with open(f'/tmp/h_{b}.pkl','wb') as f: pickle.dump(oynat(t,h,int(n)),f)
