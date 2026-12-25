import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {cizelge, HALIT, Ifade, Insan, InsanProps, Poz} from './Insan';
import {HalitKucuk, HalitJest} from './HalitKucuk';
import {HalitIfade} from './HalitSunucu';
import {AbonelikHatirlatma, Altyazi, Anahtar, Filigran, Gecis, Kamera, SANS, Sahne, SahneAlani, ZeminKarartma} from './Ogeler';
import {HKEL} from './kelimeler';
import {kare, kelimeT, satirT, SURE_SN} from './zaman';

const R = (i: number) => kare(satirT(i));
const K = (s: number, n: number) => kare(kelimeT(s, n));
const T = kelimeT;
const SON = kare(SURE_SN);
const sin = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ip = (f: number, a: number[], b: number[], e: (t: number) => number = Easing.inOut(Easing.cubic)) => interpolate(f, a, b, {...sin, easing: e});

// 3D mekân: insanlı sahnelerde 1500x2000 (dünya: -210,-40), cihaz sahnelerinde 1080x1920
const Mekan: React.FC<{ad: string; genis?: boolean}> = ({ad, genis}) => <Img src={staticFile(ad + '.jpg')} style={{position: 'absolute', maxWidth: 'none', ...(genis ? {left: -210, top: -40, width: 1500, height: 2000} : {left: 0, top: 0, width: 1080, height: 1920})}} />;
const Svg: React.FC<{children: React.ReactNode}> = ({children}) => <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>{children}</svg>;
const S: React.FC<{f: number; bas: number; son: number; gecis: Gecis; a: Anahtar[]; children: React.ReactNode}> = ({f, bas, son, gecis, a, children}) => (
  <Sahne frame={f} bas={bas} son={son} gecis={gecis}><Kamera frame={f} a={a}>{children}</Kamera></Sahne>
);
const AY = 1500; // insanlı sahnelerde ayak çizgisi (dünya)
const P = (f: number, x: number, s: number): Anahtar => ({f, x, y: AY - 700 / s, s});

