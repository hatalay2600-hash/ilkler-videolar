import React from 'react';
import {Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
// cekim.py çıktısını oynatır: public/karakter/<id>/0000.webp…
export const KareKarakter: React.FC<{id: string; kare: number; bas: number; fps?: number; x: number; y: number; en: number; ayna?: boolean; dongu?: boolean}> = ({id, kare, bas, fps = 12, x, y, en, ayna, dongu}) => {
  const f = useCurrentFrame(), v = useVideoConfig();
  const n = Math.floor(((f - bas) / v.fps) * fps);
  if (n < 0) return null;
  const i = dongu ? n % kare : Math.min(n, kare - 1);
  // x: orta, y: alt kenar (yakın planda bel, boydan ayak)
  return <Img src={staticFile(`karakter/${id}/${String(i).padStart(4, '0')}.webp`)} style={{position: 'absolute', left: x - en / 2, bottom: v.height - y, width: en, transform: ayna ? 'scaleX(-1)' : undefined}} />;
};
