"""O seletor travado: trilha procedural + efeitos (48 kHz) a partir da timeline dos planos (work/beats.json) e das palavras."""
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
SEC = [(0, 12.35, [I, V, vi, IV], 112, 0.9, 'mundo'), (12.35, 25.05, [I, IV, vi, V], 116, 0.9, 'mundo'), (25.05, 32.7, [I, V, vi, IV], 124, 1.0, 'mundo'),
       (32.7, 40.4, [IV, I, vi, V], 84, 0.8, 'calmo'), (40.4, 50.35, [vi, IV, I, V], 150, 1.1, 'heroi'), (50.35, 54.9, [vi, IV], 96, 0.8, 'mundo'), (54.9, 58.75, [IV, V, I, vi], 72, 0.75, 'revela'),
       (58.75, 66.8, [vi, IV, iv_, VM], 156, 1.2, 'heroi'), (66.8, 72.4, [vi, iv_], 88, 0.8, 'mundo'), (72.4, 75.68, [iv_, VM], 160, 1.1, 'heroi'), (75.68, 81.3, [I, V, vi, IV], 164, 1.35, 'heroi'), (81.3, D + 0.4, [I, V], 112, 1.0, 'mundo')]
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
for at in (0.0, 25.05, 43.45, 58.75, 75.68, 78.14, 81.3): crash(at)
# camada de "ar" (ruído rosa passa-altas ~8 kHz), contínua
w = rng.standard_normal(N); f = np.fft.rfft(w); fr = np.fft.rfftfreq(N, 1 / SR)
f *= np.where(fr > 7500, 1, (fr / 7500) ** 4) / np.sqrt(np.maximum(fr, 20) / 1000); air = np.fft.irfft(f, N); air /= np.abs(air).max()
mus += air * 0.010
# queda na revelação (sem silêncio) e entrada suave
g = np.ones(N); g[(t > 54.35) & (t < 54.95)] = 0.5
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
    if all(abs(c - x) >= 2.0 for x in chosen) and abs(c - 43.45) > 0.6 and abs(c - 78.14) > 0.8 and len(chosen) < int(0.25 * trocas): chosen.append(c)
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
vento(0, D, -33)
catraca(2.95, 3.6, 9); sobe(3.7, .7, 300, 1400, -24)                                   # gira e dispara
for k in range(14): tique(5.42 + rng.uniform(0, .4), -23, rng.uniform(1500, 2600))
catraca(6.95, 8.4, 10, -22, 900, 900); catraca(12.95, 13.3, 4); catraca(16.0, 16.3, 8, -20); multidao(15.3, 17.6, -23)
catraca(18.9, 20.6, 16, -22, 900, 950); impact(23.95, -18, 120); racha(23.95, -19)
for tp in (27.72, 28.08, 28.28, 28.46, 28.62, 28.8, 29.02): pop(tp, -15, 700 + 60 * (tp - 27) * 4)
vento(29.4, 32.6, -22); multidao(29.3, 31.2, -25)
for k in range(3): sininho(40.95 + k * .35, -15, 880)
catraca(42.4, 42.8, 9); impact(43.46, -11, 55); rumble(43.46, 46.8, -18); multidao(43.5, 46.6, -22)
rangido(46.9, 48.6, -20); sirene(46.95, 50.3, -26); rumble(46.9, 48.6, -20); rumble(48.66, 50.35, -19)
catraca(52.5, 53.1, 8); impact(53.36, -20, 220); tique(53.36, -13, 1800); sobe(53.4, 1.2, 250, 900, -24); brilho(54.95, -24)
catraca(56.95, 57.35, 9, -21, 2600, 1500)
rumble(58.8, 61.9, -20); sirene(58.75, 66.8, -29); chiado(60.5, .4, -20); chiado(62.0, .9, -17); rangido(63.4, 65.0, -24)
sobe(65.15, 1.5, 1300, 380, -23)
catraca(72.48, 73.75, 14, -19, 700, 1300); rangido(72.48, 73.8, -19); racha(73.82, -9); impact(73.83, -11, 90)
for at, f in ((75.68, 70), (76.38, 80), (77.32, 92)): impact(at, -14, f); tique(at, -14, 2400)
sobe(75.7, 2.4, 160, 1500, -20); impact(78.14, -9, 45); whoosh(78.35, 4, -6, -12); chiado(78.14, 1.0, -16); rumble(78.14, 79.3, -15)
splash(79.28, 1.5, -11); chiado(79.6, 1.8, -19); multidao(81.35, 84.1, -21); pop(83.72, -13, 900); brilho(83.75, -22)
sf.write('work/sfx.wav', sfx.astype(np.float32), SR)
print('ok', round(D, 2))
