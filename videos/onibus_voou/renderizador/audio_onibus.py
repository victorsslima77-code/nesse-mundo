"""Trilha procedural + efeitos (48 kHz) a partir da timeline dos planos e das palavras."""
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
SEC = [(0, 9.6, [vi, IV, I, V], 120, 0.95, 'heroi'), (9.6, 20.5, [vi, IV, iv_, VM], 112, 0.8, 'mundo'),
       (20.5, 39.1, [I, V, vi, IV], 104, 0.7, 'mundo'), (39.1, 44.25, [vi, IV, I, V], 76, 0.55, 'calmo'),
       (44.25, 55.4, [vi, IV, iv_, VM], 140, 1.05, 'heroi'), (55.4, 67.8, [vi, IV, iv_, VM], 146, 1.15, 'heroi'),
       (67.8, 74.05, [vi, IV], 70, 0.6, 'revela'), (74.05, 82.45, [I, iii, IV, V], 84, 0.6, 'calmo'),
       (82.45, 90.25, [vi, IV, I, V], 152, 1.25, 'heroi'), (90.25, D + 0.4, [I, V, vi, IV], 94, 0.8, 'calmo')]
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
for at in (0.0, 44.3, 55.6, 82.45, 90.25): crash(at)
# camada de "ar" (ruído rosa passa-altas ~8 kHz), contínua
w = rng.standard_normal(N); f = np.fft.rfft(w); fr = np.fft.rfftfreq(N, 1 / SR)
f *= np.where(fr > 7500, 1, (fr / 7500) ** 4) / np.sqrt(np.maximum(fr, 20) / 1000); air = np.fft.irfft(f, N); air /= np.abs(air).max()
mus += air * 0.010
# queda na revelação (sem silêncio) e entrada suave
g = np.ones(N); g[(t > 73.55) & (t < 74.2)] = 0.5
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
    if all(abs(c - x) >= 2.0 for x in chosen) and abs(c - 70.2) > 0.5 and len(chosen) < int(0.25 * len(cuts)): chosen.append(c)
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
def fogo(a, b, db=-22):
    n = int((b - a) * SR); y = rng.standard_normal(n); y = np.convolve(y, np.ones(12) / 12, 'same'); tt = np.linspace(0, 1, n); y *= np.sin(np.pi * tt) ** 0.5 * (1 + 0.3 * np.sin(2 * np.pi * 9 * tt * (b - a)))
    add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def sirene(a, b, db=-21):      # alarme de carro (dois tons alternando)
    n = int((b - a) * SR); tt = np.arange(n) / SR; f = np.where((tt * 2.2) % 1 < 0.5, 950, 700); ph = np.cumsum(2 * np.pi * f / SR)
    y = np.sign(np.sin(ph)) * 0.5 + np.sin(ph) * 0.5; y *= np.minimum(1, tt * 20) * np.minimum(1, (b - a - tt) * 4); add(sfx, y * vr * 4 * 10 ** (db / 20), a)
def motor(a, b, db=-24, f0=38):       # ronco do motor
    n = int((b - a) * SR); tt = np.arange(n) / SR; f = f0 * (1 + 0.15 * np.sin(2 * np.pi * 0.7 * tt)); ph = np.cumsum(2 * np.pi * f / SR)
    y = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sign(np.sin(3 * ph)) * 0.4 + rng.standard_normal(n) * 0.15; y = np.convolve(y, np.ones(30) / 30, 'same')
    y *= np.minimum(1, tt * 3) * np.minimum(1, (b - a - tt) * 3); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def chiado(a, b, db=-22):            # rádio chiando
    n = int((b - a) * SR); y = rng.standard_normal(n); y = np.diff(y, prepend=0); tt = np.arange(n) / SR
    y *= (0.6 + 0.4 * np.sin(2 * np.pi * 7 * tt) ** 2) * np.minimum(1, tt * 15) * np.minimum(1, (b - a - tt) * 8); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def clang(at, db=-13):
    n = int(1.2 * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in ((830, 5), (1270, 7), (2210, 9), (3150, 12)))
    add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def rangido(a, b, db=-15):           # madeira rangendo
    n = int((b - a) * SR); tt = np.arange(n) / SR; f = 180 + 140 * np.sin(2 * np.pi * 1.3 * tt); ph = np.cumsum(2 * np.pi * f / SR)
    y = np.sign(np.sin(ph)) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 23 * tt))) + rng.standard_normal(n) * 0.2; y = np.convolve(y, np.ones(8) / 8, 'same')
    y *= np.sin(np.pi * tt / (b - a)); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def solda(a, b, db=-23):
    n = int((b - a) * SR); y = rng.standard_normal(n) * (rng.random(n) < 0.08); y = np.diff(y, prepend=0); tt = np.arange(n) / SR
    y += rng.standard_normal(n) * 0.15; y *= np.minimum(1, tt * 10) * np.minimum(1, (b - a - tt) * 10); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def rodinhas(a, b, db=-25):          # rodas do skate
    n = int((b - a) * SR); y = np.cumsum(rng.standard_normal(n)); y -= np.convolve(y, np.ones(400) / 400, 'same'); tt = np.arange(n) / SR
    y *= (1 + 0.3 * np.sin(2 * np.pi * 14 * tt)) * np.minimum(1, tt * 8) * np.minimum(1, (b - a - tt) * 8); add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), a)
