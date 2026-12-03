// VARSAYILAN KARAKTER (Ara 2026): gölgeli, gerçekçi oranlı çizgi film insanı (yetişkin).
// Kullanım: <svg width={W} height={...} style={{position:'absolute',overflow:'visible'}}><Insan id="a" frame={f} x={..} y={ayakY} olcek={0.92} ... /></svg>
// Kullanıcının kendisi (kanal sunucusu): {...HALIT} — yüz/saç/sakal sabit, kıyafet videoya göre. İlkler kıyafeti hazır: {...ILKLER_KIYAFET}.
// Poz/ifade zamanlaması: cizelge(f, [[sn, poz, ifade], ...]) → {poz, oncekiPoz, degisim, ifade} (yumuşak geçiş). Orijin: iki ayağın ortası, zemin (y=0). Boy ~540 birim.
// Işık soldan-yukarıdan: sağ taraf gölge. Kontur KONTUR rengi.
import React from 'react';

export const KONTUR = '#2a2420';

export type Ifade = 'normal' | 'gulumse' | 'kahkaha' | 'korku' | 'kizgin' | 'saskin' | 'uzgun' | 'sinsi';
export type Poz = 'yan' | 'isaret' | 'yalvar' | 'karin' | 'bel' | 'omuz' | 'salla' | 'omzuna' | 'gogus' | 'kollar_bagli' | 'alin' | 'bas_tut' | 'telefon' | 'uzat' | 'anlat' | 'iki_el_ac';
export type Sac = 'kisa' | 'yana' | 'dalgali' | 'kel' | 'geri' | 'uzun';
export type Sakal = 'yok' | 'kirli' | 'dolgun' | 'yogun_kirli';
export type Kiyafet = 'tisort' | 'polis' | 'gomlek' | 'tunik';

export type InsanProps = {
  x?: number; y?: number; olcek?: number; frame: number; id: string;
  bak?: 1 | -1 | 0;                 // yüz/gözlerin döndüğü yön (1 = ekranın sağı)
  ten?: string; sacRenk?: string; ust?: string; alt?: string; ayakkabi?: string;
  sac?: Sac; sakal?: Sakal; biyik?: boolean; kiyafet?: Kiyafet;
  ifade?: Ifade; poz?: Poz; oncekiPoz?: Poz; degisim?: number; // 0→1: oncekiPoz'dan poz'a geçiş
  konusuyor?: boolean; yuru?: number;  // yuru: yürüme fazı hızı (0 = duruyor)
  titre?: boolean; ter?: boolean; tohum?: number;
  kasKalin?: number; gozAra?: number; bademGoz?: boolean; kasAra?: number; kasY?: number; duzKas?: boolean; canta?: boolean; saat?: boolean; kucukGoz?: boolean; genisBurun?: boolean; kareCene?: boolean; yuzCizgi?: boolean; // yüz ayrıntıları (kişiye özel karakterler için)
  yazi?: string; yaziRenk?: string; // tişört göğsüne yazı (ör. İLKLER)
  uzunTunik?: boolean; kusak?: string; // tunik: diz boyu etek, bel kuşağı rengi
};

// İlkler kıyafeti (Zaman Yolcusu): lacivert İLKLER tişörtü, çapraz kahverengi çanta askısı, bilekte parlayan zaman saati, haki pantolon
export const ILKLER_KIYAFET: Partial<InsanProps> = {ust: '#1f3557', alt: '#8a7a55', yazi: 'İLKLER', canta: true, saat: true};

// Kanalın sabit sunucusu: Halit (kullanıcının kendisi). Yüz/saç/sakal sabit, kıyafet videoya göre değişir.
export const HALIT: Partial<InsanProps> = {
  ten: '#e9b892', sacRenk: '#2e2119', sac: 'geri', sakal: 'yogun_kirli', kasKalin: 5, gozAra: 3, bademGoz: true, kasAra: 2, kasY: 5, duzKas: true, kucukGoz: false, genisBurun: true, kareCene: true, yuzCizgi: true,
};

// ---------- renk yardımcıları ----------
const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const ton = (h: string, k: number) => {
  const c = hex(h).map((v) => Math.max(0, Math.min(255, Math.round(k < 1 ? v * k : v + (255 - v) * (k - 1)))));
  return '#' + c.map((v) => v.toString(16).padStart(2, '0')).join('');
};

// ---------- kol pozları: [üst kol açısı, ön kol açısı] (derece; 0 = aşağı, + = ekranın sağı, 180 = yukarı) ----------
type KolA = [number, number];
type Pz = {sol: KolA; sag: KolA; solEl: El; sagEl: El};
type El = 'acik' | 'yumruk' | 'isaret' | 'kenetli';
const POZLAR: Record<Poz, Pz> = {
  yan: {sol: [-7, -3], sag: [7, 3], solEl: 'acik', sagEl: 'acik'},
  isaret: {sol: [-7, -3], sag: [62, 84], solEl: 'acik', sagEl: 'isaret'},
  yalvar: {sol: [-6, 146], sag: [6, -146], solEl: 'kenetli', sagEl: 'kenetli'},
  karin: {sol: [-12, 78], sag: [14, -72], solEl: 'acik', sagEl: 'acik'},
  bel: {sol: [-36, 40], sag: [36, -40], solEl: 'yumruk', sagEl: 'yumruk'},
  omuz: {sol: [-32, -138], sag: [32, 138], solEl: 'acik', sagEl: 'acik'},
  salla: {sol: [-7, -3], sag: [40, 160], solEl: 'acik', sagEl: 'acik'},
  omzuna: {sol: [-7, -3], sag: [58, 96], solEl: 'acik', sagEl: 'acik'},
  gogus: {sol: [-8, 128], sag: [7, 3], solEl: 'yumruk', sagEl: 'acik'},
  kollar_bagli: {sol: [-14, 104], sag: [14, -104], solEl: 'yumruk', sagEl: 'yumruk'},
  alin: {sol: [-7, -3], sag: [150, -100], solEl: 'acik', sagEl: 'acik'},
  bas_tut: {sol: [-152, 102], sag: [152, -102], solEl: 'acik', sagEl: 'acik'},
  telefon: {sol: [-7, -3], sag: [16, 172], solEl: 'acik', sagEl: 'yumruk'},
  uzat: {sol: [-7, -3], sag: [48, 72], solEl: 'acik', sagEl: 'acik'},
  anlat: {sol: [-7, -3], sag: [28, 118], solEl: 'acik', sagEl: 'acik'},
  iki_el_ac: {sol: [-26, -112], sag: [26, 112], solEl: 'acik', sagEl: 'acik'},
};
const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
const yon = (a: number, L: number): [number, number] => [Math.sin((a * Math.PI) / 180) * L, Math.cos((a * Math.PI) / 180) * L];

