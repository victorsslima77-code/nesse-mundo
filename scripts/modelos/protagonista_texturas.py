"""Texturas desenhadas à mão do protagonista (rosto + roupa). Python comum com Pillow.
Uso: python3 scripts/rascunho/protagonista_texturas.py --saida biblioteca/texturas/protagonista
Gera: marcas.png (curativo, camada fixa do rosto; as expressões vêm do kit biblioteca/rosto) e atlas 3x2 da roupa:
tronco.png, manga.png, perna.png (faces na ordem +X, -X, +Y / -Y, +Z, -Z; frente = -Y)."""
import math, os, random, argparse
from PIL import Image, ImageDraw

SS = 2  # supersampling
INK = (34, 24, 20, 255)


# ---------------- traçador "à mão" ----------------
def resample(pts, step=4.0):
    out = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(d / step))
        for i in range(1, n + 1):
            t = i / n
            out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    return out


def sketch(dr, pts, w, seed, col=INK, amp=2.5, passes=2, taper=True, closed=False):
    rnd = random.Random(seed)
    if closed:
        pts = list(pts) + [pts[0]]
    STEP = 1.5
    P = resample([(x * SS, y * SS) for x, y in pts], STEP * SS)
    n = len(P)
    for p in range(passes):
        ph1, ph2 = rnd.uniform(0, 6.28), rnd.uniform(0, 6.28)
        f1, f2 = rnd.uniform(0.018, 0.03), rnd.uniform(0.05, 0.08)
        ww = w * (1.0 if p == 0 else 0.55) * SS
        a = amp * SS * (1.0 if p == 0 else 1.3)
        for i in range(n):
            x, y = P[i]
            j0, j1 = max(0, i - 1), min(n - 1, i + 1)
            dx, dy = P[j1][0] - P[j0][0], P[j1][1] - P[j0][1]
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            s = i * STEP   # comprimento do traço em px
            off = a * (0.6 * math.sin(s * f1 + ph1) + 0.4 * math.sin(s * f2 + ph2))
            t = i / max(1, n - 1)
            k = 1.0
            if taper and not closed:
                k = min(1.0, 0.25 + 3.0 * min(t, 1 - t))
            k *= 0.85 + 0.15 * math.sin(s * 0.02 + ph2)
            r = max(0.6, ww * k / 2)
            cx, cy = x + nx * off, y + ny * off
            dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)


def poly(dr, pts, col):
    dr.polygon([(x * SS, y * SS) for x, y in pts], fill=col)


def ell(cx, cy, rx, ry, a0=0, a1=360, n=48):
    return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
            for a in [a0 + (a1 - a0) * i / n for i in range(n + 1)]]


def bez(p0, p1, p2, n=30):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]


def canvas(w, h, bg=(0, 0, 0, 0)):
    im = Image.new("RGBA", (w * SS, h * SS), bg)
    return im, ImageDraw.Draw(im)


def finish(im, w, h):
    return im.resize((w, h), Image.LANCZOS)


# ---------------- rosto ----------------
W, H = 1024, 520
CX = 512
EX = 128          # distância do olho ao centro
EY = 262          # altura dos olhos
WHITE = (250, 248, 242, 255)
PUP = (28, 22, 20, 255)
RED = (205, 40, 35, 255)
BLUE = (90, 170, 235, 235)
BLUSH = (226, 120, 100, 120)


def curativo(dr, seed):
    # curativo na bochecha direita do personagem (lado esquerdo da imagem)
    cx, cy, ang = CX - 205, 352, math.radians(-18)
    def R(x, y):
        return (cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang))
    pts = [R(-46, -15), R(46, -15), R(46, 15), R(-46, 15)]
    poly(dr, pts, (238, 205, 160, 255))
    poly(dr, [R(-14, -15), R(14, -15), R(14, 15), R(-14, 15)], (222, 186, 140, 255))
    sketch(dr, pts, 4, seed + 1, amp=1.2, closed=True)
    sketch(dr, [R(-14, -14), R(-14, 14)], 2.5, seed + 2, amp=0.8)
    sketch(dr, [R(14, -14), R(14, 14)], 2.5, seed + 3, amp=0.8)