def gemido(at, dur=1.4, db=-24, f0=95):   # zumbi gemendo (vogal grave)
    n = int(dur * SR); tt = np.arange(n) / SR; f = f0 * (1 - 0.2 * tt / dur) * (1 + 0.03 * np.sin(2 * np.pi * 5 * tt)); ph = np.cumsum(2 * np.pi * f / SR)
    y = sum(np.sin(k * ph) / k for k in range(1, 9)); y = np.convolve(y, np.ones(18) / 18, 'same'); y *= np.sin(np.pi * tt / dur) ** 1.2; add(sfx, y / np.abs(y).max() * vr * 4 * 10 ** (db / 20), at)
def batida(a, b, db=-17, bpm=128):    # caixinha de som tocando
    beat = 60 / bpm; x = a
    while x < b: impact(x, db, 60); pop(x + beat / 2, db - 4, 2400); x += beat
rodinhas(0.0, 1.05); rodinhas(21.85, 24.55)
for at, f in ((1.3, 95), (2.4, 82), (11.3, 100), (12.6, 88), (14.9, 92), (45.6, 90), (53.9, 98), (61.5, 85), (62.9, 105), (87.6, 80)): gemido(at, 1.4, -24, f)
solda(5.45, 7.0); solda(39.15, 40.95, -25); solda(79.7, 81.05, -25)
for k in range(9): impact(7.0 + k * 0.16, -27, 300)                                     # martelando o teto
clang(14.6, -12)                                                                       # a panela
chiado(38.2, 38.9, -24); chiado(67.9, 69.4, -27); chiado(69.45, 73.7, -21)             # o rádio
sirene(44.3, 47.0, -20)                                                                # o alarme do carro
impact(47.16, -9, 50); impact(47.6, -9, 55); racha(48.12, -11); impact(48.15, -12, 70)   # BAM, BAM, CRAAACK
motor(51.35, 90.2, -27); impact(51.4, -16, 40)                                          # o motor ruge
impact(55.6, -8, 45); racha(55.62, -10); splash(55.65, 0.9, -18)                       # o portão cai
whoosh(65.3, 2, 3, -18); impact(66.4, -16, 90); batida(66.45, 67.9, -19)              # a caixa voa e toca
racha(82.5, -12); rangido(83.5, 84.6, -15); rangido(85.6, 86.6, -18)                   # a rampa estala e range
whoosh(87.5, 4, -6, -16)                                                               # o voo
impact(90.25, -5, 42); impact(90.28, -9, 90); racha(90.26, -9); splash(90.3, 2.0, -14)  # BUUUUUM
pop(97.4, -15, 300); splash(97.42, 0.8, -20)                                           # PUF
motor(82.3, 83.7, -19, 58)                                                             # acelera rumo à rampa
impact(97.6, -22, 120); rodinhas(97.6, 99.8, -27)                                      # a roda solta rolando
sf.write('sfx.wav', sfx.astype(np.float32), SR)
print('ok', round(D, 2))
