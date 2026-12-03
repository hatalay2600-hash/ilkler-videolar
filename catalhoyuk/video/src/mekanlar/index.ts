// Hazır mekân kütüphanesi (düz renk + kalın kontur; Insan ve Karakter ile uyumlu). Dünya koordinatı: zemin çizgisi dosyada yazılı.
// koy_kogus_makam: KogusArka/RanzaArka/RanzaOn (koğuş), MakamArka + Masa (makam odası), KoyMeydani (belediye, tepeler),
//                  HaliSaha (gece maçı), TelefonEkrani, ResmiYazi — sahne 1080x1440, zemin y≈1200
// oda:   OdaArka/OdaOn (oturma odası, kapı), CayYakin, Mikser... — dünya 2600 geniş, ayakta ayak çizgisi AYAK_Y=1290
// sokak: Arkaplan (uzun sokak, dükkânlar, yol), Araba, Servis, CamYakin, EgzozYakin — dünya 3400 geniş, ayak çizgisi KALDIRIM_Y=1320
// Yeni mekân gerekirse aynı dille (düz renk, CIZGI kontur, gökyüzü/uzak plan/eşya detayları) yeni dosya olarak çiz.
export * from './koy_kogus_makam';
export {OdaArka, OdaOn, CayYakin, AYAK_Y as ODA_AYAK_Y, DUNYA_W as ODA_W} from './oda';
export {Arkaplan as SokakArka, Araba, Servis, KALDIRIM_Y, DUNYA_W as SOKAK_W} from './sokak';
