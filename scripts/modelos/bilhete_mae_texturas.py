"""Textura do BILHETE DA MÃE (Pillow): papel creme envelhecido com pauta azul clara, margem vermelha, manchas suaves de
uso e sombra das dobras em cruz. SEM texto: a letra da mãe é escrita no three.js (canvas) por cima desta imagem.
Gera biblioteca/texturas/bilhete_mae/papel.png (1024×1280, proporção do bilhete aberto 1,6 × 2,0) e papel_dobrado.png."""
import os, random
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "biblioteca", "texturas", "bilhete_mae")
PAPEL = (236, 226, 198)


def manchas(im, seed, n=6, cor=(196, 170, 120), alfa=40):
    rnd = random.Random(seed); W, H = im.size
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for _ in range(n):
        cx, cy, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(W * 0.08, W * 0.22)
        d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], fill=cor + (alfa,))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(W * 0.05)))


def borda(im, larg=40, alfa=70):
    W, H = im.size
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle([0, 0, W, H], outline=(170, 140, 90, alfa), width=larg)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(larg * 0.6)))


def papel():
    os.makedirs(OUT, exist_ok=True)
    W, H = 1024, 1280
    im = Image.new("RGBA", (W, H), PAPEL + (255,))
    manchas(im, 3); borda(im)
    d = ImageDraw.Draw(im, "RGBA")
    for k in range(16):                                         # pauta
        y = int(H * (0.14 + k * 0.053)); d.line([(int(W * 0.06), y), (int(W * 0.96), y)], fill=(120, 150, 200, 90), width=3)
    d.line([(int(W * 0.13), 0), (int(W * 0.13), H)], fill=(210, 90, 90, 90), width=3)   # margem
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)          # dobras em cruz
    dl.line([(W // 2, 0), (W // 2, H)], fill=(120, 96, 60, 80), width=10)
    dl.line([(0, H // 2), (W, H // 2)], fill=(120, 96, 60, 80), width=10)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    d.line([(W // 2 + 3, 0), (W // 2 + 3, H)], fill=(255, 250, 235, 120), width=2)
    d.line([(0, H // 2 + 3), (W, H // 2 + 3)], fill=(255, 250, 235, 120), width=2)
    im.convert("RGB").save(os.path.join(OUT, "papel.png"))
    im = Image.new("RGBA", (512, 640), PAPEL + (255,)); manchas(im, 7, 4); borda(im, 24, 90)
    d = ImageDraw.Draw(im, "RGBA")
    for k in range(4):
        y = int(640 * (0.2 + k * 0.2)); d.line([(30, y), (482, y)], fill=(120, 150, 200, 60), width=3)
    im.convert("RGB").save(os.path.join(OUT, "papel_dobrado.png"))
    print("ok bilhete_mae")


papel()
