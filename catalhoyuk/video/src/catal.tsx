// Çatalhöyük mekânları (yatay, düz renk + kalın kontur; Insan ile aynı çizgi dili).
// EvIc: kapısız ev içi, dünya 2400 geniş, zemin EV_AYAK = 1000. Tavandaki delik DELIK_X1..DELIK_X2, merdiven, fırın, boynuzlar, duvar resimleri.
// Damlar: yan yana yapışık damlar, dünya 3600 geniş, dam üstü DAM_AYAK = 1000. Ana delik DAM_DELIK_X. Uzakta bataklık + Hasan Dağı.
import React from 'react';
import {CIZGI} from './Karakter';

export const EV_AYAK = 1000;
export const DELIK_X1 = 1470;
export const DELIK_X2 = 1650;
export const MERDIVEN_X = 1560;
export const FIRIN_X = 1840;

export const DAM_AYAK = 1000;
export const DAM_DELIK_X = 1000;
export const DAG_X = 3050;

const sin = Math.sin;

// ---------- ortak küçük öğeler ----------
export const Ates: React.FC<{frame: number; x: number; y: number; s?: number}> = ({frame: f, x, y, s = 1}) => {
  const t = f * 0.35;
  const dil = (dx: number, h: number, k: number, renk: string) => {
    const hh = h * (0.85 + 0.15 * sin(t * 1.3 + k));
    const sw = sin(t + k) * 6;
    return <path d={`M${dx - 16} 0 C${dx - 18} ${-hh * 0.5} ${dx + sw - 4} ${-hh * 0.7} ${dx + sw} ${-hh} C${dx + sw + 6} ${-hh * 0.6} ${dx + 18} ${-hh * 0.4} ${dx + 16} 0 Z`} fill={renk} />;
  };
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={-20} rx={70 + sin(t) * 4} ry={44} fill="#ffb347" opacity={0.25} />
      {dil(-18, 52, 0, '#e8571f')}
      {dil(14, 64, 2, '#e8571f')}
      {dil(-2, 80, 4, '#f08a24')}
      {dil(-8, 44, 1, '#ffd34d')}
      {dil(10, 50, 3, '#ffd34d')}
      <rect x={-34} y={-6} width={68} height={12} rx={6} fill="#5a3a22" stroke={CIZGI} strokeWidth={3} transform="rotate(-8)" />
      <rect x={-30} y={-4} width={62} height={11} rx={5} fill="#6b4529" stroke={CIZGI} strokeWidth={3} transform="rotate(10)" />
    </g>
  );
};

export const Keci: React.FC<{frame: number; x: number; y: number; s?: number; yon?: 1 | -1; renk?: string; tohum?: number}> = ({frame: f, x, y, s = 1, yon = 1, renk = '#8a6a4a', tohum = 0}) => {
  const bas = sin((f + tohum * 17) * 0.09) * 4 - (((f + tohum * 31) % 150) < 40 ? 16 : 0); // ara sıra yere eğilir
  return (
    <g transform={`translate(${x} ${y}) scale(${s * yon} ${s})`}>
      <ellipse cx={0} cy={2} rx={58} ry={8} fill="rgba(30,30,20,0.25)" />
      {[-34, -18, 20, 36].map((lx, i) => <rect key={i} x={lx - 5} y={-48} width={10} height={48} rx={4} fill={i % 2 ? '#5e4630' : '#6e5238'} stroke={CIZGI} strokeWidth={3} />)}
      <path d="M-50 -60 C-54 -92 -20 -100 20 -96 C44 -94 52 -78 50 -58 C48 -44 -44 -40 -50 -60 Z" fill={renk} stroke={CIZGI} strokeWidth={3.4} />
      <path d="M-46 -66 q10 -8 20 -2 M-10 -88 q10 -6 18 0" stroke="#5e4630" strokeWidth={2.4} fill="none" />
      <path d="M-50 -76 l-12 -6 l4 12 Z" fill={renk} stroke={CIZGI} strokeWidth={2.6} />
      <g transform={`rotate(${bas} 44 -80)`}>
        <path d="M40 -84 C44 -110 70 -118 82 -100 C90 -88 84 -76 70 -72 C58 -70 44 -72 40 -84 Z" fill={renk} stroke={CIZGI} strokeWidth={3.2} />
        <path d="M56 -112 C48 -132 30 -136 22 -128 C34 -126 44 -118 50 -104 Z" fill="#cbbd9e" stroke={CIZGI} strokeWidth={2.6} />
        <path d="M78 -76 l2 16 l-8 -2 Z" fill="#d9cdb4" stroke={CIZGI} strokeWidth={2} />
        <circle cx={68} cy={-96} r={3.6} fill={CIZGI} />
        <path d="M50 -96 l-14 -6 l4 10 Z" fill={renk} stroke={CIZGI} strokeWidth={2.4} />
      </g>
    </g>
  );
};

