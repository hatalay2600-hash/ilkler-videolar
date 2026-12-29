# İlkler — büyüme kuralları (veriye dayalı)

## ÖNCE BU 7 MADDE — HER SOHBET, HER KANAL, HER VİDEO (İlkler, Facebook TR+EN, global, drama, kitap, fıkra, Leo)
"devam" denince önce `git pull`, sonra bu liste. Eski bir projeyi kopyalıyorsan içindeki eski anlatıcı, eski karakter ve duygu komutlarını çıkar.
1. **Halit halkada, baştan sona:** `halit3d.py` + `HalitHalka.tsx`. Eski `HalitKucuk` yasak. (HALİT HEP GÖRÜNÜR)
2. **Ses sakin:** `[excited] [gasps] [laughs]` gibi komut yok, duraklar `ses/durak.py` ile. (SES: SAKİN HALİT)
3. **İnsanlar yeni karakterlerden, mekân ve eşya gerçekçi:** kişiler `animasyon-3d` + `cekim.py`, 24 kare, her videoda başka tip. Arka plan ve nesneler `mekan.py` ile gerçek ışık, doku ve gölgeyle; düz renkli çizim eşya yok. (USTA İŞİ)
4. **Eller doğal ve sakin:** el bir hareket yapar, durur. Dururken parmak oynamaz. (OYUNCULUK VE EL STANDARDI)
5. **Şablon ve kapak tekrarı yok:** iki kontrol de "UYGUN" demeden teslim yok.
6. **Yazı Halit'in ağzından:** `yapay-zeka-yazi-isaretleri` becerisi.
7. **Bitmiş videoyu izle, sonra teslim et:** "Kurallar: halka ✓ ses ✓ karakter ✓ mekân ✓ kontrol UYGUN" satırını yazamıyorsan video bitmemiştir. Hatayı kullanıcı bulmaz, sen bulursun.

## SÖZSÜZ VİDEODA BAŞROL HALİT (29 Ara 2026, kullanıcı istedi: "sessiz videolarda ekranda oynayan ben… Charlie Chaplin gibi, Mr. Bean gibi sessiz komedi") — KÜTÜK DENEMESİ GÖNDERİLDİ, ONAY BEKLENİYOR
Onay gelince sözsüz videoların kalıcı biçimi budur; onaydan önce yeni sözsüz video bu biçimde yayına hazırlanmaz.
- **Oyuncu:** `animasyon-3d/halit_rol.py` (boydan gövde + gerçek yüz, 5 ifade, baş bakışa göre döner, el yüzün önüne geçer). Oyun `rol_kutuk.py` gibi bir dosyada: hareket + ifade zamanları. Kıyafet krem gömlek, kahve pantolon askısı, kırmızı papyon.
- **Halka yok:** sahnede kendisi oynadığı için; kontrolde `"halit":"basrol"`.
- **Oyun kuralı:** kendinden emin başlar → iş bozulur → toparlar, rahatlar → aynı yerden daha kötü düşer → son bakış. Chaplin ve Mr. Bean'den yalnız oyunculuk mantığı alınır; kıyafet, bıyık, şapka, baston taklit edilmez.
- **Mekân gerçekçi** (`mekan.py`, örnek `ornek_gol.py`); kamera düşen kişiyi izler, baş kadrajdan çıkmaz.
- **Süre:** 16 sn'lik film ~380 kişi karesi; tek başına ~15–25 dk, aynı anda başka çizim açma. Kareler yüzünü içerir, depoya konmaz.

