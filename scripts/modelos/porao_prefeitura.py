"""Porão secreto da prefeitura: salão de pedra com arcos, centenas de estátuas e a oficina do escultor ao fundo.
Origem no centro do piso; entrada (porta + escada) em -Y, oficina em +Y. Duto de ar sai na parede oeste."""
import bpy, bmesh, os, sys, math, argparse, random
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "porao_prefeitura"
NOME_COLECAO = "CENARIO_PORAO_PREFEITURA"
CATALOGO = "Cenarios"
DESCRICAO = "Porão de pedra da prefeitura: salão com arcos e lampiões, ~150 estátuas em fileiras, oficina do escultor ao fundo, porta com escada e saída do duto de ar."
TAGS = ("porao", "estatuas", "oficina", "escultor", "suspense")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
RND = random.Random(11)

X0, X1, Y0, Y1, HT = -30.0, 30.0, -44.0, 64.0, 15.0   # salão


def arco(bm, cx, y0, y1, z0, r, w, eixo="Y"):
    """arco semicircular de pedra (aduelas) ligando dois pilares; eixo = direção do vão."""
    n = 12
    for i in range(n):
        a0, a1 = math.pi * i / n, math.pi * (i + 1) / n
        for (aa, bb) in ((a0, a1),):
            pts = []
            for a in (aa, bb):
                for rr in (r, r + 1.1):
                    pts.append((math.cos(a) * rr, math.sin(a) * rr))
            vs = []
            for side in (-w / 2, w / 2):
                for (u, v) in pts:
                    if eixo == "Y":
                        vs.append(bm.verts.new((cx + side, (y0 + y1) / 2 + u, z0 + v)))
                    else:
                        vs.append(bm.verts.new(((y0 + y1) / 2 + u, cx + side, z0 + v)))
            q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
            for f in q:
                bm.faces.new([vs[k] for k in f])


