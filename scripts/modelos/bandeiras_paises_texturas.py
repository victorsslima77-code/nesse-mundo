"""Panos das bandeiras dos países fictícios do Torneio (Pillow, design próprio, sem país real).
Gera biblioteca/texturas/bandeiras/<pais>.png (768 × 512) com traço à mão leve nas formas."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "biblioteca", "texturas", "bandeiras")
os.makedirs(OUT, exist_ok=True)
W, H = 768, 512
TINTA = (40, 28, 20, 150)
PAISES = ["leo", "gelo", "deserto", "floresta", "vulcao", "mar", "montanha", "ceu"]


def risco(d, pts, w=4, seed=1):
    for passada in range(2):
        q = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
            for i in range(n):
                t = i / n
                j = 2.0 * math.sin(t * 7 + seed + passada) + 1.2 * math.sin(t * 17 + seed * 2)
                q.append((x0 + (x1 - x0) * t + j * 0.6, y0 + (y1 - y0) * t + j * 0.6))
        q.append(pts[-1])
        d.line(q, fill=TINTA, width=max(1, w - passada), joint="curve")


def estrela(cx, cy, r1, r2, n=5, rot=-90):
    return [(cx + (r1 if i % 2 == 0 else r2) * math.cos(math.radians(rot + i * 180 / n)),
             cy + (r1 if i % 2 == 0 else r2) * math.sin(math.radians(rot + i * 180 / n))) for i in range(2 * n)]


def contorno(d, poly, seed):
    risco(d, list(poly) + [poly[0]], 3, seed)


def fazer(p):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im, "RGBA")
    if p == "leo":            # país pequeno: verde-água e creme, estrela laranja
        d.rectangle((0, 0, W, H // 2), fill=(38, 168, 160)); d.rectangle((0, H // 2, W, H), fill=(244, 236, 214))
        s = estrela(W / 2, H / 2, 120, 50); d.polygon(s, fill=(248, 128, 30)); contorno(d, s, 3)
    elif p == "gelo":         # azul-gelo, cruz branca, floco
        d.rectangle((0, 0, W, H), fill=(120, 186, 232))
        d.rectangle((230, 0, 310, H), fill=(246, 250, 255)); d.rectangle((0, 216, W, 296), fill=(246, 250, 255))
        for a in range(6):
            x = 560 + 90 * math.cos(math.radians(a * 60)); y = 256 + 90 * math.sin(math.radians(a * 60))
            d.line((560, 256, x, y), fill=(246, 250, 255), width=14)
    elif p == "deserto":      # areia, faixa terracota, sol laranja
        d.rectangle((0, 0, W, H), fill=(232, 196, 128)); d.rectangle((0, 360, W, H), fill=(184, 92, 56))
        d.ellipse((W / 2 - 110, 120, W / 2 + 110, 340), fill=(240, 120, 30))
        for a in range(12):
            r0, r1 = 125, 170; aa = math.radians(a * 30)
            d.line((W / 2 + r0 * math.cos(aa), 230 + r0 * math.sin(aa), W / 2 + r1 * math.cos(aa), 230 + r1 * math.sin(aa)), fill=(240, 120, 30), width=12)
        risco(d, [(0, 360), (W, 360)], 3, 8)
    elif p == "floresta":     # verde, faixa clara, árvore triangular
        d.rectangle((0, 0, W, H), fill=(36, 112, 60)); d.rectangle((0, 0, 140, H), fill=(214, 200, 150))
        for k, (y0, s) in enumerate(((100, 120), (180, 150), (270, 180))):
            t = [(460, y0), (460 - s, y0 + 150), (460 + s, y0 + 150)]; d.polygon(t, fill=(20, 70, 36)); contorno(d, t, k)
        d.rectangle((440, 420, 480, 470), fill=(96, 62, 36))
    elif p == "vulcao":       # vermelho, vulcão preto, brasa amarela
        d.rectangle((0, 0, W, H), fill=(176, 36, 32))
        v = [(170, H), (340, 210), (430, 210), (600, H)]; d.polygon(v, fill=(34, 26, 24)); contorno(d, v, 4)
        d.ellipse((350, 120, 420, 190), fill=(252, 200, 40)); d.ellipse((410, 70, 450, 110), fill=(252, 160, 30))
    elif p == "mar":          # azul-marinho com 3 ondas brancas
        d.rectangle((0, 0, W, H), fill=(22, 52, 120))
        for k, y in enumerate((150, 260, 370)):
            pts = [(x, y + 26 * math.sin(x / 48)) for x in range(0, W + 8, 8)]
            d.line(pts, fill=(240, 246, 252), width=26); risco(d, [pts[0], pts[len(pts) // 2], pts[-1]], 2, k)
    elif p == "montanha":     # roxo com picos nevados
        d.rectangle((0, 0, W, H), fill=(96, 58, 140))
        for k, (cx, h) in enumerate(((250, 250), (470, 320), (640, 220))):
            t = [(cx - 190, H - 40), (cx, H - 40 - h), (cx + 190, H - 40)]; d.polygon(t, fill=(60, 34, 96))
            n = [(cx - 60, H - 40 - h + 95), (cx, H - 40 - h), (cx + 60, H - 40 - h + 95)]; d.polygon(n, fill=(244, 244, 250)); contorno(d, t, k)
        d.rectangle((0, H - 40, W, H), fill=(244, 244, 250))
    elif p == "ceu":          # amarelo com nuvem e duas faixas azuis
        d.rectangle((0, 0, W, H), fill=(248, 210, 60)); d.rectangle((0, 0, W, 60), fill=(60, 130, 210)); d.rectangle((0, H - 60, W, H), fill=(60, 130, 210))
        for cx, cy, r in ((330, 270, 80), (420, 240, 100), (510, 280, 75), (400, 300, 80)):
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(252, 252, 250))
    # leve vinco de tecido (faixas verticais suaves de sombra, não granulado)
    sh = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(sh)
    for k in range(5):
        x = (k + 0.5) * W / 5
        sd.rectangle((x - 18, 0, x + 18, H), fill=(0, 0, 0, 22))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14)))
    # bainha do lado do mastro
    ImageDraw.Draw(im).rectangle((0, 0, 22, H), fill=(235, 232, 224))
    risco(ImageDraw.Draw(im, "RGBA"), [(22, 0), (22, H)], 3, 9)
    im.convert("RGB").save(os.path.join(OUT, f"{p}.png"))


for p in PAISES:
    fazer(p)
print("[bandeiras] texturas:", OUT, len(PAISES))
