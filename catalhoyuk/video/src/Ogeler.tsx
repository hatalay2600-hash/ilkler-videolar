import React from 'react';
import {AbsoluteFill, Easing, interpolate} from 'remotion';
import {SANS, SERIF} from './fontlar';
import {ALTYAZI_ALAN, DIKEY, FILIGRAN_KONUM, H, HATIRLATMA, KARARTMA, MERKEZ, SAHNE_KAYDIR, W} from './ekran';
export {SAHNE_KAYDIR, W, H, YON} from './ekran';
import {KELIMELER, KIM} from './kelimeler';
import {kare} from './zaman';
import {CIZGI} from './Karakter';

export {SANS, SERIF};

const yumusak = Easing.inOut(Easing.cubic);
const sinirla = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// ---------- 2D kamera ----------
export type Anahtar = {f: number; x: number; y: number; s: number};
export const Kamera: React.FC<{frame: number; a: Anahtar[]; merkez?: [number, number]; canli?: boolean; children: React.ReactNode}> = ({frame, a, merkez = MERKEZ, canli = true, children}) => {
  let {x, y, s} = a[0];
  for (let i = 0; i < a.length - 1; i++) {
    if (frame >= a[i].f) {
      const u = interpolate(frame, [a[i].f, a[i + 1].f], [0, 1], {...sinirla, easing: yumusak});
      x = a[i].x + (a[i + 1].x - a[i].x) * u;
      y = a[i].y + (a[i + 1].y - a[i].y) * u;
      s = a[i].s + (a[i + 1].s - a[i].s) * u;
    }
  }
  if (canli) {
    // elde tutulan kamera gibi çok hafif sürüklenme: kadraj hiçbir zaman tamamen donmaz
    x += Math.sin(frame * 0.031) * 5 + Math.sin(frame * 0.013) * 4;
    y += Math.cos(frame * 0.027) * 3;
    s *= 1 + Math.sin(frame * 0.019) * 0.006;
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H * 0.75, transformOrigin: '0 0', transform: `translate(${merkez[0] - x * s}px, ${merkez[1] - y * s}px) scale(${s})`}}>
      {children}
    </div>
  );
};

// ---------- Sahne + geçiş ----------
export type Gecis = 'yok' | 'fade' | 'iris' | 'kaydir' | 'silme' | 'zoom' | 'flas' | 'whip' | 'whipSol';
export const Sahne: React.FC<{frame: number; bas: number; son: number; gecis?: Gecis; sure?: number; children: React.ReactNode}> = ({
  frame, bas, son, gecis = 'fade', sure = 12, children,
}) => {
  if (frame < bas || frame >= son) return null;
  const u = gecis === 'yok' ? 1 : interpolate(frame, [bas, bas + sure], [0, 1], {...sinirla, easing: Easing.inOut(Easing.cubic)});
  // SahneAlani SAHNE_KAYDIR kadar yukarı kaydırabildiği için yükseklik H + SAHNE_KAYDIR (yoksa altta siyah şerit kalır)
  const st: React.CSSProperties = {position: 'absolute', left: 0, top: 0, width: W, height: H + SAHNE_KAYDIR, overflow: 'hidden'};
  if (gecis === 'fade') st.opacity = u;
  if (gecis === 'iris') st.clipPath = `circle(${u * 75}% at 50% 45%)`;
  if (gecis === 'kaydir') st.transform = `translateX(${(1 - u) * W}px)`;
  if (gecis === 'whip' || gecis === 'whipSol') {
    const yonu = gecis === 'whip' ? 1 : -1;
    st.transform = `translateX(${(1 - u) * W * yonu}px)`;
    st.filter = `blur(${Math.sin(u * Math.PI) * 14}px)`;
  }
  if (gecis === 'silme') st.clipPath = `polygon(0 0, ${u * 220}% 0, ${u * 220 - 120}% 100%, 0 100%)`;
  if (gecis === 'zoom') {
    st.opacity = u;
    st.transform = `scale(${1.25 - 0.25 * u})`;
    st.filter = `blur(${(1 - u) * 10}px)`;
  }
  const flas = gecis === 'flas' ? interpolate(frame, [bas, bas + 2, bas + sure], [0, 0.9, 0], sinirla) : 0;
  return (
    <div style={st}>
      {children}
      {flas > 0 && <AbsoluteFill style={{background: '#fffbe8', opacity: flas}} />}
    </div>
  );
};

