import React from 'react';
import {Easing, Img, interpolate, staticFile} from 'remotion';
import {cizelge, Ifade, Insan, InsanProps, Poz} from './Insan';
import {Anahtar, Gecis, Kamera, SANS, Sahne} from './Ogeler';
import {kare, kelimeT, satirT} from './zaman';
export const R = (i: number) => kare(satirT(i));
export const K = (s: number, n: number) => kare(kelimeT(s, n));
export const T = kelimeT;
export const sin = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const ip = (f: number, a: number[], b: number[], e: (t: number) => number = Easing.inOut(Easing.cubic)) => interpolate(f, a, b, {...sin, easing: e});
export const Mekan: React.FC<{ad: string; filtre?: string}> = ({ad, filtre}) => <Img src={staticFile(ad + '.jpg')} style={{position: 'absolute', maxWidth: 'none', left: -210, top: -40, width: 1500, height: 2000, filter: filtre}} />;
export const Svg: React.FC<{children: React.ReactNode}> = ({children}) => <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>{children}</svg>;
export const S: React.FC<{f: number; bas: number; son: number; gecis: Gecis; a: Anahtar[]; children: React.ReactNode}> = ({f, bas, son, gecis, a, children}) => (<Sahne frame={f} bas={bas} son={son} gecis={gecis}><Kamera frame={f} a={a}>{children}</Kamera></Sahne>);
export const AY = 1500;
export const P = (f: number, x: number, s: number): Anahtar => ({f, x, y: AY - 700 / s, s});
export const Kisi: React.FC<{k: Partial<InsanProps>; id: string; f: number; x: number; y?: number; olc?: number; ters?: boolean; ad: [number, Poz, Ifade][]; ek?: Partial<InsanProps>; children?: React.ReactNode; don?: number; golge?: boolean}> = ({k, id, f, x, y = AY, olc = 1.06, ters, ad, ek, children, don = 0, golge = true}) => (
  <g>
    {golge ? <ellipse cx={x} cy={y + 3} rx={105 * olc} ry={13} fill="#1a1008" opacity={0.3} /> : null}
    <g transform={`${ters ? `translate(${2 * x} 0) scale(-1 1)` : ''} rotate(${don} ${x} ${y})`}><Insan id={id} frame={f} tohum={x % 17} {...k} x={x} y={y} olcek={olc} {...cizelge(f, ad)} {...ek} /><g transform={`translate(${x} ${y}) scale(${olc})`}>{children}</g></g>
  </g>
);
export const Yaz: React.FC<{f: number; bas: number; son: number; boy?: number; renk?: string; children: React.ReactNode}> = ({f, bas, son, boy = 96, renk = '#ffd23a', children}) => {
  if (f < bas || f >= son) return null;
  const s = interpolate(f, [bas, bas + 5, bas + 9], [0.75, 1.06, 1], sin), o = Math.min(interpolate(f, [bas, bas + 4], [0, 1], sin), interpolate(f, [son - 5, son], [1, 0], sin));
  return <div style={{position: 'absolute', left: 30, right: 30, top: 205, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: boy, lineHeight: 1.04, color: renk, WebkitTextStroke: '20px #111', paintOrder: 'stroke fill', textShadow: '0 7px 0 rgba(0,0,0,0.45)', transform: `scale(${s})`, opacity: o, whiteSpace: 'pre-line'}}>{children}</div>;
};

export const Not: React.FC<{f: number; bas: number; son: number; x: number; y: number; ux: number; uy: number; t: string}> = ({f, bas, son, x, y, ux, uy, t}) => {
  if (f < bas || f > son) return null;
  const s = interpolate(f, [bas, bas + 5, bas + 8], [0.4, 1.1, 1], sin) * interpolate(f, [son - 5, son], [1, 0], sin), w = t.length * 32 + 46;
  return <g><path d={`M${x} ${y} L${ux} ${uy}`} stroke="#111" strokeWidth={9} opacity={s} /><path d={`M${x} ${y} L${ux} ${uy}`} stroke="#ffd23a" strokeWidth={5} opacity={s} /><circle cx={ux} cy={uy} r={10 * s} fill="#ffd23a" stroke="#111" strokeWidth={4} /><g transform={`translate(${x} ${y}) scale(${s})`}><rect x={-w / 2} y={-34} width={w} height={68} rx={16} fill="#ffd23a" stroke="#111" strokeWidth={6} /><text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={46} fill="#111">{t}</text></g></g>;
};

