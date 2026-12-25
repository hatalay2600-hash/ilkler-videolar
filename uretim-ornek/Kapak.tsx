import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {SANS} from './fontlar';
import {HalitKucuk} from './HalitKucuk';
// Shorts kapağı: başlık y 300-520, görseller 560-1450, rozet ortada ≤1580; 3:4 ızgara içinde.
const st = {WebkitTextStroke: '24px #111', paintOrder: 'stroke fill'} as const;
export const Kapak: React.FC = () => (
  <AbsoluteFill style={{background: '#0b1636', overflow: 'hidden'}}>
    <Img src={staticFile('otomat.jpg')} style={{position: 'absolute', left: -440, top: -40, width: 1540, maxWidth: 'none', filter: 'saturate(1.2) contrast(1.06)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(11,22,54,1) 0%, rgba(11,22,54,1) 10%, rgba(14,28,66,0.86) 24%, rgba(16,30,70,0) 36%, rgba(16,30,70,0) 72%, rgba(11,22,54,0.92) 88%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(11,22,54,0) 55%, rgba(11,22,54,0.75) 100%)'}} />
    <HalitKucuk frame={10} kelimeler={[]} ifadeler={[[0, 'saskin']]} jestler={[[0, 'yanak']]} x={810} ayak={1540} genislik={440} duygulu />
    <div style={{position: 'absolute', left: 0, right: 0, top: 285, textAlign: 'center', fontFamily: SANS, fontWeight: 800, lineHeight: 1.02}}>
      <div style={{fontSize: 128, color: '#ffd23a', ...st}}>İLK OTOMAT</div>
      <div style={{fontSize: 112, color: '#ff3b2f', ...st, transform: 'rotate(-2deg)'}}>2.000 YILLIK!</div>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1480, display: 'flex', justifyContent: 'center'}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 56, color: '#fff', background: '#e1261c', border: '6px solid #111', borderRadius: 44, padding: '10px 34px', boxShadow: '0 7px 0 #111'}}>PARA AT, SU AKSIN</div>
    </div>
  </AbsoluteFill>
);
