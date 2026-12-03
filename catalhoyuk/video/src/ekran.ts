// Ekran yönü: projede tek yerden seçilir. 'dikey' = 9:16 Shorts/Reels (1080x1920), 'yatay' = 16:9 YouTube (1920x1080).
// Bütün ölçüler (kamera merkezi, sahne kaydırma, altyazı alanı, filigran, hatırlatma) buradan gelir; başka dosyada 1080/1920 yazma.
export type Yon = 'dikey' | 'yatay';
export const YON = 'yatay' as Yon;

export const DIKEY = YON === 'dikey';
export const W = DIKEY ? 1080 : 1920;
export const H = DIKEY ? 1920 : 1080;

// Kamera: ekrandaki y = MERKEZ[1] + (dünyaY - kam.y) * kam.s - SAHNE_KAYDIR
//   dikey: ayak hedefi ekranda ~1400-1440 → kam.y ≈ ayak - 700 / s
//   yatay: ayak hedefi ekranda ~760-800   → kam.y ≈ ayak - 240 / s
export const MERKEZ: [number, number] = DIKEY ? [540, 720] : [960, 540];

// Dikeyde altyazı Shorts arayüzünün üstünde kalsın diye bütün sahne yukarı kayar; yatayda gerek yok.
export const SAHNE_KAYDIR = 0; // Ara 2026: kullanıcı sahneyi aşağı indirtti; dikeyde ayak çizgisi kamera formülüyle ~1430'a konur

// Altyazı alanı (ekran koordinatı).
//   dikey: ekranın ~%76-85'i (kullanıcı isteği, Ara 2026: alt boşluk büyük taşın hizasına kadar); sağdaki 150 px Shorts/Reels butonları.
//   yatay: ayakların altında, ekranın ~%74-89'u; en alttaki ~%8 YouTube oynatıcı çubuğu.
export const ALTYAZI_ALAN = DIKEY
  ? {left: 60, width: 860, top: 1460, height: 180, yaziMax: 104, kontur: 14}
  : {left: 260, width: 1400, top: 800, height: 160, yaziMax: 112, kontur: 15};

// Altyazı arkasındaki hafif gölge şeridi
export const KARARTMA = DIKEY ? {top: 1420, height: 250} : {top: 770, height: 230};

// Okunacak şey konmayacak kenarlar (platform arayüzü): sağ boşluk ve alt sınır
export const ARAYUZ = DIKEY ? {sag: 150, alt: 1650} : {sag: 0, alt: 990};

// Filigran varsayılan konumları (boş köşeler; projede çekimlere göre değiştir)
export const FILIGRAN_KONUM: [number, number][] = DIKEY
  ? [[70, 260], [620, 980], [90, 860], [600, 300]]
  : [[60, 60], [1560, 90], [80, 640], [1540, 600]];

// Abone/takip hatırlatmasının yeri
// yatayda başların üstüne binmesin diye sağ üst köşede
export const HATIRLATMA = DIKEY ? {y: 230, sol: 0, genislik: 920} : {y: 56, sol: 1180, genislik: 700};

// Karakter ölçeği katsayısı: yatay ekran 1080 px yüksek, karakterler dikeydekinin ~%62'si boyda çizilir (olcek={1.35 * OLCEK} gibi)
export const OLCEK = DIKEY ? 1 : 0.62;
