"""CAMPO DE MILHO (cenário rural aberto para perseguição e clímax, reaproveitando `espantalho`, `arvore_a..d` e `arbusto` da biblioteca).
Uso: blender -b --factory-startup --python scripts/rascunho/campo_milho.py -- [--saida ...]
Regras: origem (0,0,0) no centro da clareira, chão em z=0, frente para -Y; unidades da skill (avatar ~5,3).
Reaproveita `PROP_ESPANTALHO` (biblioteca/espantalho.blend), `arvores_lib.py` (`arvore_a..d`, `_longe`, `arbusto`) e texturas PBR de `tex/`."""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector, Matrix, noise

D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "arvores_lib.py"), encoding="utf-8").read())

NOME = "campo_milho"
NOME_COLECAO = "CENARIO_CAMPO_MILHO"
CATALOGO = "Cenarios"
DESCRICAO = "Campo de milho extenso com clareira central gramada, estrada de terra, espantalho e árvores/arbustos detalhados reaproveitados da biblioteca, cercas, fardos de feno, celeiro vermelho, silo, moinho e colinas verdes 360°."
TAGS = ("cenario", "campo", "milho", "milharal", "fazenda", "espantalho", "climax")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
CAMS = coll("CAM_CAMPO_MILHO", C)
SRC = hidden_coll("CM_FONTES")

rnd = random.Random(42)

# ---------- materiais PBR fotorrealistas (Poly Haven de tex/) ----------
M_SOLO_MILHO = mat_pbr("cm_solo_milho", "farm_furrows", tile=10.0, tint=(0.80, 0.72, 0.56), tint_fac=0.50, rough_add=0.15, bump=0.9)
M_GRAMA_VERDE = mat_pbr("cm_grama_verde", "leafy_grass", tile=9.0, tint=(0.76, 1.00, 0.50), tint_fac=0.45, sat=1.18, val=0.95, rough_add=0.12, bump=0.8)
M_ESTRADA = mat_pbr("cm_estrada", "gravel_road", tile=5.5, tint=(0.94, 0.85, 0.72), tint_fac=0.35, rough_add=0.08, bump=1.1)
M_COLINA = mat_pbr("cm_colina", "grass_ground", tile=32.0, tint=(0.64, 0.90, 0.42), tint_fac=0.55, sat=1.12, val=0.90, rough_add=0.15, bump=0.6)
M_MADEIRA = mat_pbr("cm_madeira", "weathered_planks", tile=5.0, tint=(0.76, 0.62, 0.46), tint_fac=0.50, rough_add=0.10, bump=0.8)
M_CELEIRO = mat_pbr("cm_celeiro_verm", "wood_planks", tile=7.0, tint=(0.58, 0.14, 0.11), tint_fac=0.85, rough_add=0.12, bump=0.7)
M_TELHADO = mat_pbr("cm_telhado", "roof_slates_02", tile=8.0, tint=(0.35, 0.34, 0.36), tint_fac=0.50, rough_add=0.05, bump=0.8)
M_SILO = mat_pbr("cm_silo_chapa", "corrugated_iron", tile=7.0, tint=(0.78, 0.76, 0.74), tint_fac=0.45, rough_add=0.0, bump=0.7, spec=0.6)
M_FENO = mat_pbr("cm_feno", "withered_grass", tile=3.5, tint=(1.0, 0.82, 0.32), tint_fac=0.70, sat=1.35, val=1.55, rough_add=0.10, bump=0.9)
M_TRONCO = mat_pbr("tronco", "bark_brown_01", tile=3.0, val=0.9, bump=0.5)

