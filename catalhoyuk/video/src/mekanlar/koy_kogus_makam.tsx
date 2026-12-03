import React from 'react';
import {CIZGI} from '../Karakter';

// Sahne alanı 1080 x 1440. Zemin çizgisi y = 1200.
export const SAHNE_W = 1080;
export const SAHNE_H = 1440;
const Svg: React.FC<{children: React.ReactNode}> = ({children}) => (
  <svg viewBox={`0 0 ${SAHNE_W} ${SAHNE_H}`} width={SAHNE_W} height={SAHNE_H} style={{position: 'absolute', inset: 0}}>
    {children}
  </svg>
);

// ---------------- KOĞUŞ (akşam, sıcak lamba ışığı) ----------------
export const KogusArka: React.FC<{frame: number}> = ({frame}) => {
  const titre = 0.92 + 0.08 * Math.sin(frame * 0.7) * Math.sin(frame * 0.13);
  return (
    <Svg>
      <defs>
        <linearGradient id="kduvar" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#d9cfa6" />
          <stop offset="1" stopColor="#c7bb8e" />
        </linearGradient>
        <radialGradient id="klamba" cx="0.5" cy="0.25" r="0.6">
          <stop offset="0" stopColor="#ffe6a3" stopOpacity={0.55 * titre} />
          <stop offset="1" stopColor="#ffe6a3" stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect width={1080} height={1200} fill="url(#kduvar)" />
      {/* duvar alt boya bandı */}
      <rect y={820} width={1080} height={380} fill="#7d8a5a" />
      <rect y={812} width={1080} height={14} fill="#5f6a43" stroke={CIZGI} strokeWidth={3} />
      {/* pencere: gece */}
      <g>
        <rect x={640} y={250} width={300} height={330} fill="#24354d" stroke={CIZGI} strokeWidth={6} />
        {[...Array(18)].map((_, i) => (
          <circle key={i} cx={660 + ((i * 97) % 270)} cy={270 + ((i * 53) % 200)} r={2.2} fill="#fff" opacity={0.6 + 0.4 * Math.sin(frame * 0.1 + i)} />
        ))}
        <path d="M640 520 Q720 470 800 510 Q870 470 940 500 L940 580 L640 580 Z" fill="#1a2738" />
        <line x1={790} y1={250} x2={790} y2={580} stroke={CIZGI} strokeWidth={6} />
        <line x1={640} y1={415} x2={940} y2={415} stroke={CIZGI} strokeWidth={6} />
        <rect x={626} y={576} width={328} height={18} fill="#a3956b" stroke={CIZGI} strokeWidth={4} />
      </g>
      {/* panolar */}
      <rect x={110} y={300} width={250} height={170} fill="#b98c55" stroke={CIZGI} strokeWidth={5} />
      <rect x={130} y={318} width={90} height={60} fill="#f3eddb" stroke={CIZGI} strokeWidth={2.5} transform="rotate(-3 175 348)" />
      <rect x={236} y={330} width={100} height={110} fill="#f3eddb" stroke={CIZGI} strokeWidth={2.5} transform="rotate(4 286 385)" />
      {[150, 170, 190].map((yy) => (
        <line key={yy} x1={250} y1={yy + 200} x2={320} y2={yy + 200} stroke="#8a8a8a" strokeWidth={3} />
      ))}
      <circle cx={175} cy={322} r={5} fill="#c0392b" />
      <circle cx={286} cy={334} r={5} fill="#2e6fb0" />
      {/* tavan lambası */}
      <line x1={540} y1={0} x2={540} y2={110} stroke={CIZGI} strokeWidth={4} />
      <path d="M490 110 L590 110 L570 150 L510 150 Z" fill="#4e5a36" stroke={CIZGI} strokeWidth={4} strokeLinejoin="round" />
      <ellipse cx={540} cy={154} rx={18} ry={8} fill="#fff4c8" />
      <rect width={1080} height={1200} fill="url(#klamba)" />
      {/* dolaplar sağda */}
      {[0, 1].map((i) => (
        <g key={i}>
          <rect x={960 + i * 110} y={640} width={110} height={560} fill="#5d6a46" stroke={CIZGI} strokeWidth={5} />
          {[0, 1, 2].map((j) => (
            <line key={j} x1={980 + i * 110} y1={670 + j * 12} x2={1050 + i * 110} y2={670 + j * 12} stroke={CIZGI} strokeWidth={3} />
          ))}
          <rect x={1040 + i * 110} y={900} width={8} height={40} fill="#c9c9c0" stroke={CIZGI} strokeWidth={2} />
        </g>
      ))}
      {/* zemin */}
      <rect y={1200} width={1080} height={240} fill="#8b7457" />
      {[...Array(9)].map((_, i) => (
        <line key={i} x1={i * 140 - 40} y1={1200} x2={i * 140 - 120} y2={1440} stroke="#76603f" strokeWidth={4} />
      ))}
      <line x1={0} y1={1200} x2={1080} y2={1200} stroke={CIZGI} strokeWidth={5} />
    </Svg>
  );
};

