> YALNIZ LEO KANALI için. Diğer bütün kanallar çizgi roman: KURALLAR.md. (animasyon-uret becerisinin 30 Ara 2026 öncesi metni)


# /animasyon-uret (bulut / telefon sürümü)

Bu skill yalnızca **animasyon** kısmını yapar: sesi alır, kelime zamanlarını çıkarır, Remotion ile özgün karakter ve mekânlarla
dikey (9:16) ya da yatay (16:9) animasyonu çizer, render eder, kontrol eder ve MP4'ü gönderir. Senaryo, ses (ElevenLabs), başlık/açıklama ve yayın kanalın kendi
iş akışında yapılır; bu skill onlara karışmaz.

**`SK`**: bu SKILL.md dosyasının klasörü. **Kök**: çalışma dizini (`pwd`); projeler `<kök>/<slug>/` altında.

## Ortam (her çalıştırmada geçerli, kullanıcıya sorma)
- Kullanıcı telefondan yazıyor; bilgisayarı yok. Her şey bulut çalışma alanında olur. "Python/Node kur" gibi şeyler **asla** isteme.
- Hazır: `python3`, `ffmpeg`, Node 22, `/usr/bin/google-chrome`. `npm install` çalışır (~30 sn).
- Ağ kısıtlı: Google Fonts, Hugging Face (Whisper modeli) ve Remotion'ın Chrome indirmesi **kapalı**. Bu yüzden:
  - Fontlar şablonda yerel (`public/fonts`, `src/fontlar.ts`). `@remotion/google-fonts` ekleme.
  - Render/still daima `--browser-executable=/usr/bin/google-chrome` ile (`npm run render`, `npm run still`, `npm run kapak` bunu içerir).
  - Kelime zamanları Whisper'dan değil **ElevenLabs transkripsiyonundan** gelir (adım 2).
- Bitmiş dosyalar kullanıcıya **SendUserFile** ile gönderilir (video + videodan bir kare). Yol/komut gösterme, sade Türkçe konuş.
- Ölçü: still ~7 sn; render ~10 kare/sn → 30 sn'lik Short ~1.5-2.5 dk, 3 dk'lık yatay video ~9-10 dk.

