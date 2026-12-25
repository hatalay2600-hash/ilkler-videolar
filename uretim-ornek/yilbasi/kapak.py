B='''import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {SANS} from './fontlar';
import {HalitKucuk} from './HalitKucuk';
import {HALIT, Insan} from './Insan';
import {Tac, Yaprak} from './Ortak';
void [HALIT, Insan, Tac, Yaprak];
const st = {WebkitTextStroke: '24px #111', paintOrder: 'stroke fill'} as const;
export const Kapak: React.FC = () => (
  <AbsoluteFill style={{background: '#0b1636', overflow: 'hidden'}}>
    <Img src={staticFile('%(im)s.jpg')} style={{position: 'absolute', left: %(l)s, top: %(t)s, width: %(w)s, maxWidth: 'none', filter: 'saturate(1.25) contrast(1.08)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(11,22,54,1) 0%%, rgba(11,22,54,1) 10%%, rgba(14,28,66,0.86) 24%%, rgba(16,30,70,0.05) 37%%, rgba(16,30,70,0) 72%%, rgba(11,22,54,0.92) 88%%)'}} />
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>%(svg)s</svg>
    <HalitKucuk frame={10} kelimeler={[]} ifadeler={[[0, '%(yuz)s']]} jestler={[[0, '%(jest)s']]} x={%(x)s} ayak={1540} genislik={440} duygulu />
    <div style={{position: 'absolute', left: 0, right: 0, top: 285, textAlign: 'center', fontFamily: SANS, fontWeight: 800, lineHeight: 1.02}}>
      <div style={{fontSize: %(b1)s, color: '#ffd23a', ...st}}>%(t1)s</div>
      <div style={{fontSize: %(b2)s, color: '#ff3b2f', ...st, transform: 'rotate(-2deg)'}}>%(t2)s</div>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1480, display: 'flex', justifyContent: 'center'}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 54, color: '#fff', background: '#e1261c', border: '6px solid #111', borderRadius: 44, padding: '10px 34px', boxShadow: '0 7px 0 #111'}}>%(r)s</div>
    </div>
  </AbsoluteFill>
);
'''
L={'samoa':dict(im='ada',l=-420,t=60,w=1500,svg='<Yaprak x={310} y={960} w={440} ust="ARALIK" gun="30" alt="CUMA" don={-5} /><g stroke="#e1261c" strokeWidth={40} strokeLinecap="round"><path d="M150 800 L480 1170" /><path d="M480 800 L150 1170" /></g>',yuz='saskin',jest='yanak',x=800,b1=134,b2=122,t1='BU GÜN',t2='HİÇ OLMADI!',r='30 ARALIK 2011, SAMOA'),
'sezar':dict(im='forum',l=-240,t=40,w=1500,svg='<Yaprak x={310} y={970} w={440} ust="BU YIL" gun="445" alt="GÜN" don={-5} />',yuz='saskin',jest='yanak',x=800,b1=128,b2=116,t1='EN UZUN YIL',t2='445 GÜN!',r='SEZAR YAPTI'),
'tokat':dict(im='esagila',l=-420,t=-60,w=1650,svg='<g transform="translate(330 1560) scale(1.75)"><Insan id="k" frame={8} x={0} y={0} kiyafet="uzun_elbise" ust="#5a2a7a" alt="#e2b23c" ten="#ecbd98" sacRenk="#1d1512" sac="dalgali" sakal="dolgun" yuz="dikdortgen" burun="genis" en={1.1} poz="alin" ifade="saskin" bak={1} /><g transform="translate(0 -505)"><Tac /></g></g><g transform="translate(470 850)"><path d="M0 -104 L24 -44 L84 -64 L58 -8 L112 22 L52 38 L62 100 L10 64 L-36 108 L-38 46 L-100 40 L-52 0 L-92 -50 L-28 -44 Z" fill="#ffd23a" stroke="#111" strokeWidth={9} strokeLinejoin="round" /><text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={46} fill="#e1261c">ŞAK!</text></g>',yuz='gulen',jest='isaret',x=815,b1=134,b2=122,t1='KRALA',t2='TOKAT!',r='BABİL’DE YILBAŞI'),
'top':dict(im='kule',l=-560,t=-60,w=1700,svg='<defs><radialGradient id="ha"><stop offset="0.35" stopColor="#ffd98a" stopOpacity="0.75" /><stop offset="1" stopColor="#ff9a2a" stopOpacity="0" /></radialGradient></defs><circle cx={330} cy={960} r={560} fill="url(#ha)" /><image href={staticFile(\'topsp.png\')} x={-30} y={600} width={720} height={720} />',yuz='saskin',jest='yanak',x=810,b1=124,b2=116,t1='YILBAŞI TOPU',t2='BİR YASAKTAN!',r='NEW YORK 1907')}
import sys
for a,d in L.items(): open(f'/home/claude/{a}/video/src/Kapak.tsx','w').write(B%d)