# ---------- materiais foscos / orgânicos ----------
M_BRANCO_TRIM = mat_flat("cm_trim_branco", (0.82, 0.79, 0.72), rough=0.75)
M_FERRO = mat_flat("cm_ferro", (0.18, 0.17, 0.16), rough=0.55, metal=0.65)
M_VIDRO_ESC = mat_flat("cm_vidro_esc", (0.08, 0.09, 0.11), rough=0.25, spec=0.6)
M_MILHO_CAULE = mat_flat("cm_milho_caule", (0.24, 0.42, 0.10), rough=0.82, spec=0.20)
M_MILHO_FOLHA1 = mat_flat("cm_milho_folha1", (0.19, 0.40, 0.08), rough=0.80, spec=0.22)
M_MILHO_FOLHA2 = mat_flat("cm_milho_folha2", (0.38, 0.46, 0.11), rough=0.82, spec=0.20)
M_MILHO_ESPIGA = mat_flat("cm_milho_espiga", (0.88, 0.64, 0.12), rough=0.58, spec=0.30)
M_MILHO_PENDAO = mat_flat("cm_milho_pendao", (0.68, 0.52, 0.22), rough=0.86, spec=0.15)
M_TUFO1 = mat_flat("cm_tufo_grama1", (0.17, 0.38, 0.07), rough=0.88, spec=0.15)
M_TUFO2 = mat_flat("cm_tufo_grama2", (0.28, 0.46, 0.10), rough=0.88, spec=0.15)
M_FLOR_AM = mat_flat("cm_flor_am", (0.92, 0.74, 0.14), rough=0.70)
for m in (M_MILHO_CAULE, M_MILHO_FOLHA1, M_MILHO_FOLHA2, M_MILHO_ESPIGA, M_MILHO_PENDAO, M_TUFO1, M_TUFO2):
    m.use_backface_culling = False


def sst(a, b, x):
    t = max(0.0, min(1.0, (x - a) / max(1e-6, b - a)))
    return t * t * (3 - 2 * t)


def altura(x, y):
    r = math.hypot(x, y)
    if r < 140.0:
        return 0.0
    k1 = sst(140.0, 290.0, r)
    k2 = sst(260.0, 720.0, r)
    n1 = noise.noise(Vector((x * 0.0055, y * 0.0055, 1.3)))
    n2 = noise.noise(Vector((x * 0.0028, y * 0.0028, 7.1)))
    return k1 * (12.0 + 14.0 * abs(n1)) + k2 * (58.0 + 52.0 * abs(n2))


def estrada_x(y):
    return 4.5 * math.sin(y * 0.018) * sst(24.0, 70.0, abs(y))


def construir_terreno():
    # Miolo plano (300 x 300): grama verde viva nas margens, pátio do celeiro, acostamentos e bordas da clareira; solo arado sob o milharal!
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UVMap")
    ext, S = 150.0, 4.0
    n = int(2 * ext / S)
    V = {}
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = -ext + i * S, -ext + j * S
            V[i, j] = bm.verts.new((x, y, altura(x, y)))
    for i in range(n):
        for j in range(n):
            cx, cy = -ext + (i + 0.5) * S, -ext + (j + 0.5) * S
            fc = bm.faces.new((V[i, j], V[i + 1, j], V[i + 1, j + 1], V[i, j + 1]))
            fc.smooth = True
            r_c = math.hypot(cx, cy)
            dx_road = abs(cx - estrada_x(cy))
            # Grama verde em torno da clareira, margens da estrada, pátio do celeiro, moinho e borda externa (>112)
            em_grama = (
                r_c > 112.0
                or r_c < 25.5
                or dx_road < 12.5
                or (abs(cy) < 7.0 and abs(cx) < 62.0)
                or (-88 < cx < -20 and 38 < cy < 108)
                or (44 < cx < 82 and 64 < cy < 104)
            )
            fc.material_index = 1 if em_grama else 0
            for l in fc.loops:
                l[uvl].uv = (l.vert.co.x / 10.0, l.vert.co.y / 10.0)
    mesh_obj("cm_terreno_centro", bm, [M_SOLO_MILHO, M_GRAMA_VERDE], C, smooth=True)

    # Colinas verdes 360° fechando todo o horizonte até raio 900
    bm2 = bmesh.new()
    uvl2 = bm2.loops.layers.uv.new("UVMap")
    ext2, S2 = 880.0, 28.0
    n2 = int(2 * ext2 / S2)
    V2 = {}
    for i in range(n2 + 1):
        for j in range(n2 + 1):
            x, y = -ext2 + i * S2, -ext2 + j * S2
            V2[i, j] = bm2.verts.new((x, y, altura(x, y) - 0.16))
    for i in range(n2):
        for j in range(n2):
            cx, cy = -ext2 + (i + 0.5) * S2, -ext2 + (j + 0.5) * S2
            if max(abs(cx), abs(cy)) < 136.0 or math.hypot(cx, cy) > 875.0:
                continue
            fc = bm2.faces.new((V2[i, j], V2[i + 1, j], V2[i + 1, j + 1], V2[i, j + 1]))
            fc.smooth = True
            fc.material_index = 0 if math.hypot(cx, cy) < 280.0 else 1
            for l in fc.loops:
                l[uvl2].uv = (l.vert.co.x / 28.0, l.vert.co.y / 28.0)
    for v in [v for v in bm2.verts if not v.link_faces]:
        bm2.verts.remove(v)
    mesh_obj("cm_colinas", bm2, [M_GRAMA_VERDE, M_COLINA], C, smooth=True)


