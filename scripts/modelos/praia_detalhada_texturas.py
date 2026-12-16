"""Texturas da PRAIA DETALHADA, derivadas das fotos Poly Haven (CC0) de tex/.
Uso: python scripts/modelos/praia_detalhada_texturas.py  (Pillow + NumPy) -> biblioteca/texturas/praia_d/"""
import numpy as np, os, sys
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get("NM_ROOT") or os.path.dirname(os.path.dirname(D))
T = os.path.join(ROOT, "tex"); O = os.environ.get("NM_OUT") or os.path.join(ROOT, "biblioteca", "texturas", "praia_d"); os.makedirs(O, exist_ok=True)
N = 1024; rng = np.random.default_rng(5)
yy, xx = np.mgrid[0:N, 0:N] / N
def foto(n, w=N, h=N): return np.asarray(Image.open(os.path.join(T, n + ".jpg")).convert("RGB").resize((w, h), Image.LANCZOS), np.float32) / 255
def salva(a, n, q=90): Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(os.path.join(O, n), quality=q)
def macio(esc, seed, n=N):   # ruído suave que repete sem emenda (espectro)
    r = np.random.default_rng(seed); f = np.fft.fft2(r.standard_normal((n, n))); k = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n))
    a = np.real(np.fft.ifft2(f * np.exp(-(k / esc) ** 2))); a -= a.min(); return a / a.max()
