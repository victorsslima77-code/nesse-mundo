"""Gera a biblioteca de assets do cenário da escola em biblioteca/escola.blend.
- Recria tudo pelos scripts (fonte da verdade);
- agrupa o cenário inteiro na coleção CENARIO_ESCOLA e marca como asset;
- marca props (árvores, casas, veículos, mobiliário) e o céu como assets, com catálogos;
- grava caminhos de textura RELATIVOS (o mesmo arquivo abre no Windows e no Linux).
Uso: blender -b --python scripts/build_library.py"""
import bpy, os, sys, time, traceback, uuid
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)
LIBDIR = os.path.join(ROOT, "biblioteca")
os.makedirs(LIBDIR, exist_ok=True)

# 1) cena do zero
bpy.ops.wm.read_factory_settings(use_empty=False)
for s in ["setup.py", "street.py", "assets.py", "school.py", "houses.py", "vehicles.py", "grass.py", "cams.py"]:
    g = {"LIB": os.path.join(D, "lib.py"), "SKY_ROT": 0, "__name__": "nm"}
    try:
        exec(open(os.path.join(D, s), encoding="utf-8").read(), g)
        print(f"[lib] {s}: {g.get('result')}")
    except Exception:
        traceback.print_exc(); sys.exit(1)

sc = bpy.context.scene
sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 8
try:
    sc.eevee.use_raytracing = False
except Exception:
    pass

# 2) catálogos (ids fixos para não mudarem entre builds)
CATS = {
    "Cenarios": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0001",
    "Cenarios/Cameras": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0002",
    "Ambiente": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0003",
    "Props/Natureza": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0004",
    "Props/Mobiliario": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0005",
    "Props/Veiculos": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0006",
    "Construcoes/Casas": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0007",
    "Construcoes/Detalhes": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0008",
    "Personagens": "2b6f0d4e-6d0a-4c51-9a3e-0e5c7a1f0009",
}
cats_path = os.path.join(LIBDIR, "blender_assets.cats.txt")
with open(cats_path, "w", encoding="utf-8") as f:
    f.write("# Catálogos da biblioteca Neste Mundo (gerado por build_library.py)\nVERSION 1\n\n")
    for path, cid in CATS.items():
        f.write(f"{cid}:{path}:{path.replace('/', '-')}\n")

def mark(idb, cat, desc="", tags=()):
    idb.asset_mark()
    idb.asset_data.catalog_id = CATS[cat]
    idb.asset_data.description = desc
    for t in tags:
        idb.asset_data.tags.new(t, skip_if_exists=True)

# 3) agrupa o cenário
top = bpy.data.collections.new("CENARIO_ESCOLA")
sc.collection.children.link(top)
for name in ["Luz", "Rua", "Escola", "Bairro", "Veiculos", "Grama3D"]:
    c = bpy.data.collections.get(name)
    if c:
        sc.collection.children.unlink(c)
        top.children.link(c)
mark(top, "Cenarios", "Escola Vale Verde: prédio, portão com arco, pátio, rua, bairro, ônibus e sol. Frente da escola em y=97..100; rua ao longo de X em y=0.", ("escola", "rua", "dia"))
cams = bpy.data.collections.get("Cameras")
if cams:
    mark(cams, "Cenarios/Cameras", "Câmeras de referência: rua, portão, aérea, pátio, cerca.", ("camera",))
w = sc.world
w.name = "Ceu_Dia_Nuvens"
mark(w, "Ambiente", "Céu HDRI de dia com nuvens (Poly Haven, CC0).", ("ceu", "dia"))

for n, cat, desc in [("arvore_a", "Props/Natureza", "Árvore redonda, copa em tufos com folhas 3D"), ("arvore_b", "Props/Natureza", "Árvore alta verde-clara, folhas 3D"),
                     ("arvore_c", "Props/Natureza", "Árvore grande e aberta, galhos à vista, folhas 3D"), ("arvore_d", "Props/Natureza", "Árvore pequena, folhas 3D"),
                     *[(f"arvore_{k}_longe", "Props/Natureza", f"Versão leve da arvore_{k}, para fundos e florestas") for k in "abcd"],
                     ("arbusto", "Props/Natureza", "Arbusto com folhas 3D"), ("banco", "Props/Mobiliario", "Banco de praça"),
                     ("poste", "Props/Mobiliario", "Poste com globo"), ("onibus", "Props/Veiculos", "Ônibus escolar amarelo"),
                     ("janela_a", "Construcoes/Detalhes", "Janela de escola com desenhos"),
                     ("janela_b", "Construcoes/Detalhes", "Janela de escola com desenhos"),
                     ("janela_c", "Construcoes/Detalhes", "Janela de escola com desenhos")]:
    c = bpy.data.collections.get(n)
    if c:
        mark(c, cat, desc)
for c in bpy.data.collections:
    if c.name.startswith("carro"):
        mark(c, "Props/Veiculos", "Carro")
    elif c.name.startswith("casa_"):
        mark(c, "Construcoes/Casas", "Casa de madeira do bairro")

# 4) salva com caminhos relativos
out = os.path.join(LIBDIR, "escola.blend")
bpy.data.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=out)
bpy.ops.file.make_paths_relative()
bpy.ops.wm.save_as_mainfile(filepath=out)
abs_left = [i.filepath for i in bpy.data.images if i.filepath and not i.filepath.startswith("//") and i.source == "FILE"]
print(f"[lib] salvo {out}; assets: {sum(1 for c in bpy.data.collections if c.asset_data)} coleções + céu; caminhos absolutos restantes: {abs_left}")
