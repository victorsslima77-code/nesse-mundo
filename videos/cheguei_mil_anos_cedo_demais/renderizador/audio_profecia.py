"""Cheguei mil anos cedo demais: trilha procedural + efeitos (48 kHz) a partir da timeline dos planos (work/beats.json) e das palavras."""
import numpy as np, json, re, soundfile as sf
SR = 48000
D = sf.info('work/voz.wav').duration; N = int(D * SR) + SR // 2
rng = np.random.default_rng(3)
t = np.arange(N) / SR
INFO = json.load(open('work/beats.json')); shots = [(s['t0'], s['t1'], s['set'], s['light']) for s in INFO]
words = json.load(open('work/words.json'))

def env_adsr(n, a=0.01, r=0.3):
    e = np.ones(n); na = min(int(a * SR), n // 3); nr = min(int(r * SR), n // 2)
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.exp(-np.linspace(0, 6, nr)); return e
def note(f, dur, amp, kind='piano'):
    n = int(dur * SR); tt = np.arange(n) / SR
    if kind == 'piano':
        y = sum(np.sin(2 * np.pi * f * k * tt) * (0.6 ** (k - 1)) for k in (1, 2, 3, 4)) * np.exp(-tt * 2.8)
    elif kind == 'pad':
        y = sum(np.sin(2 * np.pi * f * (1 + d) * tt) for d in (-0.004, 0, 0.005)) / 3 * env_adsr(n, 0.35, min(0.9, dur * 0.5))
    elif kind == 'bell':
        y = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt) + 0.3 * np.sin(2 * np.pi * f * 5.4 * tt)) * np.exp(-tt * 3.5)
    elif kind == 'bass':
        y = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2 * tt); y *= env_adsr(n, 0.005, min(0.25, dur * 0.6))
    return y * amp
def add(buf, y, at):
    i = int(at * SR); j = min(len(buf), i + len(y))
    if i < len(buf) and j > i: buf[i:j] += y[:j - i]
def hz(m): return 440 * 2 ** ((m - 69) / 12)

mus = np.zeros(N)
I, V, vi, IV = [60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]
ii, iii = [62, 65, 69], [64, 67, 71]
iv_, VM = [50, 53, 57], [52, 56, 59]          # ré menor e mi maior (dominante de lá menor)
SEC = [(0, 3.72, [vi, IV], 144, 1.15, 'heroi'), (3.72, 16.64, [I, V, vi, IV], 116, 0.9, 'mundo'), (16.64, 23.24, [I, IV, vi, V], 124, 0.95, 'mundo'), (23.24, 28.72, [vi, iv_], 84, 0.8, 'calmo'),
       (28.72, 33.38, [vi, IV, iv_, VM], 144, 1.05, 'heroi'), (33.38, 39.9, [IV, I, vi, V], 84, 0.85, 'calmo'), (39.9, 44.26, [I, V, vi, IV], 136, 1.05, 'heroi'), (44.26, 48.44, [IV, I, vi, V], 72, 0.8, 'revela'),
       (48.44, 52.22, [IV, V], 100, 0.9, 'mundo'), (52.22, 57.2, [vi, IV, iv_, VM], 112, 1.0, 'mundo'), (57.2, 65.14, [vi, IV, iv_, VM], 156, 1.25, 'heroi'), (65.14, 70.58, [vi, iv_], 92, 0.9, 'mundo'),
       (70.58, 76.46, [vi, IV, iv_, VM], 70, 0.8, 'revela'), (76.46, 81.1, [vi, iv_, IV, VM], 92, 0.95, 'calmo'), (81.1, 84.18, [IV, I, V], 76, 0.8, 'revela'), (84.18, 89.16, [IV, V, vi, V], 140, 1.05, 'heroi'),
       (89.16, 93.2, [I, V, vi, IV], 164, 1.35, 'heroi'), (93.2, 97.24, [IV, I, V, I], 76, 0.9, 'revela'), (97.24, D + 0.4, [I, V, vi, IV], 116, 1.05, 'mundo')]
