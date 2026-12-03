import React from 'react';
import {CIZGI, koyu} from '../Karakter';
import {SANS} from '../Ogeler';

// Taziye evi: 2600 x 1440 dünya. Zemin y = 1200. Sol kanepe x 150-1050, sağ kanepe x 1700-2550.
export const DUNYA_W = 2600;
export const ZEMIN = 1200;
export const OTUR_Y = 1180; // oturan karakterlerin ayak çizgisi
export const AYAK_Y = 1290; // halıda ayakta duranların ayak çizgisi

const Kanepe: React.FC<{x: number; w: number}> = ({x, w}) => (
  <g>
    <path d={`M${x} 1000 L${x} 830 Q${x} 790 ${x + 50} 790 L${x + w - 50} 790 Q${x + w} 790 ${x + w} 830 L${x + w} 1000 Z`} fill="#7b4a3c" stroke={CIZGI} strokeWidth={5} />
    {Array.from({length: Math.round(w / 220)}).map((_, i) => (
      <rect key={i} x={x + 24 + i * 220} y={815} width={196} height={170} rx={26} fill="#8f5848" stroke={CIZGI} strokeWidth={4} />
    ))}
    <rect x={x - 30} y={880} width={60} height={240} rx={24} fill="#6c3f33" stroke={CIZGI} strokeWidth={5} />
    <rect x={x + w - 30} y={880} width={60} height={240} rx={24} fill="#6c3f33" stroke={CIZGI} strokeWidth={5} />
  </g>
);

