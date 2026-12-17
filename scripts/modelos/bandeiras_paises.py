"""Bandeiras dos 8 países fictícios do Torneio: mastro + pano subdividido (UV 0..1, ondulável no three.js).
Uso: blender -b --factory-startup --python scripts/rascunho/bandeiras_paises.py -- [--saida ...]
Cada bandeira: `bandeira_<pais>_mastro` (base em z 0) e `bandeira_<pais>_pano` (origem no topo do mastro,
pano no plano XZ crescendo para +X e para baixo). Fileira ao longo de X, a cada 8."""
import bpy, bmesh, os, sys, math, argparse, subprocess
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "bandeiras_paises"
NOME_COLECAO = "PROP_BANDEIRAS_PAISES"
CATALOGO = "Props/Cenario"
DESCRICAO = "8 bandeiras de países fictícios (leo, gelo, deserto, floresta, vulcao, mar, montanha, ceu): mastro 9 + pano 4,2 × 2,8"
TAGS = ("bandeira", "pais", "torneio")
PAISES = ["leo", "gelo", "deserto", "floresta", "vulcao", "mar", "montanha", "ceu"]
TEXB = os.path.join(ROOT, "biblioteca", "texturas", "bandeiras")
PW, PH, MH = 4.2, 2.8, 9.0

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
if not all(os.path.exists(os.path.join(TEXB, p + ".png")) for p in PAISES):
    tx = os.path.join(SCRIPTS, "modelos", "bandeiras_paises_texturas.py")
    if not os.path.exists(tx):
        tx = os.path.join(SCRIPTS, "rascunho", "bandeiras_paises_texturas.py")
    exec(open(tx, encoding="utf-8").read(), {"__file__": tx, "__name__": "tx"})

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)


def mat_pano(p):
    m = bpy.data.materials.get(f"band_{p}")
    if m:
        return m
    m = bpy.data.materials.new(f"band_{p}"); m.use_nodes = True
    b = principled(m); b.inputs["Roughness"].default_value = 0.85
    t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.projection = "FLAT"
    t.image = bpy.data.images.load(os.path.join(TEXB, p + ".png"), check_existing=True)
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"])
    return m


def pano(nome, mat, c, nx=16, nz=10):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    V = [[bm.verts.new((PW * i / nx, 0, -PH * k / nz)) for i in range(nx + 1)] for k in range(nz + 1)]
    for k in range(nz):
        for i in range(nx):
            f = bm.faces.new((V[k + 1][i], V[k + 1][i + 1], V[k][i + 1], V[k][i]))
            for lp, (a, b) in zip(f.loops, ((i, k + 1), (i + 1, k + 1), (i + 1, k), (i, k))):
                lp[uv].uv = (a / nx, 1 - b / nz)
    ob = mesh_obj(nome, bm, mat, c, smooth=True)
    ob.data.materials[0].use_backface_culling = False
    return ob


M_MASTRO = mat_flat("band_mastro", (0.86, 0.84, 0.8), rough=0.45)
M_PONTA = mat_flat("band_ponta", (0.85, 0.62, 0.22), rough=0.35, metal=1.0)
for i, p in enumerate(PAISES):
    x = i * 8.0
    m = cyl(f"bandeira_{p}_mastro", 0, 0, 0, MH, 0.13, 0.11, M_MASTRO, C, seg=12)
    sphere(f"_ponta_{p}", (0, 0, MH + 0.18), 0.24, M_PONTA, C, sub=2)
    join([m, bpy.data.objects[f"_ponta_{p}"]], f"bandeira_{p}_mastro")
    m.location.x = x
    pn = pano(f"bandeira_{p}_pano", mat_pano(p), C)
    pn.location = (x + 0.1, 0, MH - 0.1)
    # leve ondulação de repouso (o three.js anima por cima)
    for v in pn.data.vertices:
        v.co.y = 0.22 * math.sin(v.co.x * 1.6) * (v.co.x / PW)

mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