/** Ranza (karakterlerin oturduğu alt yatak). Karakterlerden ÖNCE ve SONRA iki parça çizilir. */
export const RanzaArka: React.FC = () => (
  <Svg>
    {/* üst yatak + direkler */}
    <rect x={60} y={420} width={22} height={780} fill="#3e4a2c" stroke={CIZGI} strokeWidth={4} />
    <rect x={880} y={420} width={22} height={780} fill="#3e4a2c" stroke={CIZGI} strokeWidth={4} />
    <rect x={60} y={560} width={842} height={30} fill="#3e4a2c" stroke={CIZGI} strokeWidth={4} />
    <rect x={82} y={520} width={798} height={40} rx={10} fill="#e7e2d2" stroke={CIZGI} strokeWidth={4} />
    <path d="M100 520 Q110 470 200 478 Q300 490 290 520 Z" fill="#f4f1e6" stroke={CIZGI} strokeWidth={3.5} />
    <rect x={500} y={490} width={380} height={34} rx={8} fill="#6b7a48" stroke={CIZGI} strokeWidth={3.5} />
  </Svg>
);
export const RanzaOn: React.FC = () => (
  <Svg>
    <rect x={70} y={1000} width={820} height={56} rx={12} fill="#6b7a48" stroke={CIZGI} strokeWidth={4} />
    <path d="M70 1030 L890 1030" stroke="#55623a" strokeWidth={6} />
    <rect x={60} y={1050} width={842} height={26} fill="#3e4a2c" stroke={CIZGI} strokeWidth={4} />
  </Svg>
);