def construir_estrada_clareira():
    # Estrada de terra natural mais estreita (largura total ~10,4) deixando acostamentos largos de grama verde!
    pts = []
    for k in range(-22, 23):
        y = k * 10.0
        pts.append(Vector((estrada_x(y), y, 0.0)))
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UVMap")
    rows = []
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        N = Vector((-T.y, T.x, 0))
        w = 5.2 + 0.55 * math.sin(i * 0.9)
        row = []
        for s in (-1.0, -0.55, 0.0, 0.55, 1.0):
            q = p + N * (s * w)
            z = altura(q.x, q.y) + (0.05 if abs(s) < 0.95 else -0.10)
            row.append(bm.verts.new((q.x, q.y, z)))
        rows.append(row)
    for A, B in zip(rows, rows[1:]):
        for k in range(4):
            fc = bm.faces.new((A[k + 1], A[k], B[k], B[k + 1]))
            fc.smooth = True
            for l in fc.loops:
                l[uvl].uv = (l.vert.co.x / 7.0, l.vert.co.y / 7.0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh_obj("cm_estrada_principal", bm, M_ESTRADA, C, smooth=True)

    # Clareira de terra batida orgânica no miolo (r ~13,5), rodeada por anel amplo de grama verde (r 13,5..23)!
    bm_c = bmesh.new()
    uvl_c = bm_c.loops.layers.uv.new("UVMap")
    c0 = bm_c.verts.new((0, 0, 0.06))
    n = 48
    r_in, r_out = [], []
    for k in range(n):
        a = math.tau * k / n
        wob = 1.0 + 0.14 * math.sin(a * 3 + 0.5) + 0.08 * math.cos(a * 5)
        r_in.append(bm_c.verts.new((11.5 * wob * math.cos(a), 11.5 * wob * math.sin(a), 0.06)))
        r_out.append(bm_c.verts.new((15.2 * wob * math.cos(a), 15.2 * wob * math.sin(a), -0.09)))
    for k in range(n):
        j = (k + 1) % n
        bm_c.faces.new((c0, r_in[k], r_in[j]))
        bm_c.faces.new((r_in[k], r_out[k], r_out[j], r_in[j]))
    for fc in bm_c.faces:
        fc.smooth = True
        for l in fc.loops:
            l[uvl_c].uv = (l.vert.co.x / 8.0, l.vert.co.y / 8.0)
    mesh_obj("cm_clareira_piso", bm_c, M_ESTRADA, C, smooth=True)


def construir_tufos_grama():
    """Tufos 3D de grama verde + florzinhas silvestres nas margens da estrada, clareira, cercas, fardos e espantalho."""
    R = random.Random(303)
    bm = bmesh.new()
    pts = []
    # Ao longo da borda da clareira (anel verde r 13..23)
    for _ in range(520):
        a = R.uniform(0, math.tau)
        r = R.uniform(12.8, 22.8)
        x, y = r * math.cos(a), r * math.sin(a)
        if abs(x - estrada_x(y)) < 4.8:
            continue
        pts.append((x, y))
    # Acostamentos da estrada e perto das cercas (x entre 5.4 e 11.5 dos dois lados)
    for _ in range(420):
        y = R.uniform(-90.0, 90.0)
        side = R.choice((-1, 1))
        x = estrada_x(y) + side * R.uniform(5.2, 10.6)
        if math.hypot(x, y) < 13.0:
            continue
        pts.append((x, y))
    # Em volta do espantalho, fardos e celeiro
    for cx, cy, r0, r1, qty in [
        (11.0, 14.0, 2.2, 5.5, 45),
        (-20.0, 13.0, 2.8, 6.5, 45),
        (19.0, -12.5, 2.5, 6.0, 40),
        (-54.0, 72.0, 18.0, 32.0, 140),
    ]:
        for _ in range(qty):
            a = R.uniform(0, math.tau)
            r = R.uniform(r0, r1)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))

    for x, y in pts:
        z = altura(x, y) - 0.04
        mi = 0 if R.random() < 0.6 else 1
        flor = R.random() < 0.16
        for k in range(5):
            ang = R.uniform(0, math.tau)
            w = Vector((math.cos(ang), math.sin(ang), 0)) * 0.10
            lean = Vector((R.uniform(-0.55, 0.55), R.uniform(-0.55, 0.55), 0))
            h = R.uniform(0.65, 1.55)
            p = Vector((x + R.uniform(-0.35, 0.35), y + R.uniform(-0.35, 0.35), z))
            fc = bm.faces.new((bm.verts.new(p - w), bm.verts.new(p + w), bm.verts.new(p + lean + Vector((0, 0, h)))))
            fc.material_index = mi
            if flor and k == 0:
                sp = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.18)
                for v in sp["verts"]:
                    v.co += p + lean + Vector((0, 0, h + 0.06))
                for f2 in {q for v in sp["verts"] for q in v.link_faces}:
                    f2.material_index = 2
    ob = mesh_obj("cm_tufos_grama", bm, [M_TUFO1, M_TUFO2, M_FLOR_AM], C)
    ob.data.uv_layers.new(name="UVMap")
    print(f"[campo_milho] tufos de grama: {len(pts)}")


