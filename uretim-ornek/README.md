# İlkler Shorts üretim örneği (ilk otomat, 25 Aralık 2026)

Çalışma ortamı sıfırlanınca dosyalar gidiyor, o yüzden tam çalışan bir örnek burada durur. Yeni bölüm için bunları kopyala, uyarlayarak kullan.

1. `cp -r <animasyon-uret>/sablon/video <slug>/video && npm install`; `pip install --break-system-packages bpy==5.3.1 opencv-python-headless`
2. Ses: ElevenLabs halit, eleven_v4, tek çekim; kelime zamanları creative_transcribe_audio ile, `kel.py` içine.
3. `sahneler3d.py <sahne> <örnek> <ölçek>`: Blender sahneleri. Önizleme `10 .45`, bitmiş `48 1` (sahne başına 4-7 dk). `olc.py` piksel yerlerini verir.
4. Hareket eden parçalar (para, kol, su) Video.tsx içinde SVG; 3D görüntü yalnız sabit mekân.
5. `mix.py`: gerçek sesler github.com/wyzowl/sfx-kit ve github.com/facebookincubator/Meta-open-sound (corpora/oculus-audio-pack, CC BY 4.0).
6. Render, kapak ilk 2 kareye, kontrol.py + flas.py, vidIQ ile yükle ve zamanla.

## Metin yazarken (26 Ara 2026)
- Buradaki örnek metinler 26 Ara kuralından ÖNCE yazıldı, 7.–10. sn'de merak soruları yok. Yeni metinde soruyu ekle: strateji.md → MERAK SORUSU.
- Ses gelince kelime zamanlarından bak: soru 7–10 sn arasına düşüyor mu, cevap finalde mi?