// ---------------- MAKAM ODASI ----------------
export const MakamArka: React.FC<{frame: number}> = ({frame}) => (
  <Svg>
    <defs>
      <pattern id="mduvar" width="60" height="60" patternUnits="userSpaceOnUse">
        <rect width="60" height="60" fill="#8fa98a" />
        <path d="M30 8 L38 30 L30 52 L22 30 Z" fill="#86a081" />
      </pattern>
    </defs>
    <rect width={1080} height={1200} fill="url(#mduvar)" />
    <rect y={860} width={1080} height={340} fill="#7a5638" />
    {[...Array(7)].map((_, i) => (
      <rect key={i} x={20 + i * 160} y={890} width={130} height={280} fill="none" stroke="#5f412a" strokeWidth={5} />
    ))}
    <rect y={850} width={1080} height={16} fill="#5f412a" stroke={CIZGI} strokeWidth={3} />
    {/* çerçeveli tablo: köy manzarası */}
    <g>
      <rect x={140} y={230} width={300} height={220} fill="#c9a24e" stroke={CIZGI} strokeWidth={5} />
      <rect x={160} y={250} width={260} height={180} fill="#bcd7e0" />
      <path d="M160 380 Q230 320 300 370 Q360 330 420 360 L420 430 L160 430 Z" fill="#8ab06a" />
      <circle cx={380} cy={290} r={18} fill="#f6d36b" />
    </g>
    {/* plaketler */}
    {[0, 1, 2].map((i) => (
      <g key={i}>
        <rect x={560 + i * 120} y={260} width={90} height={120} rx={6} fill="#5b3a22" stroke={CIZGI} strokeWidth={4} />
        <rect x={575 + i * 120} y={280} width={60} height={50} fill="#d9b24a" stroke={CIZGI} strokeWidth={2} />
      </g>
    ))}
    {/* dosya dolabı */}
    <rect x={900} y={560} width={150} height={640} fill="#9aa1a6" stroke={CIZGI} strokeWidth={5} />
    {[0, 1, 2, 3].map((j) => (
      <g key={j}>
        <rect x={915} y={580 + j * 150} width={120} height={130} fill="#a9b0b5" stroke={CIZGI} strokeWidth={3} />
        <rect x={955} y={630 + j * 150} width={40} height={10} rx={4} fill="#5b6166" />
      </g>
    ))}
    {/* saat */}
    <g>
      <circle cx={760} cy={520} r={48} fill="#f5f0e2" stroke={CIZGI} strokeWidth={5} />
      <line x1={760} y1={520} x2={760 + Math.cos(frame * 0.02) * 32} y2={520 + Math.sin(frame * 0.02) * 32} stroke={CIZGI} strokeWidth={4} strokeLinecap="round" />
      <line x1={760} y1={520} x2={740} y2={500} stroke={CIZGI} strokeWidth={6} strokeLinecap="round" />
    </g>
    {/* deri koltuk sırtı */}
    <path d="M300 640 Q300 560 380 556 L540 556 Q620 560 620 640 L620 980 L300 980 Z" fill="#5a2f22" stroke={CIZGI} strokeWidth={5} />
    {[0, 1, 2].map((r) =>
      [0, 1, 2, 3].map((c) => <circle key={`${r}-${c}`} cx={350 + c * 72} cy={620 + r * 80} r={5} fill="#3a1d14" />),
    )}
    <rect y={1200} width={1080} height={240} fill="#6e4d33" />
    <line x1={0} y1={1200} x2={1080} y2={1200} stroke={CIZGI} strokeWidth={5} />
  </Svg>
);

export const Masa: React.FC<{frame: number; telefonMasada?: boolean; hoparlor?: boolean}> = ({frame, telefonMasada, hoparlor}) => (
  <Svg>
    <rect x={150} y={980} width={760} height={40} rx={6} fill="#8b5a33" stroke={CIZGI} strokeWidth={5} />
    <rect x={180} y={1020} width={700} height={190} fill="#7a4d2b" stroke={CIZGI} strokeWidth={5} />
    <rect x={220} y={1050} width={280} height={130} fill="none" stroke="#5e3a20" strokeWidth={5} />
    <rect x={560} y={1050} width={280} height={130} fill="none" stroke="#5e3a20" strokeWidth={5} />
    {/* isimlik */}
    <path d="M250 980 L280 940 L460 940 L490 980 Z" fill="#2f2f33" stroke={CIZGI} strokeWidth={4} strokeLinejoin="round" />
    <text x={370} y={970} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={24} fill="#e9c763">
      BELEDİYE BAŞKANI
    </text>
    {/* masa lambası */}
    <path d="M780 980 L800 880 L760 860" stroke="#2f5a3a" strokeWidth={8} fill="none" strokeLinecap="round" />
    <path d="M720 840 L800 830 L790 880 L730 890 Z" fill="#2f6b45" stroke={CIZGI} strokeWidth={4} strokeLinejoin="round" />
    <rect x={760} y={972} width={60} height={12} rx={4} fill="#2f5a3a" stroke={CIZGI} strokeWidth={3} />
    {/* evrak */}
    <rect x={560} y={958} width={120} height={22} fill="#f5efdc" stroke={CIZGI} strokeWidth={3} transform="rotate(-4 620 969)" />
    {telefonMasada && (
      <g>
        <rect x={520} y={962} width={50} height={18} rx={5} fill="#2c2f35" stroke={CIZGI} strokeWidth={3} />
        {hoparlor &&
          [0, 1, 2].map((i) => {
            const u = ((frame * 0.05 + i / 3) % 1);
            return <path key={i} d={`M${560 + u * 30} ${930 - u * 20} q ${12 + u * 20} ${24} 0 ${48 + u * 30}`} transform={`translate(0 ${-u * 6})`} stroke="#2a2a2a" strokeWidth={4} fill="none" opacity={1 - u} />;
          })}
      </g>
    )}
  </Svg>
);

