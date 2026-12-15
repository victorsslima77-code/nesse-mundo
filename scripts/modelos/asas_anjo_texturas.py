"""Textura da pena das ASAS DE ANJO (numpy): base creme-dourada, ponta branca, raque e barbas suaves. biblioteca/texturas/asas_anjo/pena.png"""
import os
import numpy as np
from PIL import Image
ROOT = os.environ.get("NM_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("NM_OUT") or os.path.join(ROOT, "biblioteca", "texturas", "asas_anjo"); os.makedirs(OUT, exist_ok=True)
W, H = 256, 1024; v = np.linspace(1, 0, H)[:, None]; u = np.linspace(-1, 1, W)[None]      # v = 0 base, 1 ponta; u = 0 raque
k = np.clip(v / 0.45, 0, 1)[..., None]; c = np.array([232, 196, 128]) * (1 - k) + np.array([250, 247, 240]) * k
c = c * (1 - 0.10 * np.abs(u[..., None]) ** 2)
barba = 0.5 + 0.5 * np.sin((v * 46 - np.abs(u) * 7) * 2 * np.pi); c = c * (1 - 0.055 * (barba ** 3)[..., None] * (np.abs(u) > 0.05)[..., None])
for u0, v0, s in ((0.55, 0.62, 1), (-0.6, 0.45, -1), (0.6, 0.30, 1)):       # fendas pintadas na borda da pena
    d = np.abs((v - v0) - (np.abs(u) - abs(u0)) * 0.10); m = (np.sign(u) == s) * (np.abs(u) > abs(u0) - 0.05) * np.clip(1 - d / 0.006, 0, 1); c = c * (1 - 0.30 * m[..., None])
r = np.clip(1 - np.abs(u) / (0.035 * (1.15 - v)), 0, 1)[..., None]; c = c * (1 - 0.6 * r) + np.array([206, 168, 104]) * 0.6 * r
Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(os.path.join(OUT, "pena.png")); print("ok asas")