def construir_milharal():
    """Constrói 4 quadrantes densos de pés de milho altos (7,2 a 9,2 unidades)."""
    R = random.Random(101)
    mats = [M_MILHO_CAULE, M_MILHO_FOLHA1, M_MILHO_FOLHA2, M_MILHO_ESPIGA, M_MILHO_PENDAO]

    def add_folha(bm, b, ang, L, inc, mi):
        e = Vector((math.cos(ang), math.sin(ang), 0))
        g_ = Vector((-e.y, e.x, 0))
        ant = None
        for i in range(4):
            t = i / 3.0
            w = 0.24 * math.sin(math.pi * min(1.0, 0.22 + 0.78 * t))
            p = b + e * (L * t) + Vector((0, 0, inc * t - 1.55 * inc * t * t))
            at = [bm.verts.new(p - g_ * w), bm.verts.new(p + g_ * w)]
            if ant:
                fc = bm.faces.new((ant[0], ant[1], at[1], at[0]))
                fc.material_index = mi
            ant = at

    def livre(x, y):
        if math.hypot(x, y) < 22.0:
            return False
        if abs(x - estrada_x(y)) < 9.5:
            return False
        if abs(y) < 5.5 and abs(x) < 60.0:
            return False
        if -86 < x < -22 and 40 < y < 104:
            return False
        if 46 < x < 78 and 68 < y < 100:
            return False
        if math.hypot(x - 11.0, y - 14.0) < 5.5:
            return False
        return True

    quads = {"ne": bmesh.new(), "no": bmesh.new(), "se": bmesh.new(), "so": bmesh.new()}
    count = 0
    for ix in range(-25, 26):
        for iy in range(-28, 29):
            x = ix * 4.4 + R.uniform(-0.45, 0.45)
            y = iy * 3.9 + R.uniform(-0.45, 0.45)
            if not livre(x, y):
                continue
            r = math.hypot(x, y)
            if r > 114.0:
                continue
            if r > 80.0 and R.random() < 0.35:
                continue
            qname = ("n" if y >= 0 else "s") + ("e" if x >= 0 else "o")
            bm = quads[qname]
            h = R.uniform(7.2, 9.2)
            b = Vector((x, y, altura(x, y)))
            s = bmesh.ops.create_cone(bm, cap_ends=False, segments=4, radius1=0.18, radius2=0.08, depth=h)
            for v in s["verts"]:
                v.co += b + Vector((0, 0, h * 0.5))
            for fc in {q for v in s["verts"] for q in v.link_faces}:
                fc.material_index = 0
            n_folhas = 5 if r < 62.0 else 3
            for k in range(n_folhas):
                add_folha(
                    bm,
                    b + Vector((0, 0, h * (0.20 + 0.14 * k))),
                    k * 2.2 + R.uniform(-0.35, 0.35),
                    R.uniform(1.9, 2.7),
                    R.uniform(0.95, 1.45),
                    1 if (k + ix) % 3 else 2,
                )
            for k in range(3):
                add_folha(bm, b + Vector((0, 0, h - 0.15)), k * 2.1 + R.uniform(0, 1.0), 0.75, 1.7, 4)
            if r < 65.0:
                a_e = R.uniform(0, math.tau)
                esp = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
                for v in esp["verts"]:
                    v.co = Vector((v.co.x * 0.24, v.co.y * 0.24, v.co.z * 0.68)) + b + Vector((0.34 * math.cos(a_e), 0.34 * math.sin(a_e), h * 0.52))
                for fc in {q for v in esp["verts"] for q in v.link_faces}:
                    fc.material_index = 3
            count += 1

    for qname, bm in quads.items():
        ob = mesh_obj(f"cm_milharal_{qname}", bm, mats, C, smooth=True)
        ob.data.uv_layers.new(name="UVMap")
    print(f"[campo_milho] pés de milho: {count}")