// ---------- parçalar ----------
// Konik uzuv: her noktada ayrı kalınlık. Önce kontur rengiyle genişletilmiş siluet, sonra dolgu: eklemlerde iç çizgi kalmaz.
const Uzuv: React.FC<{p: [number, number][]; w: number | number[]; renk: string; golge?: string; kare?: boolean}> = ({p, w, renk, golge, kare}) => {
  const ws = Array.isArray(w) ? w : p.map(() => w);
  const parca = (k: number, ek: number, kay = 0) => {
    const els: React.ReactNode[] = [];
    for (let i = 0; i < p.length - 1; i++) {
      const [x1, y1] = p[i], [x2, y2] = p[i + 1];
      const L = Math.hypot(x2 - x1, y2 - y1) || 1;
      const nx = -(y2 - y1) / L, ny = (x2 - x1) / L;
      const a = (ws[i] * k) / 2 + ek, b = (ws[i + 1] * k) / 2 + ek;
      els.push(<path key={`s${i}`} d={`M${x1 + nx * a + kay} ${y1 + ny * a} L${x2 + nx * b + kay} ${y2 + ny * b} L${x2 - nx * b + kay} ${y2 - ny * b} L${x1 - nx * a + kay} ${y1 - ny * a} Z`} />);
    }
    p.forEach(([x, y], i) => (!kare || i < p.length - 1) && els.push(<circle key={`c${i}`} cx={x + kay} cy={y} r={(ws[i] * k) / 2 + ek} />));
    return els;
  };
  return (
    <>
      <g fill={KONTUR}>{parca(1, 3)}</g>
      <g fill={renk}>{parca(1, 0)}</g>
      {golge && <g fill={golge}>{parca(0.36, 0, (ws[0] || 20) * 0.26)}</g>}
    </>
  );
};

const Kol: React.FC<{omuz: [number, number]; a: KolA; el: El; ten: string; kol: string; uzunKol: boolean; taraf: 1 | -1; saat?: boolean; frame?: number}> = ({omuz, a, el, ten, kol, uzunKol, taraf, saat, frame = 0}) => {
  const [dx1, dy1] = yon(a[0], 92);
  const dirsek: [number, number] = [omuz[0] + dx1, omuz[1] + dy1];
  const [dx2, dy2] = yon(a[1], 82);
  const bilek: [number, number] = [dirsek[0] + dx2, dirsek[1] + dy2];
  const yen: [number, number] = [omuz[0] + dx1 * 0.5, omuz[1] + dy1 * 0.5];
  const tenG = ton(ten, 0.84);
  const elAci = Math.atan2(dx2, dy2);
  return (
    <g>
      {uzunKol ? (
        <Uzuv p={[omuz, dirsek, [bilek[0] - dx2 * 0.12, bilek[1] - dy2 * 0.12]]} w={[38, 31, 28]} renk={kol} golge={ton(kol, 0.78)} />
      ) : (
        <>
          <Uzuv p={[omuz, dirsek, bilek]} w={[30, 24, 20]} renk={ten} golge={tenG} />
          <Uzuv p={[[omuz[0] - dx1 * 0.05, omuz[1] - dy1 * 0.05], [omuz[0] + dx1 * 0.46, omuz[1] + dy1 * 0.46]]} w={[40, 38]} renk={kol} golge={ton(kol, 0.8)} kare />
        </>
      )}
      {saat && (
        <g transform={`translate(${bilek[0] - dx2 * 0.14} ${bilek[1] - dy2 * 0.14}) rotate(${(-elAci * 180) / Math.PI})`}>
          <rect x={-14} y={-6} width={28} height={12} rx={3} fill="#3a2a1e" stroke={KONTUR} strokeWidth={2.4} />
          <rect x={-9} y={-9} width={18} height={18} rx={4} fill="#d8b23d" stroke={KONTUR} strokeWidth={2.4} />
          <circle cx={0} cy={0} r={5.5} fill="#5fd4ff" opacity={0.75 + Math.sin(frame * 0.2) * 0.25} />
          <circle cx={0} cy={0} r={11 + Math.sin(frame * 0.2) * 2} fill="#5fd4ff" opacity={0.18} />
        </g>
      )}
      <g transform={`translate(${bilek[0]} ${bilek[1]}) rotate(${(-elAci * 180) / Math.PI}) scale(1.22)`}>
        <ElCiz tur={el} ten={ten} taraf={taraf} />
      </g>
    </g>
  );
};

// el: yerel koordinat, +y = önkol yönü
const ElCiz: React.FC<{tur: El; ten: string; taraf: 1 | -1}> = ({tur, ten, taraf}) => {
  const g = ton(ten, 0.84);
  if (tur === 'isaret')
    return (
      <g>
        <path d="M-11 0 C-14 10 -12 20 -4 22 L8 22 C13 20 13 8 11 0 Z" fill={ten} stroke={KONTUR} strokeWidth={3} />
        <path d={`M-3 18 L-3 44 C-3 48 4 48 4 44 L4 18`} fill={ten} stroke={KONTUR} strokeWidth={3} strokeLinejoin="round" />
        <path d={`M${-10 * taraf} 8 C${-17 * taraf} 12 ${-16 * taraf} 18 ${-9 * taraf} 18`} fill={ten} stroke={KONTUR} strokeWidth={3} />
        <path d="M5 6 L9 18" stroke={g} strokeWidth={3} />
      </g>
    );
  if (tur === 'yumruk' || tur === 'kenetli')
    return (
      <g>
        <ellipse cx={0} cy={10} rx={13} ry={12} fill={ten} stroke={KONTUR} strokeWidth={3} />
        <path d="M-8 14 L8 14 M-8 8 L8 8" stroke={g} strokeWidth={2.4} />
      </g>
    );
  return (
    <g>
      <path d="M-11 0 C-15 12 -12 24 -5 28 L6 28 C13 24 14 12 11 0 Z" fill={ten} stroke={KONTUR} strokeWidth={3} />
      <path d="M-4 27 L-5 33 M1 28 L1 34 M6 27 L6 32" stroke={KONTUR} strokeWidth={2.6} strokeLinecap="round" />
      <path d={`M${-11 * taraf} 6 C${-19 * taraf} 12 ${-17 * taraf} 20 ${-10 * taraf} 20`} fill={ten} stroke={KONTUR} strokeWidth={3} />
    </g>
  );
};