for a, b, chords, bpm, inten, nome in SEC:
    beat = 60 / bpm; bar = beat * 4; k = 0; x = a
    while x < b:
        ch = chords[k % len(chords)]; dur = min(bar, b - x)
        for m in ch: add(mus, note(hz(m), dur + 0.3, 0.05 * inten, 'pad'), x)
        add(mus, note(hz(ch[0] - 12), dur, 0.10 * inten, 'pad'), x)
        if nome != 'revela':
            for s_ in range(8):
                if x + s_ * beat / 2 >= b: break
                m = ch[[0, 1, 2, 1, 0, 2, 1, 2][s_]] + 12 * (s_ % 4 == 3)
                add(mus, note(hz(m), beat * 1.2, 0.07 * inten, 'piano'), x + s_ * beat / 2)
            if nome != 'calmo':
                for s_ in range(4): add(mus, note(hz(ch[0] - 24), beat * 0.9, 0.16 * inten, 'bass'), x + s_ * beat)
            if nome in ('mundo', 'heroi'):
                for s_ in range(8):
                    tt = x + s_ * beat / 2
                    if s_ % 2 == 0 and nome == 'heroi':
                        n = int(0.25 * SR); kk = np.arange(n) / SR; add(mus, np.sin(2 * np.pi * (50 + 80 * np.exp(-kk * 30)) * kk) * np.exp(-kk * 12) * 0.3 * inten, tt)
                    hh = rng.standard_normal(int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR * 70) * 0.04 * inten
                    add(mus, np.diff(hh, prepend=0), tt + (beat / 4 if nome == 'mundo' else 0))
        else:
            for s_ in range(2): add(mus, note(hz(ch[2] + 12), beat * 2, 0.06, 'bell'), x + s_ * beat * 2)
        if k % 2 == 0: add(mus, note(hz(ch[2] + 24), 2.0, 0.035 * inten, 'bell'), x)
        x += bar; k += 1
def crash(at, amp=0.12):
    n = int(2.2 * SR); y = rng.standard_normal(n); y = np.diff(np.diff(y, prepend=0), prepend=0) * np.exp(-np.arange(n) / SR * 2.2) * amp; add(mus, y, at)
for at in (0.0, 3.72, 28.72, 39.9, 57.45, 61.9, 84.18, 89.16, 93.2, 97.24): crash(at)
# camada de "ar" (ruído rosa passa-altas ~8 kHz), contínua
w = rng.standard_normal(N); f = np.fft.rfft(w); fr = np.fft.rfftfreq(N, 1 / SR)
f *= np.where(fr > 7500, 1, (fr / 7500) ** 4) / np.sqrt(np.maximum(fr, 20) / 1000); air = np.fft.irfft(f, N); air /= np.abs(air).max()
mus += air * 0.010
# queda na revelação (sem silêncio) e entrada suave
g = np.ones(N); g[(t > 70.3) & (t < 70.9)] = 0.6; g[(t > 94.4) & (t < 95.2)] = 0.7
g[:int(0.05 * SR)] = np.linspace(0.3, 1, int(0.05 * SR)); g[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
mus *= np.convolve(g, np.ones(2400) / 2400, mode='same')
# ducking leve (até 3 dB) durante a fala
v, _ = sf.read('work/voz.wav'); v = np.pad(v, (0, max(0, N - len(v))))[:N]
ve = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, mode='same')); vref = np.percentile(ve, 90)
duck = 1 - 0.29 * np.clip(ve / vref, 0, 1)
mus *= duck
# nível: ~13 dB abaixo da voz (RMS)
vr = np.sqrt(np.mean(v[np.abs(v) > 0.01] ** 2)); mr = np.sqrt(np.mean(mus ** 2))
mus *= vr / mr * 10 ** (-13.2 / 20)
sf.write('work/music.wav', mus.astype(np.float32), SR)

