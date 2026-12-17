"""Texturas da roupa do PAI (Pillow): xadrez azul e vinho com traços à mão. Gera biblioteca/texturas/pai/*.png"""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "biblioteca", "texturas", "pai"); os.makedirs(OUT, exist_ok=True)
BASE, LIN1, LIN2 = (58, 92, 150), (150, 40, 52), (230, 222, 205)
TINTA = (52, 32, 22, 170)

def xadrez(S=512, rep=2):
    im = Image.new("RGBA", (S, S), BASE + (255,)); d = ImageDraw.Draw(im, "RGBA"); p = S // rep
    for k in range(rep):
        o = k * p
        for (w, c, a) in ((p * 0.13, LIN1, 120), (p * 0.04, LIN2, 140), (p * 0.18, (34, 56, 100), 120)):
            pos = o + p * (0.15 if c == LIN1 else 0.62 if c == LIN2 else 0.82)
            d.rectangle([pos, 0, pos + w, S], fill=c + (a,)); d.rectangle([0, pos, S, pos + w], fill=c + (a,))
    return im

def risco(d, pts, w=4, seed=1):
    rnd = random.Random(seed)
    for passada in range(2):
        q = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
            for i in range(n):
                t = i / n; x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
                j = 2.2 * math.sin(t * 7 + seed + passada) + 1.4 * math.sin(t * 17 + seed * 2)
                q.append((x + j * 0.6, y + j * 0.6))
        q.append(pts[-1])
        for i in range(len(q) - 1):
            k = i / max(1, len(q) - 1); ww = max(1, w * (0.5 + 0.5 * math.sin(math.pi * k)))
            d.line([q[i], q[i + 1]], fill=TINTA, width=int(round(ww)))

def frente(S=1024):
    """Frente da camisa: xadrez + carcela de botões, bolso no peito, colarinho desenhado. Traços no miolo (escala 0,72)."""
    im = xadrez(S, 4); d = ImageDraw.Draw(im, "RGBA")
    m = lambda x, y: (S * (0.14 + 0.72 * x), S * (0.14 + 0.72 * y))   # miolo da face
    risco(d, [m(0.5, 0.0), m(0.5, 1.0)], 5, 2)                  # carcela
    risco(d, [m(0.56, 0.0), m(0.56, 1.0)], 3, 3)
    for k in range(5):
        cx, cy = m(0.53, 0.1 + k * 0.2); d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(235, 230, 215, 255), outline=TINTA, width=3)
        d.point([(cx - 4, cy), (cx + 4, cy)], fill=TINTA)
    risco(d, [m(0.12, 0.18), m(0.36, 0.18), m(0.36, 0.42), m(0.24, 0.47), m(0.12, 0.42), m(0.12, 0.18)], 4, 5)   # bolso
    risco(d, [m(0.12, 0.24), m(0.36, 0.24)], 3, 6)
    risco(d, [m(0.25, 0.0), m(0.5, 0.12), m(0.75, 0.0)], 5, 7)   # gola em V
    risco(d, [m(0.15, 0.7), m(0.3, 0.75)], 3, 8); risco(d, [m(0.72, 0.62), m(0.86, 0.68)], 3, 9)   # dobras
    return im

def costas(S=1024):
    im = xadrez(S, 4); d = ImageDraw.Draw(im, "RGBA"); m = lambda x, y: (S * (0.14 + 0.72 * x), S * (0.14 + 0.72 * y))
    risco(d, [m(0.0, 0.12), m(1.0, 0.12)], 4, 11); risco(d, [m(0.3, 0.5), m(0.5, 0.58), m(0.7, 0.5)], 3, 12)
    return im

def manga(S=512):
    im = xadrez(S, 2); d = ImageDraw.Draw(im, "RGBA"); m = lambda x, y: (S * (0.1 + 0.8 * x), S * (0.14 + 0.72 * y))
    risco(d, [m(0.0, 0.86), m(1.0, 0.86)], 4, 21); risco(d, [m(0.0, 0.93), m(1.0, 0.93)], 3, 22)
    risco(d, [m(0.2, 0.45), m(0.5, 0.5), m(0.8, 0.44)], 3, 23)
    return im

def calca(S=512):
    im = Image.new("RGBA", (S, S), (34, 48, 80, 255)); d = ImageDraw.Draw(im, "RGBA"); m = lambda x, y: (S * (0.1 + 0.8 * x), S * (0.14 + 0.72 * y))
    risco(d, [m(0.5, 0.0), m(0.5, 1.0)], 3, 31); risco(d, [m(0.25, 0.55), m(0.75, 0.58)], 3, 32); risco(d, [m(0.0, 0.94), m(1.0, 0.94)], 3, 33)
    risco(d, [m(0.1, 0.05), m(0.35, 0.25)], 3, 34)
    return im

for nome, f in (("frente", frente), ("costas", costas), ("manga", manga), ("calca", calca), ("xadrez", xadrez)):
    f().convert("RGB").save(os.path.join(OUT, nome + ".png")); print("ok", nome)