// ---------- yüz ----------
const Kas: React.FC<{x: number; ifade: Ifade; taraf: 1 | -1; renk: string; kalin?: number; dy?: number; duz?: boolean}> = ({x, ifade, taraf, renk, kalin = 6, dy = 0, duz}) => {
  // iç uç (burna yakın) ve dış uç y'leri
  const [ic, dis, kalk] = {
    normal: [0, 0, 0], gulumse: [-1, 0, -2], kahkaha: [-3, 1, -3], korku: [-9, 2, -6], kizgin: [7, -4, 0],
    saskin: [-7, -6, -8], uzgun: [-8, 3, -2], sinsi: taraf === 1 ? [4, -3, 0] : [-4, -6, -4],
  }[ifade] as number[];
  const y0 = -500 + kalk + dy;
  const ix = x - 7 * taraf, dx = x + 12 * taraf;
  if (duz) return <path d={`M${ix - taraf} ${y0 + ic} L${dx + 2 * taraf} ${y0 + dis}`} stroke={renk} strokeWidth={kalin + 1.5} fill="none" strokeLinecap="round" />;
  return <path d={`M${ix} ${y0 + ic} Q${x + 2 * taraf} ${y0 - 5 + (ic + dis) / 2} ${dx} ${y0 + dis + 2}`} stroke={renk} strokeWidth={kalin} fill="none" strokeLinecap="round" />;
};

const Goz: React.FC<{x: number; ifade: Ifade; bak: number; kirp: number; konus: boolean; kucuk?: boolean; badem?: boolean}> = ({x, ifade, bak, kirp, konus, kucuk, badem}) => {
  const y = -483;
  if (ifade === 'kahkaha' || (ifade === 'gulumse' && kirp > 0.5))
    return <path d={`M${x - 9} ${y + 1} Q${x} ${y - 8} ${x + 9} ${y + 1}`} stroke={KONTUR} strokeWidth={3.6} fill="none" strokeLinecap="round" />;
  const ry = {normal: 6.5, gulumse: 5.6, kahkaha: 4, korku: 8.2, kizgin: 5, saskin: 8.6, uzgun: 6, sinsi: 4.6}[ifade] * (1 - kirp) * (kucuk ? 0.8 : 1);
  if (ry < 1.2) return <path d={`M${x - 9} ${y} Q${x} ${y + 3} ${x + 9} ${y}`} stroke={KONTUR} strokeWidth={3.4} fill="none" strokeLinecap="round" />;
  const ix = x + bak * 3;
  const r = (ifade === 'korku' || ifade === 'saskin' ? 3.6 : 4.6) * (badem ? 1.25 : 1);
  return (
    <g>
      {badem ? (
        <path d={`M${x - 12} ${y} Q${x} ${y - ry * 1.5} ${x + 12} ${y} Q${x} ${y + ry * 1.5} ${x - 12} ${y} Z`} fill="#fff" stroke={KONTUR} strokeWidth={3.4} strokeLinejoin="round" />
      ) : (
        <ellipse cx={x} cy={y} rx={9.5} ry={ry} fill="#fff" stroke={KONTUR} strokeWidth={2.6} />
      )}
      <clipPath id={`g${x}${Math.round(ry * 10)}${badem ? 'b' : ''}`}>
        {badem ? <path d={`M${x - 12} ${y} Q${x} ${y - ry * 1.5} ${x + 12} ${y} Q${x} ${y + ry * 1.5} ${x - 12} ${y} Z`} /> : <ellipse cx={x} cy={y} rx={9.5} ry={ry} />}
      </clipPath>
      <g clipPath={`url(#g${x}${Math.round(ry * 10)}${badem ? 'b' : ''})`}>
        <circle cx={ix} cy={y + (ifade === 'uzgun' ? 1.5 : 0)} r={r} fill="#3a2618" />
        <circle cx={ix} cy={y} r={r * 0.5} fill="#120b07" />
        <circle cx={ix - 1.4} cy={y - 1.6} r={1.3} fill="#fff" />
      </g>
      {kucuk && <path d={`M${x - 10} ${y - ry - 3.5} Q${x} ${y - ry - 7} ${x + 10} ${y - ry - 3.5}`} stroke={KONTUR} strokeWidth={1.6} fill="none" opacity={0.55} />}
      {/* üst göz kapağı çizgisi */}
      {!badem && <path d={`M${x - 10} ${y - ry * 0.4} Q${x} ${y - ry - 2.2} ${x + 10} ${y - ry * 0.4}`} stroke={KONTUR} strokeWidth={3.4} fill="none" strokeLinecap="round" />}
      {ifade === 'kizgin' && <path d={`M${x - 10} ${y - 4} L${x + 10} ${y - 2}`} stroke={KONTUR} strokeWidth={3} />}
    </g>
  );
};

