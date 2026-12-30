# KURALLAR — TEK SAYFA. Her sohbet, her kanal, her videodan önce bunu oku.
Bu sayfa ile `strateji.md` çelişirse **BU SAYFA geçerli**. `strateji.md` yalnız veri, araç ayrıntısı ve kanal bilgisi içindir. Yeni karar buraya yazılır, eskisi silinir; ek bölüm açılmaz. Sayfa 60 satırı geçmez.

## İMZA TARZ: ÇİZGİ ROMAN — KESİN, DEĞİŞMEZ (Halit, 30 Ara 2026: "bizim imzamız bu artık, değişmeyecek bir daha", "bunu tüm sohbetlere aktar")
Bu bölüm aşağıdaki, strateji.md'deki, beceri ve hafızadaki BÜTÜN eski çizim tarzlarının yerine geçer (3D, gölgeli Insan, gerçekçi ışık-doku, yağlı boya, halka). Halit kendisi istemeden başka tarz önerilmez, denenmez.
- **Kapsam:** İlkler (dikey, yatay uzun, İngilizce, sözsüz), Facebook TR+EN, Kitap Sahnesi (Gazali), Tales in Ink (Dracula), Drama (7 Günde Bir Hayat), 7 Gün Sonra ve yeni açılacak her kanal. **Leo & Biscuit: aynı çizgi romanın ÇOCUK sürümü** (Halit, 30 Ara 2026: "leoda çizgi romanın çocuk stilinde versiyonu olsun, böyle daha dikkat çekici"): büyük kafa, iri göz, yuvarlak hat, parlak pastel, yumuşak ses yazıları; motor `animasyon-2b/imza/leo_minik.py`, örnek `film_leo_deneme.py`. Halit 30 Ara'da onayladı ("beğendim, neşesi de olmuş"): bundan sonraki bütün Leo bölümleri böyle, eski Remotion/sade çizim kullanılmaz. 7 çocuk + Anne + Biscuit hazır, mekân `f_oda` ve `f_park`; çiftlik (30 Ara): `leo_ciftlik.py` (inek, tavuk, civciv, ördek, koyun, kuzu, domuz, at + avlu, mera, kümes, göl, otlak, ağıl, patika), örnek `film_ciftlik.py`; yeni mekânı aynı dille çiz, depoya koy. Tanıtım örneği `film_leo_arkadas.py`. Baba, çiftçi ve hayvanlar henüz yok, bölümde gerekince eklenir. Leo'da filigran, abone çağrısı ve köşe Halit yok; sesler ve bölüm düzeni aynı. Lego yapım videoları gerçek parçaları gösterdiği için kapsam dışı.
- **İngilizce film:** kendi konusuyla sıfırdan yazılır, `ayar(...,dil='en')`; örnek `film_posta.py`. Çocuk yüzü için KADRO'da `ufak=1`.
- **Kur, tek komut:** `git clone --depth 1 --filter=blob:none --sparse https://github.com/hatalay2600-hash/ilkler-videolar /home/claude/ilkler-videolar`, içinde `git sparse-checkout set animasyon-2b animasyon-3d kontrol facebook`, sonra `bash animasyon-2b/imza/kur.sh`. Ardından `animasyon-2b/imza/README.md` oku.
- Görünüm: mürekkep çizgi, düz renk, noktalı gölge, "BUM!" yazıları, çizgi roman geçişi. Eski 3D karakter, sahne ya da filtre KARIŞTIRILMAZ. Eski videolar yeniden yapılmaz.
- Devam eden dizilerde kişi aynı kişi kalır (saç, sakal, kıyafet, yaş), yalnız çizimi yeni tarza geçer. Ünlü kişi gerçeğine benzer.
- Yeni konu = yeni film_<konu>.py; insanlar KADRO'dan, olmayan tip ve dönem kıyafeti oraya eklenip depoya konur.
- **Halit'in yeri:** daire/halka YOK, kesilmiş hâliyle en alt sol köşede (motor.py `halit`), dikeyde ve yatayda. Dikeyde altyazı sağında (x 725, y 1600), ana olay x>380 ya da y<1250'de. Sözsüz videoda Halit hiç yok.
- Anlatılan her şey sahnede yapılır; 40 sn'de 14-16 sahne, hiçbiri donuk kalmaz.
- **KOL VE DİRSEK (Halit, 30 Ara 2026: "ters dirsekler öyle kıvrılamaz asla") — bütün sohbetler, bütün kanallar:** dirsek hep aşağıda ve gövdenin yanında durur, ters kıvrılmaz, omuz hizasında yana fırlamaz (yalnız el gerçekten yukarıdaysa kalkar). Motor bunu artık kendisi yapar (`insan.py` `kol_ik`; Leo da aynı); `dirsek` ayarının etkisi yok, sen yalnız elin yerini ver. Videoya başlamadan `kur.sh`'yi yeniden çalıştır ki yeni motor gelsin; eski `insan.py` kopyasıyla çizme. Kendi elle kol çizme.
- Gitar: `insan(k,ad,x,y,s,gitar_pozu(t))` (bir el telde, bir el sapta). Başka eşya: `P['onde']` gövdenin önüne çizer, `P['sapkolu']` eşyayı tutan kolu elin altında bırakır. Kol kaldıran seyirci: `kalkan_kol(...)`, avuç ve parmak görünür; **yuvarlak top el yasak**. Örnek: `ornek_sahne_gitar.py`. Pozları görmek için `kol_deneme.py`.
- Teslimden önce bak: elde dirsek havaya fırlıyor mu, yazı kenardan taşıyor ya da başın arkasında kalıyor mu, ayak/masa çakışması, ters yazı (yon=-1).

