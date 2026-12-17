"""CAPA DO VILÃO: capa preta longa de bordas rasgadas + capuz (erguido e abaixado) para vestir um avatar R6
(figurante, protagonista ou pai). Peças já no espaço do avatar (de pé na origem, frente para -Y):
- `capa_corpo` (prenda ao osso `tronco`), `capa_fecho` (broche de prata no peito, osso `tronco`);
- `capuz_erguido` (osso `cabeca`): cobre a cabeça e deixa a zona do rosto livre (±50° da frente);
- `capuz_abaixado` (osso `tronco`): capuz caído nas costas, para a revelação. Mostre só um dos dois capuzes.
Material `capa_tecido` (plástico fosco preto-arroxeado; troque a cor clonando) e `capa_forro` (roxo escuro).
Uso: python3.11 scripts/rascunho/capa_vilao.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "capa_vilao"
NOME_COLECAO = "PROP_CAPA_VILAO"
CATALOGO = "Props/Personagem"
DESCRICAO = "Capa preta longa de bordas rasgadas com capuz erguido/abaixado e broche, no espaço do avatar R6 (frente -Y)."
TAGS = ("capa", "vilao", "capuz", "roupa", "magia")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
rnd = random.Random(5)

M_TEC = mat_flat("capa_tecido", (0.035, 0.03, 0.045), rough=0.62, coat=0.05, spec=0.45)
M_FORRO = mat_flat("capa_forro", (0.16, 0.04, 0.24), rough=0.6, spec=0.45)
M_PRATA = mat_flat("capa_prata", (0.62, 0.64, 0.68), rough=0.35, metal=0.85)
M_PELE = mat_flat("ref_pele", (0.75, 0.55, 0.42), rough=0.6)


def casca_capa():
    """Casca aberta na frente: elipse que abre do ombro (z 4,1) até a barra rasgada (z ~0,35)."""
    bm = bmesh.new()
    na, nz = 44, 22
    a0, a1 = math.radians(-58), math.radians(238)          # abre na frente (-Y = 270°)
    linhas = []
    for j in range(nz + 1):
        t = j / nz
        z = 4.15 - t * 3.75
        rx = 2.18 + 0.35 * math.sqrt(t) + 0.3 * t          # ombro largo, alarga para baixo
        ry = 0.86 + 0.4 * math.sqrt(t) + 0.3 * t
        linha = []
        for i in range(na + 1):
            u = i / na; a = a0 + (a1 - a0) * u
            ond = 0.07 * math.sin(a * 7 + t * 2) * t        # dobras do tecido
            x = (rx + ond) * math.cos(a); y = (ry + ond * 0.6) * math.sin(a)
            zz = z
            if j == nz:                                      # barra rasgada em zigue-zague
                zz = z + (0.0 if i % 2 == 0 else 0.42 + 0.25 * rnd.random())
            linha.append(bm.verts.new((x, y, zz)))
        linhas.append(linha)
    for j in range(nz):
        for i in range(na):
            bm.faces.new((linhas[j][i], linhas[j][i + 1], linhas[j + 1][i + 1], linhas[j + 1][i]))
    top = linhas[0]                                          # gola sobre os ombros
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj("capa_corpo", bm, [M_TEC, M_FORRO], C, smooth=True)
    md = o.modifiers.new("esp", "SOLIDIFY"); md.thickness = 0.07; md.offset = 1.0; md.material_offset = 1
    return o


casca_capa()
# ombreira (gola) por cima dos ombros
bm = bmesh.new(); na = 40
for k, (rx, ry, z) in enumerate([(1.6, 0.82, 4.15), (1.25, 0.72, 4.42), (0.9, 0.62, 4.5)]):
    pass
def anel_elipse(name, rx0, ry0, z0, rx1, ry1, z1, mat, a0=-58, a1=238, n=40):
    bm = bmesh.new(); A, B = [], []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        A.append(bm.verts.new((rx0 * math.cos(a), ry0 * math.sin(a), z0)))
        B.append(bm.verts.new((rx1 * math.cos(a), ry1 * math.sin(a), z1)))
    for i in range(n):
        bm.faces.new((A[i], A[i + 1], B[i + 1], B[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm, [M_TEC, M_FORRO], C, smooth=True)
    md = o.modifiers.new("esp", "SOLIDIFY"); md.thickness = 0.07; md.offset = 1.0; md.material_offset = 1
    return o

anel_elipse("capa_gola", 2.2, 0.88, 4.12, 1.0, 0.68, 4.34, M_TEC)
o = cyl("capa_fecho", 0, 0, -0.08, 0.08, 0.26, 0.26, M_PRATA, C, seg=6); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -0.62, 4.02)
cx_ = box("capa_fecho_corrente", (-1.2, -0.62, 4.0), (1.2, -0.57, 4.06), M_PRATA, C)


def capuz(name, abaixado=False):
    """Capuz: casca de elipsoide com ponta para trás e abertura do rosto (±50° da frente)."""
    bm = bmesh.new(); nu, nv = 36, 18
    grid = []
    for j in range(nv + 1):
        v = j / nv                                    # 0 = topo, 1 = base
        phi = math.radians(8 + 112 * v)
        linha = []
        for i in range(nu + 1):
            u = i / nu
            th = math.radians(-90 + 52) + u * math.radians(360 - 104)   # pula a frente (-90° ± 52°)
            r = 0.98
            x = r * math.sin(phi) * math.cos(th); y = r * math.sin(phi) * math.sin(th) * 1.05; z = r * math.cos(phi) * 1.08
            if y > 0.2 and z > 0.3:                    # ponta caída para trás
                y += 0.35 * (z - 0.3); z += 0.08
            linha.append(bm.verts.new((x, y, z + 4.72)))
        grid.append(linha)
    for j in range(nv):
        for i in range(nu):
            bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm, [M_TEC, M_FORRO], C, smooth=True)
    md = o.modifiers.new("esp", "SOLIDIFY"); md.thickness = 0.06; md.offset = 1.0; md.material_offset = 1
    if abaixado:   # tomba para trás sobre as costas
        o.data.transform(__import__("mathutils").Matrix.Translation((0, 0, -4.72)))
        o.rotation_euler = (math.radians(-118), 0, 0); o.location = (0, 0.95, 3.95)
        o.scale = (1.05, 0.75, 0.6)
    return o

capuz("capuz_erguido")
capuz("capuz_abaixado", abaixado=True)
bpy.data.objects["capuz_abaixado"].hide_render = False

# avatar de referência só para a revisão (não é exportado: fica fora da coleção do asset)
REF = coll("REF_AVATAR_REVISAO")
for nm_, mn, mx in [("ref_tronco", (-1, -0.5, 2), (1, 0.5, 4)), ("ref_braco_e", (1.01, -0.49, 2.0), (1.99, 0.49, 4)), ("ref_braco_d", (-1.99, -0.49, 2.0), (-1.01, 0.49, 4)),
                    ("ref_perna_e", (0.01, -0.49, 0), (0.99, 0.49, 2)), ("ref_perna_d", (-0.99, -0.49, 0), (-0.01, 0.49, 2))]:
    box(nm_, mn, mx, M_PELE, REF, bev=0.1)
cyl("ref_cabeca", 0, 0, 4.06, 5.3, 0.74, 0.74, M_PELE, REF, seg=32)

mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