const Agiz: React.FC<{ifade: Ifade; acik: number; bak: number}> = ({ifade, acik, bak}) => {
  const x = bak * 3, y = -446;
  const dudak = '#b5645a';
  if (acik > 0.15 || ifade === 'kahkaha' || ifade === 'saskin' || ifade === 'korku') {
    const a = Math.max(acik, ifade === 'kahkaha' ? 0.95 : ifade === 'saskin' ? 0.7 : ifade === 'korku' ? 0.45 : 0);
    const w = ifade === 'kahkaha' ? 15 : ifade === 'saskin' ? 7 : 10;
    const h = 3 + a * 13;
    const gul = ifade === 'kahkaha' || ifade === 'gulumse';
    return (
      <g>
        <path d={gul ? `M${x - w} ${y - 2} Q${x} ${y + 2} ${x + w} ${y - 2} Q${x + w * 0.6} ${y + h} ${x} ${y + h} Q${x - w * 0.6} ${y + h} ${x - w} ${y - 2} Z`
          : `M${x - w} ${y} Q${x} ${y - h * 0.35} ${x + w} ${y} Q${x + w * 0.7} ${y + h} ${x} ${y + h} Q${x - w * 0.7} ${y + h} ${x - w} ${y} Z`}
          fill="#5a1e1e" stroke={KONTUR} strokeWidth={2.8} strokeLinejoin="round" />
        {gul && <path d={`M${x - w * 0.8} ${y - 0.5} Q${x} ${y + 3} ${x + w * 0.8} ${y - 0.5} L${x + w * 0.7} ${y + 2.5} Q${x} ${y + 5} ${x - w * 0.7} ${y + 2.5} Z`} fill="#fff" />}
        {h > 9 && <ellipse cx={x} cy={y + h - 3} rx={w * 0.45} ry={2.8} fill="#c0544f" />}
      </g>
    );
  }
  const d = {
    normal: `M${x - 9} ${y} Q${x} ${y + 2} ${x + 9} ${y}`,
    gulumse: `M${x - 11} ${y - 2} Q${x} ${y + 6} ${x + 11} ${y - 2}`,
    kizgin: `M${x - 9} ${y + 2} Q${x} ${y - 2} ${x + 9} ${y + 2}`,
    uzgun: `M${x - 9} ${y + 3} Q${x} ${y - 3} ${x + 9} ${y + 3}`,
    sinsi: `M${x - 9} ${y + 1} Q${x + 2} ${y + 2} ${x + 11} ${y - 4}`,
  }[ifade as 'normal'] ?? `M${x - 9} ${y} Q${x} ${y + 2} ${x + 9} ${y}`;
  return (
    <g>
      <path d={d} stroke={KONTUR} strokeWidth={3.4} fill="none" strokeLinecap="round" />
      <path d={`M${x - 5} ${y + 6} Q${x} ${y + 8} ${x + 5} ${y + 6}`} stroke={dudak} strokeWidth={2} fill="none" strokeLinecap="round" opacity={0.7} />
    </g>
  );
};

