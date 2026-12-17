"""Texturas estruturadas (sem granulado de pixel) para os cenários PRAIA e ESPORTES e para o casco da tartaruga.
Uso: python3 scripts/texturas_praia_esportes.py  (Pillow + NumPy) -> biblioteca/texturas/<cenario>/*.jpg|png"""
import numpy as np, os
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "biblioteca", "texturas")
rng = np.random.default_rng(7)

def blobs(n, scale, seed):
    """manchas grandes e suaves (ruído de baixa frequência), 0..1, tileável"""
    r = np.random.default_rng(seed)
    small = r.random((scale, scale))
    im = Image.fromarray((small * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(n / scale / 2)), np.float32) / 255
    return (a - a.min()) / (np.ptp(a) + 1e-6)

def save(arr, name, sub, q=92):
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(os.path.join(OUT, sub, name), quality=q)

N = 1024
y, x = np.mgrid[0:N, 0:N] / N
# ---- areia seca: ondulações do vento (linhas sinuosas) + manchas ----
warp = blobs(N, 6, 1) * 2 * np.pi
rip = 0.5 + 0.5 * np.sin(2 * np.pi * (y * 14 + 0.5 * np.sin(2 * np.pi * x * 2) + warp * 0.6))
rip = rip ** 2
patch = blobs(N, 5, 2)
base = np.array([226, 204, 160], np.float32)
dark = np.array([196, 170, 124], np.float32)
t = np.clip(0.62 * patch + 0.16 * rip, 0, 1)[..., None]
areia = base * (1 - t) + dark * t
# conchinhas e pedrinhas (pontos grandes, poucos)
im = Image.fromarray(areia.astype(np.uint8)); d = ImageDraw.Draw(im)
for _ in range(90):
    cx, cy, r = rng.integers(0, N), rng.integers(0, N), rng.integers(3, 8)
    c = tuple(int(v) for v in rng.choice([[245, 238, 225], [170, 150, 120], [232, 210, 196]]))
    d.ellipse((cx - r, cy - r * 0.7, cx + r, cy + r * 0.7), fill=c)