## USTA İŞİ: MEKÂN, EŞYA, ÇEKİM (29 Ara 2026, kullanıcı: "arka plan, çekimler, çizimler gerçekçi olacak… artık bir profesyonel gibi hareket etmen lazım, her şey en iyisi en kalitelisi olmalı, sürekli düzelttiriyorum") — BÜTÜN KANALLAR (Leo'nun sade tarzı hariç)
- **Mekân ve ana nesne `animasyon-3d/mekan.py` ile** (Blender Cycles, kredi harcamaz): gerçek gök, güneş, doku, gölge, uzakta pus. Örnek sahne: `ornek_magara.py` (mağara + deri ayakkabı), beklenen görünüm `ornek/gercekci-mekan.jpg`. Sahne bir kere çizilir, `hareketli.py` ona gerçek kamera hareketi ve uçuşan toz verir.
- **Kullanıcının istediği teknikler ve karşılığı:** displacement (`fbm` ile yüzey gerçekten girinti çıkıntılı), high poly (alt bölme, yüz binlerce yüz), normal map (`malzeme` içindeki kabartma), PBR (pürüz, yansıma), shadow map ve ambient occlusion (Cycles ışını kendisi yapar), volumetric smoke (`akiskan.py`: gerçek 3B akışkan hesabı, alev + duman), color grading (`ornek_film.py` → `renk`).
- **Süre:** açı başına ~4–10 dk (1080x1920, 22–30 ışın), arka planda; `akiskan.py` 9 sn ateş/duman ~3 dk. Önce `.25` ölçekte dene, GÖZLE bak, düzelt, sonra tam çiz. Çizim sürerken başka çizim açma.
- **Kamera kayması küçük:** `hareketli.py` ileri 0.4 m'ye kadar rahat; yana yakın planda ±0.012, genişte ±0.05 m. Fazlası kenarda ayna izi yapar.
- **Örnekler (29 Ara gönderildi, kullanıcı inceliyor):** gece ateşi, taş tapınak, mağarada deri ayakkabı.
- **Ana nesne gerçek biçiminde:** önce gerçek nesnenin neye benzediğine bak (müze fotoğrafı, ölçü), sonra modelle. Üstüne yapıştırılmış siyah konturlu düz resim yok.
- **Çekim:** her videoda en az 3 ölçek: geniş (yer), yakın (olay), detay (doku). Aynı kadraj 5 sn'den uzun kalmaz; kesme cümlenin anlamıyla gelir.
- **Kişi sahnede durur:** ışığı sahneyle aynı yönden, ayağının altında gölge, renk tonu mekânla uyumlu.
- **Kadraj:** ana nesne halkanın (sol alt) ve altyazının üstünde kalır (dikeyde y 350–1000).
- **Kendi kendine eleştiri:** bitince saniyede 1 kare çıkar, izle; "kullanıcı bunda neyi beğenmez?" diye en az 3 kusur ara, düzelt, sonra gönder. `sablon_kontrol.py` bunu `usta` alanında yazılı ister ve düz arka planı kendisi ölçer (%25'ten fazlası geçmez).


Yeni Shorts hazırlamadan önce bunu oku. Kaynak: YouTube Analytics, Eylül–Aralık 2026 (vidIQ, 11 ve 13 Ara 2026).

## YAZI ÜSLUBU (23 Ara 2026, kullanıcı: "ben ol", "tamamen her şeyine ekle")
Başlık, açıklama, seslendirme metni, sabit yorum ve gönderi yazmadan önce `yapay-zeka-yazi-isaretleri` skill'ini yükle, "Halit'in üslubu" bölümüne göre yaz. Kısa:
- Kısa, düz, "sen" diliyle, mahalleden biri gibi. Giriş, selam, süslü laf yok. Kesin değilse "büyük ihtimal" / "anlatılana göre" de.
- Yazım doğru olur, söyleyiş onun kalır. Açıklamada en fazla 1–2 emoji.
- Halit'in yaşamadığı şeyi yaşamış gibi yazma. "Bence", "ben olsam" serbest.
- Kanal kuralları (ilk karede sonuç, süre, açıklamanın ilk satırında soru, kaynak ve etiketler) aynen geçerli; üslup yalnız söyleyişi belirler.
- Yayınlanmış ve zamanlanmış videolara geriye dönük dokunma; sıradaki videodan itibaren uygula.

## ŞABLON YASAĞI — ALTI MADDE BİZDE OLMAYACAK (27 Ara 2026, kullanıcı: "bizde varsa değiştirelim, bunlar olmasın") — BÜTÜN KANALLAR. Aşağıdaki çelişen süre, bitiş ve kalıp satırlarının YERİNE geçer
Ölçüm (27 Ara): 18–24 Ara'nın 9 Shorts'u 59–60 sn, 24–31 Ara'nın 15 Shorts'u 28–31 sn; 18–24 Ara metinlerinin sırası birebir aynı. YouTube'un "generic or repetitive" tarifi tam bu. Teslimden önce **zorunlu** kontrol: `python3 kontrol/sablon_kontrol.py yeni.json video.mp4` → "UYGUN" çıkmadan gönderme; yayına giden video `--kaydet` ile `kontrol/kayit.json`'a eklenir ve push edilir.
1. **Donma yok:** hiçbir görüntü 3 sn'den uzun durmaz. Arka plan sabitse bile kişi, nesne, ışık ya da kamera hareket eder. "İlk 10 sn tek sahne" = tek mekân, donuk resim değil; içinde en az 3 ayrı olay olur.
2. **Eşit süre yok:** süreyi hikâye belirler. Shorts 22–50 sn; son 3 videonun her birinden en az 5 sn farklı (uzun ve Leo bölümlerinde en az 20 sn).
3. **Aynı başlık yok:** "Tarihteki İLK…", "X Yıllık/Yıl Önce/Yaşında…", "Bu adam…", "Leo Goes to…", "Who Am I?" kalıplarından biri 3 videoda en fazla 1 kez.
4. **Aynı istem yok:** her metin boş sayfadan yazılır, önceki metin kopyalanıp konusu değiştirilmez. Leo "Who Am I?" için verilen Gemini istemi her seferinde ayrı mekân, kamera, olay ve son içerir.
5. **Aynı iskelet yok:** aşağıdaki 8 kalıptan biri seçilir; son 3 videoda kullanılan seçilmez.
   - **A Kişinin başına gelen:** olay → büyüyen dert → sonuç.  **B Dedektif:** garip bulgu → yanlış tahmin → ipucu → gerçek.  **C Geri sayım:** sondan başlar, geriye gider.  **D İki kişi:** iki taraf çekişir, biri kazanır.
   - **E Nesnenin yolculuğu:** eşya elden ele, çağdan çağa.  **F Bir gün:** sabahtan akşama o çağdaki biri.  **G Yanlış bilinen:** herkesin bildiği → aslı.  **H Deneme:** Halit bugün yapmaya kalkar, olmaz/olur.
   - Facebook, Kitap ve Drama da kendi içinde döndürür. Leo'da bölüm sırası (tahmin, gezi, şarkı, oyun, saklambaç) her bölümde değişir, en az bir parça çıkar ya da yenisi girer.
   - **Bitiş de döner:** soru / cevap / döngü / espri / bilgi / sahne. Üst üste aynı olmaz; "Sen…? / Sence…?" son 5 videonun en fazla 2'sinde. Açıklamanın ilk satırı da her seferinde soru değil.
   - **Sabit cümle yok:** "Vay be", "Her gün tarihten bir ilk: İlkler" gibi her videoda tekrar eden söz seste kullanılmaz. Abone hatırlatması ekranda kalır; seste söylenecekse o hikâyeye özel bir cümleyle.
   - Merak sorusu 7.–10. sn'de kalır (kullanıcı kuralı) ama biçimi değişir: soru cümlesi, yarım kalan olay, karakterin kendi sözü, ekranda bir nesne.
6. **Hassas konuda avatar yok:** sağlık, hukuk, para ve siyasette hiçbir karakter (Halit dahil) uzman gibi tavsiye vermez. Eski reçete, ameliyat gibi konular yalnız "o zaman böyle yapmışlar" diye anlatılır.
Zamanlanmış 28–31 Ara Shorts'larına dokunulmadı; 1 Oca'dan itibaren her yeni video.

## KAPAK VE BAŞLIK TEKRARI YASAK (27 Ara 2026, kullanıcı: "kapaklar aynı olmasın, sanki tekrarlanıyor gibi; yazı, prompt, renkler, görseller her videoda değişsin; başlıklar birbirine benzemesin, tekrarlayan kelimeler olmasın") — BÜTÜN KANALLAR
Tespit: 31 eski kapağın hepsi lacivert zemin + sarı yazı + kırmızı etiket; 22–27 Ara'nın 10 kapağında üstte sarı satır, altında kırmızı satır, altta kırmızı etiket, sağda Halit. 19 Ara–31 Ara başlıklarında "yıl", "ilk", "en eski" dönüp duruyor. **Kasım'daki sabit "lacivert zemin %60 + sarı başlık + kırmızı etiket" kapak formülü KALKTI.**
1. **Kapak boş sayfadan çizilir.** Eski `Kapak.tsx` kopyalanıp yazısı değiştirilmez. Her videoda düzen, renk, yazı tipi, yazının yeri ve ana görsel birlikte değişir. Sabit köşe etiketi, sabit çerçeve yok.
2. **Düzenler (son 5 kapakta kullanılan seçilmez):** yakın plan nesne / kesit (yerin altı, evin içi) / boydan kişi / ikiye bölünmüş / kuşbakışı / dev yüz / kalabalık sahne / harita / siluet / neredeyse yazısız.
3. **Renk konudan gelir** (buz → açık mavi-beyaz, kahve → yeşil-kahve, yangın → siyah-turuncu). Son 5 kapağın renk çifti kullanılmaz. Dikkat çekmesi için zıtlık yüksek kalır; hangi renk olduğu değişir.
4. **Yazı tipi** son 3 kapaktakinden farklı (Anton, Lilita One, Caveat Brush, Alfa Slab One, Abril Fatface, Bebas Neue, Bangers, Baloo 2… `npm i @fontsource/<ad>`, latin-ext gerekir). En fazla 5 kelime, başlığın aynısı olmaz, cevabı sızdırmaz.
5. **Halit'in yüzü** 4 kapakta en fazla 1. Diğerlerinde o hikâyenin kişisi ya da nesnesi (yeni karakterler; büyük boy çizim `animasyon-3d/kapak_ciz.py`).
6. **Başlık:** son 5 videonun başlığında ve kapağında geçen hiçbir anlamlı kelime yeniden kullanılmaz ("ilk", "yıl", "en eski", "tarih" ve büyük sayılar dahil). Cümle yapısı da değişir.
7. **Aynı kalan:** önemli her şey 3:4 ızgara içinde (y 240–1680), yazı ile yüz kesilmez, sağ üst ve sol alt köşe boş, kapak 3:4 kırpılmış hâliyle de bakılır.
8. **Zorunlu kontrol:** `python3 kontrol/kapak_kontrol.py kapak.json kapak.png` → "UYGUN" çıkmadan gönderme; yayına giden `--kaydet` ile kaydedilip push edilir. Örnekler: `kapak/ornek/` (yalnız çeşit örneği; hiçbiri tekrar kullanılacak şablon değil, bilgileri doğrulanmadı).
Yayınlanmış ve 28–31 Ara için zamanlanmış videolara dokunulmaz.

## OYUNCULUK VE EL STANDARDI — BÜTÜN KANALLAR, DİKEY VE YATAY (28 Ara 2026, kullanıcı onayladı: "sen tüm videoları bu tarzda yap, karakter böyle olsun, yatay dikey tüm sohbetlerdeki karakterler böyle olsun"; parmak ve bilek için: "bu videodakiler güzel, doğallık var")
Ölçü: `animasyon-3d/ornek/pantomim/ONAYLI-ORNEK.mp4` (kütük üstündeki polis). Yeni video yapmadan önce bir kez aç, bak. Çizim, parmak, bilek ve bel hareketi bunun altında kalmaz.
- **Görünüm:** `animasyon-3d` karakterleri, aynı çizgi ve gölge. Tip her videoda farklı (aşağıdaki "Tip ve kurgu tekrarı yasak"), örnekteki polis kopyalanmaz.
- **Parmak ve bilek (29 Ara düzeltmesi, kullanıcı: "parmakların sürekli hareket etmesi itici duruyor"):** el durunca parmak da DURUR. Parmak yalnız el bir jeste giderken onunla açılıp kapanır, bilek kolu biraz geriden izler. Sürekli kıpırtı, havada salınan el, her kelimede inip kalkan el yok. Bunu `canli.py` verir. Konuşan/duran kişi `cekim.py` ile çizilir; o da artık `canli.py` + `oyun.py` kullanır. Eski `hareket.py` sabit elleriyle kullanılmaz ("yuru" hariç).
- **Kol:** el omuz etrafında yay çizer, dirsek sarkar, bilek ön kolun devamıdır (`kolakis.py`, `akis`). Bir jestten ötekine düz çizgiyle geçilmez, el yolda yüzün ve çenenin önünden kesmez. Bele konan el kalçanın yanında, sırtı dışarıda. Çizimden sonra `canli.yuz_kontrol(klasör, klip)` boş dönmeli.
- **Bel:** omurga beş parçadan dalga gibi bükülür, omuz ve baş sonra gelir. Kazık gibi gövde yok.
- **Oyunculuk (Chaplin'den yalnız oyunculuk, görünüm değil):** her an tek şey oynar, öteki uzuvlar sakin kalır. Hareketten önce küçük hazırlık, sonra duruş. Şaşırınca önce olaya, sonra seyirciye bakar. Kişi durumunu saklamaya çalışır, espri oradan çıkar. Sonuç bedeni etkiler: düşer, oturur, ıslanır.
- **Yüz:** şaşkınlık, gurur ve korku büyük oynanır, o anda kamera yüze yaklaşır.
- **Kıyafet:** kol gövdenin önünde seçilsin diye açık/orta renk. Ağzı kapatan bıyık yok (gerçek kişinin bıyığı varsa kalır, ağız görünür çizilir).
- **Yatay (16:9):** aynı araç, aynı kalite. Kişi küçük kalmaz: konuşan `plan":"yarim"` (belden yukarı, eller görünür) ve kare yüksekliğinin en az %70'i; boydan plan yalnız hareket gerekiyorsa. Dikeyde de konuşan için varsayılan `yarim`.
- **Kare hızı:** 24 (`cekim.py` varsayılanı). 12'ye düşürülmez, parmak ve bilek kopuk görünür.
- **Süre:** 1080 boyda kare ~3 sn, iki işlem yan yana (`TERS=1` ikinciyi sondan başlatır), arka planda. İkiden fazla işlem açılmaz.
- **Kapsam:** İlkler (yatay ve dikey), sözsüz global videolar, Facebook, 7 Gün Sonra/drama, kitap ve fıkra videoları. Leo'nun kadrosu ile Dracula, Gazali, Barış Manço kendi yüzleriyle sürer (27 Ara kararı); onlarda da el, bilek ve oyunculuk kuralı geçerli. Halit'in kendisi için HALİT HEP GÖRÜNÜR bölümü geçerlidir.
- Yayınlanmış videolar yeniden yapılmaz, bundan sonrakiler böyle çıkar.

## SES: SAKİN HALİT — BÜTÜN KANALLAR, BÜTÜN OTURUMLAR (29 Ara 2026, kullanıcı onayladı: "2. ses bana en yakını, 2. sesle devam edelim, karakterim de sakin normalde")
Neden: heyecanlanma, iç çekme, bağırma komutları yapay zekâyla yapılan bütün videolarda aynı duyuluyor. Ölçü `ses/ONAYLI-SES.mp3`. **29 Aralık 2026'dan itibaren yapılan HER videoda geçerli**, bekleme tarihi yok; bitmiş videolar yeniden seslendirilmez.
- **Model:** "halit" sesi (faD1KKcHnW1P7WYurhjM), eleven_v4, tek çekim.
- **Köşeli parantezli duygu komutu YOK:** `[excited] [gasps] [sighs] [laughs] [curious] [shouting] [whispers]` ve benzerleri metne girmez. Ünlem yok denecek kadar az. Altyazıda "HIH!", "OFF...", "HAHAHA", "HMM..." yazılmaz.
- **Duyguyu cümle taşır.** Kısa, düz, arkadaşına anlatır gibi. Onaylı metin: "Bilinen en eski deri ayakkabı... beş bin beş yüz yaşında. İçi ot dolu. Hâlâ da sapasağlam. Sahibi bunu mağarada bırakmış, gitmiş. Beş bin yıl... kimse dönüp almamış. Büyük ihtimal ayağını sıkıyordu." (Yapısı örnektir, cümleleri başka videoda tekrarlanmaz.)
- **Espri düz sesle söylenir**, köşedeki yüz ve el tepki verir. Yüz ifadeleri kuralı aynen sürer; sakin olan yalnız sestir.
- **Duraklar eşit olmaz.** ElevenLabs hepsini ~0,3 sn yapar, bu makine gibi duyulur. `ses/durak.py` ile ayarla: sürprizden ya da espriden önce +0,4-0,6 sn, birbirine bağlı cümlelerde -0,1/-0,2 sn. Açılıştaki ilk 3 saniyede uzun susma yok. Ağız, altyazı ve jest yeni zamanlarla kurulur (betik yazar).
- **Sakin, uykulu değil:** cümleler kısa kalır, bilgi peş peşe gelir. İlk günlerde izlenme yüzdesi eski sesle karşılaştırılır; düşerse kullanıcıya söylenir, kendiliğinden değiştirilmez.
- **Halit'in gerçek tepkileri (gülme, "hadi ya", "yok artık"):** kullanıcı kaydı sonra atacak. Gelince `ses/tepki/` altına kesilir, videoda en fazla 1-2 tane, yeri her seferinde farklı. Gelene kadar yerine yapay ses konmaz.
- **Kapsam:** Halit'in anlattığı her şey, Türkçe ve İngilizce. Drama ve kitap videolarında başka karakterlerin repliği role göre oynanabilir, anlatıcı sakin kalır. Leo'da çocuk karakterlerin neşesi sürer, Halit'in cümleleri sakin ve sıcak.

## HALİT HEP GÖRÜNÜR — BÜTÜN VİDEOLAR, BÜTÜN OTURUMLAR (28 Ara 2026, kullanıcı ONAYLADI: "tamam olmuş, bunu tüm videolara empoze et, tüm oturumlarda uyarla, tüm videolarda olsun")
**Başlangıç: HEMEN (29 Ara 2026, kullanıcı: "kurallar tüm sohbetlerde okunmuyor, Facebook kanalı eskisi gibi").** Eski "1 Ocak'ta başlar" notu KALKTI. Bundan sonra üretilen her video, hangi gün yayınlanacaksa yayınlansın, yeni halkayla çıkar; eski küçük anlatıcı (`HalitKucuk`) hiçbir yeni videoda kullanılmaz. Yalnız daha önce BİTMİŞ videolar yeniden yapılmaz. Kontrol: `kontrol/sablon_kontrol.py yeni.json video.mp4` halkayı videonun içinde arar, yoksa DÜZELT der.
**Teslim şartı:** video gönderilmeden ya da zamanlanmadan önce ilk, orta ve son kareye bakılır. Üçünde de Halit sol alt halkada yoksa video bitmemiştir.
- Halit'in anlattığı her videoda gerçek yüzü **ilk kareden son kareye** ekrandadır; sahne değişince kaybolmaz.
- Çizim: `animasyon-3d/halit3d.py` (gerçek yüz portresi, 5 ifade, ağız sese uyar, göz kırpar + yeni gövde, canlı parmak ve bilek). Eski çubuk kollu `HalitKucuk.tsx` yerine geçer. Plan: kelimeler, ifade, jest (jest adları README'de). Hızlı çizim: ikinci işlem `TERS=1`.
- **İfade cümlenin duygusu:** normal anlatım duz, şaşırtıcı bilgi saskin, üzücü uzgun, şaka gulen, merak merakli. İfade göz kapalıyken değişir (araç yapar).
- **Jest cümlenin anlamı:** sayı söylenince say, itirazda dur, "bilinmiyor"da omuzsilk, kendi yorumunda gogus, anlatırken anlat/ikna. 2-3,5 sn'de bir değişir, aralarda eller iner ve dinlenir; cümlelerin üçte biri jestsiz geçer. Her videoda sıra farklı. Üzgün cümlede eller sakin kalır.
- **Yer (28 Ara akşamı, kullanıcı: "biraz daha aşağı al, yatayda da dikey gibi yap, sol köşe, 4'te 1 kadar yeter, daha küçük de olabilir"):** iki yönde de sol alt köşede, sarı çizgili lacivert halkanın içinden çıkar.
  - Dikey: merkez x 250, y 1287, yarıçap 226. Altyazı hemen altında (orta y ~1594).
  - Yatay: merkez x 222, y 888, yarıçap 168 (baş dahil yüksekliğin ~%40'ı). Daha büyük yapılmaz, sahnenin ortası olaya kalır; altyazı x ~1010, y ~936.
  - Sahnenin asıl kişisi ve olayı halkanın sağına ve üstüne kurulur, elleri halkayla çakışmaz.
- Elini yüzünün önüne getiren jest yok (portre öne çizilir).
- **Remotion'da:** `animasyon-3d/HalitHalka.tsx` en üst katmana bir kez konur (`<HalitHalka klasor="halit/h" kare={N} />`), yer ve boy içinde sabit. Python filmlerinde örnek `animasyon-3d/ornek/anlatici.py`. Yer ve boy videodan videoya değişmez; değişen ifade, jest ve tişört rengidir.
- **Kapsam:** İlkler (dikey, yatay, uzun video), Facebook (Türkçe ve İngilizce), global İngilizce kanal, 7 Gün Sonra/drama, kitap ve fıkra videoları, X'e konan videolar. Kullanıcının kendi çektiği (Lego, el yapımı) ve Gemini'de kendi ürettiği videolar kapsam dışı.
- **Sözsüz global videolar da dahil:** Halit konuşmaz (`kelimeler` verilmez, ağız kapalı), olayı izleyip yüzü ve eliyle tepki verir: şaşırır, güler, omuz silker. Tepki olaydan 0,2-0,4 sn sonra gelir. Yalnız önemli anda oynar, arada sakin durur ki göz olaydan kaçmasın.
- **Leo:** Halit'in kendi açılış ve kapanış cümlelerinde görünür, çocukların konuştuğu sahnelerde çekilir. Filigran ve abone yazısı Leo'da yine yok.
- **Hassas konu (ölüm, katliam, afet):** ŞABLON YASAĞI sürer, o videoda görünmez.

## YENİ KARAKTERLER — BÜTÜN VİDEOLAR (27 Ara 2026, kullanıcı: "tüm videolar o karakterlerle çıksın")
- `animasyon-3d/` içindeki 125 karakter (adlar `karakterler.py`, görünüm `sayfalar/*.jpg`) artık videoların **varsayılan insanlarıdır**; Remotion'daki `Insan`/`karakterSeti` figürlerinin yerine geçer. Halit için yukarıdaki HALİT HEP GÖRÜNÜR bölümü geçerlidir.
- **Kurulum:** `bash animasyon-3d/kur.sh`. **Hareket + ağız:** `cd /home/claude/toon && python3 cekim.py plan.json <video>/public/karakter` (kelime zamanı verilince ağız sese uyar; kare ~3-4 sn, bu yüzden çekimleri kısa tut, işi arka planda yürüt). **Remotion:** `animasyon-3d/KareKarakter.tsx`.
- Çağa uyan karakter seçilir. Arşivde o çağ yoksa (Osmanlı, Selçuklu, Orta Çağ…) `karakterler.py`'ye yeni tarif yazılır, depoya eklenir; bir daha çizilmez. Aynı kişi üst üste iki videoda başrol olmaz, koyu kahve ten yok.
- Arka plan gerçekçi ve hareketli kalır; karakterin ışığı soldan gelir, sahne ona göre kurulur.
- **Dışında (kullanıcı 27 Ara 2026 onayladı: "kendi yüzleriyle devam etsin"):** Leo'nun kendi kadrosu (Leo, Anne, Biscuit, arkadaşlar) ve başlamış seriler (Dracula, Gazali, Barış Manço) kendi yüzleriyle sürer.

## MERAK SORUSU, 7.–10. SANİYE (26 Ara 2026, kullanıcı: bütün sohbetlerde, bütün videolarda)
İzleyici çoğunlukla 10–15. sn'de çıkıyor. Bu yüzden **7. ile 10. sn arasında, cevabı videonun sonunda verilen TEK bir soru** sorulur.
- **Belli etme:** "cevabı sonda", "sonuna kadar izle", "birazdan söyleyeceğim", "bekle", geri sayım, "?" kutusu gibi hiçbir işaret yok. Soru, hikâyenin doğal cümlesi gibi geçer ve anlatım durmadan sürer.
- **Senaryo sondan yazılır:** önce son cümle (cevap) seçilir, sonra ona götüren soru yazılır. Soru somut ve bu hikâyeye özel olur; genel "peki sonra ne oldu?" kullanılmaz.
- **Cevap erken sızmaz:** kapakta, başlıkta, ilk karede, açıklamada, ekran yazısında ve ara sahnelerde cevap görünmez. İlk karedeki en şaşırtıcı sonuç (ANA KURAL 2) aynen kalır; soru, o sonucun **henüz söylenmeyen** kısmını sorar (nasıl, neden, kim, sonunda ne oldu).
- **Arada ipucu:** ortada merakı canlı tutan 1 küçük gelişme olur, cevabı vermez.
- **Cevap son 3–6 sn'de, gerçekten ve net verilir.** Cevapsız ya da kandıran soru yasak. Cevap mümkünse ilk cümleye bağlanır (döngü).
- **Her videoda farklı söyleyiş.** Aynı soru kalıbı iki videoda üst üste kullanılmaz.
- **Diğer kurallarla sırası:** 0–7 sn açılış (soru yok, konuya dal) → 7–10 sn merak sorusu → 12–18 sn abone hatırlatması → gelişme → cevap → izleyiciye "Sence…?" sorusu yine en sonda, cevaptan sonra ve tek kısa cümle. 24 Ara'daki "soruyu sona sakla" kuralı izleyiciye sorulan bu görüş sorusu içindir.
- **Örnek (Bertha Benz):** 0 sn "Bu kadın kocasına bir not bırakıp arabayı aldı gitti." → 8 sn "Yolda yakıt bitti, benzinci diye bir şey de yok. Nereden bulacak?" → son "Eczaneden aldı. O eczane bugün dünyanın ilk benzincisi sayılıyor."
- **Uzun video:** 7–10. sn'deki soru videonun tamamını taşır, cevap finalde. Her bölümün kendi küçük sorusu da olabilir.
- **Kontrol:** kelime zamanlarında sorunun başlangıcı 7,0–10,0 sn arasında mı, cevap son 6 sn'de mi, arada sızıyor mu? Tutmuyorsa seslendirmeden ÖNCE metni düzelt (kredi boşa gitmesin). Yayından ~2 gün sonra 5.–11. sn'deki düşüş önceki videolarla karşılaştırılır.
- Yayınlanmış ve zamanlanmış videolara dokunma; sıradaki yeni videodan itibaren.

## ANA KURAL (23 Ara 2026, kullanıcı onayladı): ölçü TUTMA, süre değil. Bu bölüm aşağıdaki çelişen süre kurallarının yerine geçer
Veri (1 Eyl–23 Ara 2026, 134 Shorts, vidIQ):
- **Bin izlenme sınırı Eylül'den beri var.** Her video ilk gün ~1.000–1.200 izlenmelik bir deneme grubuna gösteriliyor, ertesi gün izlenme <15'e düşüyor. 4 ayda yalnızca 12 video 2.000'i geçti. Bunların 10'u <35 sn ve izlenme yüzdesi %65–78. ≥45 sn'lik 77 videonun hiçbiri 2.000'i geçmedi.
- **Abone uzunluktan değil tutmadan geliyor.** 40–70 sn videolarda: izlenme %50+ olan 31 video (ort. 30 sn izlenme) 1.000'de **2,42 abone ve 27,8 beğeni** getirdi. %50 altı 9 video (Aralık; ort. 19 sn) 1.000'de 1,05 abone ve 11,5 beğeni getirdi. Aralık'taki 45–60 sn videolar %25–35 izlendi: hem yayılmadı hem abone getirmedi.
- **Kayıp iki yerde:** (1) ilk saniye: deneme grubunun %40–50'si hemen kaydırıyor (engagedViews/views ≈ %50–60), (2) 5.–11. sn.
- Kare karşılaştırması: **Saç jölesi** (%72) cevabı ilk karede veriyor ("3500 yıllık jöle! öldükten sonra jöle sürdü"), 6 sn tek sahne ve tek kişi. **Masa oyunu** (%34) soruyla açılıyor ("Kurallar nerede?"), 12 sn'de 4 mekân var, karakterler küçük ve ekranın alt üçte birinde, konu 8. sn'de belli oluyor.

Kurallar (her yeni Shorts):
0. **HEDEF %100 İZLENME (kullanıcı 23 Ara 2026: "%100 yapmaya odaklanarak ilerle, bunu bir daha unutma").** Her Shorts, izleyici sonuna kadar izlesin ve döngüyle başa dönsün diye yapılır: hedef izlenme yüzdesi **%100 ve üstü**. %60 yalnızca alt sınırdır, başarı değildir. Kanalda bunun mümkün olduğunu gösteren videolar: ilnCq6rqWL4 (~53 sn, %94), GtUXG2J8CIw (~45 sn, %127, döngü), ddBpM2dCWiQ (~43 sn, %77), nSK6tbQfpW8 (~50 sn, %75). Bu videolar uzun olmasına rağmen izleyiciyi tuttu.
   - **Senaryo yazarken:** her cümle "izleyici burada kaydırır mı?" testinden geçer, geçemeyen cümle silinir. Yaklaşık her 5 sn'de yeni bir gösterme/sürpriz olur. Açıklama yapan, tekrar eden ya da "bilgi listesi" olan cümle olmaz.
   - **Bitiş:** video, son cümle bittiği anda biter. Bitişten sonra kuyruk, logo ya da sessiz kare olmaz. Son cümle ilk cümleye bağlanır (döngü). "Sıradaki…" teaser'ı döngüyü bozuyorsa kısaltılır.
   - **Süre, tutmaya göre ayarlanır:** hikâye 35 sn'de %100 tutamıyorsa video kısaltılır, uzatılmaz.
   - **Her video yayından ~2 gün sonra kontrol edilir:** izlenme yüzdesi, "İzlemeye devam edenler" oranı ve izleyici eğrisinde en büyük düşüşün olduğu saniye kaydedilir. Bir sonraki videoda o saniyedeki hatanın tekrarı yasaktır.
1. **Başarı ölçüsü (her video için kapı):** izlenme yüzdesi **en az %60** (hedef %100, kural 0) ve Studio'da "İzlemeye devam edenler" **%70+**. Abone ve beğeni bunun sonucu. İzlenme sayısı tek başına ölçü değil.
2. **Açılış = saç jölesi kalıbı:** en şaşırtıcı sonuç ilk karede, büyük yazıyla ve seste ("Bu adam öldükten sonra bile…"). Açılışta soru ve Halit anlatıcı figürü yok. İlk 10 sn'de **tek sahne, tek kişi, mekân değişmez.** Tarih, yer ve isim en fazla 1 kısa cümle, sonraya kalır.
3. **Karakterler büyük:** ana karakter ekran yüksekliğinin en az yarısı. İlk karede küçük figür ve boş alan olmasın.
4. **Süre: hikâye belirler, 22–50 sn, her video farklı (27 Ara ŞABLON YASAĞI 2).** Eskisi: 35–45 sn (eski "45–60 sn" kuralının yerine). Hikâye kalıbı (sorun → kim → dönüm → "Sence…?") kalır, dolgu atılır. Bir video %60 tutmayı geçerse sonraki benzer videoda 50 sn denenir. Önce tut, sonra uzat.
5. **Değerlendirme:** bu kalıpla çıkan 7 videodan sonra aynı analiz tekrarlanır (izlenme %, 2.000'i geçen video sayısı, 1.000'de abone/beğeni). Kural o zaman veriye göre güncellenir.
6. **Ayrıntı standardı (kullanıcı 23 Ara 2026):** analiz, araştırma ve konu bulma gibi her iş **en ayrıntılı şekilde** yapılır. Bütün videolar ve uygun veri boyutları incelenir, gruplar ve sayılar verilir, video kareleri gerektiğinde açılıp bakılır. Konu önerilerinde her fikir için şunlar yazılır: ilk kare, ilk cümle, 5. sn sürprizi, döngü bitişi ve neden %100 tutabileceği. Yüzeysel özet yazılmaz.
7. **Yayın ritmi (kullanıcı 21 Ara 2026, "günde 1 / 17:45" kararının yerine; hafızadan aktarıldı):** günde 2 İlkler Shorts, 13:15 ve 17:45 (TR), Instagram, TikTok ve YouTube'da birlikte; ayrıca Pazar günü 1 uzun video.
8. Ölçülemeyen ama olası etken: kanal adı "Halit ATALAY" ve kanalda Lego/oyuncak/tarih karışık olduğu için Shorts izleyicisi kanal sayfasında "İlkler"i görmüyor. Bu durum abone olmayı düşürebilir. Veriyle kanıtlanmadı, karar kullanıcıda.

## ABONE NEREDEN GELİYOR (28 Ara 2026, vidIQ, 1 Eyl–28 Ara 2026). BULGU, kural değişmedi; süre kararı kullanıcıda
- **Kaynak:** Shorts 116 abone (1.000 gerçek izlenmede 1,27), uzun video 49 (1.000'de **2,25**), videoya bağlanmayan (kanal sayfası, arama) 29. Kayıp 87, bunun 80'i videoya bağlanmıyor. Net +107. Abone getiren 99 video var, tek bir video öne çıkmıyor.
- **En çok abone getirenler:** Gokidy kış serisi çam ağacı (12) ve kardan adam (11), ikisi de Ara 2024'ün ~32 dk'lık uzun videoları. Mevsimlik aramayla geri geldiler, toplamın %14'ü. Gokidy yılbaşı kızağı (20 Ara 2026, 55 dk) 3 abone. Shorts'ta en iyiler İLK YAPIŞTIRICI (2:10, %59), peynir (64 sn, %59) ve kayık (64 sn, %61), her biri 4 abone. Bira, sulama kanalı, Mısır yılbaşı, ip/Neandertal ve İLK BEYİN ÇİPİ 3'er abone getirdi. Ortak nokta: Ekim–Kasım dönemi, 45–140 sn, %50–74 izlenme ve "belli bir kişi bir şey buldu/yaptı" hikâyesi.
- **Shorts'ta abone saniyeye bağlı (158 Shorts):** ortalama izleme 40+ sn olanlar 1.000'de **4,27** abone getirdi, 25–40 sn olanlar 2,95, 15–25 sn olanlar **1,15**. Video uzunluğuna göre: 62–180 sn **4,57**, 30–45 sn 1,63, 30 sn'den kısa **0,99**. İzlenme %75+ olanlar 1,53 (çoğu 14 sn'lik eski oyuncak Shorts'u), %40–60 olanlar 2,66.
- **Anlamı:** izlenme yüzdesi tek başına abone getirmiyor, izleyicinin kaldığı saniye getiriyor. Çok kısa ve yüksek yüzdeli video az abone getiriyor. Bu, "22–50 sn, kısa tut" yönüne kısmen ters düşüyor. **Çekince:** 62–180 sn'lik Shorts'ların çoğu Kasım'dan (kanalın en iyi ayı, 78 abone); süre ile dönem birbirinden ayrılamıyor.
- **Aylık abone (+/−):** Eyl 24/24, Eki 49/27, Kas **78**/23, Ara (28'ine kadar) 43/13. Aralık'ta izlenme Kasım'dan fazla (51.367'ye karşı 36.037), abone yarı yarıya.
- **Ölçülemeyenler:** abonelik kaynağı (video sayfası mı, kanal sayfası mı) Studio'da Kitle > "Abonelik kaynakları" kartında görülür; ülke bazında abone verisi gelmedi.
- **Öneriler (karar kullanıcıda):**
  - Kış/yılbaşı Lego uzun videoları her yıl abone getiriyor; yılbaşına bir tane daha.
  - İlkler'de ek hedef: ortalama izleme 30+ sn. %100'e kısaltarak değil, 10.–16. sn'deki kopuşu kapatarak gidilsin.
  - 25–31 Ara'nın ~28 sn'lik grubu 3 Oca'da bu bulguyla karşılaştırılacak. 1.000'de abone yine 1'in altındaysa süre aralığını 40–55 sn'ye çekmek kullanıcıya önerilecek.

## Haftalık kontrol (27 Ara 2026, vidIQ, veri 24 Ara'ya kadar). Kural değişmedi, %100 hedefi ve ayrıntı standardı aynen geçerli
- **Hafta (18–24 Ara) / önceki (11–17 Ara):**
  - Shorts gerçek izlenme (engagedViews): 7.388 / 6.198.
  - Abone: 5 / 2. 1.000'de abone 0,68 / 0,32 (hedef 2+).
  - Beğeni: 75 / 33. 1.000'de beğeni 10,2 / 5,3 (hedef 20+).
  - **Ortalama izlenme yüzdesi: %34,1 / %39,3 (düştü; hedef %100).** Ortalama izleme süresi 17,8 / 17,6 sn.
  - engagedViews/views %57 / %54: deneme grubunun ~%43'ü hâlâ ilk saniyede kaydırıyor.
- **23 Ara ANA KURALI bu veride henüz denenmedi:** 13–24 Ara'da çıkan 15 Shorts'un 14'ü 47–60 sn (22–24 Ara'dakiler tam 60 sn). 35–45 sn'lik video yok. Tek kısa video Çorap (24 Ara 17:45, 28 sn), kuraldaki alt sınırın da altında.
- **Süreye göre (13–26 Ara analitiği):** 28 sn (1 video) %57,6, 1.000'de 10,7 beğeni ve 1,19 abone. 47–60 sn (14 video) %31,6, 1.000'de 11,3 beğeni ve 0,55 abone.
  - Çorap herkese açık sayaçta 2.381'e ulaştı (27 Ara); son 14 günde 2.000'i geçen tek video o. 47–60 sn'lik 14 videonun hepsi 983–1.291 izlenmede durdu.
- **En önemli bulgu:** ortalama izleme süresi videonun uzunluğundan bağımsız olarak 15–20 sn (Çorap 16 sn, 60 sn'likler 15–20 sn). Yani kısaltmak yüzdeyi yükseltiyor ama izleyiciyi daha uzun tutmuyor. %100'e giden yol 10.–16. sn'deki kopuşu kapatmak. Bu, 26 Ara'daki 7.–10. sn merak sorusu kuralını destekliyor (henüz ölçülmedi).
- **Saat (az örnek, hüküm yok):** 13:15 (3 video) %29,4, 0 abone, 1.000'de 8,4 beğeni. 17:45 (≥45 sn, 9 video) %31,3, 5 abone, 1.000'de 12,9 beğeni.
- **20 Ara'daki 27 Ara karar noktası:** 18–24 Ara videolarında izlenme yüzdesi %45'e (gerçekleşen ~%30) ve 1.000'de beğeni 15'e (gerçekleşen ~12) çıkmadı. Kural gereği süre kullanıcıya yeniden soruluyor. Ayrıca iki kural çelişiyor: ANA KURAL "35–45 sn" diyor, 24 Ara'daki açılış kuralı "Shorts 30 sn civarı" diyor. Karar kullanıcıda; o zamana kadar ANA KURAL (35–45 sn) geçerli.
- **Sonraki ölçüm:** 25 Ara ve sonrası Shorts'lar (gözlük, Lego, matkap, ameliyat, ninni, pantolon…) 3 Oca haftalık kontrolünde ilk 35–45 sn / merak sorusu grubu olarak ölçülecek. 7 video dolunca ANA KURAL 5'teki değerlendirme yapılacak.

## KARAR (13 Ara 2026, kullanıcı): GÜNDE 1 VİDEO (21 Ara: günde 2, 13:15 + 17:45 — ANA KURAL 7) — bu bölüm aşağıdaki çelişen kuralların yerine geçer
- Kullanıcı: "3 video denedim olmadı, 2 denedim olmadı, 1 deneyelim." Artık **günde tek Shorts**, daha özenli.
- **Saat (TR): her gün 17:45 — SABİT, değiştirme** (kullanıcı 13 Ara: "21 çok geç, bu saat değişmesin"). Hafta sonu dahil, Çatalhöyük dahil hep 17:45.
- **Kalıp:** hikâye kalıbı (kural 2) artık **varsayılan**, ~~45–60 sn~~ → **35–45 sn (23 Ara ANA KURAL)**. 2'ye 2 test iptal: günde 1 videoyla 4 gün sürer; Kasım verisi (1.000'de 20–40 beğeni, 3 abone) zaten cevabı veriyor. Kısa bilgi vuruşu kalıbı kullanılmaz.
- **Çatalhöyük'te 1 Gün DURDURULDU** (kullanıcı 13 Ara: "Çatalhöyük hikâyesi de olmasın, İlkler nerede kaldıysa oradan devam"). Her gün normal İlkler, konular.md sırasından (sıradaki: İlk gazete). Çatalhöyük Shorts'u ve ondan yapılan haftalık yatay derleme yok.
- **Oyuncak (toybox) dersi:** eski konuşmasız kutu açma Shorts'ları dilden bağımsız, sessiz izlenince de anlaşılır ve döngüye girdiği için ~10 bine çıkıyordu; kanala bağ kurmadığı için 10 binde kesiliyordu. İlkler'e uyarlanan kısım: **ilk 3 sn sesi kapalı izleyen için de anlaşılır olsun** — ekranda büyük, net bir eylem (kişi + nesne + tepki), yazı tek başına yük taşımasın.
- **Kanalın iki hattı (kullanıcının asıl planı, 13 Ara):** Shorts = İlkler (bilgi aktarma). **Uzun videolar = Lego / blok setler ve el yapımı ürünler**: kullanıcı kendisi çeker, Claude başlık, açıklama, kapak ve yayın planını hazırlar. Uzun video büyümesi aramadan gelir: başlıkta set adı + model kodu + "nasıl yapılır / yapımı", markette kampanya dönemine denk getir. İki hat ayrı ölçülür (Shorts: 1.000'de abone/beğeni; uzun: arama trafiği, izlenme süresi). İlkler'in uzun/yatay derlemeleri bu hattın yerini almaz.
- **Haftalık yatay derleme (kullanıcı 14 Ara 2026): "İnsanlığın 34 İlki" tarzında haftada 1 uzun video.** Gerekçe: o video ~100 izlenmeye yaklaştı ve izleyiciden "güzel" yorumu aldı.
  - Yayın: **her Pazar 17:45**, Lego uzun videolarıyla aynı hatta, onların yerine geçmez.
  - İçerik: o haftanın 7 İlkler Shorts'u **yatay (1920x1080) olarak yeniden çizilir** ve tek, birbirine bağlı bir yolculuk hâline getirilir. Yeni ElevenLabs sesi yok; Shorts seslerinin aynısı kullanılır. Bölüm geçişlerinde kısa başlık kartı ve Halit köşe anlatıcı olur.
  - **Bulanıklık kuralı:** 34 İlki videosunun başı bulanık çıkmıştı. Dikey kareyi büyütüp yataya koymak yasak; her sahne doğrudan 1920x1080 çizilir ve render edilir. Teslimden önce ilk 30 saniyeden 3 kare alınıp keskinlik gözle kontrol edilir.
  - **Gerçekçi 3D sahneler (kullanıcı 23 Ara 2026):** Pazar yatay videosunda gerçekçi 3D **stil** kullanılır; videoyu İlkler YouTube sohbeti yapar. Sistem hazır: `gercekci-3d/` (önce README.md). Kredi harcamaz.
    - Render yavaş (10 sn ≈ 1–1,5 saat), bu yüzden videonun tamamı değil: **ilk ~10 sn açılış + konuya uyan 1–3 kısa ara çekim** 3D, kalanı normal animasyon.
    - 3D render'ı Pazar'a bırakma; en geç Cumartesi arka planda başlat, kareler kaldığı yerden sürer.
    - **GÖBEKLİTEPE İLE AÇMA (kullanıcı 23 Ara 2026: "neden Göbeklitepe sürekli"):** 3D sahneler o haftanın konusuna göre çizilir. Hazır Göbeklitepe çekimleri yalnız konu gerçekten Göbeklitepe ise kullanılır; motor (ışık, insan, saç, kürk) yeni mekânlar için temel alınır.
    - Doğrudan 1920x1080 çiz. Tilki görünen videonun açıklamasına README'deki lisans satırını ekle.
- Başarı ölçüsü değişmedi: 1.000 gerçek izlenmede abone (hedef 2+) ve beğeni (hedef 20+). İlk karşılaştırma 20 Ara haftalık kontrolünde.

## Güncelleme (20 Ara 2026, haftalık analiz, veri 17 Ara'ya kadar)
**Değişen kural — abone hatırlatmasının yeri (17 Ara kuralı 3 ve Kurallar/4'teki "%60–70" yerine, 27 Ara'ya kadar TEST):**
- Hatırlatma **12.–18. sn arasına** (videonun ~%22–32'si), ilk küçük sürprizin hemen ardına alınır. Ses + ekran birlikte, en fazla 2 sn; sahne durmaz, hikâye altında akmaya devam eder.
- Neden: iki videonun izleyici eğrisine bakıldı. Gazete (58 sn) ve Protez (56 sn) videolarında %60–70 noktasına izleyicinin yalnızca ~%14–26'sı ulaşıyor; 12.–18. sn'de ise ~%36–50'si hâlâ orada.
- Ayrıca ikisinde de 32.–37. sn arasında ikinci bir kopuş var: kalan izleyicinin üçte birinden fazlası çıkıyor. Bu, hatırlatmanın önerilen yerine denk geliyor ama sebebin hatırlatma olduğu **kanıtlanmadı** (videoların o saniyesi izlenmedi).
- **Asıl kayıp 5.–11. sn'de:** izleyicinin yaklaşık yarısı burada gidiyor. İlk 5 sn neredeyse kayıpsız; kopuş hemen ardından geliyor. Muhtemel sebep (videonun kendisi izlenmedi, tahmin): açılıştan sonra "kim, nerede, ne zaman" anlatımına geçilmesi. Denenecek kural: **5.–10. sn arasına ikinci bir olay/sürpriz koy**; tarih, yer ve isim bilgisi tek kısa cümleyi geçmesin, kalanı sonraya kalsın.

**Uzunluk:** ~~henüz kanıtlanmadı, kural şimdilik aynı (45–60 sn)~~ → 23 Ara ANA KURAL: 35–45 sn, ölçü tutma (%60+).

| 3–17 Ara arası çıkan 21 Shorts | Video | Gerçek izlenme | 1.000'de beğeni | 1.000'de abone | İzlenme % |
|---|---|---|---|---|---|
| <35 sn | 10 | 11.100 | 7,3 | 0,27 (3 abone) | 64 |
| 35–39 sn | 4 | 2.306 | 6,9 | 0,43 (1 abone) | 46 |
| ≥40 sn | 7 | 4.467 | 9,2 | 0,22 (1 abone) | 34 |
| (bunun ≥45 sn olanı) | 5 | 3.292 | 10,9 | 0,30 (1 abone) | 35 |

- Ekim–Kasım'daki "45–70 sn = 1.000'de 3,1 abone" sonucu Aralık'ta **tekrarlanmadı** (beklenen ~10 abone, gelen 1). Uzunluk tek başına abone getirmiyor. Beğeni biraz daha iyi ama hedefin (20+) yarısı.
- 56 sn'lik videolar da 30 sn'likler gibi ortalama ~19 sn izleniyor.
- 18 Ara'dan sonraki videolar (17 Ara "eylemle açılış" kuralı) henüz veride yok. **27 Ara'da karar:** bu videolarda izlenme %45'e, beğeni 1.000'de 15'e çıkmadıysa süreyi kullanıcıya yeniden sor.

## Güncelleme (17 Ara 2026, günlük kontrol, kullanıcı: "videolarda uygula") — her yeni Shorts'ta zorunlu
Veri (7–17 Ara, 13 Shorts): 1.000 gerçek izlenmede 0,28 abone, 7,5 beğeni. Gazete (13 Ara, ~55 sn, hikâye) beğeniyi 10,9'a çıkardı ama 0 abone; izleyicinin çoğu ilk ~19 sn'de çıktı (%34,5 izlenme yüzdesi). En çok abone getiren: evcil kedi (2 abone, %68).
1. **İlk 3 sn soru DEĞİL, eylem.** Videoyu "Sen…?" / "Sence…?" sorusuyla açma. İlk karede büyük, net bir eylem olsun: kişi + nesne + tepki (sesi kapalı izleyen de anlasın). Seslendirmenin ilk cümlesi de bu eylemi anlatsın ("Johann her hafta haberleri elle kopyalıyordu… ve yetişemiyordu!").
2. (27 Ara: 5 videonun en fazla 2'sinde) **"Sen…? / Sence…?" sorusu yalnızca iki yerde:** videonun son 5–10 sn'si (seste de sorulur) ve açıklamanın ilk satırı. Başta tekrarlanmaz.
3. **Orta abone hatırlatması:** ~~en şaşırtıcı anın hemen ardından (~%60–70)~~ → 20 Ara'dan itibaren 12.–18. sn (yukarıdaki test); hem ekranda animasyonlu "Abone ol" hem seste "Her gün tarihten bir ilk: İlkler." İkisi birden; yalnız ekranda olması yetmez.
4. **YouTube da 17:45'te (TR) çıkar, zamanlanarak.** Doğrudan yayın yapma: 15–17 Ara Shorts'ları 20:35–20:50'de çıktı, Instagram/TikTok ise 17:45'te. Yükleme 17:45'ten önce bitmişse yayın zamanı 17:45 olarak ayarlanır.
5. ~~**Günde tam 1 Shorts:**~~ (21 Ara: günde 2, ANA KURAL 7) aynı güne 2 Shorts koyma, gün atlama (15 Ara'da 2 tane çıktı, 14 Ara'da hiç yoktu). Hazır fazla video varsa ertesi günün 17:45'ine zamanla.
6. **Konu seçerken insan/hayvan bağı öncelikli** (kedi, köpek, aile, çocuk): abone getiren tek konu tipi bu oldu.

**Teslim öncesi kontrol listesi (her Shorts):** ☐ kapak_kontrol.py UYGUN dedi (kapak, renk, yazı, başlık kelimeleri) ☐ sablon_kontrol.py UYGUN dedi (süre, başlık, iskelet, bitiş, donma) ☐ yeni karakterler ☐ ilk kare en şaşırtıcı sonuç, büyük yazı, soru değil ☐ ilk 10 sn tek sahne + tek kişi, karakter ekranın yarısı ☐ 5.–10. sn'de ikinci sürpriz ☐ 7.–10. sn'de merak sorusu, cevabı son 3–6 sn'de, "cevap sonda" denmedi, cevap kapak/başlıkta sızmıyor ☐ 12.–18. sn'de ekran + ses abone hatırlatması (≤2 sn) ☐ bitiş öncekinden farklı ☐ YouTube 17:45'e zamanlandı ☐ o gün başka Shorts yok.

## Güncelleme (13 Ara 2026): asıl sorun kalıp, sadece süre değil
- Beğeni düşüşü **25–27 Kasım'da** başladı: izlenme günde 2.000–3.800'e çıktı ama beğeni günde 15–25'te kaldı (Ekim–Kasım ortası: 500–1.000 izlenmeye 30–50 beğeni).
- Bu tarih, videoların **hikâye kalıbından** ("sorun → kim → nasıl çözdü → Sence…?") **bilgi vuruşu kalıbına** ("Bu adam X yaptı!" + birkaç bilgi) geçtiği zamana denk geliyor.
- Kanıt: Kasım'daki 36 sn'lik güvercin videosu 1.256 izlenmede 20 beğeni aldı; Aralık'taki 34 sn'lik tuvalet kâğıdı 1.544 izlenmede 4 beğeni. Süre aynı, kalıp farklı.
- 10–12 Ara videoları 36–40 sn'ye uzatıldı ama kalıp aynı kaldı: izlenme yüzdesi %34–49'a düştü (30 sn'lik hitlerde %65–78), izlenme ~1.000'de durdu, beğeni geri gelmedi (CV 932 izlenme/1 beğeni, Harita 949/1). **Kısa bilgi videosunu doldurarak uzatmak işe yaramıyor.**

Uzunluğa göre (15 Eki–13 Ara, 74 Shorts):

| Video uzunluğu | Ort. gerçek izlenme | 1.000'de beğeni | 1.000'de abone |
|---|---|---|---|
| <35 sn | 1.160 | 8 | 0,36 |
| 35–45 sn | 640 | 20 | 1,3 |
| **45–70 sn** | 575 | 28 | **3,1** |
| 70 sn+ | 527 | 41 | 1,5 |

Hedefe (1.000'de 2+ abone) ulaşan tek grup 45–70 sn. Kısa video daha çok gösteriliyor ama izleyici beğenmeden kaydırıyor. **Başarı ölçüsü izlenme değil:** 1.200 izlenmede 25 beğeni + 3 abone getiren video, 4.000 izlenmede 13 beğeni + 0 abone getirenden daha iyi.

## Durum (11 Ara 2026)
- İzlenme 3 kat arttı (1–7 Ara: 17.611 gerçek izlenme/hafta; 10–16 Kas: 6.074).
- Ama abone düştü: 10–16 Kas haftada 20 → 1–7 Ara haftada 6.
- Beğeni 1.000 izlenmede 29 → 7'ye düştü, yorum neredeyse sıfır.
- Sebep: videolar ~60 sn'den ~30 sn'ye indi. Kısa video çok dağıtılıyor ama izleyici kanala bağlanmıyor.

| Ortalama izleme süresi | 1.000 izlenmede abone | 1.000 izlenmede beğeni |
|---|---|---|
| <25 sn (Aralık, ~30 sn'lik videolar) | 0,75 | 9,5 |
| 25–45 sn (Kasım, 45–64 sn'lik videolar) | 2,3 | 25,8 |
| 45 sn+ (Ekim, 1,5–2,5 dk) | 2,2 | 44,7 |

## Kurallar
1. ~~**Uzunluk: 45–60 sn** (13 Ara'da 40–50'den güncellendi).~~ → 23 Ara: **35–45 sn**, ölçü tutma (%60+), en üstteki ANA KURAL. 35 sn'nin altına inme. 60 sn'yi geçme (Ekim'deki 2 dk'lık videolar az dağıtıldı). Süre, metni şişirerek değil hikâyenin adımlarıyla dolsun (kural 2).
2. **Kalıp: hikâye, bilgi vuruşu değil.** Kasım'da 1.000'de 20–40 beğeni getiren yapı:
   1. **Sorun / şaşırtıcı durum (0–3 sn):** kişi + şaşırtıcı eylem + ekranda görünen nesne. Cevap ilk 3 sn'de verilsin ama hikâye bitmesin. Örnek: "Mızrak ucu her darbede kayıp düşüyordu…", "Zürafanın başı kalbinden iki metre yukarıda. Peki eğilip kalkınca neden bayılmaz?"
   2. **Kim, ne denedi (3–20 sn):** tek bir insan, somut adımlar ("Boncuk ustası matkabı azı dişine dayadı").
   3. **Dönüm noktası / sonuç (20–40 sn):** en şaşırtıcı an burada (abone hatırlatması artık burada değil, 12.–18. sn'de).
   4. **Neden önemli + "Sence…?" (son 5–10 sn):** izleyiciyi fikir söylemeye çağıran tek soru, seste de sorulsun.
   - Tuttu (açılış): "Bu adam öldükten sonra bile saçına jöle sürdü!" (%72 izlenme yüzdesi)
   - Tutmadı (açılış): "…tuvalette kâğıt kullandı… ama bir kuralı vardı" (%45, merak sonra cevaplanıyor)
   - Tutmadı (kalıp): 30 sn'lik bilgi vuruşunu 40 sn'ye uzatmak (oyun tahtası %34, reçete %49 izlenme yüzdesi).
3. **Konu: gündelik + komik + insani olanlar kazanıyor.** En iyiler: saç jölesi, okulda sopa yiyen öğrenci, ilk şaka (PIRT), Gılgamış'ı okuyup soyunan adam, öğretmene hediye. Zayıflar: şikâyet, bahane, ilk yazar, papirüs, kadın doktor (önemli ama "kuru" anlatıldı). Önemli bir konu seçersen mutlaka komik/insani açıdan gir.
4. **Abone çağrısı ve kapanış:** sondaki döngü (loop) kuralı ve "Sıradaki…" teaser'ı korunur, sona ayrıca CTA konmaz. Ortadaki animasyonlu "Abone ol / Takip et" hatırlatması ~~videonun en şaşırtıcı anının hemen ardına (~%60–70)~~ 12.–18. sn'ye (20 Ara testi) konsun ve seste kısa bir cümleyle desteklensin: "Her gün tarihten bir ilk: İlkler." Teaser'da kanal adı geçsin ("Sıradaki ilk…"). Açıklamanın ilk satırı yoruma çeken tek soru olsun. Aralık videolarında yorum ~0.
5. ~~**Başlık kalıbı:** `Tarihteki İLK X: …`~~ KALKTI (27 Ara, KAPAK VE BAŞLIK TEKRARI YASAK 6): sabit başlık kalıbı yok.
6. **Yayın saatleri (TR):** ~~hafta içi 17:00 ve 21:00, hafta sonu 13:00 ve 21:00~~ → 13 Ara'dan itibaren **günde 1, her gün 17:45 (sabit)** (en üstteki KARAR bölümü).

## Test planı (13 Ara'dan itibaren) — İPTAL (günde 1 video kararı; hikâye kalıbı varsayılan)
- ~~Sıradaki 4 Shorts: **2'si hikâye kalıbında (50–60 sn)**, 2'si şimdiki bilgi vuruşu kalıbında. Aynı saat dilimlerinde, konular benzer çekicilikte olsun.
- Yayından 3 gün sonra karşılaştır: 1.000 gerçek izlenmede beğeni ve abone, izlenme yüzdesi. Kazanan kalıp sonraki videoların varsayılanı olur.~~
- Kontrol edilecek (13 Ara): "Yemek tarifi" (4PLl9QSMMA8) 2 günde 24 izlenme / 0 beğeni — kontrol edildi (13 Ara): herkese açık, uyarı yok, izlenme yüzdesi %74,8; YouTube akışta hiç denememiş. Silip yeniden yükleme (kopya içerik riski), olduğu gibi kalsın. "Çatalhöyük" (y65UUYyabPs) herkese açık görünmüyor, görünürlüğünü kontrol et.

## İzleyici kim? (vidIQ kanal denetimi, 11 Ara)
- İzleyenler (son 30 gün): **25–34 yaş %31, 35–44 %29**, 13–17 %16, 18–24 %8. Erkek %60, kadın %40. Yani ana kitle yetişkin.
- Abone örtüşmesi ise çocuk kanallarında (Sesegel Çocuk, Daha 17, Blok3, Tonguç 6. Sınıf): eski **oyuncak videolarından** gelen aboneler. YouTube aramasından gelen trafiğin neredeyse tamamı hâlâ "robot araba", "piccolo mondi", "ozmo yumurta" gibi oyuncak aramaları; tarih araması yok denecek kadar az ("falaka", "kalp nakli").
- Sonuç: Komik/insani açı herkes için tutuyor, ama dili çocuksulaştırma; yetişkin merakına hitap et ("bunu bilmiyordun").
- Oyuncak videoları kanalın kimliğini karıştırıyor. Liste dışı yapmak kullanıcının kararı (izlenme saatinin bir kısmı onlardan).

## Instagram ve TikTok (vidIQ, 13 Ara 2026, son 30 gün)
- **Instagram büyüyor:** 452 takipçi, 30 günde +221 / −15; 275 bin görüntülenme, 522 kaydetme, 241 paylaşım. Reel başına normal ~1.300–2.000.
- **Hit: İlk diş macunu (9 Ara) → 30.909 görüntülenme, 385 kaydetme, 130 paylaşım, %55 izlenme.** Kaydetme/paylaşma getiren şey: denenebilir, elle tutulur tarif + "sen dener miydin?" sorusu. Bu tip "eski tarif / eski kullanım talimatı" konuları öncelikli.
- IG izlenme yüzdesi: 25–29 sn videolar %46–54, 36–40 sn videolar (10–12 Ara) %29–36. Bilgi videosunu uzatmak IG'de de düşürüyor — 45–60 sn olacaksa gerçekten hikâye olmalı (kural 2), dolgu olmamalı.
- **TikTok (@tarihinilkleri):** video başı 270–2.100 izlenme (kılıç 2.131/40 beğeni, Barış 1.625, sakız 1.226). Beğeni oranı YouTube'dan yüksek (%2–4). Yorum her platformda ~0: açıklamadaki soru yetmiyor; ilk yorumu kanal olarak sabitle ve gelen her yoruma cevap ver.
- Facebook: vidIQ yalnız Facebook **Sayfası** bağlayabiliyor, kişisel profil bağlanamaz.

## Shorts → kanal köprüsü (en büyük eksik)
- Shorts izlenmelerinin %90'ı Shorts akışından; kanal sayfasına geçiş son 30 günde **%48 düştü**.
- Yapılacak: her Shorts'a YouTube Studio'da **"İlgili video"** olarak uzun derleme videoyu bağla: "İnsanlığın 34 İlki Tek Videoda" (pM1SPvgNSio) veya konuya uygun "…ın İlkleri" videosu. Shorts izleyicisini uzun videoya ve kanala taşır.
- Uzun videolarda arama %46, dış kaynak %27 → uzun video başlıkları aranabilir olsun ("Paranın İlk Hikâyesi" tipi iyi; 67% izlenme yüzdesiyle en iyi uzun video hQSy2oDg-io).

## Yayın saati (abone aktivitesi, TR saati)
- Aktivite en yüksek: **akşam 20:00–23:00**, özellikle **Cuma 18:00–21:00** ve **Cumartesi 12:00–15:00**.
- Öğle 13:00 hafta içi zayıf saat. Karar (kural 6): hafta içi **17:00 ve 21:00**, hafta sonu **13:00 ve 21:00**.
- Shorts → uzun video "İlgili video" bağlantısı YouTube API'de yok (vidIQ dahil hiçbir araç yapamıyor); yalnızca YouTube Studio'dan elle eklenebiliyor.

## Dünyada tutan kalıplar (vidIQ outliers, İngilizce tarih Shorts, son 3 ay)
- "Bir çocuk/sıradan biri X buldu" (11 yaşında çocuk mamut buldu, 13 yaşında çocuk yazıt buldu → 7–445x breakout)
- "N bin yıl boyunca mühürlü kaldı / çölde bulundu" (gizli kalmış + zaman sayısı)
- Türkiye'de bulunan rekorlar (Al Jazeera: "Türkiye'de bulunan en eski gemi enkazı" 6x) → yerli konu, Türk izleyici için avantaj.

## Kredi bütçesi (vidIQ, ayda 2.000)
- Günlük kontrol: 5/gün ≈ 150/ay
- Haftalık derin analiz + konu fikirleri: ~25/hafta ≈ 110/ay
- Aylık kanal denetimi + abone analizi: 15/ay
- Toplam ≈ 275/ay. Kalan ~1.700 kredi elle istenen işler için (başlık/kapak puanlama, ek araştırma).

## Takip ölçüsü
Haftalık **1.000 gerçek izlenmede abone** sayısı. Şu an ~0,4 (13 Ara). Hedef: 2+. İkinci ölçü: 1.000 gerçek izlenmede beğeni, şu an ~7, hedef 20+ (Kasım seviyesi).
Video uzunluğu değişikliğinden 1 hafta sonra karşılaştır.

### Haftalık kontrol (20 Ara 2026, veri 17 Ara'ya kadar)
- 11–17 Ara: 6.199 gerçek izlenme (önceki hafta 18.379, −%66), 2 abone (önceki 6) → **0,32 / 1.000** (önceki 0,33). Beğeni 33 (önceki 117) → 5,3 / 1.000 (önceki 6,4).
- Düşüşün bir kısmı daha az videodan (günde 2 → 1), bir kısmı video başına izlenmenin azalmasından: 7–9 Ara videoları 900–3.000, 14–17 Ara videoları 490–740 (yenilerin izlenmesi sürüyor, birebir kıyas değil).
- En çok abone: evcil kedi (2). Birer abone: doğum günü davetiyesi, reçete, elbise. Saç jölesi yine en çok izlenen, 0 abone.

### Haftalık kontrol (13 Ara 2026, veri 10 Ara'ya kadar)
- 4–10 Ara: 18.389 gerçek izlenme (+%12), 6 abone → **0,33 / 1.000** (önceki hafta 0,61; 22–28 Kas 1,2). Beğeni 1.000'de 9,0 → 6,4.
- Son 14 gün, video bazında: <35 sn (19 video) 0,34 abone ve 7,6 beğeni / 1.000; ≥40 sn (6 video) 0,81 abone ve 15,9 beğeni / 1.000. Örnek çok küçük (toplam 11 abone), ama yön kural 1'i destekliyor. Kural değişmedi.
- Dikkat: izlenme şampiyonu ≠ abone getiren. Saç jölesi (%75 izlenme, en çok izlenen) 0 abone, 4,4 beğeni/1.000. Konu seçerken insan/hayvan bağı olanlar (evcil kedi: 2 abone, 10 beğeni/1.000) daha iyi.
- 11 Ara kuralları (40–50 sn, orta CTA) ile çıkan videoların verisi henüz yok; 20 Ara kontrolünde karşılaştır.

## Not
- Kanalda eski, konu dışı 2 oyuncak videosu var (9XKo_W3VLuw robot araba, Ig3HSw2vgZw blok çiçek). Hâlâ izleniyor; tarih izleyicisi dışında kitle getiriyor. Karar kullanıcıda.

## Animasyon kalitesi (15 Ara 2026, kullanıcı onayladı — bütün kanallar)
- Tarihî kişiler `donemKadrosu` ile dönem kıyafetiyle çizilir (Taş Devri, Sümer, Mısır, Roma, Bizans, Selçuklu, Moğol, Viking, Haçlı, Yeniçeri, Osmanlı...); herkesin yüzü/boyu/kilosu farklı.
- Ten rengi açık–buğday; koyu kahve yok.
- Haritalar gerçek dünya verisiyle (`Harita.tsx`): devlet alanları, adım adım çizilen sefer okları, savaş yeri yıldızı.
- Hareket eden araçlar 3D dron çekimi (`Dron.tsx`), arka plan zengin (bina, ağaç, bulut, dağ).
- Kullanıcı eksik gördüklerini söyleyecek, o zaman eklenecek.

## Facebook görsel tarzı (18 Ara 2026, kullanıcı kararı)
- Facebook profilinde boyalı/gerçekçi çizim tarzındaki Reels'ler çok daha fazla izlendi (İlk Köy 60K, İlk Tapınak 58K, Güvercin 54K, İlk Sürü 30K); YouTube'da bu fark yok.
- **29 Ara: "ÖNCE BU 7 MADDE" Facebook için de aynen geçerli (Türkçe ve İngilizce).**
- Facebook videoları (Türkçe + İngilizce, günde 2, savaş tarihi + "Who Did It First?") bu boyalı, gerçekçi tarzda yapılacak: tablo gibi sahneler + yavaş kamera hareketi, üstüne Halit'in sakin sesi, sarı halkadaki Halit (`HalitHalka`), altyazı, gerçek harita/oklar kodla.
- YouTube/Instagram/TikTok İlkler kod animasyonuyla devam eder.
- Kapak: sabit kalıp yok (27 Ara, KAPAK VE BAŞLIK TEKRARI YASAK).

## Gerçekçi arka plan (18 Ara 2026, kullanıcı kararı — bütün oturumlar)
- Kodla çizilen bütün videolarda arka planlar yapılabilecek en gerçekçi şekilde: dokulu gök ve bulut, puslu uzak plan, dokulu duvar/zemin/ahşap/taş, sahne ışığı ve gölge, pencere ışığı, toz/duman, renk derecelendirme (animasyon-uret skill → Atmosfer.tsx). Leo'nun sade tarzı hariç.
- (18 Ara 2026, flaş/titreme testi) Videolar HER ZAMAN `--concurrency=1` ile render edilir; dokulu arka planlar önce PNG'ye çevrilip videoda resim olarak kullanılır. `--concurrency=2` ekranı 5 şeride bölüp yanıp söndürüyordu (kullanıcının "flaş" dediği hata).

## Filigran (18 Ara 2026, kullanıcı kararı — bütün kanallar, Leo hariç)
- Hayalet filigran sırayla 2'şer sn döner (yeri her seferinde rastgele değişir, yazı-köşe eşleşmesi sabit değil): "Halit ATALAY" → "ABONE OL" → "TAKİP ET" (İngilizce: SUBSCRIBE / FOLLOW), her seferinde başka boş köşede, yumuşak geçişli. Kanal adı yerine Halit ATALAY. Videonun ortasındaki tek animasyonlu hatırlatma ayrıca kalır.

## YouTube video açıklaması kalıbı (20 Ara 2026, kullanıcı onayladı — SADECE Halit ATALAY YouTube kanalındaki İlkler videoları)
- KAPSAM: sadece İlkler'in YouTube videoları. Leo çocuk kanalı ve İngilizce kitap canlandırma (Dracula vb.) AYNEN devam eder, bu kalıp onlara uygulanmaz. Instagram/TikTok açıklamaları da değişmez.
- Kanal adı değişmiyor (Halit ATALAY). Kanal kimliği tartışması sürüyor; şimdilik video açıklamaları bu kalıba geçti.
- Her açıklama: 1. satır videoya özel tek merak sorusu → videonun kısa hikâyesi/bilgisi (+ varsa kaynak) → sabit imza satırı:
  "Bu kanalda Lego, el yapımı ürünler ve tarihin ilkleri var — Halit ATALAY"
- Etiket satırında her videoda #HalitATALAY ilk sırada (+ konu etiketleri, toplam ~7).
- Videonun içine zorla Lego/tarih köprüsü konmaz; ortak bağ sadece başlık/açıklamadaki "yapmak" dili (Shorts: "nasıl yapılmış", Lego: "yaptım / yapıyorum"). Seri/bölüm zorunlu değil.
- Kullanıcı: "ne gerekiyorsa ekle/çıkar, YouTube analizlerine göre hareket et" — kalıp vidIQ verisine göre güncellenir (ilk ölçüm: 2 hafta sonra, 3 Oca 2027 civarı).
- İlk uygulanan video: 1.800 Yıllık Çocuk Mektubu (20 Ara 17:45).

## Açılış ve soru kuralı (kullanıcı, 24 Ara 2026 — kesin)
- Video SORUYLA BAŞLAMAZ, "Vay be" denmez. İlk cümle doğrudan olayın kendisi. İzleyiciye sorulan görüş sorusu sadece en son cümlede (26 Ara: 7.–10. sn'deki merak sorusu ayrıdır, en üstteki MERAK SORUSU bölümü).
- Açılışlar videodan videoya farklı olur; "Hmm… Sence", "Bence… Hahaha", "Çünkü bu adam…" kalıpları tekrarlanmaz. Shorts 30 sn civarı.
- Açıklamada da soru sona gelir.
- Uzun video yapılırken günlük iki Shorts (13:15 ve 17:45) boş bırakılmaz.

## Uzun video (Pazar 17:45, yalnız YouTube)
- "Tek Hayatta 12 İlk" (27 Ara) baştan sona Blender ile kodla çizildi; vidIQ/ElevenLabs görsel-video üreticileri kullanılmaz (kullanıcı kararı, 24 Ara).
- Soruyla ve "Vay be" ile başlanmaz; soru en sonda.
- Kontrolde bakılacaklar: hareket eden araç/kişinin gölgesi onunla gidiyor mu, pantolon altından ten görünüyor mu, sahnede kişi eksik mi, direk kenarında tarak izi var mı.

## SÖZSÜZ GLOBAL VİDEO — HER GÜN 21:00 (27 Ara 2026, kullanıcı onayladı: "bu güzel, böyle atayım")

**El, kol ve parmak kuralı (Halit, 28 Ara 2026: "parmaklar sabit kalmış, el kol karışıyor, bulanıklaşıyor, iç içe geçiyor"):** 3D karakterli bütün videolarda geçerli.
- Kareler `canli.py` ile çizilir (`canli.ciz`): saniyede 24 kare, parmaklar sırayla oynar, bilek hareketi gecikmeli izler, el bilekten %22 büyüktür.
- `tip3.kol2` eli başın, gövdenin ve öteki elin dışına iter, bileği 58 dereceden fazla kırmaz; `el_ayir` her eli ayrı çizgiyle çizer. Bunlar kapatılmaz.
- İki elle tutulan alet: `kayik.cift(...)`. Tek elle çekilen kol, düğme gibi eşya: elin ekran yeri `k2/el_<poz>.json` dosyasından alınır, eşyanın ucu o noktaya bağlanır.
- Fırlatılan nesne bırakma anına kadar elde (`esya`) durur, sonra elin bulunduğu noktadan uçar.
- Yüzü kapatan el pozu yok (alına siper, ağıza el). Yakın plan büyük çizilir (1,6 kat), küçük kare büyütülmez.
- Teslimden önce hareketli yerler ardışık karelerle (2-3 karede bir) büyütülerek kontrol edilir.
- En fazla 2 çizim aynı anda (`sira.py`), yoksa bellek dolar.

**Tip ve kurgu tekrarı yasak (Halit, 27 Ara 2026: "tip aynı olmasın bunu konuştuk"):**
- Her videoda her karakter ayrı bir tip olur: yüz şekli, kilo, boy, yaş, saç, sakal, burun ve kıyafet rengi farklı. Önceki videonun başrolüne benzeyen başrol yok (karakterler.py: `yuz=D(uzun=…,burun=…,cene=…,kulak=…)`, `kilo`, `yas`).
- Kurgu sırası da değişir. "Sorun, fikir, yapım, kullanım, bugün" sırası Kemik Paten ve Kayık'ta kullanıldı. Trafik lambası: patlamayla açılış, geri sarma, başa dönen son.
- Paraşüt (30 Ara): tek kesintisiz düşüş, 18 sn. Bambu/fişek (31 Ara): bir kıvılcım çağları geziyor, gürültüden korkan canavar sonda kutluyor. 1 Ocak ve sonrası bu kurguları da tekrarlamaz.
- 27-31 Aralık sözsüz videoların beşi de hazır ve Halit'e gönderildi.
- İs lekesi yüzü kaplamaz, birkaç gri leke olur.
- **27–31 Ara:** günde 1 sözsüz video, "anime karakter" düzen sohbetinde üretilir; **kullanıcı kendisi 21:00'de yükler**, Claude yayınlamaz. 27 Ara: Kemik Paten (`sozsuz/kemik-paten`). Plan: 28 kütükten kayık, 29 ilk trafik lambası, 30 sıradaki konu, 31 bambu patlaması → yılbaşı havai fişeği. Durum: konular.md.
- **1 Oca'dan itibaren İlkler YouTube sohbetinde "devam" = GÜNDE 3 VİDEO:** 2 sözlü İlkler Shorts (13:15 ve 17:45, Claude zamanlar/paylaşır) + 1 sözsüz video (Claude üretip gönderir, **kullanıcı 21:00'de kendisi paylaşır**). Bu, önceki "haftada 3 sözsüz" önerisinin yerine geçer.
- **Sözsüzde açıklama GLOBAL ve ayrıntılı:** başlık ve açıklama İngilizce, altında kısa Türkçe özet, kaynak ve ses teşekkürü. Kapak yazısı en fazla 2–3 İngilizce kelime.
- **Daha ayrıntılı anlat ("birazdaha anlaşılır olması için detaya in"):** her adım ayrı yakın çekimle görünür: sorun, fikrin geldiği an, malzeme, yapım adımları, deneme, sonuç, bugünkü hâli.
- **Kapak dersi (kullanıcı ilk kapağı beğenmedi: "olmamış"):** yalnız bacak/nesne ya da videodan düz kare kapak olmaz. Büyük ve güçlü ifadeli yüz + konuyu anlatan nesne önde büyük + 2–3 kelime. Renk, yazı tipi ve düzen her seferinde değişir; örnek `sozsuz/kemik-paten/Kemik_Paten_kapak.jpg` kopyalanmaz.
- Sözsüzde altyazı ve "abone ol" yazısı yok; yalnız silik "Halit ATALAY" filigranı.

## GLOBALE AÇILMA ANALİZİ (27 Ara 2026) — ÖNERİ, KULLANICI HENÜZ ONAYLAMADI, uygulama
- **Ülke verisi (1 Eyl–26 Ara, vidIQ):** 207.822 izlenmenin %90'ı Türkiye, %6 Azerbaycan, %2 Almanya, %0,55 ABD. Uzun videolarda yurt dışı %1'in altında.
- **Sözsüz video sınırı aşıyor:** toybox Short'u 3VRp4GgRP8A'da (sözsüz) ülkesi listelenen 10.262 izlenmenin %51'i yurt dışı (ABD 863, Endonezya 726, Brezilya 646); tutma ABD %62, Türkiye %60. İlkler'de tek istisna Dünya Haritası (swq4eMxnKWQ): 925 izlenmenin 500'ü ABD, ama tutma %38.
- **Dublaj:** YouTube otomatik dublaj Türkçe→yalnız İngilizce destekliyor (support 15569972); telefondan açılır. Kendi İngilizce sesini eklemek gelişmiş özellik + bilgisayar ister. Ekrandaki Türkçe yazı dublajla değişmez.
- **Örnekler:** Ruhi Çenet (tek ana kanal + 18 dil sesi; ana kanal 20,4 M); TimeSaverShorts (TR, İngilizce, 245 bin abone, 18–24 sn, "Why do coins have ridged edges" 4,9 M); **uyarı:** Zero Chill History (TR, İngilizce animasyon tarih, bizim biçimin aynısı) Aralık'taki 14 tarih videosu 127–1.476 izlenme. İngilizce tek başına 1.000 duvarını aşmıyor.
- Küçük kanallarda tutan kalıp: "nasıl yaptılar, dene-bozul" (Romalıların şarap presi 872 bin, 14,5 bin abone; tereyağının bulunuşu 76 bin, 1,6 bin abone).
- **Öneri:** kanal Türkçe kalır; haftada 14 Shorts'un 3'ü 4 hafta boyunca sözsüz "nasıl yapılmış" (20–25 sn, yazısız, gerçek ses efektleri) + otomatik İngilizce dublaj açık. Başarı: yurt dışı payı %40+, tutma %60+, izlenme 2.000+. Tutmazsa bırakılır, tutarsa ayrı İngilizce kanal konuşulur.