def construir_celeiro_silo():
    cx0, cy0 = -54.0, 72.0
    P = []
    P.append(box("cel_base", (-13.5, -16.5, 0.0), (13.5, 16.5, 1.2), M_TELHADO, C, bev=0.06))
    P.append(box("cel_corpo", (-13.0, -16.0, 1.2), (13.0, 16.0, 14.5), M_CELEIRO, C, bev=0.06))
    perf = [(-14.2, 14.2), (-9.6, 21.8), (0.0, 25.4), (9.6, 21.8), (14.2, 14.2), (12.8, 13.8), (8.8, 20.8), (0.0, 24.1), (-8.8, 20.8), (-12.8, 13.8)]
    P.append(poly_prism("cel_telhado", perf, -17.4, 17.4, M_TELHADO, C, axis="Y"))
    front = [(-13.0, 14.2), (-9.0, 21.0), (0.0, 24.4), (9.0, 21.0), (13.0, 14.2)]
    P.append(poly_prism("cel_front_f", front, -16.0, -15.4, M_CELEIRO, C, axis="Y"))
    P.append(poly_prism("cel_front_t", front, 15.4, 16.0, M_CELEIRO, C, axis="Y"))
    P.append(box("cel_porta_mold", (-5.2, -16.3, 1.2), (5.2, -15.9, 11.4), M_BRANCO_TRIM, C, bev=0.04))
    P.append(box("cel_porta_fl", (-4.7, -16.4, 1.4), (4.7, -16.0, 10.9), M_CELEIRO, C, bev=0.03))
    for sx in (-1, 1):
        for k in (-1, 1):
            b_x = box(f"cel_x_{sx}_{k}", (-0.22, -0.12, -3.2), (0.22, 0.12, 3.2), M_BRANCO_TRIM, C, bev=0.02)
            b_x.location = (sx * 2.35, -16.48, 6.1)
            b_x.rotation_euler = (0, k * 0.42, 0)
            P.append(b_x)
    P.append(box("cel_sotao_m", (-2.6, -16.3, 15.6), (2.6, -15.9, 20.0), M_BRANCO_TRIM, C, bev=0.04))
    P.append(box("cel_sotao_v", (-2.1, -16.4, 16.0), (2.1, -16.0, 19.6), M_VIDRO_ESC, C))
    for sy in (-9.0, 0.0, 9.0):
        for sx in (-13.1, 13.1):
            P.append(box(f"cel_jan_{sx}_{sy}", (sx - 0.25, sy - 1.6, 6.5), (sx + 0.25, sy + 1.6, 10.5), M_BRANCO_TRIM, C, bev=0.03))
            P.append(box(f"cel_vid_{sx}_{sy}", (sx - 0.30, sy - 1.2, 6.9), (sx + 0.30, sy + 1.2, 10.1), M_VIDRO_ESC, C))

    cel = join(P, "cm_celeiro")
    cel.location = (cx0, cy0, 0.0)
    cel.rotation_euler = (0, 0, math.radians(-24))

    S_ = [
        cyl("silo_corpo", 0, 0, 0.0, 27.0, 5.2, 5.2, mat=M_SILO, c=C, seg=24),
        sphere("silo_domo", (0, 0, 27.0), 5.2, M_SILO, C, sub=2, scale=(1, 1, 0.72)),
    ]
    for z_a in (4.0, 9.5, 15.0, 20.5, 25.5):
        S_.append(cyl(f"silo_aro_{z_a}", 0, 0, z_a, z_a + 0.35, 5.38, 5.38, mat=M_FERRO, c=C, seg=24))
    silo = join(S_, "cm_silo")
    silo.location = (cx0 - 16.5, cy0 + 8.0, 0.0)