const Sepet: React.FC<{x: number; y: number; s?: number; renk?: string}> = ({x, y, s = 1, renk = '#c49a5a'}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M-50 -70 L50 -70 L40 0 L-40 0 Z" fill={renk} stroke={CIZGI} strokeWidth={4} strokeLinejoin="round" />
    {[-56, -42, -28, -14].map((yy) => <path key={yy} d={`M${-48 + (yy + 70) * 0.14} ${yy} L${48 - (yy + 70) * 0.14} ${yy}`} stroke="#8f6a38" strokeWidth={3} />)}
    {[-30, -10, 10, 30].map((xx) => <path key={xx} d={`M${xx} -70 L${xx * 0.8} 0`} stroke="#8f6a38" strokeWidth={2.4} />)}
    <ellipse cx={0} cy={-70} rx={50} ry={8} fill="#a77d43" stroke={CIZGI} strokeWidth={4} />
  </g>
);

const Kup: React.FC<{x: number; y: number; s?: number; renk?: string}> = ({x, y, s = 1, renk = '#b5643c'}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M-26 -96 L26 -96 L30 -84 C58 -70 60 -20 34 0 L-34 0 C-60 -20 -58 -70 -30 -84 Z" fill={renk} stroke={CIZGI} strokeWidth={4} strokeLinejoin="round" />
    <path d="M30 -78 C50 -60 50 -24 30 -6 L20 -6 C38 -24 38 -60 22 -78 Z" fill="rgba(0,0,0,0.18)" />
    <path d="M-40 -50 q40 10 80 0" stroke="#e7c49a" strokeWidth={4} fill="none" strokeDasharray="10 8" />
  </g>
);

// Boğa başı (sıvalı baş + gerçek boynuz) duvara gömülü
export const BogaBasi: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={6} rx={78} ry={18} fill="rgba(80,60,40,0.18)" />
    {/* boynuzlar */}
    <path d="M-40 -40 C-90 -50 -130 -90 -128 -150 C-112 -118 -84 -84 -34 -70 Z" fill="#efe4c8" stroke={CIZGI} strokeWidth={4.5} strokeLinejoin="round" />
    <path d="M40 -40 C90 -50 130 -90 128 -150 C112 -118 84 -84 34 -70 Z" fill="#d9cdb0" stroke={CIZGI} strokeWidth={4.5} strokeLinejoin="round" />
    <path d="M-122 -140 l-6 -10 M122 -140 l6 -10" stroke="#5a4a3a" strokeWidth={8} strokeLinecap="round" />
    {/* sıvalı baş */}
    <path d="M-46 -76 C-50 -30 -38 10 -20 32 C-10 42 10 42 20 32 C38 10 50 -30 46 -76 C30 -88 -30 -88 -46 -76 Z" fill="#f4ecdc" stroke={CIZGI} strokeWidth={4.5} />
    <path d="M18 -80 C34 -40 30 10 12 36 L24 30 C40 8 48 -40 44 -76 Z" fill="#ddd2bc" />
    {/* kırmızı aşı boyası şerit */}
    <path d="M-40 -50 C-20 -40 20 -40 40 -50 L38 -36 C18 -28 -18 -28 -38 -36 Z" fill="#b5432f" opacity={0.85} />
    <circle cx={-18} cy={-14} r={5} fill="#8a7a66" />
    <circle cx={18} cy={-14} r={5} fill="#8a7a66" />
  </g>
);