// ---------------- KÖY MEYDANI (gündüz) ----------------
export const KoyMeydani: React.FC<{frame: number; posterler: number}> = ({frame, posterler}) => (
  <Svg>
    <defs>
      <linearGradient id="kgok" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#9fc7d8" />
        <stop offset="1" stopColor="#e6eedf" />
      </linearGradient>
    </defs>
    <rect width={1080} height={1200} fill="url(#kgok)" />
    {[0, 1].map((i) => (
      <path key={i} d={`M${120 + i * 560 + frame * 0.2} ${220 + i * 60} a 70 30 0 0 1 160 0 Z`} fill="#fbfaf3" stroke="#3a3a3a" strokeWidth={3.5} />
    ))}
    <path d="M-20 820 Q200 640 420 780 Q640 600 860 760 Q980 680 1100 740 L1100 1200 L-20 1200 Z" fill="#9db9a9" stroke="#7c9a8a" strokeWidth={3} />
    {/* belediye binası */}
    <g>
      <rect x={60} y={620} width={360} height={500} fill="#efe3c8" stroke={CIZGI} strokeWidth={5} />
      <path d="M40 624 L240 540 L440 624 Z" fill="#a85640" stroke={CIZGI} strokeWidth={5} strokeLinejoin="round" />
      <rect x={110} y={640} width={260} height={50} fill="#2f5d8a" stroke={CIZGI} strokeWidth={4} />
      <text x={240} y={675} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={28} fill="#fff">BELEDİYE</text>
      {[0, 1, 2].map((i) => (
        <rect key={i} x={100 + i * 110} y={730} width={70} height={90} fill="#9ec1d6" stroke={CIZGI} strokeWidth={4} />
      ))}
      <rect x={200} y={940} width={80} height={180} fill="#7a5134" stroke={CIZGI} strokeWidth={4} />
    </g>
    {/* seçim posterleri */}
    {[0, 1, 2].map((i) =>
      i < posterler ? (
        <g key={i} transform={`translate(${480 + i * 180} ${700}) rotate(${(i - 1) * 4})`}>
          <rect x={0} y={0} width={150} height={190} fill="#fbf6e6" stroke={CIZGI} strokeWidth={4} />
          <rect x={14} y={14} width={122} height={96} fill="#c94f3d" />
          <circle cx={75} cy={58} r={28} fill="#e6b089" stroke={CIZGI} strokeWidth={3} />
          <text x={75} y={140} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={22} fill="#2a2a2a">YİNE</text>
          <text x={75} y={170} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={22} fill="#c94f3d">BİZ!</text>
        </g>
      ) : null,
    )}
    <rect y={1120} width={1080} height={80} fill="#a4c486" stroke="#7d9e62" strokeWidth={4} />
    <rect y={1200} width={1080} height={240} fill="#b9a98a" />
    {[...Array(12)].map((_, i) => (
      <rect key={i} x={i * 96 + ((i % 2) * 48)} y={1220 + (i % 2) * 60} width={84} height={40} rx={6} fill="#ab9a7a" />
    ))}
    <line x1={0} y1={1200} x2={1080} y2={1200} stroke={CIZGI} strokeWidth={5} />
  </Svg>
);

