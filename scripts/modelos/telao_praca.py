"""Telão gigante da praça (episódio "Não acredite nas estátuas"): tela 16:9 de 24 × 13,5 sobre duas torres de treliça,
caixas de som, faixa de LED e sapatas de concreto. Construído na origem (frente -Y); na praca_festival vai em (0, 34, 0.25),
entre o coreto e a prefeitura. A tela `tp_tela` tem UV 0..1 para o vídeo ao vivo (canvas no three.js)."""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "telao_praca"
NOME_COLECAO = "PROP_TELAO_PRACA"
CATALOGO = "Props/Cenario"
DESCRICAO = "Telão gigante 16:9 (tela 24 × 13,5) sobre torres de treliça, com caixas de som e LED. Tela com UV 0..1."
TAGS = ("telao", "tela", "praca", "transmissao")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)


def seg(bm, a, b, r, n=6):
    a, b = Vector(a), Vector(b); d = b - a
    z = d.normalized(); x = z.orthogonal().normalized(); y = z.cross(x)
    ring = [[bm.verts.new(p + (x * math.cos(2 * math.pi * i / n) + y * math.sin(2 * math.pi * i / n)) * r) for i in range(n)] for p in (a, b)]
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((ring[0][i], ring[0][j], ring[1][j], ring[1][i]))


def construir(C):
    aco = mat_flat("tp_aco", (0.2, 0.21, 0.23), rough=0.4, metal=0.85)
    preto = mat_flat("tp_moldura", (0.03, 0.03, 0.035), rough=0.35, metal=0.3)
    tela = mat_flat("tp_tela", (0.05, 0.08, 0.12), rough=0.15, emit=(0.25, 0.45, 0.8), emit_str=1.2)
    led = mat_flat("tp_led", (0.3, 0.75, 1.0), emit=(0.3, 0.75, 1.0), emit_str=6.0)
    conc = mat_pbr("tp_concreto", "concrete", tile=3)
    som = mat_flat("tp_caixa_som", (0.06, 0.06, 0.065), rough=0.7)
    tela_tec = mat_flat("tp_tela_som", (0.12, 0.12, 0.13), rough=0.9)
    W, H, Z0 = 24.0, 13.5, 9.0
    # torres de treliça (4 montantes + travessas em X)
    bm = bmesh.new()
    for sx in (-1, 1):
        cx = sx * (W / 2 - 3.5)
        cs = [(cx - 1, 2.8), (cx + 1, 2.8), (cx + 1, 4.8), (cx - 1, 4.8)]
        for (x, y) in cs:
            seg(bm, (x, y, 0.6), (x, y, Z0 + H * 0.6), 0.14)
        for z in [0.6 + 2.0 * k for k in range(int((Z0 + H * .6) / 2))]:
            for i in range(4):
                a, b = cs[i], cs[(i + 1) % 4]
                seg(bm, (a[0], a[1], z), (b[0], b[1], z + 2.0), 0.07)
                seg(bm, (a[0], a[1], z), (b[0], b[1], z), 0.07)
    mesh_obj("tp_torres", bm, aco, C)
    for sx in (-1, 1):
        box(f"tp_sapata_{'ed'[sx > 0]}", (sx * (W / 2 - 3.5) - 1.6, 2.2, 0), (sx * (W / 2 - 3.5) + 1.6, 5.4, 0.6), conc, C, bev=0.06)
    # moldura + tela (UV 0..1, face para -Y)
    box("tp_moldura", (-W / 2 - .6, 1.0, Z0 - .6), (W / 2 + .6, 2.2, Z0 + H + .6), preto, C, bev=.15)
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    vs = [bm.verts.new(p) for p in ((-W / 2, .95, Z0), (W / 2, .95, Z0), (W / 2, .95, Z0 + H), (-W / 2, .95, Z0 + H))]
    f = bm.faces.new((vs[0], vs[1], vs[2], vs[3]))
    for l, u in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        l[uv].uv = u
    if f.normal.y > 0:
        f.normal_flip()
    mesh_obj("tp_tela", bm, tela, C)
    # faixa de LED em volta + painel traseiro com aletas
    boxes("tp_led", [((-W / 2 - .5, .9, Z0 - .5), (W / 2 + .5, 1.0, Z0 - .35)), ((-W / 2 - .5, .9, Z0 + H + .35), (W / 2 + .5, 1.0, Z0 + H + .5))], led, C)
    boxes("tp_travessa", [((-W / 2 + 1.5, 2.2, Z0 + 1.0), (W / 2 - 1.5, 2.8, Z0 + 1.6)), ((-W / 2 + 1.5, 2.2, Z0 + H - 1.6), (W / 2 - 1.5, 2.8, Z0 + H - 1.0))], aco, C)
    boxes("tp_aletas", [((-W / 2 + .5 + k * 1.2, 2.2, Z0 + .5), (-W / 2 + .9 + k * 1.2, 2.6, Z0 + H - .5)) for k in range(20)], aco, C)
    # caixas de som penduradas nas laterais
    for sx in (-1, 1):
        x0 = sx * (W / 2 + 1.4)
        for k in range(3):
            z = Z0 + H - 2.2 - k * 2.1
            box(f"tp_som_{'ed'[sx > 0]}_{k}", (x0 - 1.1, -.2, z - 1.0), (x0 + 1.1, 1.8, z + 1.0), som, C, bev=.08)
            box(f"tp_som_{'ed'[sx > 0]}_{k}_grade", (x0 - .95, -.24, z - .85), (x0 + .95, -.2, z + .85), tela_tec, C)
    # cabos descendo pela torre
    bm = bmesh.new()
    seg(bm, (W / 2 - 2.4, 3.0, Z0), (W / 2 - 2.4, 3.0, 0.6), .12); seg(bm, (-W / 2 + 2.4, 3.0, Z0), (-W / 2 + 2.4, 3.0, 0.6), .12)
    mesh_obj("tp_cabos", bm, preto, C)


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
