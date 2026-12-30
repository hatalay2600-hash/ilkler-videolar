> **ESKİ TARZ (30 Ara 2026).** Yeni videolar `../animasyon-2b/imza` ile çizilir. Bu klasörden yalnız `halit3d.py` (köşedeki Halit) kullanılır.

# Gerçekçi 3D sahne sistemi (kod, kredi harcamaz)
Göbeklitepe sahnesi + gerçekçi insan (tel tel saç/sakal, göz, cilt) + yürüyen tilki. `ornek/yatay-kareler.jpg` = beklenen görünüm.

## Kurulum (depodan kendi çalışma klasörüne KOPYALA, depo içinde render etme)
    cp -r ilkler-videolar/gercekci-3d ~/g3d && cd ~/g3d && npm install && gunzip -k veri.js.gz && touch onbellek.js && bash b.sh
İlk çalıştırma ışığı pişirir (~5 dk) ve `onbellek.js`'e yazar; sonrakiler ~15 sn'de açılır.

## Kare çizme
    KARE=0.8 SURE=7000 node cek.mjs <klasör> 1920 1080 32 1 <kareler>
- Genişlik/yükseklik: yatay `1920 1080`, dikey `1080 1920`. Kadraj buna göre kendiliğinden değişir. Küçük çizip BÜYÜTME.
- 32 = ışın sayısı, değiştirme (önbellek ona göre). Sonraki `1` = filigransız (videonun kendi filigranı üstüne gelir); `0` = filigranlı.
- `KARE=0.8`: 30 fps videoda; 24 fps'te `KARE=1`. Dosya numarası n → sahne karesi n*KARE.
- Kareler `a-b` (b hariç) ya da `1,5,9`. Klasörde olan kare atlanır, yarıda kesilirse aynı komut kaldığı yerden sürer.
- Hız: ~8–28 sn/kare (yüz yakın çekimi en yavaşı). 10 sn ≈ 1–1,5 saat. Arka planda çalıştır, bekle.

## Çekimler (sahne karesi → 30 fps'te dosya numarası, KARE=0.8)
| Çekim | sahne karesi | dosya no |
|---|---|---|
| Yüz yakın çekim (dönüyor, göz kırpıyor) | 0–78 | 0-97 |
| Tilki yürüyor | 78–152 | 98-190 |
| Adam + tilki geniş | 152–240 | 190-300 |
| Dron: bütün Göbeklitepe | 1000–1080 | 1250-1350 |
Yeni çekim: `karakter.js` → `window.kare` içindeki kamera (o = konum, h = hedef, a = görüş açısı, ap = arka plan bulanıklığı) kısmına ekle, `bash b.sh`.

## Sınırlar
Adam yürümez/konuşmaz; tek insan ve tilki var. Her çekimden önce 2–3 deneme karesi çiz, GÖZLE bak, sonra tamamını başlat.

## Lisans — tilki görünen her videonun açıklamasına ekle
Tilki modeli: PixelMannen (CC0) · Animasyon: tomkranis, glTF dönüşümü: @AsoboStudio ve @scurest (CC BY 4.0)
İnsan modeli: MakeHuman (CC0), belirtmek gerekmez. `disa.py`/`insan.py` yalnız vücut/poz değiştirmek için (makehumancommunity/makehuman ve Khronos Fox.glb gerekir).