export const OdaArka: React.FC<{frame: number; kapiAcik: number}> = ({frame, kapiAcik}) => (
  <svg viewBox={`0 0 ${DUNYA_W} 1440`} width={DUNYA_W} height={1440} style={{position: 'absolute', left: 0, top: 0}}>
    <defs>
      <pattern id="duvar" width="90" height="90" patternUnits="userSpaceOnUse">
        <rect width="90" height="90" fill="#cfd3bd" />
        <path d="M45 18 Q58 45 45 72 Q32 45 45 18 Z" fill="#c4c9b1" />
        <circle cx="0" cy="0" r="6" fill="#c4c9b1" />
        <circle cx="90" cy="90" r="6" fill="#c4c9b1" />
      </pattern>
      <pattern id="hali" width="160" height="80" patternUnits="userSpaceOnUse">
        <rect width="160" height="80" fill="#9c3a32" />
        <path d="M80 10 L110 40 L80 70 L50 40 Z" fill="#c9733f" stroke="#3b1f1a" strokeWidth={3} />
        <path d="M80 26 L94 40 L80 54 L66 40 Z" fill="#e8c77d" />
        <path d="M0 40 L20 20 L40 40 L20 60 Z M120 40 L140 20 L160 40 L140 60 Z" fill="#6f2620" />
      </pattern>
      <linearGradient id="perde" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#ffffff" stopOpacity={0.85} />
        <stop offset="0.5" stopColor="#f2f2ee" stopOpacity={0.6} />
        <stop offset="1" stopColor="#ffffff" stopOpacity={0.85} />
      </linearGradient>
    </defs>
    <rect width={DUNYA_W} height={ZEMIN} fill="url(#duvar)" />
    <rect y={760} width={DUNYA_W} height={ZEMIN - 760} fill="#a8ad92" />
    <rect y={752} width={DUNYA_W} height={14} fill="#8a8f74" stroke={CIZGI} strokeWidth={3} />

    {/* rahmetlinin fotoğrafı (siyah kurdeleli) */}
    <g>
      <rect x={1150} y={230} width={260} height={320} fill="#b8903e" stroke={CIZGI} strokeWidth={6} />
      <rect x={1172} y={252} width={216} height={276} fill="#dfe3e6" />
      <path d="M1210 528 Q1210 440 1280 430 Q1350 440 1350 528 Z" fill="#4b4f5c" />
      <ellipse cx={1280} cy={372} rx={46} ry={56} fill="#d9b08f" stroke={CIZGI} strokeWidth={3} />
      <path d="M1236 352 Q1238 312 1280 312 Q1322 312 1324 352 Q1300 334 1280 336 Q1260 334 1236 352 Z" fill="#cfcfcf" stroke={CIZGI} strokeWidth={3} />
      <path d="M1258 392 Q1280 384 1302 392" stroke="#6a6a6a" strokeWidth={7} fill="none" strokeLinecap="round" />
      <path d="M1330 230 L1410 230 L1410 310 Z" fill="#1d1d1d" />
      <path d="M1352 230 L1410 288" stroke="#3a3a3a" strokeWidth={4} />
    </g>

    {/* pencere + tül perde */}
    <g>
      <rect x={2150} y={250} width={300} height={400} fill="#bcd6e4" stroke={CIZGI} strokeWidth={6} />
      <line x1={2300} y1={250} x2={2300} y2={650} stroke={CIZGI} strokeWidth={5} />
      <path d={`M2130 240 Q2160 ${300 + Math.sin(frame * 0.05) * 6} 2150 360 Q2140 460 2170 560 Q2160 620 2180 670 L2250 670 Q2235 520 2260 240 Z`} fill="url(#perde)" stroke="#d6d6d0" strokeWidth={2} />
      <path d={`M2470 240 Q2440 ${300 + Math.sin(frame * 0.05 + 1) * 6} 2450 360 Q2460 460 2430 560 Q2440 620 2420 670 L2350 670 Q2365 520 2340 240 Z`} fill="url(#perde)" stroke="#d6d6d0" strokeWidth={2} />
      <rect x={2110} y={226} width={380} height={18} rx={8} fill="#8a6a45" stroke={CIZGI} strokeWidth={3} />
    </g>

    {/* kapı */}
    <g>
      <rect x={1460} y={600} width={220} height={600} fill="#3a2d26" stroke={CIZGI} strokeWidth={6} />
      <g transform={`translate(1460 600) scale(${1 - kapiAcik * 0.75} 1)`}>
        <rect x={0} y={0} width={220} height={600} fill="#8a5b3b" stroke={CIZGI} strokeWidth={5} />
        <rect x={30} y={40} width={160} height={220} fill="none" stroke="#6e472d" strokeWidth={6} />
        <rect x={30} y={320} width={160} height={240} fill="none" stroke="#6e472d" strokeWidth={6} />
        <circle cx={190} cy={310} r={9} fill="#d8b23d" stroke={CIZGI} strokeWidth={2} />
      </g>
    </g>

    {/* raf + saksı */}
    <g>
      <rect x={300} y={430} width={300} height={16} fill="#8a6a45" stroke={CIZGI} strokeWidth={3} />
      <path d="M340 430 L350 380 L390 380 L400 430 Z" fill="#c4704a" stroke={CIZGI} strokeWidth={3} />
      <path d="M370 380 Q340 330 360 300 Q380 340 372 380 Q400 320 420 330 Q396 360 376 382" fill="#5f9a54" stroke={CIZGI} strokeWidth={3} />
      <rect x={470} y={360} width={70} height={70} fill="#e9e3d2" stroke={CIZGI} strokeWidth={3} />
      <circle cx={505} cy={395} r={22} fill="none" stroke={CIZGI} strokeWidth={3} />
    </g>
    <g>
      <circle cx={850} cy={360} r={52} fill="#f5f0e2" stroke={CIZGI} strokeWidth={5} />
      <line x1={850} y1={360} x2={850 + Math.cos(frame * 0.03) * 36} y2={360 + Math.sin(frame * 0.03) * 36} stroke={CIZGI} strokeWidth={4} strokeLinecap="round" />
      <line x1={850} y1={360} x2={830} y2={334} stroke={CIZGI} strokeWidth={6} strokeLinecap="round" />
    </g>

    {/* zemin + halı */}
    <rect y={ZEMIN} width={DUNYA_W} height={240} fill="#7a5638" />
    <rect x={120} y={1215} width={DUNYA_W - 240} height={230} fill="url(#hali)" stroke={CIZGI} strokeWidth={5} />
    <rect x={140} y={1232} width={DUNYA_W - 280} height={200} fill="none" stroke="#e8c77d" strokeWidth={6} />
    <line x1={0} y1={ZEMIN} x2={DUNYA_W} y2={ZEMIN} stroke={CIZGI} strokeWidth={5} />

    <Kanepe x={180} w={880} />
    <Kanepe x={1720} w={840} />
  </svg>
);

