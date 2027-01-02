# KURALLAR — TEK SAYFA. Her sohbet, her kanal, her videodan önce bunu oku.
Bu sayfa ile `strateji.md` çelişirse **BU SAYFA geçerli**. `strateji.md` yalnız veri, araç ayrıntısı ve kanal bilgisi içindir. Yeni karar buraya yazılır, eskisi silinir; ek bölüm açılmaz. Sayfa 60 satırı geçmez.

## İMZA TARZ: ÇİZGİ ROMAN — KESİN, DEĞİŞMEZ (Halit, 30 Ara 2026: "bizim imzamız bu artık, değişmeyecek bir daha", "bunu tüm sohbetlere aktar")
Bu bölüm aşağıdaki, strateji.md'deki, beceri ve hafızadaki BÜTÜN eski çizim tarzlarının yerine geçer (3D, gölgeli Insan, gerçekçi ışık-doku, yağlı boya, halka). Halit kendisi istemeden başka tarz önerilmez, denenmez.
- **Kapsam:** İlkler (dikey, yatay uzun, İngilizce, sözsüz), Facebook TR+EN, Kitap Sahnesi (Gazali), Tales in Ink (Dracula), Drama (7 Günde Bir Hayat), 7 Gün Sonra ve yeni açılacak her kanal. **Leo & Biscuit: aynı çizgi romanın ÇOCUK sürümü** (Halit, 30 Ara 2026: "leoda çizgi romanın çocuk stilinde versiyonu olsun, böyle daha dikkat çekici"): büyük kafa, iri göz, yuvarlak hat, parlak pastel, yumuşak ses yazıları; motor `animasyon-2b/imza/leo_minik.py`, örnek `film_leo_deneme.py`. Halit 30 Ara'da onayladı ("beğendim, neşesi de olmuş"): bundan sonraki bütün Leo bölümleri böyle, eski Remotion/sade çizim kullanılmaz. 7 çocuk + Anne + Biscuit hazır, mekân `f_oda` ve `f_park`; çiftlik (30 Ara): `leo_ciftlik.py` (inek, tavuk, civciv, ördek, koyun, kuzu, domuz, at + avlu, mera, kümes, göl, otlak, ağıl, patika), örnek `film_ciftlik.py`; doğum günü (1 Oca): `leo_dogum.py` (konuşan harf blokları `harf()`, pasta, parti şapkası, davul, hediye kutusu, köpek yatağı + parti salonu, pasta masası, akşam köşesi), örnek `film_dogum.py`; yeni mekânı aynı dille çiz, depoya koy. Tanıtım örneği `film_leo_arkadas.py`. Baba, çiftçi ve hayvanlar henüz yok, bölümde gerekince eklenir. Leo'da filigran, abone çağrısı ve köşe Halit yok. **SES (Halit, 1 Oca 2027: "bir daha seslerin hepsi çocuk sesi olsun, beni de eklemene gerek yok"):** Leo'da Halit'in sesi de YOK (ElevenLabs harcanmaz); konuşan herkes (Leo, arkadaşlar, hayvanlar, eşyalar, harfler, anlatıcı) ücretsiz Kokoro'da ÇOCUK sesi, yetişkin sesi yok; Anne konuşacaksa o da çocuksu tonda ya da hiç konuşmaz. 7–10. sn merak sorusunu Leo sorar. Bölüm düzeni aynı. Lego yapım videoları gerçek parçaları gösterdiği için kapsam dışı.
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

