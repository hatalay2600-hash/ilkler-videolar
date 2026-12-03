import React from 'react';
import {CIZGI, koyu} from '../Karakter';

// Sokak dünyası: 3400 x 1440. Arkada binalar, ortada yol (araba/servis), önde kaldırım (karakterler).
export const DUNYA_W = 3400;
export const YOL_UST = 860;
export const YOL_ALT = 1090;
export const KALDIRIM_Y = 1320; // karakterlerin ayak çizgisi

const DUKKANLAR = [
  {ad: 'FIRIN', renk: '#d9a55a', duvar: '#e7d3b0'},
  {ad: 'ECZANE', renk: '#3f8f5a', duvar: '#cfd9cf'},
  {ad: 'TERZİ', renk: '#8a4d6e', duvar: '#e2c9bf'},
  {ad: 'BÜFE', renk: '#c4473a', duvar: '#ead9b8'},
  {ad: 'LOKANTA', renk: '#2f5d8a', duvar: '#d7cdb8'},
  {ad: 'OTO YIKAMA', renk: '#3a7f8f', duvar: '#cfdad6'},
];

const Bina: React.FC<{x: number; i: number; frame: number}> = ({x, i, frame}) => {
  const d = DUKKANLAR[i % DUKKANLAR.length];
  const ust = [120, 60, 180, 90, 150, 70][i % 6];
  const kat = Math.floor((640 - ust) / 150);
  return (
    <g>
      <rect x={x} y={ust} width={566} height={YOL_UST - ust} fill={d.duvar} stroke={CIZGI} strokeWidth={5} />
      <rect x={x - 8} y={ust - 20} width={582} height={24} fill={koyu(d.duvar, -40)} stroke={CIZGI} strokeWidth={4} />
      {/* pencereler */}
      {Array.from({length: kat}).map((_, k) =>
        [0, 1, 2].map((j) => {
          const wx = x + 50 + j * 170;
          const wy = ust + 40 + k * 150;
          const isik = (i * 7 + k * 3 + j) % 5 === 0;
          return (
            <g key={`${k}-${j}`}>
              <rect x={wx} y={wy} width={120} height={100} fill={isik ? '#f6e3a6' : '#9cbccc'} stroke={CIZGI} strokeWidth={4} />
              <line x1={wx + 60} y1={wy} x2={wx + 60} y2={wy + 100} stroke={CIZGI} strokeWidth={3} />
              <rect x={wx - 8} y={wy + 100} width={136} height={12} fill={koyu(d.duvar, -30)} stroke={CIZGI} strokeWidth={3} />
              {(k + j + i) % 3 === 0 && (
                <g>
                  <rect x={wx + 16} y={wy + 78} width={28} height={22} fill="#b5603a" stroke={CIZGI} strokeWidth={2.5} />
                  <circle cx={wx + 30} cy={wy + 70} r={16} fill="#5f9a54" stroke={CIZGI} strokeWidth={2.5} />
                </g>
              )}
              {(k + j + i) % 4 === 1 && <rect x={wx + 70} y={wy + 60} width={44} height={30} fill="#e9ecee" stroke={CIZGI} strokeWidth={2.5} />}
            </g>
          );
        }),
      )}
      {/* dükkan */}
      <rect x={x + 20} y={640} width={526} height={220} fill="#3a3f45" stroke={CIZGI} strokeWidth={4} />
      <rect x={x + 40} y={690} width={300} height={150} fill="#a9c6d3" stroke={CIZGI} strokeWidth={4} />
      <path d={`M${x + 40} 760 L${x + 130} 690 M${x + 120} 840 L${x + 260} 700`} stroke="#fff" strokeWidth={6} opacity={0.4} />
      <rect x={x + 370} y={690} width={150} height={170} fill="#6b4a31" stroke={CIZGI} strokeWidth={4} />
      <rect x={x + 20} y={610} width={526} height={60} fill={d.renk} stroke={CIZGI} strokeWidth={4} />
      <text x={x + 283} y={652} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={36} fill="#fff">
        {d.ad}
      </text>
      {/* tente */}
      {Array.from({length: 9}).map((_, k) => (
        <path key={k} d={`M${x + 20 + k * 58.4} 670 l58.4 0 l-6 34 q-23 12 -46 0 Z`} fill={k % 2 ? '#f3efe4' : d.renk} stroke={CIZGI} strokeWidth={3} />
      ))}
      {i === 3 && <circle cx={x + 455} cy={600 - Math.sin(frame * 0.1) * 3} r={0} />}
    </g>
  );
};