## Ekran yönü (her projede ilk karar)
`src/ekran.ts` içinde tek satır: `export const YON = 'dikey' as Yon;` ya da `'yatay'`. Bütün ölçüler (çözünürlük, kamera merkezi,
sahne kaydırma, altyazı alanı, filigran ve hatırlatma yeri, karakter ölçek katsayısı `OLCEK`) buradan gelir; başka yerde 1080/1920 yazma.
- **dikey** (1080x1920): Shorts/Reels. Aşağıdaki "Shorts ekran düzeni" geçerli.
- **yatay** (1920x1080): YouTube uzun video (ör. İlkler yatay bölümleri, 3-5+ dk). Kurallar:
  - Karakterler `olcek={x * OLCEK}` ile çizilir (dikeyin ~%62'si). Ayak çizgisi ekranda ~750-800: `kam.y ≈ ayak - 240 / s`. Kamera merkezi (960, 540).
  - Altyazı ayakların altında, ekranın ~%74-89'unda, 1-2 kelime, büyük ve kalın konturlu (yatayda daha büyük istenir). En alttaki ~%8'e (oynatıcı çubuğu) yazı koyma.
  - Mekânlar genişliğe göre çizilir: geniş planda 1920 px'in tamamı dolu ve detaylı; kamera yatayda daha çok yana kayar (yürüyüş/takip çekimleri).
  - Filigran köşelerde gezer; hatırlatma sağ üst köşede, kısa ("ABONE OL" + "BEĞEN"; istenirse `metinler` ile değiştir). Uzun videoda en fazla 2 kez (ortada ve ~%75'te).
  - Uzun videoda bölümleri sahne geçişleriyle ayır (her bölüm başında kısa başlık kartı boş alanda), anlatım kopmadan akar; sunucu konuşurken ağzı oynar (`konusuyor`).
  - Render süresi uzar (~10 kare/sn → 3 dk ≈ 9-10 dk): render'ı arka planda başlat, bitmesini bekle, sonra kontrol et.
- Çocuklara özel ("made for kids") kanalda filigran ve abone/takip hatırlatması kullanılmaz.

## Değişmez kurallar
- **HER VİDEODAN ÖNCE (kullanıcı 29 Ara 2026: "kurallar tüm sohbetlerde okunmuyor"):** `hatalay2600-hash/ilkler-videolar` deposunu `git pull` ile güncelle, **`KURALLAR.md`** sayfasını baştan sona oku ve hepsini uygula (bu beceri ya da `strateji.md` onunla çelişirse KURALLAR.md geçerli). Bekleme tarihi yok, bütün kanallarda (İlkler, Facebook TR ve EN, global, drama, kitap, fıkra, Leo) şimdi geçerli. Eski projeyi kopyalarken içindeki eski anlatıcıyı (`HalitKucuk`) çıkar. Teslimden önce `python3 kontrol/sablon_kontrol.py yeni.json video.mp4`: Halit'in halkasını videonun içinde arar, "UYGUN" demeden gönderme.
- **ANLATILAN ŞEY EKRANDA OLUR (kullanıcı 29 Ara 2026: "taşları taştılar diyor, taşıyan adamlar nerede?"; "devam dediğimde gelecek konulardaki videolar da bu şekilde olacak"):** çizimden önce her cümlenin karşısına ekrandaki işi yaz. İnsanlar mekânın İÇİNDE çizilir: depodaki `animasyon-3d/kalabalik.py` + `mekan.py` (örnek `ornek_kalabalik.py`, görünüm `ornek/kalabalik.jpg`); yürür, çeker, taşır, nöbet tutar, gölgesi yere düşer. Kalabalık anlatılıyorsa kalabalık, geniş yerde dron açısı. Düz mekânın önünde el sallayan, yarım gövdeli yapıştırma kişi yasak. İlk sahneden bir kareyi kullanıcıya göster, tamam deyince kalanını çiz. Leo'nun sade tarzı hariç.
- **Parmak:** el durunca parmak da durur; sürekli kıpırtı yok (kullanıcı 29 Ara: "itici duruyor").
- **HALİT HEP GÖRÜNÜR (kullanıcı 28 Ara 2026 onayladı: "bunu tüm videolara empoze et, tüm oturumlarda uyarla"):** her videoda, ilk kareden son kareye, sol alt köşede sarı çizgili halkanın içinde Halit'in gerçek yüzü + yeni gövdesi + canlı elleri vardır. Yatay ve dikey aynı. Önce `hatalay2600-hash/ilkler-videolar` deposundaki `strateji.md` → "HALİT HEP GÖRÜNÜR" ve "OYUNCULUK VE EL STANDARDI" bölümlerini oku. Çizim `animasyon-3d/halit3d.py`, Remotion parçası `animasyon-3d/HalitHalka.tsx` (yer ve boy içinde sabit, değiştirme). Sözsüz videoda konuşmadan tepki verir. Leo'da yalnız kendi cümlelerinde görünür. Ölüm, katliam, afet gibi hassas konuda görünmez.
- **Teslim şartı:** ilk, orta ve son kareye bak; üçünde de Halit yoksa (yukarıdaki istisnalar dışında) video bitmemiştir, gönderme ve zamanlama.
- **OYUNCULUK VE EL (kullanıcı 28 Ara 2026):** bütün karakterlerde parmaklar oynar, bilek kolu gecikmeli izler, bel bükülür; `cekim.py` 24 kare, konuşan kişi `"plan":"yarim"`. Onaylı örnek: `animasyon-3d/ornek/pantomim/ONAYLI-ORNEK.mp4`.
- **SES (kullanıcı 9 Ara 2026):** bütün kanallarda anlatım Halit'in kendi ElevenLabs "halit" klon sesiyle (Türkçe ve İngilizce), `eleven_v4`, tek çekim. Leo'da sadece kısa anlatıcı cümleleri (karakterler Kokoro).
- **ÖZGÜNLÜK / seri üretim görünmeme (kullanıcı 8 Ara 2026, bütün kanallar):** platformların "özgün olmayan / seri üretim içerik" kuralına takılmamak için:
  (1) format sabit kalır ama her videonun kendine has hikâyesi, sürprizi ve esprisi olur; kalıp cümleler videodan videoya tekrar etmez;
  (2) her videoda bir kişisel dokunuş: Halit'in kendi yorumu ya da HALIT karakterinin kısa bir tepkisi;
  (3) görsel çeşitlilik: yeni karakterler (`karakterSeti`), her seferinde farklı mekân, kamera açıları ve müzik;
  (4) Leo kanalı günde 1 özenli bölüm;
  (5) yorumu açık kanallarda izleyici yorumlarından gelen fikirler videoya dönüştürülür (videoda/açıklamada "yorumdan gelen soru" diye belirtilir).
- **ŞABLON YASAĞI (kullanıcı 27 Ara 2026, bütün kanallar; çelişen eski süre, bitiş ve kalıp kurallarının yerine):** şu altı şey hiçbir videoda olmaz:
  (1) donuk görüntü (en fazla 3 sn; sabit arka planda bile kişi, nesne, ışık ya da kamera hareket eder);
  (2) eşit süre (Shorts 22-50 sn, son 3 videodan en az 5 sn farklı; uzun ve Leo bölümlerinde en az 20 sn);
  (3) aynı başlık kalıbı (3 videoda en fazla 1);
  (4) aynı istem (metin boş sayfadan yazılır, eskisi kopyalanıp konusu değiştirilmez);
  (5) aynı iskelet ve aynı bitiş (8 anlatım kalıbı döner; "Sence?" 5 videonun en fazla 2'sinde; "Vay be", "Her gün tarihten bir ilk" gibi sabit cümle yok);
  (6) hassas konuda (sağlık, hukuk, para, siyaset) tavsiye veren karakter.
  Kalıplar ve ayrıntı: `hatalay2600-hash/ilkler-videolar` deposu, `strateji.md`, "ŞABLON YASAĞI". Teslimden önce depodaki `kontrol/sablon_kontrol.py` çalıştırılır; "UYGUN" demeden video gönderilmez.
- **Özgünlük**: referans video yalnız **teknik** içindir (geçiş, kamera ritmi, altyazı stili). Karakter, mekân, kompozisyon her zaman bizim tasarımımız; başka kanalın karakterini/sahnesini renk değiştirerek kopyalama.
- **Güvenli içerik**: sesteki hassas kelimeyi görüntü ve ekran yazısı doğrulamaz (şırınga, kan, silah, içki/sigara, çıplaklık, ceset, kaza anı, siyasi/dini sembol, marka logosu çizilmez). Vekil nesne + tepki yüzü. Liste: `referans/guvenli-icerik.md`.
- **Canlı hareket**: her 2-3 sn yeni çekim, ilk 2 sn'de ≥ 2 değişim, poz tek karede atlamaz (`degisim`), dinleyen hep küçük tepki verir, her hareket easing'li. Her satırın fiili bedene, duygusu yüze, vurgu kelimesi kamera/efekt anına çevrilir. Ayrıntı: `referans/hareket-kamera.md`.
- **Zengin arka plan**: düz renk/boş zemin yok. Her mekân detaylı ve biraz kalabalık (eşya, doku, uzak plan, gökyüzü öğeleri, küçük canlılar); izlerken göz gezinsin.
- **Shorts ekran düzeni** (dikey; kullanıcının kalıcı kuralı):
  - Sahne tam ekran 1080x1920; ayrı altyazı bandı, koyu alt şerit ya da kırpılmış resim **yok**.
  - Altyazı 1-2 kelime akar (`ALTYAZI_STIL = 'kisa'`), resmin üstünde, ekranın ~%76-85 yüksekliğinde (y 1460-1640), kalın siyah konturlu.
  - Altyazının altına (y > 1650) ve sağdaki ~150 px'e (YouTube/Instagram adı, başlık, butonlar) okunacak hiçbir şey, yüz ya da ana aksiyon koyma.
  - Altyazının arkasına karakter yüzü/ana aksiyon gelmez. Dikeyde ayak çizgisi ekranda ~1400-1440 (kamera y ≈ ayak - 700 / s), altyazı hemen altında (1460-1640); en alt bant (1650+) BOŞ KALMAZ ama ayrı/hazır bir şerit de konmaz (kullanıcı Ara 2026'da sahneyi aşağı indirtti, alt boşluk istemiyor).
  - **ALT BANT = SAHNENİN KENDİ ZEMİNİ (kullanıcının kesin kuralı, 6 Ara 2026):** "Videoda arka plan neyse ona uy." Mekân çizilirken zemini ekranın en altına
    kadar uzat: aynı renk, aynı doku (evde o odanın tahtası/halısı, sokakta o sokağın kaldırımı ve asfaltı, sarayda o sarayın taşı, Çatalhöyük'te o evin kerpici).
    Ön plana bir şey gerekiyorsa yalnız O SAHNEDE ZATEN OLAN şeylerden koy (aynı masanın kenarı, aynı sepetler/taşlar). Çimen yalnız sahne gerçekten çayır/park ise
    ve sahnenin kendi çimeni olarak; asla ev, sokak, şehir, iç mekânda ve asla hazır şerit olarak. `OnPlan` artık hiçbir şey çizmez (kaldırıldı).
    Önceden yapılmış videolar yeniden üretilmez; kural sonraki videolarda uygulanır.
  - **Ekran yazıları görseli kapatmaz**: başlık/sayı/etiket kartları boş alana (gökyüzü, duvar) gelir, kısa süre kalır, altyazıyla aynı anda aynı yerde olmaz.
- **Shorts ekleri** (kullanıcının kalıcı kuralı):
  - **Filigran (kullanıcı 18 Ara 2026)**: hayalet gibi dönen yazı, sırayla 2'şer saniye **"Halit ATALAY" → "ABONE OL" → "TAKİP ET"** (İngilizce kanalda
    `metinler={FILIGRAN_EN}` → SUBSCRIBE / FOLLOW), her seferinde rastgele başka bir boş köşede (yazı-köşe eşleşmesi sabit değil, art arda aynı köşe yok), yarı saydam, yumuşak geçişli (`<Filigran frame={f} konumlar={...}/>`;
    varsayılan `FILIGRAN_TR`). Kanal adı yerine Halit ATALAY yazar. Çocuklara özel (Leo) kanalda filigran yok.
  - **Hatırlatma**: video ortasında tek bir kısa "ABONE OL" + "TAKİP ET" hatırlatması (`<AbonelikHatirlatma/>`). İngilizce kanalda `metinler={['SUBSCRIBE','FOLLOW']}`.
  - **Sonda çağrı yok**: video döngüye girsin; son kare ilk kareye bağlanabilsin.
- **İlk kare**: video 0. saniyede aksiyonla ve konuşmayla başlar, sessiz açılış yok. İstenirse ilk 1-2 karede kapak görseli (Instagram/TikTok kapak olarak seçsin).
- **MERAK SORUSU, 7.-10. saniye (kullanıcı 26 Ara 2026, bütün kanallar ve bütün videolar):** izleyici çoğunlukla 10-15. sn'de çıktığı için 7. ile 10. sn arasında, cevabı videonun SONUNDA verilen tek bir soru sorulur.
  - **Belli etme:** "cevabı sonda", "sonuna kadar izle", "birazdan söyleyeceğim" gibi söz, geri sayım ya da işaret yok. Soru hikâyenin doğal cümlesi gibi geçer, anlatım durmaz.
  - **Senaryo sondan yazılır:** önce cevap cümlesi, sonra ona götüren soru. Soru o hikâyeye özel ve somut olur, her videoda farklı söylenir.
  - **Cevap erken sızmaz:** kapakta, başlıkta, açıklamada, ekran yazısında, balonlarda ve ara sahnelerde görünmez. Kapak hazırlarken de buna bak.
  - **Cevap son 3-6 sn'de net verilir** ve mümkünse ilk cümleye bağlanır (döngü). Cevapsız ya da kandıran soru yok.
  - **Görüntü:** soru anında yakın plan ya da nesneye yaklaşma, anlatıcı görünüyorsa `merakli` yüz; büyük soru kartı koyma.
  - İzleyicinin fikrini soran "Sence...?" cümlesi ayrıdır, varsa en sonda kalır. Leo'da soru çocuğun anlayacağı kadar basit olur.
  - Metni biz yazıyorsak bunu seslendirmeden ÖNCE kur. Hazır ses geldiyse ve soru yoksa sesi yeniden üretme; kullanıcıya tek cümleyle söyle.

## İş akışı
Görev listesi aracın varsa adımları orada göster. Kullanıcıya ara adımları anlatma; sonucu ver.

### 1. Girdiler ve proje
- **Ses**: (a) ElevenLabs'te bu sohbette üretildiyse flow düğümü + indirme linki (elevenlabsusercontent.com indirilebilir),
  (b) kullanıcı ek olarak gönderdiyse `/mnt/user-data/uploads/...` (orijinale dokunma, kopyala).
- **Senaryo metni** varsa (biz yazdıysak) transkriptin doğru metni odur; `[excited]` gibi ElevenLabs duygu etiketleri altyazıya girmez, poz seçiminde kullanılır.
- Kısa ASCII slug seç (ör. `tekerlek`). Klasör: `<slug>/ses/`, `<slug>/video/`, `<slug>/transkript.md`.
- Ses başındaki sessizliği kırp (`silencedetect`), `ffmpeg -ar 48000 -ac 2` ile `<slug>/video/public/ses.wav` yap. Hazır miks (müzik+efekt) verildiyse onu kullan.

### 2. Kelime zamanları (ElevenLabs, ücretsiz)
- `creative_transcribe_audio`'yu sesin flow düğümüne bağlayarak çağır (`connect_from`). Ses kullanıcıdan geldiyse ve düğümü yoksa
  `creative_upload_flow_reference` ile yükleme düğümü aç; kullanıcı dosyayı seçince transkribe et. Sonuç gelmeden tekrar çağırma.
- Sonucu (kelime + başlangıç/bitiş) olduğu gibi `<slug>/ses/el.json` (ya da .txt) dosyasına yaz, sonra:
  ```bash
  python3 SK/scripts/elevenlabs_transkript.py <slug>/ses/el.json <slug>/ses/transkript-ham.json --ses <slug>/video/public/ses.wav
  ```
  Betik ElevenLabs JSON'u, kelime listesini ve "0.08 0.40 kelime" satırlarını okur; yazdığı "Süre"yi not al.

### 3. transkript.md
`referans/transkript-formati.md`'ye göre yaz: bir satır = bir anlam birimi (2-10 kelime), Kim sütunu konuşanı belirler (A = anlatıcı).
Metin senaryodan; transkript farklı duyduysa senaryo doğrudur. Hassas satırları `⛔ nesne → vekil` ile işaretle.

### 4. Remotion projesi
```bash
cp -r SK/sablon/video <slug>/video     # ses.wav'ı kopyalamadan önce yaptıysan public/ses.wav'ı geri koy
cd <slug>/video && npm install --no-audit --no-fund
python3 SK/scripts/hizala.py <slug>    # -> video/src/kelimeler.ts
```
`src/ekran.ts` → `YON` (dikey/yatay). `src/zaman.ts` → `SURE_SN` = süre. `src/Video.tsx` → `KANAL` = kanal adı (filigran).

### 5. Tasarım ve kod
Önce **çekim listesi** çıkar: satır → sahne, kamera hedefi, kim hangi pozda/ifadede, geçiş, insert/yakın plan, ekran yazısı (yer + süre), filigran konumu.
Sonra yaz:
- `src/<Mekan>.tsx`: detaylı arka planlar ve nesneler (SVG, düz renk + siyah kontur, `CIZGI`).
- `src/Video.tsx`: zamanları **her zaman** `R(satır)` ve `K(satır, kelime)` ile kelimelere bağla; elle saniye yazma.
- **YENİ VARSAYILAN KARAKTERLER (kullanıcı 27 Ara 2026: "tüm videolar o karakterlerle çıksın"):** videodaki insanlar `hatalay2600-hash/ilkler-videolar` deposunun `animasyon-3d/` klasöründeki 125 karakterden seçilir. Kurulum `bash animasyon-3d/kur.sh`; **iş yapan herkes ve kalabalık `kalabalik.py`**; yakın planda konuşan kişinin hareketi ve sese uyan ağzı `cekim.py`; Remotion bileşeni `KareKarakter.tsx`; kullanım klasörün README'sinde. Çağa uyan karakter yoksa `karakterler.py`'ye yeni tarif eklenip depoya kaydedilir. Halit'in kendisi `halit3d.py` + `HalitHalka.tsx` ile çizilir (Değişmez kurallar, ilk madde). Leo'nun kadrosu ve başlamış seriler (Dracula, Gazali, Barış Manço) kendi yüzleriyle sürer (kullanıcı onayladı). Aşağıdaki `Insan` yalnız depoya ulaşılamazsa kullanılır.
- **Karakterler (yedek): `src/Insan.tsx`** (gölgeli, gerçekçi oranlı çizgi film; 17 kol pozu, 8 ifade, konuşma, göz kırpma, yürüme, titreme,
  kahkaha; `cizelge()` ile yumuşak poz geçişi). Tam liste ve kullanım: `referans/insan.md`.
  - **Kullanıcının kendisi / İlkler sunucusu "Zaman Yolcusu" = `{...HALIT}`** (yüzü onaylı, değiştirme). Kıyafet videoya göre; İlkler kıyafeti hazır: `{...ILKLER_KIYAFET}`.
  - **Halit'in gerçek yüzlü sunucu hâli (9 Ara 2026 onaylı): `src/HalitSunucu.tsx`** — kendi fotoğraflarından çizgi-film portre (gülen, şaşkın, üzgün, düz) +
    harf bazlı dudak senkronu (m/b/p kapalı, o/ö yuvarlak, u/ü/f/v büzük, a/e/ı/i açık). Halit'in kendi sesiyle konuştuğu yorum/kişisel dokunuş anlarında kullan;
    sahne içinde oynayan karakter yine `{...HALIT}`. **Kural: gülerken konuşmaz** (bileşen konuşurken gülen yüzü otomatik düz yüze çevirir; gülüş sessiz anlarda).
    **ESKİ köşe anlatıcı, yalnız depoya hiç ulaşılamazsa yedek (28 Ara 2026'da yerine `halit3d.py` + `HalitHalka.tsx` geçti; aşağıdaki ifade ve mimik sesi kuralları aynen geçerli): `src/HalitKucuk.tsx`** — gerçek yüzlü KOCA KAFA + kodla çizilmiş küçük gövde (koyu tişört, kot),
    el-kol jestleri (`salla`, `gogus`, `isaret`, `ac`, `yanak`, `uzgun`, `alkis`, `omuz`, `bas_parmak`, `dusun`, `normal`) kelime zamanlarına bağlanır.
    Video boyunca köşede küçük anlatıcı olarak durur: varsayılan sol köşe, `x≈170, ayak≈1420, genislik≈210` (sağ 150 px ve alt %22 boş kalır, altyazıyla çakışmaz).
    **İFADE KURALI (kullanıcı 10 Ara 2026 onayladı, önceki "konuşurken hep düz" kuralının YERİNE):** yüz cümlenin duygusunu taşır ve konuşurken de kalır:
    normal anlatım = `duz` (nötr fotoğraf), şaşırtıcı bilgi = `saskin`, üzücü satır = `uzgun`, gülme/şaka = `gulen`, merak uyandıran/düşündürücü/soru = `merakli`.
    İfade cümle BAŞINDA değişir (cümle sonuna ayrı sessiz tepki anı koyma — kullanıcı "cümle sonlarında hoş durmuyor" dedi).
    **SES SAKİN (kullanıcı 29 Ara 2026 onayladı, eski "mimik sesleri" kuralının YERİNE):** ElevenLabs metnine köşeli parantezli duygu komutu konmaz (`[excited]`, `[gasps]`, `[sighs]`, `[laughs]`, `[curious]` yok). Duyguyu kısa, düz cümle ve durak taşır; yüz ve el tepki verir. Önce depodaki `strateji.md` → "SES: SAKİN HALİT" bölümünü oku, durakları `ses/durak.py` ile ayarla, örnek `ses/ONAYLI-SES.mp3`.
    Altyazıda HIH! / OFF... / HAHAHA / HMM... yazılmaz. Halit'in kendi kaydettiği gerçek tepki sesleri depoda `ses/tepki/` altında varsa videoda en fazla 1-2 tane kullanılır.
    Jest de duyguya uyar: şaşkın `yanak`, üzgün `uzgun`, gülme `alkis`, merak `dusun`, soru `omuz`. Örnek: `sablon/ornekler/halit-kose-Video.tsx`.
    Beş yüz: düz (normal anlatım), gülen, şaşkın, üzgün, meraklı — normal yüzü asla atlama.
    Sahnedeki olaya bakar/işaret eder, her satırın duygusu yüze, fiili jeste çevrilir. Örnek: `sablon/ornekler/halit-kose-Video.tsx`.
    Görseller `public/halit/`; yeni ağız pozu gelirse `scripts/halit_visem.py` ile yama kes (portreler hizalı olmalı).
  - **HER VİDEODA FARKLI KARAKTERLER (kullanıcı 6 Ara 2026, özellikle İlkler):** HALIT sabit; diğer herkes `karakterSeti(videoTohum(slug), [...])` ile üretilir
    (7 yüz şekli × 8 burun × saç çeşitleri × ten/saç rengi; tarihîde fes/kalpak/örtü/taç). Aynı yüzü iki videoda kullanma; elle sabit yan karakter yazma. Ayrıntı: `referans/insan.md`.
  - Eski büyük kafalı karikatür (`src/Karakter.tsx`) yalnız kullanıcı isterse.
  - `Insan` ayrıca `beden="cocuk"` (küçük çocuk oranı) ve `kadin` destekler.
  - **KADIN KARAKTER KURALI (kullanıcı Ara 2026'da şikâyet etti: "İlk aşk şiiri"nde kadın, başlık giydirilmiş erkek gibi görünmüştü):** her kadın `kadin` ile çizilir
    (dar omuz, bel, ince kol/el, küçük ayak, sivri yumuşak çene, ince kaş, kirpik, küpe, dudak) ve MUTLAKA kadın saçı alır:
    `topuz`, `atkuyrugu`, `kakul`, `dalgaliUzun`, `kivircik`, `orgu`, tarihî/başörtülü için `ortu` (+`ortuRenk`), kraliçe/rahibe için `tac`.
    Erkek saçları (`kisa`, `geri`, `yana`, `kel`) kadına verilmez; erkek gövdesine örtü/başlık takılmaz. Kıyafet: modern `elbise`, `etek`, `hirka` (+`hirkaRenk`),
    `salopet`, `tisort` + pantolon; tarihî `uzun_elbise` (`alt` = kuşak rengi) + `kolye`. Örnek reçeteler: `src/KadinSayfa.tsx` (1-8). Ayrıntı: `referans/insan.md`.
  - **İSTİSNA — Leo çocuk kanalı:** gölgeli tarz DEĞİL, Mr Bean tekniğinde "sade" tarz: `src/Sade.tsx` (`SadeCocuk` = Leo, `SadeAnne`) + `src/Kopek.tsx` (Biscuit).
    Kurallar ve bölüm formatı: `referans/leo-sade.md`.
    **Anne = `<SadeKadin {...ANNE} sac={anneSac(bolumNo)} />`** (4 numara; saç modeli her bölüm değişir). Diğer kadınlar: `src/SadeKadin.tsx` (`SadeKadin`, 6 saç × 6 kıyafet).
    **Leo'da karakter sesleri ücretsiz Kokoro** (tek istisna, kullanıcı 9 Ara 2026: her bölümde Halit'in kendi "halit" ElevenLabs sesiyle kısa açılış/kapanış anlatıcı cümleleri — `referans/leo-sade.md` "Halit'in sesi Leo'da"): Kokoro, `scripts/leo_ses.py` (Leo af_heart ×1.3 çocuk tonu, Anne af_heart). "Devam" denince onaylı deneme bölümünün
    görselleriyle sürdür: `src/mekanlar/leo_ev.tsx` + `sablon/ornekler/leo-yatak-Video.tsx` (ayrıntı `referans/leo-sade.md`).
    **Leo kanalında "devam" = GÜNDE 1 ÖZENLİ BÖLÜM** (kullanıcı 8 Ara 2026; önceki "günde 2" kaldırıldı): sırayla bir şehir turu bölümü, bir sonraki "devam"da bir **Leo & Friends** bölümü
    (Leo + 6 arkadaş şarkı söyler, oyun oynar). Arkadaşlar: `src/SadeArkadas.tsx` (`ARKADASLAR`, `SadeArkadas`), mekân `src/mekanlar/park.tsx`,
    ses+müzik `scripts/arkadas_ses.py`, onaylı ilk bölüm `sablon/ornekler/leo-arkadas1-Video.tsx`. Format ve sıradaki bölümler: `referans/leo-arkadaslar.md`.
- **GERÇEKÇİ ARKA PLAN (kullanıcı 18 Ara 2026: "tüm oturumlardaki arka planları yapabildiğin en gerçekçi şekilde yap"; bütün kanallar, Leo'nun sade tarzı hariç):** `src/Atmosfer.tsx` ile:
  - Düz renk gök YASAK → `<Gok saat=... />` (gradyan + dokulu bulut + güneş/ay haresi; `saat`: gunduz / gunbatimi / safak / gece / kapali, sahnenin saatine göre).
  - Uzak plan pusa gömülür: `<UzakDaglar/>`, `<UzakSehir tarihi?/>`, uzak nesnelerin rengi `karis(renk, PALET[saat].pus, z)`.
  - Büyük yüzeyler dokulu: duvar `filter="url(#doku-siva)"`, kerpiç `doku-kerpic`, taş/kaldırım `doku-tas`, toprak `doku-toprak`, ahşap zemin/mobilya `doku-ahsap`, yol `doku-asfalt`, halı/perde `doku-kumas`, çayır `doku-cim` (filtreler `<DokuTanim/>` ile tanımlanır, her mekân svg'sinin başına koy). Cam düz mavi değil: gradyan + yansıma şeridi.
  - Işık: her mekânda `<SahneIsigi gunesX=.../>` (ışık tarafı sıcak, karşı taraf ve alt kısım soğuk gölge), iç mekânda `<PencereIsigi/>`, duvar-zemin birleşiminde `<KoseGolge/>`, dışarıda uygun yerde `<IsikHuzme/>`; havada `<Toz/>`, bacada/ateşte `<Duman/>`.
  - Videonun en üstünde (karakterler dahil) bir kez `<SonIslem saat=.../>`: renk derecelendirme + vinyet + SABİT gren. Titreme/flaş yok: gren ve doku tohumları kareye göre değişmez, ışık nabzı çok yavaş.
  - **DOKULU ARKA PLAN = ÖNCE PNG (18 Ara 2026 testi):** doku/bulut/duman filtreleri (feTurbulence) video render'ında `--concurrency=2` ile Chrome'da
    döşeme hatası yapıyor (ekran 5 şeride bölünüp yanıp sönüyor = kullanıcının "flaş" dediği şey; still'de görünmez). Kural: mekânın filtreli, DURAN kısmını
    ayrı `<Still id="Arka1">` olarak `public/arka_<sahne>.png`'ye render et, videoda `<Img src={staticFile('arka_<sahne>.png')} />` kullan (kamera ölçeği/kaydırması
    PNG üstünde serbest). Hareketli ince katmanlar (`<Toz/>`, `<IsikHuzme/>`, karakterler) PNG'nin üstünde canlı çizilir; `<Duman/>` gibi filtreli canlı
    katman gerekiyorsa da sorun olmaz çünkü video HER ZAMAN `--concurrency=1` ile render edilir (`npm run render` bunu içerir; testte `--concurrency=2`
    PNG'li sahnede bile döşeme karesi bastı, `1` ile hiç basmadı ve PNG arka planla hız aynı kaldı: 3 sn ≈ 24 sn). Her render sonrası `flas.py` listesi BOŞ olmalı.
  - Hazır mekânlar (`sokak`, `oda`, `koy_kogus_makam`) bu dille güncellendi; yeni çizilen her mekân aynı dille çizilir. Tam örnek: `sablon/ornekler/gercekci-koy-Ornek.tsx` (gün batımında Neolitik köy).
- **DÖNEM, HARİTA, DRON (kullanıcı 15 Ara 2026 onayladı — "karakterler hep aynı, eski dönem kıyafetleri yok, harita harita değil"; bütün projelerde zorunlu):**
  - **Tarihî karakter = `donemKadrosu(videoTohum(slug), [{donem, kadin?, rutbe?}])`** (`src/Donem.tsx`). Dönemler: `tas`, `sumer`, `misir`, `firavun`, `roma`, `bizans`, `selcuklu`,
    `mogol`, `viking`, `sovalye`, `yeniceri`, `osmanli`, `koylu`, `miken` (Tunç Çağı / Truva: tunç zırh, sorguçlu miğfer), `viktorya` (1870-1900: takım elbise, yelek, papyon; `komutan` = silindir şapka), `pers` (Ahameniş: renkli kandys, keçe tiara, hükümdarda dişli altın taç), `lidya` (Lidya/Frig külahı, uzun chiton, hükümdarda altın taç); `rutbe`: `asker` / `komutan` / `hukumdar`. Her biri o çağın kıyafeti, zırhı, başlığı, pelerini, saç/sakalı ile çizilir;
    yüz, boy (`boy`) ve kilo (`en`) her kişide farklı. "Atalarımız" anlatılırken düz tişörtlü/modern kişi ÇİZME. Yeni bir dönem gerekirse `Donem.tsx`'e aynı dilde ekle.
  - **TEN RENGİ:** yalnız açık–buğday (`TENLER` / `TEN_ACIK`); koyu kahve ten verme (kullanıcı: "ten rengini koyu kahve yapma").
  - **HARİTA = `src/Harita.tsx`** (Natural Earth gerçek kıyı/ülke verisi, d3-geo). Elle çizilmiş kaba harita YASAK. `kutu` ile bölgeye oturt; devletler `bolgeler` (boylam-enlem
    noktaları ya da `ulkeler`), seferler `oklar` (`ilerleme` 0→1 ile adım adım çizilir), şehir/savaş yeri `yerler` (`savas: true` = yıldız), denizler `denizAdlari`.
    Tarihî sahnede modern sınırlar kapalı (`sinirlar` false). Örnek: `sablon/ornekler/donem-harita-dron-Ornek.tsx` → Malazgirt 1071.
    **VİDEODA HARİTA = ÖNCE PNG (15 Ara 2026, kullanıcı "harita 5 bölüm alt alta, ekran titriyor" dedi):** `Harita` bileşeni video render'ında (kamera ölçeği + `--concurrency=2`)
    Chrome'da parçalanıp 5 kat tekrar eden döşemelere dönüşüyor (still'de görünmez!). Kural: haritayı ayrı bir `<Still id="HaritaKare">` olarak `public/harita_<dil>.png`'ye
    render et, videoda `<Img src={staticFile('harita_tr.png')} />` kullan; sefer okları adım adım çizilecekse okları ayrı SVG katmanı olarak PNG'nin üstüne çiz.
    Render sonrası harita sahnesinden mutlaka bir kareyi ffmpeg ile çıkarıp bak.
  - **KAMERA TİTREMESİ YOK:** sahne kamerasına sürekli "el kamerası" sallantısı (sin ile birkaç piksel gezinme/ölçek nefesi) EKLEME; telefonda titreme gibi görünüyor.
    Sarsıntı yalnız bilinçli vurgu anında (şaşkınlık, deprem) ve kısa.
  - **FLAŞ YOK (kullanıcı 15 Ara 2026: "videolarda flaş çakıyor, videoları izle yaparken"):** beyaz flaş geçişi, ani parlaklık patlaması, yanıp sönen ışık KULLANMA.
    Geçişler: `fade`, `zoom` (bulanıklıksız), `whip`/`whipSol` (bulanıklıksız), `kaydir`, `yok`. Geçişlerde CSS `filter: blur` ve `clipPath` kullanma.
  - **RENDER SONRASI ZORUNLU İZLEME:** Remotion bazen sahne geçişlerinin ilk karelerinde görüntüyü 5 yatay şerit hâlinde tekrar eden bozuk kare basıyor
    (izleyende flaş/titreme gibi görünür). Her render'dan sonra `python3 SK/scripts/onar.py . cikti/video.mp4` (bozuk kareleri bulur, still olarak yeniden çizip yamar)
    (tek karelik sıçramaları da yakalar; aynı anda iki proje onarılıyorsa her çağrı kendi geçici klasörünü kullanır) ve `python3 SK/scripts/flas.py cikti/video.mp4` (ani parlaklık sıçraması listesi boş olmalı) çalıştır; sonra geçiş anlarından kare kontak sayfası çıkarıp Read ile bak.
  - **HAREKET EDEN ARAÇ = 3D DRON ÇEKİMİ: `src/Dron.tsx`** (`Sahne3B` küçük 3B motor: kutu, küre, düz zemin; gerçek perspektif, gölge, sis, bulut, uzak dağ).
    Hazır `DronSokak` (`arac="araba"` modern şehir, `"atArabasi"` eski kasaba); kamera yukarıdan başlar, alçalıp yörüngede döner. Gemi, ordu yürüyüşü, tren gibi
    sahneleri de `Sahne3B` ile kur; araç yan profilde düz kayan 2D şekil olarak gösterilmez.
- **Mekânlar: önce `src/mekanlar` kütüphanesi** (koğuş, makam odası, köy meydanı, halı saha, oturma odası, uzun sokak). Uygun yoksa aynı dille yeni mekân çiz.
  Yatayda 1080 genişlikteki mekânları 1920+ genişliğe uzat ya da geniş mekân (sokak/oda) kullan; kenarda siyah kalmasın.
- Anlatılan ama sahnede olmayan şeyler için 3-5 yerde `AnlatimBalonu` (hatıra/hayal → `tur="dusunce"`).
- Ekran yazısı: büyük sayı kartı yalnız boş alanda, 1-2 sn; ilk saniyede büyük kanca kartı (soru değil, en şaşırtıcı bilgi).
Bileşenler, kamera formülü ve tuzaklar: `referans/bilesenler.md`, `referans/dersler.md`. Tam örnekler (eski karakterle): `SK/sablon/ornekler/` (baskan = sahneler + bölünmüş ekran; trafik = tek dünya + whip pan; taziye = oda).
Not: örnek projeler eski düzende (SAHNE_KAYDIR 0, uzun altyazı); kamera mantığını al, ekran düzenini bu dosyadaki kurallardan al.

### 6. Önizleme → düzelt → render → kontrol
```bash
npx tsc -p .
npx remotion still Video onizleme/k<kare>.png --frame=<kare> --log=error --browser-executable=/usr/bin/google-chrome   # 8-12 kilit kare
python3 SK/scripts/kontrol.py kareler onizleme/s1.jpg onizleme/k*.png
```
Kelime zamanlarından bak: merak sorusu 7,0-10,0 sn arasında mı başlıyor, cevabı son 6 sn'de mi, arada ya da kapakta sızıyor mu?
Kontak sayfasını Read ile **gerçekten incele**: yazı yüzü/ana nesneyi kapatıyor mu, altyazı karaktere biniyor mu, alt %22 ve sağ 150 px boş mu,
karakter boyu/kadraj (yatayda baş üstten kesilmiyor mu), ters yazı, arka plan yeterince detaylı mı, ⛔ satırlarında hassas şey görünüyor mu. Düzelt, sonra:
```bash
npm run render                                   # cikti/video.mp4
python3 SK/scripts/kontrol.py video cikti/video.mp4 onizleme/tam.jpg 1
python3 SK/scripts/kontrol.py hareket cikti/video.mp4
```
`⚠ donuk` ya da "ilk 2 sn durgun" çıkarsa o aralığa çekim/tepki ekle, tekrar render et. Tam kontak sayfasını da Read ile kontrol et.
Ses-görüntü senkronunu kelime zamanlarından doğrula (kulakla dinlenemediğini bil); ses süresi = video süresi olmalı.
Kusurlu videoyu gönderme: önce düzelt. Uzun yatay videoda kontak aralığını büyüt (`... onizleme/tam.jpg 4`).

### 7. Teslim
- Videoyu anlamlı bir adla (ör. `Ilk_Tekerlek.mp4`) **SendUserFile** ile gönder; yanında videodan seçilmiş bir kare (kapak adayı) da gönder.
- Mesaj kısa ve Türkçe: ne yapıldı (1-2 cümle), varsa dikkat edilmesi gereken tek şey. Komut, dosya yolu, teknik ayrıntı yok.
- Kapak istenirse (`Kapak` still'i projenin yönündedir; YouTube yatay kapak 1920x1080, Shorts kapağı 1080x1920): `src/Kapak.tsx` yaz (videonun karakter ve mekânlarıyla; önemli her şey 3:4 ızgara içinde),
  **KAPAK VE BAŞLIK TEKRARI YASAK (kullanıcı 27 Ara 2026, bütün kanallar; eski lacivert zemin + sarı başlık + kırmızı etiket formülü kalktı):** kapak her videoda sıfırdan çizilir; düzen, renk, yazı tipi,
  yazının yeri ve ana görsel birlikte değişir. Renk konudan gelir. Halit'in yüzü 4 kapakta en fazla 1. Kapak yazısı en fazla 5 kelime. Son 5 videonun başlığında ve kapağında geçen anlamlı kelimeler
  ("ilk", "yıl", "en eski" dahil) yeniden kullanılmaz. Ayrıntı: `hatalay2600-hash/ilkler-videolar` deposu, `strateji.md`, "KAPAK VE BAŞLIK TEKRARI YASAK". Depodaki `kontrol/kapak_kontrol.py` "UYGUN" demeden kapak gönderilmez;
  `npm run kapak`, kontrol et, gönder.