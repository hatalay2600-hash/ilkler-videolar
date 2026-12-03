import React from 'react';
import {AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {cizelge, HALIT, ILKLER_KIYAFET, Insan, InsanProps} from './Insan';
import {Altyazi, AnlatimBalonu, AbonelikHatirlatma, Filigran, Kamera, Pop, Sahne, SahneAlani, sarsinti, SANS, ZeminKarartma, Anahtar} from './Ogeler';
import {OLCEK} from './ekran';
import {kare, kelimeT, konusuyor, satirT, SURE_SN} from './zaman';
import {DAM_AYAK, DAM_DELIK_X, Damlar, DelikOnu, Duman, EV_AYAK, EvIc, FIRIN_X, Keci, MERDIVEN_X, Obsidyen, Ates, DAG_X} from './catal';
import {CIZGI} from './Karakter';

// Çatalhöyük'te 1 Gün — deneme bölümü (Sabah). Yatay 16:9. Ses henüz yok: SES_VAR=false iken kelime zamanları tahminidir.
const SES_VAR = false;

const R = (i: number) => kare(satirT(i));
const K = (s: number, n: number) => kare(kelimeT(s, n));
const SON = kare(SURE_SN);
const KANAL = 'İLKLER';
const sinirla = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const yum = Easing.inOut(Easing.cubic);

const HO = 0.66; // karakter ölçeği (yatay)
// kamera: ayak çizgisi ekranda `ekranAyak` olsun
const cek = (f: number, x: number, ayak: number, s: number, ekranAyak = 780): Anahtar => ({f, x, y: ayak - (ekranAyak - 540) / s, s});
// yüz ekranda yuzY olsun (ayak çizgisi `ayak`, ölçek HO)
const yuz = (f: number, x: number, ayak: number, s: number, yuzY = 420): Anahtar => ({f, x, y: ayak - 470 * HO - (yuzY - 540) / s, s});

// Çatalhöyük halkı
const KADIN: Partial<InsanProps> = {ten: '#d9a27a', sacRenk: '#2a1d16', sac: 'uzun', kiyafet: 'tunik', uzunTunik: true, ust: '#d8c29a', alt: '#7a5a3e', ayakkabi: '#6b4a2f', kusak: '#b5432f', bademGoz: true, kasKalin: 4};
const KOMSU: Partial<InsanProps> = {ten: '#c98d62', sacRenk: '#2b2019', sac: 'dalgali', sakal: 'dolgun', kiyafet: 'tunik', ust: '#a8875a', alt: '#6b5238', ayakkabi: '#5a3e28', kusak: '#3f6b8a'};
const KOYLU2: Partial<InsanProps> = {ten: '#cf9a70', sacRenk: '#3a2a1e', sac: 'kisa', sakal: 'kirli', kiyafet: 'tunik', ust: '#bfa27a', alt: '#5e4a36', ayakkabi: '#4a3423', kusak: '#8a5a2b'};
const KOYLU3: Partial<InsanProps> = {ten: '#e0ae86', sacRenk: '#1f1712', sac: 'uzun', kiyafet: 'tunik', uzunTunik: true, ust: '#c4a882', alt: '#6e5640', ayakkabi: '#5a3e28', kusak: '#2f6b4a'};

// aynalı çizim (sola bakan karakter)
const Ters: React.FC<{x: number; children: React.ReactNode}> = ({x, children}) => <g transform={`translate(${2 * x} 0) scale(-1 1)`}>{children}</g>;

// büyük başlık kartı (boş alanda, kısa süre)
const Kart: React.FC<{frame: number; bas: number; son: number; ust: string; alt?: string; x?: number; y?: number}> = ({frame: f, bas, son, ust, alt, x = 960, y = 150}) => {
  if (f < bas || f >= son) return null;
  const g = interpolate(f, [bas, bas + 8], [0, 1], {...sinirla, easing: Easing.out(Easing.back(1.8))});
  const c = interpolate(f, [son - 8, son], [1, 0], sinirla);
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%, 0) scale(${0.6 + 0.4 * g})`, opacity: g * c, textAlign: 'center', fontFamily: SANS, fontWeight: 800}}>
      <div style={{fontSize: 96, color: '#ffd23a', WebkitTextStroke: '14px #111', paintOrder: 'stroke fill', letterSpacing: 3, lineHeight: 1}}>{ust}</div>
      {alt && <div style={{marginTop: 14, fontSize: 40, color: '#fff', WebkitTextStroke: '9px #111', paintOrder: 'stroke fill', letterSpacing: 2}}>{alt}</div>}
    </div>
  );
};

const Etk: React.FC<{metin: string; renk?: string; boy?: number}> = ({metin, renk = '#ffd23a', boy = 64}) => (
  <div style={{fontFamily: SANS, fontWeight: 800, fontSize: boy, color: renk, WebkitTextStroke: `${Math.round(boy / 7)}px #111`, paintOrder: 'stroke fill', whiteSpace: 'nowrap', letterSpacing: 2}}>{metin}</div>
);