def construir(C):
    pedra = mat_pbr("pp_pedra", "stone_wall", tile=5, tint=(0.78, 0.66, 0.5), tint_fac=0.35, val=0.95)
    piso = mat_pbr("pp_piso", "cobblestone_floor_04", tile=4, tint=(0.75, 0.64, 0.5), tint_fac=0.3, val=0.85)
    tijolo = mat_pbr("pp_abobada", "castle_brick_01", tile=4, val=0.7)
    viga = mat_pbr("pp_viga", "dark_wooden_planks", tile=3)
    porta_m = mat_pbr("pp_porta", "medieval_wood", tile=3)
    ferro = mat_flat("pp_ferro", (0.06, 0.06, 0.065), rough=0.45, metal=0.8)
    chama = mat_flat("pp_lampiao_chama", (1.0, 0.7, 0.35), emit=(1.0, 0.62, 0.28), emit_str=10.0)
    vidro_l = mat_flat("pp_lampiao_vidro", (1.0, 0.85, 0.6), emit=(1.0, 0.75, 0.45), emit_str=2.0, alpha=0.5)
    po = mat_flat("pp_po_pedra", (0.72, 0.7, 0.66), rough=0.95)
    lona = mat_flat("pp_lona", (0.55, 0.5, 0.42), rough=0.9)
    escuro = mat_flat("pp_duto_escuro", (0.01, 0.01, 0.01), rough=1.0)
    grade = mat_flat("pp_duto_grade", (0.35, 0.36, 0.37), rough=0.4, metal=0.7)

    # piso, paredes, teto
    box("pp_piso", (X0 - 2, Y0 - 2, -0.5), (X1 + 2, Y1 + 2, 0), piso, C)
    boxes("pp_paredes", [((X0 - 2, Y0 - 2, 0), (X0, Y1 + 2, HT)), ((X1, Y0 - 2, 0), (X1 + 2, Y1 + 2, HT)),
                         ((X0, Y1, 0), (X1, Y1 + 2, HT)),
                         ((X0, Y0 - 2, 0), (-4.5, Y0, HT)), ((4.5, Y0 - 2, 0), (X1, Y0, HT)), ((-4.5, Y0 - 2, 9), (4.5, Y0, HT))],
          pedra, C)
    box("pp_teto", (X0 - 2, Y0 - 2, HT), (X1 + 2, Y1 + 2, HT + 1.5), tijolo, C)
    bm = bmesh.new()
    for y in range(int(Y0) + 4, int(Y1), 8):
        t = bmesh.ops.create_cube(bm, size=1.0)
        for v in t["verts"]:
            v.co = Vector((v.co.x * (X1 - X0), y + v.co.y * 0.9, HT - 0.6 + v.co.z * 1.2))
    mesh_obj("pp_vigas", bm, viga, C)
    # pilares + arcos (duas fileiras em x = ±11)
    bm = bmesh.new(); bma = bmesh.new()
    ys = list(range(int(Y0) + 8, int(Y1) - 2, 12))
    for x in (-11, 11):
        for y in ys:
            t = bmesh.ops.create_cube(bm, size=1.0)
            for v in t["verts"]:
                v.co = Vector((x + v.co.x * 2.2, y + v.co.y * 2.2, (v.co.z + .5) * 9.0))
            t = bmesh.ops.create_cube(bm, size=1.0)
            for v in t["verts"]:
                v.co = Vector((x + v.co.x * 2.8, y + v.co.y * 2.8, 9.0 + v.co.z * .6))
        for a, b in zip(ys, ys[1:]):
            arco(bma, x, a + 1.1, b - 1.1, 9.0, (b - a - 2.2) / 2, 2.0, "Y")
    for y in ys:
        arco(bma, y, -11 + 1.1, 11 - 1.1, 9.0, (22 - 2.2) / 2 - 1.0, 1.6, "X")
    mesh_obj("pp_pilares", bm, pedra, C)
    mesh_obj("pp_arcos", bma, pedra, C)

    # porta + escada (entrada sul)
    box("pp_porta_batente", (-5.2, Y0 - 0.6, 0), (5.2, Y0 + 0.4, 9.6), viga, C, bev=0.1)
    o = box("pp_porta_folha", (-4.4, Y0 - 3.0, 0), (4.4, Y0 - 2.6, 8.8), porta_m, C, bev=0.06)
    bm = bmesh.new()
    for i in range(10):
        t = bmesh.ops.create_cube(bm, size=1.0)
        for v in t["verts"]:
            v.co = Vector((v.co.x * 8.8, Y0 - 3.4 - i * 1.4 + v.co.y * 1.4, (v.co.z + .5) * (0.8 * (i + 1))))
    mesh_obj("pp_escada", bm, pedra, C)

    # saída do duto (parede oeste, alto)
    box("pp_duto_boca", (X0 - 0.4, -30, 10.2), (X0 + 0.6, -26, 13.2), grade, C, bev=0.05)
    box("pp_duto_fundo", (X0 - 1.9, -29.6, 10.5), (X0 + 0.05, -26.4, 12.9), escuro, C)
    o = box("pp_duto_grade_caida", (X0 + 3, -29.5, 0.02), (X0 + 6.2, -26.5, 0.18), grade, C)
    o.rotation_euler = (0, 0, 0.4)

    # lampiões nas paredes e pendurados no corredor central
    lamp_pos = [(X0 + 0.8, y, 7.5) for y in range(int(Y0) + 6, int(Y1) - 4, 12)] + [(X1 - 0.8, y, 7.5) for y in range(int(Y0) + 12, int(Y1) - 4, 12)] \
        + [(0, y, 10.5) for y in (-30, -10, 10, 30, 48)]
    for k, (x, y, z) in enumerate(lamp_pos):
        box(f"pp_lampiao_{k}_caixa", (x - .45, y - .45, z - .7), (x + .45, y + .45, z + .7), vidro_l, C)
        sphere(f"pp_lampiao_{k}_chama", (x, y, z - .1), .28, chama, C, sub=1)
        box(f"pp_lampiao_{k}_tampa", (x - .6, y - .6, z + .7), (x + .6, y + .6, z + .95), ferro, C)
        if z > 10:
            cyl(f"pp_lampiao_{k}_corrente", x, y, z + .95, HT - .6, .05, .05, ferro, C, seg=5)
        L = bpy.data.lights.new(f"pp_luz_{k}", "POINT"); L.energy = 2600 if z > 10 else 1500; L.color = (1.0, 0.62, 0.3)
        L.shadow_soft_size = .4
        ob = bpy.data.objects.new(f"pp_luz_{k}", L); ob.location = (x, y, z - .3); C.objects.link(ob)

    # fileiras de estátuas (corredores laterais + fundo)
    lib_est = os.path.join(ROOT, "biblioteca", "estatuas_pedra.blend")
    with bpy.data.libraries.load(lib_est, link=False) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith("estatua_") and "partida" not in n]
    poses = [o for o in dst.objects if o]
    k = 0
    def est(x, y, rz):
        nonlocal k
        s = poses[(k * 7 + RND.randint(0, 3)) % len(poses)]
        n = s.copy(); n.data = s.data; n.name = f"pp_estatua_{k:03d}"
        n.location = (x, y, 0); n.rotation_euler = (0, 0, rz + RND.uniform(-.2, .2)); C.objects.link(n); k += 1
    for y in range(int(Y0) + 6, int(Y1) - 20, 5):
        for xs, rz in ((-1, math.pi / 2), (1, -math.pi / 2)):
            for xi in (15.5, 20.5, 25.5):
                if RND.random() < .08:
                    continue
                est(xs * xi, y + RND.uniform(-.5, .5), rz)
    for y in range(int(Y0) + 10, int(Y1) - 34, 6):          # corredor central: fileira dos dois lados, de frente para o meio
        if any(abs(y - yy) < 2.6 for yy in ys):
            continue
        est(-6.2, y, math.pi / 2); est(6.2, y, -math.pi / 2)
    for y in range(int(Y1) - 18, int(Y1) - 2, 5):           # fundo: além da oficina
        for x in range(-26, 27, 5):
            if abs(x) < 9:
                continue
            est(x + RND.uniform(-.4, .4), y, math.pi)
    for o in poses:
        if not o.users_collection:
            bpy.data.objects.remove(o)

    # oficina do escultor (fundo, corredor central)
    OX, OY = 0.0, 40.0
    with bpy.data.libraries.load(os.path.join(ROOT, "biblioteca", "velha_pedreira.blend"), link=False) as (src, dst):
        dst.objects = ["bancada_ferramentas"]
    bt = dst.objects[0]
    if bt:
        bt.name = "pp_bancada_ferramentas"; bt.location = (OX + 6, OY + 2, 0); bt.rotation_euler = (0, 0, -math.pi / 2); C.objects.link(bt)
    cyl("pp_tablado", OX, OY - 4, 0, 0.5, 4.2, 4.2, pedra, C, seg=32)      # onde fica a estátua em trabalho
    e = bpy.data.objects.new("pp_estatua_trabalho_slot", None); e.location = (OX, OY - 4, 0.5); e.empty_display_size = 2.5; C.objects.link(e)
    bm = bmesh.new()
    for i in range(40):                                           # lascas e pó em volta do tablado
        a = RND.uniform(0, 2 * math.pi); r = RND.uniform(3.5, 6.5); s = RND.uniform(.12, .35)
        t = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=s)
        for v in t["verts"]:
            v.co = Vector((v.co.x, v.co.y, v.co.z * .6)) + Vector((OX + r * math.cos(a), OY - 4 + r * math.sin(a), s * .3))
    mesh_obj("pp_lascas", bm, po, C)
    cyl("pp_po_monte", OX - 5.5, OY - 1, 0, .9, 2.0, .3, po, C, seg=20)
    # andaime simples ao lado
    bm = bmesh.new()
    for (x, y) in ((-6.5, OY - 8), (-3.5, OY - 8), (-6.5, OY - 5), (-3.5, OY - 5)):
        t = bmesh.ops.create_cube(bm, size=1.0)
        for v in t["verts"]:
            v.co = Vector((x + v.co.x * .3, y + v.co.y * .3, (v.co.z + .5) * 5.5))
    t = bmesh.ops.create_cube(bm, size=1.0)
    for v in t["verts"]:
        v.co = Vector((-5 + v.co.x * 3.6, OY - 6.5 + v.co.y * 3.6, 3.6 + v.co.z * .25))
    mesh_obj("pp_andaime", bm, viga, C)
    # estátuas cobertas por lona (prontas para sair)
    for i, (x, y) in enumerate(((8, OY - 10), (11, OY - 6), (-9, OY - 12))):
        cyl(f"pp_estatua_coberta_{i}", x, y, 0, 6.2, 2.0, 1.1, lona, C, seg=14)
        sphere(f"pp_estatua_coberta_{i}_topo", (x, y, 6.2), 1.15, lona, C, sub=2, scale=(1, 1, .6))

    # câmeras
    CC = coll("CAM_PORAO_PREFEITURA")
    def cam(nome, pos, alvo, lens=24):
        cd = bpy.data.cameras.new(nome); cd.lens = lens
        o = bpy.data.objects.new(nome, cd); o.location = pos
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        CC.objects.link(o)
    cam("cam_pp_duto", (X0 + 1.5, -28, 11.5), (10, 10, 2), 18)
    cam("cam_pp_corredor", (0, -36, 4.5), (0, 40, 4), 22)
    cam("cam_pp_fileira", (-13, -20, 3.5), (-24, 30, 3), 24)
    cam("cam_pp_oficina", (4, OY - 14, 4), (OX, OY - 4, 4.5), 24)
    cam("cam_pp_porta", (0, OY - 14, 5), (0, Y0, 5), 24)


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