// ---------- Belirip kaybolan öğe ----------
export const Pop: React.FC<{frame: number; bas: number; son?: number; x: number; y: number; dondur?: number; tok?: boolean; children: React.ReactNode}> = ({
  frame, bas, son = 1e9, x, y, dondur = 0, tok = false, children,
}) => {
  if (frame < bas || frame >= son) return null;
  const s = tok
    ? interpolate(frame, [bas, bas + 4, bas + 7], [2.2, 0.92, 1], sinirla)
    : interpolate(frame, [bas, bas + 5, bas + 8], [0.4, 1.12, 1], sinirla);
  const o = Math.min(interpolate(frame, [bas, bas + 3], [0, 1], sinirla), interpolate(frame, [son - 5, son], [1, 0], sinirla));
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%, -50%) rotate(${dondur}deg) scale(${s})`, opacity: o}}>
      {children}
    </div>
  );
};

/** damga vurulunca ekran sarsıntısı */
export const sarsinti = (frame: number, bas: number) => {
  const u = frame - bas;
  if (u < 0 || u > 10) return {x: 0, y: 0};
  const g = (10 - u) / 10;
  return {x: Math.sin(u * 2.7) * 14 * g, y: Math.cos(u * 3.3) * 10 * g};
};

// ---------- Kartlar / rozetler ----------
export const Etiket: React.FC<{metin: string}> = ({metin}) => (
  <div
    style={{
      fontFamily: SANS, fontWeight: 800, fontSize: 30, letterSpacing: 2, color: '#f6efda', background: '#3c4527',
      padding: '10px 22px', borderRadius: 8, border: '3px solid #f6efda', boxShadow: '0 0 0 3px #3c4527, 0 8px 18px rgba(0,0,0,0.3)', whiteSpace: 'nowrap',
    }}
  >
    {metin}
  </div>
);

export const Rozet: React.FC<{ust: string; alt: string; renk?: string}> = ({ust, alt, renk = '#c0392b'}) => (
  <div
    style={{
      width: 230, height: 230, borderRadius: '50%', background: renk, border: `6px solid ${CIZGI}`, boxShadow: 'inset 0 0 0 8px rgba(255,255,255,0.35), 0 10px 24px rgba(0,0,0,0.3)',
      display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, color: '#fff', textAlign: 'center',
    }}
  >
    <div style={{fontSize: 74, fontWeight: 800, lineHeight: 1}}>{ust}</div>
    <div style={{fontSize: 30, fontWeight: 800, letterSpacing: 2}}>{alt}</div>
  </div>
);

export const Balon: React.FC<{metin: string; renk?: string}> = ({metin, renk = '#2f8a3e'}) => (
  <div style={{background: '#fffdf6', border: `5px solid ${CIZGI}`, borderRadius: 40, padding: '14px 28px', fontFamily: SANS, fontWeight: 800, fontSize: 40, color: renk, whiteSpace: 'nowrap', boxShadow: '0 8px 18px rgba(0,0,0,0.25)'}}>
    {metin}
  </div>
);

export const Kupa: React.FC = () => (
  <div style={{width: 360, background: '#fffaf0', border: `5px solid ${CIZGI}`, borderRadius: 26, padding: '18px 0 20px', textAlign: 'center', boxShadow: '0 12px 28px rgba(0,0,0,0.3)'}}>
    <svg viewBox="0 0 160 150" width={170} height={160}>
      <path d="M40 10 L120 10 L114 70 Q80 100 46 70 Z" fill="#e7b73a" stroke={CIZGI} strokeWidth={5} strokeLinejoin="round" />
      <path d="M40 22 Q8 22 14 48 Q20 66 46 66 M120 22 Q152 22 146 48 Q140 66 114 66" fill="none" stroke={CIZGI} strokeWidth={6} />
      <rect x={70} y={88} width={20} height={26} fill="#d4a12c" stroke={CIZGI} strokeWidth={4} />
      <rect x={46} y={114} width={68} height={24} rx={4} fill="#5b3a22" stroke={CIZGI} strokeWidth={4} />
      <path d="M80 26 L86 40 L100 40 L89 49 L93 63 L80 55 L67 63 L71 49 L60 40 L74 40 Z" fill="#fff4c4" />
    </svg>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 30, color: '#2a2a2a', lineHeight: 1.15}}>
      YILIN BELEDİYE
      <br />
      <span style={{color: '#c0392b'}}>BAŞKANI</span>
    </div>
  </div>
);

export const RadyoLogo: React.FC<{zayif?: boolean}> = ({zayif}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: 14, background: '#1f2a44', border: `5px solid ${CIZGI}`, borderRadius: 20, padding: '14px 24px', boxShadow: '0 10px 22px rgba(0,0,0,0.3)'}}>
    <svg viewBox="0 0 80 70" width={80} height={70}>
      <rect x={4} y={18} width={72} height={48} rx={8} fill="#e7b73a" stroke={CIZGI} strokeWidth={4} />
      <circle cx={26} cy={42} r={14} fill="#2a2a2a" />
      <rect x={46} y={30} width={22} height={8} rx={2} fill="#2a2a2a" />
      <line x1={20} y1={18} x2={50} y2={2} stroke={CIZGI} strokeWidth={4} strokeLinecap="round" />
    </svg>
    {zayif ? (
      <svg viewBox="0 0 70 60" width={70} height={60}>
        {[0, 1, 2, 3].map((i) => (
          <rect key={i} x={i * 17} y={44 - i * 13} width={12} height={16 + i * 13} fill={i === 0 ? '#ff6b5b' : '#55607a'} />
        ))}
      </svg>
    ) : (
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 44, color: '#fff'}}>
        BEST <span style={{color: '#e7b73a'}}>FM</span>
      </div>
    )}
  </div>
);

export const OnAir: React.FC<{frame: number}> = ({frame}) => {
  const yan = Math.sin(frame * 0.25) > -0.6;
  return (
    <div
      style={{
        fontFamily: SANS, fontWeight: 800, fontSize: 34, letterSpacing: 3, padding: '8px 18px', borderRadius: 10, border: `4px solid ${CIZGI}`,
        background: yan ? '#e0392f' : '#6a2a26', color: yan ? '#fff' : '#d9b0aa', boxShadow: yan ? '0 0 30px rgba(255,80,60,0.8)' : 'none', whiteSpace: 'nowrap',
      }}
    >
      ● CANLI YAYIN
    </div>
  );
};

export const Damga: React.FC = () => (
  <div
    style={{
      fontFamily: SANS, fontWeight: 800, fontSize: 64, lineHeight: 1.05, color: '#c4261c', border: '10px solid #c4261c', borderRadius: 18,
      padding: '18px 34px', textAlign: 'center', background: 'rgba(255,240,230,0.35)', mixBlendMode: 'multiply',
    }}
  >
    GÖREVDEN
    <br />
    AZLEDİLDİNİZ
  </div>
);

export const KaraBulut: React.FC<{frame: number}> = ({frame}) => (
  <svg viewBox="0 0 240 200" width={240} height={200} style={{overflow: 'visible'}}>
    <path d="M30 80 Q20 40 60 40 Q70 10 110 18 Q140 0 170 26 Q215 22 212 62 Q232 92 196 100 L44 100 Q8 100 30 80 Z" fill="#5c6470" stroke={CIZGI} strokeWidth={5} />
    {[0, 1, 2, 3, 4].map((i) => {
      const u = ((frame * 0.07 + i / 5) % 1);
      return <line key={i} x1={50 + i * 34} y1={108 + u * 80} x2={44 + i * 34} y2={124 + u * 80} stroke="#7fb6e0" strokeWidth={5} strokeLinecap="round" opacity={1 - u} />;
    })}
  </svg>
);

export const Kalpler: React.FC = () => null;

// ---------- Ekran düzeni: sahne alanı + zemin karartması + altyazı ----------
// Sorun (kibar/pala): altyazı kutusu karakterlerin bacaklarının/gövdesinin üstüne biniyordu.
// Çözüm (rakip kanal ölçüsü): karakterler ekranın ORTASINDA (baş ~770, ayak ~1280-1340), altyazı ayakların hemen altında (y ~1370-1550).
// Kamera y'si ayak çizgisini ekranda AYAK_HEDEF aralığına koyacak şekilde seçilir (dikeyde kaydırma öncesi değer; SahneAlani SAHNE_KAYDIR kadar yukarı alır).
// Sahne TAM EKRAN kalır: zemin ekranın en altına kadar renkli görünür (koyu bant/karartma yok; kullanıcı: "şablon/kopya içerik
// gibi görünmesin"). Okunabilirlik için yalnız altyazının arkasında çok hafif, yumuşak kenarlı bir gölge (ZeminKarartma).
// SAHNE_KAYDIR, altyazı alanı ve arayüz sınırları ekran.ts'ten gelir (dikey/yatay).
export const AYAK_SINIRI = DIKEY ? 1450 : 830; // ekranda hiçbir karakterin ayağı/gövdesi bunun altına inmez
export const AYAK_HEDEF: [number, number] = DIKEY ? [1400, 1440] : [750, 800]; // geniş/ikili planda ayak çizgisi burada: karakterler ekranın ortasında
export const SahneAlani: React.FC<{children: React.ReactNode}> = ({children}) => (
  <div style={{position: 'absolute', inset: 0, overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H + SAHNE_KAYDIR, transform: `translateY(${-SAHNE_KAYDIR}px)`}}>{children}</div>
  </div>
);
export const ZeminKarartma: React.FC<{renk?: string}> = ({renk = '16,14,13'}) => (
  <div
    style={{
      // yalnız altyazı bandında (y ~1340-1580) hafif gölge; üstü ve altı sahnenin kendisi
      position: 'absolute', left: 0, right: 0, top: KARARTMA.top, height: KARARTMA.height,
      background: `linear-gradient(180deg, rgba(${renk},0) 0%, rgba(${renk},0.28) 30%, rgba(${renk},0.28) 70%, rgba(${renk},0) 100%)`,
    }}
  />
);

/** Pozların değiştiği karelerden f'ye en yakın geçmiş olanı (Karakter `degisim` prop'u için). */
export const sonEsik = (f: number, esikler: number[]) => {
  let s: number | undefined;
  for (const e of esikler) if (f >= e && (s === undefined || e > s)) s = e;
  return s;
};

// ---------- Kelime vurgulu altyazı ----------
// Hepsi karartılmış zeminde y ~1170-1400, x 60-920 (alt ~520 px ve sağ ~150 px platform arayüzü).
//  'sinema' : kutusuz büyük serif, aktif kelime altın
//  'pop'    : 2-3 kelimelik gruplar, kalın sans + siyah kontur; kelimeler söylendikçe zıplayarak gelir, aktif kelime konuşanın renginde
//  'vurgu'  : kalın sans, söylenmemiş kelimeler soluk, aktif kelimenin arkasında konuşanın renginde marker
//  'serit'  : hafif eğik krem kâğıt şerit + kalın kontur gölge, serif koyu yazı, aktif kelime kırmızı altı çizili
//  'kisa'   : Shorts varsayılanı. 1-2 kelime akar (uzun cümle yok), kalın beyaz + kalın siyah kontur, aktif kelime sarı, her grup zıplayarak gelir
export type AltyaziStil = 'sinema' | 'pop' | 'vurgu' | 'serit' | 'kisa';
export const ALTYAZI_STIL: AltyaziStil = 'kisa'; // kanal varsayılanı (kullanıcının seçimi Kas 2026: 1-2 kelime akan altyazı)
// Hassas kelimeler (guvenli-icerik.md): altyazıda yazılır ama aktif-kelime vurgusu (marker/renk) almaz. Projeye göre doldur.
export const VURGUSUZ: string[] = [];
const _norm = (w: string) => w.replace(/İ/g, 'i').replace(/I/g, 'ı').toLowerCase().replace(/[^a-zçğıöşü0-9]/g, '');
const vurgusuz = (w: string) => VURGUSUZ.includes(_norm(w));
const KONUSAN_RENK: Record<string, string> = {A: '#ffd34d', B: '#ff8fb1', C: '#7fd6ff', D: '#a8e06a', E: '#ffb86b'};

type Grup = {kelimeler: {w: string; f: number}[]; bas: number; satir: number};
const grupla = (max: number): Grup[] => {
  const out: Grup[] = [];
  const satirSay = Math.max(...KELIMELER.map((k) => k.satir)) + 1;
  for (let s = 0; s < satirSay; s++) {
    const ws = KELIMELER.filter((k) => k.satir === s);
    if (!ws.length) continue;
    const parca = Math.ceil(ws.length / max);
    const boy = Math.ceil(ws.length / parca);
    for (let i = 0; i < ws.length; i += boy) {
      const dilim = ws.slice(i, i + boy).map((k) => ({w: k.w, f: kare(k.s)}));
      out.push({kelimeler: dilim, bas: dilim[0].f, satir: s});
    }
  }
  return out;
};
const GRUP6 = grupla(6);
const GRUP3 = grupla(3);
const GRUP2 = grupla(2);
const grupBul = (gs: Grup[], frame: number) => {
  let gi = 0;
  for (let i = 0; i < gs.length; i++) if (frame >= gs[i].bas - 1) gi = i;
  const g = gs[gi];
  let aktif = 0;
  g.kelimeler.forEach((k, i) => {
    if (frame >= k.f) aktif = i;
  });
  const n = g.kelimeler.length;
  const kir = n <= 3 ? n : Math.ceil(n / 2);
  const satirlar = [
    g.kelimeler.slice(0, kir).map((k, i) => ({...k, i})),
    g.kelimeler.slice(kir).map((k, i) => ({...k, i: i + kir})),
  ].filter((s) => s.length);
  return {g, aktif, satirlar, renk: KONUSAN_RENK[KIM[g.satir] ?? 'A'] ?? KONUSAN_RENK.A};
};
const ALAN: React.CSSProperties = {
  position: 'absolute', left: ALTYAZI_ALAN.left, width: ALTYAZI_ALAN.width, top: ALTYAZI_ALAN.top, height: ALTYAZI_ALAN.height, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
};

export const Altyazi: React.FC<{frame: number; stil?: AltyaziStil}> = ({frame, stil = ALTYAZI_STIL}) => {
  if (stil === 'kisa') {
    const {g, aktif} = grupBul(GRUP2, frame);
    const giris = interpolate(frame, [g.bas - 1, g.bas + 3, g.bas + 6], [0.6, 1.12, 1], sinirla);
    const metin = g.kelimeler.map((k) => k.w).join(' ');
    const boy = Math.min(ALTYAZI_ALAN.yaziMax, Math.floor((ALTYAZI_ALAN.width * 1.75) / Math.max(metin.length, 8)));
    return (
      <div style={{...ALAN, flexDirection: 'row', gap: '0 24px', opacity: frame >= g.bas - 1 ? 1 : 0, transform: `scale(${giris})`}}>
        {g.kelimeler.map((k, i) => (
          <span
            key={i}
            style={{
              fontFamily: SANS, fontWeight: 800, fontSize: boy, lineHeight: 1.1, whiteSpace: 'nowrap',
              color: i === aktif && !vurgusuz(k.w) ? '#ffd23a' : '#fff',
              WebkitTextStroke: `${ALTYAZI_ALAN.kontur}px #111`, paintOrder: 'stroke fill', textShadow: '0 6px 0 rgba(0,0,0,0.5)',
            }}
          >
            {k.w}
          </span>
        ))}
      </div>
    );
  }
  if (stil === 'pop') {
    const {g, aktif, renk} = grupBul(GRUP3, frame);
    return (
      <div style={{...ALAN, flexDirection: 'row', flexWrap: 'wrap', gap: '0 22px', left: 50, width: 880}}>
        {g.kelimeler.map((k, i) => {
          const gor = frame >= k.f - 1;
          const p = interpolate(frame, [k.f - 1, k.f + 3, k.f + 7], [0.7, 1.14, 1], sinirla);
          return (
            <span
              key={i}
              style={{
                display: 'inline-block', fontFamily: SANS, fontWeight: 800, fontSize: 84, lineHeight: 1.12,
                color: i === aktif ? renk : '#fff', WebkitTextStroke: '12px #141110', paintOrder: 'stroke fill', textShadow: '0 8px 0 rgba(0,0,0,0.45)',
                opacity: gor ? 1 : 0, transform: `scale(${gor ? p : 0.7}) rotate(${i === aktif ? -2 : 0}deg)`,
              }}
            >
              {k.w}
            </span>
          );
        })}
      </div>
    );
  }
  const {g, aktif, satirlar, renk} = grupBul(GRUP6, frame);
  const giris = interpolate(frame, [g.bas - 1, g.bas + 4], [0, 1], sinirla);
  const kay = {opacity: giris, transform: `translateY(${(1 - giris) * 14}px)`};
  if (stil === 'vurgu') {
    // uzun satır ekrandan taşmasın: en uzun satıra göre yazı boyu küçülür (860 px'e sığar)
    const enUzun = Math.max(...satirlar.map((s) => s.map((k) => k.w).join(' ').length + s.length * 0.45));
    const boy = Math.min(58, Math.floor(900 / (enUzun * 0.56)));
    return (
      <div style={{...ALAN, ...kay}}>
        {satirlar.map((s, si) => (
          <div
            key={si}
            style={{
              fontFamily: SANS, fontWeight: 800, fontSize: boy, lineHeight: 1.32, color: '#fff', textAlign: 'center', whiteSpace: 'nowrap',
              // koyu zemin olmadığı için okunabilirlik yazının kendi konturu + gölgesiyle
              WebkitTextStroke: '9px #141110', paintOrder: 'stroke fill', textShadow: '0 4px 10px rgba(0,0,0,0.55)',
            }}
          >
            {s.map((k) => (
              <span
                key={k.i}
                style={{
                  padding: '0 10px', margin: '0 2px', borderRadius: 12, background: (k.i === aktif && !vurgusuz(k.w)) ? renk : 'transparent',
                  color: (k.i === aktif && !vurgusuz(k.w)) ? '#17120c' : k.i <= aktif ? '#fff' : 'rgba(255,255,255,0.72)',
                  WebkitTextStroke: (k.i === aktif && !vurgusuz(k.w)) ? '0px' : undefined, textShadow: (k.i === aktif && !vurgusuz(k.w)) ? 'none' : undefined,
                  boxShadow: (k.i === aktif && !vurgusuz(k.w)) ? '0 4px 0 #141110' : undefined,
                }}
              >
                {k.w}
              </span>
            ))}
          </div>
        ))}
      </div>
    );
  }
  if (stil === 'serit') {
    return (
      <div style={ALAN}>
        <div
          style={{
            background: '#f6ecd6', border: '5px solid #1d1a17', borderRadius: 10, padding: '12px 30px 16px', boxShadow: '8px 9px 0 #1d1a17',
            textAlign: 'center', opacity: giris, transform: `rotate(-1.6deg) scale(${0.85 + giris * 0.15})`,
          }}
        >
          {satirlar.map((s, si) => (
            <div key={si} style={{fontFamily: SERIF, fontWeight: 700, fontSize: 52, lineHeight: 1.22, color: '#1d1a17'}}>
              {s.map((k) => (
                <span key={k.i} style={{color: k.i === aktif ? '#c8362b' : undefined, borderBottom: `5px solid ${k.i === aktif ? '#c8362b' : 'transparent'}`}}>
                  {k.w}{' '}
                </span>
              ))}
            </div>
          ))}
        </div>
      </div>
    );
  }
  return (
    <div style={{...ALAN, ...kay}}>
      {satirlar.map((s, si) => (
        <div key={si} style={{fontFamily: SERIF, fontWeight: 700, fontSize: 64, lineHeight: 1.2, color: '#fbf7ee', textShadow: '0 3px 10px rgba(0,0,0,0.85)', textAlign: 'center'}}>
          {s.map((k) => (
            <span key={k.i} style={{color: k.i === aktif ? '#f2cf7a' : undefined}}>
              {k.w}{' '}
            </span>
          ))}
        </div>
      ))}
    </div>
  );
};

