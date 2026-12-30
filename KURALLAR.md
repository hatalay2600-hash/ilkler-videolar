# KURALLAR — TEK SAYFA. Her sohbet, her kanal, her videodan önce bunu oku.
Bu sayfa ile `strateji.md` çelişirse **BU SAYFA geçerli**. `strateji.md` yalnız veri, araç ayrıntısı ve kanal bilgisi içindir. Yeni karar buraya yazılır, eskisi silinir; ek bölüm açılmaz. Sayfa 60 satırı geçmez.

## İMZA TARZ: ÇİZGİ ROMAN (Halit, 30 Ara 2026: "yeni animasyon türümüz bu, bizim imzamız bu olacak")
Bu bölüm aşağıdaki ve strateji.md'deki BÜTÜN çizim tarzı kurallarının yerine geçer (3D, gölgeli Insan, eski halka).
- **Bütün yeni videolar** (bütün kanallar ve sohbetler) `animasyon-2b/imza` ile çizilir: mürekkep çizgi, düz renk, noktalı gölge, "BUM!" yazıları, çizgi roman geçişi. Eski 3D karakter, sahne ya da filtre KULLANILMAZ, karıştırılmaz. Eski videolar yeniden yapılmaz. Leo çocuk kanalı kendi tarzında kalır (Halit ayrıca söylemedikçe).
- Önce `animasyon-2b/imza/README.md` oku. Yeni konu = yeni film_<konu>.py; insanlar `insan.py` KADRO'dan, olmayan tip/kıyafet oraya eklenir (dönemine uygun).
- **Halit'in yeri (30 Ara 2026: "beni tam köşeye kadar indir, arkamdaki yuvarlağı da kaldır"):** daire/halka YOK. Kesilmiş hâliyle karenin en alt sol köşesine oturur (motor.py `halit`). Altyazı onun sağında (x 725, y 1600). Ana olay x>380 ya da y<1250'de. Sözsüz videoda Halit hiç yok.
- Anlatılan her şey sahnede yapılır; 40 sn'lik videoda 14-16 ayrı sahne, sahne başı 2-3 sn, hiçbiri donuk kalmaz.
- Teslimden önce bak: omuza yakın elde dirsek yukarı fırlıyor mu (dirsek işareti), yazı kenardan taşıyor mu, ayak/masa çakışması, ters yazı (yon=-1).