// ---------- ana bileşen ----------
export const Insan: React.FC<InsanProps> = (p) => {
  const {
    x = 0, y = 0, olcek = 1, frame: f, id, bak = 1, ten = '#e8b48e', sacRenk = '#2a1f19',
    ust = '#f2862b', alt = '#2e2e33', ayakkabi = '#1d1b1a', sac = 'kisa', sakal = 'yok', biyik = false, kiyafet = 'tisort',
    ifade = 'normal', poz = 'yan', oncekiPoz, degisim = 1, konusuyor = false, yuru = 0, titre = false, ter = false, tohum = 0,
    kasKalin = 6, gozAra = 0, bademGoz = false, kasAra = 0, kasY = 0, duzKas = false, canta = false, saat = false, kucukGoz = false, genisBurun = false, kareCene = false, yuzCizgi = false, yazi, yaziRenk = '#ffd23a', uzunTunik = false, kusak = '#b8462e',
  } = p;
  const polis = kiyafet === 'polis';
  const ustR = polis ? '#3f4652' : ust;
  const altR = polis ? '#3a404b' : alt;
  const tenG = ton(ten, 0.82);

  // kol pozu geçişi
  const P1 = POZLAR[poz], P0 = POZLAR[oncekiPoz ?? poz];
  const u = Math.max(0, Math.min(1, degisim));
  const e = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
  const kolSol: KolA = [lerp(P0.sol[0], P1.sol[0], e), lerp(P0.sol[1], P1.sol[1], e)];
  const kolSag: KolA = [lerp(P0.sag[0], P1.sag[0], e), lerp(P0.sag[1], P1.sag[1], e)];
  const elSol = e > 0.5 ? P1.solEl : P0.solEl, elSag = e > 0.5 ? P1.sagEl : P0.sagEl;
  // canlı el: konuşurken anlatır gibi, el sallarken sallanır, beklerken çok hafif
  const jest = konusuyor && ['anlat', 'isaret', 'uzat', 'iki_el_ac', 'omuz'].includes(poz) ? 1 : 0;
  const t = f + tohum * 11;
  kolSag[1] += Math.sin(t * 0.22) * 9 * jest + (poz === 'salla' ? Math.sin(t * 0.45) * 22 : 0) + Math.sin(t * 0.06) * 1.5;
  kolSag[0] += Math.sin(t * 0.13 + 1) * 4 * jest;
  kolSol[1] += (poz === 'iki_el_ac' ? -Math.sin(t * 0.2 + 0.7) * 8 * jest : 0) - Math.sin(t * 0.06 + 2) * 1.5;

  // nefes, yürüme, titreme, kahkaha sarsıntısı
  const faz = yuru ? f * yuru : 0;
  const nefes = Math.sin((f + tohum * 13) * 0.08) * 1.6;
  const ziplama = yuru ? -Math.abs(Math.sin(faz)) * 7 : 0;
  const tit = titre ? Math.sin(f * 2.7 + tohum) * 1.8 : 0;
  const gulSars = ifade === 'kahkaha' ? Math.abs(Math.sin(f * 0.7)) * -4 : 0;
  const govdeY = ziplama + gulSars + nefes * 0.4;
  const basEgim = (ifade === 'kahkaha' ? -6 : ifade === 'uzgun' ? 5 : ifade === 'korku' ? 3 : 0) * bak + Math.sin((f + tohum * 7) * 0.05) * 1.5;

  // bacaklar
  const bacak = (hx: number, ters: number) => {
    const s = yuru ? Math.sin(faz + ters * Math.PI) : 0;
    const uyluk = s * 22 + (hx < 0 ? -2 : 2);
    const diz = yuru ? Math.max(0, -Math.cos(faz + ters * Math.PI)) * 30 : 0;
    const kalca: [number, number] = [hx, -236 + govdeY];
    const [a1, b1] = yon(uyluk, 116);
    const dz: [number, number] = [kalca[0] + a1, kalca[1] + b1];
    const [a2, b2] = yon(uyluk - diz, 108);
    const bl: [number, number] = [dz[0] + a2, Math.min(-10, dz[1] + b2)];
    return {kalca, dz, bl};
  };
  const B1 = bacak(-24, 0), B2 = bacak(24, 1);

  // göz kırpma ve konuşma
  const per = 100 + (tohum % 5) * 11;
  const kf = (f + tohum * 37) % per;
  const kirp = kf < 3 ? 1 - Math.abs(kf - 1.5) / 1.5 : 0;
  const acik = konusuyor ? Math.max(0, (Math.sin(f * 1.31 + tohum) + Math.sin(f * 0.77 + 2) * 0.7 + 0.6) / 2.3) : 0;

  const omuzY = -412 + govdeY;
  const elBasta = ['alin', 'bas_tut', 'telefon'].includes(poz) && e > 0.4;
  const kollar = (
    <>
        <Kol omuz={[-50, omuzY + 8 - govdeY]} a={kolSol} el={elSol} ten={ten} kol={ustR} uzunKol={polis || kiyafet === 'gomlek'} taraf={-1} />
        <Kol omuz={[50, omuzY + 8 - govdeY]} a={kolSag} el={elSag} ten={ten} kol={ustR} uzunKol={polis || kiyafet === 'gomlek'} taraf={1} saat={saat} frame={f} />
        {polis && <path d="M-62 -380 l14 0 l2 18 l-16 2 Z" fill="#c9b26a" stroke={KONTUR} strokeWidth={2} transform="rotate(-6 -55 -370)" />}

    </>
  );
  const kenarX = 58;

  const ayak = (b: {bl: [number, number]}, t: -1 | 1) => {
    const [ax, ay] = b.bl;
    return (
      <g>
        <path d={`M${ax - 18} ${ay - 10} C${ax - 18} ${ay - 18} ${ax + 18} ${ay - 18} ${ax + 18} ${ay - 10} C${ax + 18 + 16 * t} ${ay - 8} ${ax + 22 * t + 8 * t} ${ay + 4} ${ax + 26 * t} ${ay + 9} L${ax - 22 * t} ${ay + 9} C${ax - 24 * t} ${ay} ${ax - 20 * t} ${ay - 8} ${ax - 18} ${ay - 10} Z`}
          fill={ayakkabi} stroke={KONTUR} strokeWidth={3} strokeLinejoin="round" />
        <path d={`M${ax - 23 * t} ${ay + 9} L${ax + 27 * t} ${ay + 9} L${ax + 26 * t} ${ay + 14} L${ax - 22 * t} ${ay + 14} Z`} fill={ton(ayakkabi, 1.6)} stroke={KONTUR} strokeWidth={2.6} />
        <path d={`M${ax - 8 * t} ${ay - 12} q${10 * t} 6 ${20 * t} 2`} stroke={ton(ayakkabi, 1.9)} strokeWidth={2} fill="none" />
      </g>
    );
  };

  return (
    <g transform={`translate(${x + tit} ${y}) scale(${olcek})`}>
      <defs><filter id="yumusat" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.6" /></filter></defs>
      {/* yer gölgesi */}
      <ellipse cx={0} cy={4} rx={70} ry={11} fill="rgba(30,40,20,0.28)" />

      {/* bacaklar */}
      <Uzuv p={[B1.kalca, B1.dz, B1.bl]} w={[50, 40, 36]} renk={altR} golge={ton(altR, 0.72)} />
      <Uzuv p={[B2.kalca, B2.dz, B2.bl]} w={[50, 40, 36]} renk={altR} golge={ton(altR, 0.72)} />
      {/* pantolon kıvrım çizgileri */}
      <path d={`M${B1.dz[0] - 6} ${B1.dz[1] - 4} q6 6 12 0 M${B2.dz[0] - 6} ${B2.dz[1] - 4} q6 6 12 0`} stroke={ton(altR, 0.55)} strokeWidth={2.2} fill="none" />
      {ayak(B1, -1)}
      {ayak(B2, 1)}

      <g transform={`translate(0 ${govdeY})`}>
        {/* kalça/kemer */}
        <path d={`M-54 -262 L54 -262 L52 -228 L-52 -228 Z`} fill={altR} stroke={KONTUR} strokeWidth={3} />
        {kiyafet === 'tunik' && (
          <g>
            <path d={`M-56 -266 L56 -266 L${uzunTunik ? 70 : 64} ${uzunTunik ? -120 : -178} Q0 ${uzunTunik ? -110 : -168} ${uzunTunik ? -70 : -64} ${uzunTunik ? -120 : -178} Z`} fill={ustR} stroke={KONTUR} strokeWidth={3.2} strokeLinejoin="round" />
            <path d={`M20 -262 L${uzunTunik ? 52 : 44} ${uzunTunik ? -118 : -174} L${uzunTunik ? 70 : 64} ${uzunTunik ? -120 : -178} L56 -266 Z`} fill={ton(ustR, 0.8)} />
            <path d={`M-30 -240 L-38 ${uzunTunik ? -125 : -180} M6 -236 L4 ${uzunTunik ? -116 : -172}`} stroke={ton(ustR, 0.7)} strokeWidth={2.2} fill="none" />
            <path d={`M${uzunTunik ? -66 : -60} ${uzunTunik ? -128 : -186} Q0 ${uzunTunik ? -118 : -176} ${uzunTunik ? 66 : 60} ${uzunTunik ? -128 : -186}`} stroke={ton(ustR, 0.62)} strokeWidth={3} fill="none" strokeDasharray="6 6" />
          </g>
        )}
        {polis && (
          <g>
            <rect x={-56} y={-262} width={112} height={16} fill="#1b1b1d" stroke={KONTUR} strokeWidth={3} />
            <rect x={-9} y={-262} width={18} height={16} rx={2} fill="#c9b26a" stroke={KONTUR} strokeWidth={2.4} />
            <rect x={30} y={-258} width={24} height={34} rx={5} fill="#232326" stroke={KONTUR} strokeWidth={3} />
          </g>
        )}

        {/* boyun */}
        <path d="M-15 -440 L-15 -414 L15 -414 L15 -440 Z" fill={tenG} stroke={KONTUR} strokeWidth={3} />

        {/* gövde */}
        <path d="M-22 -432 C-34 -428 -52 -424 -62 -410 C-70 -398 -66 -372 -62 -350 C-60 -320 -56 -280 -54 -246 L54 -246 C56 -280 60 -320 62 -350 C66 -372 70 -398 62 -410 C52 -424 34 -428 22 -432 C12 -420 -12 -420 -22 -432 Z" fill={ustR} stroke={KONTUR} strokeWidth={3.4} strokeLinejoin="round" />
        <clipPath id={`${id}-gv`}>
          <path d="M-22 -432 C-34 -428 -52 -424 -62 -410 C-70 -398 -66 -372 -62 -350 C-60 -320 -56 -280 -54 -246 L54 -246 C56 -280 60 -320 62 -350 C66 -372 70 -398 62 -410 C52 -424 34 -428 22 -432 C12 -420 -12 -420 -22 -432 Z" />
        </clipPath>
        <g clipPath={`url(#${id}-gv)`}>
          <path d="M26 -430 C40 -380 40 -300 30 -240 L70 -240 L70 -430 Z" fill={ton(ustR, 0.8)} />
          <path d="M-60 -250 L60 -250 L60 -262 C20 -258 -20 -258 -60 -262 Z" fill={ton(ustR, 0.85)} />
          <path d="M-30 -330 q12 -6 22 2 M4 -300 q10 -6 20 0 M-40 -280 q8 -5 16 0" stroke={ton(ustR, 0.7)} strokeWidth={2.2} fill="none" />
        </g>
        {yazi && kiyafet === 'tisort' && (
          <text x={-4} y={-300} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={25} fill={yaziRenk} stroke={KONTUR} strokeWidth={1.2} paintOrder="stroke">{yazi}</text>
        )}
        {polis ? (
          <g>
            <path d="M-24 -428 L0 -380 L24 -428" fill="#d8dce2" stroke={KONTUR} strokeWidth={3} />
            <path d="M-6 -414 L6 -414 L8 -330 L0 -318 L-8 -330 Z" fill="#20242b" stroke={KONTUR} strokeWidth={2.6} />
            <path d="M-24 -428 L-6 -394 L-30 -398 Z M24 -428 L6 -394 L30 -398 Z" fill={ton(ustR, 0.85)} stroke={KONTUR} strokeWidth={2.6} />
            {[-360, -330, -300, -270].map((yy) => <circle key={yy} cx={-14} cy={yy} r={3.4} fill="#c9b26a" stroke={KONTUR} strokeWidth={1.6} />)}
            <path d="M18 -378 l8 -6 l8 6 l-2 12 l-6 4 l-6 -4 Z" fill="#c9b26a" stroke={KONTUR} strokeWidth={2.2} />
            <path d="M-48 -362 L-26 -362 L-26 -342 L-48 -342 Z" fill="none" stroke={ton(ustR, 0.65)} strokeWidth={2.4} />
          </g>
        ) : kiyafet === 'gomlek' ? (
          <g>
            <path d="M-24 -428 L-6 -402 L-14 -398 Z M24 -428 L6 -402 L14 -398 Z" fill={ton(ustR, 1.15)} stroke={KONTUR} strokeWidth={2.6} />
            <path d="M0 -404 L0 -250" stroke={ton(ustR, 0.7)} strokeWidth={2.4} />
            {[-380, -345, -310, -275].map((yy) => <circle key={yy} cx={4} cy={yy} r={2.6} fill="#fff" stroke={KONTUR} strokeWidth={1.4} />)}
          </g>
        ) : kiyafet === 'tunik' ? (
          <g>
            <path d="M-24 -428 L0 -392 L24 -428" fill={ton(ten, 0.9)} stroke={KONTUR} strokeWidth={3} strokeLinejoin="round" />
            <path d="M-8 -406 L8 -400 M-6 -398 L6 -392" stroke="#7a5a3a" strokeWidth={2.4} />
            <path d="M-58 -262 L58 -262 L57 -248 L-57 -248 Z" fill={kusak} stroke={KONTUR} strokeWidth={2.8} />
            <path d="M10 -250 l-6 30 M18 -250 l4 28" stroke={kusak} strokeWidth={5} strokeLinecap="round" />
            <path d="M-40 -380 q10 -4 20 0 M-44 -320 q12 -5 24 0 M10 -350 q10 -5 22 0" stroke={ton(ustR, 0.72)} strokeWidth={2} fill="none" />
          </g>
        ) : (
          <path d="M-24 -428 C-14 -414 14 -414 24 -428" stroke={ton(ustR, 0.7)} strokeWidth={5} fill="none" />
        )}

        {canta && (
          <g>
            <path d="M-44 -414 L44 -262" stroke={KONTUR} strokeWidth={13} strokeLinecap="round" />
            <path d="M-44 -414 L44 -262" stroke="#8a5a2b" strokeWidth={8} strokeLinecap="round" />
            <path d="M34 -278 L70 -282 L74 -232 L38 -228 Z" fill="#8a5a2b" stroke={KONTUR} strokeWidth={3} strokeLinejoin="round" />
            <path d="M36 -266 L72 -270" stroke="#6b4420" strokeWidth={3} />
            <rect x={50} y={-262} width={8} height={8} fill="#d8b23d" stroke={KONTUR} strokeWidth={1.6} />
          </g>
        )}
        {!elBasta && kollar}
        {/* baş */}
        <g transform={`rotate(${basEgim} 0 -430) translate(0 -430) scale(1.14) translate(0 430)`}>
          {sac === 'uzun' && (
            <path d="M-44 -500 C-52 -470 -58 -430 -54 -392 C-40 -384 40 -384 54 -392 C58 -430 52 -470 44 -500 C40 -540 -40 -540 -44 -500 Z" fill={sacRenk} stroke={KONTUR} strokeWidth={2.8} strokeLinejoin="round" />
          )}
          {/* kulaklar */}
          <ellipse cx={-41} cy={-478} rx={7} ry={11} fill={ten} stroke={KONTUR} strokeWidth={3} />
          <ellipse cx={41} cy={-478} rx={7} ry={11} fill={tenG} stroke={KONTUR} strokeWidth={3} />
          {/* yüz */}
          <path d={kareCene ? "M-41 -500 C-43 -541 43 -541 41 -500 L39.5 -465 C38 -444 24 -427 0 -422 C-24 -427 -38 -444 -39.5 -465 Z" : "M-40 -500 C-42 -540 42 -540 40 -500 L38 -464 C35 -440 18 -424 0 -423 C-18 -424 -35 -440 -38 -464 Z"} fill={ten} stroke={KONTUR} strokeWidth={3.4} />
          <clipPath id={`${id}-yz`}>
            <path d={kareCene ? "M-41 -500 C-43 -541 43 -541 41 -500 L39.5 -465 C38 -444 24 -427 0 -422 C-24 -427 -38 -444 -39.5 -465 Z" : "M-40 -500 C-42 -540 42 -540 40 -500 L38 -464 C35 -440 18 -424 0 -423 C-18 -424 -35 -440 -38 -464 Z"} />
          </clipPath>
          <g clipPath={`url(#${id}-yz)`}>
            <path d="M24 -540 C40 -500 38 -450 14 -420 L50 -420 L50 -540 Z" fill={tenG} opacity={0.8} />
            {sakal === 'yogun_kirli' && (
              <g>
                <defs>
                  <pattern id={`${id}-kil`} width={4} height={4} patternUnits="userSpaceOnUse" patternTransform="rotate(23)">
                    <circle cx={1} cy={1} r={0.6} fill="#1c1819" opacity={0.4} />
                    <circle cx={3} cy={2.6} r={0.5} fill="#1c1819" opacity={0.32} />
                  </pattern>
                </defs>
                {[0.34, 1].map((op, k) => (
                  <g key={k} fill={k ? `url(#${id}-kil)` : '#3a3236'} opacity={k ? 1 : op}>
                    {/* top sakal (kısa): bıyık + ağız çevresi + çene; yanaklar temiz */}
                    <path d="M-46 -455 C-38 -452 -31 -449 -26 -447 C-24 -452 -21 -455 -15 -455.5 C-7 -457.5 7 -457.5 15 -455.5 C21 -455 24 -452 26 -447 C31 -449 38 -452 46 -455 L46 -410 L-46 -410 Z" />
                  </g>
                ))}
              </g>
            )}
            {sakal === 'kirli' && <path d="M-40 -470 C-36 -440 -18 -424 0 -423 C18 -424 36 -440 40 -470 L40 -420 L-40 -420 Z" fill="#3b3a44" opacity={0.22} />}
            {yuzCizgi && <path d="M-20 -520 q20 -4 40 0 M-14 -513 q14 -3 28 0" stroke={tenG} strokeWidth={1.6} fill="none" opacity={0.9} />}
            {ifade === 'kizgin' && <ellipse cx={0} cy={-470} rx={40} ry={18} fill="#e0605a" opacity={0.12} />}
          </g>
          {/* sakal */}
          {sakal === 'dolgun' && (
            <path d={`M-39 -472 C-38 -446 -22 -420 0 -418 C22 -420 38 -446 39 -472 L33 -470 C30 -452 20 -440 12 -442 C6 -452 -6 -452 -12 -442 C-20 -440 -30 -452 -33 -470 Z`}
              fill={sacRenk} stroke={KONTUR} strokeWidth={2.4} strokeLinejoin="round" />
          )}
          {/* burun */}
          {genisBurun ? (
            <g>
              <path d={`M${bak * 2 - 4} -492 C${bak * 2 - 3} -482 ${bak * 2 - 2} -474 ${bak * 2 - 1} -470`} stroke={tenG} strokeWidth={4} fill="none" strokeLinecap="round" />
              <circle cx={bak * 2} cy={-462} r={8.5} fill={tenG} />
              <circle cx={bak * 2 - 1} cy={-464} r={5} fill={ten} />
              <circle cx={bak * 2 - 2} cy={-465} r={2.4} fill="#fff" opacity={0.45} />
              <circle cx={bak * 2 + 5} cy={-457} r={1.8} fill="#9a5a3c" />
            </g>
          ) : (
          <path d={`M${bak * 3} -486 C${bak * 6} -476 ${bak * 10} -466 ${bak * 4} -461 C${bak * 1} -459 ${-bak * 4} -461 ${-bak * 5} -464`} stroke={KONTUR} strokeWidth={2.8} fill="none" strokeLinecap="round" />
          )}
          {/* bıyık */}
          {(biyik || sakal === 'dolgun') && (
            <path d={`M${bak * 3} -458 C${bak * 3 - 10} -460 ${bak * 3 - 20} -456 ${bak * 3 - 22} -446 C${bak * 3 - 12} -450 ${bak * 3 - 4} -450 ${bak * 3} -452 C${bak * 3 + 4} -450 ${bak * 3 + 12} -450 ${bak * 3 + 22} -446 C${bak * 3 + 20} -456 ${bak * 3 + 10} -460 ${bak * 3} -458 Z`}
              fill={sacRenk} stroke={KONTUR} strokeWidth={2.2} />
          )}
          <Agiz ifade={ifade} acik={acik} bak={bak} />
          {/* gözler, kaşlar */}
          <Goz x={-16 - gozAra} ifade={ifade} bak={bak} kirp={kirp} konus={konusuyor} kucuk={kucukGoz} badem={bademGoz} />
          <Goz x={17 + gozAra} ifade={ifade} bak={bak} kirp={kirp} konus={konusuyor} kucuk={kucukGoz} badem={bademGoz} />
          <Kas x={-16 - kasAra - gozAra} ifade={ifade} taraf={-1} renk={sacRenk} kalin={kasKalin} dy={kasY} duz={duzKas} />
          <Kas x={17 + kasAra + gozAra} ifade={ifade} taraf={1} renk={sacRenk} kalin={kasKalin} dy={kasY} duz={duzKas} />
          {/* saç */}
          <SacCiz tur={sac} renk={sacRenk} />
          {polis && <Sapka />}
          {ter && (
            <path d={`M${bak > 0 ? 32 : -32} -515 C${bak > 0 ? 26 : -26} -503 ${bak > 0 ? 27 : -27} -495 ${bak > 0 ? 33 : -33} -495 C${bak > 0 ? 39 : -39} -495 ${bak > 0 ? 40 : -40} -503 ${bak > 0 ? 32 : -32} -515 Z`}
              fill="#9fd8f5" stroke={KONTUR} strokeWidth={2} transform={`translate(0 ${(f % 40) * 0.35})`} />
          )}
        </g>
        {elBasta && kollar}
      </g>
    </g>
  );
};

