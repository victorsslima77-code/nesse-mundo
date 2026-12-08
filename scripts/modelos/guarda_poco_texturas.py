"""Texturas do uniforme do GUARDA DO POÇO (Pillow), traços à mão pintados no miolo da face (sem decalques).
Farda cinza-azulada: abotoamento, dois bolsos com lapela, distintivo de latão, tarja "GUARDA" no peito e "GUARDA" grande nas costas,
platinas, punhos e calça mais escura com faixa lateral. Gera biblioteca/texturas/guarda_poco/*.png"""
import os, math
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TINTA = (22, 24, 30, 190)
FARDA = (104, 124, 146)
FARDA_ESC = (78, 96, 118)
CALCA = (66, 80, 100)
LATAO = (214, 168, 64)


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


def fonte(t):
    for p in [r"C:\Windows\Fonts\arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, t)
    return ImageFont.load_default()


def texto(d, s, x0, y0, x1, y1, cor):
    f = fonte(int((y1 - y0) * 0.7)); tw = d.textlength(s, font=f)
    while tw > (x1 - x0) * 0.9:
        f = fonte(f.size - 2); tw = d.textlength(s, font=f)
    d.text(((x0 + x1 - tw) / 2, y0 + (y1 - y0) * 0.1), s, font=f, fill=cor)


def bolso(d, m, x0, x1, y0, y1, seed):
    d.rectangle([*m(x0, y0), *m(x1, y0 + 0.07)], fill=FARDA_ESC + (255,))
    risco(d, [m(x0, y0), m(x0, y1), m(x1, y1), m(x1, y0), m(x0, y0)], 4, seed)
    risco(d, [m(x0, y0 + 0.07), m(x1, y0 + 0.07)], 3, seed + 1)
    cx, cy = m((x0 + x1) / 2, y0 + 0.05); d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(60, 70, 84, 255))


def guarda():
    out = os.path.join(ROOT, "biblioteca", "texturas", "guarda_poco"); os.makedirs(out, exist_ok=True)
    S = 1024; m = M(S)
    # frente
    im = Image.new("RGBA", (S, S), FARDA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    d.polygon([m(0.3, 0.0), m(0.5, 0.16), m(0.7, 0.0)], fill=FARDA_ESC + (255,))          # gola em V
    risco(d, [m(0.3, 0.0), m(0.5, 0.16), m(0.7, 0.0)], 5, 3)
    risco(d, [m(0.5, 0.16), m(0.5, 0.98)], 5, 4)                                         # abotoamento
    for k in range(5):
        cx, cy = m(0.53, 0.26 + k * 0.15); d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(60, 70, 84, 255))
    bolso(d, m, 0.08, 0.38, 0.24, 0.5, 10)
    bolso(d, m, 0.62, 0.92, 0.24, 0.5, 12)
    # distintivo de latão (escudo) no peito esquerdo do personagem (lado direito da imagem)
    cx, cy = m(0.77, 0.14); r = 34
    d.polygon([(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r * 0.2), (cx, cy + r * 1.2), (cx - r, cy + r * 0.2)],
              fill=LATAO + (255,), outline=(120, 86, 24, 255))
    d.ellipse([cx - 12, cy - 14, cx + 12, cy + 10], outline=(120, 86, 24, 255), width=4)
    # tarja "GUARDA" sobre o bolso direito do personagem
    x0, y0 = m(0.07, 0.1); x1, y1 = m(0.39, 0.2)
    d.rounded_rectangle([x0, y0, x1, y1], 8, fill=(36, 44, 58, 255))
    texto(d, "GUARDA", x0, y0, x1, y1, (232, 226, 206, 255))
    risco(d, [m(0.04, 0.92), m(0.96, 0.92)], 3, 20)                                       # costura da cintura
    im.convert("RGB").save(os.path.join(out, "frente.png"))
    # costas
    im = Image.new("RGBA", (S, S), FARDA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m(0.04, 0.12), m(0.96, 0.12)], 3, 21)
    x0, y0 = m(0.05, 0.3); x1, y1 = m(0.95, 0.5)
    texto(d, "GUARDA", x0, y0, x1, y1, (36, 44, 58, 255))
    risco(d, [m(0.5, 0.6), m(0.5, 0.9)], 3, 22); risco(d, [m(0.04, 0.92), m(0.96, 0.92)], 3, 23)
    im.convert("RGB").save(os.path.join(out, "costas.png"))
    S2 = 512; m2 = M(S2); mm = M(S2, 0.2, 0.6)
    # lado
    im = Image.new("RGBA", (S2, S2), FARDA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [m2(0.5, 0.05), m2(0.5, 0.95)], 3, 24); im.convert("RGB").save(os.path.join(out, "lado.png"))
    # manga: platina no alto, emblema circular, punho escuro
    im = Image.new("RGBA", (S2, S2), FARDA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, 0, S2, int(S2 * 0.1)], fill=FARDA_ESC + (255,)); risco(d, [mm(0.0, -0.03), mm(1.0, -0.02)], 3, 25)
    cx, cy = mm(0.5, 0.18); d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], fill=(36, 44, 58, 255), outline=LATAO + (255,), width=5)
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(200, 80, 30, 255))             # o núcleo, símbolo do poço
    d.rectangle([0, int(S2 * 0.82), S2, S2], fill=FARDA_ESC + (255,))
    risco(d, [mm(0.0, 0.92), mm(1.0, 0.93)], 4, 26); risco(d, [mm(0.1, 0.55), mm(0.45, 0.6), mm(0.85, 0.55)], 3, 27)
    im.convert("RGB").save(os.path.join(out, "manga.png"))
    # calça: faixa lateral clara, bolso, barra
    im = Image.new("RGBA", (S2, S2), CALCA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    risco(d, [mm(0.5, 0.0), mm(0.5, 0.85)], 3, 28)
    risco(d, [mm(0.15, 0.15), mm(0.15, 0.38), mm(0.45, 0.38), mm(0.45, 0.15)], 3, 29)
    risco(d, [mm(0.0, 0.92), mm(1.0, 0.91)], 4, 30)
    im.convert("RGB").save(os.path.join(out, "calca.png"))
    im = Image.new("RGBA", (S2, S2), CALCA + (255,)); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([int(S2 * 0.44), 0, int(S2 * 0.56), S2], fill=(150, 160, 172, 255))
    risco(d, [m2(0.42, 0.0), m2(0.42, 1.0)], 3, 31); risco(d, [m2(0.58, 0.0), m2(0.58, 1.0)], 3, 32)
    im.convert("RGB").save(os.path.join(out, "calca_lado.png"))
    print("ok guarda_poco")


guarda()