// ---------- Anlatım balonu: içinde küçük bir animasyon oynar ----------
// Anlatıcı bir şeyi hatırlarken/hayal ederken/anlatırken o şey balonun içinde canlanır
// (ör. "içtima beşte" → balonda saat 05:00'e döner; "komutan gelecek" → balonda komutan yürür).
// `children` bir fonksiyondur: (t) => içerik. t = balon açıldığından beri geçen kare; iç sahne kendi saatiyle oynar.
// İç sahne koordinatı: 0..w x 0..h (balonun içi). Karakter koyarken olcek 0.4-0.7, Kamera gerekmez.
// tur: 'dusunce' = bulut kenar + küçülen baloncuk kuyruk (hayal/hatıra); 'konusma' = yuvarlak kenar + üçgen kuyruk (birinin anlattığı).
export const AnlatimBalonu: React.FC<{
  frame: number; bas: number; son: number;
  x: number; y: number; w?: number; h?: number; // balon merkezi (ekran px) ve iç boyut
  kuyruk?: [number, number]; // kuyruğun uzandığı nokta: konuşan/düşünen karakterin başı (ekran px)
  tur?: 'dusunce' | 'konusma';
  zemin?: string; // iç sahne arka plan rengi
  children: (t: number) => React.ReactNode;
}> = ({frame, bas, son, x, y, w = 520, h = 380, kuyruk, tur = 'dusunce', zemin = '#fffdf6', children}) => {
  if (frame < bas || frame >= son) return null;
  const t = frame - bas;
  // önce kuyruk baloncukları, sonra balon esneyerek açılır; sonda küçülerek kapanır
  const ac = interpolate(t, [4, 10, 14], [0, 1.08, 1], sinirla);
  const kapa = interpolate(frame, [son - 6, son], [1, 0], sinirla);
  const s = ac * kapa;
  const rx = w / 2, ry = h / 2;
  const kenar = 26; // bulut tümseği yarıçapı
  const n = Math.round((Math.PI * (rx + ry)) / (kenar * 1.25));
  const tumsek = [...Array(n)].map((_, i) => {
    const a = (i / n) * Math.PI * 2;
    return {cx: Math.cos(a) * (rx + 4), cy: Math.sin(a) * (ry + 4)};
  });
  const P = kenar + 20; // svg pay
  const kuyrukEl = (() => {
    if (!kuyruk) return null;
    const dx = kuyruk[0] - x, dy = kuyruk[1] - y;
    const L = Math.hypot(dx, dy) || 1;
    const ux = dx / L, uy = dy / L;
    // balon kenarından (elips yaklaşık) karaktere doğru
    const kenarU = 1 / Math.sqrt((ux * ux) / (rx * rx) + (uy * uy) / (ry * ry));
    if (tur === 'dusunce') {
      return [0.25, 0.55, 0.8].map((k, i) => {
        const g = interpolate(t, [i * 2, i * 2 + 4], [0, 1], sinirla) * kapa;
        const d = kenarU + 18 + (L - kenarU - 30) * k;
        const r = [22, 15, 10][i];
        return <circle key={i} cx={x + ux * d} cy={y + uy * d} r={r * g} fill="#fffdf6" stroke={CIZGI} strokeWidth={5} />;
      });
    }
    const px = -uy, py = ux; // dik
    const b0x = x + ux * (kenarU - 20), b0y = y + uy * (kenarU - 20);
    const uc = Math.min(L - 30, kenarU + 110);
    return (
      <path
        d={`M${b0x + px * 34} ${b0y + py * 34} L${x + ux * uc} ${y + uy * uc} L${b0x - px * 34} ${b0y - py * 34} Z`}
        fill="#fffdf6" stroke={CIZGI} strokeWidth={5} strokeLinejoin="round" opacity={s > 0.05 ? 1 : 0}
      />
    );
  })();
  return (
    <>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', pointerEvents: 'none'}}>{kuyrukEl}</svg>
      <div style={{position: 'absolute', left: x, top: y, width: 0, height: 0, transform: `scale(${s})`}}>
        <svg width={w + P * 2} height={h + P * 2} viewBox={`${-rx - P} ${-ry - P} ${w + P * 2} ${h + P * 2}`} style={{position: 'absolute', left: -rx - P, top: -ry - P, overflow: 'visible', filter: 'drop-shadow(0 10px 16px rgba(0,0,0,0.3))'}}>
          {tur === 'dusunce' ? (
            <>
              {tumsek.map((c, i) => <circle key={i} cx={c.cx} cy={c.cy} r={kenar} fill="#fffdf6" stroke={CIZGI} strokeWidth={10} />)}
              {tumsek.map((c, i) => <circle key={`i${i}`} cx={c.cx} cy={c.cy} r={kenar - 5} fill="#fffdf6" />)}
              <ellipse rx={rx + 6} ry={ry + 6} fill="#fffdf6" />
            </>
          ) : (
            <rect x={-rx - 14} y={-ry - 14} width={w + 28} height={h + 28} rx={60} fill="#fffdf6" stroke={CIZGI} strokeWidth={6} />
          )}
        </svg>
        {/* iç sahne: elips (düşünce) / yuvarlak dikdörtgen (konuşma) maske */}
        <div
          style={{
            position: 'absolute', left: -rx, top: -ry, width: w, height: h, overflow: 'hidden', background: zemin,
            clipPath: tur === 'dusunce' ? 'ellipse(50% 50% at 50% 50%)' : 'inset(0 round 48px)',
          }}
        >
          {children(t)}
        </div>
      </div>
    </>
  );
};