def cicatriz(dr, seed):
    # risquinho de cicatriz cortando a sobrancelha esquerda do personagem (lado direito da imagem)
    x = CX + EX + 30
    sketch(dr, [(x - 10, 150), (x + 8, 205)], 5, seed, col=(150, 85, 70, 255), amp=1)


def olho_durao(dr, cx, seed, lado, olhar=14):
    # olho semicerrado: pálpebra reta e inclinada para o centro
    rx, ry = 60, 46
    pts = ell(cx, EY, rx, ry, 0, 360)
    tilt = 16 * lado            # canto interno mais baixo
    lid = lambda x: EY - 6 + tilt * (x - cx) / rx * 0.5
    clip = [(x, max(y, lid(x))) for x, y in pts]
    poly(dr, clip, WHITE)
    px = cx + olhar
    pp = [(x, max(y, lid(x))) for x, y in ell(px, EY + 12, 23, 29, 0, 360)]
    poly(dr, pp, PUP)
    dr.ellipse(((px + 6) * SS, (EY + 6) * SS, (px + 15) * SS, (EY + 15) * SS), fill=WHITE)
    sketch(dr, [(x, max(y, lid(x))) for x, y in ell(cx, EY, rx, ry, 0, 180)], 5, seed, amp=1.5)
    sketch(dr, [(cx - rx - 6, lid(cx - rx - 6)), (cx + rx + 6, lid(cx + rx + 6))], 9, seed + 1, amp=1.6)


def sobrancelha(dr, cx, seed, lado, alt=196, incl=22, grossa=20, zig=False):
    x0, x1 = cx - 70, cx + 70
    yi = alt + incl     # ponta interna (perto do centro) mais baixa
    ye = alt - incl * 0.4
    a = (x1, yi) if lado > 0 else (x0, yi)   # lado>0: olho à esquerda da imagem, interno = direita
    b = (x0, ye) if lado > 0 else (x1, ye)
    if zig:
        rnd = random.Random(seed)
        pts = []
        for i in range(7):
            t = i / 6
            x = b[0] + (a[0] - b[0]) * t
            y = b[1] + (a[1] - b[1]) * t + (9 if i % 2 else -9) + rnd.uniform(-3, 3)
            pts.append((x, y))
        for k, w in enumerate((30, 22, 14)):
            sketch(dr, pts, w, seed + 10 + k, amp=2.0)
    else:
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 8)
        sketch(dr, bez(b, mid, a), grossa, seed, amp=2.2)
        sketch(dr, bez(b, mid, a), grossa * 0.6, seed + 5, amp=2.6)


def base(seed):
    im, dr = canvas(W, H)
    return im, dr


def rosto_durao(seed=11):
    im, dr = base(seed)
    for lado, cx in ((1, CX - EX), (-1, CX + EX)):
        olho_durao(dr, cx, seed + lado * 3, lado)
        sobrancelha(dr, cx, seed + 20 + lado, lado, alt=200, incl=24, grossa=28)
    # boca: linha reta com canto puxado (meio sorriso de canto)
    sketch(dr, bez((CX - 58, 392), (CX + 5, 398), (CX + 52, 384)), 9, seed + 40, amp=1.6)
    sketch(dr, bez((CX + 46, 386), (CX + 62, 378), (CX + 66, 366)), 7, seed + 41, amp=1.2)
    cicatriz(dr, seed + 70)
    return finish(im, W, H)


def rosto_confiante(seed=21):
    im, dr = base(seed)
    for lado, cx in ((1, CX - EX), (-1, CX + EX)):
        olho_durao(dr, cx, seed + lado * 3, lado, olhar=0)
    sobrancelha(dr, CX - EX, seed + 21, 1, alt=196, incl=18, grossa=28)
    sobrancelha(dr, CX + EX, seed + 19, -1, alt=168, incl=-6, grossa=28)   # uma sobe: ar de deboche
    # sorriso torto mostrando dentes
    top = bez((CX - 70, 372), (CX + 10, 380), (CX + 80, 350))
    bot = bez((CX + 80, 350), (CX + 20, 430), (CX - 70, 372))
    poly(dr, top + bot, (120, 30, 30, 255))
    teeth = bez((CX - 62, 375), (CX + 10, 383), (CX + 74, 355)) + bez((CX + 74, 360), (CX + 15, 400), (CX - 62, 380))
    poly(dr, teeth, WHITE)
    sketch(dr, top + bot, 7, seed + 40, amp=1.5, closed=True)
    cicatriz(dr, seed + 70)
    return finish(im, W, H)