// takvim yaprağı: ay adı, gün sayısı, gün adı
export const Yaprak: React.FC<{x: number; y: number; w: number; ust: string; gun: string; alt?: string; renk?: string; don?: number; opak?: number}> = ({x, y, w, ust, gun, alt, renk = '#d3302a', don = 0, opak = 1}) => (
  <g transform={`translate(${x} ${y}) rotate(${don}) scale(${w / 300})`} opacity={opak}>
    <rect x={-150} y={-170} width={300} height={350} rx={14} fill="#1a1208" opacity={0.28} transform="translate(8 10)" />
    <rect x={-150} y={-170} width={300} height={350} rx={14} fill="#fffdf6" stroke="#1a1410" strokeWidth={7} />
    <path d="M-150 -90 V-156 Q-150 -170 -136 -170 H136 Q150 -170 150 -156 V-90 Z" fill={renk} stroke="#1a1410" strokeWidth={7} />
    <text x={0} y={-112} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={ust.length > 9 ? 38 : 48} fill="#fff">{ust}</text>
    <text x={0} y={alt ? 78 : 108} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={gun.length > 2 ? 130 : 180} fill="#1a1410">{gun}</text>
    {alt ? <text x={0} y={150} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={44} fill={renk}>{alt}</text> : null}
    {[-90, 90].map((a) => <g key={a}><circle cx={a} cy={-168} r={11} fill="#1a1410" /><rect x={a - 6} y={-196} width={12} height={34} rx={6} fill="#c9ccd2" stroke="#1a1410" strokeWidth={4} /></g>)}
  </g>
);
export const Capraz: React.FC<{x: number; y: number; r: number; u: number}> = ({x, y, r, u}) => <g stroke="#e1261c" strokeWidth={r * 0.2} strokeLinecap="round" fill="none"><path d={`M${x - r} ${y - r} L${x - r + 2 * r * Math.min(1, u * 2)} ${y - r + 2 * r * Math.min(1, u * 2)}`} opacity={u > 0 ? 1 : 0} /><path d={`M${x + r} ${y - r} L${x + r - 2 * r * Math.max(0, u * 2 - 1)} ${y - r + 2 * r * Math.max(0, u * 2 - 1)}`} opacity={u > 0.5 ? 1 : 0} /></g>;
// havai fişek: yumuşak açılan ışık demeti (tam ekran parlama yok)
export const Fisek: React.FC<{f: number; bas: number; x: number; y: number; r?: number; renk?: string; y0?: number}> = ({f, bas, x, y, r = 170, renk = '#ffd23a', y0 = 1100}) => {
  const t = f - bas; if (t < 0 || t > 48) return null;
  if (t < 13) { const u = t / 13, e = 1 - (1 - u) * (1 - u); return <g><path d={`M${x} ${y0 + (y - y0) * Math.max(0, e - 0.22)} L${x} ${y0 + (y - y0) * e}`} stroke={renk} strokeWidth={6} strokeLinecap="round" opacity={0.85} /></g>; }
  const u = (t - 13) / 35, e = 1 - Math.pow(1 - u, 3), o = Math.min(1, (1 - u) * 1.8);
  return <g opacity={o}>{[...Array(26)].map((_, i) => { const a = (i / 26) * Math.PI * 2, k = i % 2 ? 1 : 0.62, q = r * k * e, dy = 60 * u * u; return <g key={i}><path d={`M${x + Math.cos(a) * q * 0.62} ${y + Math.sin(a) * q * 0.62 + dy * 0.6} L${x + Math.cos(a) * q} ${y + Math.sin(a) * q + dy}`} stroke={i % 2 ? renk : '#fff3cf'} strokeWidth={6 * (1 - u * 0.5)} strokeLinecap="round" /><circle cx={x + Math.cos(a) * q} cy={y + Math.sin(a) * q + dy} r={5.5 * (1 - u * 0.4)} fill="#fff" /></g>; })}</g>;
};
export const Tac: React.FC<{s?: number}> = ({s = 1}) => <g transform={`scale(${s})`}><path d="M-54 0 L-58 -50 L-30 -26 L0 -64 L30 -26 L58 -50 L54 0 Z" fill="#e6b53a" stroke="#1a1410" strokeWidth={6} strokeLinejoin="round" /><path d="M-54 0 H54 V-13 H-54 Z" fill="#c78a20" stroke="#1a1410" strokeWidth={5} />{[-28, 0, 28].map((a) => <circle key={a} cx={a} cy={-7} r={5} fill={a ? '#2f6ab0' : '#d3302a'} stroke="#1a1410" strokeWidth={2.5} />)}<circle cx={0} cy={-66} r={8} fill="#d3302a" stroke="#1a1410" strokeWidth={4} /></g>;
