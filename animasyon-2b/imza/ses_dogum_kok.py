"""Leo kanalı: ÜCRETSİZ ses (Kokoro) + GERÇEK enstrüman örnekli fon müziği (GeneralUser GS SoundFont, fluidsynth). ElevenLabs YOK.
Kullanım: python3 leo_ses2.py diyalog.json <proje>/video <stil>
Satır alanları: kim, metin, bosluk, sarki (vuruşa otur), mod (satır başında müzik modu), modSon (satır bitince).
Müzik modları: bed (sakin), song (şarkı), dance (dans), stop (sessiz: donma oyunu). Konuşma sırasında müzik otomatik kısılır.
Stiller (her bölüm farklı müzik): STIL sözlüğü.
"""
import json, sys, pathlib, subprocess, math, random
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, resample
import fluidsynth
from kokoro_onnx import Kokoro

SR = 24000
MSR = 44100
SESLER = {
    'L': ('af_heart', 0.82, 1.30), 'A': ('af_heart', 0.92, 1.00),
    'R': ('af_bella', 0.90, 1.26), 'S': ('am_puck', 0.92, 1.22), 'T': ('am_liam', 0.98, 1.30), 'H': ('af_sarah', 0.92, 1.24),
    'D': ('af_sky', 0.95, 1.28), 'M': ('bm_george', 0.85, 1.18),
    'K': ('am_echo', 0.9, 1.0),     # kondüktör (tren istasyonu)
    'O': ('af_nicole', 0.92, 1.0),
    'iN': ('af_kore', 0.88, 0.93), 'tV': ('af_sky', 0.98, 1.20), 'kY': ('bf_lily', 0.9, 1.12), 'dO': ('am_puck', 0.92, 1.06),
    'aT': ('am_michael', 0.9, 0.97), 'kZ': ('af_aoede', 0.9, 1.34), 'Y': ('af_nova', 0.92, 1.24), 'oR': ('af_nova', 0.98, 1.16),
}
KORO = ['L', 'R', 'S', 'T', 'H', 'D', 'M']

# ---- her bölüm farklı müzik ----
STIL = {
    'tren': dict(bpm=112, kok=55, dizi=[0, 5, 7, 0, 9, 5, 7, 0], tur=[0, 0, 0, 0, 1, 0, 0, 0], akor=24, melodi=13, melodi2=105, bas=33, ped=48, tohum=11,
                 ritim='tren'),
    'dogum': dict(bpm=132, kok=60, dizi=[0, 9, 5, 7, 0, 4, 5, 7], tur=[0, 1, 0, 0, 0, 1, 0, 0], akor=0, melodi=11, melodi2=75, bas=33, ped=88, tohum=52,
                 ritim='alkis'),
    'ciftlik': dict(bpm=124, kok=55, dizi=[0, 5, 7, 0, 9, 5, 7, 0], tur=[0, 0, 0, 0, 1, 0, 0, 0], akor=25, melodi=105, melodi2=73, bas=32, ped=21, tohum=37,
                 ritim='alkis'),
    'renk': dict(bpm=100, kok=53, dizi=[0, 9, 5, 7, 0, 4, 5, 7], tur=[0, 1, 0, 0, 0, 1, 0, 0], akor=0, melodi=8, melodi2=12, bas=45, ped=89, tohum=23,
                 ritim='alkis'),
}

D = '/home/claude/tts'
diyalog = json.load(open(sys.argv[1]))
video = pathlib.Path(sys.argv[2])
stil = STIL[sys.argv[3]]
BPM = stil['bpm']; BEAT = 60 / BPM; BAR = 4 * BEAT
k = Kokoro(f'{D}/kokoro-v1.0.onnx', f'{D}/voices-v1.0.bin')


def tek(kim, metin):
    ses, hiz, perde = SESLER[kim]
    a, _ = k.create(metin, voice=ses, speed=hiz, lang='en-gb' if ses.startswith('b') else 'en-us')
    if perde != 1.0:
        a = resample(a, int(len(a) / perde))
    i = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, i[0] - 200): i[-1] + 600]
    return a / max(1e-6, np.abs(a).max())


def koro(metin):
    parcalar = [tek(kk, metin) for kk in KORO]
    n = max(len(p) for p in parcalar)
    out = np.zeros(n + 2000)
    for j, p in enumerate(parcalar):
        o = int(j * 0.012 * SR)
        out[o:o + len(p)] += p
    return out / np.abs(out).max()