def rosto_bravo(seed=31):
    im, dr = base(seed)
    for lado, cx in ((1, CX - EX), (-1, CX + EX)):
        rx, ry = 42, 36
        lid = lambda x, cx=cx, lado=lado: EY - 4 + 26 * lado * (x - cx) / rx * 0.5
        pts = [(x, max(y, lid(x))) for x, y in ell(cx, EY + 4, rx, ry)]
        poly(dr, pts, WHITE)
        pp = [(x, max(y, lid(x))) for x, y in ell(cx, EY + 12, 11, 13)]
        poly(dr, pp, PUP)
        sketch(dr, pts, 5, seed + lado, amp=2.2, closed=True)
        sketch(dr, [(cx - rx - 8, lid(cx - rx - 8)), (cx + rx + 8, lid(cx + rx + 8))], 10, seed + 4 + lado, amp=2.5)
        sobrancelha(dr, cx, seed + 20 + lado, lado, alt=196, incl=34, zig=True)
    # rugas entre as sobrancelhas
    for i, dx in enumerate((-10, 10)):
        sketch(dr, [(CX + dx, 200), (CX + dx * 1.4, 238)], 5, seed + 50 + i, amp=1.5)
    # dentes cerrados, contorno desigual
    rnd = random.Random(seed)
    top = [(CX - 78, 368), (CX - 30, 362), (CX + 20, 366), (CX + 76, 360)]
    bot = [(CX + 80, 414), (CX + 30, 420), (CX - 25, 414), (CX - 82, 418)]
    poly(dr, top + bot, WHITE)
    sketch(dr, top + bot, 8, seed + 60, amp=2.5, closed=True)
    sketch(dr, [(CX - 80, 390 + rnd.uniform(-3, 3)), (CX - 20, 392), (CX + 30, 387), (CX + 78, 391)], 5, seed + 61, amp=2.5)
    for k, x in enumerate((-52, -24, 6, 34, 58)):
        xx = CX + x + rnd.uniform(-5, 5)
        sketch(dr, [(xx, 366), (xx + rnd.uniform(-6, 6), 416)], 4, seed + 62 + k, amp=1.2)
    # veia de raiva
    vx, vy = CX + 210, 150
    for k, (a, b) in enumerate((((-20, 0), (20, 0)), ((0, -20), (0, 20)))):
        sketch(dr, bez((vx + a[0], vy + a[1]), (vx + 8, vy - 8), (vx + b[0], vy + b[1])), 8, seed + 80 + k, col=RED, amp=2)
    # tensão na bochecha
    for k in range(3):
        sketch(dr, [(CX + 180 + k * 14, 330), (CX + 172 + k * 14, 362)], 4, seed + 90 + k, amp=1)
    return finish(im, W, H)


def rosto_espanto(seed=41):
    im, dr = base(seed)
    for lado, cx in ((1, CX - EX), (-1, CX + EX)):
        pts = ell(cx, EY - 6, 54, 61)
        poly(dr, pts, WHITE)
        dr.ellipse(((cx - 10) * SS, (EY - 4) * SS, (cx + 10) * SS, (EY + 16) * SS), fill=PUP)
        sketch(dr, pts, 6, seed + lado, amp=1.8, closed=True)
        x0, x1 = cx - 50, cx + 50
        sketch(dr, bez((x0, 160), (cx, 115), (x1, 160)), 16, seed + 10 + lado, amp=2)
    mouth = ell(CX, 400, 36, 46)
    poly(dr, mouth, (110, 25, 28, 255))
    poly(dr, ell(CX, 425, 22, 14, 180, 360), (230, 110, 110, 255))
    sketch(dr, mouth, 7, seed + 30, amp=1.6, closed=True)
    for k, (x, y, a) in enumerate(((CX - 250, 180, -1), (CX + 250, 180, 1), (CX - 230, 230, -1), (CX + 230, 230, 1))):
        sketch(dr, [(x, y), (x + a * 26, y - 16)], 6, seed + 40 + k, amp=1)
    return finish(im, W, H)