## 0. "devam" gelince (Halit, 29 Ara 2026: "devam dediğimde gelecek konulardaki videolar da bu şekilde olacak")
Bütün kanallar, bütün yeni konular (Leo'da çizgi romanın çocuk sürümü). Sıra değişmez:
1. `git pull`, bu sayfa, sonra konu: `kontrol/konu_kontrol.py` temiz demeden konu seçilmez, vidIQ `vidiq_user_videos` başlık aramasıyla da bakılır (Halit, 30 Ara: "eski konuları yapıp duruyorsun"). 2. Metin. 3. Sahne listesi: her cümlenin karşısında ekrandaki iş. 4. İmza motoruyla o konuya özel sahne; eksik kıyafet, poz ya da eşya varsa önce onu ekle, varmış gibi geçme. 5. İlk sahneden bir kareyi Halit'e göster. 6. Tamam deyince kalanı, kontrol, teslim.
Örnek sahne listesi: `facebook/YENIDEN-roma-duvari-ve-piramit.md`.

## 1. Önce sahne listesi (çizimden önce, zorunlu)
Her cümle için yaz: **ne görünüyor, kim ne yapıyor**. "Kişi durur, el sallar" olay değildir. Cümlede kesiyor, taşıyor, geçiyor, yazıyor varsa ekranda o iş yapılır. Cümlede geçen ana nesne (çorap, mektup, tekne) mutlaka görünür.
- İlk 2 saniyede insan ya da hareket var. Boş manzarayla açılmaz.
- Aynı arka plan videoda en çok 2 kez, her seferinde başka açıdan.
- Cümle sis diyorsa sis olur, yağmur olmaz. Kırk kişi diyorsa kalabalık görünür.

- **İnsan sahnenin İÇİNDE çizilir** (gölgesi yere düşer, yürür, çeker, taşır, kontrol eder). Mekânın önüne yapıştırılmış, el sallayan kişi yasak.
- Geniş işlerde dron açısı ve kalabalık: duvar deniyorsa üstünde nöbetçi, taş taşındı deniyorsa taşıyan ekip görünür.

## 2. Kişi sahnede durur
- **Boydan** çizilir, ayağı yere basar, altında gölge olur, ışığı mekânla aynı yönden gelir. Yarım gövde havada durmaz.
- Belden yukarı plan yalnız gövde ekranın alt kenarında bitiyorsa ya da önünde masa, duvar, tezgâh varsa olur.
- Her videoda başka tip, dönemin kıyafeti, açık–buğday ten. Kadın kadın gibi. El iş yapar, durunca parmak durur.

## 3. Mekân ve nesne
- Mekân ayrıntılı ve dolu çizilir (binalar, eşya, uzak plan, desen); düz renk boş zemin yok. Nesne gerçeğine bakılarak çizilir (piramit düz yüzlü ve sivri).
- Harita ekranın tamamını kaplar, boş şerit yok, yer adları telefonda okunur.

## 4. Halit ve ses
- Baştan sona sol alt köşede, HALKASIZ (bkz. İMZA TARZ). **SÖZSÜZDE HALİT YOK** (Halit, 30 Ara 2026: "sözsüz olanda beni koyma, engel oluyor"): halka da köşe anlatıcı da konmaz, olay kareyi doldurur; kontrol dosyasında "halit":"yok","halit_neden":"sözsüz". Başrol Halit denemesi rafta. Ölüm, felaket ve Leo hariç.
- Sakin 2. ses, duygu komutu yok. Arkada her an gerçek ortam sesi vardır, konuşmayı bastırmaz. Ses seviyesi -14 LUFS (±2).

## 5. Ekran
- Altyazı 1–2 kelime, kalın konturlu, **arkasında şerit yok**. Hiçbir yazı ekrandan taşmaz.
- Filigran ve hatırlatma yüze, ele, ana nesneye binmez.
- Titreme, flaş, çimen şeridi yok.

## 6. Metin
- Soruyla açılmaz. 7–10. saniyede bir merak sorusu, cevabı sonda, ipucu verilmez. Halit'in ağzından, sade.
- Kapak, başlık, süre ve bitiş önceki videolara benzemez.

## 6b. Kapak: yazı sığar, Instagram ve TikTok'ta kapak videonun başında — BÜTÜN SOHBETLER, BÜTÜN KANALLAR (Halit, 30 Ara 2026: "insta ve tiktok için kapaklar sorun oluyor, başa koy kapağı; kapak yazıları ekrana sığmıyor, biraz daha ortalat; tüm sohbetlere ekle, bundan sonrakiler öyle gelsin")
- **Yazı:** kapak yazısı konturuyla birlikte x 140–940 arasında, tam ortada (merkez 540), y 250–1670 içinde. Dar telefonlar 9:16'nın yanlarını kırpar. Yazıyı elle yerleştirme: `motor.py` `baslik(k,[(yazı,renk),...],y)` kendisi sığdırır, dönen kutuyu kapak.json'a `yazi_kutu` diye koy. Etiket, pul gibi okunacak küçük yazılar ve yüz de x 140–940 içinde kalır.
- **Kontrol:** `kontrol/kapak_kontrol.py` kutu yoksa ya da taşıyorsa DÜZELT der; yazdığı `/tmp/kapak_onizleme.jpg` (solda dar telefon, sağda profil ızgarası) açılıp BAKILIR.
- **Instagram + TikTok (Reels, drama, kitap sayfası dahil):** video `python3 animasyon-2b/imza/kapak_basa.py video.mp4 kapak.png Ad_IG_TikTok.mp4` ile hazırlanır; kapak videonun ilk 2 karesine girer, süre ve ses değişmez. Bu iki yere YALNIZ bu dosya yüklenir.
- **YouTube:** kapaksız asıl video + ayrı kapak görseli. Halit'e elle yükleyeceği iş gidiyorsa iki dosya da adıyla gönderilir.

## 7. Teslim
1. Saniyede bir kare çıkar, telefonda bakar gibi izle, 1–5'i tek tek karşılaştır. Kusur varsa gönderme, düzelt.
2. `kontrol/sablon_kontrol.py` ve `kontrol/kapak_kontrol.py` "UYGUN" demeli.
3. Halit'in istediğinin tersini yapma; emin değilsen çizimden önce tek kare göster.

## 8. İlkler YouTube yayın düzeni (Halit, 29 Ara 2026; **30 Aralık 2026'da BAŞLADI**, hedef Avrupa ve Amerika)
- Günde 3 Shorts, şimdiki kanalda: **17:45 Türkçe** (Claude zamanlar), **21:00 sözsüz** (Claude zamanlar, yalnız YouTube; Halit 30 Ara: "günde 3 hakkımız var, sen yüklersin", eski "Halit yükler" kuralının yerine geçer), **gece 01:00 İngilizce** (Claude zamanlar). 13:15 ve 19:00'da video yok.
- 01:00 nedeni (Halit): Türkiye uyurken yüklensin, Amerika'da iş çıkışı. Gece 01:00 = ertesi takvim günü, zamanlarken tarihe dikkat.
- **İngilizce video ÇEVİRİ DEĞİL, AYRI KONU** (Halit, 30 Ara 2026: "aynı videoyu İngilizce yapıp atmamız tekrar olacağı için İngilizce videoyu o coğrafyaya uygun konuşarak ilerleyelim"): konu Amerika, İngiltere ya da Avrupa'da geçer, oranın insanının bildiği yer, eşya ve âdetten seçilir; ölçüler onlarınki (pound, mile, foot, cent, $), espri onlara göre, mümkünse o günün tarihine denk gelir. Türkçe videoda işlenen konu İngilizcede, İngilizcede işlenen Türkçede kullanılmaz. Ses "halit" İngilizce, köşede Halit var. YouTube'da video dili ve başlık dili İngilizce seçilir. İlki 31 Aralık'ı 1 Ocak'a bağlayan gece: Idaho'dan postayla gönderilen kız (May Pierstorff, 1914; paket postası 1 Ocak 1913'te başladı).
- 2 hafta denenir. Ölçü: İngilizce videoların ülke dağılımı (Türkiye payı) ve izlenme yüzdesi. Türkiye payı hâlâ yarıdan çoksa Halit'e ayrı kanal sorulur.
- Başlangıçta zamanlanmış eski videolar iptal edildi (Halit, 30 Ara: "önceki videoları iptal et, yeni konu ile giriş yapalım"): Sezar 445 gün, Babil yılbaşı, yılbaşı topu gizli duruyor, silinmedi; paraşüt ve bambu fişek yüklenmeyecek.
- Yaz saatinde ABD 14 Mart, Avrupa 28 Mart 2027'de bizim saatle 1 saat erkene gelir; Halit'e sorulur.


## 9. İlkler konu düzeni (Halit, 29 Ara 2026: "tek kalıpta gitmeyelim, tarih kalıbında")
- İlkler tarih kanalı değil, **yapım kanalı**: nasıl bulundu, nasıl yapıldı, içinde ne var. Halit ayrıca Lego videoları atacak.
- Dört başlık döner, aynı başlık iki gün üst üste gelmez: **Parçalarına ayır** (makineyi aç, içini göster) / **Yokken nasıl yapıyorlardı** / **Yanlışlıkla bulundu** / **Bugüne nasıl geldi**.
- Aynı başlıktan 6-8 Shorts birikince birleşip yatay uzun video olur (ör. "Makinelerin içi").
- Hedef Avrupa ve Amerika: tarih bilgisi istemeyen, herkesin bildiği eşya ve işler. Konu seçerken önce o bölgede tutmuş örneklere bak.
- Çizim düzeneği: animasyon-2b/imza (makineyi parçalarına ayırma da aynı tarzda).
- 30 Ara 2026 örnekleri (Halit'e bakması için gönderildi, YAYINLANMADI): "Çölde buz" TR+EN, "İlk hesap makinesi" sözsüz. Onaylarsa Ocak planına girer; konular tekrar üretilmez.