// ---------- EV İÇİ ----------
export const EvIc: React.FC<{frame: number; atesYanik?: number}> = ({frame: f, atesYanik = 1}) => {
  const ZW = 2400;
  return (
    <svg width={ZW} height={1600} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
      <defs>
        <linearGradient id="ev-isik" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#fff6d8" stopOpacity={0.55} />
          <stop offset="1" stopColor="#fff6d8" stopOpacity={0} />
        </linearGradient>
        <linearGradient id="ev-duvar" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#d9ccb4" />
          <stop offset="0.25" stopColor="#efe5d1" />
          <stop offset="1" stopColor="#e6d9c0" />
        </linearGradient>
        <radialGradient id="ev-firin-isik" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#ffb04a" stopOpacity={0.45} />
          <stop offset="1" stopColor="#ffb04a" stopOpacity={0} />
        </radialGradient>
      </defs>
      {/* taşma payı: kenarlar */}
      <rect x={-900} y={-500} width={ZW + 1800} height={2400} fill="#cdbfa5" />
      {/* duvar */}
      <rect x={-900} y={200} width={ZW + 1800} height={EV_AYAK - 200} fill="url(#ev-duvar)" />
      {/* sıva lekeleri */}
      {Array.from({length: 26}, (_, i) => (
        <ellipse key={i} cx={(i * 211) % (ZW + 600) - 300} cy={260 + ((i * 137) % 680)} rx={60 + (i % 4) * 20} ry={18 + (i % 3) * 8} fill="#d8cab0" opacity={0.35} />
      ))}
      {/* ahşap dikmeler */}
      {[-300, 140, 1160, 2290, 2700].map((x) => (
        <g key={x}>
          <rect x={x} y={200} width={54} height={EV_AYAK - 200} fill="#7a5233" stroke={CIZGI} strokeWidth={4} />
          <rect x={x + 34} y={200} width={20} height={EV_AYAK - 200} fill="#5f3f26" />
          <path d={`M${x + 12} 300 q6 40 0 80 M${x + 20} 560 q-6 50 0 100`} stroke="#5a3a22" strokeWidth={3} fill="none" />
        </g>
      ))}
      {/* tavan: kirişler + kamış */}
      <rect x={-900} y={-500} width={ZW + 1800} height={710} fill="#5c4029" />
      {Array.from({length: 60}, (_, i) => <path key={i} d={`M${-900 + i * 70} 120 l40 70`} stroke="#4a321f" strokeWidth={4} />)}
      {Array.from({length: 9}, (_, i) => (
        <g key={`k${i}`}>
          <rect x={-900} y={140 + (i % 2) * 6} width={ZW + 1800} height={0} />
        </g>
      ))}
      <rect x={-900} y={176} width={ZW + 1800} height={34} fill="#7a5233" stroke={CIZGI} strokeWidth={4} />
      <rect x={-900} y={96} width={ZW + 1800} height={26} fill="#6b4529" stroke={CIZGI} strokeWidth={4} />
      {Array.from({length: 22}, (_, i) => <circle key={`kc${i}`} cx={-860 + i * 200} cy={193} r={10} fill="#5f3f26" stroke={CIZGI} strokeWidth={3} />)}
      {/* tavandaki delik: gökyüzü */}
      <rect x={DELIK_X1} y={-500} width={DELIK_X2 - DELIK_X1} height={710} fill="#bfe0f0" stroke={CIZGI} strokeWidth={5} />
      <rect x={DELIK_X1} y={-500} width={DELIK_X2 - DELIK_X1} height={500} fill="#9ccbe6" />
      <ellipse cx={DELIK_X1 + 60 + sin(f * 0.01) * 20} cy={-60} rx={50} ry={16} fill="#fff" opacity={0.8} />

      {/* duvar resmi (kırmızı aşı boyası): geometrik şerit + avlanma sahnesi (boğa çevresinde koşan insanlar) */}
      <g>
        <rect x={250} y={300} width={820} height={300} fill="#f3ead8" stroke="#c9b89a" strokeWidth={3} />
        {Array.from({length: 13}, (_, i) => (
          <path key={i} d={`M${262 + i * 62} 330 l31 -22 l31 22`} stroke="#b5432f" strokeWidth={8} fill="none" strokeLinejoin="round" />
        ))}
        {/* boğa */}
        <path d="M560 470 C560 420 640 400 740 410 C800 416 830 440 826 480 C822 520 790 528 760 520 L758 560 L742 560 L736 520 L640 520 L634 560 L618 560 L612 515 C580 510 560 495 560 470 Z" fill="#b5432f" />
        <path d="M800 430 C820 400 850 396 860 380 M800 430 C824 420 850 430 866 420" stroke="#b5432f" strokeWidth={7} fill="none" strokeLinecap="round" />
        <path d="M820 440 C846 440 858 456 852 476 C840 480 826 474 820 460 Z" fill="#b5432f" />
        {/* koşan küçük insanlar (silahsız, kollar havada) */}
        {[[330, 520], [420, 500], [480, 540], [920, 510], [990, 540]].map(([x, y], i) => (
          <g key={`fi${i}`} transform={`translate(${x} ${y})`} stroke="#b5432f" strokeWidth={6} strokeLinecap="round" fill="none">
            <circle cx={0} cy={-46} r={9} fill="#b5432f" />
            <path d="M0 -36 L2 -6 M2 -6 L-12 18 M2 -6 L16 16 M0 -28 L-16 -46 M0 -28 L16 -44" />
          </g>
        ))}
        {/* el izleri */}
        {[[300, 400], [1010, 380], [960, 430]].map(([x, y], i) => (
          <g key={`el${i}`} transform={`translate(${x} ${y}) rotate(${i * 14 - 10})`} fill="#c0503a" opacity={0.9}>
            <ellipse cx={0} cy={0} rx={14} ry={17} />
            {[-12, -5, 2, 9].map((dx, k) => <rect key={k} x={dx - 2.5} y={-38 + Math.abs(dx + 2) * 0.6} width={6} height={22} rx={3} />)}
            <rect x={12} y={-12} width={6} height={16} rx={3} transform="rotate(40 15 -4)" />
          </g>
        ))}
      </g>
      {/* ikinci, küçük geometrik pano (sağ) */}
      <g>
        <rect x={2000} y={330} width={250} height={190} fill="#f3ead8" stroke="#c9b89a" strokeWidth={3} />
        {[0, 1, 2].map((r) => [0, 1, 2, 3].map((c) => (
          <rect key={`${r}${c}`} x={2020 + c * 58} y={350 + r * 56} width={40} height={40} fill={(r + c) % 2 ? '#b5432f' : '#2f2a26'} opacity={0.85} transform={`rotate(45 ${2040 + c * 58} ${370 + r * 56})`} />
        )))}
      </g>

      {/* boynuzlu pilaster + boğa başları */}
      <rect x={1230} y={300} width={200} height={EV_AYAK - 300} fill="#eee4cf" stroke={CIZGI} strokeWidth={4} />
      <rect x={1390} y={300} width={40} height={EV_AYAK - 300} fill="#d8ccb3" />
      <BogaBasi x={1330} y={470} s={0.95} />
      <BogaBasi x={1330} y={760} s={0.8} />

      {/* sol: uyuma platformu (sıvalı seki) + hasır + post */}
      <rect x={-900} y={EV_AYAK - 80} width={1720} height={80} fill="#e2d4b8" stroke={CIZGI} strokeWidth={5} />
      <rect x={-900} y={EV_AYAK - 80} width={1720} height={14} fill="#f1e7d3" />
      <path d={`M-200 ${EV_AYAK - 82} L700 ${EV_AYAK - 82} L690 ${EV_AYAK - 96} L-190 ${EV_AYAK - 96} Z`} fill="#c9a865" stroke={CIZGI} strokeWidth={3.5} />
      {Array.from({length: 22}, (_, i) => <path key={`h${i}`} d={`M${-190 + i * 41} ${EV_AYAK - 96} l-4 14`} stroke="#9e7f45" strokeWidth={3} />)}
      {/* post yorgan */}
      <path d={`M80 ${EV_AYAK - 96} C90 ${EV_AYAK - 150} 300 ${EV_AYAK - 160} 420 ${EV_AYAK - 120} C460 ${EV_AYAK - 108} 470 ${EV_AYAK - 96} 470 ${EV_AYAK - 96} Z`} fill="#8a6a4a" stroke={CIZGI} strokeWidth={4} />
      {Array.from({length: 10}, (_, i) => <path key={`p${i}`} d={`M${110 + i * 34} ${EV_AYAK - 120 - (i % 3) * 8} q6 -8 12 0`} stroke="#6b4f35" strokeWidth={3} fill="none" />)}
      {/* rulo yatak */}
      <rect x={-120} y={EV_AYAK - 150} width={170} height={56} rx={28} fill="#d8c9a0" stroke={CIZGI} strokeWidth={4} />
      <ellipse cx={50} cy={EV_AYAK - 122} rx={14} ry={28} fill="#c4b38a" stroke={CIZGI} strokeWidth={3} />

      {/* fırın (merdivenin dibinde) */}
      <g>
        <ellipse cx={FIRIN_X} cy={EV_AYAK - 120} rx={240} ry={200} fill="url(#ev-firin-isik)" opacity={atesYanik} />
        <path d={`M${FIRIN_X - 140} ${EV_AYAK} C${FIRIN_X - 150} ${EV_AYAK - 200} ${FIRIN_X + 150} ${EV_AYAK - 200} ${FIRIN_X + 140} ${EV_AYAK} Z`} fill="#c08a5c" stroke={CIZGI} strokeWidth={5} />
        <path d={`M${FIRIN_X + 60} ${EV_AYAK - 140} C${FIRIN_X + 130} ${EV_AYAK - 110} ${FIRIN_X + 140} ${EV_AYAK - 40} ${FIRIN_X + 136} ${EV_AYAK} L${FIRIN_X + 100} ${EV_AYAK} C${FIRIN_X + 104} ${EV_AYAK - 50} ${FIRIN_X + 96} ${EV_AYAK - 100} ${FIRIN_X + 50} ${EV_AYAK - 136} Z`} fill="#a87347" />
        <path d={`M${FIRIN_X - 62} ${EV_AYAK} C${FIRIN_X - 64} ${EV_AYAK - 90} ${FIRIN_X + 64} ${EV_AYAK - 90} ${FIRIN_X + 62} ${EV_AYAK} Z`} fill="#2a1a12" stroke={CIZGI} strokeWidth={4} />
        {atesYanik > 0.05 && <g opacity={atesYanik}><Ates frame={f} x={FIRIN_X} y={EV_AYAK - 6} s={0.62} /></g>}
        <Kup x={FIRIN_X - 60} y={EV_AYAK - 150} s={0.55} />
      </g>

      {/* sağ: depo bölmeleri, sepetler, öğütme taşı, asılı otlar */}
      <g>
        <rect x={2080} y={EV_AYAK - 260} width={300} height={260} fill="#e2d4b8" stroke={CIZGI} strokeWidth={4} />
        <path d={`M2230 ${EV_AYAK - 260} L2230 ${EV_AYAK}`} stroke={CIZGI} strokeWidth={4} />
        <path d={`M2100 ${EV_AYAK - 240} L2210 ${EV_AYAK - 240} L2210 ${EV_AYAK - 140} L2100 ${EV_AYAK - 140} Z`} fill="#d9c08a" />
        {Array.from({length: 14}, (_, i) => <circle key={`b${i}`} cx={2110 + (i % 7) * 15} cy={EV_AYAK - 225 + Math.floor(i / 7) * 14} r={5} fill="#c49a4a" />)}
        <Sepet x={2000} y={EV_AYAK} s={0.9} />
        <Kup x={2320} y={EV_AYAK - 4} s={0.9} renk="#9e5a36" />
        {/* öğütme taşı */}
        <path d={`M2440 ${EV_AYAK} C2440 ${EV_AYAK - 50} 2620 ${EV_AYAK - 60} 2640 ${EV_AYAK} Z`} fill="#8f8a80" stroke={CIZGI} strokeWidth={4} />
        <ellipse cx={2540} cy={EV_AYAK - 50} rx={44} ry={14} fill="#a7a296" stroke={CIZGI} strokeWidth={3.5} />
      </g>
      {[[2120, 0], [2200, 1], [2290, 2], [740, 3], [900, 4]].map(([x, i]) => (
        <g key={`ot${i}`} transform={`rotate(${sin(f * 0.05 + i) * 3} ${x} 212)`}>
          <path d={`M${x} 212 L${x} 250`} stroke="#6b4529" strokeWidth={4} />
          <path d={`M${x - 26} 330 C${x - 24} 290 ${x - 6} 250 ${x} 250 C${x + 6} 250 ${x + 24} 290 ${x + 26} 330 Z`} fill={i % 2 ? '#8aa05a' : '#b6a05a'} stroke={CIZGI} strokeWidth={3.5} />
          <path d={`M${x - 12} 320 l4 -50 M${x + 10} 322 l-4 -54`} stroke="#5f7a3a" strokeWidth={2.4} />
        </g>
      ))}

      {/* zemin (sıvalı) + hasır kilim */}
      <rect x={-900} y={EV_AYAK} width={ZW + 1800} height={700} fill="#d6c5a2" />
      <rect x={-900} y={EV_AYAK} width={ZW + 1800} height={10} fill="#bfae8a" />
      <path d={`M380 ${EV_AYAK + 40} L1180 ${EV_AYAK + 40} L1260 ${EV_AYAK + 180} L300 ${EV_AYAK + 180} Z`} fill="#c9a865" stroke={CIZGI} strokeWidth={4} />
      {Array.from({length: 16}, (_, i) => <path key={`m${i}`} d={`M${390 + i * 52} ${EV_AYAK + 42} l${-6 + i * 0.8} 136`} stroke="#9e7f45" strokeWidth={3} />)}
      <path d={`M340 ${EV_AYAK + 110} L1220 ${EV_AYAK + 110}`} stroke="#b5432f" strokeWidth={6} strokeDasharray="20 14" />

      {/* merdiven (deliğe dayalı) */}
      <g>
        <path d={`M${MERDIVEN_X - 70} ${EV_AYAK + 6} L${MERDIVEN_X - 40} -80`} stroke={CIZGI} strokeWidth={24} strokeLinecap="round" />
        <path d={`M${MERDIVEN_X - 70} ${EV_AYAK + 6} L${MERDIVEN_X - 40} -80`} stroke="#9a6a3d" strokeWidth={16} strokeLinecap="round" />
        <path d={`M${MERDIVEN_X + 70} ${EV_AYAK + 6} L${MERDIVEN_X + 60} -80`} stroke={CIZGI} strokeWidth={24} strokeLinecap="round" />
        <path d={`M${MERDIVEN_X + 70} ${EV_AYAK + 6} L${MERDIVEN_X + 60} -80`} stroke="#8a5c33" strokeWidth={16} strokeLinecap="round" />
        {Array.from({length: 12}, (_, i) => {
          const yy = EV_AYAK - 50 - i * 88;
          const k = (EV_AYAK + 6 - yy) / (EV_AYAK + 86);
          return <rect key={i} x={MERDIVEN_X - 70 + 30 * k} y={yy} width={140 - 40 * k} height={16} rx={4} fill="#b07a46" stroke={CIZGI} strokeWidth={3.5} />;
        })}
      </g>
      {/* delikten gelen ışık huzmesi + toz */}
      <path d={`M${DELIK_X1} 210 L${DELIK_X2} 210 L${DELIK_X2 + 180} ${EV_AYAK + 60} L${DELIK_X1 - 170} ${EV_AYAK + 60} Z`} fill="url(#ev-isik)" />
      {Array.from({length: 18}, (_, i) => {
        const yy = 260 + ((i * 97 + f * (0.6 + (i % 3) * 0.2)) % 720);
        const xx = DELIK_X1 - 40 + ((i * 53) % 260) + sin(f * 0.04 + i) * 14 + (yy - 210) * 0.12 * ((i % 2) * 2 - 1);
        return <circle key={`t${i}`} cx={xx} cy={yy} r={2.4 + (i % 3)} fill="#fff9e0" opacity={0.7} />;
      })}
    </svg>
  );
};

