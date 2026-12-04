"""Baixa as texturas fotográficas (Poly Haven, CC0) do cenário DOIS REINOS e dos props da batalha.
Originais 2k em tex/ e versão 1k em tex/web/ (a que vai para o GLB).
Uso: python3 scripts/fetch_tex_reinos.py"""
import json, os, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX = os.path.join(ROOT, "tex"); WEB = os.path.join(TEX, "web")
os.makedirs(WEB, exist_ok=True)
H = {"User-Agent": "Mozilla/5.0"}
NOMES = ["farm_furrows", "farm_soil", "mud_cracked_dry_03", "grass_ground", "withered_grass", "sparse_grass",
         "gravel_road", "thatch_roof_angled", "clay_plaster", "stone_wall", "red_slate_roof_tiles_01",
         "aerial_grass_rock", "quarry_wall", "marble_rock_01", "brown_leather", "forest_floor", "brown_mud_dry",
         "rock_boulder_dry", "river_small_rocks"]
MAPAS = [("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough")]


def get(u, p):
    if os.path.exists(p) and os.path.getsize(p) > 1000:
        return
    open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=180).read())


for nome in NOMES:
    f = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://api.polyhaven.com/files/{nome}", headers=H), timeout=60).read())
    for m, k in MAPAS:
        if m not in f:
            continue
        if "2k" in f[m]:
            get(f[m]["2k"]["jpg"]["url"], os.path.join(TEX, f"{nome}_{k}.jpg"))
        if "1k" in f[m]:
            get(f[m]["1k"]["jpg"]["url"], os.path.join(WEB, f"{nome}_{k}.jpg"))
    print("ok", nome)
