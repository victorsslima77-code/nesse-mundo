"""Texturas da roupa do PREFEITO (Pillow): terno escuro com camisa branca, gravata vermelha,
faixa diagonal verde-dourada e tracos a mao pintados no miolo da face (sem decalques soltos).
Gera biblioteca/texturas/prefeito/*.png"""
import os, math, random
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "biblioteca", "texturas", "prefeito")
os.makedirs(OUT, exist_ok=True)

TERNO = (34, 40, 58)
TERNO_ESCURO = (24, 29, 44)
CAMISA = (232, 232, 228)
GRAVATA = (176, 34, 42)
FAIXA_VERDE = (34, 124, 66)
FAIXA_OURO = (212, 170, 52)
TINTA = (18, 20, 30, 185)


def risco(d, pts, w=4, seed=1, cor=TINTA):
    for passada in range(2):
        q = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
            for i in range(n):
                t = i / n
                x = x0 + (x1 - x0) * t
                y = y0 + (y1 - y0) * t
                j = 2.0 * math.sin(t * 7 + seed + passada) + 1.2 * math.sin(t * 17 + seed * 2)
                q.append((x + j * 0.55, y + j * 0.55))
        q.append(pts[-1])
        for i in range(len(q) - 1):
            k = i / max(1, len(q) - 1)
            ww = max(1, w * (0.55 + 0.45 * math.sin(math.pi * k)))
            d.line([q[i], q[i + 1]], fill=cor, width=int(round(ww)))


def frente(S=1024):
    im = Image.new("RGBA", (S, S), TERNO + (255,))
    d = ImageDraw.Draw(im, "RGBA")
    m = lambda x, y: (S * (0.14 + 0.72 * x), S * (0.14 + 0.72 * y))

    # Camisa branca em V no centro-topo
    d.polygon([m(0.32, 0.0), m(0.68, 0.0), m(0.5, 0.44)], fill=CAMISA + (255,))
    # Gravata vermelha
    d.polygon([m(0.45, 0.02), m(0.55, 0.02), m(0.53, 0.12), m(0.47, 0.12)], fill=GRAVATA + (255,))
    d.polygon([m(0.47, 0.12), m(0.53, 0.12), m(0.55, 0.36), m(0.5, 0.44), m(0.45, 0.36)], fill=GRAVATA + (255,))

    # Lapelas do terno
    d.polygon([m(0.24, 0.0), m(0.32, 0.0), m(0.5, 0.44), m(0.36, 0.36), m(0.26, 0.22)], fill=TERNO_ESCURO + (255,))
    d.polygon([m(0.76, 0.0), m(0.68, 0.0), m(0.5, 0.44), m(0.64, 0.36), m(0.74, 0.22)], fill=TERNO_ESCURO + (255,))
    risco(d, [m(0.32, 0.0), m(0.5, 0.44), m(0.68, 0.0)], 5, 2)
    risco(d, [m(0.24, 0.0), m(0.26, 0.22), m(0.36, 0.36), m(0.5, 0.44)], 4, 3)
    risco(d, [m(0.76, 0.0), m(0.74, 0.22), m(0.64, 0.36), m(0.5, 0.44)], 4, 4)

    # Fechamento central + botoes dourados
    risco(d, [m(0.5, 0.44), m(0.5, 0.98)], 5, 5)
    for ky in (0.54, 0.72):
        cx, cy = m(0.55, ky)
        d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=FAIXA_OURO + (255,), outline=TINTA, width=3)

    # Bolso do peito com lenco vermelho
    d.polygon([m(0.64, 0.22), m(0.72, 0.15), m(0.80, 0.22)], fill=GRAVATA + (255,))
    risco(d, [m(0.62, 0.22), m(0.82, 0.22)], 4, 6)

    # Bolsos inferiores
    risco(d, [m(0.10, 0.72), m(0.36, 0.72)], 4, 7)
    risco(d, [m(0.64, 0.72), m(0.90, 0.72)], 4, 8)

    # Faixa diagonal de prefeito (verde + bordas douradas + medalhao)
    d.polygon([m(0.06, 0.02), m(0.24, 0.02), m(0.94, 0.84), m(0.94, 0.98), m(0.78, 0.98), m(0.06, 0.16)], fill=FAIXA_VERDE + (255,))
    risco(d, [m(0.06, 0.02), m(0.94, 0.98)], 10, 10, cor=FAIXA_OURO + (255,))
    risco(d, [m(0.22, 0.02), m(0.94, 0.86)], 10, 11, cor=FAIXA_OURO + (255,))
    risco(d, [m(0.06, 0.16), m(0.78, 0.98)], 10, 12, cor=FAIXA_OURO + (255,))
    # Medalhao dourado no peito da faixa
    mx, my = m(0.38, 0.40)
    d.ellipse([mx - 34, my - 34, mx + 34, my + 34], fill=FAIXA_OURO + (255,), outline=TINTA, width=4)
    d.ellipse([mx - 20, my - 20, mx + 20, my + 20], fill=FAIXA_VERDE + (255,), outline=TINTA, width=3)
    return im