# ---------------- efeitos ----------------
sfx = np.zeros(N)
def whoosh(at, var, semi=0, db=-24):
    dur = [0.32, 0.45, 0.55, 0.38, 0.6][var]; n = int(dur * SR); x = rng.standard_normal(n)
    if var in (1, 3): x = np.cumsum(x); x -= np.convolve(x, np.ones(200) / 200, 'same')   # mais grave
    tt = np.linspace(0, 1, n); fc = (400 + 3000 * np.sin(np.pi * tt) ** (1 + var * 0.3)) * 2 ** (semi / 12)
    y = np.zeros(n); lp = 0
    for i in range(n): a = min(1, 2 * np.pi * fc[i] / SR); lp += a * (x[i] - lp); y[i] = lp
    y *= np.sin(np.pi * tt) ** 1.5
    if var == 4: y = np.concatenate([y, y[-int(0.2 * SR):][::-1] * np.linspace(0.4, 0, int(0.2 * SR))])
    y /= np.abs(y).max() + 1e-9; add(sfx, y * vr * 4 * 10 ** (db / 20), at - dur * 0.5)
def impact(at, db=-12, f0=55):
    n = int(0.8 * SR); tt = np.arange(n) / SR
    y = np.sin(2 * np.pi * (f0 + 90 * np.exp(-tt * 18)) * tt) * np.exp(-tt * 5) + rng.standard_normal(n) * np.exp(-tt * 25) * 0.4
    add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def splash(at, dur=1.2, db=-14):
    n = int(dur * SR); y = rng.standard_normal(n); y = np.diff(y, prepend=0) * (np.exp(-np.arange(n) / SR * 3) * (1 - np.exp(-np.arange(n) / SR * 60)))
    add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def pop(at, db=-18, f=900):
    n = int(0.12 * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * (1 + 2 * np.exp(-tt * 40)) * tt) * np.exp(-tt * 35)
    add(sfx, y * vr * 4 * 10 ** (db / 20), at)
# whooshes: cortes + viagens fortes da câmera; no máximo 25% das trocas e >= 2 s entre eles
import numpy.linalg as LA
C = np.array(json.load(open('cam.json')), float); tc = C[:, 0]; dirs = C[:, 4:7]; ang = np.degrees(np.arccos(np.clip((dirs[1:] * dirs[:-1]).sum(1), -1, 1))) / np.diff(tc)
cuts = [s['t0'] for s in INFO[1:]]; viag = []
for s in INFO:
    for a in s['alvos'][1:]:
        v = a['viagem']; m = (tc[1:] > a['t'] - v) & (tc[1:] < a['t'] - 0.02)
        if m.any() and ang[m].max() * 1.8 > 150: viag.append((tc[1:][m][np.argmax(ang[m])], ang[m].max()))
tag = {s['t0']: s['sfx'] for s in INFO}; trocas = len(cuts) + len(viag)
cand = sorted([(3000 if tag[c] == 'whoosh' else 0, c) for c in cuts if tag[c] == 'whoosh'] + [(v, x) for x, v in viag], reverse=True)
chosen = []
for p, c in cand:
    if all(abs(c - x) >= 2.0 for x in chosen) and abs(c - 5.5) > 0.5 and abs(c - 89.16) > 0.7 and abs(c - 93.2) > 0.7 and len(chosen) < int(0.25 * trocas): chosen.append(c)
chosen.sort()
for i, c in enumerate(chosen): whoosh(c, (i * 3 + 1) % 5, semi=rng.uniform(-2, 2), db=-24 + rng.uniform(-3, 3))
gaps = np.diff(chosen)
print(f'whoosh: {len(chosen)} de {trocas} trocas ({len(chosen)/trocas*100:.0f}%), menor intervalo {min(gaps):.2f} s, variações usadas {len(set((i*3+1)%5 for i in range(len(chosen))))}')
def rumble(a, b, db=-22):
    n = int((b - a) * SR); y = np.cumsum(rng.standard_normal(n)); y -= np.convolve(y, np.ones(2000) / 2000, 'same'); tt = np.linspace(0, 1, n)
    y *= np.sin(np.pi * tt) ** 0.7; add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def brilho(at, db=-20, dur=0.9, f0=1200):      # cintilar mágico (sininhos subindo)
    for k in range(9):
        f = f0 * 2 ** (k / 5); n = int(0.5 * SR); tt = np.arange(n) / SR
        add(sfx, np.sin(2 * np.pi * f * tt) * np.exp(-tt * 7) * vr * 4 * 10 ** ((db - 3) / 20), at + k * dur / 12)
