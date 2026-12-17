"""MONTANHA NEVADA: maciço alpino ao norte da vila (pico ~300 de altura), com cristas, ravinas e penhascos de rocha
cinza (rocha_cinza = rock_face_03 dessaturada) nas faces íngremes, neve (snow_02) nas encostas e transição com
cascalho (snow_03). Na frente, em (0, 300), um nicho onde o GIGANTE DE NEVE fica preso (assento na encosta) e um
anel de cristais de gelo ('cristal_*', material mon_gelo) que o prende. Cordilheira ao fundo (mais baixa resolução).
Uso: python3.11 scripts/modelos/montanha_neve.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "montanha_neve"
NOME_COLECAO = "CENARIO_MONTANHA_NEVE"
CATALOGO = "Cenarios"
DESCRICAO = ("Montanha nevada ao norte da vila (pico ~300), penhascos de rocha cinza, ravinas, nicho do gigante em (0, 300) "
             "com cristais de gelo, cordilheira ao fundo.")
TAGS = ("cenario", "montanha", "neve", "rocha", "gelo", "inverno")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=True)
C = coll(NOME_COLECAO)
rnd = random.Random(7)

M_NEVE = mat_foto("mon_neve", "snow_02", rough=0.7, tint=(0.95, 0.97, 1.0), normal=0.7)
M_CASCALHO = mat_foto("mon_neve_rocha", "snow_03", rough=0.8, tint=(0.95, 0.97, 1.0), normal=0.8)
M_ROCHA = mat_foto("mon_rocha", "rocha_cinza", rough=0.85, tint=(0.8, 0.82, 0.88), normal=1.2)
M_GELO = mat_flat("mon_gelo", (0.62, 0.84, 1.0), rough=0.05, alpha=0.6)

GX, GY = 0.0, 300.0   # centro do nicho do gigante


def altura(x, y):
    def sst(a, b, v):
        u = min(1.0, max(0.0, (v - a) / (b - a))); return u * u * (3 - 2 * u)
    # maciço principal: pico em (20, 600), ombros laterais; sobe a partir de y≈330 (a frente fica livre para o gigante)
    h = 300 * math.exp(-(((x - 20) / 300) ** 2 + ((y - 600) / 240) ** 2))
    h += 180 * math.exp(-(((x + 280) / 170) ** 2 + ((y - 520) / 170) ** 2))
    h += 200 * math.exp(-(((x - 310) / 180) ** 2 + ((y - 540) / 190) ** 2))
    h += 110 * math.exp(-(((x) / 120) ** 2 + ((y - 420) / 70) ** 2))    # contraforte atrás do gigante
    p = Vector((x, y, 0))
    r = 1 - abs(ruido(p, 0.006, 5, 2.0))
    h += 40 * r ** 3 * min(1, h / 140)
    h *= sst(250, 400, y + 25 * ruido(p, 0.01, 2, 8.0))
    h += 7 * ruido(p, 0.015, 4, 5.0) * sst(200, 300, y)
    # pé da montanha emenda com o chão da vila (~6 em y=200) e sobe devagar até o planalto do gigante
    h += 6 + max(0, (y - 200)) * 0.06
    # planalto do gigante: plano e liso em volta de (0, 300)
    d = math.hypot((x - GX) / 85, (y - GY) / 60)
    if d < 1:
        k = sst(0.55, 1.0, d)
        h = (8 + max(0, (y - 200)) * 0.06) * (1 - k) + h * k
    return h - 4


def malha_terreno(nome, x0, x1, y0, y1, nx, ny, f_alt, uv_tam):
    bm = bmesh.new()
    vs = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny
            vs[i, j] = bm.verts.new((x, y, f_alt(x, y)))
    for i in range(nx):
        for j in range(ny):
            bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
    bm.normal_update()
    ob = mesh_obj(nome, bm, [M_NEVE, M_CASCALHO, M_ROCHA], C, smooth=True)
    for p in ob.data.polygons:
        nz = p.normal.z
        c = p.center
        w = ruido(Vector((c.x, c.y, 0)), 0.03, 2, 11.0) * 0.12
        p.material_index = 0   # a mistura neve/rocha por inclinação é feita no three.js (threejs/neve_shader.js)
    uv_caixa(ob, uv_tam)
    return ob


def cristais():
    """Anel de cristais de gelo em volta do nicho (prendem o gigante)."""
    bm = bmesh.new()
    for k in range(46):
        a = rnd.uniform(0, math.tau)
        rr = rnd.uniform(52, 75)
        x = GX + rr * math.cos(a); y = GY + rr * 0.7 * math.sin(a)
        L = rnd.uniform(14, 40); R = rnd.uniform(3, 7)
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=R, radius2=R * 0.15, depth=L)
        rx = rnd.uniform(-0.5, 0.5); ry = rnd.uniform(-0.5, 0.5)
        from mathutils import Euler
        M = Euler((rx, ry, rnd.uniform(0, 6.28))).to_matrix()
        for v in g["verts"]:
            v.co = M @ (v.co + Vector((0, 0, L / 2))) + Vector((x, y, altura(x, y) - 3))
    ob = mesh_obj("cristais_gelo", bm, M_GELO, C, smooth=False)
    return ob


def construir():
    malha_terreno("montanha", -620, 620, 200, 860, 300, 170, altura, 30)
    # cordilheira ao fundo (silhueta)
    def fundo(x, y):
        h = 260 + 160 * ruido(Vector((x, 0, 0)), 0.004, 4, 21.0) + 120 * (1 - abs(ruido(Vector((x, y, 0)), 0.006, 3, 4.0)))
        return h * min(1, (y - 820) / 140) - 10
    malha_terreno("cordilheira", -1600, 1600, 820, 1300, 160, 30, fundo, 60)
    cristais()


construir()
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