const Tanim: React.FC = () => (
  <defs>
    <linearGradient id="gA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff0b8" /><stop offset="0.35" stopColor="#e8b13c" /><stop offset="1" stopColor="#7d4a0e" /></linearGradient>
    <linearGradient id="gS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#bfe6fb" stopOpacity="0.75" /><stop offset="0.35" stopColor="#ffffff" stopOpacity="0.95" /><stop offset="1" stopColor="#6fb9e6" stopOpacity="0.8" /></linearGradient>
    <radialGradient id="gP" cx="0.35" cy="0.3" r="0.9"><stop offset="0" stopColor="#fff3c4" /><stop offset="0.45" stopColor="#efb93f" /><stop offset="1" stopColor="#96600f" /></radialGradient>
  </defs>
);
// eski Yunan parası: baykuş kabartmalı
const Para: React.FC<{x: number; y: number; r: number; don?: number; yan?: number}> = ({x, y, r, don = 0, yan = 1}) => (
  <g transform={`translate(${x} ${y}) rotate(${don}) scale(${(Math.abs(yan) < 0.16 ? 0.16 : yan) * r / 50} ${r / 50})`}>
    <circle r={50} fill="#6b420b" cx={4} cy={4} /><path d="M-49 6 Q-51 -30 -20 -46 Q18 -56 42 -27 Q57 6 38 34 Q10 57 -22 45 Q-45 32 -49 6 Z" fill="url(#gP)" stroke="#5c3808" strokeWidth={4} />
    <circle r={38} fill="none" stroke="#a87418" strokeWidth={3} strokeDasharray="4 6" />
    <path d="M-15 22 Q-24 -4 -14 -22 L-6 -16 L6 -16 L14 -22 Q24 -4 15 22 Q0 32 -15 22 Z" fill="#c78a20" stroke="#6b420b" strokeWidth={3} />
    <circle cx={-6} cy={-6} r={5.5} fill="#fff0b8" stroke="#6b420b" strokeWidth={2.5} /><circle cx={7} cy={-6} r={5.5} fill="#fff0b8" stroke="#6b420b" strokeWidth={2.5} /><path d="M-2 1 L0 7 L3 1 Z" fill="#6b420b" />
  </g>
);
// akan su: basA'da ağızdan başlar, dibe iner; basK'da kesilir
const Akan: React.FC<{f: number; x: number; y0: number; y1: number; w: number; basA: number; basK?: number}> = ({f, x, y0, y1, w, basA, basK = 1e9}) => {
  if (f < basA || f > basK + 9) return null;
  const alt = y0 + (y1 - y0) * ip(f, [basA, basA + 7], [0, 1], Easing.in(Easing.quad)), ust = y0 + (y1 - y0) * ip(f, [basK, basK + 9], [0, 1], Easing.in(Easing.quad));
  if (alt - ust < 3) return null;
  const n = 14, L: string[] = [], Rr: string[] = [];
  for (let i = 0; i <= n; i++) { const y = ust + (alt - ust) * i / n, g = w * (0.5 - 0.13 * Math.min(1, (y - y0) / 120)) + Math.sin(y * 0.05 - f * 0.9) * w * 0.05, k = Math.sin(y * 0.021 - f * 0.55) * w * 0.05; L.push(`${x + k - g} ${y}`); Rr.unshift(`${x + k + g} ${y}`); }
  const dibe = alt >= y1 - 2;
  return (
    <g>
      <path d={`M${L.join(' L')} L${Rr.join(' L')} Z`} fill="url(#gS)" />
      {[0, 1, 2].map((i) => { const u = ((f * 0.09 + i / 3) % 1); const y = ust + (alt - ust) * u; return <path key={i} d={`M${x + (i - 1) * w * 0.17} ${y} v${Math.min(w * 1.3, alt - y)}`} stroke="#fff" strokeWidth={w * 0.09} strokeLinecap="round" opacity={0.8} />; })}
      {dibe ? [0, 1, 2].map((i) => { const u = ((f * 0.045 + i / 3) % 1); return <ellipse key={i} cx={x} cy={y1} rx={w * (0.5 + u * 2.6)} ry={w * (0.12 + u * 0.55)} fill="none" stroke="#fff" strokeWidth={w * 0.09} opacity={0.75 * (1 - u)} />; }) : null}
      {dibe ? [0, 1, 2, 3, 4].map((i) => { const u = ((f * 0.07 + i * 0.2) % 1); const a = (i - 2) * 0.55; return <circle key={i} cx={x + Math.sin(a) * w * 2.4 * u} cy={y1 - Math.sin(u * Math.PI) * w * 1.5} r={w * 0.11 * (1.2 - u)} fill="#eaf8ff" opacity={0.9} />; }) : null}
    </g>
  );
};
const Yaz: React.FC<{f: number; bas: number; son: number; boy?: number; renk?: string; children: React.ReactNode}> = ({f, bas, son, boy = 96, renk = '#ffd23a', children}) => {
  if (f < bas || f >= son) return null;
  const s = interpolate(f, [bas, bas + 5, bas + 9], [0.75, 1.06, 1], sin), o = Math.min(interpolate(f, [bas, bas + 4], [0, 1], sin), interpolate(f, [son - 5, son], [1, 0], sin));
  return <div style={{position: 'absolute', left: 30, right: 30, top: 205, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: boy, lineHeight: 1.04, color: renk, WebkitTextStroke: '20px #111', paintOrder: 'stroke fill', textShadow: '0 7px 0 rgba(0,0,0,0.45)', transform: `scale(${s})`, opacity: o, whiteSpace: 'pre-line'}}>{children}</div>;
};

