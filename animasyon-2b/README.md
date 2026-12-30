# animasyon-2b: sıfırdan 2B çizgi roman (30 Ara 2026)
Halit: "sıfırdan yapman lazım, eskilerin üstüne ekleye ekleye gittiğin için kötü oluyor". 6 sn'lik denemeden sonra: "bu modeli yapabildiğin en iyi versiyonunu yap ve bir video oluştur". İlk tam video film-mikrodalga (48 sn) gönderildi; **Halit "bütün videolar böyle olsun" demeden varsayılan yapma, eski tarzla da karıştırma.** Konu (mikrodalga) kullanıldı.
- kalem.py: fırça/mürekkep/nokta/yazı (skia-python: `pip install skia-python --break-system-packages`).
- film-mikrodalga/insan.py: KADRO (7 tip: sac, ust, ten, gozluk, biyik, kadin...), `insan(k,ad,x,yer_y,olcek,poz)`; kaldırılan sağ kolda dirsek=(1,1), sol kolda (-1,..). `yuru()` yürüyüş/koşu.
- mekan2.py: mekânlar bir kez çizilir (fon). film.py: sahneler, altyazı, halka, geçiş. `python3 film.py dene 1,5,9 6` -> /tmp/a.jpg; `film a b cikti.mp4` (iki parça aynı anda, 2 dk).
- Halit halkası: h.json -> animasyon-3d/halit3d.py (12 kare/sn, 48 sn = 37 dk; en uzun adım, önce onu başlat).
- ses_film.py: efekt sesten en az 12 dB aşağıda.