export const Arkaplan: React.FC<{frame: number}> = ({frame}) => (
  <svg viewBox={`0 0 ${DUNYA_W} 1440`} width={DUNYA_W} height={1440} style={{position: 'absolute', left: 0, top: 0}}>
    <defs>
      <linearGradient id="sgok" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#a8cfe0" />
        <stop offset="1" stopColor="#e8efe6" />
      </linearGradient>
    </defs>
    <rect width={DUNYA_W} height={YOL_UST} fill="url(#sgok)" />
    {[200, 1100, 2100, 3000].map((cx, i) => (
      <path key={i} d={`M${cx + frame * 0.3} ${70 + (i % 2) * 40} a 80 34 0 0 1 180 0 Z`} fill="#fbfaf3" stroke="#3a3a3a" strokeWidth={3.5} />
    ))}
    {Array.from({length: 6}).map((_, i) => (
      <Bina key={i} x={i * 566} i={i} frame={frame} />
    ))}
    {/* yol */}
    <rect y={YOL_UST} width={DUNYA_W} height={YOL_ALT - YOL_UST} fill="#4c4f55" />
    {Array.from({length: 18}).map((_, i) => (
      <rect key={i} x={i * 200 + 40} y={972} width={110} height={12} fill="#e8e4d6" />
    ))}
    {/* kaldırım */}
    <rect y={YOL_ALT} width={DUNYA_W} height={26} fill="#b9b3a6" stroke={CIZGI} strokeWidth={4} />
    <rect y={YOL_ALT + 26} width={DUNYA_W} height={1440 - YOL_ALT - 26} fill="#cfc6b4" />
    {Array.from({length: 40}).map((_, i) => (
      <line key={i} x1={i * 90} y1={YOL_ALT + 26} x2={i * 90 - 60} y2={1440} stroke="#b7ad98" strokeWidth={4} />
    ))}
    {/* servis durağı tabelası */}
    <g>
      <rect x={2092} y={760} width={14} height={560} fill="#7b8087" stroke={CIZGI} strokeWidth={3} />
      <rect x={2000} y={700} width={200} height={110} rx={10} fill="#fbfaf3" stroke={CIZGI} strokeWidth={5} />
      <text x={2100} y={745} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={28} fill="#2f5d8a">SERVİS</text>
      <text x={2100} y={782} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={28} fill="#2a2a2a">DURAĞI</text>
    </g>
    {/* park yasak levhası (arabanın yanında) */}
    <g>
      <rect x={1452} y={740} width={12} height={580} fill="#7b8087" stroke={CIZGI} strokeWidth={3} />
      <circle cx={1458} cy={720} r={56} fill="#2f6fb5" stroke="#c4302b" strokeWidth={14} />
      <line x1={1420} y1={682} x2={1496} y2={758} stroke="#c4302b" strokeWidth={12} />
      <circle cx={1458} cy={720} r={64} fill="none" stroke={CIZGI} strokeWidth={4} />
    </g>
  </svg>
);