def trovao(at, db=-14):
    n = int(1.6 * SR); y = rng.standard_normal(n); tt = np.arange(n) / SR; y = np.cumsum(y); y -= np.convolve(y, np.ones(300) / 300, 'same')
    y *= np.exp(-tt * 2.5) * (1 + 2 * np.exp(-tt * 30)); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def racha(at, db=-15):
    for k in range(5): n = int(0.08 * SR); tt = np.arange(n) / SR; add(sfx, rng.standard_normal(n) * np.exp(-tt * 60) * vr * 4 * 10 ** (db / 20), at + k * 0.045 + rng.uniform(0, 0.02))
def rangido(a, b, db=-15):           # madeira rangendo
    n = int((b - a) * SR); tt = np.arange(n) / SR; f = 180 + 140 * np.sin(2 * np.pi * 1.3 * tt); ph = np.cumsum(2 * np.pi * f / SR)
    y = np.sign(np.sin(ph)) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 23 * tt))) + rng.standard_normal(n) * 0.2; y = np.convolve(y, np.ones(8) / 8, 'same')
    y *= np.sin(np.pi * tt / (b - a)); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)

def multidao(a, b, db=-20, kind='torce'):     # plateia: ruído em banda de voz com modulação
    n = int((b - a) * SR); x = rng.standard_normal(n); F = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR)
    lo, hi = (250, 2600) if kind != 'vaia' else (120, 900)
    F *= np.exp(-((np.log(np.maximum(fr, 1)) - np.log(np.sqrt(lo * hi))) ** 2) / 0.9); y = np.fft.irfft(F, n); tt = np.arange(n) / SR
    m = 1 + 0.35 * np.sin(2 * np.pi * (2.3 if kind == 'torce' else 0.9) * tt) + 0.2 * np.sin(2 * np.pi * 5.1 * tt)
    if kind == 'vaia': y = y * 0.6 + np.sin(np.cumsum(2 * np.pi * (140 + 15 * np.sin(2 * np.pi * 0.7 * tt)) / SR)) * np.abs(y).mean() * 3
    y *= m * np.minimum(1, tt * 3) * np.minimum(1, (b - a - tt) * 2); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def corneta(at, db=-14, f=233):              # corneta de largada (metal sintético)
    n = int(1.1 * SR); tt = np.arange(n) / SR; ph = 2 * np.pi * f * tt; y = sum(np.sin(k * ph) / k * (0.9 ** k) for k in range(1, 12))
    y += 0.6 * sum(np.sin(k * ph * 1.5) / k for k in range(1, 8)); y *= np.minimum(1, tt * 12) * np.minimum(1, (1.1 - tt) * 5); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def vento(a, b, db=-30):
    n = int((b - a) * SR); y = np.cumsum(rng.standard_normal(n)); y -= np.convolve(y, np.ones(1500) / 1500, 'same'); tt = np.arange(n) / SR
    y *= (0.7 + 0.3 * np.sin(2 * np.pi * 0.23 * tt)); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def sirene(a, b, db=-21):                   # sirene de alarme (sobe e desce)
    n = int((b - a) * SR); tt = np.arange(n) / SR; f = 620 + 260 * np.sin(2 * np.pi * 0.9 * tt); ph = np.cumsum(2 * np.pi * f / SR)
    y = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.2 * np.sign(np.sin(ph)); y *= np.minimum(1, tt * 6) * np.minimum(1, (b - a - tt) * 3); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def chiado(a, dur, db=-16):
    n = int(dur * SR); y = rng.standard_normal(n); y = np.diff(y, prepend=0); tt = np.arange(n) / SR; y *= np.minimum(1, tt * 20) * np.exp(-tt * 1.2); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def bolhas(a, b, db=-26, n0=40):
    for k in range(n0):
        at = a + rng.uniform(0, b - a); n = int(0.06 * SR); tt = np.arange(n) / SR; f = rng.uniform(500, 1400)
        add(sfx, np.sin(2 * np.pi * f * (1 + 3 * tt) * tt) * np.exp(-tt * 60) * vr * 4 * 10 ** (db / 20), at)
