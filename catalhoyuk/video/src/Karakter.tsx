import React from 'react';

// Düz 2D karakter. Yerel koordinat: 220 x 460, ayaklar y=450. Yüz sağa bakar.
export const CIZGI = '#211d1a';
const SW = 4.5;

export type Kol =
  | 'dur' | 'kollar_bagli' | 'yaz' | 'defter' | 'salla' | 'diz' | 'anlat' | 'telefon' | 'gul' | 'ver' | 'isaret' | 'yumruk' | 'alin' | 'omuz' | 'fisilda' | 'masa' | 'dosya' | 'ahize'
  | 'yuz_kapat' | 'ic' | 'tepsi' | 'tut';
export type Ifade = 'normal' | 'gul' | 'saskin' | 'kizgin' | 'uzgun' | 'gurur' | 'sinsi';
export type Kiyafet = 'asker' | 'takim' | 'yelek' | 'polis' | 'sivil';
export type Bas = 'tiras' | 'kep' | 'kir_gozluk' | 'genc' | 'kivircik' | 'polis_sapka' | 'basortu';

export type KarakterProps = {
  x: number;
  y?: number; // ayakların olduğu çizgi
  olcek?: number;
  yon?: 1 | -1;
  frame: number;
  faz?: number;
  ten?: string;
  kiyafet: Kiyafet;
  renk?: string;
  kravat?: string;
  bas: Bas;
  biyik?: string | null;
  kol?: Kol;
  ifade?: Ifade;
  konusuyor?: boolean;
  oturuyor?: boolean;
  gozluk?: boolean;
  kizarma?: number; // 0..1 kızgınlıkta yüz kırmızılığı
  yuruyor?: boolean;
  ter?: boolean;
  egim?: number; // derece, ayaklar etrafında (yaslanma)
  etek?: string; // uzun etek rengi (bacakların üstüne çizilir)
  basortuRenk?: string;
  tasinan?: 'not' | 'cay'; // 'ver' / 'ic' / 'tut' pozlarında elde ne var
  gozyasi?: boolean;
  sarsil?: number; // 0..1 omuzların gülmekten titremesi
  degisim?: number; // pozun (kol/ifade) son değiştiği kare: hazırlık-esneme-oturma ile geçiş yumuşar (Ogeler.sonEsik)
};

type P = [number, number];

const KolCiz: React.FC<{n: P[]; renk: string; ten: string; el?: 'yumruk' | 'acik' | 'normal'; kalin?: number}> = ({n, renk, ten, el = 'normal', kalin = 25}) => {
  const d = 'M' + n.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join(' L');
  const h = n[n.length - 1];
  return (
    <g>
      <path d={d} stroke={CIZGI} strokeWidth={kalin + 8} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <path d={d} stroke={renk} strokeWidth={kalin} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      {el === 'acik' ? (
        <g transform={`translate(${h[0]} ${h[1]})`}>
          {[-13, -5, 3, 11].map((dx, i) => (
            <rect key={i} x={dx - 3.5} y={-29 + Math.abs(dx + 1) * 0.45} width={8} height={20} rx={4} fill={ten} stroke={CIZGI} strokeWidth={3} />
          ))}
          <rect x={14} y={-14} width={16} height={8} rx={4} fill={ten} stroke={CIZGI} strokeWidth={3} transform="rotate(-30 14 -10)" />
          <ellipse cx={0} cy={-3} rx={16} ry={14} fill={ten} stroke={CIZGI} strokeWidth={SW} />
        </g>
      ) : el === 'yumruk' ? (
        <rect x={h[0] - 15} y={h[1] - 14} width={30} height={28} rx={9} fill={ten} stroke={CIZGI} strokeWidth={SW} />
      ) : (
        <circle cx={h[0]} cy={h[1]} r={12.5} fill={ten} stroke={CIZGI} strokeWidth={SW} />
      )}
    </g>
  );
};

