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
const VK = {donem: 'viktorya' as const, kiyafet: 'gomlek' as const};
const OCHS: Partial<InsanProps> = {...VK, ust: '#33353f', alt: '#3a3a44', ayakkabi: '#1a1410', ten: '#f3cfb2', sacRenk: '#5a4a3e', sac: 'yana', biyik: true, yuz: 'kare', burun: 'genis', en: 1.12};
const STARR: Partial<InsanProps> = {kiyafet: 'gomlek', ust: '#8a4a2a', alt: '#4a4a52', ayakkabi: '#2a1a10', ten: '#ecbd98', sacRenk: '#2a1f19', sac: 'dalgali', sakal: 'kirli', yuz: 'ucgen', burun: 'normal', en: 1.05};
const POLIS: Partial<InsanProps> = {kiyafet: 'polis', ust: '#2a3a5a', alt: '#232c40', ten: '#efc5a3', sacRenk: '#8a4a24', biyik: true, yuz: 'yuvarlak', burun: 'patates', en: 1.15};
const GAR1: Partial<InsanProps> = {...VK, ust: '#1c1c22', alt: '#1c1c22', ten: '#f3cfb2', sacRenk: '#3b2a20', sac: 'silindir', biyik: true, yuz: 'dikdortgen', burun: 'uzun', en: 0.95};
const GAR2: Partial<InsanProps> = {...VK, ust: '#1c1c22', alt: '#1c1c22', ten: '#efc5a3', sacRenk: '#7a4a28', sac: 'silindir', yuz: 'yuvarlak', burun: 'dugme', en: 1.15};
const H: Partial<InsanProps>[] = [
  {...VK, ust: '#6a4a34', alt: '#3a3a44', ten: '#efc5a3', sacRenk: '#8a4a24', sac: 'silindir', sakal: 'dolgun', yuz: 'oval', burun: 'kanca'},
  {...VK, kadin: true, kiyafet: 'uzun_elbise', ust: '#7a2f52', alt: '#e2c27a', ten: '#f6d6bd', sacRenk: '#5a3a24', sac: 'topuz', yuz: 'kalp', burun: 'kalkik'},
  {...VK, ust: '#2f5a4a', alt: '#4a4038', ten: '#f3cfb2', sacRenk: '#c99a52', sac: 'geri', biyik: true, yuz: 'elmas', burun: 'sivri', en: 0.92},
  {...VK, kadin: true, kiyafet: 'uzun_elbise', ust: '#2f5f96', alt: '#d9c7a3', ten: '#f6d6bd', sacRenk: '#b8562e', sac: 'dalgaliUzun', yuz: 'oval', burun: 'dugme'},
];
const HAL: Partial<InsanProps> = {...HALIT, ust: '#a3182a', alt: '#33353f'};
// kalabalık: her biri ayrı kişi, geride küçük
const Kalabalik: React.FC<{f: number; id: string; ifd?: any; poz?: any; y?: number; olc?: number; yer?: [number, number][]}> = ({f, id, ifd = 'kahkaha', poz = 'iki_el_ac', yer = [[210, 0], [395, 1], [585, 2], [775, 3], [930, 0]], olc = 0.62, y = 1330}) => <g>{yer.map(([x, k], i) => <Kisi key={i} k={H[k]} id={id + i} f={f + i * 7} x={x} y={y + (i % 2) * 16} olc={olc} ters={i % 2 === 1} ad={[[0, i % 2 ? 'iki_el_ac' : poz, i % 3 === 2 && ifd === 'kahkaha' ? 'gulumse' : ifd]]} />)}</g>;
// 3D top görseli; ışık halkası yumuşak nefes alır
const Top: React.FC<{f: number; x: number; y: number; r: number; don?: number}> = ({f, x, y, r, don = 0}) => <g transform={`translate(${x} ${y})`}><defs><radialGradient id="hale"><stop offset="0.35" stopColor="#ffd98a" stopOpacity="0.62" /><stop offset="1" stopColor="#ffb84a" stopOpacity="0" /></radialGradient></defs><circle r={r * (2.05 + 0.08 * Math.sin(f * 0.12))} fill="url(#hale)" /><image href={staticFile('topsp.png')} {...{decoding: 'sync'}} x={-r * 1.32} y={-r * 1.32} width={r * 2.64} height={r * 2.64} transform={`rotate(${don})`} /></g>;
const Kar: React.FC<{f: number}> = ({f}) => <g>{[...Array(70)].map((_, i) => { const v = 2.2 + (i % 5) * 0.7, y = ((i * 197 + f * v) % 1700) + 60; return <circle key={i} cx={-150 + ((i * 331) % 1400) + Math.sin(f * 0.04 + i) * 24} cy={y} r={2.5 + (i % 3) * 1.6} fill="#fff" opacity={0.75} />; })}</g>;
const Kul: React.FC<{f: number; bas: number}> = ({f, bas}) => <g>{[...Array(44)].map((_, i) => { const t = f - bas - (i % 11) * 3; if (t < 0) return null; const y = 480 + ((i * 97) % 260) + ((t * (6 + (i % 4))) % 760), x = -40 + ((i * 263) % 1180) + Math.sin(t * 0.1 + i) * 22; return <g key={i}><path d={`M${x} ${y - 26} L${x} ${y}`} stroke="#ff8a3a" strokeWidth={4} opacity={0.5} /><path d={`M${x - 9} ${y} l8 -9 l11 4 l-3 11 l-11 2 Z`} fill={i % 3 ? '#ff7a2a' : '#4a4038'} stroke="#2a1008" strokeWidth={2.5} /></g>; })}</g>;
const Roket: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(18)`}><path d="M0 60 V190" stroke="#a8733a" strokeWidth={11} strokeLinecap="round" /><rect x={-34} y={-70} width={68} height={140} rx={8} fill="#e1261c" stroke="#111" strokeWidth={7} /><path d="M-34 -30 L34 -62 M-34 20 L34 -12 M-34 66 L34 36" stroke="#ffd23a" strokeWidth={13} /><path d="M-42 -66 L0 -138 L42 -66 Z" fill="#2f6ab0" stroke="#111" strokeWidth={7} strokeLinejoin="round" /></g>;
const DX = 752;
const Ip: React.FC<{f: number; x: number; y: number; ty: number}> = ({f, x, y, ty}) => <g><path d={`M${DX + 14} -300 V${ty}`} stroke="#c9a05a" strokeWidth={6} /><path d={`M${x} ${y} Q${(x + DX) / 2} ${y - 160 + Math.sin(f * 0.3) * 8} ${DX + 6} ${380}`} fill="none" stroke="#5a3a18" strokeWidth={13} /><path d={`M${x} ${y} Q${(x + DX) / 2} ${y - 160 + Math.sin(f * 0.3) * 8} ${DX + 6} ${380}`} fill="none" stroke="#d9b06a" strokeWidth={8} strokeDasharray="14 7" strokeDashoffset={f * 2.4} /></g>;
const Isikli: React.FC<{f: number; t: string}> = ({f, t}) => <g transform="translate(6 -607)"><rect x={-52} y={-30} width={104} height={48} rx={9} fill="#2a1608" stroke="#111" strokeWidth={4} /><text y={11} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={40} fill="#ffe27a" stroke="#c9780e" strokeWidth={2.5} paintOrder="stroke">{t}</text>{[...Array(12)].map((_, i) => { const a = i < 6 ? [-45 + i * 18, -26] : [45 - (i - 6) * 18, 14]; return <circle key={i} cx={a[0]} cy={a[1]} r={4.2} fill={(i + Math.floor(f / 7)) % 2 ? '#fff3b0' : '#ffb83a'} />; })}</g>;
const KO: [number, HalitIfade][] = [[0, 'duz'], [satirT(5), 'saskin'], [satirT(6), 'gulen']];
const KJ: [number, HalitJest][] = [[0, 'isaret'], [satirT(5), 'yanak'], [satirT(6), 'isaret']];
const YUKLE = 'topsp.png';
if (typeof window !== 'undefined') { const im = new Image(); im.src = staticFile(YUKLE); im.decode().catch(() => null); }
export const Video: React.FC = () => {
  const f = useCurrentFrame();
  const inis = (a: number, b: number, y0: number, y1: number) => ip(f, [a, b], [y0, y1], Easing.inOut(Easing.quad));
  const o4 = K(4, 6), e7 = K(7, 5), kul = K(2, 6), sayi = 3 - Math.min(3, Math.floor(Math.max(0, f - K(9, 3)) / 13));
  return (
    <AbsoluteFill style={{background: '#0c1024'}}>
      <SahneAlani>
        <S f={f} bas={0} son={R(1) + 14} gecis="yok" a={[{f: 0, x: 620, y: 700, s: 1.16}, {f: K(0, 5), x: 640, y: 800, s: 1.22}, {f: R(1) + 14, x: 640, y: 880, s: 1.3}]}>
          <Mekan ad="kule" /><Svg><Kar f={f} /><Top f={f} x={DX} y={inis(0, R(1), 420, 860)} r={150} /><Kisi k={HAL} id="h1" f={f} x={400} olc={1.1} ad={[[0, 'isaret', 'saskin'], [T(0, 5), 'omuz', 'saskin']]} /></Svg>
        </S>
        <S f={f} bas={R(1)} son={R(2) + 14} gecis="whip" a={[{f: R(1), x: 560, y: 820, s: 1.12}, {f: R(2) + 14, x: 560, y: 760, s: 1.24}]}>
          <Mekan ad="meydan" /><Svg><Kalabalik f={f} id="a" /><Kar f={f} /><Kisi k={H[0]} id="b1" f={f} x={330} olc={0.98} ad={[[0, 'salla', 'gulumse']]} /><Kisi k={H[1]} id="b2" f={f} x={620} olc={0.94} ad={[[0, 'yan', 'gulumse']]} /></Svg>
        </S>
        <S f={f} bas={R(2)} son={kul + 6} gecis="iris" a={[{f: R(2), x: 560, y: 700, s: 1.14}, {f: kul + 6, x: 560, y: 720, s: 1.22}]}>
          <Mekan ad="meydan" /><Svg><Kalabalik f={f} id="c" y={1400} olc={0.72} />{[[330, 460, 0, '#ffd23a'], [760, 380, 8, '#ff6a5a'], [560, 560, 18, '#6fd0ff'], [240, 640, 30, '#9dff8a'], [850, 600, 38, '#ff9ad0']].map((a, i) => <Fisek key={i} f={f} bas={R(2) - 4 + (a[2] as number)} x={a[0] as number} y={a[1] as number} renk={a[3] as string} r={200} y0={900} />)}</Svg>
        </S>
        <S f={f} bas={kul - 8} son={R(3) + 14} gecis="fade" a={[P(kul - 8, 560, 1.16), P(R(3) + 14, 570, 1.32)]}>
          <Mekan ad="meydan" /><Svg><Kalabalik f={f} id="d" ifd="korku" poz="bas_tut" /><Kisi k={H[2]} id="e1" f={f} x={330} olc={1.05} ad={[[0, 'iki_el_ac', 'kahkaha'], [T(2, 8), 'bas_tut', 'korku']]} /><Kisi k={H[3]} id="e2" f={f} x={680} olc={1.0} ters ad={[[0, 'alin', 'saskin'], [T(2, 8), 'bas_tut', 'korku']]} /><Kul f={f} bas={kul - 8} /></Svg>
        </S>
        <S f={f} bas={R(3)} son={R(4) + 14} gecis="whip" a={[P(R(3), 560, 1.2), P(R(4) + 14, 590, 1.36)]}>
          <Mekan ad="meydan" /><Svg><Kar f={f} /><Kisi k={POLIS} id="p1" f={f} x={390} olc={1.12} ad={[[0, 'bel', 'kizgin'], [T(3, 1), 'isaret', 'kizgin']]} />
            {(() => { const s = interpolate(f, [R(3) + 3, R(3) + 10, R(3) + 14], [0, 1.1, 1], sin), u = ip(f, [K(3, 2), K(3, 2) + 9], [0, 1]); return <g transform={`translate(770 1030) scale(${s})`}><rect x={-12} y={150} width={24} height={330} fill="#8a5a2c" stroke="#111" strokeWidth={6} /><circle r={176} fill="#fff" stroke="#111" strokeWidth={8} /><Roket x={6} y={-6} s={0.82} /><circle r={156} fill="none" stroke="#e1261c" strokeWidth={32} strokeDasharray={1} strokeDashoffset={1 - u} pathLength={1} /><path d={`M-110 -110 L${-110 + 220 * u} ${-110 + 220 * u}`} stroke="#e1261c" strokeWidth={32} opacity={u > 0.05 ? 1 : 0} /></g>; })()}</Svg>
        </S>
        <S f={f} bas={R(4)} son={R(5) + 14} gecis="whip" a={[P(R(4), 560, 1.18), {f: o4, x: 620, y: 860, s: 1.18}, {f: R(5) + 14, x: 650, y: 860, s: 1.28}]}>
          <Mekan ad="kule" /><Svg><Kar f={f} /><Top f={f} x={DX} y={inis(o4 - 4, R(5) + 10, 60, 740)} r={150} /><Kisi k={OCHS} id="o1" f={f} x={400} olc={1.12} ad={[[0, 'gogus', 'gulumse'], [T(4, 4), 'isaret', 'sinsi'], [T(4, 8), 'iki_el_ac', 'kahkaha']]} /></Svg>
        </S>
        <S f={f} bas={R(5)} son={R(6) + 14} gecis="iris" a={[P(R(5), 600, 1.16), P(R(6) + 14, 640, 1.34)]}>
          <Mekan ad="demirci" /><Svg><Top f={f} x={861} y={1095} r={158} don={Math.sin(f * 0.06) * 3} /><Kisi k={STARR} id="t1" f={f} x={440} olc={1.1} ad={[[0, 'isaret', 'gulumse'], [T(5, 2), 'alin', 'saskin']]} /></Svg>
        </S>
        <S f={f} bas={R(6)} son={R(7) + 14} gecis="fade" a={[{f: R(6), x: 850, y: 1000, s: 1.5}, {f: R(7) + 14, x: 850, y: 1040, s: 1.95}]}>
          <Mekan ad="demirci" /><Svg><Top f={f} x={861} y={1095} r={158} don={(f - R(6)) * 0.9 - 14} /></Svg>
        </S>
        <S f={f} bas={R(7)} son={e7 + 14} gecis="whip" a={[P(R(7), 520, 1.18), P(e7 + 14, 560, 1.36)]}>
          <Mekan ad="demirci" /><Svg><Top f={f} x={861} y={1095} r={158} /><Kisi k={STARR} id="t2" f={f} x={490} olc={1.13} ad={[[0, 'salla', 'gulumse'], [T(7, 2), 'gogus', 'kahkaha'], [T(7, 4), 'isaret', 'gulumse']]} /></Svg>
        </S>
        <S f={f} bas={e7} son={R(8) + 14} gecis="whip" a={[P(e7, 560, 1.16), P(R(8) + 14, 590, 1.28)]}>
          <Mekan ad="kule" /><Svg><Kar f={f} />{(() => { const ty = inis(e7, R(8) + 14, 480, 860); return <><Ip f={f} x={515} y={1190} ty={ty} /><Top f={f} x={DX} y={ty} r={150} /></>; })()}<Kisi k={H[2]} id="q2" f={f} x={210} olc={1.02} ad={[[0, 'uzat', 'kizgin']]} don={-5 + Math.sin(f * 0.16 + 1) * 3} /><Kisi k={STARR} id="q1" f={f} x={400} olc={1.08} ad={[[0, 'uzat', 'kizgin']]} don={-5 + Math.sin(f * 0.16) * 3} /></Svg>
        </S>
        <S f={f} bas={R(8)} son={R(9) + 14} gecis="iris" a={[P(R(8), 540, 1.16), P(K(8, 3), 560, 1.26), P(R(9) + 14, 580, 1.42)]}>
          <Mekan ad="lokanta" /><Svg><Kisi k={GAR1} id="g1" f={f} x={350} olc={1.08} ad={[[0, 'gogus', 'gulumse'], [T(8, 1), 'salla', 'kahkaha']]}><Isikli f={f} t="1908" /></Kisi><Kisi k={GAR2} id="g2" f={f} x={740} olc={1.05} ters ad={[[0, 'uzat', 'gulumse']]}><g transform="scale(-1 1)"><Isikli f={f + 5} t="1908" /></g></Kisi></Svg>
        </S>
        <S f={f} bas={R(9)} son={SON} gecis="whip" a={[P(R(9), 560, 1.18), P(SON, 580, 1.34)]}>
          <Mekan ad="meydan" /><Svg><Top f={f} x={563} y={inis(R(9), SON, 150, 330)} r={34} /><Kalabalik f={f} id="z" /><Kar f={f} /><Kisi k={HAL} id="h2" f={f} x={420} olc={1.12} ad={[[0, 'iki_el_ac', 'normal'], [T(9, 3), 'isaret', 'saskin']]} />
            {f >= K(9, 3) ? <g transform={`translate(800 1080)`}><circle r={118} fill="#ffd23a" stroke="#111" strokeWidth={10} /><text y={62} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={176} fill="#e1261c" stroke="#111" strokeWidth={9} paintOrder="stroke">{Math.max(1, sayi)}</text></g> : null}</Svg>
        </S>
      </SahneAlani>
      <Yaz f={f} bas={0} son={K(0, 4)} boy={102}>YILBAŞI TOPU</Yaz>
      <Yaz f={f} bas={K(0, 4)} son={R(1)} boy={108} renk="#ff4a3a">SEBEBİ YASAK!</Yaz>
      <Yaz f={f} bas={R(1) + 6} son={R(2)} boy={108}>{'NEW YORK\n1907'}</Yaz>
      <Yaz f={f} bas={R(2) + 6} son={kul - 4} boy={106}>HAVAİ FİŞEK 🎆</Yaz>
      <Yaz f={f} bas={kul} son={R(3)} boy={104} renk="#ff4a3a">KÜL YAĞIYOR!</Yaz>
      <Yaz f={f} bas={K(3, 1)} son={R(4)} boy={118} renk="#ff4a3a">YASAK!</Yaz>
      <Yaz f={f} bas={R(4) + 6} son={o4 - 2} boy={92}>GAZETE PATRONU</Yaz>
      <Yaz f={f} bas={o4} son={R(5)} boy={106}>IŞIKLI TOP!</Yaz>
      <Yaz f={f} bas={K(5, 1)} son={R(6)} boy={120}>317 KİLO!</Yaz>
      <Yaz f={f} bas={R(6) + 5} son={R(7)} boy={112}>100 AMPUL 💡</Yaz>
      <Yaz f={f} bas={R(7) + 6} son={e7} boy={104}>JACOB STARR</Yaz>
      <Yaz f={f} bas={e7 + 5} son={R(8)} boy={106}>HALATLA, ELLE!</Yaz>
      <Yaz f={f} bas={R(8) + 6} son={R(9)} boy={104}>{'ŞAPKADA\n1908'}</Yaz>
      <Yaz f={f} bas={R(9) + 6} son={SON + 9} boy={98}>{'SEN KİMİNLE\nSAYACAKSIN?'}</Yaz>
      {f >= R(5) + 8 && f < R(7) - 2 ? <HalitKucuk frame={f} kelimeler={HKEL} ifadeler={KO} jestler={KJ} x={140} ayak={1440} genislik={190} duygulu /> : null}
      <Filigran frame={f} konumlar={[[90, 470], [640, 560], [120, 640], [600, 480]]} />
      <AbonelikHatirlatma frame={f} bas={R(4) + 14} y={470} />
      <ZeminKarartma /><Altyazi frame={f} />
    </AbsoluteFill>
  );
};