// ---------- DAMLAR (dışarı) ----------
type Blok = {x: number; w: number; ust: number; renk: string; delik?: number; merdiven?: boolean};
export const BLOKLAR: Blok[] = [
  {x: -700, w: 800, ust: 1040, renk: '#c9a57a', delik: -300, merdiven: true},
  {x: 100, w: 520, ust: 1030, renk: '#d0ac80'},
  {x: 620, w: 900, ust: DAM_AYAK, renk: '#c7a275', delik: DAM_DELIK_X},
  {x: 1520, w: 760, ust: DAM_AYAK, renk: '#cfab7e', delik: 1900, merdiven: true},
  {x: 2280, w: 720, ust: 960, renk: '#c39e72', delik: 2700, merdiven: true},
  {x: 3000, w: 700, ust: 990, renk: '#ccaa7c'},
  {x: 3700, w: 900, ust: 1020, renk: '#c7a275', delik: 4000, merdiven: true},
];

export const DamUstuAyak = (x: number) => (BLOKLAR.find((b) => x >= b.x && x < b.x + b.w)?.ust ?? DAM_AYAK);

const DamMerdiveni: React.FC<{x: number; ust: number; s?: number}> = ({x, ust, s = 1}) => (
  <g transform={`translate(${x} ${ust}) scale(${s})`}>
    <path d="M-40 -10 L-46 -170 M40 -10 L46 -170" stroke={CIZGI} strokeWidth={20} strokeLinecap="round" />
    <path d="M-40 -10 L-46 -170 M40 -10 L46 -170" stroke="#9a6a3d" strokeWidth={12} strokeLinecap="round" />
    {[-50, -100, -148].map((yy) => <rect key={yy} x={-46} y={yy} width={92} height={12} rx={4} fill="#b07a46" stroke={CIZGI} strokeWidth={3} />)}
  </g>
);