const SacCiz: React.FC<{tur: Sac; renk: string}> = ({tur, renk}) => {
  const ac = ton(renk, 1.35);
  if (tur === 'kel') return <path d="M-30 -528 q10 -6 20 -4" stroke="#fff" strokeWidth={3} opacity={0.4} fill="none" />;
  if (tur === 'kisa')
    return (
      <g>
        {/* yanlar kısa (fade) */}
        <path d="M-41 -497 C-43 -520 -36 -532 -28 -536 L-28 -505 C-33 -503 -37 -500 -41 -497 Z M41 -497 C43 -520 36 -532 28 -536 L28 -505 C33 -503 37 -500 41 -497 Z" fill={renk} opacity={0.55} />
        <path d="M-36 -512 C-40 -538 -20 -552 4 -550 C26 -550 42 -538 38 -512 C30 -518 22 -514 14 -519 C6 -514 -4 -518 -12 -514 C-20 -518 -28 -512 -36 -512 Z" fill={renk} stroke={KONTUR} strokeWidth={2.8} strokeLinejoin="round" />
        <path d="M-20 -540 q8 -4 14 0 M4 -544 q8 -3 14 2" stroke={ac} strokeWidth={2.4} fill="none" />
      </g>
    );
  if (tur === 'geri')
    return (
      <g>
        {/* geriye-yana taranmış, önde kabarık; yüksek saç çizgisi, yanlar dolgun */}
        {/* sola taranmış: ayrım sağda, saç sola doğru akar; yatık */}
        <path d="M-42 -488 C-46 -512 -46 -532 -36 -543 C-24 -553 -2 -556 16 -553 C31 -550 42 -542 45 -530 C47 -518 45 -503 42 -488 C41 -500 39 -510 35 -516 C33 -519 31 -522 28 -524 C18 -523 2 -526 -10 -528 C-20 -529 -30 -524 -35 -516 C-38 -508 -41 -498 -42 -488 Z"
          fill={renk} stroke={KONTUR} strokeWidth={2.8} strokeLinejoin="round" />
        <path d="M24 -550 C10 -548 -14 -546 -34 -536 M30 -542 C14 -540 -10 -538 -30 -528 M33 -534 C20 -532 0 -531 -14 -527" stroke={ac} strokeWidth={2.2} fill="none" strokeLinecap="round" />
        <path d="M27 -553 C29 -544 30 -534 28 -524" stroke={ton(renk, 0.7)} strokeWidth={2} fill="none" />
      </g>
    );
  if (tur === 'uzun')
    return (
      <g>
        {/* ortadan ayrılmış, yanlardan omuza dökülen uzun saç (ön parça) */}
        <path d="M-43 -470 C-48 -520 -34 -552 2 -554 C38 -552 50 -520 43 -470 C40 -492 34 -512 22 -522 C14 -516 6 -526 2 -534 C-2 -526 -12 -516 -22 -522 C-34 -512 -40 -492 -43 -470 Z" fill={renk} stroke={KONTUR} strokeWidth={2.8} strokeLinejoin="round" />
        <path d="M-18 -540 C-26 -530 -32 -514 -36 -496 M18 -540 C26 -530 32 -514 36 -496" stroke={ac} strokeWidth={2.2} fill="none" strokeLinecap="round" />
        <path d="M-44 -476 C-46 -450 -50 -420 -46 -398 M44 -476 C46 -450 50 -420 46 -398" stroke={renk} strokeWidth={9} fill="none" strokeLinecap="round" />
      </g>
    );
  if (tur === 'yana')
    return (
      <g>
        <path d="M-41 -496 C-46 -530 -30 -556 2 -556 C30 -556 46 -536 41 -500 C38 -512 34 -520 26 -524 C10 -522 -10 -530 -24 -520 C-32 -514 -38 -504 -41 -496 Z" fill={renk} stroke={KONTUR} strokeWidth={2.8} strokeLinejoin="round" />
        <path d="M-24 -540 C-6 -548 14 -548 30 -536 M-14 -530 C2 -536 16 -534 26 -528" stroke={ac} strokeWidth={2.6} fill="none" />
      </g>
    );
  // dalgalı
  return (
    <g>
      <path d="M-42 -494 C-50 -520 -44 -548 -16 -556 C10 -566 40 -552 44 -522 C46 -508 42 -500 41 -494 C36 -506 30 -514 22 -514 C14 -524 2 -518 -6 -524 C-16 -516 -28 -518 -32 -508 C-36 -504 -40 -498 -42 -494 Z" fill={renk} stroke={KONTUR} strokeWidth={2.8} strokeLinejoin="round" />
      <path d="M-26 -540 q10 -8 20 -2 M2 -548 q12 -6 22 4 M-34 -522 q6 -6 14 -4" stroke={ac} strokeWidth={2.4} fill="none" />
    </g>
  );
};