# ---- sesleri yerleştir ----
iz = np.zeros(600 * SR)
t = 0.15
kelimeler, satirlar, olaylar = [], [], [(0.0, 'bed')]
sarki0 = None
for si, s in enumerate(diyalog):
    if s.get('dosya'):
        a, r0 = sf.read(str(video / s['dosya']))
        a = a.mean(1) if a.ndim > 1 else a
        a = resample_poly(a, SR, r0); i_ = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, i_[0] - 200): i_[-1] + 800]; a = a / np.abs(a).max() * 0.95
    else:
        a = koro(s.get('soyle', s['metin'])) if s['kim'] == 'C' else tek(s['kim'], s.get('soyle', s['metin']))
    d = len(a) / SR
    if s.get('mod'):
        olaylar.append((t, s['mod']))
        if s['mod'] == 'song':
            sarki0 = t
            t += BAR
    if s.get('sarki') and sarki0 is not None:
        n = math.ceil((t - sarki0) / BAR - 1e-6)
        t = sarki0 + n * BAR + 0.05
    i0 = int(t * SR)
    iz[i0:i0 + len(a)] += a * 0.92
    ws = s['metin'].split()
    top = sum(len(w) + 1 for w in ws)
    x = t
    for w in ws:
        kelimeler.append((w, round(x, 3), si))
        x += d * (len(w) + 1) / top
    satirlar.append({'kim': s['kim'], 'metin': s['metin'], 'bas': round(t, 2), 'son': round(t + d, 2)})
    t += d
    if s.get('modSon'):
        olaylar.append((t + 0.15, s['modSon']))
        if s['modSon'] != 'song':
            sarki0 = None
    t += s.get('bosluk', 0.0 if s.get('sarki') else 0.4)
SURE = t + 1.5
iz = iz[:int(SURE * SR)]

# ---- müzik: GeneralUser GS (gerçek enstrüman kayıtları) ----
SF = '/home/claude/mrbumpy409/generaluser-gs/GeneralUser-GS.sf2'
rnd = random.Random(stil['tohum'])
fs = fluidsynth.Synth(samplerate=float(MSR), gain=0.45)
sid = fs.sfload(SF)
CH_AK, CH_MEL, CH_MEL2, CH_BAS, CH_PED = 0, 1, 2, 3, 4
fs.program_select(CH_AK, sid, 0, stil['akor']); fs.program_select(CH_MEL, sid, 0, stil['melodi'])
fs.program_select(CH_MEL2, sid, 0, stil['melodi2']); fs.program_select(CH_BAS, sid, 0, stil['bas']); fs.program_select(CH_PED, sid, 0, stil['ped'])
fs.program_select(9, sid, 128, 0)
for ch, rv in ((CH_AK, 45), (CH_MEL, 65), (CH_MEL2, 50), (CH_PED, 80)):
    fs.cc(ch, 91, rv)
fs.cc(CH_PED, 7, 70)

kok = stil['kok']
MAJ = [0, 2, 4, 5, 7, 9, 11, 12, 14, 16]


def akor_notalari(der, tur):  # tur 1 = minör
    k0 = kok + der
    return [k0, k0 + (3 if tur else 4), k0 + 7, k0 + 12]


# melodi: her bölüm kendi motifleri (tohuma göre), akor seslerine oturur
def motif(der, tur, uzun):
    ak = akor_notalari(der, tur)
    havuz = [ak[1] + 12, ak[2] + 12, ak[3] + 12, ak[0] + 24]
    ritmler = [[(0, 1), (1, 1), (2, 1.5), (3.5, 0.5)], [(0, 1.5), (1.5, 0.5), (2, 2)], [(0, 0.5), (0.5, 0.5), (1, 1), (2, 1), (3, 1)], [(0, 2), (2, 1), (3, 1)]]
    r = ritmler[uzun % len(ritmler)]
    return [(o, havuz[(i * 2 + uzun) % 4] + (2 if (i == 1 and uzun % 3 == 0) else 0), d) for i, (o, d) in enumerate(r)]


MOTIF = [motif(stil['dizi'][i], stil['tur'][i], rnd.randint(0, 7)) for i in range(8)]
ev = []


def nota(t0, ch, n, v, d):
    ev.append((t0, 1, ch, n, max(1, min(127, v)))); ev.append((t0 + d, 0, ch, n, 0))


