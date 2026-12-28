import React from 'react';
import {Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
// HALİT ANLATICI — onaylı yer ve boy (28 Ara 2026). halit3d.py çıktısını (1500x1300, 24 fps) sarı halkanın içinde oynatır.
// Kullanım, videonun EN ÜST katmanında, altyazının hemen altında, bütün video boyunca tek kez:
//   <HalitHalka klasor="halit/h" kare={340} />        kareler: public/<klasor>/0000.webp …
// Ölçüleri değiştirme: dikey merkez 250,1287 r226 · yatay merkez 222,888 r168.
export const HalitHalka: React.FC<{klasor: string; kare: number; fps?: number; bas?: number}> = ({klasor, kare, fps = 24, bas = 0}) => {
  const f = useCurrentFrame(), v = useVideoConfig();
  const dikey = v.height > v.width, [X, Y, R] = dikey ? [250, 1287, 226] : [222, 888, 168], k = R / 226;
  const i = Math.max(0, Math.min(kare - 1, Math.floor(((f - bas) / v.fps) * fps)));
  const z = 0.455 * k, w = 1500 * z, h = 1300 * z, sol = X + 4 * k - w / 2, ust = Y + R - 6 * k - h;
  const cx = X - sol, cy = Y - ust, r = R - 11 * k, y0 = cy + 165 * k; // kollar halkadan taşar, gövdenin altı halkada kalır
  const kes = `path("M0 0H${w}V${y0}H0Z M${cx - r} ${cy}a${r} ${r} 0 1 1 ${2 * r} 0a${r} ${r} 0 1 1 ${-2 * r} 0Z")`;
  const cizgi = 13 * k, rc = R - 5 * k, a = Math.asin((150 * k) / rc), px = rc * Math.cos(a), py = rc * Math.sin(a);
  return (
    <div style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
      <svg width={v.width} height={v.height} style={{position: 'absolute'}}>
        <defs><linearGradient id="hh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#213d6c" /><stop offset="1" stopColor="#112039" /></linearGradient></defs>
        <circle cx={X} cy={Y} r={R - 2} fill="url(#hh)" /><circle cx={X} cy={Y} r={rc} fill="none" stroke="#ffc83c" strokeWidth={cizgi} />
      </svg>
      <Img src={staticFile(`${klasor}/${String(i).padStart(4, '0')}.webp`)} style={{position: 'absolute', left: sol, top: ust, width: w, height: h, clipPath: kes}} />
      <svg width={v.width} height={v.height} style={{position: 'absolute'}}>
        <path d={`M${X + px} ${Y + py}A${rc} ${rc} 0 0 1 ${X - px} ${Y + py}`} fill="none" stroke="#ffc83c" strokeWidth={cizgi} />
      </svg>
    </div>
  );
};