/** Kanepelerin oturma minderleri + sehpalar (oturan karakterlerden SONRA çizilir). */
export const OdaOn: React.FC = () => (
  <svg viewBox={`0 0 ${DUNYA_W} 1440`} width={DUNYA_W} height={1440} style={{position: 'absolute', left: 0, top: 0}}>
    {[[180, 880], [1720, 840]].map(([x, w]) => (
      <g key={x}>
        <rect x={x} y={985} width={w} height={70} rx={18} fill="#a06555" stroke={CIZGI} strokeWidth={5} />
        <rect x={x - 10} y={1048} width={w + 20} height={40} rx={10} fill="#6c3f33" stroke={CIZGI} strokeWidth={5} />
      </g>
    ))}
    {/* sehpalar: peçete kutusu */}
    {[700, 2140].map((x) => (
      <g key={x}>
        <rect x={x - 150} y={1150} width={300} height={26} rx={6} fill="#8a6a45" stroke={CIZGI} strokeWidth={4} />
        <rect x={x - 130} y={1176} width={20} height={70} fill="#6e5236" stroke={CIZGI} strokeWidth={3} />
        <rect x={x + 110} y={1176} width={20} height={70} fill="#6e5236" stroke={CIZGI} strokeWidth={3} />
        <rect x={x - 40} y={1110} width={80} height={40} rx={4} fill="#e9eef2" stroke={CIZGI} strokeWidth={3} />
        <path d={`M${x - 10} 1110 Q${x} 1086 ${x + 12} 1110`} fill="#fff" stroke={CIZGI} strokeWidth={2.5} />
      </g>
    ))}
  </svg>
);

