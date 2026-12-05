"""Gera a textura do fundo espacial (episódio do trem), sem fotos de terceiros:
- biblioteca/texturas/espaco/ceu_espacial.jpg (equirretangular 8192x4096, emendável e sem distorção nos polos):
  estrelas de várias cores e tamanhos (poucas pequenas, para não parecer chiado) (as mais fortes com raios de difração), Via Láctea com nuvens de estrelas,
  faixas de poeira escura, nebulosas filamentosas roxa/azul-petróleo/rosa/laranja e o brilho de um sol distante.
  A MESMA textura vai no painel atrás das janelas dos vagões (o céu falso é idêntico ao "real").
Todo o ruído é amostrado em 3D sobre a esfera (direção de cada pixel), por isso não há costura nem polo esticado.
Uso: python3 scripts/fundo_espacial_tex.py [--saida biblioteca/texturas/espaco] [--w 8192] [--semente 42]"""
import os, math, argparse
import numpy as np
from PIL import Image
from scipy import ndimage

ap = argparse.ArgumentParser(); ap.add_argument("--saida"); ap.add_argument("--w", type=int, default=8192)
ap.add_argument("--semente", type=int, default=42)
a = ap.parse_args()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = a.saida or os.path.join(ROOT, "biblioteca", "texturas", "espaco")
os.makedirs(OUT, exist_ok=True)
W = a.w; H = W // 2
rng = np.random.default_rng(a.semente)
GR = 64
GRADES = [rng.random((GR, GR, GR)).astype(np.float32) for _ in range(6)]


def direcoes(w, h):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    lon = (xx + 0.5) / w * 2 * np.pi; lat = (0.5 - (yy + 0.5) / h) * np.pi
    return np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)


def ruido3(x, y, z, f, g=0, desl=(0, 0, 0)):
    """ruído de valor 3D periódico (grade GR) amostrado na esfera."""
    G = GRADES[g % len(GRADES)]
    c = np.stack([(x * f + desl[0]) % GR, (y * f + desl[1]) % GR, (z * f + desl[2]) % GR]).reshape(3, -1)
    return ndimage.map_coordinates(G, c, order=1, mode="grid-wrap").reshape(x.shape)


def fbm(x, y, z, f0, oit, g=0, persist=0.52, ridged=False):
    acc = np.zeros(x.shape, np.float32); amp = 1.0; tot = 0.0; f = f0
    for o in range(oit):
        n = ruido3(x, y, z, f, g + o, (o * 7.1, o * 3.3, o * 5.7))
        if ridged: n = 1.0 - np.abs(2 * n - 1)
        acc += n * amp; tot += amp; amp *= persist; f *= 2.03
    return acc / tot


def up(arr, w, h):
    if arr.ndim == 2:
        return ndimage.zoom(arr, (h / arr.shape[0], w / arr.shape[1]), order=3, mode="grid-wrap")[:h, :w]
    return np.stack([up(arr[..., k], w, h) for k in range(arr.shape[2])], -1)


def s(v, a0, a1):
    t = np.clip((v - a0) / (a1 - a0), 0, 1); return t * t * (3 - 2 * t)


# ===================== camadas suaves em meia resolução =====================
w2, h2 = W // 2, H // 2
x, y, z = direcoes(w2, h2)
nrm = np.array([0.35, -0.25, 0.9]); nrm /= np.linalg.norm(nrm)
eixo = np.array([0.82, 0.55, -0.15]); eixo -= nrm * eixo.dot(nrm); eixo /= np.linalg.norm(eixo)   # centro galáctico
d_gal = x * nrm[0] + y * nrm[1] + z * nrm[2]
c_gal = x * eixo[0] + y * eixo[1] + z * eixo[2]
# deformação de domínio: as formas ficam torcidas e filamentosas
qx = fbm(x, y, z, 1.6, 4, 0) - 0.5; qy = fbm(x, y, z, 1.6, 4, 1) - 0.5; qz = fbm(x, y, z, 1.6, 4, 2) - 0.5
wx, wy, wz = x + qx * 0.9, y + qy * 0.9, z + qz * 0.9
espessura = 0.16 + 0.06 * (fbm(wx, wy, wz, 1.2, 3, 3) - 0.5) + 0.07 * s(c_gal, 0.2, 1.0)
faixa = np.exp(-((d_gal + 0.05 * (qx + qy)) / espessura) ** 2)
nucleo = np.exp(-((1 - c_gal) / 0.35) ** 2) * np.exp(-(d_gal / 0.14) ** 2)