export const Damlar: React.FC<{frame: number; arkaKoy?: boolean}> = ({frame: f}) => {
  return (
    <svg width={3600} height={1600} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
      <defs>
        <linearGradient id="dam-gok" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#6fa6d6" />
          <stop offset="0.55" stopColor="#a9cde6" />
          <stop offset="0.85" stopColor="#f7d9a6" />
          <stop offset="1" stopColor="#f4c58a" />
        </linearGradient>
        <linearGradient id="dam-dag" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#8d88b0" />
          <stop offset="1" stopColor="#a7a3bf" />
        </linearGradient>
      </defs>
      {/* gökyüzü */}
      <rect x={-1500} y={-1200} width={6600} height={1960} fill="url(#dam-gok)" />
      {/* güneş */}
      <circle cx={420} cy={600} r={110} fill="#ffe7a3" opacity={0.6} />
      <circle cx={420} cy={600} r={70} fill="#fff1c2" stroke="#f2c46a" strokeWidth={6} />
      {/* bulutlar */}
      {[[200, 180, 1], [1300, 90, 0.8], [2300, 220, 1.1], [3400, 120, 0.9], [-600, 260, 1]].map(([x, y, s], i) => (
        <g key={i} transform={`translate(${x + ((f * (0.35 + i * 0.07)) % 600)} ${y}) scale(${s})`}>
          <path d="M0 40 C-10 0 40 -20 70 0 C90 -40 160 -36 170 6 C210 0 230 40 200 56 L10 56 C-20 56 -14 40 0 40 Z" fill="#fff" stroke={CIZGI} strokeWidth={4} opacity={0.95} />
        </g>
      ))}
      {/* Hasan Dağı: iki tepeli yanardağ */}
      <g>
        <path d={`M${DAG_X - 900} 760 L${DAG_X - 330} 400 L${DAG_X - 240} 450 L${DAG_X - 110} 330 L${DAG_X + 40} 420 L${DAG_X + 700} 760 Z`} fill="url(#dam-dag)" stroke={CIZGI} strokeWidth={5} strokeLinejoin="round" />
        <path d={`M${DAG_X - 330} 400 L${DAG_X - 390} 438 L${DAG_X - 350} 446 L${DAG_X - 310} 432 L${DAG_X - 270} 452 L${DAG_X - 240} 450 Z`} fill="#f4f6fb" stroke={CIZGI} strokeWidth={3} strokeLinejoin="round" />
        <path d={`M${DAG_X - 110} 330 L${DAG_X - 180} 384 L${DAG_X - 140} 392 L${DAG_X - 100} 376 L${DAG_X - 50} 394 L${DAG_X - 10} 388 Z`} fill="#f4f6fb" stroke={CIZGI} strokeWidth={3} strokeLinejoin="round" />
        <path d={`M${DAG_X - 110} 330 L${DAG_X + 700} 760 L${DAG_X + 200} 760 Z`} fill="#7c779e" opacity={0.5} />
        {/* ince buhar */}
        {[0, 1, 2].map((i) => {
          const u = ((f * 0.6 + i * 60) % 180) / 180;
          return <circle key={i} cx={DAG_X - 110 + u * 60} cy={318 - u * 140} r={12 + u * 26} fill="#fff" opacity={0.5 * (1 - u)} />;
        })}
      </g>
      {/* uzak tepeler */}
      <path d="M-1500 760 C-800 690 0 720 700 700 C1400 680 1800 730 2400 720 L2400 800 L-1500 800 Z" fill="#a8b98a" stroke={CIZGI} strokeWidth={4} />
      {/* ova + bataklık + kamışlar */}
      <rect x={-1500} y={740} width={6600} height={200} fill="#b7c48d" />
      {[[-400, 780, 520], [900, 800, 640], [2200, 790, 420], [3300, 805, 700]].map(([x, y, w], i) => (
        <g key={`su${i}`}>
          <ellipse cx={x} cy={y} rx={w / 2} ry={18} fill="#8fbcc8" stroke={CIZGI} strokeWidth={3.5} />
          <path d={`M${x - w / 4} ${y - 2} l60 0 M${x + 20} ${y + 6} l40 0`} stroke="#d6eef4" strokeWidth={3} />
        </g>
      ))}
      {Array.from({length: 40}, (_, i) => {
        const x = -1400 + i * 150 + (i % 3) * 30, y = 790 + (i % 4) * 12;
        const s = sin(f * 0.05 + i) * 3;
        return <path key={`k${i}`} d={`M${x} ${y} q${2 + s} -30 ${4 + s} -52 M${x + 10} ${y} q${4 + s} -24 ${10 + s} -40 M${x - 8} ${y} q${-2 + s} -20 ${-4 + s} -34`} stroke="#6f8a45" strokeWidth={4} fill="none" strokeLinecap="round" />;
      })}
      {/* uçan kuşlar */}
      {Array.from({length: 5}, (_, i) => {
        const x = ((f * 2.2 + i * 260) % 4400) - 600, y = 300 + (i % 3) * 50 + sin(f * 0.08 + i) * 10;
        const k = sin(f * 0.4 + i) * 8;
        return <path key={`ku${i}`} d={`M${x - 16} ${y - k} Q${x - 6} ${y - 4} ${x} ${y} Q${x + 6} ${y - 4} ${x + 16} ${y - k}`} stroke={CIZGI} strokeWidth={3.5} fill="none" />;
      })}
      {/* höyüğün toprağı: yakın damların arkası boş kalmasın */}
      <rect x={-1500} y={900} width={6600} height={900} fill="#b8996e" />
      {/* uzaktaki yapışık damlar (höyük kasabası) */}
      {Array.from({length: 34}, (_, i) => {
        const x = -1300 + i * 160, ust = 800 + ((i * 37) % 50) - (i > 8 && i < 26 ? 30 : 0);
        return (
          <g key={`u${i}`}>
            <rect x={x} y={ust} width={164} height={1120 - ust} fill={i % 2 ? '#d8bf98' : '#ceb38a'} stroke={CIZGI} strokeWidth={3} />
            <rect x={x} y={ust} width={164} height={10} fill="#e6d2ae" />
            {i % 3 === 0 && <path d={`M${x + 60} ${ust} l-3 -46 M${x + 90} ${ust} l3 -46 M${x + 58} ${ust - 16} l34 0 M${x + 58} ${ust - 32} l34 0`} stroke="#7a5233" strokeWidth={4} />}
            {i % 4 === 1 && (
              <g transform={`translate(${x + 100 + sin(f * 0.02 + i) * 20} ${ust})`}>
                <circle cx={0} cy={-34} r={6} fill="#6b4529" />
                <path d="M0 -28 L0 -10 M0 -10 l-5 10 M0 -10 l5 10 M0 -22 l-7 8 M0 -22 l7 8" stroke="#6b4529" strokeWidth={4} strokeLinecap="round" />
              </g>
            )}
          </g>
        );
      })}
      {/* yakın damlar */}
      {BLOKLAR.map((b, i) => (
        <g key={`b${i}`}>
          <rect x={b.x} y={b.ust} width={b.w} height={1700 - b.ust} fill={b.renk} stroke={CIZGI} strokeWidth={5} />
          <rect x={b.x} y={b.ust} width={b.w} height={16} fill="#e9d6b2" stroke={CIZGI} strokeWidth={4} />
          {Array.from({length: Math.floor(b.w / 140)}, (_, k) => (
            <ellipse key={k} cx={b.x + 70 + k * 140} cy={b.ust + 120 + ((k * 53) % 160)} rx={40} ry={12} fill="#b48e62" opacity={0.45} />
          ))}
          {/* kerpiç sıra çizgileri */}
          {Array.from({length: 6}, (_, k) => <path key={`s${k}`} d={`M${b.x + 10} ${b.ust + 70 + k * 90} L${b.x + b.w - 10} ${b.ust + 70 + k * 90}`} stroke="#b08a5e" strokeWidth={3} opacity={0.5} />)}
          {b.delik !== undefined && <ellipse cx={b.delik} cy={b.ust + 7} rx={72} ry={9} fill="#2a1a12" stroke={CIZGI} strokeWidth={3} />}
          {b.delik !== undefined && b.merdiven && <DamMerdiveni x={b.delik + 40} ust={b.ust + 8} s={0.9} />}
        </g>
      ))}
      {/* dam üstü eşyalar */}
      <Sepet x={1300} y={DAM_AYAK + 2} s={0.7} />
      <Kup x={1400} y={DAM_AYAK + 2} s={0.7} />
      <Sepet x={2420} y={962} s={0.8} renk="#b8915a" />
      {/* kurutma sırığı + asılı kamış demetleri */}
      <g>
        <path d="M2050 1000 L2050 820 M2240 1000 L2240 820 M2030 830 L2260 830" stroke={CIZGI} strokeWidth={14} strokeLinecap="round" />
        <path d="M2050 1000 L2050 820 M2240 1000 L2240 820 M2030 830 L2260 830" stroke="#8a5c33" strokeWidth={8} strokeLinecap="round" />
        {[2085, 2135, 2185, 2225].map((x, i) => (
          <g key={x} transform={`rotate(${sin(f * 0.06 + i) * 4} ${x} 830)`}>
            <path d={`M${x - 14} 900 L${x} 832 L${x + 14} 900 Z`} fill={i % 2 ? '#c9b26a' : '#b5a05a'} stroke={CIZGI} strokeWidth={3} />
          </g>
        ))}
      </g>
      {/* kamış yığını */}
      <g>
        {Array.from({length: 9}, (_, i) => <path key={i} d={`M${2700 + i * 12} 962 l${60 - i * 4} -60`} stroke="#b59a55" strokeWidth={8} strokeLinecap="round" />)}
        <path d="M2690 962 L2830 962" stroke={CIZGI} strokeWidth={4} />
      </g>
    </svg>
  );
};

