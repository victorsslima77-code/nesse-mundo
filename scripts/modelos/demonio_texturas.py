"""Texturas do DEMÔNIO (numpy + Pillow): pedra vulcânica em placas com rachaduras em brasa (sem emenda) e capa queimada.
Gera biblioteca/texturas/demonio/{rocha,rocha_brilho,capa,capa_brilho}.png"""
import os
import numpy as np
from PIL import Image, ImageFilter
ROOT = os.environ.get("NM_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("NM_OUT") or os.path.join(ROOT, "biblioteca", "texturas", "demonio"); os.makedirs(OUT, exist_ok=True)
S = 1024; rnd = np.random.default_rng(5)
yy, xx = np.mgrid[0:S, 0:S] / S
def onda(seed, n=5):     # ruído suave periódico
    r = np.random.default_rng(seed); o = np.zeros((S, S))
    for _ in range(14):
        a, b = r.integers(-n, n + 1, 2); o += np.sin(2 * np.pi * (a * xx + b * yy) + r.uniform(0, 6.28)) / 14 ** 0.5
    return o
ux, uy = xx + 0.018 * onda(1, 7), yy + 0.018 * onda(2, 7)
G = 5; pts = [((i + rnd.uniform(0.1, 0.9)) / G, (j + rnd.uniform(0.1, 0.9)) / G) for i in range(G) for j in range(G)]
d1 = np.full((S, S), 9.0); d2 = d1.copy(); idc = np.zeros((S, S), int)
for k, (px, py) in enumerate(pts):
    dx = np.abs((ux - px + 0.5) % 1 - 0.5); dy = np.abs((uy - py + 0.5) % 1 - 0.5); d = np.hypot(dx, dy)
    m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); idc = np.where(m, k, idc); d1 = np.where(m, d, d1)
e = d2 - d1; larg = 0.010 + 0.010 * np.clip(onda(3, 3), -0.6, 1.4)       # rachadura com largura variável (some em alguns trechos)
tom = rnd.uniform(0.75, 1.3, len(pts))[idc]
base = np.array([34, 29, 35])[None, None] * (tom * (1 + 0.10 * onda(4, 4)))[..., None]
base += 26 * np.clip(1 - np.abs(e - 0.045) / 0.012, 0, 1)[..., None] * np.array([1, 0.9, 1.0])     # quina clara de cada placa
br = np.clip(1 - e / np.maximum(larg, 1e-4), 0, 1) * (larg > 0.002); halo = np.clip(1 - e / 0.05, 0, 1) ** 2 * np.clip(larg / 0.014, 0, 1)
cor = np.array([255, 30, 10])[None, None] * br[..., None] + np.array([0, 78, 22])[None, None] * (br[..., None] ** 3)
Image.fromarray(np.clip(base * (1 - br[..., None]) + cor * 0.8 + np.array([70, 8, 4]) * halo[..., None], 0, 255).astype(np.uint8)).save(os.path.join(OUT, "rocha.png"))
Image.fromarray(np.clip(cor + np.array([90, 8, 3]) * halo[..., None], 0, 255).astype(np.uint8)).resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, "rocha_brilho.png"))
# capa: v=1 em cima (vinho-escuro), v=0 barra queimada em brasa; dobras verticais suaves
H, W = 512, 512; v = np.linspace(1, 0, H)[:, None]; u = np.linspace(0, 1, W)[None]
dob = 1 + 0.16 * np.sin(u * 44 + 2 * np.sin(v * 3)) ; borda = v + 0.035 * np.sin(u * 60) + 0.03 * np.sin(u * 23 + 1)
c0 = np.array([128, 20, 28]); c1 = np.array([44, 14, 18]); k = np.clip((borda - 0.12) / 0.35, 0, 1)[..., None]
cap = (c0 * k + c1 * (1 - k)) * dob[..., None]; q = np.clip(1 - borda / 0.075, 0, 1)[..., None]
Image.fromarray(np.clip(cap * (1 - q) + np.array([255, 96, 24]) * q, 0, 255).astype(np.uint8)).save(os.path.join(OUT, "capa.png"))
Image.fromarray(np.clip(np.array([255, 70, 14]) * q ** 1.3, 0, 255).astype(np.uint8)).save(os.path.join(OUT, "capa_brilho.png"))
print("ok demonio")