const Sapka: React.FC = () => (
  <g>
    <path d="M-44 -514 C-46 -548 -30 -566 4 -566 C40 -566 56 -552 50 -526 C40 -520 -30 -518 -44 -514 Z" fill="#2c323c" stroke={KONTUR} strokeWidth={3} strokeLinejoin="round" />
    <path d="M-44 -514 L50 -526 L50 -514 L-44 -503 Z" fill="#1b1e24" stroke={KONTUR} strokeWidth={2.6} />
    <path d="M-46 -505 C-30 -492 10 -494 40 -510 L50 -514 C30 -500 -10 -496 -46 -505 Z" fill="#111317" stroke={KONTUR} strokeWidth={2.4} />
    <path d="M0 -556 l8 -6 l8 6 l-2 11 l-6 4 l-6 -4 Z" fill="#c9b26a" stroke={KONTUR} strokeWidth={2} />
    <path d="M28 -560 C40 -556 46 -548 46 -536" stroke="#4a525e" strokeWidth={3} fill="none" />
  </g>
);

// ---------- zaman çizelgesi yardımcısı ----------
// adimlar: [başlangıç sn, poz, ifade]; değişimden sonraki `gecis` karede eski pozdan yeniye yumuşak geçiş
export const cizelge = (f: number, adimlar: [number, Poz, Ifade][], gecis = 9, fps = 30) => {
  let i = 0;
  for (let k = 0; k < adimlar.length; k++) if (f >= Math.round(adimlar[k][0] * fps)) i = k;
  const onceki = adimlar[Math.max(0, i - 1)];
  const degisim = i === 0 ? 1 : (f - Math.round(adimlar[i][0] * fps)) / gecis;
  return {poz: adimlar[i][1], oncekiPoz: onceki[1], degisim, ifade: adimlar[i][2]};
};
