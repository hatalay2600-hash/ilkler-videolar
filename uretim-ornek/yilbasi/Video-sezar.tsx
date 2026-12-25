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
const BEYAZ = {kiyafet: 'uzun_elbise' as const, ayakkabi: '#7a4a24'};
const SEZAR: Partial<InsanProps> = {...BEYAZ, ust: '#f6f0e2', alt: '#a3182a', ten: '#efc5a3', sacRenk: '#5a4a3e', sac: 'yana', yuz: 'dikdortgen', burun: 'kanca', yuzCizgi: true, duzKas: true};
const SOSI: Partial<InsanProps> = {...BEYAZ, ust: '#3f78a8', alt: '#e2c27a', ten: '#ecbd98', sacRenk: '#c9c4ba', sac: 'kel', sakal: 'dolgun', yuz: 'oval', burun: 'uzun', yuzCizgi: true};
const CIFTCI: Partial<InsanProps> = {...BEYAZ, ust: '#b5894a', alt: '#5a3a24', ten: '#e5b08a', sacRenk: '#3b2a20', sac: 'kivircikKisa', sakal: 'kirli', yuz: 'yuvarlak', burun: 'patates', en: 1.15};
const KADIN: Partial<InsanProps> = {...BEYAZ, kadin: true, ust: '#d98a4a', alt: '#7a2f52', ten: '#f6d6bd', sacRenk: '#7a4a28', sac: 'orgu', yuz: 'kalp', burun: 'kalkik', kolye: true};
const RAH1: Partial<InsanProps> = {...BEYAZ, ust: '#f2ead8', alt: '#7a1a8a', ten: '#f3cfb2', sacRenk: '#8a8a86', sac: 'yanDazlak', yuz: 'kare', burun: 'genis', en: 1.2};
const RAH2: Partial<InsanProps> = {...BEYAZ, ust: '#efe6d0', alt: '#7a1a8a', ten: '#efc5a3', sacRenk: '#4a3a2e', sac: 'geri', yuz: 'ucgen', burun: 'sivri', en: 0.92};
const HAL: Partial<InsanProps> = {...HALIT, ust: '#7a2f52', alt: '#355a8a'};
const Defne: React.FC = () => <g>{[-1, 1].map((s) => [0, 1, 2, 3, 4].map((i) => <ellipse key={s + '' + i} cx={s * (50 - i * 10)} cy={-508 - i * 10} rx={17} ry={8} fill="#d9b23a" stroke="#1a1410" strokeWidth={3} transform={`rotate(${s * (-62 + i * 13)} ${s * (50 - i * 10)} ${-508 - i * 10})`} />))}</g>;
// asılı papirüs takvim: 12 ay + eklenen 3 ay
const AY12 = ['OCAK', 'ŞUBAT', 'MART', 'NİSAN', 'MAYIS', 'HAZİRAN', 'TEMMUZ', 'AĞUSTOS', 'EYLÜL', 'EKİM', 'KASIM', 'ARALIK'];
const Tomar: React.FC<{f: number; x: number; y: number; ek: number[]}> = ({f, x, y, ek}) => {
  const u = ek.map((b) => ip(f, [b, b + 9], [0, 1])), boy = 416 + (u[0] + u[1] + u[2]) * 74;
  return (
    <g transform={`translate(${x} ${y}) rotate(${Math.sin(f * 0.05) * 0.7})`}>
      <rect x={-172} y={8} width={360} height={boy + 14} fill="#1a1008" opacity={0.3} />
      <path d={`M-178 0 H178 L174 ${boy * 0.5} L180 ${boy} H-176 L-180 ${boy * 0.45} Z`} fill="#ecd6a0" stroke="#2a2420" strokeWidth={6} strokeLinejoin="round" />
      {AY12.map((a, i) => { const cx = -86 + (i % 2) * 172, cy = 48 + Math.floor(i / 2) * 62; return <g key={a}><rect x={cx - 78} y={cy - 26} width={156} height={52} rx={8} fill="#f8ebc6" stroke="#7a5a2c" strokeWidth={4} /><text x={cx} y={cy + 11} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={27} fill="#4a2f14">{a}</text></g>; })}
      {u.map((q, i) => q > 0.02 ? <g key={i} transform={`translate(0 ${442 + i * 74}) scale(${interpolate(q, [0, 0.7, 1], [0.4, 1.1, 1])})`}><rect x={-160} y={-31} width={320} height={62} rx={10} fill="#e1261c" stroke="#1a1410" strokeWidth={6} /><text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={38} fill="#fff">+ EK AY</text></g> : null)}
      <rect x={-200} y={-24} width={400} height={32} rx={15} fill="#a8733a" stroke="#2a2420" strokeWidth={5} /><rect x={-200} y={boy - 8} width={400} height={32} rx={15} fill="#a8733a" stroke="#2a2420" strokeWidth={5} />
    </g>
  );
};
const Bugday: React.FC<{f: number; x: number; y: number; s?: number}> = ({f, x, y, s = 1}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(f * 0.07) * 3})`}>{[-34, -18, 0, 18, 34].map((a) => <g key={a} transform={`rotate(${a})`}><path d="M0 0 V-120" stroke="#c9952e" strokeWidth={6} />{[0, 1, 2, 3].map((i) => <g key={i}><ellipse cx={-9} cy={-112 - i * 17} rx={8} ry={13} fill="#efc04a" stroke="#7a5210" strokeWidth={3} transform={`rotate(-24 -9 ${-112 - i * 17})`} /><ellipse cx={9} cy={-112 - i * 17} rx={8} ry={13} fill="#efc04a" stroke="#7a5210" strokeWidth={3} transform={`rotate(24 9 ${-112 - i * 17})`} /></g>)}</g>)}<path d="M-24 -18 H24" stroke="#c0392b" strokeWidth={13} strokeLinecap="round" /></g>;
// çiçekli bayram ipi
const Suslu: React.FC<{f: number; y: number}> = ({f, y}) => <g>{[0, 1, 2, 3].map((i) => { const x0 = -190 + i * 380; return <g key={i}><path d={`M${x0} ${y} Q${x0 + 190} ${y + 95 + Math.sin(f * 0.06 + i) * 7} ${x0 + 380} ${y}`} fill="none" stroke="#5a3a18" strokeWidth={6} />{[1, 2, 3, 4, 5, 6, 7].map((k) => { const u = k / 8, yy = y + 4 * u * (1 - u) * (47 + Math.sin(f * 0.06 + i) * 3.5); return <path key={k} d={`M${x0 + 380 * u - 20} ${yy} h40 l-20 46 Z`} fill={['#e1261c', '#ffd23a', '#2f6ab0', '#f6f0e2'][(k + i) % 4]} stroke="#1a1410" strokeWidth={4} strokeLinejoin="round" />; })}</g>; })}</g>;
const Sapka: React.FC = () => <g transform="translate(4 -520) rotate(8)"><path d="M-40 0 L0 -96 L40 0 Q0 14 -40 0 Z" fill="#ffd23a" stroke="#1a1410" strokeWidth={6} strokeLinejoin="round" /><path d="M-28 -24 L22 -48 M-15 -56 L12 -70" stroke="#e1261c" strokeWidth={9} /><circle cx={0} cy={-98} r={14} fill="#e1261c" stroke="#1a1410" strokeWidth={5} /></g>;
const KO: [number, HalitIfade][] = [[0, 'saskin'], [satirT(5), 'gulen']];
const KJ: [number, HalitJest][] = [[0, 'yanak'], [satirT(5), 'ac']];
export const Video: React.FC = () => {
  const f = useCurrentFrame();
  const e4 = K(4, 5), so = K(4, 2);
  const say = Math.round(ip(f, [2, K(0, 3)], [355, 445]));
  return (
    <AbsoluteFill style={{background: '#1a1410'}}>
      <SahneAlani>
        <S f={f} bas={0} son={R(1) + 14} gecis="yok" a={[P(0, 560, 1.22), P(K(0, 3), 590, 1.34), P(R(1) + 14, 610, 1.42)]}>
          <Mekan ad="forum" /><Svg><Yaprak x={760} y={1070} w={350} ust="BU YIL" gun={String(say)} alt="GÜN" don={Math.sin(f * 0.1) * 1.5} /><Kisi k={SEZAR} id="s1" f={f} x={400} olc={1.12} ad={[[0, 'isaret', 'gulumse'], [T(0, 3), 'iki_el_ac', 'saskin']]}><Defne /></Kisi></Svg>
        </S>
        <S f={f} bas={R(1)} son={R(2) + 14} gecis="whip" a={[P(R(1), 640, 1.13), P(R(2) + 14, 520, 1.2)]}>
          <Mekan ad="forum" /><Svg><Kisi k={KADIN} id="k1" f={f} x={290} olc={0.98} ad={[[0, 'yan', 'gulumse']]} /><Kisi k={CIFTCI} id="c0" f={f} x={530} ad={[[0, 'salla', 'kahkaha']]} /><Kisi k={RAH2} id="r0" f={f} x={790} ters ad={[[0, 'gogus', 'gulumse']]} /></Svg>
        </S>
        <S f={f} bas={R(2)} son={R(3) + 14} gecis="whip" a={[P(R(2), 560, 1.14), P(K(2, 4), 590, 1.24), P(R(3) + 14, 620, 1.36)]}>
          <Mekan ad="tarla" /><Svg><Suslu f={f} y={715} /><Kisi k={KADIN} id="k2" f={f} x={690} olc={1.0} ters ad={[[0, 'iki_el_ac', 'kahkaha'], [T(2, 6), 'alin', 'saskin']]} /><Kisi k={CIFTCI} id="c1" f={f} x={330} olc={1.1} ad={[[0, 'isaret', 'saskin'], [T(2, 5), 'omuz', 'uzgun']]} />
            {(() => { const u = ip(f, [K(2, 4), K(2, 4) + 10], [0, 1]); return <g opacity={u}><g transform="translate(520 860)"><path d="M-128 -70 Q-128 -112 -86 -112 H86 Q128 -112 128 -70 V54 Q128 96 86 96 H-86 Q-128 96 -128 54 Z" fill="#fff" stroke="#111" strokeWidth={7} /><circle cx={-96} cy={130} r={15} fill="#fff" stroke="#111" strokeWidth={6} /><circle cx={-122} cy={166} r={9} fill="#fff" stroke="#111" strokeWidth={5} /></g><Bugday f={f} x={520} y={945} s={0.92} /><Capraz x={520} y={852} r={72} u={ip(f, [K(2, 6), K(2, 6) + 10], [0, 1])} /></g>; })()}</Svg>
        </S>
        <S f={f} bas={R(3)} son={R(4) + 14} gecis="whip" a={[P(R(3), 560, 1.18), P(K(3, 5), 580, 1.26), P(R(4) + 14, 600, 1.38)]}>
          <Mekan ad="forum" /><Svg><Kisi k={RAH1} id="r1" f={f} x={330} olc={1.08} ad={[[0, 'alin', 'uzgun'], [T(3, 4), 'omuz', 'saskin'], [T(3, 6), 'kollar_bagli', 'sinsi']]} /><Kisi k={RAH2} id="r2" f={f} x={690} olc={1.08} ters ad={[[0, 'omuz', 'saskin'], [T(3, 5), 'omzuna', 'sinsi']]} /></Svg>
        </S>
        <S f={f} bas={R(4)} son={so + 14} gecis="iris" a={[P(R(4), 600, 1.15), P(so + 14, 580, 1.3)]}>
          <Mekan ad="salon" /><Svg><Kisi k={SEZAR} id="s2" f={f} x={330} olc={1.12} ad={[[0, 'alin', 'normal'], [T(4, 1), 'isaret', 'gulumse']]}><Defne /></Kisi><Kisi k={SOSI} id="o1" f={f} x={700} olc={1.05} ters ad={[[0, 'gogus', 'gulumse']]} /></Svg>
        </S>
        <S f={f} bas={so} son={R(5) + 14} gecis="fade" a={[P(so, 590, 1.13), P(e4, 620, 1.2), P(R(5) + 14, 640, 1.26)]}>
          <Mekan ad="salon" /><Svg><Tomar f={f} x={790} y={700} ek={[e4 + 2, K(4, 7), K(4, 8)]} /><Kisi k={SOSI} id="o2" f={f} x={420} olc={1.1} ad={[[0, 'isaret', 'gulumse'], [T(4, 5), 'uzat', 'kahkaha']]} /></Svg>
        </S>
        <S f={f} bas={R(5)} son={R(6) + 14} gecis="whip" a={[P(R(5), 560, 1.2), P(R(6) + 14, 580, 1.34)]}>
          <Mekan ad="tarla" /><Svg><Yaprak x={760} y={1080} w={300} ust="HANGİ AY?" gun={String(400 + Math.floor(Math.max(0, f - R(5)) * 1.0))} alt="GÜN" /><Kisi k={CIFTCI} id="c2" f={f} x={410} olc={1.12} ad={[[0, 'bas_tut', 'uzgun']]} /></Svg>
        </S>
        <S f={f} bas={R(6)} son={R(7) + 14} gecis="fade" a={[P(R(6), 560, 1.16), P(R(7) + 14, 590, 1.28)]}>
          <Mekan ad="forum" /><Svg><Kisi k={RAH1} id="r3" f={f} x={250} olc={1.0} ad={[[0, 'bas_tut', 'saskin']]} /><Kisi k={KADIN} id="k3" f={f} x={520} olc={1.0} ad={[[0, 'iki_el_ac', 'saskin']]} /><Kisi k={CIFTCI} id="c3" f={f} x={800} olc={1.05} ad={[[0, 'omuz', 'uzgun']]} />{[0, 1, 2, 3, 4].map((i) => <text key={i} x={200 + i * 170} y={800 + Math.sin(f * 0.13 + i * 1.7) * 26} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={92} fill="#ffd23a" stroke="#111" strokeWidth={14} paintOrder="stroke" transform={`rotate(${Math.sin(f * 0.1 + i) * 12} ${200 + i * 170} 780)`}>?</text>)}</Svg>
        </S>
        <S f={f} bas={R(7)} son={R(8) + 14} gecis="whip" a={[P(R(7), 580, 1.18), P(R(8) + 14, 600, 1.34)]}>
          <Mekan ad="salon" /><Svg><Yaprak x={760} y={1000} w={340} ust="YENİ TAKVİM" gun="1" alt="OCAK" don={(1 - ip(f, [R(7) + 4, R(7) + 16], [0, 1])) * -20} /><Kisi k={SEZAR} id="s3" f={f} x={390} olc={1.12} ad={[[0, 'isaret', 'gulumse'], [T(7, 3), 'bel', 'sinsi']]}><Defne /></Kisi></Svg>
        </S>
        <S f={f} bas={R(8)} son={R(9) + 14} gecis="whip" a={[P(R(8), 580, 1.14), P(R(9) + 14, 610, 1.26)]}>
          <Mekan ad="ofis" /><Svg><Yaprak x={808} y={881} w={240} ust="OCAK" gun="1" alt="YILBAŞI" /><Kisi k={HAL} id="h1" f={f} x={430} olc={1.1} ad={[[0, 'iki_el_ac', 'kahkaha'], [T(8, 4), 'isaret', 'gulumse']]}><Sapka /></Kisi>
            {[...Array(34)].map((_, i) => { const y = ((i * 173 + (f - R(8)) * (5 + (i % 4))) % 1300) + 330; return <rect key={i} x={60 + ((i * 263) % 980) + Math.sin(f * 0.1 + i) * 18} y={y} width={15} height={24} rx={3} fill={['#e1261c', '#ffd23a', '#2f9ad8', '#5ac46a'][i % 4]} transform={`rotate(${f * 9 + i * 40} ${60 + ((i * 263) % 980)} ${y})`} />; })}</Svg>
        </S>
        <S f={f} bas={R(9)} son={SON} gecis="fade" a={[P(R(9), 590, 1.2), P(SON, 640, 1.32)]}>
          <Mekan ad="ofis" /><Svg><Yaprak x={808} y={881} w={245} ust="2026" gun={f > K(9, 2) ? '+80' : '365'} alt="GÜN" /><Kisi k={HAL} id="h2" f={f} x={430} olc={1.1} ad={[[0, 'isaret', 'saskin'], [T(9, 5), 'iki_el_ac', 'normal']]} /></Svg>
        </S>
      </SahneAlani>
      <Yaz f={f} bas={0} son={R(1)} boy={112}>{'445 GÜNLÜK\nYIL!'}</Yaz>
      <Yaz f={f} bas={R(1) + 6} son={R(2)} boy={108}>{'ROMA\nMÖ 46'}</Yaz>
      <Yaz f={f} bas={R(2) + 6} son={K(2, 6)} boy={98}>HASAT BAYRAMI</Yaz>
      <Yaz f={f} bas={K(2, 6)} son={R(3)} boy={110} renk="#ff4a3a">HASAT YOK!</Yaz>
      <Yaz f={f} bas={R(3) + 6} son={K(3, 5)} boy={100}>AY UNUTULMUŞ</Yaz>
      <Yaz f={f} bas={K(3, 5)} son={R(4)} boy={84} renk="#ff4a3a">İŞLERİNE GELMEMİŞ</Yaz>
      <Yaz f={f} bas={R(4) + 6} son={so} boy={116}>SEZAR</Yaz>
      <Yaz f={f} bas={so + 5} son={e4} boy={108}>SOSIGENES</Yaz>
      <Yaz f={f} bas={e4} son={R(5)} boy={118} renk="#ff4a3a">+3 AY!</Yaz>
      <Yaz f={f} bas={R(5) + 5} son={R(6)} boy={108}>BİTMİYOR! 😵</Yaz>
      <Yaz f={f} bas={R(6) + 6} son={R(7)} boy={100}>KARIŞIKLIK YILI</Yaz>
      <Yaz f={f} bas={R(7) + 6} son={R(8)} boy={124}>1 OCAK</Yaz>
      <Yaz f={f} bas={R(8) + 6} son={R(9)} boy={96}>{'YILBAŞI\nSEZAR’DAN'}</Yaz>
      <Yaz f={f} bas={R(9) + 6} son={SON + 9} boy={100}>{'80 GÜN DAHA\nOLSA?'}</Yaz>
      {(f >= R(3) + 8 && f < R(4) - 2) ? <HalitKucuk frame={f} kelimeler={HKEL} ifadeler={KO} jestler={KJ} x={135} ayak={1440} genislik={190} duygulu /> : null}
      <Filigran frame={f} konumlar={[[90, 470], [640, 560], [120, 640], [600, 480]]} />
      <AbonelikHatirlatma frame={f} bas={K(4, 5) - 45} y={470} />
      <ZeminKarartma /><Altyazi frame={f} />
    </AbsoluteFill>
  );
};
