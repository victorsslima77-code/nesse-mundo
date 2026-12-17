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
SEC = [(0, 4.34, [vi, VM], 138, 1.15, 'heroi'), (4.34, 9.5, [vi, IV, I, V], 108, 0.9, 'mundo'), (9.5, 13.5, [vi, iv_, VM], 150, 1.2, 'heroi'), (13.5, 20.25, [vi, IV, iv_, V], 100, 0.85, 'mundo'), (20.25, 24.13, [vi, iv_], 92, 0.9, 'mundo'), (24.13, 28.72, [IV, vi, iv_], 72, 0.85, 'calmo'),
       (28.72, 30.6, [vi, iv_], 120, 1.0, 'mundo'), (30.6, 37.05, [vi, IV, iv_, VM], 136, 1.15, 'heroi'), (37.05, 39.02, [iv_, VM], 84, 1.0, 'calmo'), (39.02, 45.7, [vi, IV, iv_, VM], 160, 1.3, 'heroi'), (45.7, 49.25, [IV, V, vi, V], 160, 1.25, 'heroi'), (49.25, 53.0, [iv_, vi, IV, VM], 92, 1.0, 'mundo'),
       (53.0, 55.37, [iv_, VM], 76, 0.95, 'calmo'), (55.37, 59.1, [IV, V, vi, V], 152, 1.25, 'heroi'), (59.1, 61.44, [VM], 60, 0.8, 'revela'), (61.44, 64.3, [I, V, IV, V], 160, 1.35, 'heroi'), (64.3, 67.3, [IV, I, V], 76, 1.0, 'revela'), (67.3, D + 0.4, [I, V], 124, 1.1, 'mundo')]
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
for at in (0.0, 9.5, 11.6, 30.9, 39.4, 41.8, 49.25, 55.37, 59.1, 62.12, 64.3, 67.3): crash(at)
# camada de "ar" (ruído rosa passa-altas ~8 kHz), contínua
w = rng.standard_normal(N); f = np.fft.rfft(w); fr = np.fft.rfftfreq(N, 1 / SR)
f *= np.where(fr > 7500, 1, (fr / 7500) ** 4) / np.sqrt(np.maximum(fr, 20) / 1000); air = np.fft.irfft(f, N); air /= np.abs(air).max()
mus += air * 0.010
# queda na revelação (sem silêncio) e entrada suave
g = np.ones(N); g[(t > 49.0) & (t < 49.5)] = 0.6; g[(t > 59.2) & (t < 61.3)] = 0.75
g[:int(0.05 * SR)] = np.linspace(0.3, 1, int(0.05 * SR)); g[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
mus *= np.convolve(g, np.ones(2400) / 2400, mode='same')
# ducking leve (até 3 dB) durante a fala
v, _ = sf.read('work/voz.wav'); v = np.pad(v, (0, max(0, N - len(v))))[:N]
ve = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, mode='same')); vref = np.percentile(ve, 90)
duck = 1 - 0.29 * np.clip(ve / vref, 0, 1)
mus *= duck
# nível: ~13 dB abaixo da voz (RMS)
vr = np.sqrt(np.mean(v[np.abs(v) > 0.01] ** 2)); mr = np.sqrt(np.mean(mus ** 2))
mus *= vr / mr * 10 ** (-14.6 / 20)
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
    if all(abs(c - x) >= 2.0 for x in chosen) and abs(c - 62.12) > 0.7 and len(chosen) < int(0.25 * trocas): chosen.append(c)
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
vento(0, D, -33)
def bate_asas(a, b, f, db=-15):
    x = a
    while x < b: asa(x, db); x += 1 / f
def grito(a, dur, db=-14, f0=150):            # guincho da gárgula: duas vozes serradas + sopro
    n = int(dur * SR); tt = np.arange(n) / SR; u = tt / dur; y = np.zeros(n)
    for k, am in ((1, 1), (1.52, .6), (4.1, .35)):
        f = f0 * k * (1 + .5 * np.sin(np.pi * u) - .25 * u) * (1 + .05 * np.sin(2 * np.pi * 31 * tt) + .03 * np.sin(2 * np.pi * 9 * tt)); ph = np.cumsum(f / SR); y += am * (2 * (ph % 1) - 1)
    y = np.tanh(2.2 * y) + .5 * rng.standard_normal(n); poe(filtro(y, 140, 3200) * np.minimum(1, tt * 18) * (1 - u) ** .7, a, db)
def congela(at, db=-15):
    for k in range(60):
        n = int(.5 * SR); tt = np.arange(n) / SR; f = rng.uniform(2600, 8200); add(sfx, np.sin(2 * np.pi * f * tt) * np.exp(-tt * 14) * rng.uniform(.2, 1) * vr * 4 * 10 ** ((db - 11) / 20), at + 1.1 * rng.random() ** 1.6)
