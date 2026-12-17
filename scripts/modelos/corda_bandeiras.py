"""Corda de bandeiras: panos dos países do Torneio torcidos e amarrados em sequência, com nós.
Uso: blender -b --factory-startup --python scripts/rascunho/corda_bandeiras.py -- [--saida ...]
Dois estados (cada um uma malha, um material por bandeira):
- `corda_esticada`: reta de x 0 a 30, z 0 (origem na ponta x 0; estique/encurte no eixo X);
- `corda_solta`: caída no chão em S, em y 6 (ponta em x 0).
Nós `corda_no_<i>` separados (esferas achatadas) só na esticada; na solta fazem parte da malha."""
import bpy, bmesh, os, sys, math, argparse
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "corda_bandeiras"
NOME_COLECAO = "PROP_CORDA_BANDEIRAS"
CATALOGO = "Props/Personagem"
DESCRICAO = "Corda feita de 8 bandeiras torcidas e amarradas (Torneio): corda_esticada (30 de comprimento) e corda_solta (no chão)"
TAGS = ("corda", "bandeira", "torneio")
PAISES = ["leo", "deserto", "gelo", "floresta", "vulcao", "mar", "montanha", "ceu"]
TEXB = os.path.join(ROOT, "biblioteca", "texturas", "bandeiras")
R, SEG_LEN, NRING = 0.24, 30.0 / 8, 10

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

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


M_NO = mat_flat("corda_no", (0.92, 0.88, 0.78), rough=0.85)
MATS = [mat_pano(p) for p in PAISES] + [M_NO]


def corda(nome, path_fn, n=240, nos_na_malha=False):
    """path_fn(t) -> (x,y,z), t em 0..1. Tubo torcido: o UV gira ao longo do comprimento (pano enrolado)."""
    from mathutils import Vector
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    P = [Vector(path_fn(i / n)) for i in range(n + 1)]
    rings = []
    up = Vector((0, 0, 1))
    for i, p in enumerate(P):
        tg = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized()
        a = up if abs(tg.dot(up)) < 0.9 else Vector((0, 1, 0))
        nx = tg.cross(a).normalized(); ny = tg.cross(nx).normalized()
        t = i / n; seg = min(int(t * 8), 7); lt = t * 8 - seg
        # estrangula perto dos nós (pano amarrado) e incha no nó
        knot = min(lt, 1 - lt)
        r = R * (0.75 + 0.25 * min(1, knot * 10))
        if nos_na_malha and knot < 0.03 and 0 < seg * 8 + lt:
            r = R * 1.9
        rings.append([bm.verts.new(p + (nx * math.cos(2 * math.pi * k / NRING) + ny * math.sin(2 * math.pi * k / NRING)) * r)
                      for k in range(NRING)])
    for i in range(n):
        t = (i + 0.5) / n; seg = min(int(t * 8), 7); lt0 = i / n * 8 - seg; lt1 = (i + 1) / n * 8 - seg
        for k in range(NRING):
            f = bm.faces.new((rings[i][k], rings[i][(k + 1) % NRING], rings[i + 1][(k + 1) % NRING], rings[i + 1][k]))
            f.material_index = seg
            f.smooth = True
            # torção: v percorre o pano inteiro uma vez por volta, deslocado ao longo do comprimento
            for lp, (ii, kk, lt) in zip(f.loops, ((i, k, lt0), (i, k + 1, lt0), (i + 1, k + 1, lt1), (i + 1, k, lt1))):
                lp[uv].uv = (min(1, max(0, lt)), (kk / NRING + lt * 1.5) % 1.0001)
    ob = mesh_obj(nome, bm, MATS, C, smooth=True)
    return ob


esticada = corda("corda_esticada", lambda t: (30 * t, 0, 0))
for k in range(1, 8):
    sphere(f"corda_no_{k}", (k * SEG_LEN, 0, 0), R * 1.7, M_NO, C, sub=2, scale=(0.8, 1, 1))
solta = corda("corda_solta", lambda t: (26 * t, 6 + 3.0 * math.sin(t * 2 * math.pi * 1.2), R + 0.02), nos_na_malha=True)

mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
