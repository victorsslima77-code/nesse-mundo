"""Entalhes da ROCHA DA PROFECIA: rocha fotográfica (Poly Haven) + relevo desenhado (herói caindo, demônio de elmo e tridente, vila em
chamas, textos) convertido em sombra, cor e normal map; e o brilho em brasa do texto escondido. Região de 16 x 22 unidades (x −8..8, z 0..22).
Gera biblioteca/texturas/rocha_profecia/{entalhe,entalhe_nor,entalhe_brilho}.jpg. Fonte Cinzel (OFL) em cinzel900.woff."""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.environ.get("NM_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get("NM_OUT") or os.path.join(ROOT, "biblioteca", "texturas", "rocha_profecia"); os.makedirs(OUT, exist_ok=True)
K = 112; W, H = 16 * K, 22 * K; WEB = os.path.join(ROOT, "tex", "web")
X = lambda x: (x + 8) * K; Z = lambda z: (22 - z) * K; P = lambda *p: [(X(a), Z(b)) for a, b in p]
fonte = lambda t: ImageFont.truetype(os.path.join(OUT, "cinzel900.woff"), int(t * K))
def nova(): im = Image.new("L", (W, H), 0); return im, ImageDraw.Draw(im)
fig, d = nova(); bri, db = nova()          # fig = profundidade do entalhe (255 = fundo); bri = texto escondido que acende


def escreve(dr, x, y, t, f, sw):
    """escreve a linha; o circunflexo da fonte é fino demais e some no entalhe, então é desenhado à parte"""
    s = t.replace("Ô", "O"); dr.text((x, y), s, font=f, fill=255, stroke_width=sw, stroke_fill=255); tam = f.size
    for i, c in enumerate(t):
        if c == "Ô":
            cx = x + (dr.textlength(s[:i], font=f) + dr.textlength(s[:i + 1], font=f)) / 2; top = y + dr.textbbox((0, 0), "O", font=f)[1] - 0.07 * tam; h = 0.20 * tam; w = 0.25 * tam
            dr.line([(cx - w, top), (cx, top - h), (cx + w, top)], fill=255, width=int(0.10 * tam), joint="curve")


def texto(dr, linhas, cx, z, tam, ent=1.28):
    for i, t in enumerate(linhas):
        f = fonte(tam); w = dr.textlength(t, font=f); escreve(dr, X(cx) - w / 2, Z(z - i * tam * ent), t, f, int(0.018 * K))


def linha(pts, w, dr=None): (dr or d).line(P(*pts), fill=255, width=int(w * K), joint="curve")
def bloco(x0, z0, x1, z1, r=0.12, dr=None): (dr or d).rounded_rectangle([X(min(x0, x1)), Z(max(z0, z1)), X(max(x0, x1)), Z(min(z0, z1))], r * K, fill=255)
# moldura com runas
for o in (0, 0.34): d.rounded_rectangle([X(-6.2 + o), Z(19.7 - o), X(6.2 - o), Z(3.2 + o)], 0.7 * K, outline=255, width=int(0.09 * K))
# sol partido no alto e raio por onde o herói cai
for k in range(16):
    a = math.tau * k / 16; linha([(-3.0 + 0.95 * math.cos(a), 17.5 + 0.95 * math.sin(a)), (-3.0 + (1.35 + 0.22 * (k % 2)) * math.cos(a), 17.5 + (1.35 + 0.22 * (k % 2)) * math.sin(a))], 0.09)
d.ellipse([X(-3.75), Z(18.25), X(-2.25), Z(16.75)], outline=255, width=int(0.12 * K))
# herói (esquerda): de cabeça para baixo, asas abertas
hx, hz = -3.0, 13.6
bloco(hx - 0.62, hz - 0.45, hx + 0.62, hz + 0.85); bloco(hx - 0.45, hz - 1.40, hx + 0.45, hz - 0.58, 0.22); bloco(hx - 0.60, hz + 0.95, hx - 0.06, hz + 2.1); bloco(hx + 0.06, hz + 0.95, hx + 0.60, hz + 1.9)
for s in (-1, 1):
    d.polygon(P((hx + s * 0.75, hz - 0.35), (hx + s * 1.15, hz - 0.1), (hx + s * 1.55, hz - 1.25), (hx + s * 1.12, hz - 1.42)), fill=255)
    for k in range(6): a = math.radians(18 + 17 * k); L = 2.25 - 0.17 * k; linha([(hx + s * (0.72 + 0.09 * k), hz + 0.55 - 0.05 * k), (hx + s * (0.72 + L * math.cos(a) * 0.95), hz + 0.55 + L * math.sin(a))], 0.17)
for k, x in enumerate((-4.6, -3.9, -2.1, -1.4)): linha([(x, 16.6 - 0.2 * (k % 2)), (x, 15.9)], 0.06)
# demônio (direita): elmo fechado, chifres enrolados, tridente e chamas
gx, gz = 2.75, 12.4
d.polygon(P((gx - 1.35, gz + 2.1), (gx + 1.35, gz + 2.1), (gx + 0.85, gz - 0.1), (gx - 0.85, gz - 0.1)), fill=255); bloco(gx - 0.55, gz + 2.25, gx + 0.55, gz + 3.35, 0.28)
for s in (-1, 1):
    bloco(gx + s * 0.12, gz - 2.2, gx + s * 0.92, gz - 0.25); bloco(gx + s * 1.45, gz + 0.3, gx + s * 2.0, gz + 2.1)
    ch = [(gx + s * (0.45 + 0.62 * t - 0.0 + 0.52 * math.sin(t * 3.0)), gz + 3.15 + 0.95 * math.sin(t * 3.4)) for t in [i / 12 for i in range(13)]]
    for i in range(12): linha(ch[i:i + 2], 0.30 * (1 - i / 14))
d.ellipse([X(gx - 0.42), Z(gz + 1.55), X(gx + 0.42), Z(gz + 0.6)], fill=0)
for s in (-1, 1): d.polygon(P((gx + s * 0.08, gz + 2.78), (gx + s * 0.44, gz + 2.98), (gx + s * 0.40, gz + 2.74)), fill=0)
tx = gx - 2.15; linha([(tx, gz - 2.3), (tx, gz + 3.9)], 0.13); linha([(tx - 0.55, gz + 4.3), (tx - 0.55, gz + 3.3), (tx + 0.55, gz + 3.3), (tx + 0.55, gz + 4.3)], 0.12)
for o in (-0.55, 0, 0.55): d.polygon(P((tx + o - 0.17, gz + 4.15), (tx + o + 0.17, gz + 4.15), (tx + o, gz + 4.8)), fill=255)
for k in range(9):
    x = 0.35 + 0.62 * k; h = 1.0 + 0.55 * math.sin(k * 2.1); b = 9.62
    if abs(x - gx) > 0.95: d.polygon(P((x - 0.28, b), (x - 0.20, b + h * 0.5), (x - 0.02, b + h * 0.45), (x + 0.05, b + h), (x + 0.24, b + h * 0.4), (x + 0.28, b)), fill=255)
# vila pequena sob o herói
for x in (-4.9, -3.75, -2.5, -1.35): d.polygon(P((x - 0.5, 9.62), (x - 0.5, 10.25), (x, 10.8), (x + 0.5, 10.25), (x + 0.5, 9.62)), outline=255, width=int(0.09 * K))
linha([(-5.6, 9.5), (5.6, 9.5)], 0.09)
texto(d, ["UM DEMÔNIO QUEIMARÁ TUDO", "UM HERÓI CAIRÁ DO CÉU"], 0, 9.12, 0.58, 1.5)
# parte escondida pelo musgo: dois amigos de mãos dadas + o fim da profecia
def boneco(dr, x, z, e, chifre):
    bloco(x - 0.34 * e, z + 0.7 * e, x + 0.34 * e, z + 1.45 * e, 0.06, dr); bloco(x - 0.28 * e, z + 1.52 * e, x + 0.28 * e, z + 2.05 * e, 0.12, dr)
    for s in (-1, 1):
        bloco(x + s * 0.04 * e, z, x + s * 0.32 * e, z + 0.64 * e, 0.05, dr)
        if chifre: dr.polygon(P((x + s * 0.10 * e, z + 2.02 * e), (x + s * 0.27 * e, z + 2.02 * e), (x + s * 0.24 * e, z + 2.34 * e)), fill=255)
for dr in (d, db):
    boneco(dr, -5.05, 4.05, 1.15, False); boneco(dr, -3.95, 4.05, 0.88, True); linha([(-4.66, 5.2), (-4.46, 4.82), (-4.25, 4.95)], 0.13, dr)
    f_ = ["O DEMÔNIO TINHA UM AMIGO.", "LEVARAM O AMIGO DELE.", "ELE ESPEROU MIL ANOS", "E NINGUÉM VOLTOU."]
    for i, t in enumerate(f_):
        f = fonte(0.52); w = dr.textlength(t, font=f); escreve(dr, X(1.12) - w / 2, Z(6.95 - i * 0.84), t, f, int(0.024 * K))

foto = lambda n: Image.open(os.path.join(WEB, n)).convert("RGB")
def ladrilha(im, tam):
    t = im.resize((int(tam * K),) * 2, Image.LANCZOS); o = Image.new("RGB", (W, H))
    for i in range(0, W, t.width):
        for j in range(0, H, t.height): o.paste(t, (i, j))
    return np.asarray(o).astype(np.float32)
cor = ladrilha(foto("rock_boulder_dry_diff.jpg"), 11); nor = ladrilha(foto("rock_boulder_dry_nor.jpg"), 11) / 127.5 - 1
gas = np.asarray(Image.fromarray((np.random.default_rng(3).random((H // 28, W // 28)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
f0 = np.asarray(fig).astype(np.float32) / 255; borda = np.asarray(fig.filter(ImageFilter.GaussianBlur(3.2))).astype(np.float32) / 255
prof = np.clip((borda - 0.22 - 0.16 * (gas - 0.5)) / 0.42, 0, 1)      # borda irregular, como talhada a cinzel
gy, gx_ = np.gradient(np.asarray(Image.fromarray((prof * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.0))).astype(np.float32) / 255)
cor = cor * (1 - 0.66 * prof[..., None] * (0.85 + 0.3 * gas[..., None])); luz = np.clip(-(gy * 1.0 + gx_ * 0.5) * 6, -1, 1)
cor = cor + 62 * np.clip(-luz, 0, 1)[..., None] - 40 * np.clip(luz, 0, 1)[..., None]
Image.fromarray(np.clip(cor, 0, 255).astype(np.uint8)).save(os.path.join(OUT, "entalhe.jpg"), quality=90)
n = nor.copy(); n[..., 0] += gx_ * 11; n[..., 1] += -gy * 11; n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-6
Image.fromarray(((n + 1) * 127.5).astype(np.uint8)).save(os.path.join(OUT, "entalhe_nor.jpg"), quality=92)
b = np.asarray(bri.filter(ImageFilter.GaussianBlur(2.5))).astype(np.float32) / 255; halo = np.asarray(bri.filter(ImageFilter.GaussianBlur(16))).astype(np.float32) / 255
e = b[..., None] * np.array([255, 96, 24]) + halo[..., None] * np.array([150, 20, 4]); Image.fromarray(np.clip(e, 0, 255).astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS).save(os.path.join(OUT, "entalhe_brilho.jpg"), quality=90)
print("ok rocha", W, H)