## 6b. Kapak: yazı sığar, kapak HER PLATFORMDA (YOUTUBE DAHİL) videonun başında — BÜTÜN SOHBETLER, BÜTÜN KANALLAR (Halit, 31 Ara 2026, kızarak tekrarladı: "sana dedim ki kapakları başa koy, YouTube'da da planladığın hangi videoda kapak başta"; ilk hâli Halit, 30 Ara 2026: "insta ve tiktok için kapaklar sorun oluyor, başa koy kapağı; kapak yazıları ekrana sığmıyor, biraz daha ortalat; tüm sohbetlere ekle, bundan sonrakiler öyle gelsin")
- **Yazı:** kapak yazısı konturuyla birlikte x 140–940 arasında, tam ortada (merkez 540), y 250–1670 içinde. Dar telefonlar 9:16'nın yanlarını kırpar. Yazıyı elle yerleştirme: `motor.py` `baslik(k,[(yazı,renk),...],y)` kendisi sığdırır, dönen kutuyu kapak.json'a `yazi_kutu` diye koy. Etiket, pul gibi okunacak küçük yazılar ve yüz de x 140–940 içinde kalır.
- **Kontrol:** `kontrol/kapak_kontrol.py` kutu yoksa ya da taşıyorsa DÜZELT der; yazdığı `/tmp/kapak_onizleme.jpg` (solda dar telefon, sağda profil ızgarası) açılıp BAKILIR.
- **YouTube, Instagram, TikTok, Facebook, HEPSİ:** video `python3 animasyon-2b/imza/kapak_basa.py video.mp4 kapak.png Ad_Kapakli.mp4` ile hazırlanır; kapak videonun ilk 6 karesine (0,25 sn) girer, süre ve ses değişmez. Hiçbir yere kapaksız video YÜKLENMEZ ve ZAMANLANMAZ.
- **YouTube'da ayrıca** aynı kapak görsel olarak da verilir (`thumbnailImageId`). Yüklemeden önce videonun ilk karesi açılıp bakılır.

## 7. Teslim
1. Saniyede bir kare çıkar, telefonda bakar gibi izle, 1–5'i tek tek karşılaştır. Kusur varsa gönderme, düzelt.
2. `kontrol/sablon_kontrol.py` ve `kontrol/kapak_kontrol.py` "UYGUN" demeli.
3. Halit'in istediğinin tersini yapma; emin değilsen çizimden önce tek kare göster.