def tique(at, db=-20, f=2100):
    n = int(0.035 * SR); tt = np.arange(n) / SR; add(sfx, (np.sin(2 * np.pi * f * tt) + 0.6 * rng.standard_normal(n)) * np.exp(-tt * 160) * vr * 4 * 10 ** (db / 20), at)
def catraca(a, b, n, db=-20, f0=1500, f1=2600):
    for k in range(n): tique(a + (b - a) * k / max(1, n - 1), db + rng.uniform(-1.5, 1.5), f0 + (f1 - f0) * k / n)
def sininho(at, db=-18, f=1320):
    for m in (1, 2.76, 5.4): n = int(1.2 * SR); tt = np.arange(n) / SR; add(sfx, np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * 4 * m ** .5) / m * vr * 4 * 10 ** (db / 20), at)
def sobe(a, dur, f0, f1, db=-20):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f0 * (f1 / f0) ** (tt / dur); ph = np.cumsum(2 * np.pi * f / SR); y = (np.sin(ph) + 0.4 * np.sin(2 * ph)) * np.sin(np.pi * np.minimum(tt / dur, 1)) ** .6; add(sfx, y * vr * 4 * 10 ** (db / 20), a)
def filtro(x, lo, hi):
    F = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); F *= 1 / (1 + (lo / np.maximum(fr, 1)) ** 4) / (1 + (fr / hi) ** 4); return np.fft.irfft(F, len(x))
def poe(y, at, db): add(sfx, y / (np.abs(y).max() + 1e-9) * vr * 4 * 10 ** (db / 20), at)
def fogo(a, b, db=-22, est=14):               # rugido grave + estalos
    n = int((b - a) * SR); tt = np.arange(n) / SR; lf = np.interp(tt, np.arange(0, b - a + .2, .12), rng.uniform(.5, 1, len(np.arange(0, b - a + .2, .12))))
    y = filtro(rng.standard_normal(n), 70, 520) * lf; y /= np.abs(y).max()
    for k in range(int((b - a) * est)):
        i = int(rng.uniform(0, max(1, n - 900))); m = 800; y[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / 90) * rng.uniform(.15, .6)
    y *= np.minimum(1, tt * 6) * np.minimum(1, (b - a - tt) * 5); poe(y, a, db)
def fwoosh(at, dur=1.2, db=-12):
    n = int(dur * SR); tt = np.arange(n) / SR; y = filtro(rng.standard_normal(n), 90, 1800) * np.minimum(1, tt * 14) * np.exp(-tt * 3.2 / dur); poe(y, at, db)
def coro(a, b, notas, db=-20):                # luz do céu
    n = int((b - a) * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for m in notas:
        for d in (-.006, 0, .005): y += sum(np.sin(2 * np.pi * hz(m) * (1 + d) * h * tt + 3 * np.sin(2 * np.pi * (4.6 + d * 30) * tt) * .05) / h ** 1.4 for h in (1, 2, 3))
    y *= np.minimum(1, tt * 2) * np.minimum(1, (b - a - tt) * 2); poe(y, a, db)
def sinao(at, db=-15, f=196):
    n = int(2.6 * SR); tt = np.arange(n) / SR; y = sum(am * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * (1.1 + m * .5)) for m, am in ((.5, .5), (1, 1), (1.19, .6), (1.5, .4), (2, .6), (2.74, .35), (4.1, .2))); poe(y, at, db)
