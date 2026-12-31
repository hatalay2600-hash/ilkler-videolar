## DURUM (31 Ara 2026)
- 1. bölümün ilk 1:20'si ayrı video olarak YAYINDA (30 Ara, "Don't Let the Fire Go Out").
- Halit: "parça parça yapma", "o kısımdan başlama", "konuya direkt dal". Kalan kısım TEK PARÇA bitti: 9:03, yeni açılış (adam uyuyakalır, ateş söner) ve açılıştaki sorunun cevabı olan yeni bitiş. Başlık ve metin: bolum1-uretim/yayin.md. Halit'e dosya olarak verildi, yayınlanmadı.
- Sonraki bölümler de böyle: tek seferde, tek dosya. Sahne araçları cizgi-roman/bol_ortak.py, ses ses_yardim.py, birleştirme birlestir_bolum.py (ates2:139- = kareden başla, yama_<kare>.mp4 = yenilenen yer). Köşedeki Halit: HIZLI=1 sh halit.sh.
- 2. bölüm "terleyen yeşil taş"tan (bakır) devam eder.

# İngilizce yatay projeler (27 Ara 2026) — TASLAK, kullanıcı onayı bekliyor, üretim yok
1. **You Wake Up in a House With No Door** (~7 dk): `senaryo.md`. Doküman: https://claude.ai/artifact/VsrhDsjAM999Xrjm4BXJuz
2. **Don't Let the Fire Go Out** (~63 dk, 12 bölüm, 170 hikâye: baştan bugüne bütün İlkler). Tam liste, açılış/final metni ve geçişler dokümanda: https://claude.ai/artifact/VtdJJ6o58UD3osj7Wueq28 ; süre hesabı `proje_sure.py`.
   - Bağ: elden ele geçen ateş. Merak sorusu ~9. sn "Who do you give it to?", cevap finalde.
   - Yapım: bölüm bölüm (3-9 dk), her bölüm ayrı video olabilir; sonunda birleşir. ~49.000 karakter ses.
   - Kanal kararı kullanıcıda (Türkçe kanala koymama önerildi).

**27 Ara, kullanıcı: "11 dakikalık bölümler yap".** 63 dk'lık film 6 bölüm oldu (11:14, 11:42, 10:22, 10:50, 12:03, 11:21; toplam ~67,5 dk). Dağılım `alti_bolum.py`, 1. bölümün tam metni `bolum1.md`. Ses/görüntü başlamadı.

**27 Ara 23:20:** 1. bölümün sesi alındı (`bolum1-uretim/p1..p3.mp3`, kelime zamanları `.json`; toplam 8:52, plan 11 dk idi, metin ~2 dk uzatılacak). Açılış parçası (0–32,6 sn, 15 çekim) çizildi ve kullanıcıya gönderildi, TARZ ONAYI BEKLENİYOR. Onaysız kalanı çizme. Kod: `arazi.c` (gcc -O3 -march=native -ffast-math ... -lm -lpthread), `cekim2.py plan.py`, `kur.py`, `mix.py`. Çalışma yeri /home/claude/ates. Render ~2-4 sn/kare.

**28 Ara 01:15:** Kullanıcı tarzı onayladı ("iyi böyle"). 0–112,9 sn bitti ve gönderildi (`bolum1-uretim/parca_0-113sn.mp4`; ses p1.mp3'ün 112,85. saniyesine kadar). SIRADAKİ: p1'in kalanı (112,9–150,9: mızrak, taş uç, huş katranı), sonra p2 ve p3. Sahneler `sahneler2.py`, pozlar `plan2.py`; gündüz ovası `gunduz=1`, gerçek harita `harita()` (npm world-atlas, /tmp/wa). Karakter çekimini `dizi.sh` ile klip klip çalıştır (cekim2 bellek sızdırıyor). İçeride 2 dk'lık ek metin de yazılacak (hedef ~11 dk). Avustralya geçişi ve Pesse kayığı kaynağından bakılmadı.

## 30 Ara 2026: 1. bolum cizgi roman (Halit kareyi gordu, "devam" dedi)
- Metin tamamlandi (bolum1.md, 1846 kelime). Pesse kanosu ve Avustralya gecisi kaynaktan dogrulandi.
- Ses: ilk uc bolum tek cekim, etiketsiz: `bolum1-uretim/cizgi-roman/ses_p1.mp3` (130,6 sn), kelimeler `kelime_tam.json`. Sonraki bolumler henuz okutulmadi.
- 1. PARCA BITTI, Halit'e gonderildi 30 Ara (0-82 sn, "Nobody asked for an update"a kadar): `film_ates1.py` 37 sahne, `ses_ates1.py`, kapak "WHO TAKES IT?". Siradaki parca: "One night somebody does fall asleep" (82. sn).
- Hizli yontem: `taban.py` ile Halit'siz film cizilir, kontrol edilir, bozuk sahne yeniden cizilir, Halit en sonda `birlestir_ates1.py` ile ustune konur.
- Yeni parcalar film_ates1.py'de: otur(), yat(), ocak(), alev(), mesale(), balta(), tas(), bel() (yakin plan el), ilkin(), f_mag, f_bozkir, f_dere, f_safak, f_oda; topo.py gercek harita.
- Bolum tek video olarak yayinlanir; parcalar yayinlanmaz.
- 31 Ara: 1. parca yeni kol motoruyla yeniden cizildi, 2. PARCA BITTI (82-130 sn, `film_ates2.py`, klasor `ates2`, ses 81,6. saniyeden baslar). Ikisi tek video (2:11) olarak Halit'e gonderildi. Birlestirme: `birlestir_bolum.py Cikis.mp4 ates1:1958 ates2`.
- SIRADAKI: 3. parca, bolum1.md 4. baslik (hus agaci zifti) ve sonrasi; ses henuz okutulmadi. Yeni parcada A.HT=9 (abone hatirlatmasi yalniz 1. parcada).