## 0. "devam" gelince (Halit, 29 Ara 2026: "devam dediğimde gelecek konulardaki videolar da bu şekilde olacak")
Bütün kanallar, bütün yeni konular (Leo'nun sade tarzı hariç). Sıra değişmez:
1. `git pull`, bu sayfa, sonra konu: `kontrol/konu_kontrol.py` temiz demeden konu seçilmez, vidIQ `vidiq_user_videos` başlık aramasıyla da bakılır (Halit, 30 Ara: "eski konuları yapıp duruyorsun"). 2. Metin. 3. Sahne listesi: her cümlenin karşısında ekrandaki iş. 4. `kalabalik.py` + `mekan.py` ile o konuya özel sahne; eksik kıyafet, poz ya da eşya varsa önce onu ekle, varmış gibi geçme. 5. İlk sahneden bir kareyi Halit'e göster. 6. Tamam deyince kalanı, kontrol, teslim.
Örnek görünüm: `animasyon-3d/ornek/kalabalik.jpg`. Örnek sahne listesi: `facebook/YENIDEN-roma-duvari-ve-piramit.md`.

## 1. Önce sahne listesi (çizimden önce, zorunlu)
Her cümle için yaz: **ne görünüyor, kim ne yapıyor**. "Kişi durur, el sallar" olay değildir. Cümlede kesiyor, taşıyor, geçiyor, yazıyor varsa ekranda o iş yapılır. Cümlede geçen ana nesne (çorap, mektup, tekne) mutlaka görünür.
- İlk 2 saniyede insan ya da hareket var. Boş manzarayla açılmaz.
- Aynı arka plan videoda en çok 2 kez, her seferinde başka açıdan.
- Cümle sis diyorsa sis olur, yağmur olmaz. Kırk kişi diyorsa kalabalık görünür.

- **İnsan sahnenin İÇİNDE çizilir** (`animasyon-3d/kalabalik.py`: gölgesi yere düşer, yürür, çeker, taşır, kontrol eder). Mekânın önüne yapıştırılmış, el sallayan kişi yasak.
- Geniş işlerde dron açısı ve kalabalık: duvar deniyorsa üstünde nöbetçi, taş taşındı deniyorsa taşıyan ekip görünür.

## 2. Kişi sahnede durur
- **Boydan** çizilir, ayağı yere basar, altında gölge olur, ışığı mekânla aynı yönden gelir. Yarım gövde havada durmaz.
- Belden yukarı plan yalnız gövde ekranın alt kenarında bitiyorsa ya da önünde masa, duvar, tezgâh varsa olur.
- Her videoda başka tip, dönemin kıyafeti, açık–buğday ten. Kadın kadın gibi. El iş yapar, durunca parmak durur.

## 3. Mekân ve nesne
- Gerçekçi: `animasyon-3d/mekan.py`. Bulanık kaya gibi yeri belli olmayan yakın plan yok. Nesne gerçeğine bakılarak modellenir (piramit düz beyaz yüzlü ve sivri).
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

## 7. Teslim
1. Saniyede bir kare çıkar, telefonda bakar gibi izle, 1–5'i tek tek karşılaştır. Kusur varsa gönderme, düzelt.
2. `kontrol/sablon_kontrol.py` ve `kontrol/kapak_kontrol.py` "UYGUN" demeli.
3. Halit'in istediğinin tersini yapma; emin değilsen çizimden önce tek kare göster.

## 8. İlkler YouTube yayın düzeni (Halit, 29 Ara 2026; 1 Ocak 2027'den itibaren, hedef Avrupa ve Amerika)
- Günde 3 Shorts, şimdiki kanalda: **17:45 Türkçe** (Claude zamanlar), **21:00 sözsüz** (Halit yükler), **gece 01:00 İngilizce** (Claude zamanlar). 13:15 ve 19:00'da video yok.
- 01:00 nedeni (Halit): Türkiye uyurken yüklensin, Amerika'da iş çıkışı. Gece 01:00 = ertesi takvim günü, zamanlarken tarihe dikkat.
- İngilizce video (Claude'un önerisi): bir önceki günün Türkçe videosunun İngilizcesi; çizim aynı, ses "halit" İngilizce, ekran yazıları, başlık, açıklama ve kapak İngilizce ve farklı. İlki 2 Ocak'ı 3 Ocak'a bağlayan gece. YouTube'da video dili ve başlık dili İngilizce seçilir.
- 2 hafta denenir. Ölçü: İngilizce videoların ülke dağılımı (Türkiye payı) ve izlenme yüzdesi. Türkiye payı hâlâ yarıdan çoksa Halit'e ayrı kanal sorulur.
- Yaz saatinde ABD 14 Mart, Avrupa 28 Mart 2027'de bizim saatle 1 saat erkene gelir; Halit'e sorulur.

- Sözsüzde halka kalkınca boşalan alt sol görünür: masanın altında havada duran ayak, masaya gömülen el, boş zemin var mı bak; masa önü kapalı çizilir, kamera kişiye yaklaşır.

## 9. İlkler konu düzeni (Halit, 29 Ara 2026: "tek kalıpta gitmeyelim, tarih kalıbında")
- İlkler tarih kanalı değil, **yapım kanalı**: nasıl bulundu, nasıl yapıldı, içinde ne var. Halit ayrıca Lego videoları atacak.
- Dört başlık döner, aynı başlık iki gün üst üste gelmez: **Parçalarına ayır** (makineyi aç, içini göster) / **Yokken nasıl yapıyorlardı** / **Yanlışlıkla bulundu** / **Bugüne nasıl geldi**.
- Aynı başlıktan 6-8 Shorts birikince birleşip yatay uzun video olur (ör. "Makinelerin içi").
- Hedef Avrupa ve Amerika: tarih bilgisi istemeyen, herkesin bildiği eşya ve işler. Konu seçerken önce o bölgede tutmuş örneklere bak.
- Çizim düzeneği: animasyon-3d/film-buz (insanlar iş yapar, sesli) ve animasyon-3d/film-makine (parçalarına ayırma). README'lerini oku.
- 30 Ara 2026 örnekleri (Halit'e bakması için gönderildi, YAYINLANMADI): "Çölde buz" TR+EN, "İlk hesap makinesi" sözsüz. Onaylarsa Ocak planına girer; konular tekrar üretilmez.