// ---------- Shorts ekleri (kullanıcının kalıcı kuralları, Kas 2026) ----------
// Filigran: kanalın adı sahnelerde yer değiştirerek görünür (yeniden yükleyenlere engel). Güvenli alanda, yarı saydam, yüzlerin üstüne gelmez:
// konumları çekim listesine göre seç (boş duvar/gökyüzü köşesi). Her ~4 sn başka yere geçer, aradayken yavaşça süzülür.
export const Filigran: React.FC<{frame: number; metin: string; konumlar?: [number, number][]; aralik?: number}> = ({
  frame, metin, konumlar = FILIGRAN_KONUM, aralik = 4,
}) => {
  const adim = Math.round(aralik * 30);
  const i = Math.floor(frame / adim) % konumlar.length;
  const yerel = frame % adim;
  const op = interpolate(yerel, [0, 10, adim - 10, adim], [0, 0.42, 0.42, 0], sinirla);
  const [x, y] = konumlar[i];
  return (
    <div style={{position: 'absolute', left: x + yerel * 0.25, top: y, fontFamily: SANS, fontWeight: 800, fontSize: 34, letterSpacing: 4,
      color: '#fff', opacity: op, WebkitTextStroke: '5px rgba(0,0,0,0.6)', paintOrder: 'stroke fill', transform: 'rotate(-6deg)', pointerEvents: 'none'}}>
      {metin}
    </div>
  );
};