// ana deliğin ön kenarı + merdiven ucu: dam deliğinden çıkan karakterin önünde çizilir (alt gövdeyi gizler)
export const DelikOnu: React.FC<{gorunur?: boolean}> = () => {
  const b = BLOKLAR[2];
  return (
    <svg width={3600} height={1600} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
      <rect x={b.x} y={b.ust + 16} width={b.w} height={1700 - b.ust} fill={b.renk} stroke={CIZGI} strokeWidth={5} />
      <rect x={b.x + 2.5} y={b.ust + 7} width={b.w - 5} height={9} fill="#e9d6b2" />
      <path d={`M${DAM_DELIK_X - 72} ${b.ust + 7} A72 9 0 0 0 ${DAM_DELIK_X + 72} ${b.ust + 7} Z`} fill="#2a1a12" stroke={CIZGI} strokeWidth={3} />
      <path d={`M${b.x} ${b.ust + 7} L${b.x} ${b.ust + 16} M${b.x + b.w} ${b.ust + 7} L${b.x + b.w} ${b.ust + 16}`} stroke={CIZGI} strokeWidth={5} />
      {Array.from({length: 6}, (_, k) => <path key={`s${k}`} d={`M${b.x + 10} ${b.ust + 70 + k * 90} L${b.x + b.w - 10} ${b.ust + 70 + k * 90}`} stroke="#b08a5e" strokeWidth={3} opacity={0.5} />)}
      {Array.from({length: Math.floor(b.w / 140)}, (_, k) => (
        <ellipse key={k} cx={b.x + 70 + k * 140} cy={b.ust + 120 + ((k * 53) % 160)} rx={40} ry={12} fill="#b48e62" opacity={0.45} />
      ))}
      <DamMerdiveni x={DAM_DELIK_X + 75} ust={b.ust + 8} s={0.9} />
    </svg>
  );
};

