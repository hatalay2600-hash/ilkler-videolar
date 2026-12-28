"""Karakterleri videoya hazırlar. python3 cekim.py plan.json cikti_klasoru
plan: {"fps":24,"cekim":[{"id":"c1","kim":"Jül Sezar","hareket":"dur|konus|selam|sasir|gul|yuru","sure":2.5,"jest":[[0,"sarkik","sarkik"],[0.6,"anlat","sarkik"]],
  "plan":"yakin|yarim|boydan","esya":true,"kelimeler":[["Geldim",0.10,0.55],...],"ifade":{"kin":0.4},"don":12}]}
kelimeler: çekimin başına göre saniye; verilirse ağız sese uyar. Çıktı: cikti/<id>/0000.webp… (zemin şeffaf) + bilgi.json.
jest: [saniye, sağ el, sol el]; verilmezse kelimelere göre kendisi seçer (oyun.py). fps 24: parmak, bilek ve bel akışı (canli.py) için, düşürme.
Var olan kareler atlanır; yarıda kalan iş kaldığı yerden sürer."""
import sys,os,json,math; A=sys.argv[1:]; sys.argv=['x']
from tip3 import *; import karakterler as KR,canli,oyun; from PIL import Image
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
    t=dict(KISI[c['kim']]); t.pop('esya',None) if c.get('esya') is False else 0; boy=c.get('plan')=='boydan'; W,H=(1100,1440) if boy else (1500,1240) if c.get('plan')=='yarim' else (1400,1080); t['kadraj']=t.get('kadraj',1.)*(1.38 if c.get('plan')=='yarim' else 1.); k,_=portre(t,W//5,H//5,boy,1); n=max(1,round(c['sure']*fps)); d=f"{cik}/{c['id']}"; os.makedirs(d,exist_ok=True); h=c.get('hareket','dur'); kel=c.get('kelimeler'); to=sum(map(ord,c['id']))%33/10; don=c.get('don',68 if h=='yuru' else t.get('don',10))
    fn=None if h=='yuru' else oyun.sahne(c['sure'],h,kel,c.get('jest'),sum(map(ord,c['id'])),t.get('poz')); n12=max(12,c['sure']*12); EK=dict(sasir=dict(acik=1.4,kkalk=1.4,o=.6),gul=dict(gul=1.1,ac=.5),selam=dict(gul=.7)).get(h,{})
    for i in (range(n) if not int(os.environ.get('TERS','0')) else range(n-1,-1,-1)):   # ikinci islem TERS=1 ile sondan baslar, ortada bulusur
        y=f'{d}/{i:04d}.webp'
        if os.path.exists(y): continue
        sn=i/fps; bak=t.get('bak',(0,0)); kay=0
        if fn: P,_,_,_=canli.poz(k,fn,sn*12,n12); q=dict(t.get('ifade',{})); q.update({a:v*min(1,sn/.35) for a,v in EK.items()}); q['kir']=max(q.get('kir',0),kirpma(sn,to))
        else: r=HZ[h][0](k,int(round(sn*24))%24); P=r['P']; q=dict(r['yuz']); q.pop('uz',0); bak=r['bak']; kay=r.get('kay',0)
        q.update(c.get('ifade',{}))
        if kel: q['ac'],q['o'],q['genis']=agiz_(kel,sn); q.pop('dis',0) if q['ac']>.02 else 0
        k.koy(don=don,P=P,yuz={},bak=(0,0),kay=kay); a=cila(k,q,bak,W,H,1.25); Image.fromarray(a[...,[2,1,0,3]]).save(y,quality=90,method=3)
    return dict(id=c['id'],kare=n,fps=fps,w=W,h=H)
if __name__=='__main__':
    P=json.load(open(A[0])); f=P.get('fps',24); yok=[c['kim'] for c in P['cekim'] if c['kim'] not in KISI]
    if yok: sys.exit(f'Bilinmeyen karakter: {yok}. Adlar karakterler.py içinde.')
    B=[]
    for c in P['cekim']: B.append(uret(c,A[1],f)); print('tamam',c['id'],flush=True)
    json.dump(B,open(f'{A[1]}/bilgi.json','w'))