// ---------------- Yakın plan: çay bardağı + şekerler ----------------
export const CayYakin: React.FC<{frame: number; onceki: number; dusus: number[]; karistirBas?: number; karistirSon?: number}> = ({
  frame, onceki, dusus, karistirBas = 1e9, karistirSon = 1e9,
}) => {
  const dusen = dusus.filter((d) => frame >= d).length;
  const toplam = onceki + dusen;
  const kar = frame >= karistirBas && frame < karistirSon;
  const kasikAci = kar ? Math.sin(frame * 0.9) * 22 : 8;
  const renk = karistirmaRengi(toplam);
  return (
    <svg viewBox="0 0 1080 1440" width={1080} height={1440} style={{position: 'absolute', inset: 0}}>
      <rect width={1080} height={1440} fill="#cfd3bd" />
      <rect y={980} width={1080} height={460} fill="#8a6a45" stroke={CIZGI} strokeWidth={8} />
      <path d="M0 1040 L1080 1040" stroke="#6e5236" strokeWidth={6} />
      {/* tabak */}
      <ellipse cx={540} cy={1010} rx={300} ry={56} fill="#f4f1ea" stroke={CIZGI} strokeWidth={7} />
      <ellipse cx={540} cy={1004} rx={200} ry={30} fill="none" stroke="#c9c2b0" strokeWidth={5} />
      {/* ince belli bardak */}
      <g>
        <path d="M380 380 L700 380 Q640 600 690 780 Q720 900 640 990 L440 990 Q360 900 390 780 Q440 600 380 380 Z" fill="#ffffff" fillOpacity={0.35} stroke={CIZGI} strokeWidth={8} />
        <path d="M400 470 L680 470 Q630 620 676 780 Q702 890 634 970 L446 970 Q378 890 404 780 Q450 620 400 470 Z" fill={renk} fillOpacity={0.88} />
        {/* dipteki şekerler */}
        {Array.from({length: Math.min(toplam, 6)}).map((_, i) => (
          <rect key={i} x={440 + (i % 3) * 66 + (i > 2 ? 30 : 0)} y={900 - Math.floor(i / 3) * 52} width={56} height={46} rx={6} fill="#fbfaf6" stroke={CIZGI} strokeWidth={4} transform={`rotate(${(i * 23) % 30 - 15} ${468 + (i % 3) * 66} ${922 - Math.floor(i / 3) * 52})`} opacity={kar ? 0.6 : 1} />
        ))}
        <path d="M420 420 L440 940" stroke="#fff" strokeWidth={14} opacity={0.35} strokeLinecap="round" />
      </g>
      {/* düşen şeker */}
      {dusus.map((d, i) => {
        const u = (frame - d + 10) / 10;
        if (u < 0 || u > 1) return null;
        return <rect key={i} x={512} y={60 + u * 400} width={60} height={50} rx={6} fill="#fbfaf6" stroke={CIZGI} strokeWidth={4} transform={`rotate(${u * 200} 542 ${85 + u * 400})`} />;
      })}
      {dusus.map((d, i) =>
        frame >= d && frame < d + 8 ? (
          <g key={`s${i}`} stroke="#c9733f" strokeWidth={6} strokeLinecap="round">
            <line x1={470} y1={460} x2={430} y2={410 - (frame - d) * 4} />
            <line x1={610} y1={460} x2={650} y2={410 - (frame - d) * 4} />
            <line x1={540} y1={450} x2={540} y2={390 - (frame - d) * 5} />
          </g>
        ) : null,
      )}
      {/* kaşık */}
      <g transform={`rotate(${kasikAci} 540 700)`}>
        <rect x={528} y={160} width={24} height={600} rx={10} fill="#c8ced4" stroke={CIZGI} strokeWidth={5} />
        <ellipse cx={540} cy={780} rx={34} ry={20} fill="#c8ced4" stroke={CIZGI} strokeWidth={5} />
      </g>
      {kar &&
        [0, 1].map((i) => {
          const g = Math.sin(frame * 0.9 + i * Math.PI) > 0.3;
          return g ? (
            <text key={i} x={i ? 860 : 220} y={i ? 560 : 640} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={72} fill="#ffe08a" stroke={CIZGI} strokeWidth={5} transform={`rotate(${i ? 10 : -10} ${i ? 860 : 220} ${i ? 560 : 640})`}>
              ŞINGIR!
            </text>
          ) : null;
        })}
      {/* şeker sayacı */}
      {toplam > 0 && (
        <g transform={`translate(900 220) scale(${1 + Math.max(0, 1 - (frame - (dusus[dusen - 1] ?? -99)) / 8) * 0.35})`}>
          <circle r={110} fill={toplam >= 5 ? '#c4261c' : '#fbfaf6'} stroke={CIZGI} strokeWidth={7} />
          <text y={34} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={110} fill={toplam >= 5 ? '#fff' : '#2a2a2a'}>
            {toplam}
          </text>
          <text y={-62} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={24} fill={toplam >= 5 ? '#fff' : '#7a5638'}>
            ŞEKER
          </text>
        </g>
      )}
    </svg>
  );
};

function karistirmaRengi(seker: number) {
  // şeker arttıkça çay koyulaşıp şuruplaşıyor
  const r = [0xb3, 0xa8, 0x9c, 0x8e, 0x80, 0x72][Math.min(seker, 5)];
  return '#' + r.toString(16) + '3d14';
}

// ---------------- Küçük öğeler ----------------
export const BipCubugu: React.FC<{frame: number}> = ({frame}) => (
  <div
    style={{
      background: '#111', color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 30, letterSpacing: 2,
      padding: '6px 16px', borderRadius: 8, border: '3px solid #fff', transform: `rotate(${Math.sin(frame * 1.3) * 3}deg)`,
      boxShadow: '0 0 0 3px #111', whiteSpace: 'nowrap',
    }}
  >
    BİİP
  </div>
);