def asa(at, db=-19):
    n = int(.28 * SR); tt = np.arange(n) / SR; poe(filtro(rng.standard_normal(n), 120, 1100) * np.sin(np.pi * tt / .28) ** 2, at - .14, db)
def metal(at, db=-18, f=420):
    n = int(.5 * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * (9 + 3 * m)) for m in (1, 1.63, 2.41, 3.2, 4.7)) + .5 * rng.standard_normal(n) * np.exp(-tt * 70); poe(y, at, db)
def vidro(at, dur=1.5, k=70, db=-17):
    for _ in range(k):
        n = int(.22 * SR); tt = np.arange(n) / SR; f = rng.uniform(2200, 7200); add(sfx, np.sin(2 * np.pi * f * tt) * np.exp(-tt * 26) * rng.uniform(.2, 1) * vr * 4 * 10 ** ((db - 9) / 20), at + dur * rng.random() ** 2)
def rugido(a, dur, db=-15, f0=70):            # grito grave do demônio (sintético)
    n = int(dur * SR); tt = np.arange(n) / SR; f = f0 * (1 + .25 * np.sin(np.pi * tt / dur)) * (1 + .04 * np.sin(2 * np.pi * 27 * tt)); ph = np.cumsum(2 * np.pi * f / SR); y = np.tanh(3 * (2 * ((ph / 6.283) % 1) - 1) + .8 * rng.standard_normal(n)); poe(filtro(y, 60, 900) * np.sin(np.pi * np.minimum(tt / dur, 1)) ** .6, a, db)
vento(0, D, -35)
fogo(0, 3.7, -17); impact(1.10, -11, 48); rugido(.15, 1.1, -19); fwoosh(1.12, 1.3, -14); coro(2.1, 3.7, (69, 76), -26); sobe(2.2, 1.4, 900, 300, -27)
vento(3.72, 5.5, -19); asa(3.95); asa(4.25); sobe(4.86, .62, 1500, 260, -19); impact(5.5, -8, 46); racha(5.52, -13); chiado(5.55, .9, -21); brilho(6.3, -27); pop(6.5, -19, 500)
tique(7.5, -24); chiado(10.1, .3, -30); pop(10.72, -15, 620); pop(12.55, -16, 420)
for k in range(8): chiado(14.7 + k * .24, .12, -24)
multidao(16.7, 18.0, -22); sininho(17.6, -19, 1046); pop(18.95, -17, 760)
for k in range(5): chiado(19.36 + k * .09, .08, -19)
pop(20.0, -17, 380)
for k in range(5): impact(20.6 + k * .18, -27, 130)
impact(21.46, -12, 110); chiado(21.46, .3, -22); rangido(21.6, 21.98, -22); sobe(21.7, .25, 300, 700, -24); impact(21.98, -10, 80); sobe(22.0, .34, 900, 250, -20); impact(22.34, -12, 60); brilho(22.5, -25, 1.2, 900)
for k in range(8): at = 23.5 + k * .36; whoosh(at, 0, 4, -27); impact(at + .16, -21, 190)
sobe(27.5, .5, 200, 420, -26); fogo(29.4, 33.4, -18); fwoosh(29.5, 1.0, -13); impact(29.5, -15, 60); multidao(30.5, 32.8, -23)
for k in range(12): impact(30.7 + k * .18, -26, 140)
fogo(33.4, 38.6, -25, 9); chiado(38.5, .8, -19); pop(39.2, -17, 900); brilho(39.3, -23)
vento(39.9, 41.36, -18); [asa(x, -17) for x in (40.0, 40.4, 40.8, 41.2)]; fogo(41.36, 42.6, -23, 18); sininho(42.05, -18, 1174)
asa(42.75, -12); asa(43.05, -15); multidao(42.95, 44.1, -21); impact(42.75, -16, 70)
for k in range(9):                                                                         # grilos
    for j in range(3): tique(44.5 + k * .44 + j * .05, -32, 4300)
