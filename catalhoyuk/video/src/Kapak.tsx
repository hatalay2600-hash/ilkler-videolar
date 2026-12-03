import React from 'react';
import {AbsoluteFill} from 'remotion';
import {HALIT, ILKLER_KIYAFET, Insan} from './Insan';
import {Obsidyen} from './catal';
import {CIZGI} from './Karakter';
import {SANS} from './fontlar';

// YouTube yatay kapak (1920x1080): gece mavisi zemin (~%60), turuncu ışıkla aydınlanan özne (~%30), sarı başlık + tek kırmızı vurgu (~%10).
// Halit dam deliğinden çıkıyor (alttan ateş ışığı), sağda komşu obsidyeni uzatıyor; arkada Hasan Dağı ve yapışık damlar.
const KOMSU = {ten: '#c98d62', sacRenk: '#2b2019', sac: 'dalgali' as const, sakal: 'dolgun' as const, kiyafet: 'tunik' as const, ust: '#a8875a', alt: '#6b5238', ayakkabi: '#5a3e28', kusak: '#3f6b8a'};

export const Kapak: React.FC = () => {
  const f = 12;
  return (
    <AbsoluteFill style={{background: 'linear-gradient(180deg, #0d1a3a 0%, #162c5c 55%, #23407a 100%)'}}>
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <radialGradient id="kp-isik" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#ffb347" stopOpacity={0.95} />
            <stop offset="0.45" stopColor="#ff7a1f" stopOpacity={0.45} />
            <stop offset="1" stopColor="#ff5a14" stopOpacity={0} />
          </radialGradient>
          <linearGradient id="kp-dag" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#2d3f78" />
            <stop offset="1" stopColor="#1b2b58" />
          </linearGradient>
        </defs>
        {/* yıldızlar */}
        {Array.from({length: 60}, (_, i) => (
          <circle key={i} cx={(i * 337) % 1920} cy={(i * 151) % 520} r={1.5 + (i % 3)} fill="#fff" opacity={0.35 + (i % 4) * 0.15} />
        ))}
        {/* Hasan Dağı: iki tepe, karlı, hafif turuncu yansıma */}
        <path d="M980 760 L1400 420 L1480 470 L1600 360 L1740 450 L2100 760 Z" fill="url(#kp-dag)" stroke={CIZGI} strokeWidth={5} strokeLinejoin="round" />
        <path d="M1400 420 L1350 462 L1395 470 L1430 456 L1480 470 Z M1600 360 L1540 410 L1580 418 L1620 402 L1670 420 L1700 425 Z" fill="#dfe6f5" stroke={CIZGI} strokeWidth={3} strokeLinejoin="round" />
        {/* uzak yapışık damlar */}
        {Array.from({length: 14}, (_, i) => {
          const x = -40 + i * 145, ust = 700 + ((i * 37) % 60);
          return (
            <g key={`u${i}`}>
              <rect x={x} y={ust} width={150} height={400} fill={i % 2 ? '#1d3266' : '#22397a'} stroke={CIZGI} strokeWidth={3} />
              <rect x={x} y={ust} width={150} height={8} fill="#3a5596" />
              {i % 3 === 1 && <path d={`M${x + 60} ${ust} l-3 -50 M${x + 92} ${ust} l3 -50 M${x + 58} ${ust - 18} l36 0 M${x + 58} ${ust - 36} l36 0`} stroke="#0e1a38" strokeWidth={5} />}
              {i % 4 === 2 && <ellipse cx={x + 75} cy={ust + 4} rx={30} ry={5} fill="#ff9a3a" opacity={0.7} />}
            </g>
          );
        })}
        {/* deliğin ateş ışığı */}
        <ellipse cx={560} cy={900} rx={620} ry={520} fill="url(#kp-isik)" />
        {/* turuncu ışıklı duman */}
        {[[420, 760, 70], [360, 640, 90], [300, 500, 110], [700, 700, 60], [760, 560, 80]].map(([x, y, r], i) => (
          <circle key={`d${i}`} cx={x} cy={y} r={r} fill={i % 2 ? '#e8b080' : '#d99a6a'} opacity={0.3} style={{filter: 'blur(14px)'}} />
        ))}
      </svg>

      {/* Halit: delikten çıkıyor, şaşkın */}
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
        <Insan id="kH" frame={f} {...HALIT} {...ILKLER_KIYAFET} x={560} y={1380} olcek={1.75} bak={1} poz="iki_el_ac" ifade="saskin" />
      </svg>
      {/* ön dam + delik kenarı + merdiven ucu */}
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={-20} y={950} width={1960} height={200} fill="#2a4280" stroke={CIZGI} strokeWidth={6} />
        <rect x={-20} y={938} width={1960} height={20} fill="#4a66a8" stroke={CIZGI} strokeWidth={5} />
        <path d="M360 944 A200 22 0 0 0 760 944 Z" fill="#ff8a2a" stroke={CIZGI} strokeWidth={5} />
        <path d="M400 948 A160 14 0 0 0 720 948" stroke="#ffd36a" strokeWidth={6} fill="none" />
        <g>
          <path d="M800 960 L790 740 M900 960 L912 740" stroke={CIZGI} strokeWidth={26} strokeLinecap="round" />
          <path d="M800 960 L790 740 M900 960 L912 740" stroke="#9a6a3d" strokeWidth={16} strokeLinecap="round" />
          {[900, 840, 780].map((y) => <rect key={y} x={790} y={y} width={120} height={16} rx={5} fill="#b07a46" stroke={CIZGI} strokeWidth={4} />)}
        </g>
        {/* ateş ışığı yüze/gövdeye düşsün */}
        <ellipse cx={560} cy={760} rx={300} ry={240} fill="#ff8a2a" opacity={0.12} />
      </svg>

      {/* sağ: komşu obsidyeni uzatıyor (sola dönük) */}
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
        <g transform="translate(3000 0) scale(-1 1)">
          <Insan id="kK" frame={f} {...KOMSU} x={1500} y={945} olcek={1.12} bak={1} poz="uzat" ifade="sinsi" />
        </g>
        <Obsidyen frame={f} x={1500 - 205 * 1.12} y={945 - 315 * 1.12} s={1.0} parilti={0.9} />
      </svg>

      {/* başlık: ortada, sarı + kalın siyah kontur, tek kırmızı vurgu */}
      <div style={{position: 'absolute', left: 0, right: 0, top: 56, textAlign: 'center', fontFamily: SANS, fontWeight: 800, lineHeight: 1}}>
        <div style={{fontSize: 52, color: '#fff', WebkitTextStroke: '12px #111', paintOrder: 'stroke fill', letterSpacing: 4}}>9.000 YIL ÖNCE · ÇATALHÖYÜK</div>
        <div style={{marginTop: 18, fontSize: 138, color: '#ffd23a', WebkitTextStroke: '26px #111', paintOrder: 'stroke fill', letterSpacing: 2, transform: 'rotate(-2deg)'}}>
          KAPISIZ ŞEHİRDE<br /><span style={{color: '#ff3b2f', fontSize: 170}}>1 GÜN!</span>
        </div>
      </div>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.35) 100%)'}} />
    </AbsoluteFill>
  );
};