def rosto_medo(seed=51):
    im, dr = base(seed)
    for lado, cx in ((1, CX - EX), (-1, CX + EX)):
        pts = ell(cx, EY - 2, 46, 52)
        poly(dr, pts, WHITE)
        dr.ellipse(((cx - 6) * SS, (EY - 2) * SS, (cx + 6) * SS, (EY + 10) * SS), fill=PUP)
        sketch(dr, pts, 5, seed + lado, amp=2.6, closed=True)
        a = (cx + 50 * lado, 186)   # interno mais alto: preocupação
        b = (cx - 50 * lado, 206)
        sketch(dr, bez(b, ((a[0] + b[0]) / 2, 188), a), 15, seed + 10 + lado, amp=2.4)
    zz = [(CX - 70 + i * 20, 392 + (12 if i % 2 else -12)) for i in range(8)]
    sketch(dr, zz, 8, seed + 30, amp=1.5)
    gota = ell(CX + 230, 205, 16, 22, -40, 220) + [(CX + 230, 160)]
    poly(dr, gota, (150, 210, 245, 230))
    sketch(dr, gota, 4, seed + 31, amp=1, closed=True)
    for k in range(3):
        sketch(dr, [(CX - 270 + k * 8, 210 + k * 30), (CX - 290 + k * 8, 225 + k * 30)], 4, seed + 40 + k, amp=1.5)
    return finish(im, W, H)


def rosto_choro(seed=61):
    im, dr = base(seed)
    for lado, cx in ((1, CX - EX), (-1, CX + EX)):
        sketch(dr, bez((cx - 44, EY + 4), (cx, EY - 34), (cx + 44, EY + 4)), 10, seed + lado, amp=1.8)
        a = (cx + 50 * lado, 184)
        b = (cx - 50 * lado, 210)
        sketch(dr, bez(b, ((a[0] + b[0]) / 2, 186), a), 15, seed + 10 + lado, amp=2.4)
        lag = [(cx - 14, EY + 10), (cx + 14, EY + 10), (cx + 20, 470), (cx - 20, 470)]
        poly(dr, lag, BLUE)
        sketch(dr, [(cx - 14, EY + 12), (cx - 20, 468)], 3, seed + 20 + lado, col=(50, 120, 200, 255), amp=1.5)
        sketch(dr, [(cx + 14, EY + 12), (cx + 20, 468)], 3, seed + 22 + lado, col=(50, 120, 200, 255), amp=1.5)
    mouth = bez((CX - 70, 420), (CX, 330), (CX + 70, 420)) + [(CX + 70, 420), (CX - 70, 420)]
    poly(dr, mouth, (110, 25, 28, 255))
    poly(dr, ell(CX, 420, 34, 14, 180, 360), (230, 110, 110, 255))
    sketch(dr, mouth, 7, seed + 30, amp=1.6, closed=True)
    return finish(im, W, H)


def rosto_gargalhada(seed=71):
    im, dr = base(seed)
    for lado, cx in ((1, CX - EX), (-1, CX + EX)):
        sketch(dr, [(cx - 40, EY + 8), (cx, EY - 22), (cx + 40, EY + 8)], 10, seed + lado, amp=1.5)
        sketch(dr, bez((cx - 48, 196), (cx, 176), (cx + 48, 196)), 14, seed + 10 + lado, amp=2)
        dr.ellipse(((cx - 46 - 30 * lado) * SS, 318 * SS, (cx + 46 - 30 * lado) * SS, 350 * SS), fill=BLUSH)
    top = [(CX - 96, 340), (CX + 96, 340)]
    mouth = top + bez((CX + 96, 340), (CX, 500), (CX - 96, 340))
    poly(dr, mouth, (110, 25, 28, 255))
    poly(dr, [(CX - 90, 343), (CX + 90, 343), (CX + 80, 368), (CX - 80, 368)], WHITE)
    poly(dr, ell(CX, 440, 42, 22, 180, 360), (230, 110, 110, 255))
    sketch(dr, mouth, 8, seed + 30, amp=1.6, closed=True)
    for k, x in enumerate((-300, 300)):
        sketch(dr, [(CX + x, 260), (CX + x * 1.08, 300)], 5, seed + 40 + k, amp=1.2)
    return finish(im, W, H)


