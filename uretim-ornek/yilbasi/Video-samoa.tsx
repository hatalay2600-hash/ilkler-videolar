import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {HALIT, InsanProps} from './Insan';
import {HalitKucuk, HalitJest} from './HalitKucuk';
import {HalitIfade} from './HalitSunucu';
import {AbonelikHatirlatma, Altyazi, Filigran, SANS, SahneAlani, ZeminKarartma} from './Ogeler';
import {HKEL} from './kelimeler';
import {kare, satirT, SURE_SN} from './zaman';
import {AY, Capraz, Fisek, ip, K, Kisi, Mekan, Not, P, R, S, sin, Svg, T, Tac, Yaprak, Yaz} from './Ortak';
const SON = kare(SURE_SN);
void [Capraz, Easing, Fisek, Img, interpolate, Not, sin, Tac, Yaprak, staticFile, SANS];
import {geoMercator, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
// @ts-ignore json
import dunya from 'world-atlas/countries-50m.json';

const KISI: Partial<InsanProps>[] = [
  {kiyafet: 'gomlek', ust: '#e0522e', alt: '#e9dcc0', ayakkabi: '#7a4a24', ten: '#ecbd98', sacRenk: '#1d1512', sac: 'kivircikKisa', yuz: 'kare', burun: 'genis', en: 1.12},
  {kadin: true, kiyafet: 'elbise', ust: '#1f8a8a', alt: '#f2c14e', ayakkabi: '#7a4a24', ten: '#f0c8a8', sacRenk: '#2a1f19', sac: 'dalgaliUzun', yuz: 'oval', burun: 'dugme', kolye: true},
  {kiyafet: 'tisort', ust: '#f4c430', alt: '#2f6ab0', ayakkabi: '#e9e6df', ten: '#f3cfb2', sacRenk: '#c99a52', sac: 'diken', yuz: 'ucgen', burun: 'kalkik'},
];
const HAL: Partial<InsanProps> = {...HALIT, ust: '#2f7fa8', alt: '#c9b48a'};
// yan yatmış, battaniyeli uyuyan adam
const Uyuyan: React.FC<{f: number; x: number; y: number}> = ({f, x, y}) => (
  <g>
    <ellipse cx={x} cy={y + 30} rx={360} ry={26} fill="#0a0c18" opacity={0.4} />
    <rect x={x - 340} y={y - 16} width={680} height={42} rx={18} fill="#c99a4e" stroke="#1a1410" strokeWidth={6} />{[...Array(16)].map((_, i) => <path key={i} d={`M${x - 320 + i * 42} ${y - 12} v34`} stroke="#8a5f24" strokeWidth={4} />)}
    <rect x={x - 335} y={y - 78} width={150} height={66} rx={28} fill="#f4efe2" stroke="#1a1410" strokeWidth={6} />
    <g transform={`translate(${x + 268} ${y - 62}) rotate(-90)`}><Kisi k={KISI[0]} id="uyu" f={f} x={0} y={0} olc={1.02} golge={false} ad={[[0, 'yan', 'kahkaha']]} /></g>
    {(() => { const n = Math.sin(f * 0.11) * 9; return <g><path d={`M${x - 165} ${y - 8} Q${x - 170} ${y - 130 - n} ${x - 60} ${y - 138 - n} Q${x + 120} ${y - 150 - n} ${x + 260} ${y - 104} Q${x + 330} ${y - 96} ${x + 334} ${y - 8} Z`} fill="#2f6ab0" stroke="#1a1410" strokeWidth={6} strokeLinejoin="round" />{[0, 1, 2, 3].map((i) => <g key={i} transform={`translate(${x - 90 + i * 105} ${y - 62 - n * 0.4})`}>{[0, 1, 2, 3, 4].map((k) => <ellipse key={k} cx={0} cy={-15} rx={8} ry={15} fill="#ffd23a" transform={`rotate(${k * 72})`} />)}<circle r={7} fill="#e1261c" /></g>)}</g>; })()}
    {[0, 1, 2].map((i) => { const u = (f * 0.022 + i / 3) % 1; return <text key={i} x={x - 250 + u * 90 + Math.sin(u * 9) * 14} y={y - 150 - u * 230} fontFamily={SANS} fontWeight={800} fontSize={42 + 34 * u} fill="#fff" stroke="#111" strokeWidth={9} paintOrder="stroke" opacity={Math.sin(u * Math.PI)}>Z</text>; })}
  </g>
);
// gerçek kıyı verisiyle Büyük Okyanus (180° ortada)
const KARA = feature(dunya as any, {type: 'GeometryCollection', geometries: (dunya as any).objects.countries.geometries} as any) as any;
const pr = geoMercator().rotate([-176, 0]).scale(980).translate([540, 960]).center([0, -22]);
const yol = geoPath(pr);
const KARAYOL = yol(KARA) ?? '';
const n = (lo: number, la: number) => pr([lo, la]) as [number, number];
const ESKI: [number, number][] = [[180, 12], [180, -5], [-174.6, -11.5], [-174.6, -17.5], [-172.5, -22], [-172.5, -44], [180, -51]];
const YENI: [number, number][] = [[180, 12], [180, -5], [-168.6, -9.5], [-168.6, -17.5], [-172.5, -22], [-172.5, -44], [180, -51]];
const Pasifik: React.FC<{f: number; u: number; et: [string, string]}> = ({f, u, et}) => {
  const L = ESKI.map((e, i) => { const a = n(...e), b = n(...YENI[i]); return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]; });
  const d = 'M' + L.map((q) => q.join(' ')).join(' L');
  const [sx, sy] = n(-172.1, -13.75);
  const [nx, ny] = n(174.8, -40);
  return (
    <g>
      <defs><pattern id="dal" width={70} height={40} patternUnits="userSpaceOnUse" patternTransform={`translate(${(f * 0.5) % 70} 0)`}><path d="M0 20 q17 -11 35 0 t35 0" fill="none" stroke="#3f9fc4" strokeWidth={3} opacity={0.55} /></pattern>
        <radialGradient id="dz" cx="0.5" cy="0.45" r="0.8"><stop offset="0" stopColor="#58bfe0" /><stop offset="1" stopColor="#1b6a9c" /></radialGradient></defs>
      <rect x={-300} y={-300} width={1700} height={2600} fill="url(#dz)" /><rect x={-300} y={-300} width={1700} height={2600} fill="url(#dal)" />
      <path d={`${d} L1400 2300 L1400 -300 Z`} fill="#10264f" opacity={0.3} />
      <path d={KARAYOL} fill="#1a3a20" opacity={0.4} transform="translate(6 9)" /><path d={KARAYOL} fill="#8fbf5a" stroke="#2f4a1e" strokeWidth={4} strokeLinejoin="round" />
      <path d={d} fill="none" stroke="#111" strokeWidth={17} strokeLinejoin="round" /><path d={d} fill="none" stroke="#ff4a3a" strokeWidth={10} strokeDasharray="30 16" strokeDashoffset={-f} strokeLinejoin="round" />
      <circle cx={sx} cy={sy} r={34 + 26 * ((f * 0.03) % 1)} fill="none" stroke="#ffd23a" strokeWidth={6} opacity={1 - ((f * 0.03) % 1)} /><circle cx={sx} cy={sy} r={19} fill="#ffd23a" stroke="#111" strokeWidth={6} />
      <text x={sx} y={sy - 44} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={54} fill="#fff" stroke="#111" strokeWidth={13} paintOrder="stroke">SAMOA</text>
      <text x={nx + 8} y={ny + 118} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={40} fill="#fff" stroke="#111" strokeWidth={11} paintOrder="stroke">YENİ ZELANDA</text>
      <g transform={`translate(${185 + Math.sin(f * 0.15) * 9} ${n(0, -25)[1]})`}><path d="M-95 0 L-55 -26 V-10 H35 V10 H-55 V26 Z" fill="#ffd23a" stroke="#111" strokeWidth={6} strokeLinejoin="round" /><text x={0} y={-44} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={36} fill="#fff" stroke="#111" strokeWidth={11} paintOrder="stroke">AVUSTRALYA</text></g>
      <Yaprak x={sx + 128} y={sy + 235} w={210} ust={et[0]} gun={u > 0.5 ? '31' : '29'} alt="ARALIK" />
      <Yaprak x={185} y={n(0, -25)[1] - 215} w={210} ust={et[1]} gun={u > 0.5 ? '31' : '30'} alt="ARALIK" renk="#2f6ab0" />
    </g>
  );
};
const Pasta: React.FC<{f: number; x: number; y: number; son: number}> = ({f, x, y, son}) => (
  <g transform={`translate(${x} ${y})`}>
    <ellipse cx={0} cy={6} rx={128} ry={16} fill="#e9ecf2" stroke="#1a1410" strokeWidth={5} />
    <path d="M-104 -72 V0 Q0 26 104 0 V-72 Z" fill="#f6a5b8" stroke="#1a1410" strokeWidth={6} /><path d="M-104 -72 Q-104 -96 0 -96 Q104 -96 104 -72 Q92 -40 72 -66 Q52 -34 30 -62 Q8 -30 -16 -62 Q-38 -34 -60 -64 Q-84 -38 -104 -72 Z" fill="#fffaf0" stroke="#1a1410" strokeWidth={6} strokeLinejoin="round" />
    {[-62, -22, 22, 62].map((a, i) => <g key={i}><rect x={a - 6} y={-142} width={12} height={54} rx={4} fill={['#2f6ab0', '#e1261c', '#2f9a4e', '#e6a51c'][i]} stroke="#1a1410" strokeWidth={4} />
      {f < son + i * 2 ? <path d={`M${a} ${-178 + Math.sin(f * 0.7 + i) * 3} Q${a + 14} -156 ${a} -146 Q${a - 14} -156 ${a} ${-178 + Math.sin(f * 0.7 + i) * 3} Z`} fill="#ffb020" stroke="#b34a10" strokeWidth={3} /> : (() => { const u = Math.min(1, (f - son - i * 2) / 24); return <path d={`M${a} ${-148 - u * 30} q14 -18 0 -36 q-14 -18 0 -36`} fill="none" stroke="#d8dbe2" strokeWidth={6} strokeLinecap="round" opacity={(1 - u) * 0.9} />; })()}</g>)}
  </g>
);
const Banknot: React.FC<{x: number; y: number; don: number}> = ({x, y, don}) => <g transform={`translate(${x} ${y}) rotate(${don})`}><rect x={-74} y={-37} width={148} height={74} rx={7} fill="#8fcf9a" stroke="#1a3a20" strokeWidth={5} /><rect x={-62} y={-26} width={124} height={52} rx={4} fill="none" stroke="#3f8a55" strokeWidth={3} /><circle r={20} fill="#d9f2dc" stroke="#3f8a55" strokeWidth={3} /><text y={8} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} fill="#1f5a34">TALA</text></g>;
const Tabela: React.FC<{x: number; children: React.ReactNode}> = ({x, children}) => <g><ellipse cx={x} cy={AY + 4} rx={60} ry={9} fill="#3a2a14" opacity={0.35} /><rect x={x - 13} y={1050} width={26} height={AY - 1050} fill="#8a5a2c" stroke="#1a1410" strokeWidth={6} />{children}</g>;