## 8. İlkler YouTube yayın düzeni (Halit, 29 Ara 2026; **30 Aralık 2026'da BAŞLADI**, hedef Avrupa ve Amerika)
- **KANAL KOMPLE İNGİLİZCE (Halit, 31 Ara 2026: "Türkçe olanı da İngilizce yapalım, biz komple İngilizce yapacağız bu kanalı"; bu bölümdeki eski "17:45 Türkçe" kuralının yerine geçer):** YouTube'a Türkçe Shorts YÜKLENMEZ. Türkçe yalnız Halit'in kendi çektiği Lego/blok yapım videoları, onlarda ses yok. Başlık, açıklama, etiket, kapak yazısı tamamen İngilizce; açıklamaya "Türkçesi:" paragrafı konmaz.
- Günde 3 Shorts, hepsini Claude zamanlar (saatler 31 Ara 2026'da Halit'in isteğiyle ülkelere göre değişti): **17:45 SÖZSÜZ, bütün dünya + Türkiye**; **21:00 İngilizce sesli, AVRUPA konusu** (Avrupa'da 19:00, İngiltere'de 18:00); **gece 01:00 İngilizce sesli, AMERİKA konusu** (New York 17:00). Üçü de ayrı konu. 31 Ocak'a kadar tarz ve saat değiştirilmez.
- **Instagram + TikTok: HER GÜN 17:45'te 1 TÜRKÇE SESLİ video, Claude yükler** (Halit 2 Oca 2027 onayladı, 3 Ocak'tan itibaren; sözsüz videonun yerine geçti). O günün iki İngilizce sesli videosundan (21:00 Avrupa, 01:00 Amerika) daha şaşırtıcı olanı onun "halit" sesiyle Türkçe seslendirilir, ekran yazıları ve kapak da Türkçe yapılır. Türkçesi YouTube'a ASLA yüklenmez (YouTube tamamen İngilizce, sözsüz yalnız YouTube'da). Açıklama "Roma'da çişle çamaşır" videosundaki gibi: kısa, esprili, sonunda bir soru. Her gün iki sesli konudan biri "yok artık" dedirten, günlük hayattan, biraz tuhaf bir konu olacak. Dayanak: çiş videosu Instagram 2.302 / %54 izlenme, TikTok 1.456; sözsüz küp şeker 1.419 / %36 ve 342; ama Türkçe sesli mikrodalga 1.364 ve 293'te kaldı, yani konu belirleyici. 14 Ocak'ta bakılacak, tutmazsa sözsüze dönülür.
- **SÖZSÜZ VİDEO ANLAŞILIR OLACAK** (Halit, 31 Ara 2026: "izleyince herkes anlasın"; "bezelye tam anlatamadı ne demek istediğini"): konu, hiç bilmeyen birinin yazı okumadan anlayacağı bir SORUN → CANI YANAR → FİKİR → YAPIM ADIMLARI → SONUÇ → BUGÜN zinciri olur. Sorunun sebebi aynı karede görünür, fikir düşünce balonunda resimle (eski → yeni) gösterilir, sonuç herkesin bildiği eşyadır. Yer ve kişi adı bilmeyi gerektiren konu sözsüz yapılmaz. Örnek: `film_seker.py`.
- **SÖZSÜZDE "BU NE?" SORUSU KALMAYACAK** (Halit, 2 Oca 2027: "oyun hamuru ne olduğu anlaşılmıyor, bilmesem anlamayacağım; araya nasıl yapıldığını sıkıştırsaydın anlaşılırdı, unla suyu karıştır, bunu elde et, duvara sür gibi; şekerde de kırılana kadar şeker olduğu anlaşılmıyor"): ana nesne ilk çıktığı sahnede NE OLDUĞU gösterilir. Yolu: (1) malzemesi ve yapılışı sırayla (un + su → karıştır → hamur), ya da (2) herkesin bildiği hâliyle yan yana (külah şekerin yanında çay, toz şeker, tadına bakan karınca/çocuk). Malzemenin üstünde resimli etiket olur (un çuvalında başak, sütte inek). Sahne listesinde her nesnenin yanına "bilmeyen biri bunu nereden anlar?" cevabı yazılır; cevap yoksa sahne eklenir.
- 01:00 nedeni (Halit): Türkiye uyurken yüklensin, Amerika'da iş çıkışı. Gece 01:00 = ertesi takvim günü, zamanlarken tarihe dikkat.
- **İngilizce video ÇEVİRİ DEĞİL, AYRI KONU** (Halit, 30 Ara 2026: "aynı videoyu İngilizce yapıp atmamız tekrar olacağı için İngilizce videoyu o coğrafyaya uygun konuşarak ilerleyelim"): konu Amerika, İngiltere ya da Avrupa'da geçer, oranın insanının bildiği yer, eşya ve âdetten seçilir; ölçüler onlarınki (pound, mile, foot, cent, $), espri onlara göre, mümkünse o günün tarihine denk gelir. Türkçe videoda işlenen konu İngilizcede, İngilizcede işlenen Türkçede kullanılmaz. Ses "halit" İngilizce, köşede Halit var. YouTube'da video dili ve başlık dili İngilizce seçilir. İlki 31 Aralık'ı 1 Ocak'a bağlayan gece: Idaho'dan postayla gönderilen kız (May Pierstorff, 1914; paket postası 1 Ocak 1913'te başladı).
- 2 hafta denenir. Ölçü: İngilizce videoların ülke dağılımı (Türkiye payı) ve izlenme yüzdesi. Türkiye payı hâlâ yarıdan çoksa Halit'e ayrı kanal sorulur.
- Başlangıçta zamanlanmış eski videolar iptal edildi (Halit, 30 Ara: "önceki videoları iptal et, yeni konu ile giriş yapalım"): Sezar 445 gün, Babil yılbaşı, yılbaşı topu gizli duruyor, silinmedi; paraşüt ve bambu fişek yüklenmeyecek.
- Yaz saatinde ABD 14 Mart, Avrupa 28 Mart 2027'de bizim saatle 1 saat erkene gelir; Halit'e sorulur.


