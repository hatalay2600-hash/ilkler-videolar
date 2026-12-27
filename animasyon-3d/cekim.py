"""Karakterleri videoya hazırlar. python3 cekim.py plan.json cikti_klasoru
plan: {"fps":12,"cekim":[{"id":"c1","kim":"Jül Sezar","hareket":"dur|konus|selam|sasir|gul|yuru","sure":2.5,
  "plan":"yakin|boydan","esya":true,"kelimeler":[["Geldim",0.10,0.55],...],"ifade":{"kin":0.4},"don":12}]}
kelimeler: çekimin başına göre saniye; verilirse ağız sese uyar. Çıktı: cikti/<id>/0000.webp… (zemin şeffaf) + bilgi.json.
Var olan kareler atlanır; yarıda kalan iş kaldığı yerden sürer."""
import sys,os,json,math; A=sys.argv[1:]; sys.argv=['x']
from tip3 import *; import karakterler as KR; from PIL import Image
KISI={ad:t for g in KR.K.values() for ad,t in g}
HARF=dict(a=(.75,0,.2),e=(.5,0,.5),ı=(.30,0,.4),i=(.26,0,.7),o=(.55,.8,0),ö=(.5,.85,0),u=(.28,1.,0),ü=(.26,1.,0),m=(0,0,0),b=(0,0,0),p=(0,0,0),f=(.06,.2,0),v=(.06,.2,0))
def agiz_(kel,sn):
    """(ac,o,genis): kelime zamanından harf harf"""
    def anlik(t):
        for w,b,s in kel:
            if b<=t<s:
                h=[q for q in w.replace('I','ı').replace('İ','i').lower() if q.isalpha()]
                if h: return HARF.get(h[min(len(h)-1,int((t-b)/(s-b)*len(h)))],(.18,.1,.1))
        return (0,0,0)
    N=[anlik(sn+d) for d in(-.03,0,.03)]; return tuple(sum(x)/3 for x in zip(*N))
def kirpma(sn,to): 
    t=(sn+to)%3.3; return max(0,1-abs(t-2.9)/.09)
def uret(c,cik,fps):
    t=dict(KISI[c['kim']]); t.pop('esya',None) if c.get('esya') is False else 0; boy=c.get('plan')=='boydan'; W,H=(560,900) if boy else (720,720); k,_=portre(t,W//4,H//4,boy,1); n=max(1,round(c['sure']*fps)); d=f"{cik}/{c['id']}"; os.makedirs(d,exist_ok=True); h=c.get('hareket','dur'); kel=c.get('kelimeler'); to=sum(map(ord,c['id']))%33/10; don=c.get('don',68 if h=='yuru' else t.get('don',10))
    for i in range(n):
        y=f'{d}/{i:04d}.webp'
        if os.path.exists(y): continue
        sn=i/fps; bak=t.get('bak',(0,0)); kay=0
        if h in('dur','dusun'):
            p=dict(t.get('poz',{})); p.update(R='cene') if h=='dusun' else 0; b=p.get('bas',(0,0,0)); s=math.sin(sn*1.9+to); p['bas']=(b[0]+2.2*math.sin(sn*1.1+to),b[1]+1.4*s+(3*math.sin(sn*7)*(agiz_(kel,sn)[0]>0) if kel else 0),b[2]+1.2*math.sin(sn*.8)); p['egil']=p.get('egil',0)+1.1*s; P=poz(k,p); q={a:b for a,b in t.get('ifade',{}).items()}; q['kir']=max(q.get('kir',0),kirpma(sn,to))
        else:
            r=HZ[h][0](k,int(round(sn*24))%24 if h=="yuru" else min(int(round(sn*24)),int(c["sure"]*24)-1),*(() if h=='yuru' else (int(c["sure"]*24),))); P=r['P']; q=dict(r['yuz']); q.pop('uz',0); bak=r['bak']; kay=r.get('kay',0)
        q.update(c.get('ifade',{}))
        if kel is not None: q['ac'],q['o'],q['genis']=agiz_(kel,sn); q.pop('dis',0) if q['ac']>.02 else 0
        k.koy(don=don,P=P,yuz={},bak=(0,0),kay=kay); a=cila(k,q,bak,W,H); Image.fromarray(a[...,[2,1,0,3]]).save(y,quality=90,method=3)
    return dict(id=c['id'],kare=n,fps=fps,w=W,h=H)
if __name__=='__main__':
    P=json.load(open(A[0])); f=P.get('fps',12); yok=[c['kim'] for c in P['cekim'] if c['kim'] not in KISI]
    if yok: sys.exit(f'Bilinmeyen karakter: {yok}. Adlar karakterler.py içinde.')
    B=[]
    for c in P['cekim']: B.append(uret(c,A[1],f)); print('tamam',c['id'],flush=True)
    json.dump(B,open(f'{A[1]}/bilgi.json','w'))