save(np.asarray(im), "areia_cor.jpg", "praia")
save(np.repeat((rip * 180 + patch * 60)[..., None], 3, 2), "areia_relevo.jpg", "praia")
# ---- areia molhada: mais escura e lisa, com marcas de espuma ----
mol = np.array([168, 146, 108], np.float32) * (0.92 + 0.12 * blobs(N, 4, 3))[..., None]
foam = (0.5 + 0.5 * np.sin(2 * np.pi * (y * 6 + 0.3 * np.sin(2 * np.pi * x * 3)))) ** 12
mol = mol * (1 - 0.25 * foam[..., None]) + np.array([235, 232, 222]) * 0.25 * foam[..., None]
save(mol, "areia_molhada_cor.jpg", "praia")
# ---- fundo do mar: areia azulada com marcas onduladas mais largas ----
rip2 = (0.5 + 0.5 * np.sin(2 * np.pi * (y * 10 + 0.8 * np.sin(2 * np.pi * x * 2.0)))) ** 2
fundo = np.array([150, 160, 130], np.float32) * (0.85 + 0.15 * rip2 + 0.1 * blobs(N, 5, 4))[..., None]
save(fundo, "fundo_mar_cor.jpg", "praia")
# ---- tronco de coqueiro: anéis horizontais ----
ring = (0.5 + 0.5 * np.sin(2 * np.pi * (y * 14 + 0.05 * np.sin(2 * np.pi * x * 3)))) ** 4
tr = np.array([120, 96, 70], np.float32) * (0.8 + 0.25 * ring + 0.1 * blobs(N, 6, 5))[..., None]
save(tr, "coqueiro_tronco_cor.jpg", "praia")
# ---- tábuas (quiosque, torre do salva-vidas, píer) ----
pl = np.zeros((N, N, 3), np.float32)
rows = 8
for i in range(rows):
    tone = np.array([186, 140, 92]) * (0.85 + 0.25 * rng.random())
    sl = slice(i * N // rows, (i + 1) * N // rows)
    grain = 0.9 + 0.1 * np.sin(2 * np.pi * (x[sl] * rng.integers(3, 7) + 0.3 * np.sin(2 * np.pi * y[sl] * 20)))
    pl[sl] = tone * grain[..., None]
    pl[i * N // rows: i * N // rows + 6] *= 0.55
save(pl, "tabua_cor.jpg", "praia")

# ---- pista de atletismo: borracha vermelha (manchas grandes, sem granulado) ----
pt = np.array([176, 64, 48], np.float32) * (0.9 + 0.14 * blobs(N, 5, 6) + 0.05 * blobs(N, 14, 7))[..., None]
save(pt, "pista_cor.jpg", "esportes")
# ---- azulejo da piscina: grade com rejunte ----
az = np.zeros((N, N, 3), np.float32)
nt = 16
tile = np.array([60, 160, 205], np.float32)
for i in range(nt):
    for j in range(nt):
        az[i * N // nt:(i + 1) * N // nt, j * N // nt:(j + 1) * N // nt] = tile * (0.9 + 0.18 * rng.random())
g = N // nt
az[(np.arange(N) % g) < 4, :] = [220, 228, 230]
az[:, (np.arange(N) % g) < 4] = [220, 228, 230]
save(az, "azulejo_cor.jpg", "esportes")
# ---- concreto da borda / arquibancada: placas com juntas ----
cc = np.array([190, 186, 178], np.float32) * (0.9 + 0.12 * blobs(N, 6, 8))[..., None]
cc[(np.arange(N) % 256) < 3, :] *= 0.6
cc[:, (np.arange(N) % 256) < 3] *= 0.6
save(cc, "concreto_cor.jpg", "esportes")

# ---- casco da tartaruga: escudos hexagonais desenhados (mapa esférico 1024x1024) ----
im = Image.new("RGB", (N, N), (92, 122, 58)); d = ImageDraw.Draw(im)
import math
def hexa(cx, cy, r, fill):
    pts = [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    d.polygon(pts, fill=fill, outline=(52, 66, 30))
    for w in range(1, 9):
        d.line(pts + [pts[0]], fill=(52, 66, 30), width=1) if w == 1 else None
    d.line(pts + [pts[0]], fill=(46, 60, 26), width=14)
    inner = [(cx + (p[0] - cx) * 0.62, cy + (p[1] - cy) * 0.62) for p in pts]
    d.line(inner + [inner[0]], fill=(124, 152, 76), width=6)
r = 150
for row in range(-1, 6):
    for col in range(-1, 6):
        cx = col * r * math.sqrt(3) + (row % 2) * r * math.sqrt(3) / 2
        cy = row * r * 1.5
        tone = (100 + int(rng.integers(-8, 10)), 132 + int(rng.integers(-8, 10)), 62)
        hexa(cx, cy, r, tone)
save(np.asarray(im), "casco_cor.jpg", "casco")
print("texturas ok")

# ---- folha de coqueiro recortada (PNG com transparência): nervura central + folíolos ----
fw, fh = 256, 1024
im = Image.new("RGBA", (fw, fh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for k in range(72):
    yy = 30 + k * 13.5
    L = 118 * math.sin(math.pi * min(1, (yy / fh) * 1.15)) + 10
    for s in (-1, 1):
        tone = (40 + int(rng.integers(0, 25)), 110 + int(rng.integers(0, 40)), 30 + int(rng.integers(0, 15)), 255)
        x0 = fw // 2; x1 = x0 + s * L
        pts = [(x0, yy - 4), (x0 + s * L * 0.5, yy + 8), (x1, yy + 30), (x0 + s * L * 0.55, yy + 26), (x0, yy + 18)]
        d.polygon(pts, fill=tone)
d.line([(fw // 2, 0), (fw // 2, fh)], fill=(150, 140, 70, 255), width=7)
os.makedirs(os.path.join(OUT, "praia"), exist_ok=True)
im.save(os.path.join(OUT, "praia", "folha_coqueiro.png"))
# ---- tufo de capim de restinga (PNG com transparência) ----
im = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for k in range(38):
    x0 = 128 + rng.integers(-40, 40); x1 = x0 + rng.integers(-90, 90); y1 = rng.integers(10, 120)
    c = (90 + int(rng.integers(0, 60)), 120 + int(rng.integers(0, 50)), 50, 255)
    d.polygon([(x0 - 4, 256), (x0 + 4, 256), (x1, y1)], fill=c)
im.save(os.path.join(OUT, "praia", "capim.png"))
# ---- calçadão de ondas em pedra portuguesa (preto e branco) ----
c = np.zeros((N, N, 3), np.float32) + 232
wv = np.sin(2 * np.pi * (x * 2 + 0.25 * np.sin(2 * np.pi * y * 1))) * 0.18
band = ((y * 4 + wv * 4) % 1.0) < 0.42
c[band] = [38, 38, 40]
tess = ((np.arange(N)[:, None] % 32 < 2) | (np.arange(N)[None, :] % 32 < 2))
c[tess] *= 0.8
c *= (0.94 + 0.08 * blobs(N, 6, 9))[..., None]
save(c, "calcadao_ondas_cor.jpg", "praia")
# ---- toalhas listradas ----
for i, (a, b) in enumerate((((230, 60, 60), (250, 240, 220)), ((40, 120, 220), (250, 210, 40)), ((40, 170, 120), (250, 250, 250)), ((240, 120, 40), (120, 40, 160)))):
    t = np.zeros((256, 512, 3), np.float32) + a
    t[:, (np.arange(512) // 48) % 2 == 1] = b
    t[:12] = 245; t[-12:] = 245
    save(t, f"toalha{i}.jpg", "praia")
print("texturas extras ok")
