"""ESPELHO DO AVÔ (prop de personagem: espelho retangular grande com bordas arredondadas, moldura de latão envelhecido, 3 arranhões de garra, rachadura e alças nas costas).
Uso: blender -b --factory-startup --python scripts/rascunho/espelho_avo.py -- [--saida ...]
Regras: origem na base central (z=0), centro do espelho em z=1,85, frente refletora para -Y, costas com alças e pega para +Y; tamanho ~2,65 x 0,72 x 3,65."""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector

D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "espelho_avo"
NOME_COLECAO = "PROP_ESPELHO_AVO"
CATALOGO = "Props/Personagem"
DESCRICAO = "Espelho retangular laranja (referência clássica brasileira) de bordas arredondadas do avô (2,60 x 0,75 x 3,85): moldura de plástico laranja com argolinha no topo, 3 arranhões fundos de garra, vidro refletor com rachadura e alças de couro nas costas."
TAGS = ("prop", "espelho", "avo", "pista", "climax")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

# ---------- materiais ----------
M_LATAO = mat_flat("esp_moldura_laranja", (0.86, 0.24, 0.02), rough=0.44, metal=0.0, spec=0.45)
M_LATAO_ESC = mat_flat("esp_moldura_laranja_esc", (0.62, 0.16, 0.01), rough=0.50, metal=0.0, spec=0.40)
M_VIDRO = mat_flat("esp_vidro", (0.76, 0.86, 0.94), rough=0.06, metal=0.92, coat=0.4, spec=0.9)
M_GARRA_FUNDO = mat_flat("esp_garra_fundo", (0.04, 0.03, 0.03), rough=0.82, metal=0.1)
M_GARRA_BRILHO = mat_flat("esp_garra_brilho", (0.95, 0.56, 0.26), rough=0.55, metal=0.0)
M_RACHADURA = mat_flat("esp_rachadura", (0.14, 0.18, 0.22), rough=0.25, metal=0.4)
M_MADEIRA = mat_flat("esp_madeira", (0.22, 0.13, 0.07), rough=0.76, spec=0.25)
M_COURO = mat_flat("esp_couro", (0.16, 0.09, 0.05), rough=0.72, spec=0.28)
M_FIVELA = mat_flat("esp_fivela", (0.64, 0.48, 0.18), rough=0.32, metal=0.88)


def rrect_pts(hx, hz, r, seg=10):
    """Contorno 2D (x, z) em sentido anti-horário de um retângulo com cantos arredondados."""
    r = min(r, hx * 0.95, hz * 0.95)
    pts = []
    centros = [
        (hx - r, hz - r, 0.0),
        (-(hx - r), hz - r, math.pi * 0.5),
        (-(hx - r), -(hz - r), math.pi),
        (hx - r, -(hz - r), math.pi * 1.5),
    ]
    for cx, cz, a0 in centros:
        for i in range(seg + 1):
            a = a0 + (math.pi * 0.5) * i / seg
            pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return pts