// kadro: herkes farklı yüz/beden, İskenderiye'nin Yunan kıyafeti
const KISI: Partial<InsanProps>[] = [
  {kiyafet: 'uzun_elbise', ust: '#e9dcc0', alt: '#b0382c', ayakkabi: '#8a5a30', ten: '#efc5a3', sacRenk: '#3b2a20', sac: 'kivircikKisa', yuz: 'yuvarlak', burun: 'patates', en: 1.16},
  {kiyafet: 'uzun_elbise', ust: '#f2ead8', alt: '#2f5f96', ayakkabi: '#7a4a24', ten: '#f3cfb2', sacRenk: '#b9b4ab', sac: 'yanDazlak', sakal: 'dolgun', yuz: 'dikdortgen', burun: 'kanca', yuzCizgi: true},
  {kadin: true, kiyafet: 'uzun_elbise', ust: '#3f78b5', alt: '#e2c27a', ayakkabi: '#8a5a30', ten: '#f6d6bd', sacRenk: '#5a3a24', sac: 'topuz', yuz: 'kalp', burun: 'dugme', kolye: true},
];
const Kisi: React.FC<{i: number; id: string; f: number; x: number; olc?: number; ters?: boolean; ad: [number, Poz, Ifade][]; ek?: Partial<InsanProps>}> = ({i, id, f, x, olc = 1.06, ters, ad, ek}) => (
  <g>
    <ellipse cx={x} cy={AY + 3} rx={105 * olc} ry={13} fill="#1a1008" opacity={0.3} />
    <g transform={ters ? `translate(${2 * x} 0) scale(-1 1)` : undefined}><Insan id={id} frame={f} {...(i < 0 ? HALIT : KISI[i])} tohum={i * 3 + 5} x={x} y={AY} olcek={olc} {...cizelge(f, ad)} {...ek} /></g>
  </g>
);
// Heron'un çizimi: papirüs levha
const Papirus: React.FC<{f: number; x: number; y: number; bas: number}> = ({f, x, y, bas}) => {
  const c = (a: number, b: number) => ({strokeDasharray: 1, strokeDashoffset: 1 - ip(f, [bas + a, bas + b], [0, 1]), pathLength: 1});
  return (
    <g transform={`translate(${x} ${y}) rotate(${2 + Math.sin(f * 0.07) * 0.8})`}>
      <rect x={-165} y={-215} width={340} height={440} rx={10} fill="#1a1008" opacity={0.3} />
      <path d="M-172 -222 L168 -226 L172 -60 L168 40 L172 214 L-166 218 L-172 90 L-167 -40 Z" fill="#ead29a" stroke="#2a2420" strokeWidth={6} strokeLinejoin="round" />
      {[...Array(11)].map((_, i) => <path key={i} d={`M-160 ${-195 + i * 38} H160`} stroke="#c9a963" strokeWidth={2} opacity={0.55} />)}
      <rect x={-184} y={-244} width={366} height={30} rx={14} fill="#a8733a" stroke="#2a2420" strokeWidth={5} /><rect x={-184} y={204} width={366} height={30} rx={14} fill="#a8733a" stroke="#2a2420" strokeWidth={5} />
      <g fill="none" stroke="#5a2f14" strokeWidth={8} strokeLinecap="round" strokeLinejoin="round">
        <path {...c(0, 22)} d="M-50 -150 L-58 -120 Q-125 -70 -118 20 Q-105 120 -40 140 L40 140 Q105 120 118 20 Q125 -70 58 -120 L50 -150" />
        <path {...c(12, 26)} d="M0 135 V-30" /><path {...c(18, 32)} d="M-78 -36 L70 -24" /><path {...c(26, 38)} d="M68 -24 V70 M50 72 H86" /><path {...c(32, 46)} d="M68 104 H150 L160 122" />
        <path {...c(6, 18)} stroke="#2f6aa0" strokeWidth={6} d="M-112 50 q14 -10 28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0" />
      </g>
      <g opacity={ip(f, [bas + 30, bas + 38], [0, 1])}><circle cx={-62} cy={-168} r={17} fill="#e0a52e" stroke="#5a2f14" strokeWidth={5} /></g>
    </g>
  );
};
// kesit: 400 px = 1 birim; x=508+400X, y=1208-400Z
const Duzenek: React.FC<{f: number; dus: number; egil: number; ak: number; kay: number; kapan: number; kes: number}> = ({f, dus, egil, ak, kay, kapan, kes}) => {
  const yay = (t: number) => 1 - Math.exp(-t * 5) * Math.cos(t * 9);
  const A = -15 * (f < egil ? 0 : yay((f - egil) / 14)) * (f < kapan ? 1 : Math.max(0, 1 - yay((f - kapan) / 14))) - (f < kapan ? 0 : Math.sin((f - kapan) * 0.7) * Math.exp(-(f - kapan) / 7));
  const a = (A * Math.PI) / 180, px = 508, py = 710, sol = 134, sag = 186;
  const lx = px - sol * Math.cos(a), ly = py - sol * Math.sin(a), rx = px + sag * Math.cos(a), ry = py + sag * Math.sin(a);
  const kalk = ry - py; // negatif = yukarı
  const kap = 992 + Math.min(0, kalk);
  let cx = lx + 6, cy = ly - 30, don = A, yan = 1;
  if (f < dus) { const u = ip(f, [dus - 13, dus], [0, 1], Easing.in(Easing.quad)); cx = 384; cy = 235 + (py - 30 - 235) * u; don = u * 200; yan = Math.cos(u * 5); }
  if (f >= kay) { const u = (f - kay) / 12; const uu = Math.min(1, u); cx = lx + 6 - 118 * uu; cy = Math.min(1112, ly - 30 + 30 * uu + 390 * Math.max(0, u - 0.45) ** 2); don = -u * 150; if (cy >= 1112) don = -90; yan = cy >= 1112 ? 1 : Math.cos(u * 4); }
  const suya = kay + 17;
  return (
    <g>
      {/* çubuk ve kapak */}
      <path d={`M${rx} ${ry} L692 ${kap - 14}`} stroke="#5c3808" strokeWidth={13} /><path d={`M${rx} ${ry} L692 ${kap - 14}`} stroke="#e8b13c" strokeWidth={7} />
      <rect x={640} y={kap - 16} width={104} height={22} rx={7} fill="url(#gA)" stroke="#5c3808" strokeWidth={4} />
      {f > ak - 4 && f < kes + 4 ? [0, 1, 2, 3, 4, 5].map((i) => { const u = (f * 0.06 + i / 6) % 1, s = i % 2 ? 1 : -1; return <circle key={i} cx={692 + s * (70 - 60 * Math.min(1, u * 1.6))} cy={985 + 55 * u} r={6} fill="#e6f7ff" opacity={0.85 * Math.sin(u * Math.PI)} />; }) : null}
      {/* kol */}
      <g transform={`rotate(${A} ${px} ${py})`}>
        <rect x={px - sol - 10} y={py - 12} width={sol + sag + 20} height={24} rx={11} fill="url(#gA)" stroke="#5c3808" strokeWidth={5} />
        <path d={`M${px - sol - 62} ${py - 12} h112 q-6 26 -56 26 t-56 -26 Z`} fill="url(#gA)" stroke="#5c3808" strokeWidth={5} strokeLinejoin="round" />
      </g>
      <circle cx={px} cy={py} r={25} fill="url(#gP)" stroke="#5c3808" strokeWidth={5} /><circle cx={px} cy={py} r={8} fill="#5c3808" />
      <circle cx={rx} cy={ry} r={11} fill="url(#gP)" stroke="#5c3808" strokeWidth={4} />
      {f >= dus - 13 ? <Para x={cx} y={cy} r={38} don={don} yan={yan} /> : null}
      {f >= suya && f < suya + 16 ? [0, 1, 2, 3, 4].map((i) => { const u = (f - suya) / 16; return <circle key={i} cx={lx - 112 + (i - 2) * 34 * u} cy={900 - Math.sin(u * Math.PI) * (60 - Math.abs(i - 2) * 14)} r={8 * (1 - u * 0.6)} fill="#cfeeff" stroke="#3a86b8" strokeWidth={2} />; }) : null}
      <Akan f={f} x={946} y0={1140} y1={1272} w={34} basA={ak} basK={kes} />
    </g>
  );
};
const Not: React.FC<{f: number; bas: number; son: number; x: number; y: number; ux: number; uy: number; t: string}> = ({f, bas, son, x, y, ux, uy, t}) => {
  if (f < bas || f > son) return null;
  const s = interpolate(f, [bas, bas + 5, bas + 8], [0.4, 1.1, 1], sin) * interpolate(f, [son - 5, son], [1, 0], sin), w = t.length * 32 + 46;
  return <g><path d={`M${x} ${y} L${ux} ${uy}`} stroke="#111" strokeWidth={9} opacity={s} /><path d={`M${x} ${y} L${ux} ${uy}`} stroke="#ffd23a" strokeWidth={5} opacity={s} /><circle cx={ux} cy={uy} r={10 * s} fill="#ffd23a" stroke="#111" strokeWidth={4} /><g transform={`translate(${x} ${y}) scale(${s})`}><rect x={-w / 2} y={-34} width={w} height={68} rx={16} fill="#ffd23a" stroke="#111" strokeWidth={6} /><text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={46} fill="#111">{t}</text></g></g>;
};
// otomat.jpg ölçüleri
const YUVA: [number, number] = [540, 365], MUS: [number, number] = [540, 1092], TEK = 1385;
const Dus: React.FC<{f: number; bas: number}> = ({f, bas}) => { const u = ip(f, [bas, bas + 11], [0, 1], Easing.in(Easing.quad)); return f < bas + 12 ? <g clipPath="url(#ust)"><Para x={YUVA[0]} y={YUVA[1] - 210 + 270 * u} r={56} yan={0.75 + 0.25 * Math.cos(u * 6)} don={u * 90} /></g> : null; };