def costas(S=1024):
    im = Image.new("RGBA", (S, S), TERNO + (255,))
    d = ImageDraw.Draw(im, "RGBA")
    m = lambda x, y: (S * (0.14 + 0.72 * x), S * (0.14 + 0.72 * y))
    # Costura central do paleto + faixa cruzando atras
    d.polygon([m(0.76, 0.02), m(0.94, 0.02), m(0.94, 0.16), m(0.22, 0.98), m(0.06, 0.98), m(0.06, 0.84)], fill=FAIXA_VERDE + (255,))
    risco(d, [m(0.78, 0.02), m(0.06, 0.86)], 10, 15, cor=FAIXA_OURO + (255,))
    risco(d, [m(0.94, 0.16), m(0.22, 0.98)], 10, 16, cor=FAIXA_OURO + (255,))
    risco(d, [m(0.5, 0.08), m(0.5, 0.92)], 4, 17)
    risco(d, [m(0.15, 0.16), m(0.85, 0.16)], 3, 18)
    return im


def lado(S=512):
    im = Image.new("RGBA", (S, S), TERNO + (255,))
    d = ImageDraw.Draw(im, "RGBA")
    m = lambda x, y: (S * (0.14 + 0.72 * x), S * (0.14 + 0.72 * y))
    risco(d, [m(0.5, 0.08), m(0.5, 0.92)], 3, 19)
    return im


def manga(S=512):
    im = Image.new("RGBA", (S, S), TERNO + (255,))
    d = ImageDraw.Draw(im, "RGBA")
    m = lambda x, y: (S * (0.12 + 0.76 * x), S * (0.14 + 0.72 * y))
    # Punho branco na ponta + abotoadura dourada
    y_punho = int(S * 0.82)
    d.rectangle([0, y_punho, S, S], fill=CAMISA + (255,))
    risco(d, [m(0.0, 0.84), m(1.0, 0.84)], 4, 21)
    risco(d, [m(0.2, 0.48), m(0.5, 0.52), m(0.8, 0.47)], 3, 22)
    cx, cy = m(0.72, 0.92)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=FAIXA_OURO + (255,), outline=TINTA, width=2)
    return im


def calca(S=512):
    im = Image.new("RGBA", (S, S), TERNO_ESCURO + (255,))
    d = ImageDraw.Draw(im, "RGBA")
    m = lambda x, y: (S * (0.12 + 0.76 * x), S * (0.14 + 0.72 * y))
    risco(d, [m(0.5, 0.04), m(0.5, 0.94)], 3, 31)
    risco(d, [m(0.2, 0.52), m(0.8, 0.55)], 3, 32)
    risco(d, [m(0.0, 0.94), m(1.0, 0.94)], 4, 33)
    return im


for nome, f in (("frente", frente), ("costas", costas), ("lado", lado), ("manga", manga), ("calca", calca)):
    f().convert("RGB").save(os.path.join(OUT, nome + ".png"))
    print("ok", nome)
