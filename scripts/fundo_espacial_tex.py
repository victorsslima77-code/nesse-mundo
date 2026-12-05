"""Gera as texturas do fundo espacial (episódio do trem), sem fotos de terceiros:
- biblioteca/texturas/espaco/ceu_espacial.jpg  (equirretangular 8192x4096, emendável em x): estrelas, Via Láctea,
  nebulosas roxa/azul-petróleo/rosa, brilho distante de um sol.
  A MESMA textura vai no painel atrás das janelas dos vagões (o céu falso é idêntico ao "real").
Uso: python3 scripts/fundo_espacial_tex.py [--saida biblioteca/texturas/espaco] [--w 8192]"""
import os, sys, math, argparse
import numpy as np
from PIL import Image
from scipy import ndimage

ap = argparse.ArgumentParser(); ap.add_argument("--saida"); ap.add_argument("--w", type=int, default=8192)
a = ap.parse_args()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = a.saida or os.path.join(ROOT, "biblioteca", "texturas", "espaco")
os.makedirs(OUT, exist_ok=True)
W = a.w; H = W // 2
rng = np.random.default_rng(42)


def ruido(w, h, oitavas=6, base=4, persist=0.55):
    """ruído fractal emendável em x (e suave nos polos)."""
    acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(oitavas):
        gx, gy = base * 2 ** o, max(2, base * 2 ** o // 2)
        g = rng.random((gy, gx)).astype(np.float32)
        z = ndimage.zoom(g, (h / gy, w / gx), order=3, mode="grid-wrap")[:h, :w]
        acc += z * amp; tot += amp; amp *= persist
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)


# --- latitude de cada linha (para a faixa da Via Láctea inclinada) ---
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
lon = xx / W * 2 * np.pi; lat = (0.5 - yy / H) * np.pi
# vetor 3D e plano galáctico inclinado
vx, vy, vz = np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)
nrm = np.array([0.35, -0.25, 0.9]); nrm /= np.linalg.norm(nrm)
dist_gal = np.abs(vx * nrm[0] + vy * nrm[1] + vz * nrm[2])        # 0 no plano
faixa = np.exp(-(dist_gal / 0.22) ** 2)

img = np.zeros((H, W, 3), np.float32)
img += np.array([0.006, 0.008, 0.02])                               # fundo quase preto azulado

# --- nebulosas (3 camadas coloridas) ---
n1 = ruido(W // 4, H // 4, 7, 3); n2 = ruido(W // 4, H // 4, 7, 5); n3 = ruido(W // 4, H // 4, 6, 2)
def up(x): return ndimage.zoom(x, (H / x.shape[0], W / x.shape[1]), order=1, mode="grid-wrap")[:H, :W]
n1, n2, n3 = up(n1), up(n2), up(n3)
f_gal = faixa * 0.9 + 0.1
neb_roxa = np.clip((n1 - 0.36) * 2.2, 0, 1) ** 1.4 * f_gal
neb_azul = np.clip((n2 - 0.4) * 2.4, 0, 1) ** 1.4 * f_gal
neb_rosa = np.clip((n3 - 0.5) * 2.6, 0, 1) ** 1.6 * (faixa * 0.7 + 0.2)
img += neb_roxa[..., None] * np.array([0.55, 0.12, 0.85])
img += neb_azul[..., None] * np.array([0.04, 0.5, 0.7])
img += neb_rosa[..., None] * np.array([0.85, 0.18, 0.42])
# poeira escura cortando a faixa
poeira = np.clip((up(ruido(W // 4, H // 4, 6, 6)) - 0.5) * 3, 0, 1) * faixa
img *= (1 - 0.65 * poeira[..., None])
# brilho difuso da Via Láctea
img += (faixa ** 2 * (0.5 + 0.5 * n2))[..., None] * np.array([0.26, 0.22, 0.3])

# --- estrelas: densidade maior na faixa ---
def estrelas(qtd, tam_max, brilho):
    out = np.zeros((H, W), np.float32); cor = np.zeros((H, W, 3), np.float32)
    ys = rng.integers(0, H, qtd); xs = rng.integers(0, W, qtd)
    keep = rng.random(qtd) < (0.35 + 0.65 * faixa[ys, xs]); ys, xs = ys[keep], xs[keep]
    b = rng.random(len(ys)) ** 3 * brilho + 0.15
    temp = rng.random(len(ys))
    c = np.stack([np.where(temp < 0.2, 1.0, np.where(temp > 0.8, 0.7, 1.0)),
                  np.where(temp < 0.2, 0.8, np.where(temp > 0.8, 0.82, 0.97)),
                  np.where(temp < 0.2, 0.6, np.where(temp > 0.8, 1.0, 0.95))], 1)
    np.add.at(out, (ys, xs), b)
    for k in range(3): np.add.at(cor[..., k], (ys, xs), b * c[:, k])
    return cor
img += ndimage.gaussian_filter(estrelas(260000, 1, 1.4), (0.6, 0.6, 0)) * 1.6
img += ndimage.gaussian_filter(estrelas(30000, 2, 2.5), (1.0, 1.0, 0)) * 1.6
grandes = estrelas(1800, 3, 6.0)
img += ndimage.gaussian_filter(grandes, (1.6, 1.6, 0)) * 2.2 + ndimage.gaussian_filter(grandes, (7, 7, 0)) * 3.0

# --- brilho de um sol distante (lon 300°, lat 12°) ---
sl, sb = math.radians(300), math.radians(12)
sx_, sy_, sz_ = math.cos(sb) * math.cos(sl), math.cos(sb) * math.sin(sl), math.sin(sb)
ang = np.arccos(np.clip(vx * sx_ + vy * sy_ + vz * sz_, -1, 1))
img += (np.exp(-(ang / 0.012) ** 2) * 6 + np.exp(-(ang / 0.06) ** 2) * 0.5 + np.exp(-(ang / 0.25) ** 2) * 0.12)[..., None] * np.array([1.0, 0.86, 0.65])

# tom final: curva suave e gama
img = 1 - np.exp(-img * 2.2)
img = np.clip(img, 0, 1) ** (1 / 1.15)
Image.fromarray((img * 255).astype(np.uint8)).save(os.path.join(OUT, "ceu_espacial.jpg"), quality=92)
print("[espaco] ceu_espacial.jpg", W, H)
