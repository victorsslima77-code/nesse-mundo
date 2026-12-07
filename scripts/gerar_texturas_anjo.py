"""Gera texturas 2D estruturadas para diario_anjo e quarto_infantil (Pillow)."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = r"C:\Users\User\Documents\neste_mundo\biblioteca\texturas\anjo_episodio"
os.makedirs(OUT, exist_ok=True)

def load_font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\segoesc.ttf" if not bold else r"C:\Windows\Fonts\segoescb.ttf",
        r"C:\Windows\Fonts\comic.ttf" if not bold else r"C:\Windows\Fonts\comicbd.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

# 1. Paginas abertas do diario da Mila (1024x512: esquerda + direita)
im = Image.new("RGB", (1024, 512), (247, 238, 214))
dr = ImageDraw.Draw(im)
# Sombra da lombada no centro
for dx in range(-28, 29):
    k = 1.0 - abs(dx) / 28.0
    v = int(247 - 58 * (k ** 1.7))
    dr.line([(512 + dx, 0), (512 + dx, 512)], fill=(v, int(v * 0.94), int(v * 0.84)))
# Pautas azul-claro nas duas paginas
for y in range(74, 480, 34):
    dr.line([(36, y), (484, y)], fill=(195, 214, 232), width=2)
    dr.line([(540, y), (988, y)], fill=(195, 214, 232), width=2)
# Margem vertical rosa-suave
dr.line([(72, 24), (72, 488)], fill=(230, 175, 175), width=2)
dr.line([(576, 24), (576, 488)], fill=(230, 175, 175), width=2)

f_tit = load_font(28, bold=True)
f_txt = load_font(21, bold=False)
ink = (48, 42, 68)
dr.text((86, 30), "Diario da Mila", fill=(165, 110, 30), font=f_tit)
left_lines = [
    "Dia 10:",
    "Derrubei o Leo na rua",
    "porque vinha um carro",
    "sem freio na curva!",
    "",
    "Dia 15:",
    "Cai na comida dele",
    "porque tinha um caco",
    "de vidro no prato.",
    "",
    "Hoje: joguei a mochila",
    "porque a ponte desabou.",
]
for i, line in enumerate(left_lines):
    dr.text((84, 76 + i * 34), line, fill=ink, font=f_txt)

dr.text((590, 30), "Para o Leo...", fill=(165, 110, 30), font=f_tit)
right_lines = [
    "Minhas asas sao",
    "pequenas demais",
    "para fazer escudos",
    "como os outros anjos.",
    "",
    "So consigo salvar",
    "o Leo estragando",
    "o momento antes",
    "do perigo chegar...",
    "",
    "Mesmo que ele",
    "fique bravo comigo.",
]
for i, line in enumerate(right_lines):
    dr.text((588, 76 + i * 34), line, fill=ink, font=f_txt)

# Manchas translucidas de lagrima na pagina direita
overlay = Image.new("RGBA", (1024, 512), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
for cx, cy, rx, ry in [(720, 290, 46, 34), (860, 385, 58, 42), (650, 420, 38, 28), (795, 225, 30, 24)]:
    od.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(130, 175, 225, 70), outline=(95, 145, 205, 95), width=3)
im = Image.alpha_composite(im.convert("RGBA"), overlay).convert("RGB")
im.save(os.path.join(OUT, "diario_paginas.png"))

# 2. Capa do diario (512x512 creme/dourado com asinhas desenhadas)
cap = Image.new("RGB", (512, 512), (238, 222, 182))
cd = ImageDraw.Draw(cap)
cd.rectangle([24, 24, 488, 488], outline=(198, 152, 54), width=10)
cd.rectangle([42, 42, 470, 470], outline=(198, 152, 54), width=3)
# Coracao e asinhas estilizadas no centro
cd.ellipse([195, 170, 265, 240], fill=(216, 168, 62))
cd.ellipse([247, 170, 317, 240], fill=(216, 168, 62))
cd.polygon([(198, 212), (314, 212), (256, 292)], fill=(216, 168, 62))
# Asas laterais
cd.polygon([(195, 205), (96, 145), (124, 215), (105, 248), (195, 240)], fill=(252, 248, 232), outline=(185, 140, 48), width=4)
cd.polygon([(317, 205), (416, 145), (388, 215), (407, 248), (317, 240)], fill=(252, 248, 232), outline=(185, 140, 48), width=4)
cd.text((132, 338), "MEU DIARIO", fill=(155, 108, 28), font=load_font(42, bold=True))
cap.save(os.path.join(OUT, "diario_capa.png"))

# 3. Tapete colorido do quarto infantil (512x512, listras e estrelas)
rug = Image.new("RGB", (512, 512), (56, 104, 162))
rd = ImageDraw.Draw(rug)
rd.rectangle([22, 22, 490, 490], outline=(235, 188, 72), width=18)
rd.rectangle([52, 52, 460, 460], outline=(228, 112, 62), width=10)
for y in range(85, 435, 65):
    rd.rectangle([72, y, 440, y + 22], fill=(74, 126, 184))
# Estrela no centro
pts = []
import math
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5
    r = 78 if i % 2 == 0 else 34
    pts.append((256 + r * math.cos(a), 256 + r * math.sin(a)))
rd.polygon(pts, fill=(242, 196, 78))
rug.save(os.path.join(OUT, "quarto_tapete.png"))

# 4. Poster do quarto (espaco/foguete, 512x640)
pos = Image.new("RGB", (512, 640), (26, 38, 78))
pd = ImageDraw.Draw(pos)
for cx, cy, r in [(90, 110, 6), (410, 90, 5), (150, 480, 5), (420, 430, 7), (260, 75, 4), (75, 310, 5), (440, 250, 5)]:
    pd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 236, 160))
pd.ellipse([320, 120, 430, 230], fill=(228, 134, 62))
pd.arc([285, 155, 465, 200], 0, 360, fill=(242, 205, 125), width=8)
# Foguete
pd.polygon([(256, 145), (206, 285), (306, 285)], fill=(238, 240, 245))
pd.rectangle([206, 285, 306, 445], fill=(238, 240, 245))
pd.polygon([(256, 145), (222, 230), (290, 230)], fill=(225, 72, 54))
pd.polygon([(206, 380), (156, 465), (206, 445)], fill=(225, 72, 54))
pd.polygon([(306, 380), (356, 465), (306, 445)], fill=(225, 72, 54))
pd.ellipse([226, 300, 286, 360], fill=(95, 190, 240), outline=(140, 150, 170), width=7)
pd.polygon([(226, 445), (286, 445), (256, 545)], fill=(248, 178, 45))
pos.save(os.path.join(OUT, "quarto_poster.png"))

# 5. Papel de parede quarto (listras verticais suaves creme/azul-claro)
wp = Image.new("RGB", (512, 512), (226, 234, 240))
wd = ImageDraw.Draw(wp)
for x in range(0, 512, 64):
    wd.rectangle([x, 0, x + 28, 512], fill=(212, 224, 234))
wp.save(os.path.join(OUT, "quarto_parede.png"))

print("Texturas geradas em:", OUT)