def construir_cercas_fardos_moinho():
    cercas = []
    segs = [
        ((-9.2, -75), (-9.2, -25)),
        ((9.2, -75), (9.2, -25)),
        ((-9.5, 25), (-9.5, 65)),
        ((9.5, 25), (9.5, 65)),
        ((-28, 42), (-14, 24)),
    ]
    for si, ((x0, y0), (x1, y1)) in enumerate(segs):
        L = math.hypot(x1 - x0, y1 - y0)
        n_v = max(2, int(L / 6.5))
        ang = math.atan2(y1 - y0, x1 - x0)
        for k in range(n_v + 1):
            t = k / n_v
            px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            p = box(f"cp_{si}_{k}", (-0.28, -0.28, 0.0), (0.28, 0.28, 3.8 + rnd.uniform(-0.15, 0.15)), M_MADEIRA, C, bev=0.04)
            p.location = (px, py, altura(px, py))
            p.rotation_euler = (rnd.uniform(-0.04, 0.04), rnd.uniform(-0.04, 0.04), ang)
            cercas.append(p)
        for z_r in (1.35, 2.75):
            r_ob = box(f"cr_{si}_{z_r}", (0, -0.14, z_r - 0.18), (L, 0.14, z_r + 0.18), M_MADEIRA, C, bev=0.03)
            r_ob.location = (x0, y0, 0.0)
            r_ob.rotation_euler = (0, 0, ang)
            cercas.append(r_ob)
    join(cercas, "cm_cercas")

    fardos = []
    for fi, (fx, fy, fz, rot) in enumerate([
        (-19.0, 14.5, 1.65, 0.4),
        (-22.5, 10.8, 1.65, 1.1),
        (-20.4, 12.6, 4.45, 0.8),
        (17.8, -14.2, 1.65, -0.5),
        (20.8, -10.5, 1.65, 0.2),
    ]):
        f = cyl(f"fd_{fi}", 0, 0, -1.9, 1.9, 1.65, 1.65, mat=M_FENO, c=C, seg=18)
        f.rotation_euler = (math.pi / 2, 0, rot)
        f.location = (fx, fy, fz)
        fardos.append(f)
    join(fardos, "cm_fardos")

    mx0, my0 = 62.0, 82.0
    M_ = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = box(f"mp_{sx}_{sy}", (-0.35, -0.35, 0), (0.35, 0.35, 28.0), M_FERRO, C, bev=0.03)
            p.location = (sx * 2.8, sy * 2.8, 0)
            p.rotation_euler = (-sy * 0.075, sx * 0.075, 0)
            M_.append(p)
    for z_t in (6.0, 13.0, 20.0, 26.5):
        w_t = 3.2 - z_t * 0.08
        M_.append(box(f"mt_{z_t}", (-w_t, -w_t, z_t), (w_t, w_t, z_t + 0.35), M_FERRO, C))
    M_.append(cyl("mcab", 0, -1.0, 27.2, 28.6, 0.85, 0.85, mat=M_FERRO, c=C, seg=12))
    for k in range(12):
        a = math.tau * k / 12
        pa = box(f"mpa_{k}", (-0.42, -2.1, 0.6), (0.42, -1.85, 6.2), M_SILO, C, bev=0.02)
        pa.location = (0, 0, 28.2)
        pa.rotation_euler = (0, a, 0)
        M_.append(pa)
    M_.append(box("mleme", (-0.12, 0.6, 27.0), (0.12, 6.8, 29.5), M_SILO, C, bev=0.02))
    moinho = join(M_, "cm_moinho")
    moinho.location = (mx0, my0, 0.0)
    moinho.rotation_euler = (0, 0, math.radians(28))

    postes = []
    for pi, (px, py) in enumerate([(-11.2, -32.0), (11.2, -16.0), (-11.5, 24.0), (11.5, 42.0)]):
        postes.append(cyl(f"ps_p_{pi}", px, py, 0, 13.5, 0.32, 0.24, mat=M_MADEIRA, c=C, seg=10))
        postes.append(box(f"ps_b_{pi}", (px - 1.8, py - 0.18, 12.8), (px + 1.8, py + 0.18, 13.2), M_MADEIRA, C, bev=0.03))
    join(postes, "cm_postes")


