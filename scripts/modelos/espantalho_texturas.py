"""Texturas do ESPANTALHO (Pillow): saco de estopa com rosto costurado e camisa xadrez remendada. biblioteca/texturas/espantalho/*.png"""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.environ.get("NM_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("NM_OUT") or os.path.join(ROOT, "biblioteca", "texturas", "espantalho"); os.makedirs(OUT, exist_ok=True)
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



def salva_a(im, n): im.save(os.path.join(OUT, n))
S = 1024; m = M(S); LINHA = (52, 34, 24, 255)
# cabeça: faixa 360° (u 0..1; frente em u = 0,5)
im = Image.new("RGBA", (2048, 1024), (198, 160, 104, 255)); d = ImageDraw.Draw(im, "RGBA")
for k in range(5): mancha(im, 300 + 370 * k, 300 + 170 * (k % 3), 150, (176, 136, 84), 20 + k, 120)
d = ImageDraw.Draw(im, "RGBA")
for y in range(0, 1024, 32): d.line([(0, y), (2048, y)], fill=(150, 112, 66, 46), width=5)
for x in range(0, 2048, 32): d.line([(x, 0), (x, 1024)], fill=(150, 112, 66, 46), width=5)
for cx, r, k in ((870, 74, 1), (1178, 58, 2)):      # olhos de botão, um maior que o outro
    d.ellipse([cx - r, 420 - r, cx + r, 420 + r], fill=(40, 34, 40, 255)); d.ellipse([cx - r * 0.74, 420 - r * 0.74, cx + r * 0.74, 420 + r * 0.74], outline=(96, 84, 92, 255), width=8)
    q = r * 0.22; risco(d, [(cx - q, 420 - q), (cx + q, 420 + q)], 14, k, (226, 208, 168, 255)); risco(d, [(cx + q, 420 - q), (cx - q, 420 + q)], 14, k + 3, (226, 208, 168, 255))
B = [(800, 640), (900, 706), (1024, 730), (1150, 704), (1262, 628)]; risco(d, B, 18, 5, LINHA)      # sorriso costurado
for i in range(13):
    t = i / 12 * 4; j = min(3, int(t)); f = t - j; x = B[j][0] + (B[j + 1][0] - B[j][0]) * f; y = B[j][1] + (B[j + 1][1] - B[j][1]) * f; d.line([(x - 8, y - 34), (x + 8, y + 34)], fill=LINHA, width=11)
d.polygon([(1000, 500), (1060, 506), (1026, 590)], fill=(190, 88, 40, 255)); risco(d, [(1000, 500), (1060, 506), (1026, 590), (1000, 500)], 9, 6, LINHA)
remendo(d, 1330, 470, 1500, 640, (150, 70, 60), 7, 10); salva(im, "cabeca.png")
# camisa xadrez desbotada
def xadrez(w, seed):
    im = Image.new("RGBA", (w, w), (160, 62, 50, 255)); d = ImageDraw.Draw(im, "RGBA"); st = w // 8
    for k in range(0, 9): d.rectangle([k * st - st // 4, 0, k * st + st // 4, w], fill=(78, 34, 36, 120)); d.rectangle([0, k * st - st // 4, w, k * st + st // 4], fill=(78, 34, 36, 120)); d.line([(k * st + st // 2, 0), (k * st + st // 2, w)], fill=(226, 190, 140, 110), width=w // 170); d.line([(0, k * st + st // 2), (w, k * st + st // 2)], fill=(226, 190, 140, 110), width=w // 170)
    return im
im = xadrez(S, 1); d = ImageDraw.Draw(im, "RGBA"); risco(d, [m(0.5, 0), m(0.5, 1)], 7, 8)
for y in (0.12, 0.36, 0.6, 0.84): cx, cy = m(0.54, y); d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(214, 190, 150, 255), outline=LINHA, width=4)
remendo(d, *m(0.08, 0.5), *m(0.34, 0.78), (92, 110, 78), 9, 8); remendo(d, *m(0.68, 0.16), *m(0.92, 0.38), (184, 146, 80), 10, 8); salva(im, "camisa.png")
im = xadrez(512, 2); salva(im, "camisa_lisa.png"); print("ok espantalho")
