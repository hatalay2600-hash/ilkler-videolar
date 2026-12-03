import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Karakter} from './Karakter';

// Kapak arka planı: YAZISIZ. Başlık + kanca scripts/kapak.py ile eklenir.
// Kural: iki ana karakter büyük (olcek ~2.4-2.6), yüzler y 900-1300 arası, hikâyenin ana nesnesi görünür,
// frame >= 10 kullan (frame 0'da göz kırpıyor olabilir). Örnekler: ../ornekler/*-Kapak.tsx
export const Kapak: React.FC = () => (
  <AbsoluteFill style={{background: '#cfe0e6'}}>
    <Karakter kiyafet="sivil" bas="kivircik" ten="#d7a07a" x={320} y={2060} olcek={2.45} kol="kollar_bagli" ifade="sinsi" frame={10} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.3) 100%)'}} />
  </AbsoluteFill>
);
