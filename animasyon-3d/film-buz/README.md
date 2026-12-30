# film-buz: "içinde iş yapılan sahne" film düzeneği (30 Ara 2026)
Bir sesli film (TR+EN aynı çizim) ve bir sözsüz film bununla yapıldı. Yeni konuda klasörü /home/claude/<konu> diye kopyala, sahne.py ile yeni.py'yi değiştir.
1. ses/: halit sesi (tek çekim) -> kelime zamanları tr.json/en.json; plan.py cümleleri çekimlere böler; h_*.json el/yüz hareketi (halit3d 12 kare/sn).
2. sahne.py: her çekimin yeri + insanların işi (kalabalik.py pozları: kaz, tasi, ic, ver, koy_, sevin...). `python3 buz.py <çekim> cikti ölçek işin tam|arka|on`: arka .85/16, on .6/6 (20 karelik döngü). Tek kare ile önce kadraja bak.
3. `python3 film.py tr|en kare 1,8.6,30` ile kareler, sonra `python3 film.py tr`; ses_film.py -14 LUFS karışım; ffmpeg ile birleştir (sira.sh).
4. kapak.py, yeni.py (kontrol dosyaları), kontrol/ betikleri.
Süre: 13 çekim yaklaşık 4-5 saat çizim (2 çekirdek), birleştirme 5-8 dk.
Tuzaklar: kenarda nokta nokta çizgi = kalabalik_birlestir.kare() eski sürüm (yeni sürüm rengi içeriden alır); gölgede kalan yüz = film.py KB.GAMA; halka (250,1287 r226) altına iş koyma, taşıyanlar sağdan gelsin; pgrep ile kendi kendini bekleyen kuyruk kurma.
Efekt: /home/claude/sfx (Oculus Audio Pack 01, CC BY 4.0): açıklamaya kaynak satırı yaz.
