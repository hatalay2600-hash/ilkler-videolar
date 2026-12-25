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
const UZ = {kiyafet: 'uzun_elbise' as const, ayakkabi: '#7a4a24'};
const KRAL: Partial<InsanProps> = {...UZ, ust: '#5a2a7a', alt: '#e2b23c', ten: '#ecbd98', sacRenk: '#1d1512', sac: 'dalgali', sakal: 'dolgun', yuz: 'dikdortgen', burun: 'genis', en: 1.1};
const RAHIP: Partial<InsanProps> = {...UZ, ust: '#f4eddb', alt: '#2f6ab0', ten: '#f3cfb2', sacRenk: '#1d1512', sac: 'kel', yuz: 'oval', burun: 'kanca', kasKalin: 9, yuzCizgi: true};
const H1: Partial<InsanProps> = {...UZ, ust: '#c9702e', alt: '#2f8a5a', ten: '#e5b08a', sacRenk: '#2a1f19', sac: 'uzun', sakal: 'dolgun', yuz: 'yuvarlak', burun: 'patates', en: 1.14};
const H2: Partial<InsanProps> = {...UZ, kadin: true, ust: '#b3305a', alt: '#e2c27a', ten: '#f6d6bd', sacRenk: '#1d1512', sac: 'dalgaliUzun', yuz: 'elmas', burun: 'sivri', kolye: true};
const H3: Partial<InsanProps> = {...UZ, ust: '#3f8aa8', alt: '#c9302a', ten: '#efc5a3', sacRenk: '#3b2a20', sac: 'kivircikKisa', yuz: 'kalp', burun: 'dugme', en: 0.92};
const HAL: Partial<InsanProps> = {...HALIT, ust: '#1f3557', alt: '#8a7a55'};
const TacB: React.FC = () => <g transform="translate(0 -520)"><Tac /></g>;
// tokat anı: yıldızlı vuruş
const Vurus: React.FC<{f: number; bas: number; x: number; y: number}> = ({f, bas, x, y}) => { const t = f - bas; if (t < 0 || t > 20) return null; const s = interpolate(t, [0, 4, 20], [0.4, 1.15, 1.3]), o = interpolate(t, [0, 12, 20], [1, 1, 0]);
  return <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}><path d={[...Array(18)].map((_, i) => { const a = (i / 18) * Math.PI * 2, r = i % 2 ? 50 : i % 4 ? 88 : 108; return `${i ? 'L' : 'M'}${Math.cos(a) * r} ${Math.sin(a) * r}`; }).join(' ') + ' Z'} fill="#ffd23a" stroke="#111" strokeWidth={8} strokeLinejoin="round" /><text y={15} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={42} fill="#e1261c" stroke="#fff" strokeWidth={6} paintOrder="stroke">ŞAK!</text></g>; };
