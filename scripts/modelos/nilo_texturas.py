"""Texturas do NILO (Pillow): roupa de aldeão remendada com traços à mão pintados no miolo da face, gradiente do cabelo
(vinho -> brasa) e os OLHOS DE FOGO (as camadas de olhos do kit com íris em brasa, mesmo número de arquivo).
Gera biblioteca/texturas/nilo/*.png e biblioteca/texturas/nilo/olhos/00NN.png"""
import os, math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.environ.get("NM_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("NM_OUT") or os.path.join(ROOT, "biblioteca", "texturas", "nilo")
os.makedirs(os.path.join(OUT, "olhos"), exist_ok=True)
TINTA = (30, 24, 22, 190)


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


PANO, PANO2 = (126, 138, 146), (104, 116, 126)      # linho cinza-azulado desbotado
CALCA = (84, 66, 52)
MARROM, VINHO, OCRE = (134, 98, 64), (118, 50, 44), (168, 138, 84)
S, S2 = 1024, 512
m, m2, mm = M(S), M(S2), M(S2, 0.2, 0.6)
# frente: decote em V com cordão, remendo, barra
im = Image.new("RGBA", (S, S), PANO + (255,)); mancha(im, *m(0.2, 0.8), 130, PANO2, 1, 150); mancha(im, *m(0.8, 0.35), 110, PANO2, 2, 130)
d = ImageDraw.Draw(im, "RGBA")
d.polygon([m(0.34, 0.0), m(0.5, 0.3), m(0.66, 0.0)], fill=(206, 158, 126, 255))
risco(d, [m(0.34, 0.0), m(0.5, 0.3), m(0.66, 0.0)], 8, 3)
for k, y in enumerate((0.06, 0.14, 0.21)):
    h = 0.15 * (1 - y / 0.32); risco(d, [m(0.5 - h, y), m(0.5 + h, y + 0.05)], 7, 5 + k, (228, 210, 172, 255)); risco(d, [m(0.5 + h, y), m(0.5 - h, y + 0.05)], 7, 9 + k, (228, 210, 172, 255))
remendo(d, *m(0.62, 0.5), *m(0.92, 0.76), MARROM, 12)
remendo(d, *m(0.1, 0.36), *m(0.28, 0.52), VINHO, 13)
risco(d, [m(0.3, 0.6), m(0.36, 0.74), m(0.33, 0.9)], 4, 14); risco(d, [m(0.5, 0.3), m(0.51, 0.5)], 4, 15)
salva(im, "frente.png")
im = Image.new("RGBA", (S, S), PANO + (255,)); mancha(im, *m(0.5, 0.6), 180, PANO2, 20, 140); d = ImageDraw.Draw(im, "RGBA")
remendo(d, *m(0.2, 0.3), *m(0.52, 0.58), OCRE, 21); risco(d, [m(0.1, 0.1), m(0.5, 0.15), m(0.9, 0.1)], 5, 22); risco(d, [m(0.7, 0.4), m(0.74, 0.7), m(0.7, 0.92)], 4, 23)
salva(im, "costas.png")
im = Image.new("RGBA", (S2, S2), PANO + (255,)); d = ImageDraw.Draw(im, "RGBA"); risco(d, [m2(0.5, 0.05), m2(0.5, 0.95)], 4, 24); salva(im, "lado.png")
im = Image.new("RGBA", (S2, S2), PANO + (255,)); mancha(im, *m2(0.5, 0.5), 90, PANO2, 25, 130); d = ImageDraw.Draw(im, "RGBA")
risco(d, [mm(0.0, 0.78), mm(0.25, 0.86), mm(0.5, 0.76), mm(0.75, 0.88), mm(1.0, 0.8)], 5, 26); risco(d, [mm(0.1, 0.3), mm(0.5, 0.38), mm(0.9, 0.3)], 4, 27); salva(im, "manga.png")
im = Image.new("RGBA", (S2, S2), CALCA + (255,)); mancha(im, *m2(0.5, 0.9), 110, (64, 50, 40), 28, 150); d = ImageDraw.Draw(im, "RGBA")
risco(d, [mm(0.5, 0.0), mm(0.5, 0.36)], 4, 29); remendo(d, *mm(0.18, 0.4), *mm(0.84, 0.72), OCRE, 30, 4); risco(d, [mm(0.0, 0.9), mm(0.5, 0.95), mm(1.0, 0.9)], 4, 31); salva(im, "calca.png")
im = Image.new("RGBA", (S2, S2), CALCA + (255,)); mancha(im, *m2(0.5, 0.9), 110, (64, 50, 40), 32, 150); d = ImageDraw.Draw(im, "RGBA")
risco(d, [mm(0.5, 0.0), mm(0.5, 0.9)], 4, 33); risco(d, [mm(0.1, 0.5), mm(0.5, 0.56), mm(0.9, 0.5)], 4, 34); salva(im, "calca_lisa.png")


def grad(cores, n):
    xs = np.linspace(0, 1, 256); a = np.stack([np.interp(xs, [c[0] for c in cores], [c[1][k] for c in cores]) for k in range(3)], -1)
    Image.fromarray(np.repeat(a[::-1, None, :], 8, 1).astype(np.uint8)).save(os.path.join(OUT, n))   # v=0 raiz, v=1 ponta


grad([(0, (38, 8, 16)), (0.45, (66, 10, 18)), (0.68, (150, 18, 16)), (0.86, (236, 62, 20)), (1, (255, 150, 44))], "cabelo.png")
grad([(0, (0, 0, 0)), (0.6, (0, 0, 0)), (0.82, (140, 20, 4)), (1, (255, 110, 24))], "cabelo_brilho.png")

# ---------------- olhos de fogo ----------------
def chama_iris(cx, cy, r, SS=3):
    """íris em brasa com borda em labaredas e pupila em fenda; devolve RGBA 1024x520"""
    W, H = 1024 * SS, 520 * SS; im = Image.new("RGBA", (W, H), (255, 180, 60, 0)); d = ImageDraw.Draw(im)
    for k, cor in ((1.0, (120, 8, 6)), (0.88, (222, 30, 12)), (0.66, (255, 104, 16)), (0.44, (255, 200, 60))):
        pts = []
        for i in range(120):
            a = math.tau * i / 120; up = max(0, -math.sin(a))
            rr = r * k * (1 + 0.07 * math.sin(7 * a + k * 3) + 0.20 * up * max(0, math.sin(9 * a + 1.2 + k * 2)))
            pts.append(((cx + rr * math.cos(a)) * SS, (cy + rr * 1.1 * math.sin(a)) * SS))
        d.polygon(pts, fill=cor + (255,))
    d.ellipse([(cx - r * 0.17) * SS, (cy - r * 0.62) * SS, (cx + r * 0.17) * SS, (cy + r * 0.62) * SS], fill=(24, 4, 6, 255))
    d.ellipse([(cx + r * 0.22) * SS, (cy - r * 0.62) * SS, (cx + r * 0.52) * SS, (cy - r * 0.3) * SS], fill=(255, 250, 230, 255))
    return im.resize((1024, 520), Image.LANCZOS)


KIT = os.path.join(ROOT, "biblioteca", "rosto", "camadas", "olhos")
for n in range(1, 50):
    if n in (10, 20, 30): continue
    src, base = os.path.join(KIT, f"{n:04d}.png"), os.path.join(KIT, f"{(n - 1) % 10 + 1:04d}.png")
    if not (os.path.exists(src) and os.path.exists(base)): continue
    A, B = [np.array(Image.open(p).convert("RGBA")).astype(np.float32) for p in (src, base)]
    branco = B[..., :3].mean(-1) / 255 * (B[..., 3] / 255)              # área clara do olho
    o = B.copy(); o[..., :3] *= np.array([1, 0.955, 0.87])
    out = Image.fromarray(o.astype(np.uint8)); dif = (branco - A[..., :3].mean(-1) / 255 * (A[..., 3] / 255)) > 0.5
    for x0, x1 in ((0, 512), (512, 1024)):
        ys, xs = np.nonzero(branco[:, x0:x1] > 0.5)
        if len(xs) < 50: continue
        yy, xx = np.nonzero(dif[:, x0:x1])
        alt = ys.max() - ys.min()
        if len(xx) > 20:
            cx, cy, r = xx.min() / 2 + xx.max() / 2 + x0, yy.min() / 2 + yy.max() / 2, 33
            if alt < 75: cy = min(max(cy, ys.min() + 14), ys.max() - 10)
        else: cx, cy, r = xs.mean() + x0, ys.mean(), 22
        ir = np.array(chama_iris(cx, cy, r)).astype(np.float32); masc = np.zeros_like(branco); masc[:, x0:x1] = branco[:, x0:x1]
        ir[..., 3] *= np.clip(masc, 0, 1); out.alpha_composite(Image.fromarray(ir.astype(np.uint8)))
    out.save(os.path.join(OUT, "olhos", f"{n:04d}.png"))


def labaredas():
    """camada extra: chamas saindo do canto de fora dos olhos (raiva)"""
    SS = 3; im = Image.new("RGBA", (1024 * SS, 520 * SS), (255, 90, 20, 0)); d = ImageDraw.Draw(im)
    for s, bx in ((-1, 306), (1, 718)):
        for k, cor in ((1.0, (150, 8, 10)), (0.74, (240, 50, 14)), (0.46, (255, 176, 46))):
            for j, (ox, alt, inc, larg) in enumerate(((0, 128, 40, 27), (20, 92, 52, 20), (-18, 74, 12, 17))):
                L, R_ = [], []
                for i in range(25):
                    t = i / 24; x = bx + s * (ox * 0.8 + inc * t * t + 9 * math.sin(t * 5 + j)); y = 184 - alt * k * t
                    w = larg * k * min(1, 0.45 + 2.4 * t) * (1 - t) ** 0.85
                    L.append(((x - w) * SS, y * SS)); R_.append(((x + w) * SS, y * SS))
                d.polygon(L + R_[::-1], fill=cor + (255,))
    im.resize((1024, 520), Image.LANCZOS).save(os.path.join(OUT, "labaredas.png"))


labaredas(); print("ok nilo", len(os.listdir(os.path.join(OUT, "olhos"))))
