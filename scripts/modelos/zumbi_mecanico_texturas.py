"""Texturas da roupa do ZUMBI e do MECANICO (Pillow), com traços à mão pintados no miolo da face (sem decalques).
Zumbi: camisa e calça em tons neutros claros (o three.js tinge pela cor do material para variar a horda), rasgos, costuras e manchas de terra.
Mecânico: macacão azul com zíper, bolsos, crachá "BENTO", manchas de graxa; luvas de couro.
Gera biblioteca/texturas/zumbi/*.png e biblioteca/texturas/mecanico/*.png"""
import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TINTA = (22, 20, 18, 190)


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


def mancha(im, cx, cy, r, cor, seed, alfa=110):
    """mancha grande e irregular (graxa/terra), borda suave: variação em manchas, nunca granulado"""
    rnd = random.Random(seed)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(7):
        ox, oy = rnd.uniform(-r, r) * 0.6, rnd.uniform(-r, r) * 0.6
        rr = r * rnd.uniform(0.35, 0.7)
        d.ellipse([cx + ox - rr, cy + oy - rr * 0.8, cx + ox + rr, cy + oy + rr * 0.8], fill=cor + (alfa,))
    lay = lay.filter(ImageFilter.GaussianBlur(r * 0.18))
    im.alpha_composite(lay)


def rasgo(d, cx, cy, s, seed, fundo):
    """rasgo em zigue-zague mostrando a pele/escuro por baixo"""
    rnd = random.Random(seed)
    pts = []
    for i in range(9):
        a = math.tau * i / 9
        r = s * (0.55 if i % 2 else 1.0) * rnd.uniform(0.8, 1.2)
        pts.append((cx + r * math.cos(a), cy + r * 0.6 * math.sin(a)))
    d.polygon(pts, fill=fundo)
    risco(d, pts + [pts[0]], 3, seed)


def M(S, mx=0.14, mw=0.72):
    return lambda x, y: (S * (mx + mw * x), S * (0.14 + 0.72 * y))


# ------------------------- ZUMBI -------------------------
CAMISA = (214, 210, 200)
CALCA = (188, 186, 182)
ESCURO = (52, 58, 48, 255)


def zumbi():
    out = os.path.join(ROOT, "biblioteca", "texturas", "zumbi"); os.makedirs(out, exist_ok=True)
    S = 1024
    # frente: gola rasgada, botões faltando, rasgo na barriga, manchas de terra
    im = Image.new("RGBA", (S, S), CAMISA + (255,)); d = ImageDraw.Draw(im, "RGBA"); m = M(S)
    mancha(im, *m(0.3, 0.75), 140, (120, 110, 88), 3); mancha(im, *m(0.72, 0.3), 110, (110, 104, 86), 4)
    d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m(0.32, 0.0), m(0.5, 0.22), m(0.68, 0.0)], 5, 2)        # gola em V
    risco(d, [m(0.5, 0.22), m(0.49, 0.62), m(0.53, 0.98)], 4, 3)      # abotoamento torto
    for k, ky in enumerate((0.34, 0.5)):
        cx, cy = m(0.56, ky); d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], outline=TINTA, width=3)
    rasgo(d, *m(0.66, 0.66), 70, 5, ESCURO)
    rasgo(d, *m(0.24, 0.36), 46, 6, ESCURO)
    risco(d, [m(0.1, 0.9), m(0.2, 0.84), m(0.3, 0.92), m(0.42, 0.85)], 3, 7)   # barra esfiapada
    risco(d, [m(0.62, 0.88), m(0.74, 0.94), m(0.86, 0.86)], 3, 8)
    im.convert("RGB").save(os.path.join(out, "frente.png"))
    # costas
    im = Image.new("RGBA", (S, S), CAMISA + (255,)); mancha(im, *m(0.5, 0.5), 170, (118, 108, 86), 9)
    d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m(0.15, 0.06), m(0.5, 0.12), m(0.85, 0.06)], 4, 10)
    rasgo(d, *m(0.4, 0.62), 60, 11, ESCURO)
    risco(d, [m(0.2, 0.34), m(0.35, 0.4)], 3, 12); risco(d, [m(0.62, 0.3), m(0.8, 0.38)], 3, 13)
    im.convert("RGB").save(os.path.join(out, "costas.png"))
    # lado e manga
    S2 = 512; m2 = M(S2)
    im = Image.new("RGBA", (S2, S2), CAMISA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m2(0.5, 0.05), m2(0.5, 0.95)], 3, 14); rasgo(d, *m2(0.5, 0.7), 34, 15, ESCURO)
    im.convert("RGB").save(os.path.join(out, "lado.png"))
    im = Image.new("RGBA", (S2, S2), CAMISA + (255,)); mancha(im, *m2(0.4, 0.4), 90, (116, 108, 88), 16)
    d = ImageDraw.Draw(im, "RGBA"); mm = M(S2, 0.2, 0.6)
    risco(d, [mm(0.0, 0.45), mm(0.3, 0.52), mm(0.6, 0.44), mm(1.0, 0.5)], 3, 17)   # dobra do cotovelo
    risco(d, [mm(0.0, 0.82), mm(0.2, 0.9), mm(0.45, 0.8), mm(0.7, 0.92), mm(1.0, 0.84)], 3, 18)  # punho esfiapado
    im.convert("RGB").save(os.path.join(out, "manga.png"))
    # calça: joelho rasgado, costura, barra
    im = Image.new("RGBA", (S2, S2), CALCA + (255,)); mancha(im, *m2(0.5, 0.85), 100, (110, 98, 78), 19, 140)
    d = ImageDraw.Draw(im, "RGBA"); mm = M(S2, 0.2, 0.6)
    risco(d, [mm(0.5, 0.0), mm(0.5, 0.95)], 3, 20)
    rasgo(d, *mm(0.5, 0.5), 52, 21, ESCURO)
    risco(d, [mm(0.0, 0.96), mm(0.3, 0.9), mm(0.6, 0.98), mm(1.0, 0.92)], 3, 22)
    im.convert("RGB").save(os.path.join(out, "calca.png"))
    print("ok zumbi")


