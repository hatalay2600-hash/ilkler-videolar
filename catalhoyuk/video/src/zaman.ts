import {KELIMELER, KIM as KIM_DIZI} from './kelimeler';

export const FPS = 30;
/** Sesin süresi (sn). elevenlabs_transkript.py --ses çıktısındaki "Süre" değerini yaz. */
export const SURE_SN = 46.4;
export const kare = (sn: number) => Math.round(sn * FPS);

// transkript.md 'Kim' sütunundan gelir (hizala.py yazar). Harfler projeye göre: A = anlatıcı, B, P ...
export type Kim = string;
export const satirKim = (i: number): Kim => KIM_DIZI[i] ?? 'A';

/** satırın ilk kelimesinin başlangıcı (sn) */
export const satirT = (satir: number) => KELIMELER.find((k) => k.satir === satir)!.s;

/** satırdaki n. kelimenin başlangıcı (sn) */
export const kelimeT = (satir: number, n: number) => KELIMELER.filter((k) => k.satir === satir)[n].s;

export function aktifKelime(sn: number): number {
  let i = -1;
  for (let k = 0; k < KELIMELER.length; k++) {
    if (KELIMELER[k].s <= sn) i = k;
    else break;
  }
  return i;
}

/** kim o an konuşuyor mu? (kelime başından itibaren ~0.5 sn ağız oynar) */
export function konusuyor(kim: Kim, sn: number): boolean {
  const i = aktifKelime(sn);
  if (i < 0) return false;
  const k = KELIMELER[i];
  const sonraki = KELIMELER[i + 1]?.s ?? k.s + 0.4;
  return satirKim(k.satir) === kim && sn < Math.min(sonraki, k.s + 0.55);
}