/** Kırmızı eski hatchback. x: sol kenar. Camdaki ceza kâğıdı sayısı ayrıca gösterilir. */
export const Araba: React.FC<{x: number; frame: number; cezalar: number; duman?: boolean}> = ({x, frame, cezalar, duman}) => (
  <svg viewBox="0 0 760 360" width={760} height={360} style={{position: 'absolute', left: x, top: YOL_ALT - 330, overflow: 'visible'}}>
    {duman &&
      [0, 1, 2].map((i) => {
        const u = ((frame * 0.04 + i / 3) % 1);
        return <circle key={i} cx={-20 - u * 120} cy={290 - u * 40} r={18 + u * 30} fill="#9ea3a8" opacity={0.6 * (1 - u)} stroke={CIZGI} strokeWidth={2} />;
      })}
    <path d="M30 300 L20 200 Q30 170 80 160 L200 150 L290 70 Q310 56 360 56 L540 56 Q580 58 610 100 L660 160 Q730 170 740 220 L742 300 Z" fill="#c8402f" stroke={CIZGI} strokeWidth={6} strokeLinejoin="round" />
    <path d="M300 82 Q314 70 350 70 L440 70 L440 160 L220 160 Z" fill="#7fa6b8" stroke={CIZGI} strokeWidth={5} strokeLinejoin="round" />
    <path d="M456 70 L540 70 Q570 72 590 100 L636 160 L456 160 Z" fill="#7fa6b8" stroke={CIZGI} strokeWidth={5} strokeLinejoin="round" />
    <path d="M330 90 L300 150 M500 84 L470 150" stroke="#fff" strokeWidth={7} opacity={0.35} />
    {Array.from({length: Math.min(cezalar, 3)}).map((_, i) => (
      <rect key={i} x={250 + i * 28} y={110 + i * 6} width={46} height={40} fill="#fbf8ef" stroke={CIZGI} strokeWidth={3} transform={`rotate(${-8 + i * 7} ${273 + i * 28} 130)`} />
    ))}
    <line x1={20} y1={220} x2={742} y2={220} stroke={koyu('#c8402f', -50)} strokeWidth={4} />
    <rect x={430} y={226} width={40} height={10} rx={4} fill="#3a3a3a" />
    <rect x={8} y={238} width={42} height={30} rx={6} fill="#f2d16b" stroke={CIZGI} strokeWidth={4} />
    <rect x={704} y={234} width={38} height={26} rx={6} fill="#d8443a" stroke={CIZGI} strokeWidth={4} />
    {/* abartı egzoz */}
    <rect x={-46} y={286} width={90} height={26} rx={10} fill="#c9ced3" stroke={CIZGI} strokeWidth={4} />
    <ellipse cx={-46} cy={299} rx={8} ry={13} fill="#2a2a2a" stroke={CIZGI} strokeWidth={3} />
    {[160, 600].map((cx) => (
      <g key={cx}>
        <circle cx={cx} cy={300} r={60} fill="#22252a" stroke={CIZGI} strokeWidth={5} />
        <circle cx={cx} cy={300} r={30} fill="#b9bec4" stroke={CIZGI} strokeWidth={4} />
      </g>
    ))}
  </svg>
);