ROSTOS = {"durao": rosto_durao, "confiante": rosto_confiante, "bravo": rosto_bravo, "espanto": rosto_espanto,
          "medo": rosto_medo, "choro": rosto_choro, "gargalhada": rosto_gargalhada}


# ---------------- roupa (atlas 3x2, tile 512) ----------------
T = 512
LARANJA = (240, 112, 24, 255)
LARANJA_ESC = (196, 80, 14, 255)
FORRO = (52, 50, 54, 255)
GOLA = (222, 98, 18, 255)
PRETO = (30, 29, 32, 255)
JEANS = (58, 62, 72, 255)
TINTA = (104, 46, 12, 255)      # marrom-escuro (opaco: tinta sobre a cor da peça)
TINTA_CLARA = (150, 156, 172, 255)


def tile(w, h, fill):
    """canvas com a proporção real da face (w x h em unidades), lado maior = T"""
    s = T / max(w, h)
    pw, ph = int(round(w * s)), int(round(h * s))
    im, dr = canvas(pw, ph, fill)
    return im, dr, pw, ph


def to_tile(im, pw, ph):
    return finish(im, pw, ph).resize((T, T), Image.LANCZOS)


def atlas(tiles):
    """tiles na ordem +X, -X, +Y, -Y, +Z, -Z -> 3 colunas x 2 linhas (linha 0 em cima)"""
    A = Image.new("RGBA", (3 * T, 2 * T))
    for i, t in enumerate(tiles):
        r, c = divmod(i, 3)
        A.paste(t, (c * T, r * T))
    return A