# ------------------------- MECÂNICO -------------------------
AZUL = (44, 74, 120)
AZUL_ESC = (32, 54, 92)
GRAXA = (20, 22, 26)


def fonte(t):
    for p in [r"C:\Windows\Fonts\arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, t)
    return ImageFont.load_default()


def mecanico():
    out = os.path.join(ROOT, "biblioteca", "texturas", "mecanico"); os.makedirs(out, exist_ok=True)
    S = 1024; m = M(S)
    im = Image.new("RGBA", (S, S), AZUL + (255,))
    mancha(im, *m(0.25, 0.8), 120, GRAXA, 31, 120); mancha(im, *m(0.8, 0.55), 70, GRAXA, 32, 100)
    d = ImageDraw.Draw(im, "RGBA")
    # gola de camisa + zíper central
    d.polygon([m(0.3, 0.0), m(0.5, 0.14), m(0.7, 0.0)], fill=AZUL_ESC + (255,))
    risco(d, [m(0.3, 0.0), m(0.5, 0.14), m(0.7, 0.0)], 5, 33)
    risco(d, [m(0.5, 0.14), m(0.5, 0.98)], 6, 34)
    for k in range(10):
        y = 0.18 + k * 0.08; risco(d, [m(0.48, y), m(0.52, y)], 3, 35 + k)
    cx, cy = m(0.5, 0.17); d.rectangle([cx - 10, cy - 4, cx + 10, cy + 22], fill=(190, 190, 186, 255), outline=TINTA, width=2)
    # bolso do peito com caneta + crachá BENTO bordado
    risco(d, [m(0.62, 0.22), m(0.62, 0.44), m(0.86, 0.44), m(0.86, 0.22), m(0.62, 0.22)], 4, 46)
    risco(d, [m(0.62, 0.28), m(0.86, 0.28)], 3, 47)
    d.rectangle([*m(0.66, 0.15), *m(0.69, 0.27)], fill=(200, 40, 30, 255))
    x0, y0 = m(0.12, 0.2); x1, y1 = m(0.42, 0.32)
    d.rounded_rectangle([x0, y0, x1, y1], 12, fill=(236, 230, 214, 255), outline=(170, 40, 30, 255), width=5)
    f = fonte(int((y1 - y0) * 0.62)); tw = d.textlength("BENTO", font=f)
    d.text(((x0 + x1 - tw) / 2, y0 + (y1 - y0) * 0.14), "BENTO", font=f, fill=(170, 40, 30, 255))
    # bolsos da barriga
    risco(d, [m(0.1, 0.62), m(0.36, 0.6)], 4, 48); risco(d, [m(0.64, 0.6), m(0.9, 0.62)], 4, 49)
    risco(d, [m(0.08, 0.92), m(0.92, 0.92)], 3, 50)   # costura da cintura
    im.convert("RGB").save(os.path.join(out, "frente.png"))
    # costas: costura em canga + mancha
    im = Image.new("RGBA", (S, S), AZUL + (255,)); mancha(im, *m(0.6, 0.7), 110, GRAXA, 51, 90)
    d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m(0.04, 0.26), m(0.5, 0.32), m(0.96, 0.26)], 4, 52); risco(d, [m(0.5, 0.32), m(0.5, 0.95)], 3, 53)
    risco(d, [m(0.08, 0.92), m(0.92, 0.92)], 3, 54)
    im.convert("RGB").save(os.path.join(out, "costas.png"))
    S2 = 512; m2 = M(S2); mm = M(S2, 0.2, 0.6)
    im = Image.new("RGBA", (S2, S2), AZUL + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m2(0.5, 0.05), m2(0.5, 0.95)], 3, 55); im.convert("RGB").save(os.path.join(out, "lado.png"))
    # manga arregaçada: dobra larga perto do punho
    im = Image.new("RGBA", (S2, S2), AZUL + (255,)); mancha(im, *mm(0.5, 0.6), 60, GRAXA, 56, 100)
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, int(S2 * 0.72), S2, int(S2 * 0.86)], fill=AZUL_ESC + (255,))
    risco(d, [mm(0.0, 0.83), mm(1.0, 0.84)], 4, 57); risco(d, [mm(0.0, 0.99), mm(1.0, 0.98)], 3, 58)
    risco(d, [mm(0.1, 0.4), mm(0.45, 0.46), mm(0.85, 0.4)], 3, 59)
    im.convert("RGB").save(os.path.join(out, "manga.png"))
    # perna do macacão: joelheira de graxa, bolso lateral, barra dobrada
    im = Image.new("RGBA", (S2, S2), AZUL + (255,)); mancha(im, *mm(0.5, 0.5), 80, GRAXA, 60, 130)
    d = ImageDraw.Draw(im, "RGBA")
    risco(d, [mm(0.5, 0.0), mm(0.5, 0.8)], 3, 61)
    risco(d, [mm(0.15, 0.2), mm(0.15, 0.4), mm(0.45, 0.4), mm(0.45, 0.2)], 3, 62)
    d.rectangle([0, int(S2 * 0.86), S2, S2], fill=AZUL_ESC + (255,)); risco(d, [mm(0.0, 0.88), mm(1.0, 0.87)], 4, 63)
    im.convert("RGB").save(os.path.join(out, "calca.png"))
    print("ok mecanico")


zumbi(); mecanico()