/** Personel servisi (minibüs). x: sol kenar. icerde: pencerede görünecek kişi (çocuk düğüm). */
export const Servis: React.FC<{x: number; frame: number; icerde?: React.ReactNode; hareket?: boolean}> = ({x, frame, icerde, hareket}) => {
  const sallan = hareket ? Math.sin(frame * 0.8) * 2 : 0;
  const govde =
    'M10 520 L10 90 Q12 40 70 36 L700 36 Q760 40 770 110 L780 520 Z ' +
    // pencere delikleri (evenodd)
    'M60 110 L230 110 L230 270 L60 270 Z M250 110 L420 110 L420 270 L250 270 Z M440 110 L610 110 L610 270 L440 270 Z M630 110 L740 110 L750 270 L630 270 Z';
  return (
    <div style={{position: 'absolute', left: x, top: YOL_ALT - 520 + sallan, width: 790, height: 560}}>
      <svg viewBox="0 0 790 560" width={790} height={560} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        <rect x={20} y={100} width={750} height={190} fill="#2b3340" />
        {[100, 290, 480].map((sx) => (
          <rect key={sx} x={sx} y={200} width={60} height={90} rx={8} fill="#4a5566" />
        ))}
      </svg>
      <div style={{position: 'absolute', inset: 0, overflow: 'hidden', clipPath: 'inset(110px 0 260px 0)'}}>{icerde}</div>
      <svg viewBox="0 0 790 560" width={790} height={560} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        <path d={govde} fill="#f1efe8" stroke={CIZGI} strokeWidth={6} fillRule="evenodd" strokeLinejoin="round" />
        <rect x={10} y={300} width={770} height={50} fill="#2f6fb5" stroke={CIZGI} strokeWidth={4} />
        <rect x={140} y={0} width={500} height={60} rx={12} fill="#24324d" stroke={CIZGI} strokeWidth={5} />
        <text x={390} y={42} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={34} fill="#fff">PERSONEL SERVİSİ</text>
        {[60, 250, 440, 630].map((wx) => (
          <path key={wx} d={`M${wx + 20} 250 L${wx + 90} 130`} stroke="#fff" strokeWidth={6} opacity={0.25} />
        ))}
        {[150, 640].map((cx) => (
          <g key={cx} transform={`rotate(${hareket ? frame * -9 : 0} ${cx} 500)`}>
            <circle cx={cx} cy={500} r={62} fill="#22252a" stroke={CIZGI} strokeWidth={5} />
            <circle cx={cx} cy={500} r={30} fill="#b9bec4" stroke={CIZGI} strokeWidth={4} />
            <line x1={cx - 28} y1={500} x2={cx + 28} y2={500} stroke={CIZGI} strokeWidth={4} />
          </g>
        ))}
        <rect x={0} y={420} width={30} height={40} rx={6} fill="#f2d16b" stroke={CIZGI} strokeWidth={4} />
      </svg>
    </div>
  );
};

// ---------------- Yakın plan: ön cam + ceza kâğıtları ----------------
const CEZALAR = ['PARK YERİ', 'FİLM CAM', 'ABARTI EGZOZ'];
export const CamYakin: React.FC<{frame: number; adet: number; bas: number}> = ({frame, adet, bas}) => {
  const u = Math.min(1, Math.max(0, (frame - bas - 4) / 12));
  const e = 1 - Math.pow(1 - u, 3);
  return (
    <svg viewBox="0 0 1080 1440" width={1080} height={1440} style={{position: 'absolute', inset: 0}}>
      <rect width={1080} height={1440} fill="#c8402f" />
      <path d="M-20 160 L1100 160 L1100 1060 L-20 1060 Z" fill="#5f8496" stroke={CIZGI} strokeWidth={10} />
      <path d="M80 1000 L400 200 M380 1020 L640 300" stroke="#fff" strokeWidth={30} opacity={0.12} />
      {/* silecekler */}
      <path d="M140 1110 L640 950" stroke="#1d1d1d" strokeWidth={18} strokeLinecap="round" />
      <path d="M560 1120 L1040 990" stroke="#1d1d1d" strokeWidth={18} strokeLinecap="round" />
      {CEZALAR.slice(0, adet).map((ad, i) => {
        const son = i === adet - 1;
        const dy = son ? (1 - e) * -700 : 0;
        const x = 200 + i * 230;
        const r = [-7, 4, -3][i];
        return (
          <g key={ad} transform={`translate(${x} ${560 + dy}) rotate(${r})`}>
            <rect x={-150} y={-230} width={300} height={400} fill="#fbf8ef" stroke={CIZGI} strokeWidth={6} />
            <rect x={-150} y={-230} width={300} height={70} fill="#c4302b" stroke={CIZGI} strokeWidth={5} />
            <text x={0} y={-182} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={30} fill="#fff">TRAFİK CEZASI</text>
            <text x={0} y={-100} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={ad.length > 9 ? 34 : 42} fill="#2a2a2a">{ad}</text>
            {[0, 1, 2, 3].map((k) => (
              <path key={k} d={`M-110 ${-50 + k * 40} q 25 -14 50 0 t 50 0 t 50 0 t 50 0`} stroke="#7a8794" strokeWidth={4} fill="none" />
            ))}
            <rect x={-110} y={110} width={90} height={34} fill="none" stroke={CIZGI} strokeWidth={3} />
            <text x={-65} y={134} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={18} fill="#2a2a2a">İMZA</text>
            <path d="M20 130 q 20 -30 40 0 t 40 -10" stroke="#2f5d8a" strokeWidth={4} fill="none" />
          </g>
        );
      })}
      {/* kâğıdı koyan el */}
      {adet > 0 && (
        <g transform={`translate(${200 + (adet - 1) * 230} ${(1 - e) * -700 + 300 - Math.max(0, (frame - bas - 18)) * 30})`}>
          <path d="M-30 -600 L-10 -60 L40 -60 L60 -600 Z" fill="#2b3d5e" stroke={CIZGI} strokeWidth={6} />
          <rect x={-40} y={-80} width={110} height={90} rx={30} fill="#c98a5f" stroke={CIZGI} strokeWidth={6} />
        </g>
      )}
      <rect y={1060} width={1080} height={380} fill="#c8402f" stroke={CIZGI} strokeWidth={8} />
      <path d="M0 1200 L1080 1200" stroke="#a5352a" strokeWidth={8} />
    </svg>
  );
};

