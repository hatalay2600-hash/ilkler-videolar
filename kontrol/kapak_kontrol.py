#!/usr/bin/env python3
"""Kapak ve başlık benzerlik kontrolü. Kapak bitince, göndermeden ÖNCE çalıştır.
  python3 kapak_kontrol.py kapak.json kapak.png            -> UYGUN / DÜZELT
  python3 kapak_kontrol.py kapak.json kapak.png --kaydet   -> yayına giden kapağı kapak_kayit.json'a ekler
kapak.json: {"kanal","tarih","baslik","yazi"(kapaktaki yazı),"duzen","font","renk"(zemin-yazı),"halit":true/false}
duzen: yakin-nesne|kesit|boydan|ikiye-bolunmus|kusbakisi|dev-yuz|kalabalik|harita|silüet|yazisiz"""
import json,os,re,sys,cv2,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); KY=os.path.join(D,'kapak_kayit.json')
ESIK=12.   # puan = yer farkı - 40*renk benzerliği; eski canlı kapaklar birbirine en çok 11.8, yeni 6 örnek en az 27 (27 Ara 2026)
BOS=set('bir bu şu o ve ile de da ki mi mı mu mü ne için gibi ama daha çok en the a an of to and in is was his her he she it on'.split())
kucuk=lambda s:s.replace('I','ı').replace('İ','i').lower()
def kok(w):
    for a,b in(('yıl','yıl'),('yaş','yaş'),('ilk','ilk'),('tarih','tarih'),('eski','eski')):
        if w.startswith(a): return b
    return w[:5]
def kelime(*s):
    r={kok(w) for w in re.findall(r"[^\W\d_]+",re.sub(r"#\w+|['’]\w+",'',kucuk(' '.join(s)))) if len(w)>1 and w not in BOS}
    return r|({'(büyük sayı)'} if re.search(r'\d[\d.]{2,}',' '.join(s)) else set())
def iz(p):
    g=cv2.imread(p); h,w=g.shape[:2]
    if w>h: q=int(h*9/16); g=g[:,(w-q)//2:(w+q)//2]
    g=cv2.resize(g,(180,320),interpolation=cv2.INTER_AREA); L=cv2.cvtColor(g.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
    H=cv2.calcHist([L],[0,1,2],None,[4,8,8],[0,100,-80,80,-80,80]); H=H.ravel()/H.sum()
    return {'r':[round(float(v),3) for v in H],'y':[round(float(v),1) for v in cv2.resize(L,(6,10),interpolation=cv2.INTER_AREA).ravel()]}
renk_benzer=lambda a,b:float(np.minimum(a['r'],b['r']).sum())
yer_fark=lambda a,b:float(np.linalg.norm(np.reshape(a['y'],(-1,3))-np.reshape(b['y'],(-1,3)),axis=1).mean())
def kontrol(y,z,kayit):
    H=[]; onc=[k for k in kayit if k['kanal']==y['kanal'] and k['baslik']!=y['baslik']]
    for k in onc[-9:]:
        r,f=renk_benzer(z,k['iz']),yer_fark(z,k['iz'])
        if f-40*r<ESIK: H.append(f"görüntü ve renkler \"{k['baslik'][:32]}\" kapağına çok benziyor (ortak renk %{100*r:.0f})")
    for alan,n in(('duzen',5),('font',3),('renk',5)):
        if any(y.get(alan) and k.get(alan)==y[alan] for k in onc[-n:]): H.append(f"{alan} son {n} kapakta var: {y[alan]}")
    if y.get('halit') and any(k.get('halit') for k in onc[-3:]): H.append('Halit yüzü son 3 kapakta var')
    w=kelime(y['baslik'],y.get('yazi',''))
    for k in onc[-5:]:
        o=w&kelime(k['baslik'],k.get('yazi',''))
        if o: H.append(f"tekrar eden kelime \"{k['baslik'][:32]}\" ile: {', '.join(sorted(o))}")
    if len(re.findall(r'\w+',y.get('yazi','')))>5: H.append('kapak yazısı 5 kelimeden uzun')
    if kelime(y.get('yazi',''))-{'(büyük sayı)'} and kelime(y.get('yazi',''))>=kelime(y['baslik']): H.append('kapak yazısı başlığın aynısı')
    return H
if __name__=='__main__':
    y=json.load(open(sys.argv[1])); kayit=json.load(open(KY)) if os.path.exists(KY) else []; z=iz(sys.argv[2]); H=kontrol(y,z,kayit)
    for h in H: print('✗',h)
    print('DÜZELT' if H else 'UYGUN')
    if '--kaydet' in sys.argv and not H: y['iz']=z; json.dump([k for k in kayit if not(k['kanal']==y['kanal'] and k['baslik']==y['baslik'])]+[y],open(KY,'w'),ensure_ascii=False)
    sys.exit(bool(H))