export const Telefon: React.FC<{x: number; y: number; aci?: number; s?: number}> = ({x, y, aci = 0, s = 1}) => (
  <g transform={`translate(${x} ${y}) rotate(${aci}) scale(${s})`}>
    <rect x={-11} y={-22} width={22} height={44} rx={5} fill="#2c2f35" stroke={CIZGI} strokeWidth={3} />
    <rect x={-7} y={-16} width={14} height={26} rx={2} fill="#7fc4e8" />
  </g>
);

export function koyu(hex: string, amt: number): string {
  const n = parseInt(hex.slice(1), 16);
  const c = (v: number) => Math.max(0, Math.min(255, v + amt));
  return '#' + ((c((n >> 16) & 255) << 16) | (c((n >> 8) & 255) << 8) | c(n & 255)).toString(16).padStart(6, '0');
}

export const Karakter: React.FC<KarakterProps> = (p) => {
  const {
    x, y = 1200, olcek = 1, yon = 1, frame, faz = 0, ten = '#d29a72', kiyafet, renk, kravat = '#2f6b4f', bas,
    biyik = null, kol = 'dur', ifade = 'normal', konusuyor = false, oturuyor = false, gozluk = false, kizarma = 0, yuruyor = false, ter = false, egim = 0,
    etek, basortuRenk = '#6b4a6e', tasinan = 'not', gozyasi = false, sarsil = 0, degisim,
  } = p;
  const t = frame + faz * 41;
  const kumas = renk ?? ({asker: '#6f7a43', takim: '#6a4b35', yelek: '#c9b48a', polis: '#2b3d5e', sivil: '#c2523b'} as const)[kiyafet];
  const pantolon = ({asker: '#5d6738', takim: '#4d3727', yelek: '#3a3f4d', polis: '#24324d', sivil: '#3f5d86'} as const)[kiyafet];

  // gövde salınımı
  let by = Math.sin(t * 0.09) * 1.6;
  let bx = 0;
  if (ifade === 'gul') {
    by = Math.sin(t * 0.9) * 3;
    bx = Math.sin(t * 0.45) * 1.5;
  }
  if (kol === 'yumruk') by += Math.max(0, Math.sin(t * 0.5)) * 4;
  if (yuruyor) by = -Math.abs(Math.sin(t * 0.36)) * 7;
  if (sarsil > 0) {
    by += Math.sin(t * 1.7) * 5 * sarsil;
    bx += Math.sin(t * 1.1) * 2 * sarsil;
  }
  const adim = yuruyor ? Math.sin(t * 0.36) * 18 : 0;
  // konuşurken baş-gövde hafif vurgu salınımı (cümle ritmi), donuk durmasın
  if (konusuyor && !yuruyor) {
    by += Math.sin(t * 0.55) * 2.2 + Math.max(0, Math.sin(t * 0.21)) * 2;
    bx += Math.sin(t * 0.27) * 1.6;
  }
  // poz geçişi: 0-3 kare çökme (hazırlık), 3-8 uzama (taşma), 8-14 oturma. Pozlar tek karede 'atlamaz'.
  let sq = 0;
  let lean = 0;
  if (degisim !== undefined && frame >= degisim && frame < degisim + 14) {
    const d = frame - degisim;
    sq = d < 3 ? -0.035 * (d / 3) : d < 8 ? -0.035 + 0.065 * ((d - 3) / 5) : 0.03 * (1 - (d - 8) / 6);
    lean = Math.sin((d / 14) * Math.PI) * 2.2;
  }

  const kirp = ifade !== 'gul' && t % 103 < 3;

  // ---- kollar ----
  const oOn: P = [128, 172];
  const oArka: P = [88, 172];
  const sOtur = oturuyor;
  let on: P[] = sOtur ? [oOn, [150, 232], [176, 290]] : [oOn, [138, 234], [134, 294]];
  let arka: P[] = sOtur ? [oArka, [104, 236], [150, 292]] : [oArka, [82, 234], [86, 292]];
  let onEl: 'normal' | 'acik' | 'yumruk' = 'normal';
  let arkaEl: 'normal' | 'acik' | 'yumruk' = 'normal';
  let telefon: {x: number; y: number; aci: number} | null = null;
  let notKagit: P | null = null;
  let dosya = false;
  let defter: 'tut' | 'yaz' | null = null;
  let cay: P | null = null;
  let tepsi = false;
  const sall = Math.sin(t * 0.32);
  switch (kol) {
    case 'yuz_kapat':
      on = [oOn, [176, 206], [150, 108]];
      arka = [oArka, [116, 212], [126, 104]];
      onEl = 'acik';
      arkaEl = 'acik';
      break;
    case 'ic':
      on = [oOn, [178, 206], [162, 140]];
      cay = [170, 128];
      break;
    case 'tut':
      on = [oOn, [160, 236], [190, 222]];
      cay = [196, 206];
      break;
    case 'tepsi':
      on = [oOn, [170, 224], [214, 226]];
      arka = [oArka, [126, 230], [170, 228]];
      tepsi = true;
      break;
    case 'kollar_bagli':
      on = [oOn, [150, 236], [96, 232]];
      arka = [oArka, [118, 238], [150, 226]];
      break;
    case 'defter':
      arka = [oArka, [96, 236], [136, 238]];
      on = [oOn, [150, 238], [158, 250]];
      defter = 'tut';
      break;
    case 'yaz':
      arka = [oArka, [96, 236], [136, 236]];
      on = [oOn, [168, 222], [162 + Math.sin(t * 0.9) * 8, 214 + Math.cos(t * 1.3) * 4]];
      defter = 'yaz';
      break;
    case 'salla':
      on = [oOn, [176, 150], [184 + Math.sin(t * 0.5) * 18, 70]];
      onEl = 'acik';
      break;
    case 'diz':
      on = [oOn, [158, 236], [190, 286]];
      arka = [oArka, [116, 238], [160, 290]];
      break;
    case 'anlat':
      on = [oOn, [176, 212], [204 + sall * 6, 168 + Math.cos(t * 0.32) * 8]];
      onEl = 'acik';
      break;
    case 'telefon':
      arka = [oArka, [52, 190], [70, 112]];
      telefon = {x: 74, y: 104, aci: -12};
      break;
    case 'ahize':
      arka = [oArka, [60, 196], [74, 118]];
      telefon = {x: 76, y: 106, aci: -10};
      on = sOtur ? [oOn, [160, 236], [196, 262]] : on;
      break;
    case 'gul':
      on = [oOn, [160, 222], [140, 262]];
      arka = [oArka, [80, 230], [104, 266]];
      break;
    case 'ver':
      on = [oOn, [182, 210], [226, 206]];
      if (tasinan === 'cay') cay = [232, 190];
      else notKagit = [232, 196];
      break;
    case 'isaret':
      on = [oOn, [180, 186], [226, 160]];
      break;
    case 'yumruk':
      on = [oOn, [182, 196], [196, 150 - Math.max(0, Math.sin(t * 0.5)) * 30]];
      onEl = 'yumruk';
      break;
    case 'alin':
      on = [oOn, [178, 170], [150, 66]];
      onEl = 'acik';
      break;
    case 'omuz':
      on = [oOn, [168, 230], [210, 214]];
      arka = [oArka, [52, 230], [20, 214]];
      onEl = 'acik';
      arkaEl = 'acik';
      by -= 4;
      break;
    case 'fisilda':
      on = [oOn, [176, 178], [168, 128]];
      onEl = 'acik';
      break;
    case 'masa':
      on = [oOn, [168, 250], [214, 280]];
      arka = [oArka, [130, 252], [186, 282]];
      break;
    case 'dosya':
      on = [oOn, [158, 230], [176, 262]];
      arka = [oArka, [92, 236], [132, 262]];
      dosya = true;
      break;
  }

  // ---- bacaklar ----
  const bacaklar = oturuyor ? (
    <g>
      {[0, 1].map((i) => {
        const dx = i * 30;
        return (
          <g key={i}>
            <path d={`M${78 + dx} 282 L${168 + dx * 0.4} 300 L${170 + dx * 0.4} 330 L${74 + dx} 322 Z`} fill={koyu(pantolon, i ? 0 : -10)} stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
            <rect x={150 + dx * 0.4} y={306} width={28} height={136} rx={7} fill={koyu(pantolon, i ? 0 : -10)} stroke={CIZGI} strokeWidth={SW} />
            <path d={`M${146 + dx * 0.4} 452 Q${150 + dx * 0.4} 432 ${172 + dx * 0.4} 432 L${194 + dx * 0.4} 436 Q${206 + dx * 0.4} 444 ${200 + dx * 0.4} 454 Z`} fill="#221e1b" stroke={CIZGI} strokeWidth={3} />
          </g>
        );
      })}
    </g>
  ) : (
    <g>
      {[0, 1].map((i) => (
        <g key={i} transform={`rotate(${(i ? adim : -adim) * 0.9} ${91 + i * 36} 288)`}>
          <rect x={76 + i * 36} y={284} width={30} height={158} rx={7} fill={koyu(pantolon, i ? 0 : -10)} stroke={CIZGI} strokeWidth={SW} />
          <path d={`M${72 + i * 36} 452 Q${76 + i * 36} 432 ${98 + i * 36} 432 L${120 + i * 36} 436 Q${132 + i * 36} 444 ${126 + i * 36} 454 Z`} fill="#221e1b" stroke={CIZGI} strokeWidth={3} />
        </g>
      ))}
    </g>
  );

  // ---- yüz ----
  const yuzRenk = kizarma > 0 ? karistir(ten, '#e0473a', kizarma * 0.55) : ten;
  const gozRy = kirp ? 1.5 : ifade === 'saskin' ? 17 : 13.5;
  const gozler =
    ifade === 'gul' ? (
      <path d="M106 86 Q117 74 128 86 M132 86 Q143 74 154 86" stroke={CIZGI} strokeWidth={5} fill="none" strokeLinecap="round" />
    ) : (
      <g>
        <ellipse cx={117} cy={86} rx={11.5} ry={gozRy} fill="#fff" stroke={CIZGI} strokeWidth={3.2} />
        <ellipse cx={141} cy={86} rx={11.5} ry={gozRy} fill="#fff" stroke={CIZGI} strokeWidth={3.2} />
        {!kirp && (
          <g fill="#121212">
            <circle cx={121 + (ifade === 'sinsi' ? 2 : 0)} cy={ifade === 'uzgun' ? 92 : 89} r={ifade === 'saskin' ? 3.6 : 5.6} />
            <circle cx={145 + (ifade === 'sinsi' ? 2 : 0)} cy={ifade === 'uzgun' ? 92 : 89} r={ifade === 'saskin' ? 3.6 : 5.6} />
          </g>
        )}
        {(ifade === 'sinsi' || ifade === 'gurur') && !kirp && (
          <path d="M104 84 Q117 70 130 84 Z M128 84 Q141 70 154 84 Z" fill={yuzRenk} stroke={CIZGI} strokeWidth={3} strokeLinejoin="round" />
        )}
      </g>
    );
  const kas =
    ifade === 'kizgin'
      ? 'M104 66 L128 76 M134 76 L156 64'
      : ifade === 'uzgun'
        ? 'M104 74 L126 66 M136 66 L156 74'
        : ifade === 'saskin'
          ? 'M104 58 Q116 50 128 58 M134 58 Q146 50 156 58'
          : 'M106 68 Q117 62 128 67 M134 67 Q145 62 154 68';
  let agiz: React.ReactNode;
  const flap = konusuyor ? (Math.sin(t * 1.15) > -0.2 ? 1 : 0.25) : 0;
  if (konusuyor) {
    agiz = <ellipse cx={144} cy={146} rx={10} ry={2 + 7 * flap} fill="#5a211b" stroke={CIZGI} strokeWidth={3} />;
  } else if (ifade === 'gul') {
    agiz = (
      <g>
        <path d="M118 136 Q144 132 166 136 Q160 168 140 168 Q122 166 118 136 Z" fill="#5a211b" stroke={CIZGI} strokeWidth={3.5} strokeLinejoin="round" />
        <path d="M122 138 L162 138 L160 146 L124 146 Z" fill="#fff" />
      </g>
    );
  } else if (ifade === 'saskin') {
    agiz = <ellipse cx={144} cy={150} rx={9} ry={11} fill="#5a211b" stroke={CIZGI} strokeWidth={3} />;
  } else if (ifade === 'kizgin') {
    agiz = <path d="M128 152 L160 150" stroke={CIZGI} strokeWidth={5} strokeLinecap="round" />;
  } else if (ifade === 'uzgun') {
    agiz = <path d="M128 154 Q144 142 160 154" stroke={CIZGI} strokeWidth={4} fill="none" strokeLinecap="round" />;
  } else {
    agiz = <path d="M128 144 Q144 154 160 144" stroke={CIZGI} strokeWidth={4} fill="none" strokeLinecap="round" />;
  }

  const kafa = (
    <g>
      {/* kulak */}
      <ellipse cx={70} cy={100} rx={10} ry={14} fill={yuzRenk} stroke={CIZGI} strokeWidth={SW} />
      <path d="M68 94 Q74 100 68 106" stroke={CIZGI} strokeWidth={2.5} fill="none" />
      {/* kafa: yuvarlatılmış kutu */}
      <path d="M72 70 Q72 30 116 30 Q160 30 162 74 L162 118 Q160 160 120 162 Q78 160 74 124 Z" fill={yuzRenk} stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
      {bas === 'tiras' && <path d="M74 74 Q74 32 116 32 Q158 32 160 70 Q140 52 116 52 Q90 52 76 80 Z" fill="#2b2420" opacity={0.28} />}
      {bas === 'kep' && (
        <g>
          <path d="M70 76 Q68 26 116 24 Q164 24 164 66 L164 74 Q120 62 70 76 Z" fill="#59643a" stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
          <path d="M142 66 Q180 62 196 74 Q170 80 142 76 Z" fill="#4a5430" stroke={CIZGI} strokeWidth={3.5} strokeLinejoin="round" />
          <circle cx={112} cy={46} r={7} fill="#c9a33c" stroke={CIZGI} strokeWidth={2.5} />
        </g>
      )}
      {bas === 'kir_gozluk' && (
        <g>
          <path d="M72 108 Q66 70 82 56 Q90 64 88 100 Z" fill="#d9d6cf" stroke={CIZGI} strokeWidth={3.5} strokeLinejoin="round" />
          <path d="M98 34 Q116 26 134 32" stroke="#bdbab2" strokeWidth={4} fill="none" strokeLinecap="round" />
        </g>
      )}
      {bas === 'kivircik' && (
        <g fill="#231c18" stroke={CIZGI} strokeWidth={3}>
          {[[78, 70], [92, 44], [114, 34], [138, 36], [156, 52], [80, 96], [100, 30], [126, 26]].map(([cx, cy], i) => (
            <circle key={i} cx={cx} cy={cy} r={i > 5 ? 17 : 19} />
          ))}
          <path d="M70 70 Q74 40 114 40 Q150 40 160 60 L150 64 Q120 50 90 64 Q78 74 76 100 Z" stroke="none" />
        </g>
      )}
      {bas === 'polis_sapka' && (
        <g>
          <path d="M64 70 Q60 22 116 18 Q170 16 168 64 Z" fill="#f2f2ee" stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
          <rect x={66} y={56} width={102} height={18} fill="#24324d" stroke={CIZGI} strokeWidth={3.5} />
          <path d="M140 72 Q180 70 196 82 Q170 88 140 82 Z" fill="#1b2438" stroke={CIZGI} strokeWidth={3.5} strokeLinejoin="round" />
          <circle cx={118} cy={44} r={10} fill="#d8b23d" stroke={CIZGI} strokeWidth={2.5} />
        </g>
      )}
      {bas === 'genc' && (
        <path d="M70 92 Q60 30 112 22 Q158 18 166 56 Q150 44 126 48 Q120 36 104 48 Q84 52 80 96 Z" fill="#26201c" stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
      )}
      {gozler}
      {gozluk && (
        <g fill="none" stroke="#3a2a1e" strokeWidth={4}>
          <circle cx={117} cy={87} r={17} />
          <circle cx={143} cy={87} r={17} />
          <path d="M134 86 L126 86 M100 84 L76 92" />
        </g>
      )}
      <path d={kas} stroke="#2b221d" strokeWidth={5.5} fill="none" strokeLinecap="round" />
      {/* burun */}
      <path d="M150 92 Q182 98 180 118 Q178 132 156 128" fill={koyu(yuzRenk, -18)} stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
      {agiz}
      {biyik && <path d="M124 134 Q134 122 152 128 Q170 122 180 134 Q170 146 154 139 Q144 146 134 139 Q126 144 124 134 Z" fill={biyik} stroke={CIZGI} strokeWidth={2.5} />}
      {kizarma > 0.6 && (
        <g stroke="#f4f4f4" strokeWidth={5} strokeLinecap="round" opacity={kizarma}>
          {[0, 1, 2].map((i) => {
            const u = ((t * 0.06 + i / 3) % 1);
            return <line key={i} x1={52 - u * 30} y1={92 - u * 40} x2={44 - u * 30} y2={80 - u * 40} opacity={1 - u} />;
          })}
        </g>
      )}
    </g>
  );

  // ---- gövde ----
  const govde = (
    <g>
      <rect x={100} y={140} width={30} height={34} fill={yuzRenk} stroke={CIZGI} strokeWidth={SW} />
      <path d="M68 164 Q112 148 156 164 Q170 226 164 300 L66 300 Q58 226 68 164 Z" fill={kumas} stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
      {kiyafet === 'asker' && (
        <g>
          {[
            [86, 196, 14, 9], [132, 214, 16, 10], [100, 252, 18, 9], [146, 270, 12, 8], [80, 282, 12, 7], [118, 184, 10, 6],
          ].map(([cx, cy, rx, ry], i) => (
            <ellipse key={i} cx={cx} cy={cy} rx={rx} ry={ry} fill={i % 2 ? '#4f5a2c' : '#8a8955'} opacity={0.85} transform={`rotate(${i * 27} ${cx} ${cy})`} />
          ))}
          <path d="M96 160 L114 182 L132 160" fill="none" stroke={CIZGI} strokeWidth={3.5} strokeLinejoin="round" />
          <rect x={126} y={200} width={26} height={22} rx={3} fill="none" stroke={koyu(kumas, -35)} strokeWidth={3} />
          <path d="M70 296 L162 296" stroke="#3b3424" strokeWidth={8} />
        </g>
      )}
      {kiyafet === 'takim' && (
        <g>
          <path d="M98 158 L116 230 L134 158 Z" fill="#f2efe6" stroke={CIZGI} strokeWidth={3} strokeLinejoin="round" />
          <path d="M110 170 L122 170 L126 236 L116 250 L106 236 Z" fill={kravat} stroke={CIZGI} strokeWidth={3} strokeLinejoin="round" />
          <path d="M96 158 L112 232 L84 190 Z M136 158 L120 232 L148 190 Z" fill={koyu(kumas, -16)} stroke={CIZGI} strokeWidth={3} strokeLinejoin="round" />
        </g>
      )}
      {kiyafet === 'polis' && (
        <g>
          <path d="M98 158 L116 178 L134 158" fill="#e9edf2" stroke={CIZGI} strokeWidth={3} />
          <path d="M74 186 Q112 172 152 186 L156 296 L72 296 Z" fill="#e6cf3e" stroke={CIZGI} strokeWidth={3.5} strokeLinejoin="round" />
          <rect x={74} y={238} width={82} height={12} fill="#d9dde2" stroke={CIZGI} strokeWidth={2} />
          <rect x={74} y={268} width={82} height={12} fill="#d9dde2" stroke={CIZGI} strokeWidth={2} />
          <text x={115} y={226} transform={yon === -1 ? 'translate(230 0) scale(-1 1)' : undefined} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={17} fill="#24324d">POLİS</text>
          <path d="M70 296 L162 296" stroke="#1d1d1d" strokeWidth={8} />
        </g>
      )}
      {kiyafet === 'sivil' && (
        <g>
          <path d="M98 158 L116 176 L134 158" fill="#efe9dc" stroke={CIZGI} strokeWidth={3} />
          <line x1={116} y1={176} x2={116} y2={298} stroke={koyu(kumas, -40)} strokeWidth={4} />
          <path d="M84 168 L96 158 M148 168 L136 158" stroke={CIZGI} strokeWidth={3} />
          <rect x={126} y={236} width={24} height={30} rx={4} fill="none" stroke={koyu(kumas, -35)} strokeWidth={3} />
        </g>
      )}
      {kiyafet === 'yelek' && (
        <g>
          <path d="M100 158 L116 210 L132 158" fill="#f6f2e8" stroke={CIZGI} strokeWidth={3} />
          <circle cx={116} cy={226} r={3.5} fill={CIZGI} />
          <circle cx={116} cy={250} r={3.5} fill={CIZGI} />
        </g>
      )}
    </g>
  );

  const telefonCiz = telefon && <Telefon x={telefon.x} y={telefon.y} aci={telefon.aci} />;

  // uzun etek: ayakta yamuk, otururken dizlere kadar örten parça
  const etekCiz = etek ? (
    oturuyor ? (
      <path d="M62 262 L180 290 L196 300 L194 380 L150 384 L148 322 L60 318 Z" fill={etek} stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
    ) : (
      <path d={`M64 262 L156 262 L176 ${440 + adim * 0.2} L44 ${440 - adim * 0.2} Z`} fill={etek} stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
    )
  ) : null;

  const cayCiz = (c: P) => (
    <g transform={`translate(${c[0]} ${c[1]})`}>
      <path d="M-11 -26 L11 -26 Q7 -12 11 0 Q12 10 6 14 L-6 14 Q-12 10 -11 0 Q-7 -12 -11 -26 Z" fill="#b3471f" fillOpacity={0.85} stroke={CIZGI} strokeWidth={3} />
      <path d="M-9 -18 L9 -18" stroke="#fff" strokeWidth={2} opacity={0.5} />
      <ellipse cx={0} cy={17} rx={20} ry={5} fill="#f4f1ea" stroke={CIZGI} strokeWidth={2.5} />
    </g>
  );

  const icerik = (
    <g transform={`translate(${bx} 0)`}>
      {bacaklar}
      {etekCiz}
      <g transform={`translate(0 ${by})`}>
        {sac_arka(bas, basortuRenk)}
        {kol !== 'telefon' && kol !== 'ahize' && kol !== 'yuz_kapat' && <KolCiz n={arka} renk={koyu(kumas, -20)} ten={ten} el={arkaEl} />}
        {govde}
        {kafa}
        {bas === 'basortu' && (
          <path d="M66 96 Q62 34 116 28 Q166 30 166 82 Q146 50 116 52 Q86 54 74 104 Z" fill={koyu(basortuRenk, 14)} stroke={CIZGI} strokeWidth={SW} strokeLinejoin="round" />
        )}
        {gozyasi && [0, 1].map((i) => {
          const u = ((t * 0.05 + i * 0.5) % 1);
          return <path key={i} d={`M${120 + i * 24} ${100 + u * 50} q 6 10 0 15 q -6 -5 0 -15 Z`} fill="#8fd0f5" stroke={CIZGI} strokeWidth={2} opacity={1 - u} />;
        })}
        {kol === 'yuz_kapat' && <KolCiz n={arka} renk={koyu(kumas, -20)} ten={ten} el={arkaEl} />}
        {tepsi && (
          <g>
            <ellipse cx={192} cy={230} rx={62} ry={12} fill="#c9ccd1" stroke={CIZGI} strokeWidth={3.5} />
            {cayCiz([172, 212])}
            {cayCiz([210, 212])}
          </g>
        )}
        {cay && kol !== 'ic' && cayCiz(cay)}
        {(kol === 'telefon' || kol === 'ahize') && (
          <g>
            {telefonCiz}
            <KolCiz n={arka} renk={koyu(kumas, -20)} ten={ten} />
          </g>
        )}
        {dosya && (
          <g transform="rotate(-8 170 250)">
            <rect x={130} y={220} width={78} height={96} rx={4} fill="#d7b46a" stroke={CIZGI} strokeWidth={3.5} />
            <rect x={138} y={230} width={62} height={10} fill="#f4ecd8" />
          </g>
        )}
        {defter && (
          <g transform="rotate(-10 150 236)">
            <rect x={118} y={196} width={64} height={84} rx={4} fill="#fbf8ef" stroke={CIZGI} strokeWidth={3.5} />
            <rect x={118} y={196} width={64} height={14} fill="#c94132" stroke={CIZGI} strokeWidth={3} />
            {[0, 1, 2, 3].map((i) => <line key={i} x1={126} y1={222 + i * 13} x2={174 - (i % 2) * 10} y2={222 + i * 13} stroke="#9aa" strokeWidth={2.5} />)}
          </g>
        )}
        {defter === 'yaz' && <line x1={on[2][0] - 4} y1={on[2][1] - 2} x2={on[2][0] - 24} y2={on[2][1] + 18} stroke="#2a2a2a" strokeWidth={5} strokeLinecap="round" />}
        <KolCiz n={on} renk={kumas} ten={ten} el={onEl} />
        {cay && kol === 'ic' && cayCiz(cay)}
        {ter && <path d={`M60 ${70 + ((t * 2) % 40)} q 8 14 0 20 q -8 -6 0 -20 Z`} fill="#8fd0f5" stroke={CIZGI} strokeWidth={2} />}
        {notKagit && (
          <g transform={`translate(${notKagit[0]} ${notKagit[1]}) rotate(-6)`}>
            <rect x={-6} y={-40} width={92} height={56} rx={4} fill="#fbf6e6" stroke={CIZGI} strokeWidth={3} />
            <text x={40} y={-18} textAnchor="middle" fontSize={15} fontWeight={800} fontFamily="Arial" fill="#2a2a2a">BAŞKAN</text>
            <text x={40} y={4} textAnchor="middle" fontSize={13} fontWeight={700} fontFamily="Arial" fill="#3060a0">05XX XXX</text>
          </g>
        )}
      </g>
    </g>
  );

  const w = 220 * olcek;
  const h = 460 * olcek;
  return (
    <div style={{position: 'absolute', left: x - w / 2, top: y - h, width: w, height: h, transform: (egim || lean ? `rotate(${egim + lean * yon}deg) ` : '') + (sq ? `scale(${1 - sq * 0.5}, ${1 + sq}) ` : '') + (yon === -1 ? 'scaleX(-1)' : '') || undefined, transformOrigin: '50% 97%'}}>
      <svg viewBox="0 0 220 460" width={w} height={h} style={{overflow: 'visible'}}>
        {icerik}
      </svg>
    </div>
  );
};

/** Başın arkasında kalan saç/örtü parçası (gövdeden önce çizilir). */
function sac_arka(bas: Bas, basortuRenk: string): React.ReactNode {
  if (bas !== 'basortu') return null;
  return (
    <path
      d="M58 100 Q52 26 116 22 Q176 24 172 100 Q170 158 140 178 L96 182 Q60 164 58 100 Z"
      fill={basortuRenk}
      stroke={CIZGI}
      strokeWidth={SW}
      strokeLinejoin="round"
    />
  );
}

function karistir(a: string, b: string, u: number): string {
  const pa = parseInt(a.slice(1), 16);
  const pb = parseInt(b.slice(1), 16);
  const c = (s: number) => Math.round(((pa >> s) & 255) * (1 - u) + ((pb >> s) & 255) * u);
  return '#' + ((c(16) << 16) | (c(8) << 8) | c(0)).toString(16).padStart(6, '0');
}