// ---------------- Yakın plan: abartı egzoz ----------------
export const EgzozYakin: React.FC<{frame: number; bas: number}> = ({frame, bas}) => {
  const f = frame - bas;
  const titre = Math.sin(f * 2.1) * 4;
  return (
    <svg viewBox="0 0 1080 1440" width={1080} height={1440} style={{position: 'absolute', inset: 0}}>
      <rect width={1080} height={1440} fill="#4c4f55" />
      <rect y={1100} width={1080} height={340} fill="#3e4146" />
      <path d="M300 0 L1080 0 L1080 980 Q700 1040 360 980 Z" fill="#c8402f" stroke={CIZGI} strokeWidth={8} />
      <rect x={760} y={320} width={220} height={150} rx={20} fill="#d8443a" stroke={CIZGI} strokeWidth={8} />
      <rect x={520} y={620} width={300} height={70} rx={10} fill="#efe9da" stroke={CIZGI} strokeWidth={5} />
      <text x={670} y={668} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={34} fill="#c4302b">BU DA GEÇER</text>
      <g transform={`translate(${titre} ${titre * 0.5})`}>
        <path d="M420 860 L120 860 L60 820 L60 1020 L120 980 L420 980 Z" fill="#c9ced3" stroke={CIZGI} strokeWidth={8} strokeLinejoin="round" />
        <path d="M140 870 L400 870" stroke="#fff" strokeWidth={10} opacity={0.6} />
        <ellipse cx={60} cy={920} rx={30} ry={100} fill="#1d1d1d" stroke={CIZGI} strokeWidth={6} />
      </g>
      {[0, 1, 2, 3, 4].map((i) => {
        const u = ((f * 0.05 + i / 5) % 1);
        return <circle key={i} cx={20 - u * 300} cy={900 - u * 260} r={50 + u * 130} fill="#a6abb0" opacity={0.7 * (1 - u)} stroke={CIZGI} strokeWidth={3} />;
      })}
      <text x={300} y={420} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={110} fill="#ffe08a" stroke={CIZGI} strokeWidth={6} transform={`rotate(-8 300 420) scale(${1 + Math.sin(f * 1.3) * 0.04})`}>
        BRRRM!
      </text>
    </svg>
  );
};