### 8b. Avrupa ve Amerika'da ne tutuyor (vidIQ, 31 Ara 2026; konu seçmeden önce OKU)
- **En güçlü kalıp: gözle görülen tuhaf bir ayrıntı + "neden böyle yapılmış".** Eski ev, duvar, pencere, tuğla, sokak, günlük eşya. Örnek kanallar küçük: Why Haus (2 bin abone) tuğla vergisi 5,9 mn; Pastifact (47 video, 119 mn) duvardaki jiletler 23 mn, Roma'nın en kötü dairesi 14 mn, New York pencere yasası 13 mn; Wild Clippings (10 bin abone) kale duvarının kalın dibi 10,9 mn; Wobble Works (1 bin abone, 11 video) saç altındaki gizli mektup 5,3 mn; QuickVids (12 abone) Roma'da idrarla çamaşır 318 bin.
- İkinci: yanlışlıkla bulunan tanıdık eşya (küp şeker 2 mn, mikrodalga 709 bin, Levi's 565 bin). Üçüncü: tuvalet, temizlik, eski işler (domuzlu tuvalet 4,7 mn). "X'in tarihi" gibi genel anlatım zayıf.
- **Kurgu:** 25-45 sn. İlk cümle olayın ortası ve somut resim ("jiletini banyo duvarına atıyorsun"), tarih ve isim sonra. Her cümle bir öncekinin sonucu. Tek nesne, tek mekân, izleyen adım adım nasıl çalıştığını görür. Son cümle ters köşe. Selam, "did you know", özet yok.
- **Başlık:** Why / The + tanıdık şey + tuhaf ayrıntı, 4-8 kelime (ama kendi başlıklarımız birbirine benzemez, kapak_kontrol geçerli).
- Rakibin metni, sahnesi, çizimi kopyalanmaz; konu bilgisi kaynaktan doğrulanır, kendi hikâyemiz ve esprimiz yazılır.
- **Sıradaki konular (çizmeden önce bilgi doğrulanacak):** 1) İngiltere'de tuğla vergisi, tuğlalar niye büyüdü 2) tuğlayla örülmüş pencereler, pencere vergisi 3) Amsterdam evleri niye öne eğik (makara) 4) Amerikan evlerinin duvarındaki jiletler 5) İsveç evleri niye kırmızı (Falun madeni) 6) mantar biçimli taşların üstündeki ambar 7) baloncuklu naylon duvar kâğıdı olacaktı 8) oyun hamuru duvar temizleyicisiydi 9) Levi's perçinleri, Jacob Davis 10) küp şeker 11) kurşun kalem niye sarı 12) Romalıların ateşte yıkadığı peçete. Sözsüz için 3, 6, 7, 10 uygun. **YAPILDI (bir daha seçme): 2, 3, 4, 5, 8, 9, 10; ayrıca dondurma külahı ve süt kapısı.** Sözsüzde herkesin bildiği eşya daha çok tutuyor (donmuş içecek 1 günde 7.448, ötekiler ~1.000).
- **Ölçü günü 14 Ocak 2027:** İngilizce ve sözsüz videolarda Türkiye payı. Sözsüz kanoda izlenmenin %94'ü Türkiye'dendi (1.067'nin 1.004'ü); kanal hâlâ Türk izleyiciye tanıtılıyor.

## 9. İlkler konu düzeni (Halit, 29 Ara 2026: "tek kalıpta gitmeyelim, tarih kalıbında")
- İlkler tarih kanalı değil, **yapım kanalı**: nasıl bulundu, nasıl yapıldı, içinde ne var. Halit ayrıca Lego videoları atacak.
- Dört başlık döner, aynı başlık iki gün üst üste gelmez: **Parçalarına ayır** (makineyi aç, içini göster) / **Yokken nasıl yapıyorlardı** / **Yanlışlıkla bulundu** / **Bugüne nasıl geldi**.
- Aynı başlıktan 6-8 Shorts birikince birleşip yatay uzun video olur (ör. "Makinelerin içi").
- Hedef Avrupa ve Amerika: tarih bilgisi istemeyen, herkesin bildiği eşya ve işler. Konu seçerken önce o bölgede tutmuş örneklere bak.
- Çizim düzeneği: animasyon-2b/imza (makineyi parçalarına ayırma da aynı tarzda).
- 30 Ara 2026 örnekleri (Halit'e bakması için gönderildi, YAYINLANMADI): "Çölde buz" TR+EN, "İlk hesap makinesi" sözsüz. Onaylarsa Ocak planına girer; konular tekrar üretilmez.
