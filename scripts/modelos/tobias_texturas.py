"""Texturas do TOBIAS, o bibliotecário (Pillow), traços à mão pintados no miolo da face (sem decalques).
Cardigã mostarda aberto em V mostrando a camisa creme, botões, bolsos baixos e barra canelada; mangas com cotoveleiras de
camurça e punho canelado; calça social cinza com vinco. Gera biblioteca/texturas/tobias/*.png"""
import os, math, sys
from PIL import Image, ImageDraw

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TINTA = (40, 26, 16, 185)
CARDIGA = (158, 112, 52)
CARDIGA_ESC = (128, 88, 38)
CAMISA = (236, 228, 206)
CAMURCA = (96, 64, 40)
CALCA = (98, 98, 104)


def risco(d, pts, w=4, seed=1, cor=TINTA):
    for passada in range(2):
        q = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
            for i in range(n):
                t = i / n
                j = 2.0 * math.sin(t * 7 + seed + passada) + 1.2 * math.sin(t * 17 + seed * 2)
                q.append((x0 + (x1 - x0) * t + j * 0.55, y0 + (y1 - y0) * t + j * 0.55))
        q.append(pts[-1])
        for i in range(len(q) - 1):
            k = i / max(1, len(q) - 1)
            ww = max(1, w * (0.55 + 0.45 * math.sin(math.pi * k)))
            d.line([q[i], q[i + 1]], fill=cor, width=int(round(ww)))


def M(S, mx=0.14, mw=0.72):
    return lambda x, y: (S * (mx + mw * x), S * (0.14 + 0.72 * y))


def canelado(d, m, y0, y1, n, seed):
    for k in range(n + 1):
        x = k / n
        risco(d, [m(x, y0), m(x, y1)], 2, seed + k)


def gerar():
    out = os.path.join(ROOT, "biblioteca", "texturas", "tobias"); os.makedirs(out, exist_ok=True)
    S = 1024; m = M(S)
    # frente: V aberto até 0,55 mostrando a camisa, botões, bolsos, barra canelada
    im = Image.new("RGBA", (S, S), CARDIGA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    d.polygon([(m(0.28, 0)[0], 0), (m(0.72, 0)[0], 0), m(0.5, 0.55)], fill=CAMISA + (255,))
    d.polygon([m(0.38, 0.0), m(0.5, 0.1), m(0.62, 0.0)], fill=(222, 212, 186, 255))  # gola da camisa
    risco(d, [m(0.38, 0.0), m(0.5, 0.1), m(0.62, 0.0)], 4, 2)
    risco(d, [m(0.5, 0.1), m(0.5, 0.55)], 3, 3)
    risco(d, [m(0.26, -0.02), m(0.5, 0.56)], 5, 4); risco(d, [m(0.74, -0.02), m(0.5, 0.56)], 5, 5)
    risco(d, [m(0.5, 0.56), m(0.5, 0.86)], 4, 6)
    for k in range(3):
        cx, cy = m(0.46, 0.6 + k * 0.1); d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(84, 54, 26, 255))
    for x0, x1, s in ((0.08, 0.36, 10), (0.64, 0.92, 12)):
        risco(d, [m(x0, 0.6), m(x0, 0.82), m(x1, 0.82), m(x1, 0.6)], 4, s)
        risco(d, [m(x0, 0.6), m(x1, 0.6)], 3, s + 1)
    d.rectangle([*m(-0.2, 0.88), *m(1.2, 1.2)], fill=CARDIGA_ESC + (255,))
    canelado(d, m, 0.88, 1.0, 22, 30)
    im.convert("RGB").save(os.path.join(out, "frente.png"))
    # costas
    im = Image.new("RGBA", (S, S), CARDIGA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m(0.3, 0.02), m(0.5, 0.06), m(0.7, 0.02)], 4, 40)
    risco(d, [m(0.18, 0.4), m(0.3, 0.46)], 3, 41); risco(d, [m(0.82, 0.4), m(0.7, 0.46)], 3, 42)
    d.rectangle([*m(-0.2, 0.88), *m(1.2, 1.2)], fill=CARDIGA_ESC + (255,))
    canelado(d, m, 0.88, 1.0, 22, 44)
    im.convert("RGB").save(os.path.join(out, "costas.png"))
    S2 = 512; m2 = M(S2); mm = M(S2, 0.2, 0.6)
    # lado
    im = Image.new("RGBA", (S2, S2), CARDIGA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m2(0.5, 0.05), m2(0.5, 0.86)], 3, 50)
    d.rectangle([*m2(-0.2, 0.88), *m2(1.2, 1.2)], fill=CARDIGA_ESC + (255,)); canelado(d, m2, 0.88, 1.0, 8, 51)
    im.convert("RGB").save(os.path.join(out, "lado.png"))
    # manga: cotoveleira oval, punho canelado
    im = Image.new("RGBA", (S2, S2), CARDIGA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    x0, y0 = mm(0.18, 0.36); x1, y1 = mm(0.82, 0.66)
    d.ellipse([x0, y0, x1, y1], fill=CAMURCA + (255,))
    pts = [(((x0 + x1) / 2 + (x1 - x0) / 2 * math.cos(a)), ((y0 + y1) / 2 + (y1 - y0) / 2 * math.sin(a))) for a in [i * math.tau / 40 for i in range(41)]]
    risco(d, pts, 3, 60)
    for k in range(10):  # pesponto
        a = k * math.tau / 10; cx = (x0 + x1) / 2 + (x1 - x0) / 2.6 * math.cos(a); cy = (y0 + y1) / 2 + (y1 - y0) / 2.6 * math.sin(a)
        d.line([cx - 4, cy, cx + 4, cy], fill=(200, 170, 120, 200), width=2)
    d.rectangle([0, int(S2 * 0.82), S2, S2], fill=CARDIGA_ESC + (255,)); canelado(d, mm, 0.82, 1.0, 9, 61)
    risco(d, [mm(0.1, 0.2), mm(0.45, 0.24), mm(0.85, 0.2)], 3, 62)
    im.convert("RGB").save(os.path.join(out, "manga.png"))
    # manga (frente): só dobras e punho, sem cotoveleira
    im = Image.new("RGBA", (S2, S2), CARDIGA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, int(S2 * 0.82), S2, S2], fill=CARDIGA_ESC + (255,)); canelado(d, mm, 0.82, 1.0, 9, 63)
    risco(d, [mm(0.1, 0.5), mm(0.45, 0.55), mm(0.85, 0.5)], 3, 64)
    im.convert("RGB").save(os.path.join(out, "manga_frente.png"))
    # calça social: vinco, bolso, barra
    im = Image.new("RGBA", (S2, S2), CALCA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [mm(0.5, 0.0), mm(0.5, 0.9)], 3, 70)
    risco(d, [mm(0.12, 0.05), mm(0.3, 0.3)], 3, 71)
    risco(d, [mm(0.0, 0.93), mm(1.0, 0.92)], 4, 72)
    im.convert("RGB").save(os.path.join(out, "calca.png"))
    im = Image.new("RGBA", (S2, S2), CALCA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m2(0.5, 0.0), m2(0.5, 1.0)], 3, 73)
    im.convert("RGB").save(os.path.join(out, "calca_lado.png"))
    print("ok tobias", out)


gerar()