img = np.zeros((h2, w2, 3), np.float32) + np.array([0.004, 0.006, 0.016])
# brilho difuso da galáxia com nuvens de estrelas (manchas grandes)
nuv = fbm(wx, wy, wz, 6.0, 6, 4)
img += (faixa * (0.35 + 0.9 * s(nuv, 0.35, 0.8)))[..., None] * np.array([0.16, 0.15, 0.2])
img += nucleo[..., None] * (0.6 + 0.6 * nuv[..., None]) * np.array([0.55, 0.4, 0.25])
# nebulosas filamentosas
r1 = fbm(wx, wy, wz, 2.2, 7, 5, ridged=True); r2 = fbm(wx * 1.3, wy, wz, 3.0, 7, 9, ridged=True)
m1 = fbm(x, y, z, 1.1, 4, 13); m2 = fbm(x, y, z, 1.4, 4, 17); m3 = fbm(x, y, z, 0.9, 4, 21)
zona = 0.25 + 0.75 * np.exp(-(d_gal / 0.45) ** 2)
roxa = s(m1, 0.48, 0.75) * (0.35 + s(r1, 0.6, 0.95)) * zona
azul = s(m2, 0.5, 0.78) * (0.3 + s(r2, 0.62, 0.96)) * zona
rosa = s(m3, 0.55, 0.8) * s(r1 * r2, 0.45, 0.85) * zona
lara = s(m1 * m3, 0.32, 0.5) * s(r2, 0.7, 0.98) * faixa
img += roxa[..., None] * np.array([0.42, 0.1, 0.7])
img += azul[..., None] * np.array([0.05, 0.38, 0.55])
img += rosa[..., None] * np.array([0.8, 0.16, 0.38])
img += lara[..., None] * np.array([0.7, 0.32, 0.1])
# faixas de poeira escura com bordas definidas
p1 = fbm(wx, wy, wz, 4.0, 6, 25, ridged=True)
poeira = s(p1, 0.72, 0.9) * np.exp(-(d_gal / 0.2) ** 2) + s(fbm(wx, wy, wz, 2.5, 5, 31), 0.6, 0.75) * 0.6 * faixa
img *= (1 - 0.82 * np.clip(poeira, 0, 1))[..., None]
dens = np.clip(faixa * (1 - 0.8 * np.clip(poeira, 0, 1)) * (0.5 + nuv), 0, 2)     # densidade de estrelas

img = up(img, W, H); dens = up(dens, W, H)
del x, y, z, wx, wy, wz, qx, qy, qz

# detalhe fino em resolução cheia (textura das nebulosas em escala de ~20 px, não granulado)
X, Y, Z = direcoes(W, H)
fino = fbm(X, Y, Z, 22.0, 3, 37) - 0.5
img *= (1 + 0.55 * fino)[..., None]


# ===================== estrelas =====================
def colocar(qtd, sigma, brilho, peso_faixa, pot=3.0):
    ys = rng.integers(0, H, qtd * 2); xs = rng.integers(0, W, qtd * 2)
    keep = rng.random(len(ys)) < (1 - peso_faixa + peso_faixa * np.clip(dens[ys, xs], 0, 1))
    keep &= rng.random(len(ys)) < np.cos((0.5 - ys / H) * np.pi) + 0.02     # menos estrelas por pixel perto dos polos
    ys, xs = ys[keep][:qtd], xs[keep][:qtd]
    b = (rng.random(len(ys)) ** pot) * brilho + brilho * 0.05
    t = rng.random(len(ys))
    cor = np.stack([np.interp(t, [0, 0.15, 0.5, 0.85, 1], [1.0, 1.0, 1.0, 0.8, 0.65]),
                    np.interp(t, [0, 0.15, 0.5, 0.85, 1], [0.62, 0.82, 0.97, 0.88, 0.78]),
                    np.interp(t, [0, 0.15, 0.5, 0.85, 1], [0.4, 0.65, 0.95, 1.0, 1.0])], 1)
    acc = np.zeros((H, W, 3), np.float32)
    for k in range(3): np.add.at(acc[..., k], (ys, xs), b * cor[:, k])
    return ndimage.gaussian_filter(acc, (sigma, sigma, 0)), ys, xs, b, cor

st, *_ = colocar(120000, 0.6, 0.8, 0.8); img += st * 1.8
st, *_ = colocar(35000, 0.85, 1.5, 0.5); img += st * 2.8
st, ys, xs, b, cor = colocar(4000, 1.1, 4.0, 0.3, pot=4.0); img += st * 4.0
img += ndimage.gaussian_filter(st, (6, 6, 0)) * 6.0          # halo das maiores
del st
# raios de difração nas ~60 mais fortes
for i in np.argsort(-b)[:60]:
    cy, cx, bb = ys[i], xs[i], b[i]
    L = int(18 + 40 * bb / b.max())
    t = np.arange(-L, L + 1); fall = np.exp(-np.abs(t) / (L * 0.35)) * bb * 0.25
    img[cy, (cx + t) % W] += fall[:, None] * cor[i]
    img[np.clip(cy + t, 0, H - 1), cx] += fall[:, None] * cor[i]
# aglomerados de estrelas
acc = np.zeros((H, W), np.float32)
for _ in range(14):
    cy, cx = rng.integers(H // 6, 5 * H // 6), rng.integers(0, W)
    n = rng.integers(150, 500); r = rng.uniform(12, 40)
    yy = np.clip((cy + rng.normal(0, r, n)).astype(int), 0, H - 1); xx = ((cx + rng.normal(0, r, n)).astype(int)) % W
    np.add.at(acc, (yy, xx), rng.random(n) ** 2 * 1.5 + 0.2)
img += ndimage.gaussian_filter(acc, 0.7)[..., None] * np.array([0.85, 0.92, 1.0]) * 2.0
del acc

# ===================== sol distante =====================
sl, sb = math.radians(300), math.radians(12)
sx_, sy_, sz_ = math.cos(sb) * math.cos(sl), math.cos(sb) * math.sin(sl), math.sin(sb)
ang = np.arccos(np.clip(X * sx_ + Y * sy_ + Z * sz_, -1, 1))
img += (np.exp(-(ang / 0.006) ** 2) * 12 + np.exp(-(ang / 0.03) ** 2) * 1.2 + np.exp(-(ang / 0.18) ** 2) * 0.18)[..., None] * np.array([1.0, 0.87, 0.68])
del X, Y, Z, ang

# ===================== tom final =====================
img = 1 - np.exp(-img * 2.0)
lum = img.mean(-1, keepdims=True)
img = np.clip(lum + (img - lum) * 1.18, 0, 1) ** (1 / 1.1)     # um pouco mais de saturação
Image.fromarray((img * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, "ceu_espacial.jpg"), quality=94, subsampling=0)
print("[espaco] ceu_espacial.jpg", W, H)
