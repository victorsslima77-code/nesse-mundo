"""Baixa as texturas fotográficas (Poly Haven, CC0) e o céu HDRI para ~/Documents/neste_mundo/tex."""
import json, os, urllib.request
BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tex")
os.makedirs(BASE, exist_ok=True)
H = {"User-Agent": "Mozilla/5.0"}
def get(u, p):
    if os.path.exists(p) and os.path.getsize(p) > 1000:
        return
    open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=180).read())
TEX = {"red_brick": "2k", "interlocking_concrete_pavers": "2k", "asphalt_02": "2k", "concrete_pavement": "1k",
       "leafy_grass": "2k", "grey_roof_tiles": "1k", "white_planks_clean": "1k", "concrete": "1k",
       "plank_flooring": "1k", "red_brick_pavers": "1k", "bark_brown_01": "1k",
       # o poço (episódio da escotilha)
       "corrugated_iron": "1k", "rusty_metal_02": "1k", "metal_plate": "1k", "green_metal_rust": "1k",
       # praia detalhada (bases de biblioteca/texturas/praia_d)
       "dense_sand": "1k", "damp_beach_sand": "1k", "palm_tree_bark": "1k", "weathered_planks": "1k",
       # muralha gigante (episódio da muralha)
       "castle_brick_01": "1k", "medieval_wood": "1k", "white_plaster_rough_01": "1k"}
for name, res in TEX.items():
    f = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://api.polyhaven.com/files/{name}", headers=H), timeout=60).read())
    for m, key in [("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough"), ("Displacement", "disp")]:
        if m in f and res in f[m]:
            get(f[m][res]["jpg"]["url"], os.path.join(BASE, f"{name}_{key}.jpg"))
    print("ok", name)
f = json.loads(urllib.request.urlopen(urllib.request.Request("https://api.polyhaven.com/files/kloofendal_48d_partly_cloudy_puresky", headers=H), timeout=60).read())
get(f["hdri"]["4k"]["hdr"]["url"], os.path.join(BASE, "sky_4k.hdr"))
print("ok ceu; arquivos:", len(os.listdir(BASE)))