const sars = (f: number, bas: number) => { const t = f - bas; return t < 0 ? 0 : 11 * Math.exp(-t / 9) * Math.cos(t * 0.42); };
// rahip + kral: rahibin eli tokat anında kralın yanağına uzanır
const Tokat: React.FC<{f: number; id: string; t: number; tac: boolean; x?: number; once?: Poz2; sonra?: Poz2}> = ({f, id, t, tac, x = 0}) => {
  const tt = t / 30;
  return <g>
    <g transform={`rotate(${sars(f, t)} ${735 + x} ${AY})`}><Kisi k={KRAL} id={id + 'k'} f={f} x={735 + x} olc={1.08} ters ad={[[0, 'gogus', 'normal'], [tt - 0.05, 'alin', 'saskin']]}>{tac ? <TacB /> : null}</Kisi></g>
    <Kisi k={RAHIP} id={id + 'r'} f={f} x={385 + x + ip(f, [t - 9, t], [0, 70])} olc={1.14} ad={[[0, 'iki_el_ac', 'kizgin'], [tt - 0.32, 'uzat', 'kizgin'], [tt + 0.5, 'bel', 'normal']]} />
    {(() => { const u = ip(f, [t - 6, t], [0, 1]), g = ip(f, [t + 2, t + 9], [1, 0]); return f > t - 6 && f < t + 9 ? <g opacity={g}><path d={`M${560 + x} ${1120} Q${600 + x} ${930} ${560 + x + 110 * u} ${1000 - 5 * u}`} fill="none" stroke="#fff" strokeWidth={16} strokeLinecap="round" opacity={0.55} /></g> : null; })()}
    <Vurus f={f} bas={t} x={672 + x} y={1000} />
  </g>;
};
type Poz2 = undefined;
const Asa: React.FC<{x: number; y: number; don: number}> = ({x, y, don}) => <g transform={`translate(${x} ${y}) rotate(${don})`}><rect x={-9} y={-190} width={18} height={380} rx={8} fill="#e6b53a" stroke="#1a1410" strokeWidth={5} /><circle cy={-206} r={30} fill="#e6b53a" stroke="#1a1410" strokeWidth={6} /><circle cy={-206} r={13} fill="#2f6ab0" stroke="#1a1410" strokeWidth={4} /></g>;
const Yas: React.FC<{f: number; bas: number; x: number; y: number}> = ({f, bas, x, y}) => <g>{[0, 1, 2, 3].map((i) => { const t = f - bas - i * 9; if (t < 0) return null; const u = (t % 30) / 30, s = i % 2 ? 1 : -1; const px = x + s * 24 + (u > 0.35 ? s * 5 * (u - 0.35) : 0), py = y + u * u * 260; return <path key={i} d={`M${px} ${py - 19} Q${px + 14} ${py + 3} ${px} ${py + 10} Q${px - 14} ${py + 3} ${px} ${py - 19} Z`} fill="#6fc8f5" stroke="#1f5f8a" strokeWidth={3.5} opacity={1 - Math.max(0, u - 0.8) * 5} />; })}</g>;
const Bayrak: React.FC<{f: number}> = ({f}) => <g>{[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((i) => { const x = -140 + i * 120, y = 640 + Math.sin(i * 0.52) * 46; return <path key={i} d={`M${x} ${y} h86 l-12 ${74 + Math.sin(f * 0.15 + i) * 8} l-31 -24 l-31 24 Z`} fill={['#e1261c', '#ffd23a', '#f4eddb'][i % 3]} stroke="#1a1410" strokeWidth={5} strokeLinejoin="round" />; })}</g>;
const KO: [number, HalitIfade][] = [[0, 'duz'], [T(6, 2), 'saskin']];
const KJ: [number, HalitJest][] = [[0, 'isaret'], [T(6, 2), 'yanak']];
export const Video: React.FC = () => {
  const f = useCurrentFrame();
  const t0 = K(0, 3), al = K(3, 2), t4 = K(4, 2), dz = K(4, 8), t6 = K(6, 4);
  const u3 = ip(f, [al, al + 14], [0, 1]), a3 = ip(f, [K(3, 3), K(3, 3) + 14], [0, 1]), g6 = ip(f, [R(6) + 2, R(6) + 18], [0, 1]);
  return (
    <AbsoluteFill style={{background: '#1a1008'}}>
      <SahneAlani>
        <S f={f} bas={0} son={R(1) + 14} gecis="yok" a={[P(0, 560, 1.2), P(t0 - 4, 580, 1.3), P(t0 + 6, 610, 1.46), P(R(1) + 14, 610, 1.5)]}>
          <Mekan ad="esagila" /><Svg><Tokat f={f} id="a" t={t0} tac /></Svg>
        </S>
        <S f={f} bas={R(1)} son={R(2) + 14} gecis="whip" a={[P(R(1), 600, 1.34), P(R(2) + 14, 590, 1.18)]}>
          <Mekan ad="esagila" /><Svg><Kisi k={RAHIP} id="b1" f={f} x={400} olc={1.14} ad={[[0, 'bel', 'sinsi'], [T(1, 3), 'isaret', 'normal']]} /><Kisi k={KRAL} id="b2" f={f} x={790} olc={1.08} ters ad={[[0, 'alin', 'uzgun']]}><TacB /></Kisi></Svg>
        </S>
        <S f={f} bas={R(2)} son={R(3) + 14} gecis="whip" a={[P(R(2), 520, 1.13), P(R(3) + 14, 560, 1.24)]}>
          <Mekan ad="kapi" /><Svg><Bayrak f={f} /><Kisi k={H1} id="c1" f={f} x={270} olc={1.04} ad={[[0, 'iki_el_ac', 'kahkaha']]} /><Kisi k={H2} id="c2" f={f} x={540} olc={0.99} ad={[[0, 'salla', 'gulumse']]} /><Kisi k={H3} id="c3" f={f} x={800} olc={1.03} ad={[[0, 'iki_el_ac', 'kahkaha']]} ters />
            {[...Array(26)].map((_, i) => { const y = ((i * 173 + (f - R(2)) * (4 + (i % 3))) % 1200) + 420, x = 40 + ((i * 263) % 1000) + Math.sin(f * 0.08 + i) * 26; return <ellipse key={i} cx={x} cy={y} rx={12} ry={7} fill={['#ff8fb0', '#fff', '#ffd23a'][i % 3]} stroke="#7a3a4a" strokeWidth={2} transform={`rotate(${f * 6 + i * 40} ${x} ${y})`} />; })}</Svg>
        </S>
        <S f={f} bas={R(3)} son={R(4) + 14} gecis="whip" a={[P(R(3), 580, 1.18), P(al, 590, 1.28), P(R(4) + 14, 570, 1.34)]}>
          <Mekan ad="esagila" /><Svg><Kisi k={KRAL} id="d2" f={f} x={760} olc={1.08} ters ad={[[0, 'bel', 'normal'], [T(3, 3), 'gogus', 'saskin']]} /><Kisi k={RAHIP} id="d1" f={f} x={360} olc={1.14} ad={[[0, 'isaret', 'normal'], [T(3, 2), 'uzat', 'sinsi']]} />
            <g transform={`translate(${760 - 205 * u3} ${AY - 561 + 276 * u3 - 190 * Math.sin(Math.PI * u3)}) rotate(${-u3 * 20})`}><Tac s={1.08} /></g><Asa x={880 - 610 * a3} y={1230 - 200 * Math.sin(Math.PI * a3)} don={a3 * -372} /></Svg>
        </S>
        <S f={f} bas={R(4)} son={dz - 6 + 14} gecis="fade" a={[P(R(4), 580, 1.3), P(t4 + 8, 610, 1.44), P(dz + 8, 600, 1.42)]}>
          <Mekan ad="esagila" /><Svg>{f < K(4, 3) ? <Tokat f={f} id="e" t={t4} tac={false} /> : <g><g transform={`rotate(${-9 - Math.sin(f * 0.6) * 1.5} 730 ${AY})`}><Kisi k={KRAL} id="e2" f={f} x={730} olc={1.08} ters ad={[[0, 'iki_el_ac', 'korku']]} /></g><Kisi k={RAHIP} id="e1" f={f} x={455} olc={1.14} ad={[[0, 'uzat', 'kizgin']]} /><g transform={`translate(${578 + Math.sin(f * 0.6) * 5} 985)`}><path d="M-14 -40 q-40 40 0 80 M14 -34 q-26 34 0 68" stroke="#ffd23a" strokeWidth={9} fill="none" strokeLinecap="round" /></g></g>}</Svg>
        </S>
        <S f={f} bas={dz - 6} son={R(6) + 14} gecis="iris" a={[P(dz - 6, 560, 1.14), P(R(5), 550, 1.24), P(R(6) + 14, 540, 1.4)]}>
          <Mekan ad="esagila" /><Svg><Kisi k={RAHIP} id="g1" f={f} x={250} olc={1.08} ad={[[0, 'isaret', 'normal'], [satirT(5), 'kollar_bagli', 'normal']]} />
            <defs><clipPath id="diz"><rect x={0} y={0} width={1300} height={AY + 6} /></clipPath></defs><ellipse cx={540} cy={AY + 4} rx={165} ry={18} fill="#1a1008" opacity={0.35} /><g clipPath="url(#diz)"><Kisi k={KRAL} id="g2" f={f} x={540} y={AY + ip(f, [dz, dz + 12], [0, 185])} olc={1.12} golge={false} ad={[[0, 'yan', 'uzgun'], [T(4, 9), 'yalvar', 'uzgun'], [T(5, 1), 'iki_el_ac', 'saskin'], [T(5, 4), 'gogus', 'normal']]} /></g><path d={`M${540 - 150 * ip(f, [dz, dz + 12], [0.4, 1])} ${AY + 8} Q${540 - 120} ${AY - 34} ${540 - 88} ${AY - 26} H${540 + 88} Q${540 + 120} ${AY - 34} ${540 + 150 * ip(f, [dz, dz + 12], [0.4, 1])} ${AY + 8} Q540 ${AY + 26} ${540 - 150 * ip(f, [dz, dz + 12], [0.4, 1])} ${AY + 8} Z`} fill="#4d2368" stroke="#1a1410" strokeWidth={5} strokeLinejoin="round" opacity={f > dz + 4 ? 1 : 0} /></Svg>
        </S>
        <S f={f} bas={R(6)} son={R(7) + 14} gecis="whip" a={[P(R(6), 580, 1.2), P(t6 - 4, 600, 1.3), P(t6 + 6, 620, 1.48), P(R(7) + 14, 620, 1.52)]}>
          <Mekan ad="esagila" /><Svg>{f < K(6, 2) - 3 ? <g><Kisi k={KRAL} id="i2" f={f} x={735} olc={1.08} ters ad={[[0, 'gogus', 'gulumse']]} /><Kisi k={RAHIP} id="i1" f={f} x={385} olc={1.14} ad={[[0, 'uzat', 'gulumse']]} /><g transform={`translate(${590 + 145 * g6} ${1200 - 263 * g6 - 160 * Math.sin(Math.PI * g6)})`}><Tac s={1.08} /></g></g> : <Tokat f={f} id="j" t={t6} tac />}</Svg>
        </S>
        <S f={f} bas={R(7)} son={R(8) + 14} gecis="iris" a={[{f: R(7), x: 560, y: 1010, s: 1.7}, {f: K(7, 3), x: 555, y: 1020, s: 1.95}, {f: R(8) + 14, x: 555, y: 1060, s: 1.6}]}>
          <Mekan ad="esagila" /><Svg><Kisi k={KRAL} id="l1" f={f} x={550} olc={1.12} ad={[[0, 'yan', 'uzgun'], [T(7, 3), 'iki_el_ac', 'kahkaha']]}><TacB /></Kisi><Yas f={f} bas={R(7) + 6} x={552} y={1010} /></Svg>
        </S>
        <S f={f} bas={R(8)} son={R(9) + 14} gecis="whip" a={[{f: R(8), x: 540, y: 980, s: 1.6}, {f: R(9) + 14, x: 540, y: 960, s: 2.1}]}>
          <Mekan ad="esagila" filtre="saturate(1.25) contrast(1.12) hue-rotate(-14deg) brightness(0.82)" /><Svg>{[0, 1, 2, 3].map((i) => { const u = ((f - R(8)) * 0.035 + i / 4) % 1; return <circle key={i} cx={540} cy={905} r={120 + u * 420} fill="none" stroke="#ff4a2a" strokeWidth={14 * (1 - u)} opacity={(1 - u) * 0.75} />; })}</Svg>
        </S>
        <S f={f} bas={R(9)} son={R(10) + 14} gecis="whip" a={[P(R(9), 540, 1.2), P(R(10) + 14, 560, 1.4)]}>
          <Mekan ad="kapi" /><Svg><Kisi k={HAL} id="h1" f={f} x={540} olc={1.14} ad={[[0, 'gogus', 'kahkaha'], [T(9, 2), 'alin', 'uzgun']]} /><Yas f={f} bas={K(9, 3)} x={545} y={1000} /></Svg>
        </S>
        <S f={f} bas={R(10)} son={SON} gecis="fade" a={[P(R(10), 560, 1.2), P(SON, 580, 1.36)]}>
          <Mekan ad="esagila" /><Svg><Kisi k={RAHIP} id="m1" f={f} x={260} olc={1.1} ad={[[0, 'bel', 'sinsi']]} /><Kisi k={HAL} id="h2" f={f} x={640} olc={1.12} ad={[[0, 'bel', 'normal'], [T(10, 4), 'iki_el_ac', 'saskin']]}><TacB /></Kisi></Svg>
        </S>
      </SahneAlani>
      <Yaz f={f} bas={0} son={t0} boy={112}>BABİL YILBAŞI</Yaz>
      <Yaz f={f} bas={t0} son={R(1)} boy={112} renk="#ff4a3a">KRALA TOKAT!</Yaz>
      <Yaz f={f} bas={R(1) + 6} son={R(2)} boy={106}>BAŞRAHİPTEN</Yaz>
      <Yaz f={f} bas={R(2) + 6} son={R(3)} boy={106}>{'11 GÜN\nKUTLAMA'}</Yaz>
      <Yaz f={f} bas={R(3) + 6} son={al} boy={116}>5. GÜN</Yaz>
      <Yaz f={f} bas={al} son={R(4)} boy={104} renk="#ff4a3a">TACI GİTTİ!</Yaz>
      <Yaz f={f} bas={K(4, 3)} son={dz - 4} boy={104}>KULAĞI ÇEKİLDİ</Yaz>
      <Yaz f={f} bas={dz} son={R(5)} boy={106}>DİZ ÇÖKTÜ</Yaz>
      <Yaz f={f} bas={R(5) + 5} son={R(6)} boy={96}>{'“KÖTÜLÜK\nETMEDİM”'}</Yaz>
      <Yaz f={f} bas={R(6) + 6} son={t6} boy={106}>TACI GERİ</Yaz>
      <Yaz f={f} bas={t6} son={R(7)} boy={92} renk="#ff4a3a">BİR TOKAT DAHA!</Yaz>
      <Yaz f={f} bas={R(7) + 6} son={R(8)} boy={104}>AĞLARSA İYİ 😭</Yaz>
      <Yaz f={f} bas={R(8) + 6} son={R(9)} boy={104} renk="#ff4a3a">TANRI KIZGIN!</Yaz>
      <Yaz f={f} bas={R(9) + 6} son={R(10)} boy={98}>{'BEN HEMEN\nAĞLARDIM'}</Yaz>
      <Yaz f={f} bas={R(10) + 6} son={SON + 9} boy={104}>{'SEN DAYANIR\nMIYDIN?'}</Yaz>
      {f >= R(3) + 8 && f < R(4) - 2 ? <HalitKucuk frame={f} kelimeler={HKEL} ifadeler={KO} jestler={KJ} x={120} ayak={1440} genislik={180} duygulu /> : null}
      <Filigran frame={f} konumlar={[[90, 470], [640, 560], [120, 640], [600, 480]]} />
      <AbonelikHatirlatma frame={f} bas={R(5) + 10} y={480} />
      <ZeminKarartma /><Altyazi frame={f} />
    </AbsoluteFill>
  );
};
