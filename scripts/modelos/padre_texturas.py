"""Texturas do PADRE (Pillow): hábito marrom com dobras à mão pintadas na peça. biblioteca/texturas/padre/*.png"""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.environ.get("NM_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("NM_OUT") or os.path.join(ROOT, "biblioteca", "texturas", "padre"); os.makedirs(OUT, exist_ok=True)
TINTA = (30, 22, 18, 190)


def risco(d, pts, w=4, seed=1, cor=TINTA):
    for passada in range(2):
        q = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
            for i in range(n):
                t = i / n; j = 2.0 * math.sin(t * 7 + seed + passada) + 1.2 * math.sin(t * 17 + seed * 2)
                q.append((x0 + (x1 - x0) * t + j * 0.55, y0 + (y1 - y0) * t + j * 0.55))
        q.append(pts[-1])
        for i in range(len(q) - 1):
            k = i / max(1, len(q) - 1)
            d.line([q[i], q[i + 1]], fill=cor, width=int(round(max(1, w * (0.55 + 0.45 * math.sin(math.pi * k))))))


def mancha(im, cx, cy, r, cor, seed, alfa=110):
    rnd = random.Random(seed); lay = Image.new("RGBA", im.size, cor + (0,)); d = ImageDraw.Draw(lay)
    for _ in range(7):
        ox, oy = rnd.uniform(-r, r) * 0.6, rnd.uniform(-r, r) * 0.6; rr = r * rnd.uniform(0.35, 0.7)
        d.ellipse([cx + ox - rr, cy + oy - rr * 0.8, cx + ox + rr, cy + oy + rr * 0.8], fill=cor + (alfa,))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r * 0.2)))


def remendo(d, x0, y0, x1, y1, cor, seed, w=5):
    """retalho costurado: quadrilátero torto + pontos de linha atravessando a borda"""
    rnd = random.Random(seed); j = lambda: rnd.uniform(-10, 10)
    P = [(x0 + j(), y0 + j()), (x1 + j(), y0 + j()), (x1 + j(), y1 + j()), (x0 + j(), y1 + j())]
    d.polygon(P, fill=cor + (255,)); risco(d, P + [P[0]], w - 1, seed)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for (ax, ay), (bx, by) in zip(P, P[1:] + [P[0]]):
        n = max(2, int(math.hypot(bx - ax, by - ay) / 46))
        for i in range(n):
            t = (i + 0.5) / n; px, py = ax + (bx - ax) * t, ay + (by - ay) * t
            L = math.hypot(px - cx, py - cy); ux, uy = (px - cx) / L, (py - cy) / L
            d.line([(px - ux * 15, py - uy * 15), (px + ux * 15, py + uy * 15)], fill=(236, 222, 190, 255), width=w)


def M(S, mx=0.14, mw=0.72): return lambda x, y: (S * (mx + mw * x), S * (0.14 + 0.72 * y))
def salva(im, n): im.convert("RGB").save(os.path.join(OUT, n))



H, H2, C2 = (112, 76, 50), (90, 60, 40), (134, 94, 62)
S, S2 = 1024, 512; m, m2, mm = M(S), M(S2), M(S2, 0.2, 0.6)
im = Image.new("RGBA", (S, S), H + (255,)); mancha(im, *m(0.5, 0.75), 190, H2, 1, 120); d = ImageDraw.Draw(im, "RGBA")
d.polygon([m(0.36, 0), m(0.5, 0.2), m(0.64, 0)], fill=(226, 216, 196, 255)); risco(d, [m(0.34, 0), m(0.5, 0.22), m(0.66, 0)], 8, 2)
risco(d, [m(0.5, 0.22), m(0.49, 0.6), m(0.5, 0.96)], 5, 3)
for x0, x1, y0, y1, k in ((0.2, 0.28, 0.2, 0.9, 4), (0.8, 0.72, 0.25, 0.9, 5), (0.34, 0.38, 0.5, 0.92, 6), (0.66, 0.62, 0.5, 0.92, 7)): risco(d, [m(x0, y0), m((x0 + x1) / 2 + 0.02, (y0 + y1) / 2), m(x1, y1)], 5, k)
salva(im, "frente.png")
im = Image.new("RGBA", (S, S), H + (255,)); d = ImageDraw.Draw(im, "RGBA")
for x, k in ((0.25, 8), (0.5, 9), (0.75, 10)): risco(d, [m(x, 0.35), m(x + 0.03, 0.65), m(x, 0.95)], 5, k)
salva(im, "costas.png")
im = Image.new("RGBA", (S2, S2), H + (255,)); d = ImageDraw.Draw(im, "RGBA"); risco(d, [m2(0.5, 0.1), m2(0.48, 0.9)], 4, 11); salva(im, "lado.png")
im = Image.new("RGBA", (S2, S2), H + (255,)); d = ImageDraw.Draw(im, "RGBA"); d.rectangle([0, int(S2 * 0.88), S2, S2], fill=C2 + (255,)); risco(d, [mm(0.0, 1.0), mm(0.5, 1.01), mm(1.0, 1.0)], 4, 12)
risco(d, [mm(0.1, 0.3), mm(0.5, 0.4), mm(0.9, 0.32)], 4, 13); risco(d, [mm(0.2, 0.6), mm(0.55, 0.68), mm(0.9, 0.6)], 4, 14); salva(im, "manga.png")
im = Image.new("RGBA", (S2, S2), H + (255,)); mancha(im, *m2(0.5, 0.95), 120, H2, 15, 170); d = ImageDraw.Draw(im, "RGBA")
for x, k in ((0.15, 16), (0.45, 17), (0.8, 18)): risco(d, [mm(x, 0.02), mm(x + 0.05, 0.5), mm(x - 0.02, 0.92)], 4, k)
salva(im, "saia.png"); print("ok padre")