olaylar.sort()
for oi, (bas, mod) in enumerate(olaylar):
    son = olaylar[oi + 1][0] if oi + 1 < len(olaylar) else SURE
    if mod == 'stop':
        continue
    b = 0
    while bas + b * BAR < son - 0.05:
        t0 = bas + b * BAR
        sira = b % 8
        der, tur = stil['dizi'][sira], stil['tur'][sira]
        ak = akor_notalari(der, tur)
        kalan = son - t0
        if mod == 'bed':
            for j, n in enumerate(ak):
                nota(t0 + j * 0.03, CH_AK, n, 50 - j * 3, min(kalan, 2 * BEAT))
            if kalan > 2 * BEAT:
                for j, n in enumerate(ak[1:]):
                    nota(t0 + 2 * BEAT + j * 0.03, CH_AK, n, 42, min(kalan - 2 * BEAT, 2 * BEAT))
            nota(t0, CH_BAS, ak[0] - 12, 60, min(kalan, BEAT * 1.8))
            nota(t0, CH_PED, ak[0] + 12, 34, min(kalan, BAR))
            if (b // 2) % 2 == 0:
                for (o, n, d) in MOTIF[sira]:
                    if o * BEAT < kalan:
                        nota(t0 + o * BEAT, CH_MEL, n, 44, d * BEAT * 0.9)
        else:
            yog = 2 if mod == 'dance' else 1
            for q in range(4 * yog):
                tq = t0 + q * BEAT / yog
                if tq >= son - 0.02:
                    break
                for j, n in enumerate(ak[1:] if q % 2 else ak):
                    nota(tq + j * 0.012, CH_AK, n, (62 if q % 2 == 0 else 48) - j * 2, BEAT / yog * 0.85)
            nota(t0, CH_BAS, ak[0] - 12, 82, BEAT * 0.9); nota(t0 + 2 * BEAT, CH_BAS, ak[2] - 12, 74, BEAT * 0.9)
            if mod == 'dance':
                nota(t0 + BEAT, CH_BAS, ak[0] - 12, 70, BEAT * 0.5); nota(t0 + 3 * BEAT, CH_BAS, ak[1] - 12, 70, BEAT * 0.5)
            for (o, n, d) in MOTIF[sira]:
                if o * BEAT < kalan:
                    nota(t0 + o * BEAT, CH_MEL, n, 66, d * BEAT * 0.9)
                    if mod == 'song' and b % 4 >= 2:
                        nota(t0 + o * BEAT, CH_MEL2, n - 12, 48, d * BEAT * 0.8)
            # ritim
            for q in range(8):
                tq = t0 + q * BEAT / 2
                if tq >= son - 0.02:
                    break
                nota(tq, 9, 82 if stil['ritim'] != 'tren' else (70 if q % 2 else 69), 40 + (14 if q % 2 == 0 else 0), 0.1)
            for q in range(4):
                tq = t0 + q * BEAT
                if tq >= son - 0.02:
                    break
                if q % 2 == 0:
                    nota(tq, 9, 36, 70 if mod == 'dance' else 58, 0.1)
                else:
                    nota(tq, 9, 39 if stil['ritim'] == 'alkis' else 38, 60 if mod == 'dance' else 46, 0.1)
        b += 1
ev.sort(key=lambda e: (e[0], e[1]))
n_top = int(SURE * MSR)
parca, cur = [], 0
for (t0, tip, ch, n, v) in ev:
    s0 = int(t0 * MSR)
    if s0 >= n_top:
        break
    if s0 > cur:
        parca.append(np.array(fs.get_samples(s0 - cur))); cur = s0
    if tip:
        fs.noteon(ch, n, v)
    else:
        fs.noteoff(ch, n)
if cur < n_top:
    parca.append(np.array(fs.get_samples(n_top - cur)))
fs.delete()
muz = np.concatenate(parca).astype(np.float32).reshape(-1, 2) / 32768.0
muz = muz[:n_top]
if len(muz) < n_top:
    muz = np.vstack([muz, np.zeros((n_top - len(muz), 2), np.float32)])
# stop aralıklarında kesin sessizlik
for oi, (bas, mod) in enumerate(olaylar):
    if mod == 'stop':
        son = olaylar[oi + 1][0] if oi + 1 < len(olaylar) else SURE
        muz[int(bas * MSR):int(son * MSR)] = 0
# giriş / çıkış
fi = int(1.0 * MSR); muz[:fi] *= np.linspace(0.3, 1, fi)[:, None]
fo = int(2.5 * MSR); muz[-fo:] *= np.linspace(1, 0, fo)[:, None]
muz /= max(1e-6, np.abs(muz).max())

# ---- ses: 24k -> 44.1k, müzik konuşma altında kısılır ----
ses = resample_poly(iz, 147, 80)[:n_top]
if len(ses) < n_top:
    ses = np.concatenate([ses, np.zeros(n_top - len(ses))])
w = int(0.05 * MSR)
env = np.sqrt(np.convolve(ses ** 2, np.ones(w) / w, mode='same'))
konus = (env > 0.02).astype(float)
# yumuşak geçiş: 0.15 sn atak, 0.5 sn bırakma
yum = np.zeros_like(konus); g = 0.0
at, br = 1 / (0.12 * MSR), 1 / (0.5 * MSR)
for i in range(0, len(konus), 64):
    hedef = konus[i]
    g = min(hedef, g + at * 64) if hedef > g else max(hedef, g - br * 64)
    yum[i:i + 64] = g
kazanc = 0.30 - 0.20 * yum          # konuşma yokken 0.30, konuşurken 0.10
mix = ses[:, None] * 0.9 + muz * kazanc[:, None]
mix /= max(1e-6, np.abs(mix).max()) / 0.92

sf.write(str(video / 'karisim.wav'), mix.astype(np.float32), MSR)
json.dump(satirlar, open(video / 'satirlar.json', 'w'), ensure_ascii=False, indent=0)
json.dump([[w, s_, si] for w, s_, si in kelimeler], open(video / 'kelime_ham.json', 'w'))
json.dump(olaylar, open(video / 'olaylar.json', 'w'))
print('Süre', round(SURE, 2))