export const Mikser: React.FC<{frame: number}> = ({frame}) => (
  <div style={{background: '#fffdf6', border: `5px solid ${CIZGI}`, borderRadius: 28, padding: '12px 18px', boxShadow: '0 8px 18px rgba(0,0,0,0.25)', textAlign: 'center'}}>
    <svg viewBox="0 0 220 140" width={220} height={140}>
      <rect x={140} y={50} width={70} height={60} rx={8} fill="#e0b13c" stroke={CIZGI} strokeWidth={4} />
      <rect x={155} y={60} width={40} height={24} fill="#9ec1d6" stroke={CIZGI} strokeWidth={3} />
      <rect x={10} y={96} width={200} height={14} fill="#5b6166" stroke={CIZGI} strokeWidth={3} />
      <g transform={`rotate(${-18} 75 66)`}>
        <ellipse cx={75} cy={66} rx={66} ry={40} fill="#c9ced3" stroke={CIZGI} strokeWidth={4} />
        {[0, 1, 2].map((i) => (
          <path key={i} d={`M${30 + ((frame * 3 + i * 30) % 90)} 30 q 10 36 0 72`} stroke="#e0b13c" strokeWidth={8} fill="none" />
        ))}
      </g>
      {[45, 170].map((cx) => (
        <circle key={cx} cx={cx} cy={118} r={18} fill="#2a2a2a" stroke={CIZGI} strokeWidth={3} />
      ))}
    </svg>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 30, color: '#2a2a2a'}}>BETON DÖKÜYOR</div>
  </div>
);

export const CayMiRecelMi: React.FC<{recel: boolean}> = ({recel}) => (
  <div style={{display: 'flex', gap: 18, alignItems: 'flex-end'}}>
    {[0, 1].map((i) => {
      const r = i === 1;
      if (r && !recel) return null;
      return (
        <div key={i} style={{background: '#fffdf6', border: `5px solid ${CIZGI}`, borderRadius: 24, padding: '10px 16px', textAlign: 'center', boxShadow: '0 8px 18px rgba(0,0,0,0.25)'}}>
          <svg viewBox="0 0 120 130" width={120} height={130}>
            {r ? (
              <g>
                <rect x={22} y={36} width={76} height={86} rx={14} fill="#b0263b" stroke={CIZGI} strokeWidth={4} />
                <rect x={18} y={18} width={84} height={22} rx={6} fill="#e7d38c" stroke={CIZGI} strokeWidth={4} />
                <rect x={32} y={64} width={56} height={34} rx={4} fill="#fbf6e6" stroke={CIZGI} strokeWidth={3} />
              </g>
            ) : (
              <g>
                <path d="M34 12 L86 12 Q76 50 84 80 Q90 104 74 116 L46 116 Q30 104 36 80 Q44 50 34 12 Z" fill="#7a3d14" stroke={CIZGI} strokeWidth={4} />
                <ellipse cx={60} cy={120} rx={40} ry={8} fill="#f4f1ea" stroke={CIZGI} strokeWidth={3} />
              </g>
            )}
          </svg>
          <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 30, color: r ? '#b0263b' : '#7a3d14'}}>{r ? 'REÇEL?' : 'ÇAY?'}</div>
        </div>
      );
    })}
  </div>
);

export const Damga5: React.FC = () => (
  <div
    style={{
      fontFamily: SANS, fontWeight: 800, fontSize: 92, lineHeight: 1, color: '#c4261c', border: '12px solid #c4261c', borderRadius: 22,
      padding: '18px 36px', textAlign: 'center', background: 'rgba(255,245,235,0.85)',
    }}
  >
    BEŞ!
    <div style={{fontSize: 34, letterSpacing: 3, marginTop: 6}}>ŞEKER</div>
  </div>
);

export const Zangir: React.FC<{frame: number}> = ({frame}) => (
  <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 64, color: '#ffe08a', WebkitTextStroke: `4px ${CIZGI}`, transform: `translate(${Math.sin(frame * 2.2) * 6}px, ${Math.cos(frame * 2.6) * 4}px) rotate(-6deg)`, whiteSpace: 'nowrap'}}>
    ZANGIR ZANGIR
  </div>
);

export {koyu};
