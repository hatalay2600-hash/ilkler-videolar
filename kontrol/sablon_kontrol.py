#!/usr/bin/env python3
"""Seri üretim (şablon) kontrolü. Teslimden ÖNCE her videoda çalıştır.
  python3 sablon_kontrol.py yeni.json [video.mp4]     -> UYGUN / DÜZELT
  python3 sablon_kontrol.py yeni.json --kaydet        -> yayına giden videoyu kayit.json'a ekler
yeni.json: {"kanal","tarih","baslik","sure","kalip","bitis","metin","hassas_aciklama"(isteğe bağlı)}
kanal: ilkler|leo|facebook|kitap|drama   kalip: A..H   bitis: soru|cevap|dongu|espri|bilgi|sahne"""
import json,os,re,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__)); KY=os.path.join(D,'kayit.json')
kucuk=lambda s:s.replace('I','ı').replace('İ','i').lower()
YASAK=['vay be','her gün tarihten bir ilk','cevabı sonda','sonuna kadar izle','birazdan söyle']
HASSAS=r'\b(ilaç|tedavi|doz|hastalık|kanser|vergi|yatırım|kredi|hisse|kripto|dava|avukat|seçim|parti|cumhurbaşkanı)'
TAVSIYE=r'\b(kullanın|için ki|almalısın|yapmalısın|kullanmalısın|tavsiye ed|öner(iyorum|iriz)|uzman olarak)'
def bas_tipi(b):
    k=kucuk(b)
    for ad,r in(('tarihteki-ilk',r'^tarihteki ilk'),('yil',r'\d[\d.]*\s*(yıllık|yıl önce|yaşında|year)'),('bu-adam',r'^bu (adam|kadın|çocuk|firavun|kız)'),('who-am-i',r'^who am i'),('leo-goes',r"^leo('s| goes)"),('soru',r'\?')):
        if re.search(r,k): return ad
    return 'serbest'
uclu=lambda m:(lambda w:{tuple(w[i:i+3]) for i in range(len(w)-2)})(re.findall(r'\w+',kucuk(m)))
def donuk(v):
    """yalnız orta bölge: gezen filigran ve altyazı donukluğu saklamasın"""
    o=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-vf','crop=iw*.7:ih*.42:iw*.15:ih*.26,scale=240:-2,freezedetect=n=0.0015:d=1.5','-an','-f','null','-'],capture_output=True,text=True).stderr
    top=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v])); b=[float(q) for q in re.findall(r'freeze_start: ([\d.]+)',o)]; d=[float(q) for q in re.findall(r'freeze_duration: ([\d.]+)',o)]
    return [(q,d[i] if i<len(d) else top-q) for i,q in enumerate(b)]  # sona kadar süren donmada süre yazılmaz
def kontrol(y,kayit,video=None):
    H=[];U=[]; onc=[k for k in kayit if k['kanal']==y['kanal'] and k['baslik']!=y['baslik']][-8:]; uzun=y['sure']>120; fark=20 if uzun else 5
    if video:
        y['sure']=round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',video])),1); z=donuk(video)
        for s,d in z: (H if d>=3 else U).append(f'donuk görüntü: {s:.0f}. sn, {d:.1f} sn sürüyor')
    for k in onc[-3:]:
        if abs(k['sure']-y['sure'])<fark: H.append(f"süre çok yakın: {y['sure']:.0f} sn, \"{k['baslik'][:34]}\" {k['sure']:.0f} sn (en az {fark} sn fark)")
    t=bas_tipi(y['baslik'])
    if t!='serbest' and any(bas_tipi(k['baslik'])==t for k in onc[-3:]): H.append(f'başlık kalıbı son 3 videoda var: {t}')
    if any(k.get('kalip')==y['kalip'] for k in onc[-3:]): H.append(f"iskelet {y['kalip']} son 3 videoda kullanıldı")
    if any(k.get('bitis')==y['bitis'] for k in onc[-1:]): H.append(f"bitiş bir önceki videoyla aynı: {y['bitis']}")
    if y['bitis']=='soru' and sum(k.get('bitis')=='soru' for k in onc[-4:])>=2: H.append('son 4 videonun en az 2si soruyla bitti, başka bitiş seç')
    m=kucuk(y.get('metin',''))
    for q in YASAK:
        if q in m: H.append(f'kalıp cümle: "{q}"')
    et=re.findall(r'\[[a-zçğıöşü ]{3,30}\]',m)
    if et: H.append(f'duygu komutu var, sakin ses kuralı (29 Ara): {et[:4]}')
    a=uclu(m)
    for k in onc:
        o=a&uclu(k.get('metin',''))
        if a and len(o)/len(a)>.08: H.append(f"metin \"{k['baslik'][:34]}\" ile fazla benziyor (%{100*len(o)/len(a):.0f})")
    if re.search(TAVSIYE,m): H.append('tavsiye cümlesi var; anlatıcı uzman gibi konuşmasın')
    if re.search(HASSAS,m) and not y.get('hassas_aciklama'): U.append('hassas kelime geçiyor: tarih anlatısı mı, tavsiye mi? Bak; tarihse hassas_aciklama yaz')
    return H,U
if __name__=='__main__':
    y=json.load(open(sys.argv[1])); kayit=json.load(open(KY)) if os.path.exists(KY) else []; a=sys.argv[2:]; v=next((q for q in a if q.endswith('.mp4')),None)
    H,U=kontrol(y,kayit,v); [print('✗',h) for h in H]; [print('!',u) for u in U]; print('DÜZELT' if H else 'UYGUN')
    if '--kaydet' in a and not H: kayit=[k for k in kayit if not(k['kanal']==y['kanal'] and k['baslik']==y['baslik'])]+[y]; json.dump(kayit,open(KY,'w'),ensure_ascii=False,indent=1)
    sys.exit(bool(H))