// Video ortasında tek, kısa hatırlatma: "ABONE OL" + "TAKİP ET" (aynı video YouTube ve Instagram'a gider). Sonda çağrı YOK (video döngüye girsin).
export const AbonelikHatirlatma: React.FC<{frame: number; bas: number; sure?: number; y?: number; metinler?: [string, string]}> = ({
  frame, bas, sure = 75, y = HATIRLATMA.y, metinler = DIKEY ? ['ABONE OL', 'TAKİP ET'] : ['ABONE OL', 'BEĞEN'],
}) => {
  const t = frame - bas;
  if (t < 0 || t > sure) return null;
  const gir = interpolate(t, [0, 8], [0, 1], {...sinirla, easing: Easing.out(Easing.back(1.6))});
  const cik = interpolate(t, [sure - 8, sure], [1, 0], sinirla);
  const tik = interpolate(t, [24, 30, 36], [1, 0.86, 1], sinirla);
  const kutu = (renk: string, yazi: string, gecik: number): React.ReactNode => (
    <div style={{background: renk, color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 46, padding: '16px 34px', borderRadius: 60,
      border: '5px solid #111', boxShadow: '0 8px 0 #111', transform: `scale(${interpolate(t, [gecik, gecik + 8], [0.5, 1], {...sinirla, easing: Easing.out(Easing.back(2))}) * (gecik === 0 ? tik : 1)})`}}>
      {yazi}
    </div>
  );
  return (
    <div style={{position: 'absolute', left: HATIRLATMA.sol, width: HATIRLATMA.genislik, top: y, display: 'flex', justifyContent: 'center', gap: 26,
      opacity: gir * cik, transform: `translateY(${(1 - gir) * -60}px)`}}>
      {kutu('#e1261c', metinler[0], 0)}
      {kutu('#7b3fe4', metinler[1], 6)}
    </div>
  );
};

