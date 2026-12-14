"""Texturas pintadas do episódio do submarino (Pillow). Gera biblioteca/texturas/submarino/*.png:
- capitao_{frente,costas,lado,manga,calca,calca_lado}.png: farda branca com botões e dragonas douradas, calça azul-marinho com faixa;
- mar_escotilha.png: mar escuro visto pelas escotilhas (degradê azul, raios de luz, partículas);
- faixa_aviso.png: listras amarelo/preto de aviso;
- correia.png: correia da esteira (borracha com travessas)."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "biblioteca", "texturas", "submarino"); os.makedirs(OUT, exist_ok=True)
BRANCO, BRANCO2 = (236, 234, 226), (214, 212, 204)
MARINHO, OURO = (28, 36, 64), (214, 168, 52)
TINTA = (30, 30, 40, 175)
S = 1024
def risco(d, pts, w=4, seed=1, cor=TINTA):
    for p in range(2):
        q = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
            for i in range(n):
                t = i / n; j = 2.0 * math.sin(t * 7 + seed + p) + 1.2 * math.sin(t * 17 + seed * 2)
                q.append((x0 + (x1 - x0) * t + j * .55, y0 + (y1 - y0) * t + j * .55))
        q.append(pts[-1])
        for i in range(len(q) - 1):
            k = i / max(1, len(q) - 1); d.line([q[i], q[i + 1]], fill=cor, width=int(round(max(1, w * (.55 + .45 * math.sin(math.pi * k))))))
def m(x, y, a=0.72): return (S * ((1 - a) / 2 + a * x), S * ((1 - a) / 2 + a * y))
def botao(d, c, r=16):
    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=OURO + (255,), outline=TINTA, width=3)
def frente():
    im = Image.new("RGBA", (S, S), BRANCO + (255,)); d = ImageDraw.Draw(im, "RGBA")
    d.polygon([m(.38, 0), m(.62, 0), m(.5, .16)], fill=MARINHO + (255,))       # gola alta escura
    risco(d, [m(.38, 0), m(.5, .16), m(.62, 0)], 5, 2)
    risco(d, [m(.5, .16), m(.5, 1)], 5, 3)                                      # abotoamento
    for k in range(5): botao(d, m(.42, .26 + k * .16)); botao(d, m(.58, .26 + k * .16))
    for k in range(3): d.rectangle([*m(.12, .2 + k * .05), *m(.32, .235 + k * .05)], fill=[(180, 40, 40), (40, 110, 170), OURO][k] + (255,), outline=TINTA)  # condecorações
    risco(d, [m(.68, .3), m(.88, .3)], 4, 4); risco(d, [m(.08, .78), m(.3, .78)], 4, 5); risco(d, [m(.7, .78), m(.92, .78)], 4, 6)
    return im
def costas():
    im = Image.new("RGBA", (S, S), BRANCO + (255,)); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([*m(.34, 0), *m(.66, .07)], fill=MARINHO + (255,)); risco(d, [m(.5, .1), m(.5, .85)], 3, 8)
    risco(d, [m(.2, .4), m(.3, .5)], 3, 9); risco(d, [m(.8, .4), m(.7, .5)], 3, 10)
    return im
def lado():
    im = Image.new("RGBA", (S, S), BRANCO2 + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m(.5, .05), m(.5, .85)], 3, 11)
    return im
def manga():
    im = Image.new("RGBA", (S, S), BRANCO + (255,)); d = ImageDraw.Draw(im, "RGBA")
    for k in range(3): d.rectangle([*m(0, .7 + k * .09), *m(1, .75 + k * .09)], fill=OURO + (255,))  # galões do punho (dragona é peça 3D)
    risco(d, [m(.2, .45), m(.5, .5), m(.8, .45)], 3, 12)
    return im
def calca(lat=False):
    im = Image.new("RGBA", (S, S), MARINHO + (255,)); d = ImageDraw.Draw(im, "RGBA")
    if lat: d.rectangle([*m(.44, 0), *m(.56, 1)], fill=OURO + (255,))
    else: risco(d, [m(.5, 0), m(.5, .6)], 3, 13, (200, 200, 220, 120)); risco(d, [m(.25, .55), m(.75, .55)], 3, 14, (200, 200, 220, 110))
    return im
for n, f in [("frente", frente), ("costas", costas), ("lado", lado), ("manga", manga)]:
    f().save(os.path.join(OUT, f"capitao_{n}.png"))
calca().save(os.path.join(OUT, "capitao_calca.png")); calca(True).save(os.path.join(OUT, "capitao_calca_lado.png"))
# mar visto pelas escotilhas (equirretangular simples: v = altura)
W, H = 2048, 512; rnd = random.Random(4)
im = Image.new("RGB", (W, H)); px = im.load()
for y in range(H):
    t = y / (H - 1)
    c = (int(4 + 22 * (1 - t) ** 2), int(18 + 70 * (1 - t) ** 1.6), int(38 + 105 * (1 - t) ** 1.3))
    for x in range(W): px[x, y] = c
ray = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(ray)
for k in range(26):
    x = rnd.uniform(0, W); w = rnd.uniform(20, 90); s = rnd.uniform(-0.25, 0.25)
    dr.polygon([(x, 0), (x + w, 0), (x + w + s * H + 60, H * .8), (x + s * H - 60, H * .8)], fill=int(rnd.uniform(18, 45)))
ray = ray.filter(ImageFilter.GaussianBlur(22))
im = Image.composite(Image.new("RGB", (W, H), (120, 200, 230)), im, ray)
d = ImageDraw.Draw(im)
for k in range(900):
    x, y = rnd.uniform(0, W), rnd.uniform(0, H); r = rnd.uniform(.6, 2.2); a = int(rnd.uniform(60, 160))
    d.ellipse([x - r, y - r, x + r, y + r], fill=(a, a + 30, a + 50))
im.save(os.path.join(OUT, "mar_escotilha.png"))
# listras de aviso
im = Image.new("RGB", (512, 512), (240, 190, 20)); d = ImageDraw.Draw(im)
for k in range(-4, 8): d.polygon([(k * 128, 0), (k * 128 + 64, 0), (k * 128 + 64 + 512, 512), (k * 128 + 512, 512)], fill=(25, 25, 25))
im.save(os.path.join(OUT, "faixa_aviso.png"))
# correia da esteira
im = Image.new("RGB", (256, 1024), (38, 36, 34)); d = ImageDraw.Draw(im)
for k in range(16): d.rectangle([0, k * 64, 256, k * 64 + 12], fill=(62, 58, 54)); d.line([0, k * 64 + 13, 256, k * 64 + 13], fill=(20, 20, 20), width=2)
im.save(os.path.join(OUT, "correia.png"))
print("texturas:", sorted(os.listdir(OUT)))