def moldura_rrect_y(nome, hx_in, hz_in, r_in, hx_out, hz_out, r_out, y0, y1, mat, seg=10, bev=0.025):
    """Anel retangular de cantos arredondados no plano XZ, extrudado de y0 a y1."""
    bm = bmesh.new()
    p_out = rrect_pts(hx_out, hz_out, r_out, seg)
    p_in = rrect_pts(hx_in, hz_in, r_in, seg)
    n = len(p_out)
    o0 = [bm.verts.new((x, y0, z)) for x, z in p_out]
    o1 = [bm.verts.new((x, y1, z)) for x, z in p_out]
    i0 = [bm.verts.new((x, y0, z)) for x, z in p_in]
    i1 = [bm.verts.new((x, y1, z)) for x, z in p_in]
    for k in range(n):
        j = (k + 1) % n
        bm.faces.new((o0[k], o0[j], o1[j], o1[k]))
        bm.faces.new((i0[j], i0[k], i1[k], i1[j]))
        bm.faces.new((o0[k], i0[k], i0[j], o0[j]))
        bm.faces.new((o1[j], i1[j], i1[k], o1[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(nome, bm, mat, C, smooth=True)
    if bev:
        bevel(ob, bev, 2, harden=False)
    return ob


def placa_rrect_y(nome, hx, hz, r, y0, y1, mat, seg=10, smooth=False):
    """Placa sólida retangular com bordas arredondadas no plano XZ, extrudada de y0 a y1."""
    bm = bmesh.new()
    pts = rrect_pts(hx, hz, r, seg)
    v0 = [bm.verts.new((x, y0, z)) for x, z in pts]
    v1 = [bm.verts.new((x, y1, z)) for x, z in pts]
    bm.faces.new(v0[::-1])
    bm.faces.new(v1)
    n = len(pts)
    for k in range(n):
        j = (k + 1) % n
        bm.faces.new((v0[k], v0[j], v1[j], v1[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(nome, bm, mat, C, smooth=smooth)


def tubo_3d(nome, pts, raios, mat, seg=10):
    pts = [Vector(p) for p in pts]
    bm = bmesh.new()
    rings = []
    U = None
    n = len(pts)
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        U = (T.orthogonal() if U is None else (U - T * U.dot(T)))
        if U.length < 1e-5:
            U = T.orthogonal()
        U.normalize()
        V = T.cross(U)
        rr = raios[i]
        rings.append([bm.verts.new(p + (U * math.cos(math.tau * k / seg) + V * math.sin(math.tau * k / seg)) * rr) for k in range(seg)])
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    for A, B in zip(rings, rings[1:]):
        for k in range(seg):
            bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(nome, bm, mat, C, smooth=True)


def construir():
    # Espelho retangular 2,60 (L) x 3,60 (A), centro em z = 1,85 (apoiado em z = 0)
    ZC = 1.85
    HX, HZ = 1.30, 1.80
    ROUT = 0.36

    # 1. Moldura retangular limpa e simples laranja (referência clássica brasileira) + argolinha de pendurar no topo!
    m_base = moldura_rrect_y("m_base", HX - 0.22, HZ - 0.22, 0.20, HX, HZ, ROUT, -0.14, 0.14, M_LATAO, seg=12, bev=0.04)
    # Argolinha clássica no topo central
    arg_pts = [(0.16 * math.cos(a), 0.0, HZ + 0.12 + 0.16 * math.sin(a)) for a in [math.tau * k / 18 for k in range(19)]]
    argola = tubo_3d("m_argola", arg_pts, [0.048] * len(arg_pts), M_LATAO, seg=8)
    moldura = join([m_base, argola], "esp_moldura")
    moldura.location.z = ZC

    # 2. Vidro refletor retangular arredondado (`esp_vidro`)
    vidro = placa_rrect_y("esp_vidro", HX - 0.20, HZ - 0.20, 0.20, -0.09, 0.01, M_VIDRO, seg=12)
    vidro.location.z = ZC

    # 3. TRÊS ARRANHÕES FUNDOS DE GARRA paralelos cortando o canto superior direito da moldura
    garras = []
    dir_rasgo = Vector((-0.68, 0.0, -0.73)).normalized()
    dir_sep = Vector((0.73, 0.0, -0.68)).normalized()
    for idx, (cx, cz, comp) in enumerate([
        (0.82, 1.62, 0.19),
        (1.02, 1.46, 0.22),
        (1.12, 1.20, 0.19),
    ]):
        c = Vector((cx, -0.146, cz))
        p0 = c - dir_rasgo * comp + Vector((0, 0.012, 0))
        pm = c + Vector((0, -0.009, 0))
        p1 = c + dir_rasgo * comp + Vector((0, 0.012, 0))
        garras.append(tubo_3d(f"gar_esc_{idx}", [p0, pm, p1], [0.014, 0.042, 0.012], M_GARRA_FUNDO, seg=8))
        for sd in (-1, 1):
            d_lat = dir_sep * (sd * 0.040)
            garras.append(tubo_3d(
                f"gar_br_{idx}_{sd}",
                [p0 + d_lat + Vector((0, 0.006, 0)), pm + d_lat + Vector((0, 0.004, 0)), p1 + d_lat + Vector((0, 0.006, 0))],
                [0.006, 0.015, 0.006],
                M_GARRA_BRILHO,
                seg=6,
            ))
    arranhoes = join(garras, "esp_arranhoes")
    arranhoes.location.z = ZC

    # 4. Rachadura fina no vidro partindo dos arranhões do canto superior direito
    rachs = [
        [(0.96, -0.102, 1.32), (0.64, -0.102, 0.92), (0.28, -0.102, 0.66), (-0.12, -0.102, 0.30)],
        [(0.64, -0.102, 0.92), (0.56, -0.102, 0.44), (0.32, -0.102, 0.04)],
        [(0.84, -0.102, 1.12), (0.98, -0.102, 0.72)],
    ]
    r_obs = []
    for ri, pts in enumerate(rachs):
        n = len(pts)
        r_obs.append(tubo_3d(f"rach_{ri}", pts, [0.018 * (1 - 0.55 * i / (n - 1)) for i in range(n)], M_RACHADURA, seg=6))
    rach = join(r_obs, "esp_rachadura")
    rach.location.z = ZC

    # 5. Fundo de madeira + alças de couro tipo mochila + pega central nas costas (+Y)
    fundo = placa_rrect_y("esp_fundo_mad", HX - 0.14, HZ - 0.14, 0.28, 0.02, 0.15, M_MADEIRA, seg=10)
    tras = [fundo]
    tras.append(box("t_faixa1", (-1.00, 0.14, -0.14), (1.00, 0.20, 0.14), M_COURO, C, bev=0.02))
    tras.append(box("t_faixa2", (-0.14, 0.14, -1.42), (0.14, 0.20, 1.42), M_COURO, C, bev=0.02))
    pega_pts = [(-0.55, 0.16, 0.0), (-0.42, 0.36, 0.0), (0.0, 0.40, 0.0), (0.42, 0.36, 0.0), (0.55, 0.16, 0.0)]
    tras.append(tubo_3d("t_pega", pega_pts, [0.065] * len(pega_pts), M_COURO, seg=8))
    for s in (-1, 1):
        ax = s * 0.68
        alca_pts = [(ax, 0.15, 1.05), (ax, 0.44, 0.68), (ax, 0.48, 0.0), (ax, 0.42, -0.68), (ax, 0.15, -1.05)]
        tras.append(tubo_3d(f"t_alca_{s}", alca_pts, [0.072] * len(alca_pts), M_COURO, seg=8))
        tras.append(box(f"t_fiv_{s}", (ax - 0.11, 0.41, 0.22), (ax + 0.11, 0.54, 0.38), M_FIVELA, C, bev=0.02))
    costas = join(tras, "esp_costas_alcas")
    costas.location.z = ZC


construir()
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