const KO: [number, HalitIfade][] = [[0, 'duz'], [satirT(4), 'merakli'], [satirT(6), 'duz'], [T(6, 5), 'saskin']];
const KJ: [number, HalitJest][] = [[0, 'isaret'], [satirT(6), 'dusun'], [T(6, 5), 'ac']];

export const Video: React.FC = () => {
  const f = useCurrentFrame();
  const d = K(4, 4), t9 = K(9, 5);
  return (
    <AbsoluteFill style={{background: '#14181a'}}>
      <svg width={0} height={0} style={{position: 'absolute'}}><Tanim /><defs><clipPath id="ust"><rect x={0} y={-600} width={1080} height={600 + YUVA[1]} /></clipPath><clipPath id="ust2"><rect x={0} y={0} width={1400} height={925} /><rect x={0} y={0} width={800} height={1900} /></clipPath></defs></svg>
      <SahneAlani>
        <S f={f} bas={0} son={R(1) + 14} gecis="yok" a={[{f: 0, x: 540, y: 600, s: 1.16}, {f: 14, x: 540, y: 700, s: 1.12}, {f: K(0, 2) - 2, x: 540, y: 700, s: 1.14}, {f: K(0, 2) + 12, x: 540, y: 900, s: 1.24}, {f: R(1) + 14, x: 540, y: 905, s: 1.3}]}>
          <Mekan ad="otomat" /><Svg><Akan f={f} x={MUS[0]} y0={MUS[1]} y1={TEK} w={40} basA={K(0, 2) - 8} /><Dus f={f} bas={3} /></Svg>
        </S>
        <S f={f} bas={R(1)} son={R(2) + 14} gecis="whip" a={[P(R(1), 640, 1.13), P(R(1) + 22, 690, 1.24), P(R(2) + 14, 700, 1.3)]}>
          <Mekan ad="tapinak" genis /><Svg><Akan f={f} x={862} y0={1171} y1={1275} w={13} basA={0} /><Kisi i={0} id="a1" f={f} x={500} ad={[[0, 'alin', 'saskin'], [T(1, 1), 'isaret', 'saskin']]} /></Svg>
        </S>
        <S f={f} bas={R(2)} son={K(2, 4) + 14} gecis="whip" a={[P(R(2), 520, 1.13), P(R(2) + 30, 560, 1.22), P(K(2, 4) + 14, 590, 1.3)]}>
          <Mekan ad="atolye" genis /><Svg><Kisi i={1} id="h1" f={f} x={330} olc={1.1} ad={[[0, 'gogus', 'gulumse'], [T(2, 1), 'isaret', 'gulumse'], [T(2, 3), 'uzat', 'sinsi']]} /><Papirus f={f} x={760} y={1130} bas={R(2) + 4} /></Svg>
        </S>
        <S f={f} bas={K(2, 4)} son={R(3) + 14} gecis="fade" a={[P(K(2, 4), 520, 1.13), P(R(3) + 14, 600, 1.22)]}>
          <Mekan ad="tapinak" genis /><Svg><Kisi i={2} id="k1" f={f} x={330} olc={1.0} ad={[[0, 'yan', 'gulumse'], [T(2, 6), 'isaret', 'gulumse']]} /></Svg>
        </S>
        <S f={f} bas={R(3)} son={R(4) + 14} gecis="whip" a={[P(R(3), 640, 1.2), P(K(3, 2), 690, 1.32), P(R(4) + 14, 740, 1.46)]}>
          <Mekan ad="tapinak" genis /><Svg>
            <Kisi i={0} id="a2" f={f} x={530} ad={[[0, 'uzat', 'gulumse'], [T(3, 3), 'isaret', 'kahkaha']]} />
            {f < K(3, 3) + 9 ? (() => { const u = ip(f, [K(3, 2) - 2, K(3, 3) + 6], [0, 1], Easing.inOut(Easing.quad)); return <g clipPath="url(#ust2)"><Para x={690 + (839 - 690) * u} y={1180 + (919 + 20 - 1180) * u - 150 * Math.sin(Math.PI * u)} r={26 - 8 * u} don={u * 420} yan={Math.cos(u * 9)} /></g>; })() : null}
          </Svg>
        </S>
        <S f={f} bas={R(4)} son={R(5) + 14} gecis="iris" a={[{f: R(4), x: 540, y: 690, s: 1.1}, {f: d - 8, x: 500, y: 690, s: 1.22}, {f: K(4, 6) + 6, x: 520, y: 700, s: 1.2}, {f: K(4, 8), x: 600, y: 840, s: 1.18}, {f: R(5) + 14, x: 606, y: 850, s: 1.2}]}>
          <Mekan ad="kesit" /><Svg><Duzenek f={f} dus={d} egil={d + 1} ak={K(4, 8)} kay={9999} kapan={9999} kes={9999} />
            <Not f={f} bas={K(4, 2)} son={K(4, 7) - 2} x={640} y={560} ux={590} uy={705} t="KOL" /><Not f={f} bas={K(4, 7)} son={R(5) + 8} x={820} y={800} ux={735} uy={958} t="KAPAK" /></Svg>
        </S>
        <S f={f} bas={R(5)} son={R(6) + 14} gecis="whip" a={[{f: R(5), x: 540, y: 900, s: 1.35}, {f: R(6) + 14, x: 540, y: 960, s: 1.62}]}>
          <Mekan ad="otomat" /><Svg><Akan f={f} x={MUS[0]} y0={MUS[1]} y1={TEK} w={40} basA={0} /></Svg>
        </S>
        <S f={f} bas={R(6)} son={R(7) + 14} gecis="iris" a={[{f: R(6), x: 500, y: 760, s: 1.2}, {f: K(6, 3), x: 530, y: 780, s: 1.18}, {f: K(6, 5) + 4, x: 600, y: 850, s: 1.18}, {f: R(7) + 14, x: 608, y: 855, s: 1.21}]}>
          <Mekan ad="kesit" /><Svg><Duzenek f={f} dus={0} egil={0} ak={0} kay={K(6, 1) - 2} kapan={K(6, 3)} kes={K(6, 5)} /></Svg>
        </S>
        <S f={f} bas={R(7)} son={R(8) + 14} gecis="whip" a={[P(R(7), 600, 1.14), P(R(8) + 14, 650, 1.3)]}>
          <Mekan ad="tapinak" genis /><Svg><Kisi i={0} id="a3" f={f} x={520} ad={[[0, 'iki_el_ac', 'saskin'], [T(7, 2), 'omuz', 'kahkaha']]} /></Svg>
        </S>
        <S f={f} bas={R(8)} son={R(9) + 14} gecis="fade" a={[P(R(8), 560, 1.13), P(R(9) + 14, 600, 1.24)]}>
          <Mekan ad="tapinak" genis /><Svg><Kisi i={2} id="k2" f={f} x={300} olc={0.99} ad={[[0, 'bel', 'sinsi'], [T(8, 3), 'kollar_bagli', 'gulumse']]} /><Kisi i={0} id="a4" f={f} x={570} ad={[[0, 'isaret', 'gulumse'], [T(8, 3), 'iki_el_ac', 'uzgun']]} /></Svg>
        </S>
        <S f={f} bas={R(9)} son={t9 + 14} gecis="whip" a={[P(R(9), 620, 1.13), P(K(9, 3), 680, 1.2), P(t9 + 14, 690, 1.26)]}>
          <Mekan ad="modern" genis /><Svg><Kisi i={-1} id="h2" f={f} x={450} olc={1.1} ek={{ust: '#e9e6df', alt: '#355a8a'}} ad={[[0, 'uzat', 'gulumse'], [T(9, 4) - 0.1, 'bas_tut', 'uzgun']]} />
            {f < K(9, 3) + 12 ? (() => { const u = ip(f, [K(9, 2), K(9, 3) + 8], [0, 1]); return <g opacity={ip(f, [K(9, 3) + 8, K(9, 3) + 12], [1, 0])}><Para x={625 + (1064 - 625) * u} y={1165 + (1078 - 1165) * u - 60 * Math.sin(Math.PI * u)} r={24 - 9 * u} yan={Math.cos(u * 1.4)} /></g>; })() : null}</Svg>
        </S>
        <S f={f} bas={t9} son={R(10) + 14} gecis="fade" a={[P(t9, 420, 1.16), P(R(10) + 14, 470, 1.3)]}>
          <Mekan ad="atolye" genis /><Svg><Kisi i={1} id="h3" f={f} x={430} olc={1.12} ad={[[0, 'kollar_bagli', 'sinsi'], [T(9, 8), 'gogus', 'kahkaha']]} /></Svg>
        </S>
        <S f={f} bas={R(10)} son={SON} gecis="whip" a={[P(R(10), 640, 1.13), P(SON, 680, 1.26)]}>
          <Mekan ad="modern" genis /><Svg><Kisi i={-1} id="h4" f={f} x={440} olc={1.1} ek={{ust: '#e9e6df', alt: '#355a8a'}} ad={[[0, 'iki_el_ac', 'normal'], [T(10, 4), 'isaret', 'saskin']]} /></Svg>
        </S>
      </SahneAlani>

      <Yaz f={f} bas={0} son={K(0, 2) - 3} boy={112}>PARAYI AT!</Yaz>
      <Yaz f={f} bas={K(0, 2) - 3} son={R(1)} boy={106}>SU AKIYOR 💧</Yaz>
      <Yaz f={f} bas={R(1) + 6} son={R(2)} boy={104}>{'2.000 YILLIK\nOTOMAT!'}</Yaz>
      <Yaz f={f} bas={R(2) + 6} son={K(2, 4)} boy={84}>{'İSKENDERİYELİ\nHERON'}</Yaz>
      <Yaz f={f} bas={K(2, 4) + 6} son={R(3)} boy={92}>TAPINAK GİRİŞİ</Yaz>
      <Yaz f={f} bas={R(3) + 6} son={R(4)} boy={108}>5 DRAHMİ</Yaz>
      <Yaz f={f} bas={d - 2} son={K(4, 7) - 2} boy={94}>PARA DÜŞTÜ</Yaz>
      <Yaz f={f} bas={K(4, 7)} son={R(5)} boy={98} renk="#ff4a3a">KAPAK AÇILDI!</Yaz>
      <Yaz f={f} bas={R(5) + 6} son={R(6)} boy={106}>KUTSAL SU 💧</Yaz>
      <Yaz f={f} bas={R(6) + 4} son={K(6, 3)} boy={92}>PARA KAYIYOR…</Yaz>
      <Yaz f={f} bas={K(6, 3)} son={K(6, 5)} boy={94}>KAPAK KAPANDI</Yaz>
      <Yaz f={f} bas={K(6, 5)} son={R(7)} boy={102} renk="#ff4a3a">SU KESİLDİ!</Yaz>
      <Yaz f={f} bas={R(7) + 5} son={R(8)} boy={116}>PİL YOK! 🔋</Yaz>
      <Yaz f={f} bas={R(8) + 6} son={R(9)} boy={102}>FAZLASI YOK!</Yaz>
      <Yaz f={f} bas={R(9) + 6} son={K(9, 4)} boy={92}>BUGÜNKÜ OTOMAT</Yaz>
      <Yaz f={f} bas={K(9, 4)} son={t9} boy={102} renk="#ff4a3a">PARAYI YUTTU!</Yaz>
      <Yaz f={f} bas={t9 + 6} son={R(10)} boy={92}>BUNU DÜŞÜNMÜŞ!</Yaz>
      <Yaz f={f} bas={R(10) + 6} son={SON + 9} boy={88}>{'SENİN PARANI\nHANGİSİ YUTTU?'}</Yaz>

      {f >= R(4) + 8 && f < R(5) ? <HalitKucuk frame={f} kelimeler={HKEL} ifadeler={KO} jestler={KJ} x={150} ayak={1440} genislik={200} /> : null}
      <Filigran frame={f} konumlar={[[90, 470], [640, 560], [120, 640], [600, 480]]} />
      <AbonelikHatirlatma frame={f} bas={R(3) + 12} y={430} />
      <ZeminKarartma />
      <Altyazi frame={f} />
    </AbsoluteFill>
  );
};