def tronco():
    # tronco 2 (x) x 1 (y) x 2 (z)
    # frente (-Y): jaqueta aberta, camiseta preta no meio
    im, dr, pw, ph = tile(2, 2, LARANJA)
    m = 0.14 * pw
    poly(dr, [(pw * 0.36, 0), (pw * 0.64, 0), (pw * 0.62, ph), (pw * 0.38, ph)], PRETO)
    # gola abaixada: duas abas pontudas deitadas no peito (laranja um pouco mais escuro, contorno à mão por dentro)
    for sx, sd in ((1, 101), (-1, 102)):
        X = lambda f: pw * (0.5 - sx * (0.5 - f))
        aba = [(X(0.37), 0), (X(0.10), 0), (X(0.09), ph * 0.13), (X(0.21), ph * 0.36), (X(0.37), ph * 0.17)]
        poly(dr, aba, GOLA)
        sketch(dr, [(X(0.15), ph * 0.15), (X(0.21), ph * 0.33), (X(0.35), ph * 0.19)], 5, sd, col=TINTA, amp=1.2)
        sketch(dr, [(X(0.18), ph * 0.17), (X(0.22), ph * 0.25)], 3, sd + 5, col=TINTA, amp=0.6)
    sketch(dr, [(pw * 0.36, ph * 0.22), (pw * 0.38, ph - m)], 5, 103, col=TINTA, amp=1.5)
    sketch(dr, [(pw * 0.64, ph * 0.22), (pw * 0.62, ph - m)], 5, 104, col=TINTA, amp=1.5)
    # zíper aberto (dentinhos) nas bordas
    for k in range(8):
        y = ph * 0.3 + (ph * 0.56) * k / 7
        sketch(dr, [(pw * 0.345, y), (pw * 0.33, y + 6)], 3, 110 + k, col=TINTA, amp=0.5, taper=False)
        sketch(dr, [(pw * 0.655, y), (pw * 0.67, y + 6)], 3, 130 + k, col=TINTA, amp=0.5, taper=False)
    # bolsos em diagonal
    sketch(dr, [(pw * 0.16, ph * 0.62), (pw * 0.27, ph * 0.80)], 5, 150, col=TINTA, amp=1.2)
    sketch(dr, [(pw * 0.84, ph * 0.62), (pw * 0.73, ph * 0.80)], 5, 151, col=TINTA, amp=1.2)
    # faixa da barra
    sketch(dr, [(m, ph * 0.86), (pw * 0.33, ph * 0.86)], 4, 152, col=TINTA, amp=1.2)
    sketch(dr, [(pw * 0.67, ph * 0.86), (pw - m, ph * 0.86)], 4, 153, col=TINTA, amp=1.2)
    # rasguinho/arranhão na camiseta (marca de briga), traço claro
    sketch(dr, [(pw * 0.45, ph * 0.5), (pw * 0.55, ph * 0.58)], 3, 154, col=TINTA_CLARA, amp=1)
    sketch(dr, [(pw * 0.46, ph * 0.56), (pw * 0.53, ph * 0.62)], 3, 155, col=TINTA_CLARA, amp=1)
    frente = to_tile(im, pw, ph)
    # costas (+Y): costura central, faixa na barra, raio estilizado próprio nas costas
    im, dr, pw, ph = tile(2, 2, LARANJA)
    poly(dr, [(0, 0), (pw, 0), (pw, ph * 0.11), (0, ph * 0.11)], GOLA)          # gola dobrada nas costas
    sketch(dr, [(m, ph * 0.11), (pw - m, ph * 0.115)], 5, 159, col=TINTA, amp=1.2)
    sketch(dr, [(pw * 0.5, ph * 0.18), (pw * 0.5, ph * 0.86)], 4, 160, col=TINTA, amp=1.2)
    sketch(dr, [(m, ph * 0.86), (pw - m, ph * 0.86)], 4, 161, col=TINTA, amp=1.2)
    raio = [(pw * 0.56, ph * 0.22), (pw * 0.40, ph * 0.50), (pw * 0.52, ph * 0.50), (pw * 0.42, ph * 0.76),
            (pw * 0.62, ph * 0.44), (pw * 0.50, ph * 0.44), (pw * 0.60, ph * 0.22)]
    poly(dr, raio, PRETO)
    sketch(dr, [(pw * 0.25, ph * 0.18), (pw * 0.33, ph * 0.40)], 4, 162, col=TINTA, amp=1.2)
    sketch(dr, [(pw * 0.75, ph * 0.18), (pw * 0.67, ph * 0.40)], 4, 163, col=TINTA, amp=1.2)
    costas = to_tile(im, pw, ph)
    # laterais (±X): 1 x 2, costura lateral e hachura leve
    lats = []
    for s in (170, 180):
        im, dr, pw, ph = tile(1, 2, LARANJA)
        poly(dr, [(0, 0), (pw, 0), (pw, ph * 0.11), (0, ph * 0.11)], GOLA)
        sketch(dr, [(pw * 0.5, ph * 0.18), (pw * 0.5, ph * 0.86)], 4, s, col=TINTA, amp=1.2)
        for k in range(3):
            y = ph * (0.55 + k * 0.07)
            sketch(dr, [(pw * 0.25, y), (pw * 0.40, y + 10)], 3, s + 1 + k, col=TINTA, amp=0.8)
        lats.append(to_tile(im, pw, ph))
    # topo: ombros laranja, liso; base: liso
    # topo (2 x 1; frente embaixo na imagem): gola deitada em volta do pescoço, camiseta preta na abertura
    im, dr, pw, ph = tile(2, 1, LARANJA)
    u = pw / 2
    dr.ellipse(((pw / 2 - 0.70 * u) * SS, (ph / 2 - 0.70 * u) * SS, (pw / 2 + 0.70 * u) * SS, (ph / 2 + 0.70 * u) * SS), fill=GOLA)
    poly(dr, [(pw * 0.36, ph / 2), (pw * 0.64, ph / 2), (pw * 0.64, ph), (pw * 0.36, ph)], PRETO)
    dr.ellipse(((pw / 2 - 0.45 * u) * SS, (ph / 2 - 0.45 * u) * SS, (pw / 2 + 0.45 * u) * SS, (ph / 2 + 0.45 * u) * SS), fill=PRETO)
    topo = to_tile(im, pw, ph)
    im, dr, pw, ph = tile(2, 1, LARANJA); baixo = to_tile(im, pw, ph)
    return atlas([lats[0], lats[1], costas, frente, topo, baixo])


