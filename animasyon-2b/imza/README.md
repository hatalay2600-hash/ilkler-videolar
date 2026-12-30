# İmza tarz: çizgi roman motoru
Kur: /home/claude/imza klasörüne kopyala (yollar oraya göre; başka yere koyarsan `/home/claude/imza/` yazan yerleri değiştir), `pip install skia-python --break-system-packages`.
1. Ses: halit sesi (tek çekim) -> `<konu>/kelime.json` ([kelime,baş,son]), `<konu>/ses.wav`, `<konu>/h.json`. Kelime zamanı ses sonucunun `media[0].words` alanında hazır gelir, ayrıca yazıya döktürme.
2. **Hemen** köşedeki Halit'i başlat: `python3 ../ilkler-videolar/animasyon-3d/halit3d.py <konu>/h.json <konu>/hal` (40 sn = 35-45 dk, en uzun iş). Portreler animasyon-uret becerisinden gelir.
3. film_<konu>.py: film_roma.py / film_yavru.py örnek. `ayar(konu, sarı kelimeler)`, sahneler (k,t,L), SB listesi. `dene 1,3,5 8` -> /tmp/a.jpg; `film a b cikti.mp4` (iki parça aynı anda, ~3 dk).
4. ses_<konu>.py (ortak_ses.py): gerçek kayıt efektleri, anlatımın 12 dB altında. 5. kapaklar.py örnek: her kapak ayrı renk/yazı/düzen.
insan(k,ad,x,yer_y,ölçek,poz): sol/sag = el hedefi (omuz ortasına göre), dirsek: kalkan sağ el dışarıda +1, omuz içinde -1; EL_ (önde kavuşmuş el) ayakta durana, elleri belde durma. yavru(): köpek (otur/yat/ayak).
