> **ESKİ TARZ (30 Ara 2026).** Yeni videolar `../animasyon-2b/imza` ile çizilir. Bu klasörden yalnız `halit3d.py` (köşedeki Halit) kullanılır.

# ÖNCE OKU: oyunculuk ve el standardı (28 Ara 2026, kullanıcı onayladı)
`../strateji.md` → "OYUNCULUK VE EL STANDARDI". Onaylı örnek: `ornek/pantomim/ONAYLI-ORNEK.mp4`.
- **Konuşan, duran, tepki veren kişi:** `cekim.py` (24 kare, doğal parmak ve bilek, el durunca parmak da durur). Varsayılan `"plan":"boydan"` (ayak yere basar, altına gölge). `"yarim"` yalnız gövde ekranın alt kenarında ya da bir eşyanın arkasında bitiyorsa. İstersen `"jest":[[0,"sarkik","sarkik"],[0.6,"anlat","sarkik"],[1.8,"say","bel"]]` (saniye, sağ el, sol el); vermezsen kelimelere göre kendisi seçer, ama anlama uyan jesti elle seçmek daha iyi.
- **Jest adları:** sarkik, bel, belyum, anlat, ikna, dur, isaret, say, gogus, omuzsilk, selam, saskin, kanat, zarif, one, kask (`kolakis.py`).
- **Olay oynayan kişi (düşer, koşar, alet tutar):** `ornek/pantomim/poz.py` gibi kendi klibi yazılır, `canli.ciz` ile çizilir; film `film.py`, ses `ses.py` örneği.
- **Kare ölçüsü değişti:** yakin 1400x1080, yarim 1500x1240, boydan 1100x1440. `KareKarakter` içinde `en` buna göre verilir, `fps` bilgi.json'dan (24) alınır.
- **Halit anlatıcı:** `halit3d.py plan.json cikti` (aynı kelime ve jest düzeni, ayrıca `"ifade":[[0,"duz"],[4.4,"saskin"]]`). **Her videoda zorunlu, onaylı.** Remotion'da `HalitHalka.tsx`, Python'da `ornek/anlatici.py`.
- Hız: `python3 cekim.py plan.json cikti & TERS=1 python3 cekim.py plan.json cikti & wait`

# Animasyon tarzı 3D karakterler (kod, kredi harcamaz) — DENEME, kullanıcı onayı bekliyor (27 Ara 2026)
Karakter bir kere kurulur; hareketleri arka plansız çizilip `arsiv/<kişi>/<hareket>/NNN.webp` (600x914, alfa, 24 fps) olarak saklanır. Videoda yeniden ÇİZİLMEZ, sahneye konur. Görünüm: `ornek/uc-kisi.jpg`.
**Kullanıcı onaylamadan günlük videolarda kullanma, mevcut animasyon stilini değiştirme.**

**27 Ara: kafa yapısı düzeltildi (kullanıcı "tuhaf" dedi). `arsiv/usta` ESKİ kafayla çizilmiş, kullanma; onaydan sonra yeniden çizilecek.**

## Arşivdekiler
`usta`: yuru (24 kare, döngü, sağa), selam (40), konus (44), sasir (34), gul (36). Hareketler dinlenme pozunda başlayıp bittiği için art arda bağlanır. `dusun` kodda hazır, arşivde yok.

## Kullanım
- `birlestir.py`: arşiv + arka plan → video. Gölge, renk uyumu, yakın plan içinde. Yürüme hızı 18,8 px/kare (ölçek 1,02); değiştirirsen ayak kayar.
- `toon.py`: `Kisi(...)` karakteri kurar. Yüz `T` (MakeHuman hedefleri), `ten, goz, sac, tunik, pant, bot, kus` renkleri, `sakal`. Yeni kişi örnekleri `kisiler.py`. Önce standart kişi kurulmalı (kıyafet kenarları ondan alınır).
- `hareket.py`: yeni hareket ekle; `kol()` eli istenen noktaya götürür. `arsiv.py`: çizip arşivler (~11 sn/kare, yarıda kalırsa sürer).
- `sahneler.py carsi|col`: arka planlar (dosyalardaki /home/claude/... yollarını kendi klasörüne göre düzelt).
- Gerekenler: `pip install bpy`, `git clone https://github.com/makehumancommunity/makehuman` (insan.py içindeki D yolu). Modeller CC0.

## Eksikler
Kadın ve çocuk kişi yok, uzun saç yok, ağız sese göre oynamıyor (genel konuşma hareketi), kıyafet tek kalıp (tunik).

