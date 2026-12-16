"""Reboco creme da CASINHA DO HERÓI: a foto `clay_plaster` (Poly Haven) clareada e dessaturada. biblioteca/texturas/casinha_heroi/reboco_creme.jpg"""
import os
import numpy as np
from PIL import Image
ROOT = os.environ.get("NM_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("NM_OUT") or os.path.join(ROOT, "biblioteca", "texturas", "casinha_heroi"); os.makedirs(OUT, exist_ok=True)
a = np.asarray(Image.open(os.path.join(ROOT, "tex", "web", "clay_plaster_diff.jpg")).convert("RGB")).astype(np.float32)
l = a.mean(-1, keepdims=True); d = (l - l.mean()) / (l.std() + 1e-6)
c = np.array([222, 200, 164]) + d * 15 + (a - l - (a - l).mean((0, 1))) * 0.35
Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(os.path.join(OUT, "reboco_creme.jpg"), quality=90); print("ok casinha", a.shape)