export const Video: React.FC = () => {
  const f = useCurrentFrame();
  const sn = f / 30;
  const konus = konusuyor('A', sn);

  // ---------- sahne sınırları ----------
  const A_SON = K(5, 2); // ev içi → dam
  const B_SON = R(10); // dam → fırın
  const C_SON = R(11); // fırın → dam (duman)
  const D_SON = R(14); // dam → obsidyen insert
  const E_SON = R(15); // insert → final

  // ---------- A: ev içi ----------
  const yuruBas = K(4, 1), yuruSon = R(5);
  const tirmanBas = R(5);
  const y1Bas = R(2) + 4, y1Son = R(2) + 46; // boynuzlara doğru yürür
  const hX = f < yuruBas ? interpolate(f, [y1Bas, y1Son], [560, 1110], {...sinirla, easing: yum}) : interpolate(f, [yuruBas, yuruSon, A_SON + 1], [1110, MERDIVEN_X - 70, MERDIVEN_X - 40], {...sinirla, easing: yum});
  const hY = interpolate(f, [tirmanBas, A_SON], [EV_AYAK, EV_AYAK - 560], {...sinirla, easing: Easing.in(Easing.quad)});
  const hYuru = (f >= y1Bas && f < y1Son) || (f >= yuruBas && f < yuruSon) || f >= tirmanBas ? 0.3 : 0;
  const hBakA: 1 | -1 | 0 = f >= K(0, 2) && f < K(0, 5) ? -1 : f >= R(3) && f < R(4) ? -1 : 1;
  const HA = cizelge(f, [
    [0, 'yan', 'normal'],
    [satirT(0) + 0.5, 'alin', 'normal'],
    [kelimeT(0, 2), 'yan', 'saskin'],
    [kelimeT(0, 5), 'iki_el_ac', 'saskin'],
    [satirT(1) + 0.3, 'anlat', 'gulumse'],
    [satirT(2) + 0.2, 'isaret', 'saskin'],
    [satirT(3) + 0.2, 'yan', 'gulumse'],
    [satirT(4) + 0.1, 'isaret', 'normal'],
    [kelimeT(4, 1), 'yan', 'normal'],
    [satirT(5), 'salla', 'gulumse'],
  ]);
  const kamA: Anahtar[] = [
    yuz(0, 560, EV_AYAK, 1.7, 420),
    yuz(14, 560, EV_AYAK, 1.7, 420),
    cek(26, 700, EV_AYAK, 1.05),
    cek(K(0, 2), 700, EV_AYAK, 1.05),
    cek(K(0, 2) + 12, 230, EV_AYAK, 1.15, 820),
    cek(K(0, 5) - 2, 260, EV_AYAK, 1.15, 820),
    cek(K(0, 5) + 6, 560, EV_AYAK, 1.5),
    cek(R(1), 560, EV_AYAK, 1.5),
    cek(R(1) + 18, 1200, EV_AYAK, 0.8),
    cek(R(2) - 6, 1200, EV_AYAK, 0.84),
    {f: R(2) + 8, x: 1330, y: 610, s: 1.7},
    {f: R(3) - 4, x: 1330, y: 620, s: 1.85},
    {f: R(3) + 8, x: 320, y: 450, s: 1.7},
    {f: R(4) - 4, x: 450, y: 450, s: 1.7},
    {f: R(4) + 10, x: 1080, y: 640, s: 0.9},
    {f: K(4, 5), x: 1080, y: 640, s: 0.92},
    {f: K(4, 5) + 14, x: 1480, y: 470, s: 1.05},
    {f: R(5), x: 1460, y: 520, s: 1.1},
    {f: A_SON, x: 1500, y: 260, s: 1.25},
  ];

  // ---------- B: damlar ----------
  const cikBas = A_SON;
  const cikAyak = interpolate(f, [cikBas, K(5, 3), R(6) + 6, R(6) + 22], [DAM_AYAK + 340, DAM_AYAK + 170, DAM_AYAK + 150, DAM_AYAK], {...sinirla, easing: yum});
  const cikX = interpolate(f, [R(6) + 22, R(7) - 4], [DAM_DELIK_X - 30, 1180], {...sinirla, easing: yum});
  const delikte = f < R(6) + 22;
  const hYuruB = f >= R(6) + 22 && f < R(7) - 4 ? 0.3 : 0;
  const HB = cizelge(f, [
    [kelimeT(5, 2), 'yan', 'normal'],
    [kelimeT(5, 3), 'yan', 'saskin'],
    [satirT(6) + 0.3, 'iki_el_ac', 'saskin'],
    [satirT(7), 'iki_el_ac', 'saskin'],
    [kelimeT(7, 4), 'anlat', 'gulumse'],
    [kelimeT(8, 2), 'salla', 'gulumse'],
    [satirT(9) + 0.4, 'bel', 'gulumse'],
  ]);
  const komsuX = interpolate(f, [R(8) - 10, K(8, 3) + 10], [2150, 1420], {...sinirla, easing: yum});
  const komsuYuru = f >= R(8) - 10 && f < K(8, 3) + 10 ? 0.3 : 0;
  const KM = cizelge(f, [[0, 'yan', 'gulumse'], [satirT(8) + 1.4, 'salla', 'gulumse'], [satirT(9), 'anlat', 'gulumse']]);
  const kamB: Anahtar[] = [
    yuz(A_SON, DAM_DELIK_X, DAM_AYAK + 170, 1.6, 440),
    yuz(R(6), DAM_DELIK_X, DAM_AYAK + 170, 1.65, 440),
    cek(R(6) + 40, 1500, DAM_AYAK, 0.56, 760),
    cek(R(7) - 6, 1450, DAM_AYAK, 0.6, 760),
    cek(R(7) + 8, 1330, DAM_AYAK, 0.95),
    cek(K(7, 4), 1330, DAM_AYAK, 0.98),
    cek(K(7, 4) + 16, 1800, DAM_AYAK, 0.6, 760),
    cek(R(8), 1900, DAM_AYAK, 0.62, 760),
    cek(R(8) + 12, 1950, DAM_AYAK, 1.0),
    cek(K(8, 3) + 12, 1480, DAM_AYAK, 1.05),
    cek(R(9), 1500, DAM_AYAK, 1.05),
    cek(R(9) + 20, 2100, DAM_AYAK, 0.78, 740),
    cek(B_SON, 2900, DAM_AYAK, 0.8, 740),
  ];

  // ---------- C: fırın ----------
  const atesG = interpolate(f, [B_SON, K(10, 4), K(10, 5) + 6], [0.25, 0.4, 1], sinirla);
  const KD = cizelge(f, [[0, 'uzat', 'normal'], [kelimeT(10, 5), 'karin', 'gulumse']]);
  const kamC: Anahtar[] = [
    cek(B_SON, 1700, EV_AYAK, 1.15),
    cek(K(10, 4), 1760, EV_AYAK, 1.25),
    yuz(K(10, 4) + 10, 1730, EV_AYAK, 1.7, 470),
    yuz(C_SON, 1760, EV_AYAK, 1.75, 470),
  ];

  // ---------- D: duman, dağ, obsidyen ----------
  const dumanBas = R(11) + 4;
  const HD = cizelge(f, [
    [satirT(11), 'yan', 'saskin'],
    [satirT(11) + 0.6, 'alin', 'korku'],
    [kelimeT(11, 5), 'bas_tut', 'kizgin'],
    [satirT(12), 'yan', 'normal'],
    [kelimeT(12, 4), 'isaret', 'saskin'],
    [satirT(13), 'yan', 'normal'],
    [kelimeT(13, 3), 'yan', 'saskin'],
    [kelimeT(13, 7), 'iki_el_ac', 'saskin'],
  ]);
  const KO = cizelge(f, [[satirT(13), 'yan', 'gulumse'], [satirT(13) + 0.5, 'uzat', 'gulumse']]);
  const obsX = 1330 - 205 * HO, obsY = DAM_AYAK - 315 * HO;
  const parilti = interpolate(f, [K(13, 4), K(13, 4) + 6, K(13, 4) + 20], [0, 1, 0], sinirla);
  const sars = sarsinti(f, K(11, 5));
  const kamD: Anahtar[] = [
    cek(C_SON, 1060, DAM_AYAK, 1.3),
    yuz(K(11, 3), 1080, DAM_AYAK, 1.55, 440),
    yuz(K(11, 5), 1080, DAM_AYAK, 1.85, 430),
    yuz(R(12) - 4, 1080, DAM_AYAK, 1.85, 430),
    cek(R(12) + 14, 2000, DAM_AYAK, 0.6, 800),
    cek(K(12, 4), 2500, DAM_AYAK, 0.64, 800),
    {f: K(12, 5) + 10, x: 2920, y: 520, s: 0.9},
    {f: R(13) - 4, x: 2940, y: 520, s: 0.92},
    cek(R(13) + 10, 1205, DAM_AYAK, 1.35),
    cek(K(13, 3), 1205, DAM_AYAK, 1.38),
    {f: K(13, 3) + 10, x: obsX, y: obsY - 20, s: 2.4},
    {f: K(13, 7) - 2, x: obsX, y: obsY - 20, s: 2.5},
    cek(K(13, 7) + 10, 1205, DAM_AYAK, 1.3),
    cek(D_SON, 1205, DAM_AYAK, 1.32),
  ];

  // ---------- F: final ----------
  const kamF: Anahtar[] = [
    cek(E_SON, 1150, DAM_AYAK, 1.15),
    cek(SON - 40, 1100, DAM_AYAK, 1.3),
    {f: SON, x: DAM_DELIK_X + 40, y: DAM_AYAK - 60, s: 2.6},
  ];
  const HF = cizelge(f, [[satirT(15), 'yan', 'saskin'], [satirT(15) + 0.6, 'omuz', 'saskin'], [satirT(15) + 1.8, 'yan', 'sinsi']]);
  const karar = interpolate(f, [SON - 14, SON], [0, 1], sinirla);

  // yardımcı: dam sahnesi (B, D, F ortak)
  const DamSahnesi: React.FC<{kam: Anahtar[]; children?: React.ReactNode; halitDelikte?: boolean; halit: React.ReactNode; on?: React.ReactNode}> = ({kam, children, halitDelikte, halit, on}) => (
    <Kamera frame={f} a={kam}>
      <Damlar frame={f} />
      <svg width={3600} height={1600} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
        <Keci frame={f} x={1760} y={DAM_AYAK} s={0.62} yon={-1} tohum={1} />
        <Keci frame={f} x={3260} y={990} s={0.55} yon={1} renk="#d7cdb8" tohum={3} />
        {children}
        {halitDelikte && halit}
      </svg>
      <DelikOnu />
      <svg width={3600} height={1600} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
        {!halitDelikte && halit}
        {on}
      </svg>
    </Kamera>
  );

  return (
    <AbsoluteFill style={{background: '#1a1410'}}>
      {SES_VAR && <Audio src={staticFile('ses.wav')} />}

      <SahneAlani>
        {/* A: kapısız ev */}
        <Sahne frame={f} bas={0} son={A_SON} gecis="yok">
          <Kamera frame={f} a={kamA}>
            <EvIc frame={f} atesYanik={0.35} />
            <svg width={2400} height={1600} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
              <Insan id="hA" frame={f} {...HALIT} {...ILKLER_KIYAFET} x={hX} y={hY} olcek={HO} bak={hBakA} yuru={hYuru} konusuyor={konus && f < tirmanBas} {...HA} />
            </svg>
          </Kamera>
        </Sahne>

        {/* B: damlar */}
        <Sahne frame={f} bas={A_SON} son={B_SON} gecis="flas" sure={10}>
          <DamSahnesi
            kam={kamB}
            halitDelikte={delikte}
            halit={<Insan id="hB" frame={f} {...HALIT} {...ILKLER_KIYAFET} x={delikte ? DAM_DELIK_X - 30 : cikX} y={cikAyak} olcek={HO} bak={f >= K(8, 0) ? 1 : f >= R(7) && f < K(7, 4) ? -1 : 1} yuru={hYuruB} konusuyor={konus} {...HB} />}
          >
            {/* uzak damlarda çalışan, sohbet eden köylüler */}
            <Insan id="k2" frame={f} {...KOYLU3} x={2560} y={960} olcek={HO * 0.95} bak={1} tohum={2} {...cizelge(f, [[0, 'uzat', 'gulumse'], [satirT(9) + 0.8, 'karin', 'kahkaha'], [satirT(9) + 2.4, 'uzat', 'gulumse']])} />
            <Ters x={2860}>
              <Insan id="k3" frame={f} {...KOYLU2} x={2860} y={960} olcek={HO} bak={1} tohum={4} konusuyor={f >= R(9) && Math.sin(f * 0.21) > -0.2} {...cizelge(f, [[0, 'anlat', 'gulumse'], [satirT(9) + 1.5, 'isaret', 'gulumse']])} />
            </Ters>
            <Insan id="k4" frame={f} {...KOYLU2} sakal="yok" sac="yana" ust="#9f8a62" x={3380} y={990} olcek={HO * 0.92} bak={-1} tohum={6} yuru={0.28} />
          </DamSahnesi>
          {/* komşu (dam yolunda yürür) */}
        </Sahne>
        {/* komşuyu B sahnesinde Halit'in önünde çiz */}
        {f >= A_SON && f < B_SON && (
          <div style={{position: 'absolute', inset: 0}}>
            <Kamera frame={f} a={kamB}>
              <svg width={3600} height={1600} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
                <Ters x={komsuX}>
                  <Insan id="km" frame={f} {...KOMSU} x={komsuX} y={DAM_AYAK} olcek={HO} bak={1} yuru={komsuYuru} tohum={3} {...KM} />
                </Ters>
              </svg>
            </Kamera>
          </div>
        )}

        {/* C: fırın */}
        <Sahne frame={f} bas={B_SON} son={C_SON} gecis="flas" sure={8}>
          <Kamera frame={f} a={kamC}>
            <EvIc frame={f} atesYanik={atesG} />
            <svg width={2400} height={1600} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
              <Insan id="kd" frame={f} {...KADIN} x={FIRIN_X - 250} y={EV_AYAK} olcek={HO} bak={1} tohum={5} {...KD} />
              {/* kıvılcımlar */}
              {Array.from({length: 10}, (_, i) => {
                const u = ((f - B_SON) * 1.4 + i * 17) % 60;
                return <circle key={i} cx={FIRIN_X + Math.sin(i * 2.1 + u * 0.1) * 30} cy={EV_AYAK - 60 - u * 4} r={3} fill="#ffcf4d" opacity={atesG * (1 - u / 60)} />;
              })}
            </svg>
          </Kamera>
        </Sahne>

        {/* D: duman + Hasan Dağı + obsidyen */}
        <Sahne frame={f} bas={C_SON} son={D_SON} gecis="flas" sure={8}>
          <div style={{position: 'absolute', inset: 0, transform: `translate(${sars.x}px, ${sars.y}px)`}}>
            <DamSahnesi
              kam={kamD}
              halit={<Insan id="hD" frame={f} {...HALIT} {...ILKLER_KIYAFET} x={1080} y={DAM_AYAK} olcek={HO} bak={f >= R(12) && f < R(13) ? 1 : 1} titre={f >= K(11, 3) && f < R(12)} ter={f >= K(11, 5) && f < R(12)} konusuyor={konus && (f < satirT(11) * 30 + 18 || f >= R(12))} {...HD} />}
              on={
                <>
                  <Duman frame={f} bas={dumanBas} x={DAM_DELIK_X} y={DAM_AYAK} guc={f < R(12) ? 1 : interpolate(f, [R(12), R(12) + 30], [1, 0.4], sinirla)} />
                  {f >= R(13) - 10 && (
                    <Ters x={1330}>
                      <Insan id="kmD" frame={f} {...KOMSU} x={1330} y={DAM_AYAK} olcek={HO} bak={1} tohum={3} {...KO} />
                    </Ters>
                  )}
                  {f >= R(13) + 12 && <Obsidyen frame={f} x={obsX} y={obsY} s={0.42} parilti={parilti} />}
                </>
              }
            />
          </div>
        </Sahne>

        {/* E: obsidyen insert: keskin aletler + ayna */}
        <Sahne frame={f} bas={D_SON} son={E_SON} gecis="zoom" sure={10}>
          <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 45%, #6b4a30 0%, #3a2618 70%, #24170f 100%)'}}>
            <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
              {/* deri örtü */}
              <path d="M180 760 C300 640 1600 620 1760 760 C1700 900 300 920 180 760 Z" fill="#8a5a36" stroke={CIZGI} strokeWidth={6} />
              {Array.from({length: 12}, (_, i) => <path key={i} d={`M${300 + i * 110} ${760 + Math.sin(i) * 30} l40 -6`} stroke="#6b4529" strokeWidth={4} />)}
            </svg>
            {/* 1) keskin aletler: çekirdekten yaprak gibi kopan dilgiler + kesilen kamış */}
            {f < K(14, 3) + 6 && (
              <div style={{position: 'absolute', inset: 0, opacity: interpolate(f, [K(14, 3), K(14, 3) + 6], [1, 0], sinirla)}}>
                <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
                  <Obsidyen frame={f} x={620} y={640} s={2.4} parilti={interpolate(f, [D_SON + 10, D_SON + 16, D_SON + 30], [0, 1, 0], sinirla)} />
                  {[0, 1, 2].map((i) => {
                    const b = D_SON + 10 + i * 8;
                    const u = interpolate(f, [b, b + 10], [0, 1], {...sinirla, easing: Easing.out(Easing.cubic)});
                    return (
                      <g key={i} opacity={u} transform={`translate(${760 + u * (160 + i * 120)} ${560 - u * 40 + i * 60}) rotate(${-20 + i * 18})`}>
                        <path d="M-70 0 L60 -14 L74 0 L60 12 Z" fill="#1d1c24" stroke={CIZGI} strokeWidth={4} strokeLinejoin="round" />
                        <path d="M-60 -2 L58 -10" stroke="#9aa3c8" strokeWidth={3} opacity={0.8} />
                      </g>
                    );
                  })}
                  {/* kamış demeti, ortadan kesilir */}
                  {(() => {
                    const kes = interpolate(f, [K(14, 2), K(14, 2) + 8], [0, 1], {...sinirla, easing: Easing.out(Easing.cubic)});
                    return (
                      <g transform="translate(1440 650)">
                        <g transform={`translate(${-kes * 40} ${kes * 10}) rotate(${-kes * 8})`}>
                          {[-24, -8, 8, 24].map((d) => <rect key={d} x={-260} y={d - 6} width={250} height={12} rx={6} fill="#c9b26a" stroke={CIZGI} strokeWidth={3} />)}
                        </g>
                        <g transform={`translate(${kes * 40} ${kes * 10}) rotate(${kes * 8})`}>
                          {[-24, -8, 8, 24].map((d) => <rect key={d} x={10} y={d - 6} width={250} height={12} rx={6} fill="#c9b26a" stroke={CIZGI} strokeWidth={3} />)}
                        </g>
                        {kes > 0 && kes < 1 && <path d="M0 -70 L0 70" stroke="#fff" strokeWidth={6} opacity={1 - kes} />}
                      </g>
                    );
                  })()}
                </svg>
                <Pop frame={f} bas={K(14, 1)} son={K(14, 3) + 6} x={960} y={170}><Etk metin="KESKİN ALETLER" boy={72} /></Pop>
              </div>
            )}
            {/* 2) obsidyen ayna: içinde Halit'in yansıması */}
            {f >= K(14, 3) && (
              <div style={{position: 'absolute', inset: 0, opacity: interpolate(f, [K(14, 3), K(14, 3) + 8], [0, 1], sinirla), transform: `scale(${interpolate(f, [K(14, 3), E_SON], [0.94, 1.04], sinirla)})`}}>
                <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
                  <defs>
                    <clipPath id="ayna-ic"><ellipse cx={960} cy={500} rx={300} ry={330} /></clipPath>
                    <linearGradient id="ayna-cam" x1="0" y1="0" x2="1" y2="1">
                      <stop offset="0" stopColor="#3a3a48" />
                      <stop offset="0.5" stopColor="#14131a" />
                      <stop offset="1" stopColor="#25242e" />
                    </linearGradient>
                  </defs>
                  <ellipse cx={960} cy={500} rx={340} ry={370} fill="#c9a06a" stroke={CIZGI} strokeWidth={8} />
                  <ellipse cx={960} cy={500} rx={340} ry={370} fill="none" stroke="#a37a48" strokeWidth={18} strokeDasharray="30 22" opacity={0.5} />
                  <ellipse cx={960} cy={500} rx={300} ry={330} fill="url(#ayna-cam)" stroke={CIZGI} strokeWidth={6} />
                  <g clipPath="url(#ayna-ic)" opacity={0.7} style={{filter: 'brightness(0.62) contrast(1.1) saturate(0.6)'}}>
                    <Insan id="ayn" frame={f} {...HALIT} {...ILKLER_KIYAFET} x={960} y={1420} olcek={1.9} bak={0} {...cizelge(f, [[satirT(14), 'yan', 'saskin'], [kelimeT(14, 5), 'yan', 'gulumse']])} />
                  </g>
                  {/* parlama süpürmesi */}
                  <g clipPath="url(#ayna-ic)">
                    <rect x={interpolate(f, [K(14, 4), K(14, 4) + 18], [500, 1500], sinirla)} y={100} width={70} height={800} fill="#fff" opacity={0.22} transform="rotate(20 960 500)" />
                  </g>
                  <path d="M760 300 q60 -80 150 -100" stroke="#fff" strokeWidth={10} fill="none" opacity={0.35} strokeLinecap="round" />
                </svg>
                <Pop frame={f} bas={K(14, 4)} son={E_SON} x={960} y={70}><Etk metin="OBSİDYEN AYNA" boy={60} /></Pop>
              </div>
            )}
          </AbsoluteFill>
        </Sahne>

        {/* F: final: deliğe bakış */}
        <Sahne frame={f} bas={E_SON} son={SON} gecis="flas" sure={8}>
          <DamSahnesi kam={kamF} halit={<Insan id="hF" frame={f} {...HALIT} {...ILKLER_KIYAFET} x={1140} y={DAM_AYAK} olcek={HO} bak={-1} konusuyor={konus} {...HF} />} on={<Duman frame={f} bas={E_SON - 60} x={DAM_DELIK_X} y={DAM_AYAK} guc={0.35} />} />
        </Sahne>
      </SahneAlani>

      {/* anlatım balonu: "sokak yok" — Halit'in aklındaki bugünkü sokak, üstüne kırmızı çarpı */}
      <AnlatimBalonu frame={f} bas={K(7, 1)} son={K(7, 4) + 4} x={1340} y={250} w={460} h={270} kuyruk={[1150, 430]}>
        {(t) => (
          <>
            <div style={{position: 'absolute', left: 0, top: 0, width: 460, height: 270, background: '#bfe0f0'}} />
            <svg width={460} height={270} style={{position: 'absolute', left: 0, top: 0}}>
              {[0, 1, 2, 3].map((i) => <rect key={i} x={20 + i * 110} y={40 + (i % 2) * 20} width={90} height={150 - (i % 2) * 20} fill={['#e7c49a', '#cfd9cf', '#e2c9bf', '#d7cdb8'][i]} stroke={CIZGI} strokeWidth={4} />)}
              {[0, 1, 2, 3].map((i) => <rect key={`p${i}`} x={40 + i * 110} y={80 + (i % 2) * 20} width={40} height={34} fill="#9cbccc" stroke={CIZGI} strokeWidth={3} />)}
              <rect x={0} y={190} width={460} height={80} fill="#6d6d72" />
              <path d="M0 230 L460 230" stroke="#fff" strokeWidth={6} strokeDasharray="30 22" strokeDashoffset={-t * 3} />
              {(() => {
                const u = interpolate(f, [K(7, 3), K(7, 3) + 8], [0, 1], {...sinirla, easing: Easing.out(Easing.back(2))});
                return u > 0 ? (
                  <g transform={`translate(230 140) scale(${u})`} stroke="#d62b1f" strokeWidth={30} strokeLinecap="round">
                    <path d="M-110 -90 L110 90 M110 -90 L-110 90" />
                  </g>
                ) : null;
              })()}
            </svg>
          </>
        )}
      </AnlatimBalonu>

      {/* başlık ve etiketler (boş alanlarda, kısa) */}
      <Kart frame={f} bas={K(1, 1)} son={R(2) - 2} ust="ÇATALHÖYÜK" alt="9.000 YIL ÖNCE · KONYA OVASI" y={110} />
      <Pop frame={f} bas={K(2, 2)} son={R(3) - 4} x={1500} y={170}><Etk metin="BOĞA BOYNUZLARI" boy={58} /></Pop>
      <Pop frame={f} bas={K(4, 5)} son={R(5)} x={960} y={110}><Etk metin="TEK ÇIKIŞ: TAVAN!" boy={64} /></Pop>
      <Pop frame={f} bas={K(6, 3)} son={R(7) - 2} x={960} y={120} tok><Etk metin="YÜZLERCE DAM!" boy={76} /></Pop>
      <Pop frame={f} bas={K(12, 5)} son={R(13) - 4} x={960} y={130} tok><Etk metin="HASAN DAĞI" boy={80} /></Pop>
      <Pop frame={f} bas={K(13, 7)} son={D_SON - 2} x={1250} y={150} tok><Etk metin="OBSİDYEN" boy={80} /></Pop>
      <Pop frame={f} bas={K(15, 4)} son={SON - 12} x={1500} y={220} tok><Etk metin="?" boy={170} /></Pop>
      <Pop frame={f} bas={K(0, 5)} son={R(1) - 2} x={960} y={110} tok><Etk metin="KAPI YOK!" boy={86} /></Pop>

      {/* göz açılışı: göz kapağı gibi iki siyah bant açılır, bir kez kırpar */}
      {f < 26 && (() => {
        const a = interpolate(f, [0, 8, 12, 15, 24], [0, 0.55, 0.3, 0.3, 1], {...sinirla, easing: yum});
        const h = 540 * (1 - a);
        return (
          <>
            <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: h, background: '#0b0806', borderBottomLeftRadius: '50% 30%', borderBottomRightRadius: '50% 30%'}} />
            <div style={{position: 'absolute', left: 0, bottom: 0, width: 1920, height: h, background: '#0b0806', borderTopLeftRadius: '50% 30%', borderTopRightRadius: '50% 30%'}} />
          </>
        );
      })()}
      {/* karartma (final) */}
      <AbsoluteFill style={{background: '#000', opacity: karar}} />

      <Filigran frame={f} metin={KANAL} konumlar={[[60, 60], [1600, 70], [70, 560], [1580, 560]]} />
      <AbonelikHatirlatma frame={f} bas={R(9) + 10} />

      <ZeminKarartma />
      <Altyazi frame={f} />
      {/* ateş kıvılcımı importu kullanılmazsa uyarı vermesin */}
      {false && <svg><Ates frame={f} x={0} y={0} /></svg>}
      {void DAG_X}
      {void OLCEK}
    </AbsoluteFill>
  );
};
