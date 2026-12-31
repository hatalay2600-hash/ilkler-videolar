#!/usr/bin/env python3
"""Seri üretim (şablon) kontrolü. Teslimden ÖNCE her videoda çalıştır.
  python3 sablon_kontrol.py yeni.json video.mp4       -> UYGUN / DÜZELT
  python3 sablon_kontrol.py yeni.json video.mp4 --kaydet -> yayına giden videoyu kayit.json'a ekler
yeni.json: {"kanal","tarih","baslik","sure","kalip","bitis","metin","hassas_aciklama"(isteğe bağlı),"halit":"yok"+"halit_neden"(yalnız istisnada) ya da "basrol" (sahnede kendisi oynuyor, halka aranmaz),
  "sahneler":[{"cumle","olay","arka","kisi"}],
  "usta":{"mekan","esya","kisi","cekim","kadraj","bilgi"}: bitmiş videoyu izledikten sonra her biri için gördüğünü yaz}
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
def halka(v):
    """HALİT HEP GÖRÜNÜR: sarı halka (dikey 250,1287 r226 / yatay 222,888 r168) 9 ayrı anda aranır; olmayan anları döndürür"""
    import math; o=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height:format=duration','-of','json',v]); o=json.loads(o); w,h=o['streams'][0]['width'],o['streams'][0]['height']; top=float(o['format']['duration']); D_=h>w; W,Hh=(1080,1920) if D_ else (1920,1080); X,Y,R=(250,1287,226) if D_ else (222,888,168); rc=R-5*R/226; yok=[]
    for p in (0,.12,.25,.37,.5,.62,.75,.87,.985):
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{p*top:.2f}','-i',v,'-frames:v','1','-vf',f'scale={W}:{Hh}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        if len(b)<W*Hh*3: continue
        n=0
        for a in range(0,360,5):
            i=(int(Y+rc*math.sin(math.radians(a)))*W+int(X+rc*math.cos(math.radians(a))))*3; r,g,m=b[i:i+3]; n+=r>195 and 145<g<235 and m<135 and r-m>90
        if n<72*.4: yok.append(round(p*top,1))
    return yok
def duzluk(v):
    "görüntünün yüzde kaçı dümdüz renk (doku, ışık, gölge yok); eski çizimler 28-42, gerçekçi sahneler 1-5"
    import numpy as np
    top=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v])); R=[]
    o=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',v],text=True).strip().split(','); d=int(o[1])>int(o[0]); W,H=(540,960) if d else (960,540)
    for p in np.linspace(.04,.96,12):
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{p*top:.2f}','-i',v,'-frames:v','1','-vf',f'gblur=sigma=5,scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
        if len(b)<W*H: continue
        a=np.frombuffer(b,np.uint8).reshape(H,W).astype(int); a=a[:H//20*20,:W//20*20].reshape(H//20,20,W//20,20).transpose(0,2,1,3).reshape(H//20,W//20,400); R.append(100*np.mean((a.max(2)-a.min(2))<=3))
    return R
USTA={'mekan':'mekân gerçek yer gibi mi: doku, ışık yönü, gölge, uzak plan','esya':'nesneler gerçek biçim ve malzemesinde mi, düz çizim kalan var mı','kisi':'yüz, el, parmak, kıyafet dönemine uygun ve bozuk kare yok mu','cekim':'en az 3 farklı çekim ölçeği (geniş, yakın, detay) var mı','kadraj':'halka ve altyazı ana nesneyi kapatıyor mu','bilgi':'tarih, sayı ve isim kaynaktan bakıldı mı'}
def ses_olc(v):
    """ses seviyesi (LUFS) ve tam sessiz kalan anlar"""
    o=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','silencedetect=n=-55dB:d=0.3,loudnorm=print_format=summary','-f','null','-'],capture_output=True,text=True).stderr
    m=re.search(r'Input Integrated:\s+(-?[\d.]+|-inf)',o); return float(m.group(1)) if m else -99.,[round(float(q),1) for q in re.findall(r'silence_start: (-?[\d.]+)',o)]
def kontrol(y,kayit,video=None):
    H=[];U=[]; onc=[k for k in kayit if k['kanal']==y['kanal'] and k['baslik']!=y['baslik']][-8:]; uzun=y['sure']>120; fark=20 if uzun else 5
    if video:
        y['sure']=round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',video])),1); z=donuk(video)
        for s,d in z: (H if d>=3 else U).append(f'donuk görüntü: {s:.0f}. sn, {d:.1f} sn sürüyor')
    if y.get('halit','')=='yok' and not y.get('halit_neden'): H.append('Halit yok denmiş ama halit_neden yazılmamış (geçerli: sözsüz video, hassas konu, kullanıcının kendi çekimi)')
    elif y['kanal']!='leo' and y.get('halit','') not in('yok','basrol'):
        if video and y.get('eski_halka'): z=halka(video); z and H.append(f'HALİT HALKASI YOK (saniye {z}): strateji.md "HALİT HEP GÖRÜNÜR", animasyon-3d/HalitHalka.tsx + halit3d.py. Eski HalitKucuk kabul edilmez')
        elif not video: H.append('video dosyası verilmedi, bakılamadı: komuta bitmiş .mp4 yolunu ekle')
    if y['kanal']!='leo':
        if video:
            z=duzluk(video); o=sum(z)/len(z)
            if o>25 and y.get('tarz')=='3d': H.append(f'ARKA PLAN DÜZ: karenin %{o:.0f}\'i dümdüz renk (sınır 25). strateji.md "USTA İŞİ", animasyon-3d/mekan.py')
            elif o>16 and y.get('tarz')=='3d': U.append(f'arka planın %{o:.0f}\'i düz renk, doku ve ışık ekle')
        if video:
            l,b=ses_olc(video)
            if not -16.5<=l<=-11.5: H.append(f'ses seviyesi {l:.1f} LUFS, -14 olmalı: ffmpeg -af loudnorm=I=-14:TP=-1.5')
            if len(b)>1: H.append(f'ses tamamen kesiliyor (saniye {b[:8]}): arkaya gerçek ortam sesi koy')
        L=y.get('sahneler') or []
        if len(L)<4: H.append('sahne listesi yok: "sahneler":[{"cumle","olay","arka","kisi":"boydan|kenarda|yok"}] her cümle için yaz (KURALLAR.md 1)')
        else:
            for i,q in enumerate(L):
                if len(str(q.get('olay','')))<15 or re.search(r'\b(durur|duruyor|bakar|bakıyor|el sall\w*|selam ver\w*)\.?$',kucuk(str(q.get('olay','')).strip())): H.append(f'sahne {i+1}: olay yok, kişi bir iş yapmalı')
                if q.get('kisi') not in('boydan','kenarda','yok'): H.append(f'sahne {i+1}: kişi "boydan" (yere basar), "kenarda" (gövde ekran kenarında biter) ya da "yok" olmalı')
            for r in {q.get('arka') for q in L}:
                n=sum(q.get('arka')==r and (i==0 or L[i-1].get('arka')!=r) for i,q in enumerate(L))
                if n>2: H.append(f'aynı arka plan {n} kez geliyor: {r}')
        for q,ac in USTA.items():
            if len(str(y.get('usta',{}).get(q,'')))<12: H.append(f'usta kontrolü boş: "{q}" ({ac}). Kareleri izle, ne gördüğünü bir cümleyle yaz')
    for k in onc[-3:]:
        if abs(k['sure']-y['sure'])<fark: H.append(f"süre çok yakın: {y['sure']:.0f} sn, \"{k['baslik'][:34]}\" {k['sure']:.0f} sn (en az {fark} sn fark)")
    t=bas_tipi(y['baslik'])
    if t!='serbest' and any(bas_tipi(k['baslik'])==t for k in onc[-3:]): H.append(f'başlık kalıbı son 3 videoda var: {t}')
    if any(k.get('kalip')==y['kalip'] for k in onc[-3:]): H.append(f"iskelet {y['kalip']} son 3 videoda kullanıldı")
    fb_soru=y['kanal'].startswith('facebook') and y['bitis']=='soru'   # Halit 31 Ara 2026: Facebook kapisma videolari hep yorum sorusuyla biter (facebook/KAPISMA.md)
    if not fb_soru and any(k.get('bitis')==y['bitis'] for k in onc[-1:]): H.append(f"bitiş bir önceki videoyla aynı: {y['bitis']}")
    if not fb_soru and y['bitis']=='soru' and sum(k.get('bitis')=='soru' for k in onc[-4:])>=2: H.append('son 4 videonun en az 2si soruyla bitti, başka bitiş seç')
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