bate_asas(.2, 4.2, 1.35, -13); grito(.05, 1.0, -18, 120); rumble(0, 1.6, -17); multidao(1.6, 4.2, -27); sobe(2.3, 1.2, 300, 900, -27)
pop(5.75, -24, 300); sininho(7.46, -22, 523); [impact(8.5 + k * .22, -29, 150) for k in range(5)]
impact(9.5, -17, 45); sobe(9.95, .6, 500, 900, -26); sobe(10.6, 1.5, 1400, 240, -18); grito(11.35, .9, -13, 150); fwoosh(12.0, 1.3, -11); impact(12.16, -8, 46); [asa(x, -13) for x in (12.45, 12.95, 13.35)]; sobe(12.3, 1.0, 400, 1200, -25)
multidao(14.2, 16.2, -19); [impact(13.7 + k * .4, -27, 120) for k in range(10)]; metal(15.98, -23, 300)
[chiado(x, .22, -20) for x in (18.72, 18.95, 19.18)]; sininho(18.75, -22, 880); rumble(19.0, 20.2, -24)
impact(21.2, -20, 90); impact(22.22, -18, 70); pop(26.9, -25, 260); [impact(27.9 + k * .36, -23, 95) for k in range(3)]; impact(28.6, -18, 110)
multidao(28.8, 29.45, -25); sirene(29.42, 32.2, -17); multidao(29.6, 32.7, -21); rumble(30.6, 33.4, -15); bate_asas(31.5, 33.2, 1.1, -14); [impact(32.75 + k * .06, -24, 130 + 8 * (k % 4)) for k in range(16)]
[impact(34.0 + k * .16, -26, 170) for k in range(9)]; impact(35.5, -13, 80); chiado(35.52, .4, -22); sobe(36.1, .4, 400, 760, -25)
rumble(37.05, 39.0, -14); sobe(37.5, .5, 200, 1300, -19); sininho(37.8, -18, 659); brilho(37.8, -23, .6, 800); rugido(38.1, .9, -18, 58)
[asa(x, -13) for x in (39.1, 39.4)]; grito(39.5, 1.1, -13, 160); sobe(39.8, 1.9, 1700, 260, -17); vento(39.7, 41.9, -14)
impact(41.5, -13, 90); fwoosh(41.75, 1.6, -9); impact(41.82, -9, 48); bate_asas(42.1, 45.6, 1.5, -13); chiado(42.9, 1.3, -19); metal(42.95, -18, 360); metal(43.5, -22, 420); grito(44.5, 1.0, -15, 135)
[impact(45.75 + k * .17, -25, 120) for k in range(8)]; chiado(47.15, .4, -20); bate_asas(45.8, 49.2, 1.5, -18); metal(48.6, -19, 330)
sobe(49.1, .35, 900, 200, -20); vento(49.25, 55.3, -20); bate_asas(49.6, 52.9, 1.3, -17); [impact(50.35 + k * .17, -23, 120) for k in range(3)]; metal(51.1, -17, 300); sininho(51.2, -21, 784); grito(51.5, .9, -15, 140)
impact(53.3, -10, 70); racha(53.31, -12); vidro(53.32, 1.2, 80, -14); fwoosh(54.0, 1.0, -14); bate_asas(54.05, 55.3, 1.7, -14); impact(54.7, -18, 100)
vento(55.37, 59.1, -15); metal(56.5, -17, 350); brilho(56.5, -23, .9, 700); grito(57.75, .9, -13, 155); bate_asas(56.8, 59.0, 1.5, -15); sininho(58.45, -19, 988)
congela(59.1, -10); impact(59.12, -10, 44); coro(59.2, 62.1, (57, 64, 69, 76), -20); racha(59.5, -20); racha(60.4, -22)
sobe(61.44, .66, 700, 3600, -14); brilho(61.44, -15, .6, 1500); coro(61.4, 62.2, (69, 76, 81), -16)
impact(62.12, -4, 36); fwoosh(62.12, 2.0, -7); rumble(62.1, 64.0, -13); trovao(62.14, -12); grito(62.2, 1.3, -17, 170); sobe(62.4, 1.2, 1400, 300, -22); brilho(63.2, -22, 1.4)
coro(64.3, 67.3, (60, 67, 72, 76), -24); sininho(64.75, -21, 784); sininho(66.45, -19, 1046); brilho(66.5, -25)
multidao(67.3, D, -15); [impact(67.45 + k * .36, -26, 120) for k in range(3)]; sininho(68.2, -18, 1318)
sf.write('work/sfx.wav', sfx.astype(np.float32), SR)
print('ok', round(D, 2))