// delikten yükselen duman
export const Duman: React.FC<{frame: number; bas: number; x: number; y: number; guc?: number}> = ({frame: f, bas, x, y, guc = 1}) => {
  const t = f - bas;
  if (t < 0) return null;
  return (
    <g>
      {Array.from({length: 14}, (_, i) => {
        const u = ((t * 1.1 + i * 13) % 120) / 120;
        const r = (22 + u * 90) * guc;
        const op = Math.min(1, t / 12) * (1 - u) * 0.85;
        return <circle key={i} cx={x + sin(i * 1.7 + u * 3) * 40 * u + (i % 3 - 1) * 20} cy={y - u * 460} r={r} fill={i % 2 ? '#d9d4cc' : '#c6c0b6'} stroke="rgba(33,29,26,0.35)" strokeWidth={3} opacity={op} />;
      })}
    </g>
  );
};

// obsidyen parçası (siyah, cam gibi parlak)
export const Obsidyen: React.FC<{x: number; y: number; s?: number; frame: number; parilti?: number}> = ({x, y, s = 1, frame: f, parilti = 0}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M-60 10 L-40 -40 L10 -62 L58 -30 L64 18 L20 44 L-30 40 Z" fill="#17161c" stroke={CIZGI} strokeWidth={4} strokeLinejoin="round" />
    <path d="M-40 -40 L10 -62 L4 -10 Z" fill="#3a3a4a" />
    <path d="M10 -62 L58 -30 L4 -10 Z" fill="#26252f" />
    <path d="M-30 -20 L-8 -38" stroke="#9aa3c8" strokeWidth={5} strokeLinecap="round" opacity={0.8} />
    {parilti > 0 && (
      <g transform={`translate(-6 -30) rotate(${f * 4}) scale(${parilti})`} opacity={parilti}>
        <path d="M0 -34 L6 -6 L34 0 L6 6 L0 34 L-6 6 L-34 0 L-6 -6 Z" fill="#fff" />
      </g>
    )}
  </g>
);