## Çizgi film görünümü (27 Ara 2026, DENEME — onay bekliyor)
Aynı 3D karakter, elle çizilmiş gibi: düz boya + iki ton gölge + mürekkep çizgi, 12 fps. `cizgi.py` (`kur`, `goz_isik`, `ham`, `boya`), `cz_arsiv.py` hareketleri çizer (~8 sn/kare, 3D'nin yarısı kadar kare), `sahneler_cz.py` arka planlar, `cz_birlestir.py` video. Görünüm: `ornek/cizgi-uc-kisi.jpg`. `pip install OpenEXR` gerekir.

## Anime görünümü (27 Ara 2026, DENEME — onay bekliyor; kullanıcı çizgi tarzı beğendi, "biraz daha anime" istedi)
`anime.py`: `Anime(T=ANIME|ANIME_K, ...)`; gövde/iskelet aynı, kafa özel, göz-kaş-burun-ağız yüzeye oturan 2B çizim (`ciz_yuz`; ağız `ac,o,gul,genis` ile sürülür, sese bağlamaya uygun). Kişiler `an_dene.py` KIS: usta (erkek), kiz (kadın). Arşiv `arsiv_an/` (12 fps, 620x900): usta yuru/selam/konus, kiz yuru/sasir/gul/selam. Yürüme 24 px/kare. `an_gok.py` anime gökyüzü, `an_birlestir.py` video. Görünüm: `ornek/anime.jpg`.

**Yüz uzatıldı (27 Ara, kullanıcı: "yüzleri olmamış, biraz daha uzat"):** `Anime.uz()`; ayar `uzun=(alt yüz, üst yüz, en)` = (1.36, 1.05, .90). Bıyık/ağız üzgün durmasın diye yukarı kıvrık. Arşiv yeni yüzle yenilendi.

## KARAKTER ARŞİVİ — 125 karakter (27 Ara 2026; kullanıcı örnek sayfalar attı, "hepsini yapacan ve kaydedecen")
- **Bak:** `sayfalar/*.jpg` (7 sayfa, numaralı). **Hazır resimler:** `arsiv_tip/<grup>/<ad>.webp` (yakın plan) ve `<ad>-boy.webp` (boydan), zemin şeffaf.
- **Tarifler:** `karakterler.py` → `K[grup]` = (ad, tarif). Gruplar: modern 14, antik 15, tunc 15, ilk insanlar 15, anime 1/2/3 (20+21+23), `yaratik.py` 2 yaratık. Yeni karakter = yeni satır.
- **Kod:** `tip.py` kıyafet boyama, `tip2.py` kafa/saç/sakal/aksesuar/yüz, `tip3.py` eşya/poz/çizim, `toplu.py <grup> [ad] [--boy]`, `kartlar.py` sayfalar.
- **Oynatma:** `tip_hareket.py` → `oynat(tarif,'selam|konus|sasir|gul|yuru',kare)`; bir karakterin 2 sn'lik hareketi ~1,5 dk. `dusun` bu sistemde denenmedi. Aynı anda iki iş çalışırken geçici EXR adı işleme göre ayrı.
- Kurulum: `../gercekci-3d` içindeki `insan.py` (/home/claude/canli) + MakeHuman verisi.
- Bilinen kahramanların aynısı yapılmadı, tipler özgün. **27 Ara: kullanıcı onayladı, bütün videolarda kullanılır.** Kurulum `kur.sh`, çekim ve sese uyan ağız `cekim.py`, Remotion `KareKarakter.tsx`.

## Gerçekçi mekân ve nesne (29 Ara 2026)
`python3 ornek_magara.py cikti.png 1.1 44 genis` (ölçek, ışın, çekim adı) → `cikti.png` + `cikti.npy` (uzaklık). Yeni sahne için bu dosyayı örnek al, `mekan.py` araçlarını kullan: `gok`, `malzeme`, `izgara`, `taslar`, `saplar`, `boru`, `isik`, `kamera`.
Videoda: `from hareketli import Plaka; P=Plaka('cikti.png',mm); o=P.toz(P.kare(dx,dy,dz),t)` (kameradaki mm ile aynı). Kaymayı küçük tut: yana ±0.04, ileri 0.35 m'ye kadar.
Ateş/duman: `pip install numba --break-system-packages`, `python3 akiskan.py /tmp/aks 215`, sahneye oturtma `ornek_film.py` (ates). Yalnız uzaklık haritası: `YALNIZ_DERINLIK=1` ile aynı komut. Öndeki taş/odun maskesi: `ornek_ates.py ates_on.png 1.0 4 maske`.

## Sahnenin içinde kalabalık (29 Ara 2026) — `kalabalik.py`
- `K=Kadro(); K.ekle({'ad':dict(no=1,giysi='misir|roma|koylu',poz_='cek',f=.2,esya=['migfer','mizrak'])}); K.koy('ad',(x,y,z),yon)`. `no` başka tip demek, `f` hareketin anı (0–1). Kalıplar `/home/claude/kalip/` içinde saklanır, aynı kişi yüz kere konabilir.
- Pozlar: cek (ip çeker), it, yuru, devriye, mizrak, bak (siperden bakar), isaret, buyur, dok (su döker), sepet, karistir. Yeni iş gerekiyorsa `poz()` içine ekle (el hedefi + dirsek yönü), önce yakından bak.
- **Hareketli çekim iki katman:** `ornek_kalabalik.py tas kal/tas.png 1.0 24 arka` (insansız, bir kere) + `ornek_kalabalik.py tas kal/tas 0.6 10 on 0,45,1` (yalnız insanlar ve gölgeleri, 15 kare/sn). Birleştirme: `kalabalik_birlestir.py`.
- Bellek: aynı anda tek çizim. Yakın planda konuşan kişi yine `cekim.py`, ama iş yapan herkes buradan.
- Beklenen görünüm: `ornek/kalabalik.jpg`. Süre: insan katmanı kare başına ~17–50 sn, arka plan ~4 dk. 45 sn'lik video birkaç saat sürer: çekimleri 3–4 sn tut, duran/nöbet tutan kişilerde 1,5 sn'lik döngüyü tekrar kullan, işi arka planda parça parça yürüt.
