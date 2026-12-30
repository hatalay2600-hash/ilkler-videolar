# İngilizce yatay projeler (27 Ara 2026) — TASLAK, kullanıcı onayı bekliyor, üretim yok
1. **You Wake Up in a House With No Door** (~7 dk): `senaryo.md`. Doküman: https://claude.ai/artifact/VsrhDsjAM999Xrjm4BXJuz
2. **Don't Let the Fire Go Out** (~63 dk, 12 bölüm, 170 hikâye: baştan bugüne bütün İlkler). Tam liste, açılış/final metni ve geçişler dokümanda: https://claude.ai/artifact/VtdJJ6o58UD3osj7Wueq28 ; süre hesabı `proje_sure.py`.
   - Bağ: elden ele geçen ateş. Merak sorusu ~9. sn "Who do you give it to?", cevap finalde.
   - Yapım: bölüm bölüm (3-9 dk), her bölüm ayrı video olabilir; sonunda birleşir. ~49.000 karakter ses.
   - Kanal kararı kullanıcıda (Türkçe kanala koymama önerildi).

**27 Ara, kullanıcı: "11 dakikalık bölümler yap".** 63 dk'lık film 6 bölüm oldu (11:14, 11:42, 10:22, 10:50, 12:03, 11:21; toplam ~67,5 dk). Dağılım `alti_bolum.py`, 1. bölümün tam metni `bolum1.md`. Ses/görüntü başlamadı.

**27 Ara 23:20:** 1. bölümün sesi alındı (`bolum1-uretim/p1..p3.mp3`, kelime zamanları `.json`; toplam 8:52, plan 11 dk idi, metin ~2 dk uzatılacak). Açılış parçası (0–32,6 sn, 15 çekim) çizildi ve kullanıcıya gönderildi, TARZ ONAYI BEKLENİYOR. Onaysız kalanı çizme. Kod: `arazi.c` (gcc -O3 -march=native -ffast-math ... -lm -lpthread), `cekim2.py plan.py`, `kur.py`, `mix.py`. Çalışma yeri /home/claude/ates. Render ~2-4 sn/kare.

**28 Ara 01:15:** Kullanıcı tarzı onayladı ("iyi böyle"). 0–112,9 sn bitti ve gönderildi (`bolum1-uretim/parca_0-113sn.mp4`; ses p1.mp3'ün 112,85. saniyesine kadar). SIRADAKİ: p1'in kalanı (112,9–150,9: mızrak, taş uç, huş katranı), sonra p2 ve p3. Sahneler `sahneler2.py`, pozlar `plan2.py`; gündüz ovası `gunduz=1`, gerçek harita `harita()` (npm world-atlas, /tmp/wa). Karakter çekimini `dizi.sh` ile klip klip çalıştır (cekim2 bellek sızdırıyor). İçeride 2 dk'lık ek metin de yazılacak (hedef ~11 dk). Avustralya geçişi ve Pesse kayığı kaynağından bakılmadı.

## 30 Ara 2026: 1. bolum cizgi romana geciyor
- Eski cizim (0-113 sn) kullanilmayacak; bolum bastan cizgi roman tarziyla cizilir. Ilk sahne: `animasyon-2b/imza/film_ates1.py` (YON=yatay, konu klasoru `ates1`, dosyalar `bolum1-uretim/cizgi-roman/`). Kare Halit'e gonderildi, ONAY BEKLIYOR; onaydan once devami cizilmez.
- KADRO'ya eklendi: tasiyan, yagmur, atesdede, cirak, siyahsac (`ilkel=1`: tek omuz post, ciplak ayak).
- motor.py: `dil='en'` iken altyazida noktali I cikmiyor.
- Onaydan sonra: ~2 dk ek metin, sesin etiketsiz sakin yeniden okunmasi, sahne listesi, yeni kapak. Pesse kanosu ve Avustralya gecisi kaynaktan dogrulanacak.