sininho(47.6, -20, 784); brilho(47.62, -27)
coro(49.3, 57.1, (60, 67, 72, 76), -19); brilho(49.5, -21); impact(50.3, -13, 50); sobe(50.9, .9, 300, 1100, -22); [asa(x, -20) for x in (51.2, 51.55, 51.9)]
for k in range(5): impact(54.58 + k * .13, -23, 130)
impact(55.3, -18, 160); sobe(56.6, .55, 500, 1900, -19); fwoosh(56.98, .5, -17)
rugido(57.45, 1.3, -17, 150); impact(57.48, -10, 42); fogo(57.5, 65.1, -16); rumble(57.6, 60.2, -14); multidao(58.1, 59.3, -22); fwoosh(58.95, 1.8, -11)
for k in range(13): metal(61.18 + k * .052, -19 + rng.uniform(-3, 1), rng.uniform(260, 620))
impact(61.92, -8, 40); rugido(61.95, 1.5, -12, 62); multidao(62.4, 65.0, -18); impact(63.1, -16, 45)
for k in range(14): impact(62.6 + k * .17, -26, 140)
vento(65.14, 66.7, -18); fogo(65.14, 70.5, -19); fwoosh(67.2, 1.4, -16); chiado(67.6, 1.0, -21); coro(68.6, 72.2, (57, 64, 69), -22); brilho(68.75, -19, 1.4, 800)
fogo(70.6, 73.7, -27, 8); sininho(71.5, -19, 880); impact(72.6, -15, 45); impact(73.0, -17, 45)
vento(73.74, 76.46, -17); sinao(74.2, -21, 146); impact(75.3, -22, 50)
fogo(76.46, 81.1, -19); rugido(79.4, 1.5, -18, 92); rumble(76.5, 78.0, -22); [chiado(x, .25, -27) for x in (78.5, 79.0, 79.5)]
sininho(81.2, -21, 1174); coro(82.4, 84.1, (60, 67, 72), -23); sobe(82.95, .9, 900, 350, -25)
vento(84.18, 89.1, -21); coro(84.2, 89.1, (60, 67, 72), -25); asa(85.75, -11); impact(85.75, -17, 60); [asa(x, -20) for x in (86.2, 86.6)]; pop(87.2, -20, 260)
for x in (87.86, 88.34, 88.80): impact(x, -10, 70); racha(x + .02, -14); vidro(x, .4, 12, -18)
impact(89.18, -6, 42); racha(89.2, -8); racha(89.35, -11); vidro(89.18, 1.8, 120, -13); rumble(89.2, 90.8, -15)
vento(90.6, 92.48, -13); sobe(90.92, 1.5, 1600, 220, -20); fogo(91.2, 93.5, -15); impact(92.48, -10, 60); metal(92.5, -15, 240); asa(92.65, -15)
sobe(92.7, .5, 120, 700, -20); impact(93.2, -5, 38); fwoosh(93.2, 1.9, -7); [metal(93.25 + k * .07, -18 + rng.uniform(-3, 0), rng.uniform(240, 700)) for k in range(14)]; rumble(93.2, 94.6, -14); impact(93.95, -18, 70)
brilho(94.5, -26, 1.4); sininho(96.05, -20, 784); multidao(97.4, 100.66, -23); [sinao(x, -15) for x in (98.95, 99.7, 100.45)]; multidao(99.0, 100.7, -18)
fogo(100.7, D, -28, 9); [impact(100.75 + k * .14, -25, 150) for k in range(4)]; sobe(101.35, .6, 400, 900, -23); [(impact(x, -17, 95), rangido(x, x + .15, -24)) for x in (102.15, 102.57)]; sininho(102.35, -17, 1046); brilho(102.4, -22)
sf.write('work/sfx.wav', sfx.astype(np.float32), SR)
print('ok', round(D, 2))