def colocar_arvores_biblioteca():
    """Reaproveita as árvores detalhadas da biblioteca (`scripts/arvores_lib.py`: `arvore_a..d`, `_longe`, `arbusto`)."""
    fontes = {}
    todas(lambda n: fontes.setdefault(n, coll(n, SRC)), M_TRONCO)
    tipos_perto = [fontes[f"arvore_{k}"] for k in "abcd"]
    tipos_longe = [fontes[f"arvore_{k}_longe"] for k in "abcd"]
    c_arb = fontes["arbusto"]

    R = random.Random(77)
    n_arv = 0
    # Perímetro do milharal + entorno do celeiro + colinas (versão completa perto, _longe no fundo!)
    for i in range(88):
        ang = math.tau * i / 88 + R.uniform(-0.025, 0.025)
        rad = R.uniform(118.0, 210.0)
        x, y = rad * math.cos(ang), rad * math.sin(ang)
        if abs(x - estrada_x(y)) < 14.0 and abs(y) < 155.0:
            continue
        if -78 < x < -34 and 54 < y < 94:
            continue  # não colidir com o celeiro/silo
        z = altura(x, y) - 0.25
        sc = R.uniform(0.95, 1.45)
        src = tipos_perto[i % 4] if rad < 155.0 else tipos_longe[i % 4]
        instance(f"arv_{n_arv:03d}", src, (x, y, z), R.uniform(0, math.tau), sc, C)
        n_arv += 1

    # Algumas árvores de destaque perto do celeiro e do moinho
    for x, y, sc, k in [
        (-82.0, 62.0, 1.20, 0), (-78.0, 96.0, 1.35, 2), (-32.0, 98.0, 1.15, 1),
        (82.0, 94.0, 1.25, 0), (42.0, 102.0, 1.10, 3), (-92.0, 34.0, 1.30, 2),
    ]:
        instance(f"arv_{n_arv:03d}", tipos_perto[k], (x, y, altura(x, y) - 0.2), R.uniform(0, math.tau), sc, C)
        n_arv += 1

    # Arbustos detalhados da biblioteca nas cercas, fardos, celeiro e bordas da clareira
    arb_pts = [
        (-11.5, -24.5, 1.15), (11.5, -24.5, 1.10), (-11.5, 24.5, 1.20), (12.0, 25.5, 1.05),
        (-16.5, 18.5, 1.10), (-24.5, 8.5, 1.25), (16.5, -18.0, 1.15), (22.5, -8.0, 1.00),
        (16.0, 16.5, 1.10), (-11.0, -48.0, 1.20), (11.0, -52.0, 1.15), (-11.0, 48.0, 1.20),
        (11.0, 54.0, 1.10), (-38.0, 56.0, 1.30), (-68.0, 56.0, 1.25), (-40.0, 88.0, 1.20),
        (56.0, 74.0, 1.25), (68.0, 76.0, 1.15),
    ]
    for ai, (ax, ay, sc) in enumerate(arb_pts):
        instance(f"arb_{ai:02d}", c_arb, (ax, ay, altura(ax, ay) - 0.1), R.uniform(0, math.tau), sc, C)
    print(f"[campo_milho] biblioteca reutilizada: {n_arv} árvores + {len(arb_pts)} arbustos")


