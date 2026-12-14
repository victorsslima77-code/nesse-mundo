"""A ração do submarino: trilha procedural + efeitos (48 kHz) a partir da timeline dos planos (kf/info.json) e das palavras."""
import numpy as np, json, re, soundfile as sf
SR = 48000
D = sf.info('voz.wav').duration; N = int(D * SR) + SR // 2
rng = np.random.default_rng(3)
t = np.arange(N) / SR
INFO = json.load(open('kf/info.json')); shots = [(s['t0'], s['t1'], s['set'], s['light']) for s in INFO]
words = json.load(open('words.json'))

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
SEC = [(0, 14.38, [vi, IV, iv_, VM], 96, 0.8, 'mundo'), (14.38, 30.1, [I, V, vi, IV], 100, 0.7, 'mundo'),
       (30.1, 52.4, [vi, IV, iv_, VM], 146, 1.1, 'heroi'), (52.4, 53.3, [vi, IV], 70, 0.6, 'revela'), (53.3, 63.0, [vi, IV, I, V], 150, 1.15, 'heroi'),
       (63.0, 68.45, [I, V], 156, 1.3, 'heroi'), (68.45, D + 0.4, [I, V, vi, IV], 90, 0.85, 'calmo')]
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
for at in (0.0, 30.1, 38.3, 53.3, 67.3): crash(at)
# camada de "ar" (ruído rosa passa-altas ~8 kHz), contínua
w = rng.standard_normal(N); f = np.fft.rfft(w); fr = np.fft.rfftfreq(N, 1 / SR)
f *= np.where(fr > 7500, 1, (fr / 7500) ** 4) / np.sqrt(np.maximum(fr, 20) / 1000); air = np.fft.irfft(f, N); air /= np.abs(air).max()
mus += air * 0.010
# queda na revelação (sem silêncio) e entrada suave
g = np.ones(N); g[(t > 52.5) & (t < 53.3)] = 0.5
g[:int(0.05 * SR)] = np.linspace(0.3, 1, int(0.05 * SR)); g[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
mus *= np.convolve(g, np.ones(2400) / 2400, mode='same')
# ducking leve (até 3 dB) durante a fala
v, _ = sf.read('voz.wav'); v = np.pad(v, (0, max(0, N - len(v))))[:N]
ve = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, mode='same')); vref = np.percentile(ve, 90)
duck = 1 - 0.29 * np.clip(ve / vref, 0, 1)
mus *= duck
# nível: ~13 dB abaixo da voz (RMS)
vr = np.sqrt(np.mean(v[np.abs(v) > 0.01] ** 2)); mr = np.sqrt(np.mean(mus ** 2))
mus *= vr / mr * 10 ** (-13.2 / 20)
sf.write('music.wav', mus.astype(np.float32), SR)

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
cuts = [s[0] for s in shots[1:]]
sets = {s[0]: s[2] for s in shots}; prev = {shots[i + 1][0]: shots[i][2] for i in range(len(shots) - 1)}
tag = {s['t0']: s['sfx'] for s in INFO}
prio = {c: (3 if tag.get(c) == 'whoosh' else 1) for c in cuts}
cand = sorted([c for c in cuts if (sets[c] != prev[c]) or tag.get(c) == 'whoosh'], key=lambda c: -prio.get(c, 1))
chosen = []
for c in cand:
    if all(abs(c - x) >= 2.0 for x in chosen) and abs(c - 67.3) > 0.5 and len(chosen) < int(0.25 * len(cuts)): chosen.append(c)
chosen.sort(); last = -1
for i, c in enumerate(chosen):
    var = (i * 3 + 1) % 5
    if var == last: var = (var + 1) % 5
    last = var; whoosh(c, var, semi=rng.uniform(-2, 2), db=-24 + rng.uniform(-3, 3))
gaps = [b - a for a, b in zip(chosen, chosen[1:])]
print(f'whoosh: {len(chosen)} de {len(cuts)} cortes ({len(chosen)/len(cuts)*100:.0f}%), menor intervalo {min(gaps):.2f} s, variações usadas {len(set((i*3+1)%5 for i in range(len(chosen))))}')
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
vento(0, D, -33)
rumble(0, 2.84, -22); bolhas(0, 2.84, -27); rumble(7.7, 10.5, -24); bolhas(7.7, 10.5, -26, 30)            # fundo do mar
impact(29.78, -15, 50)                                                                    # a eclusa fecha
racha(32.85, -14); impact(33.55, -11, 60); racha(33.56, -15)                              # a grade cede e o Léo cai (PÁ!)
rangido(34.6, 37.4, -24)                                                                  # esteira
sirene(38.3, 52.4, -22); sirene(53.3, 63.0, -26)
chiado(39.65, 1.3, -15)                                                                   # filtro estoura
impact(41.05, -12, 120); racha(41.06, -13)                                                # CLANG do portão
for k in range(6): pop(50.35 + k * 0.15, -23, 1800)                                       # luz verde bip
impact(63.62, -13, 80); racha(63.62, -16)                                                 # alavanca
rumble(64.0, 66.2, -15); bolhas(65.0, 66.2, -22, 60)
splash(66.15, 1.6, -11); impact(66.15, -12, 45)                                           # rompe a superfície
whoosh(67.35, 4, -6, -12); chiado(67.3, 1.4, -14)                                         # FWOOSH
multidao(68.5, 71.2, -22); splash(75.0, 0.8, -18)
sf.write('sfx.wav', sfx.astype(np.float32), SR)
print('ok', round(D, 2))