// ---------------- HALI SAHA ----------------
export const HaliSaha: React.FC<{frame: number; isik: number; su: number; bayrak: number}> = ({frame, isik, su, bayrak}) => (
  <Svg>
    <defs>
      <linearGradient id="hgok" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#1d2a44" />
        <stop offset="1" stopColor="#3e5170" />
      </linearGradient>
      <filter id="hblur" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="18" />
      </filter>
    </defs>
    <rect width={1080} height={1440} fill="url(#hgok)" />
    {/* saha (perspektifsiz, üstten-yandan) */}
    <path d="M60 760 L1020 760 L1080 1240 L0 1240 Z" fill={isik > 0.5 ? '#3f9a4a' : '#2d6b37'} stroke={CIZGI} strokeWidth={6} />
    {[...Array(8)].map((_, i) => (
      <path key={i} d={`M${60 + i * 120} 760 L${180 + i * 120} 760 L${(180 + i * 120) * 1.06 - 32} 1240 L${(60 + i * 120) * 1.06 - 32} 1240 Z`} fill={i % 2 ? '#000' : '#fff'} opacity={0.05} />
    ))}
    <g stroke="#f4f4f4" strokeWidth={5} fill="none" opacity={0.9}>
      <path d="M90 780 L990 780 L1040 1220 L40 1220 Z" />
      <line x1={540} y1={780} x2={540} y2={1220} />
      <ellipse cx={540} cy={1000} rx={110} ry={70} />
    </g>
    {/* kale */}
    <rect x={30} y={900} width={70} height={180} fill="none" stroke="#fff" strokeWidth={8} />
    <rect x={980} y={900} width={70} height={180} fill="none" stroke="#fff" strokeWidth={8} />
    {/* projektörler */}
    {[140, 400, 680, 940].map((px, i) => {
      const yan = Math.max(0, Math.min(1, isik * 4 - i * 0.6));
      return (
        <g key={i}>
          <rect x={px - 8} y={360} width={16} height={400} fill="#6b6f75" stroke={CIZGI} strokeWidth={3} />
          <rect x={px - 50} y={320} width={100} height={50} rx={6} fill="#4a4e54" stroke={CIZGI} strokeWidth={4} />
          {[0, 1, 2].map((k) => (
            <rect key={k} x={px - 42 + k * 30} y={328} width={24} height={34} rx={3} fill={yan > 0.5 ? '#fff7cf' : '#8b8f95'} />
          ))}
          {yan > 0.5 && <path d={`M${px - 50} 360 L${px - 260} 1100 L${px + 260} 1100 L${px + 50} 360 Z`} fill="#fff6cc" opacity={0.12 * yan} />}
          {yan > 0.5 && <circle cx={px} cy={345} r={70} fill="#fff4b8" opacity={0.6} filter="url(#hblur)" />}
        </g>
      );
    })}
    {/* Hollanda bayraklı tabela */}
    <g opacity={bayrak} transform={`translate(560 560) scale(${0.8 + 0.2 * bayrak})`}>
      <rect x={-200} y={-80} width={400} height={130} rx={12} fill="#fbf8f1" stroke={CIZGI} strokeWidth={5} />
      <g transform="translate(-170 -55)">
        <rect width={110} height={26} fill="#ae1c28" />
        <rect y={26} width={110} height={26} fill="#fff" />
        <rect y={52} width={110} height={26} fill="#21468b" />
        <rect width={110} height={78} fill="none" stroke={CIZGI} strokeWidth={3} />
      </g>
      <text x={60} y={-22} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={30} fill="#2a2a2a">HOLLANDA</text>
      <text x={60} y={22} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={30} fill="#2f8a3e">ÇİMİ</text>
    </g>
    {/* soyunma odası + sıcak su */}
    <g transform="translate(830 1260)">
      <rect x={-130} y={-20} width={260} height={160} rx={10} fill="#f0e6d0" stroke={CIZGI} strokeWidth={5} />
      <text x={0} y={30} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={26} fill="#c0392b">24 SAAT</text>
      <text x={0} y={64} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={26} fill="#2a2a2a">SICAK SU</text>
      <path d="M-90 100 L-40 100 L-40 116 L-70 116" stroke="#8d949b" strokeWidth={10} fill="none" />
      {su > 0 &&
        [0, 1, 2].map((i) => {
          const u = ((frame * 0.03 + i / 3) % 1);
          return <path key={i} d={`M${-20 + i * 30} ${-30 - u * 80} q 14 -20 0 -40 q -14 -20 0 -40`} stroke="#fff" strokeWidth={6} fill="none" opacity={(1 - u) * su * 0.8} strokeLinecap="round" />;
        })}
    </g>
    <text x={540} y={1360} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={44} fill="#ffe08a" opacity={isik > 0.5 ? 1 : 0}>
      400 W
    </text>
  </Svg>
);