def colocar_espantalho():
    ex, ey = 11.0, 14.0
    sphere("cm_monte_espantalho", (ex, ey, -0.35), 2.5, M_ESTRADA, C, sub=2, scale=(1.0, 1.0, 0.22))
    slot = bpy.data.objects.new("slot_espantalho", None)
    slot.empty_display_type = "ARROWS"
    slot.empty_display_size = 2.0
    slot.location = (ex, ey, 0.15)
    slot.rotation_euler = (0, 0, math.radians(-22))
    C.objects.link(slot)

    esp_blend = os.path.join(ROOT, "biblioteca", "espantalho.blend")
    if os.path.exists(esp_blend):
        with bpy.data.libraries.load(esp_blend, link=False) as (data_from, data_to):
            if "PROP_ESPANTALHO" in data_from.collections:
                data_to.collections = ["PROP_ESPANTALHO"]
        src = bpy.data.collections.get("PROP_ESPANTALHO")
        if src:
            piv = bpy.data.objects.new("cm_espantalho_pivo", None)
            piv.location = (ex, ey, 0.15)
            piv.rotation_euler = (0, 0, math.radians(-22))
            C.objects.link(piv)
            for ob in list(src.objects):
                C.objects.link(ob)
                if ob.parent is None:
                    ob.parent = piv
            bpy.data.collections.remove(src)
            print("[campo_milho] espantalho reaproveitado de biblioteca/espantalho.blend!")


def criar_cameras():
    specs = [
        ("cam_cm_aerea", (42, -98, 52), (-6, 22, 4), 28),
        ("cam_cm_estrada", (0, -48, 4.8), (0, 26, 6.5), 24),
        ("cam_cm_clareira", (-11, -15, 4.6), (8, 14, 5.2), 24),
        ("cam_cm_espantalho", (3.5, 2.5, 4.0), (11, 14, 4.2), 32),
        ("cam_cm_ceu", (-4, -14, 2.2), (6, 18, 20.0), 20),
    ]
    for name, pos, tgt, lens in specs:
        cam_data = bpy.data.cameras.new(name)
        cam_data.lens = lens
        cam = bpy.data.objects.new(name, cam_data)
        cam.location = pos
        cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        CAMS.objects.link(cam)


construir_terreno()
construir_estrada_clareira()
construir_tufos_grama()
construir_milharal()
construir_celeiro_silo()
construir_cercas_fardos_moinho()
colocar_arvores_biblioteca()
colocar_espantalho()
criar_cameras()

mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