// ---------- Ön plan (dikey): alttaki Shorts/Reels arayüz bandını (y > ~1500) boş zemin yerine detaylı ön planla doldurur ----------
// Kullanıcı (Ara 2026): "videoların altında çok boşluk kalıyor". Bu bant platform yazılarının altında kalır, okunacak şey konmaz;
// ama boş da kalmaz: dışarıda çimen/taş/çiçek, içeride ahşap zemin + halı kenarı + eşya kenarları. Kamera hareketinden bağımsız (ekran koordinatı).
export const OnPlan: React.FC<{tur?: 'dis' | 'ic'; frame: number; renk?: string}> = ({tur = 'dis', frame, renk}) => {
  if (!DIKEY) return null;
  const sal = (i: number) => Math.sin(frame * 0.06 + i) * 3;
  if (tur === 'ic') {
    const z = renk ?? '#8a5f3c';
    return (
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, pointerEvents: 'none'}}>
        <defs>
          <linearGradient id="onp-ic" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={z} stopOpacity={0} />
            <stop offset="0.25" stopColor={z} stopOpacity={0.95} />
            <stop offset="1" stopColor="#5e3f27" />
          </linearGradient>
        </defs>
        <rect x={0} y={1560} width={W} height={360} fill="url(#onp-ic)" />
        {Array.from({length: 6}, (_, i) => <path key={i} d={`M0 ${1600 + i * 52} L${W} ${1560 + i * 52}`} stroke="#4a301d" strokeWidth={3} opacity={0.45} />)}
        {Array.from({length: 9}, (_, i) => <path key={`d${i}`} d={`M${(i * 173) % W} ${1600 + (i % 6) * 52} l0 52`} stroke="#4a301d" strokeWidth={3} opacity={0.4} />)}
        <path d={`M-20 1760 Q${W / 2} 1720 ${W + 20} 1760 L${W + 20} 1960 L-20 1960 Z`} fill="#9b3b35" stroke={CIZGI} strokeWidth={5} />
        <path d={`M-20 1784 Q${W / 2} 1744 ${W + 20} 1784`} stroke="#e7c36a" strokeWidth={8} fill="none" strokeDasharray="26 18" />
        <rect x={-40} y={1660} width={230} height={80} rx={10} fill="#6b4a2f" stroke={CIZGI} strokeWidth={5} />
        <rect x={W - 180} y={1670} width={240} height={90} rx={12} fill="#4f6b5a" stroke={CIZGI} strokeWidth={5} />
      </svg>
    );
  }
  const z = renk ?? '#7da35a';
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, pointerEvents: 'none'}}>
      <defs>
        <linearGradient id="onp-dis" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={z} stopOpacity={0} />
          <stop offset="0.3" stopColor={z} stopOpacity={0.9} />
          <stop offset="1" stopColor="#4f7a3a" />
        </linearGradient>
      </defs>
      <rect x={0} y={1560} width={W} height={360} fill="url(#onp-dis)" />
      {/* taşlar */}
      {[[90, 1700, 70], [420, 1760, 46], [760, 1720, 60], [980, 1800, 52], [240, 1860, 58], [620, 1870, 40]].map(([x, y, r], i) => (
        <g key={`t${i}`}>
          <ellipse cx={x} cy={y} rx={r} ry={r * 0.55} fill="#9a9488" stroke={CIZGI} strokeWidth={4} />
          <ellipse cx={x - r * 0.25} cy={y - r * 0.18} rx={r * 0.4} ry={r * 0.16} fill="#fff" opacity={0.25} />
        </g>
      ))}
      {/* çimen öbekleri (hafif sallanır) */}
      {Array.from({length: 16}, (_, i) => {
        const x = (i * 71 + 20) % (W + 40) - 20, y = 1690 + ((i * 97) % 220);
        return (
          <path key={`c${i}`} d={`M${x - 22} ${y} Q${x - 18 + sal(i)} ${y - 40} ${x - 8 + sal(i)} ${y - 58} Q${x - 4} ${y - 24} ${x} ${y} Q${x + 6 + sal(i + 1)} ${y - 50} ${x + 18 + sal(i + 1)} ${y - 62} Q${x + 16} ${y - 26} ${x + 22} ${y} Z`}
            fill={i % 2 ? '#5f8f3e' : '#6fa04a'} stroke={CIZGI} strokeWidth={3} strokeLinejoin="round" />
        );
      })}
      {/* çiçekler */}
      {[[330, 1690, '#f4d03f'], [880, 1710, '#ffffff'], [150, 1820, '#e86f5a'], [700, 1830, '#f4d03f']].map(([x, y, c], i) => (
        <g key={`f${i}`} transform={`translate(${x as number} ${(y as number) + sal(i) * 0.5})`}>
          {[0, 72, 144, 216, 288].map((a) => <ellipse key={a} cx={0} cy={-9} rx={6} ry={9} fill={c as string} stroke={CIZGI} strokeWidth={2} transform={`rotate(${a})`} />)}
          <circle r={5} fill="#e0a020" stroke={CIZGI} strokeWidth={2} />
        </g>
      ))}
    </svg>
  );
};