def normal(h, forca):
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * forca; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * forca
    n = np.dstack([-dx, dy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True); return n
def soma(*ns):
    s = sum(n[..., :2] for n in ns); n = np.dstack([s, np.ones(s.shape[:2])]); n /= np.linalg.norm(n, axis=2, keepdims=True); return n * .5 + .5
# areia seca dourada
s = foto("dense_sand_diff"); m = s.mean((0, 1)); det = (s / m - 1) * .75 + 1
cor = np.array([.89, .77, .57]) * det * (.93 + .14 * macio(5, 1))[..., None]
im = Image.fromarray((np.clip(cor, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
for _ in range(46):                        # conchinhas
    cx, cy, r = rng.integers(8, N - 8), rng.integers(8, N - 8), rng.integers(2, 5); c = [(244, 234, 218), (206, 172, 142), (232, 204, 190)][rng.integers(0, 3)]
    d.ellipse((cx - r, cy - r * .7, cx + r, cy + r * .7), fill=c)
salva(np.asarray(im, np.float32) / 255, "areia_cor.jpg")
ns = foto("dense_sand_nor") * 2 - 1; ns[..., :2] *= .6
h = macio(14, 2) * 9 + macio(40, 3) * 4    # areia pisada: covas e pegadas
def peg(h, x, y, a):
    r = 34; Y, X = np.mgrid[-r:r, -r:r]; c, s_ = np.cos(a), np.sin(a); u, v = X * c + Y * s_, -X * s_ + Y * c
    e = np.sqrt((u / 24) ** 2 + (v / (10 + .10 * u)) ** 2); k = -4.6 * np.clip(1.15 - e, 0, .55) / .55 + 1.7 * np.exp(-((e - 1.3) / .22) ** 2)
    ii, jj = (np.arange(y - r, y + r) % N), (np.arange(x - r, x + r) % N); h[np.ix_(ii, jj)] += k
for k in range(9):
    x, y, a = rng.uniform(0, N), rng.uniform(0, N), rng.uniform(0, 6.28)
    for i in range(11):
        l = 15 if i % 2 else -15; peg(h, int(x - np.sin(a) * l), int(y + np.cos(a) * l), a); x += np.cos(a) * 66; y += np.sin(a) * 66; a += rng.normal(0, .12)
salva(soma(ns, normal(h, .20)), "areia_pisada_nor.jpg")
rip = np.sin(2 * np.pi * (yy * 20 + .8 * np.sin(2 * np.pi * xx * 2) * .5 + macio(6, 4) * 2.2)); rip = np.sign(rip) * np.abs(rip) ** .8
salva(soma(ns, normal(rip * 3.0 + macio(6, 6) * 12, .24)), "areia_vento_nor.jpg")
# faixa de areia molhada (alfa): v=0 no mar, v=1 na areia seca; língua de água irregular
s = foto("damp_beach_sand_diff"); det = (s / s.mean((0, 1)) - 1) * .7 + 1; cor = np.array([.60, .49, .35]) * det
X0 = 2 * np.pi * xx[0]; w = .66 + .09 * np.sin(X0 + 1) + .05 * np.sin(X0 * 2 + 2.2) + .025 * np.sin(X0 * 5); v = 1 - yy
al = np.clip((w[None] - v) / .10, 0, 1); bord = np.exp(-((v - w[None]) / .012) ** 2)
Image.fromarray((np.dstack([np.clip(cor * (1 - .22 * bord[..., None]), 0, 1), al * .96]) * 255).astype(np.uint8)).save(os.path.join(O, "molhada.png"))
# espuma rendada (alfa): células com vãos
def rede(n, seed):
    r = np.random.default_rng(seed); p = r.random((n, 2)); a = np.full((512, 512), 9.); b = a.copy(); Y, X = np.mgrid[0:512, 0:512] / 512
    for q in p:
        dx = np.abs(X - q[0]); dx = np.minimum(dx, 1 - dx); dy = np.abs(Y - q[1]); dy = np.minimum(dy, 1 - dy); d_ = np.hypot(dx, dy); b = np.minimum(b, np.maximum(a, d_)); a = np.minimum(a, d_)
    return b - a
c1, c2 = rede(140, 1), rede(420, 2); esp = np.clip(1 - c1 / .022, 0, 1) * .9 + np.clip(1 - c2 / .012, 0, 1) * .45
v5 = 1 - np.mgrid[0:512, 0:512][0] / 512; on = .84 + .05 * np.sin(2 * np.pi * np.arange(512) / 512 * 2 + 1) + .02 * np.sin(2 * np.pi * np.arange(512) / 512 * 5)
fr = np.exp(-((v5 - on[None]) / .035) ** 2); a = np.clip((esp * (.25 + .75 * v5) + fr * 1.2) * (v5 < on[None] + .05) * np.clip(v5 / .25, 0, 1), 0, 1)
Image.fromarray((np.dstack([np.full((512, 512, 3), .97), a]) * 255).astype(np.uint8)).save(os.path.join(O, "espuma.png"))
# fundo do mar
rip2 = (0.5 + 0.5 * np.sin(2 * np.pi * (yy * 10 + .6 * np.sin(2 * np.pi * xx * 2) + macio(5, 11)))) ** 1.5
salva(np.array([.62, .66, .50]) * ((.82 + .16 * rip2 + .12 * macio(5, 12))[..., None]), "fundo_cor.jpg")
# tronco de coqueiro
s = foto("palm_tree_bark_diff", 512, 1024); salva(s * np.array([.84, .75, .63]), "tronco_cor.jpg"); salva(foto("palm_tree_bark_nor", 512, 1024), "tronco_nor.jpg")
# folíolos: 8 colunas de tom, nervura no meio
tons = [(.07, .22, .06), (.11, .31, .07), (.16, .40, .09), (.24, .50, .12), (.35, .60, .16), (.50, .66, .22), (.66, .55, .24), (.48, .33, .17)]
f = np.zeros((128, 512, 3)); X = (np.arange(64) + .5) / 64; ner = np.clip(1 - np.abs(X - .5) / .09, 0, 1); Yv = (1 - np.arange(128) / 128)
for k, c in enumerate(tons): f[:, k * 64:(k + 1) * 64] = np.array(c) * (1 + .5 * ner + .10 * np.where(X > .5, 1, -1))[None, :, None] * (.85 + .35 * Yv)[:, None, None]
salva(f, "foliolo_cor.png")
# rocha dos morros: granito cinza com escorridos escuros verticais (v = altura)
s = foto("rock_face_03_diff"); g = s.mean(2, keepdims=True); s = g * .72 + s * .28; s = s / s.mean() * .60
r = np.random.default_rng(3); col = np.zeros(N)
for _ in range(60): c, w_ = r.uniform(0, N), r.uniform(4, 26); dd = np.abs(np.arange(N) - c); dd = np.minimum(dd, N - dd); col = np.maximum(col, r.uniform(.2, .75) * np.exp(-(dd / w_) ** 2))
esc = col[None] * (.45 + .55 * macio(6, 21)); salva(s * np.array([1.02, .99, .93]) * (1 - .55 * esc)[..., None], "rocha_morro_cor.jpg"); salva(foto("rock_face_03_nor"), "rocha_nor.jpg")
s = foto("rock_face_03_diff"); g = s.mean(2, keepdims=True); s = g * .5 + s * .5; salva(s / s.mean() * np.array([.52, .47, .41]), "pedra_cor.jpg")
# madeira clara, palha, mato, reboco, calçada, asfalto
s = foto("weathered_planks_diff"); salva(s / s.mean((0, 1)) * np.array([.62, .46, .31]), "tabua_cor.jpg"); salva(foto("weathered_planks_nor"), "tabua_nor.jpg")
s = foto("thatch_roof_angled_diff"); salva(s / s.mean((0, 1)) * np.array([.70, .56, .34]), "palha_cor.jpg"); salva(foto("thatch_roof_angled_nor"), "palha_nor.jpg")
s = foto("grass_ground_diff"); salva(s / s.mean((0, 1)) * np.array([.24, .37, .13]), "mato_cor.jpg")
s = foto("white_plaster_rough_01_diff"); g = s.mean(2, keepdims=True); s = g * .85 + s * .15; salva((s / s.mean() * .6 + .4) * .86, "reboco_cor.jpg")
s = foto("concrete_pavement_diff"); salva(s / s.mean() * np.array([.66, .64, .60]), "calcada_cor.jpg")
s = foto("asphalt_02_diff"); salva(s / s.mean() * .27, "asfalto_cor.jpg")
# calçadão de ondas em pedra portuguesa
c = np.ones((N, N, 3)) * .86; wv = .085 * np.sin(2 * np.pi * xx * 2); fase = ((yy + wv) * 4) % 1; esp_ = .42; c[fase < esp_] = .13
p = 40; cel = r.uniform(.86, 1.10, (p, p)); iy, ix = (yy * p).astype(int), (xx * p).astype(int); c *= cel[iy, ix][..., None]; junta = ((yy * p) % 1 < .09) | ((xx * p) % 1 < .09); c[junta] = c[junta] * .55 + .10; salva(c, "ondas_cor.jpg")
# listras de lona (toalhas, cadeiras)
for i, (a_, b_, c_) in enumerate((((.85, .18, .16), (.97, .93, .85), (.85, .18, .16)), ((.10, .42, .78), (.98, .84, .30), (.97, .95, .90)), ((.08, .58, .48), (.97, .97, .93), (.95, .55, .20)), ((.95, .45, .16), (.45, .18, .55), (.98, .86, .40)))):
    t = np.zeros((256, 512, 3)) + a_; k = np.arange(512) // 16 % 8; t[:, k == 2] = b_; t[:, k == 4] = c_; t[:, k == 6] = b_; tr = .94 + .06 * np.sin(np.arange(512) * 1.6)[None, :, None] * np.sin(np.arange(256) * 1.6)[:, None, None]; salva(t * tr, f"lona{i}.jpg")
print("ok", sorted(os.listdir(O)))
