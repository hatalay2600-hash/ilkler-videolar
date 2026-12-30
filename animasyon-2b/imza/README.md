# İmza tarz: çizgi roman motoru (bütün kanallar, dikey + yatay, Türkçe + İngilizce)
**Kur (bir kez, tek komut):** depo klasöründen `bash animasyon-2b/imza/kur.sh` → her şey `/home/claude/imza` içine gelir (motor, yazı tipi, gerçek ses kayıtları, köşedeki Halit). Sözsüz video ise `kur.sh halitsiz`. Sonunda deneme karesi çizer.
1. Ses: halit sesi (eleven_v4, tek çekim, etiketsiz) → `<konu>/ses.mp3`, `ses.wav`, `kelime.json` ([[kelime,baş,son],...]; ses sonucunun `media[0].words` alanında hazır, yazıya döktürme), `h.json` (biçim: ornek/ içindekiler).
2. **Hemen** köşedeki Halit: `sh halit.sh <konu>` arka planda (40 sn = 35-45 dk, en uzun iş). Sözsüzde yok: `ayar(...,halit=False)`.
3. `film_<konu>.py`: en küçüğü film_ornek.py, tam örnek film_roma.py ve film_yavru.py. `ayar(konu, sarı kelimeler, dil='tr'|'en')`, sahneler `(k,t,L)`, `SB` listesi. `dene 1,3,5 3` → /tmp/a.jpg.
4. **Yatay (16:9):** aynı komutların başına `YON=yatay`. Dünya 2667 geniş, ayak ve zemin y değerleri dikeyle aynı (1430 / 1240). x'leri `W/2`'ye göre yaz; mekan2.py'deki ve roma/yavru'daki hazır fonlar dikey içindir, yatayda fonu 0..W dolduracak şekilde çiz (film_ornek.py `f_sokak2`).
5. ses_<konu>.py (ortak_ses.py): gerçek kayıt efektleri, anlatımın 12 dB altında. 6. kapaklar.py örnek: her kapak ayrı renk, yazı, düzen.
7. `sh bitir.sh <konu> <Dosya_Adi>` (yatayda `YON=yatay sh bitir.sh ...`) → `teslim/`. Bitince kare kare bak.
**İnsan:** `insan(k,ad,x,yer_y,ölçek,poz)`; tipler `insan.py` KADRO. Olmayan kişi/dönem/kıyafet KADRO'ya eklenir ve depoya geri konur. sol/sag = el hedefi (omuz ortasına göre). dirsek: kalkan sağ el omuz DIŞINDA (x>240) +1, omuz içinde -1; yanlışsa dirsek havaya fırlar. EL_ (önde kavuşmuş el) ayakta durana. `yavru()` köpek.
**Devam eden dizilerde** (Dracula, Gazali, 7 Günde Bir Hayat) kişi KADRO'ya bir kez eklenir: saç, sakal, kıyafet, yaş eski hâliyle aynı kalır, yalnız çizim değişir; sonraki bölümler hep o kaydı kullanır.