const KO: [number, HalitIfade][] = [[0, 'duz'], [T(2, 4), 'saskin'], [satirT(4), 'duz'], [T(4, 5), 'gulen']];
const KJ: [number, HalitJest][] = [[0, 'isaret'], [T(2, 4), 'yanak'], [satirT(4), 'isaret']];
const YON = 881;
export const Video: React.FC = () => {
  const f = useCurrentFrame();
  const y0 = K(0, 4);
  const uc = Math.max(0, f - y0), sab = K(1, 3);
  const gece = 'brightness(0.62) saturate(0.85)';
  return (
    <AbsoluteFill style={{background: '#0e2a3e'}}>
      <SahneAlani>
        <S f={f} bas={0} son={R(1) + 14} gecis="yok" a={[P(0, 560, 1.2), P(y0, 580, 1.28), P(R(1) + 14, 600, 1.36)]}>
          <Mekan ad="ada" /><Svg>
            <Tabela x={735}>
              {f > y0 + 4 ? <Yaprak x={735} y={1050} w={330} ust="ARALIK 2011" gun="31" alt="CUMARTESİ" /> : <Yaprak x={735} y={1050} w={330} ust="ARALIK 2011" gun="29" alt="PERŞEMBE" />}
              <Yaprak x={735 + uc * uc * 0.9} y={1050 - uc * 16 + uc * uc * 0.35} w={330} ust="ARALIK 2011" gun="30" alt="CUMA" don={uc * 7} />
            </Tabela>
            <Kisi k={HAL} id="h1" f={f} x={390} olc={1.1} ad={[[0, 'isaret', 'saskin'], [T(0, 4), 'bas_tut', 'saskin']]} /></Svg>
        </S>
        <S f={f} bas={R(1)} son={sab + 14} gecis="whip" a={[P(R(1), 560, 1.2), P(sab + 14, 540, 1.34)]}>
          <Mekan ad="ada" filtre={gece} /><div style={{position: 'absolute', left: -300, top: -300, width: 1800, height: 2700, background: '#1c3a86', mixBlendMode: 'multiply', opacity: 0.86}} /><Svg>
            {[...Array(46)].map((_, i) => <circle key={i} cx={-150 + ((i * 397) % 1400)} cy={60 + ((i * 211) % 560)} r={2 + (i % 3)} fill="#fff" opacity={0.45 + 0.45 * Math.sin(f * 0.1 + i)} />)}
            <circle cx={800} cy={480} r={62} fill="#f6efcf" /><circle cx={776} cy={468} r={54} fill="#0d1c33" opacity={0.92} />
            <Uyuyan f={f} x={540} y={AY - 26} /></Svg>
        </S>
        <S f={f} bas={sab} son={R(2) + 14} gecis="fade" a={[P(sab, 540, 1.18), P(R(2) + 14, 580, 1.32)]}>
          <Mekan ad="ada" /><Svg><Tabela x={745}><Yaprak x={745} y={1050} w={320} ust="ARALIK" gun="31" alt="CUMARTESİ" /></Tabela><Kisi k={KISI[0]} id="u2" f={f} x={400} olc={1.08} ad={[[0, 'alin', 'normal'], [T(1, 4), 'iki_el_ac', 'saskin']]} /></Svg>
        </S>
        <S f={f} bas={R(2)} son={R(3) + 14} gecis="iris" a={[{f: R(2), x: 540, y: 740, s: 1.0}, {f: K(2, 4), x: 540, y: 760, s: 1.05}, {f: R(3) + 14, x: 540, y: 770, s: 1.08}]}>
          <Svg><Pasifik f={f} u={0} et={['PERŞEMBE', 'CUMA']} /></Svg>
        </S>
        {f >= R(3) && f < R(4) + 14 ? (() => { const a = ip(f, [R(3), R(3) + 12], [0, 1]), b = ip(f, [K(3, 2), K(3, 2) + 10], [0, 1]); return (
          <>
            <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden', transform: `translateX(${(1 - a) * -1080}px)`}}>
              <S f={f} bas={R(3)} son={R(4) + 14} gecis="yok" a={[P(R(3), 640, 1.22), P(R(4) + 14, 670, 1.3)]}><Mekan ad="ofis" /><Svg><Yaprak x={808} y={YON} w={230} ust="CUMA" gun="29" /><Kisi k={KISI[1]} id="w1" f={f} x={500} olc={1.02} ad={[[0, 'alin', 'uzgun'], [T(3, 2), 'omuz', 'uzgun']]} /></Svg></S></div>
            <div style={{position: 'absolute', left: 540 + (1 - b) * 560, top: 0, width: 540, height: 1920, overflow: 'hidden', borderLeft: '10px solid #111'}}><div style={{position: 'absolute', left: -550, top: 0, width: 1080, height: 1920}}>
              <S f={f} bas={R(3)} son={R(4) + 14} gecis="yok" a={[P(R(3), 260, 1.2), P(R(4) + 14, 250, 1.3)]}><Mekan ad="ada" /><Svg><Kisi k={KISI[2]} id="w2" f={f} x={465} olc={1.06} ad={[[0, 'salla', 'kahkaha']]} /></Svg></S></div></div>
          </>); })() : null}
        <S f={f} bas={R(4)} son={R(5) + 14} gecis="whip" a={[{f: R(4), x: 540, y: 740, s: 1.05}, {f: K(4, 2), x: 548, y: 730, s: 1.13}, {f: K(4, 6), x: 552, y: 730, s: 1.14}, {f: R(5) + 14, x: 545, y: 750, s: 1.08}]}>
          <Svg><Pasifik f={f} u={ip(f, [K(4, 2), K(4, 5)], [0, 1])} et={ip(f, [K(4, 2), K(4, 5)], [0, 1]) > 0.5 ? ['CUMARTESİ', 'CUMARTESİ'] : ['PERŞEMBE', 'CUMA']} /></Svg>
        </S>
        <S f={f} bas={R(5)} son={R(6) + 14} gecis="whip" a={[P(R(5), 620, 1.18), P(R(6) + 14, 660, 1.32)]}>
          <Mekan ad="ofis" /><Svg><Yaprak x={808} y={YON} w={240} ust="ARALIK" gun="30" /><Capraz x={808} y={YON + 25} r={92} u={ip(f, [K(5, 3), K(5, 3) + 12], [0, 1])} />
            <Pasta f={f} x={800} y={1180} son={K(5, 3)} /><Kisi k={KISI[1]} id="w3" f={f} x={450} olc={1.05} ad={[[0, 'isaret', 'gulumse'], [T(5, 3) - 0.1, 'bas_tut', 'uzgun']]} /></Svg>
        </S>
        <S f={f} bas={R(6)} son={R(7) + 14} gecis="whip" a={[P(R(6), 580, 1.16), P(R(7) + 14, 620, 1.32)]}>
          <Mekan ad="ofis" /><Svg><Yaprak x={808} y={YON} w={230} ust="CUMA" gun="?" /><Kisi k={KISI[0]} id="w4" f={f} x={450} olc={1.1} ad={[[0, 'omuz', 'sinsi'], [T(6, 3), 'uzat', 'kahkaha']]} />
            {f > K(6, 3) - 3 ? [0, 1, 2].map((i) => { const u = ip(f, [K(6, 3) - 3 + i * 3, K(6, 3) + 9 + i * 3], [0, 1]); return <Banknot key={i} x={1050 - 340 * u} y={820 + 335 * u - i * 26} don={-14 + i * 13 + (1 - u) * 200} />; }) : null}</Svg>
        </S>
        <S f={f} bas={R(7)} son={R(8) + 14} gecis="iris" a={[P(R(7), 560, 1.16), P(R(8) + 14, 580, 1.28)]}>
          <Mekan ad="ada" filtre={gece} /><div style={{position: 'absolute', left: -300, top: -300, width: 1800, height: 2700, background: '#1c3a86', mixBlendMode: 'multiply', opacity: 0.86}} /><Svg>
            {[[250, 520, 0, '#ffd23a'], [760, 420, 9, '#ff6a5a'], [480, 620, 22, '#6fd0ff'], [880, 640, 34, '#9dff8a'], [220, 420, 42, '#ff9ad0'], [620, 460, 54, '#ffd23a']].map((a, i) => <Fisek key={i} f={f} bas={R(7) - 8 + (a[2] as number)} x={a[0] as number} y={a[1] as number} renk={a[3] as string} r={190} />)}
            <Kisi k={KISI[0]} id="y1" f={f} x={300} olc={1.05} ad={[[0, 'iki_el_ac', 'kahkaha']]} /><Kisi k={KISI[1]} id="y2" f={f} x={560} olc={1.0} ad={[[0, 'salla', 'gulumse']]} /><Kisi k={KISI[2]} id="y3" f={f} x={800} olc={1.05} ad={[[0, 'iki_el_ac', 'saskin']]} /></Svg>
        </S>
        <S f={f} bas={R(8)} son={SON} gecis="whip" a={[P(R(8), 600, 1.16), P(SON, 640, 1.3)]}>
          <Mekan ad="ofis" /><Svg><Yaprak x={808} y={YON} w={245} ust="TAKVİM" gun="?" /><Kisi k={HAL} id="h2" f={f} x={440} olc={1.1} ad={[[0, 'iki_el_ac', 'normal'], [T(8, 2), 'isaret', 'sinsi']]} /></Svg>
        </S>
      </SahneAlani>
      <Yaz f={f} bas={0} son={y0} boy={104}>30 ARALIK 2011</Yaz>
      <Yaz f={f} bas={y0} son={R(1)} boy={104} renk="#ff4a3a">HİÇ YAŞANMADI!</Yaz>
      <Yaz f={f} bas={R(1) + 6} son={sab} boy={96}>PERŞEMBE GECESİ</Yaz>
      <Yaz f={f} bas={sab + 5} son={R(2)} boy={94}>CUMARTESİ SABAHI</Yaz>
      <Yaz f={f} bas={R(2) + 6} son={R(3)} boy={96}>1 GÜN GERİDE</Yaz>
      <Yaz f={f} bas={R(3) + 6} son={R(4)} boy={98}>{'BİRİ İŞTE\nBİRİ TATİLDE'}</Yaz>
      <Yaz f={f} bas={R(4) + 6} son={R(5)} boy={100}>ÇİZGİ KAYDI!</Yaz>
      <Yaz f={f} bas={R(5) + 5} son={R(6)} boy={92} renk="#ff4a3a">{'775 DOĞUM GÜNÜ\nYOK OLDU'}</Yaz>
      <Yaz f={f} bas={R(6) + 6} son={R(7)} boy={96}>{'ÇALIŞMADAN\nMAAŞ!'}</Yaz>
      <Yaz f={f} bas={R(7) + 6} son={R(8)} boy={98}>YENİ YILA İLK!</Yaz>
      <Yaz f={f} bas={R(8) + 6} son={SON + 9} boy={98}>{'SEN HANGİ GÜNÜ\nSİLERDİN?'}</Yaz>
      {(f >= R(2) + 8 && f < R(3)) || (f >= R(4) + 8 && f < R(5)) ? <HalitKucuk frame={f} kelimeler={HKEL} ifadeler={KO} jestler={KJ} x={150} ayak={1440} genislik={200} duygulu /> : null}
      <Filigran frame={f} konumlar={[[90, 470], [640, 560], [120, 640], [600, 480]]} />
      <AbonelikHatirlatma frame={f} bas={R(5) + 14} y={470} />
      <ZeminKarartma /><Altyazi frame={f} />
    </AbsoluteFill>
  );
};