// ---------------- TELEFON EKRANI ----------------
export const TelefonEkrani: React.FC<{frame: number; durum: 'ariyor' | 'kapatti' | 'gelen'}> = ({frame, durum}) => {
  const titre = durum === 'gelen' ? Math.sin(frame * 2.2) * 6 : 0;
  return (
    <Svg>
      <rect width={1080} height={1440} fill="#3d4a2f" />
      {[...Array(20)].map((_, i) => (
        <circle key={i} cx={(i * 173) % 1080} cy={(i * 271) % 1440} r={60 + (i % 3) * 30} fill="#4b5a3a" opacity={0.6} />
      ))}
      <g transform={`translate(${540 + titre} 720) rotate(${titre * 0.3})`}>
        <rect x={-250} y={-470} width={500} height={940} rx={60} fill="#1d1f24" stroke={CIZGI} strokeWidth={8} />
        <rect x={-226} y={-440} width={452} height={880} rx={40} fill={durum === 'kapatti' ? '#4a2a2a' : '#22344a'} />
        <circle cx={0} cy={-200} r={90} fill="#c9b48a" stroke="#fff" strokeWidth={5} />
        <text x={0} y={-176} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={70} fill="#5a4a2a">B</text>
        <text x={0} y={-40} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={52} fill="#fff">BAŞKAN</text>
        <text x={0} y={10} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={600} fontSize={30} fill="#aac4dc">
          {durum === 'ariyor' ? 'aranıyor…' : durum === 'kapatti' ? 'çağrı sonlandı' : 'gelen arama'}
        </text>
        {durum === 'ariyor' && (
          <circle cx={0} cy={300} r={60} fill="#d64040" stroke="#fff" strokeWidth={4} />
        )}
        {durum === 'kapatti' && <text x={0} y={140} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={40} fill="#ff8a7a">00:01</text>}
        {durum === 'gelen' && (
          <g>
            <circle cx={-120} cy={300} r={60} fill="#d64040" stroke="#fff" strokeWidth={4} />
            <circle cx={120} cy={300} r={60 + Math.sin(frame * 0.4) * 6} fill="#3fae5a" stroke="#fff" strokeWidth={4} />
          </g>
        )}
      </g>
    </Svg>
  );
};

// ---------------- RESMİ YAZI ----------------
export const ResmiYazi: React.FC<{frame: number; satirlar: number}> = ({frame, satirlar}) => {
  const metin = ['T.C.', 'İÇİŞLERİ BAKANLIĞI', 'Mülkiye Müfettişliği', '', 'Konu: Hakkınızda', 'tahkikat başlatılmıştır.'];
  return (
    <Svg>
      <rect width={1080} height={1440} fill="#3a2f28" />
      <rect width={1080} height={1440} fill="#000" opacity={0.15} />
      <g transform={`translate(540 720) rotate(-2)`}>
        <rect x={-380} y={-560} width={760} height={1060} fill="#f7f1e1" stroke={CIZGI} strokeWidth={6} />
        <rect x={-380} y={-560} width={760} height={1060} fill="none" stroke="#d8cfb4" strokeWidth={2} transform="translate(10 10)" />
        <circle cx={0} cy={-440} r={60} fill="none" stroke="#b33a2e" strokeWidth={6} />
        <path d="M-24 -440 a 26 26 0 1 0 30 -22 a 20 20 0 1 1 -30 22 Z" fill="#b33a2e" />
        {metin.map((s, i) => {
          const gor = Math.max(0, Math.min(1, satirlar - i));
          const harf = Math.floor(s.length * gor);
          return (
            <text key={i} x={0} y={-320 + i * 70} textAnchor="middle" fontFamily="'Courier New', monospace" fontWeight={700} fontSize={i < 2 ? 46 : 38} fill="#2a2420">
              {s.slice(0, harf)}
            </text>
          );
        })}
        {[0, 1, 2, 3, 4].map((i) => (
          <line key={i} x1={-300} y1={150 + i * 50} x2={300 - (i % 2) * 120} y2={150 + i * 50} stroke="#c9c0a8" strokeWidth={6} opacity={satirlar > 5 ? 1 : 0} />
        ))}
      </g>
    </Svg>
  );
};