def manga():
    # braço 0,98 x 0,98 x 1,6 (sem a mão): punho laranja-escuro costurado, dobras no cotovelo,
    # faixa preta de jaqueta de corrida descendo pelas laterais (±X = lado de fora de um dos braços)
    faces = []
    for s in range(4):
        im, dr, pw, ph = tile(0.98, 1.6, LARANJA)
        m = 0.2 * pw
        if s < 2:
            poly(dr, [(pw * 0.42, 0), (pw * 0.58, 0), (pw * 0.58, ph * 0.84), (pw * 0.42, ph * 0.84)], PRETO)
        poly(dr, [(0, ph * 0.84), (pw, ph * 0.84), (pw, ph), (0, ph)], LARANJA_ESC)    # punho
        sketch(dr, [(m, ph * 0.84), (pw - m, ph * 0.84)], 4, 200 + s * 10, col=TINTA, amp=1)
        sketch(dr, [(m, ph * 0.91), (pw - m, ph * 0.915)], 3, 201 + s * 10, col=TINTA, amp=0.8)
        for k in range(3):
            y = ph * (0.42 + k * 0.05)
            x0, x1 = (m, pw * 0.38) if s < 2 else (m, pw - m)
            sketch(dr, bez((x0, y), ((x0 + x1) / 2, y + 10), (x1, y - 4)), 3.5, 202 + s * 10 + k, col=TINTA, amp=1)
        faces.append(to_tile(im, pw, ph))
    im, dr, pw, ph = tile(0.98, 0.98, LARANJA); topo = to_tile(im, pw, ph)
    im, dr, pw, ph = tile(0.98, 0.98, LARANJA_ESC); baixo = to_tile(im, pw, ph)
    return atlas([faces[0], faces[1], faces[2], faces[3], topo, baixo])


def perna():
    # perna 0,98 x 0,98 x 1,55 (sem o sapato): jeans grafite, costura, bolso, joelho rasgado na frente
    faces = []
    for s in range(4):
        im, dr, pw, ph = tile(0.98, 1.55, JEANS)
        m = 0.18 * pw
        sketch(dr, [(pw * 0.5, ph * 0.14), (pw * 0.5, ph * 0.86)], 3, 300 + s * 10, col=TINTA_CLARA, amp=1)
        sketch(dr, [(m, ph * 0.84), (pw - m, ph * 0.84)], 4, 301 + s * 10, col=TINTA_CLARA, amp=1)   # barra dobrada
        if s == 3:   # frente
            rasgo = ell(pw * 0.5, ph * 0.52, pw * 0.22, ph * 0.05)
            poly(dr, rasgo, (198, 150, 116, 255))       # pele aparecendo
            for k in range(4):
                y = ph * (0.485 + k * 0.022)
                sketch(dr, [(pw * 0.33, y), (pw * 0.67, y + 3)], 3, 305 + k, col=(225, 228, 235, 255), amp=1)
            sketch(dr, rasgo, 3.5, 310, col=TINTA, amp=1.2, closed=True)
            sketch(dr, bez((m, ph * 0.22), (pw * 0.4, ph * 0.18), (pw * 0.45, ph * 0.14)), 3, 311, col=TINTA_CLARA, amp=1)
        else:
            for k in range(2):
                y = ph * (0.5 + k * 0.05)
                sketch(dr, bez((m, y), (pw * 0.5, y + 8), (pw - m, y)), 3, 320 + s * 10 + k, col=TINTA_CLARA, amp=1)
        faces.append(to_tile(im, pw, ph))
    im, dr, pw, ph = tile(0.98, 0.98, JEANS); topo = to_tile(im, pw, ph)
    im, dr, pw, ph = tile(0.98, 0.98, JEANS); baixo = to_tile(im, pw, ph)
    return atlas([faces[0], faces[1], faces[2], faces[3], topo, baixo])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--saida", default="biblioteca/texturas/protagonista")
    out = ap.parse_args().saida
    os.makedirs(out, exist_ok=True)
    # marcas fixas do personagem (camada 'marcas' do rosto): curativo na bochecha, vale para qualquer expressão
    im, dr = canvas(W, H); curativo(dr, 60); finish(im, W, H).save(os.path.join(out, "marcas.png"))
    tronco().save(os.path.join(out, "tronco.png"))
    manga().save(os.path.join(out, "manga.png"))
    perna().save(os.path.join(out, "perna.png"))
    print("[texturas] ok", out)
