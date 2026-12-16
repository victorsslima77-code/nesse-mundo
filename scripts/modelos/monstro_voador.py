"""MONSTRO VOADOR (criatura humanoide alada gigante, inspirada na referência do usuário).
Uso: blender -b --factory-startup --python scripts/rascunho/monstro_voador.py -- [--saida ...]
Regras: origem (0,0,0), pés em z=0, frente para -Y; unidades da skill (avatar ~5,3; monstro ~17 de altura, envergadura ~38).
Esqueleto `rig_monstro_voador`: raiz, quadril, tronco, cabeca, braco_e/d, antebraco_e/d, perna_e/d, canela_e/d, asa_e/d, asa_ponta_e/d."""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector

D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "monstro_voador"
NOME_COLECAO = "PERSONAGEM_MONSTRO_VOADOR"
CATALOGO = "Personagens"
DESCRICAO = "Monstro voador humanoide gigante (~17 de altura, envergadura ~38) com asas membranosas de morcego articuladas, cristas ósseas na cabeça, garras e olhos amarelos emissivos."
TAGS = ("personagem", "monstro", "voador", "asas", "antagonista", "criatura")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

# ---------- materiais (paleta escura terrosa/oliva fiel à referência, foscos sem granulado) ----------
M_DORSO = mat_flat("mv_pele_dorso", (0.12, 0.14, 0.10), rough=0.74, spec=0.30)
M_MUSCULO = mat_flat("mv_pele_musculo", (0.17, 0.15, 0.10), rough=0.76, spec=0.28)
M_VENTRE = mat_flat("mv_pele_ventre", (0.27, 0.15, 0.09), rough=0.78, spec=0.25)
M_OSSO = mat_flat("mv_osso", (0.31, 0.28, 0.21), rough=0.68, spec=0.32)
M_CRANIO = mat_flat("mv_cranio", (0.25, 0.24, 0.19), rough=0.70, spec=0.30)
M_GARRA = mat_flat("mv_garra", (0.08, 0.07, 0.06), rough=0.48, spec=0.45)
M_MEMBRANA = mat_flat("mv_asa_membrana", (0.40, 0.29, 0.14), rough=0.72, spec=0.22)
M_MEMBRANA.use_backface_culling = False
M_MEMB_BORDA = mat_flat("mv_asa_borda", (0.25, 0.20, 0.11), rough=0.76, spec=0.20)
M_MEMB_BORDA.use_backface_culling = False
M_ESCURO = mat_flat("mv_escuro", (0.03, 0.025, 0.025), rough=0.88, spec=0.12)
M_OLHO = mat_flat("mv_olho", (1.0, 0.80, 0.08), rough=0.35, emit=(1.0, 0.72, 0.04), emit_str=4.0)

O = {}
OSSO = {}


def add(nome, ob, osso):
    ob.name = nome
    O[nome] = ob
    OSSO[nome] = osso
    return ob


def lofta_oval(nome, secs, mat, seg=18, smooth=True):
    """Seções (z, cx, cy, rx, ry[, tilt_x]) conectadas suavemente em malha fechada."""
    bm = bmesh.new()
    rings = []
    for sec in secs:
        z, cx, cy, rx, ry = sec[:5]
        tilt = sec[5] if len(sec) > 5 else 0.0
        ring = []
        for k in range(seg):
            a = math.tau * k / seg
            lx = rx * math.cos(a)
            ly = ry * math.sin(a)
            lz = ly * math.sin(tilt)
            ly2 = ly * math.cos(tilt)
            ring.append(bm.verts.new((cx + lx, cy + ly2, z + lz)))
        rings.append(ring)
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    for A, B in zip(rings, rings[1:]):
        for k in range(seg):
            bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(nome, bm, mat, C, smooth=smooth)


def tubo_var(nome, pts, raios, mat, seg=12, cap=True):
    """Tubo orgânico de raio variável ao longo de uma polilinha 3D."""
    pts = [Vector(p) for p in pts]
    bm = bmesh.new()
    rings = []
    U = None
    n = len(pts)
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        if U is None:
            U = T.orthogonal().normalized()
        else:
            U = (U - T * U.dot(T))
            if U.length < 1e-5:
                U = T.orthogonal()
            U.normalize()
        V = T.cross(U)
        rr = raios[i]
        ring = []
        for k in range(seg):
            a = math.tau * k / seg
            ring.append(bm.verts.new(p + (U * math.cos(a) + V * math.sin(a)) * rr))
        rings.append(ring)
    if cap:
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])
    for A, B in zip(rings, rings[1:]):
        for k in range(seg):
            bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(nome, bm, mat, C, smooth=True)


def catmull_pts(pts, n_sub=6):
    P = [Vector(p) for p in pts]
    if len(P) < 3:
        return P
    out = []
    ext = [P[0] + (P[0] - P[1])] + P + [P[-1] + (P[-1] - P[-2])]
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for s in range(n_sub):
            t = s / n_sub
            t2, t3 = t * t, t * t * t
            v = 0.5 * (
                (2 * p1)
                + (-p0 + p2) * t
                + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                + (-p0 + 3 * p1 - 3 * p2 + p3) * t3
            )
            out.append(v)
    out.append(P[-1])
    return out


def eval_polyline(pts, u):
    """Avalia ponto interpolado u em [0,1] ao longo de uma polilinha."""
    if u <= 0:
        return Vector(pts[0])
    if u >= 1:
        return Vector(pts[-1])
    f = u * (len(pts) - 1)
    i = int(f)
    t = f - i
    return Vector(pts[i]).lerp(Vector(pts[min(i + 1, len(pts) - 1)]), t)


def membrana_curva(nome, curva_a, curva_b, sag=1.4, esp=0.14, mat=M_MEMBRANA, nu=12, nv=8):
    """Membrana triangular/trapezoidal entre duas hastes curvas `curva_a` (topo/externa) e `curva_b` (interna),
    com borda livre recortada em arco de morcego ligando curva_a[-1] a curva_b[-1]. Zero frestas com os ossos!"""
    bm = bmesh.new()
    A0, A1 = Vector(curva_a[0]), Vector(curva_a[-1])
    B1 = Vector(curva_b[-1])
    n_approx = (A1 - A0).cross(B1 - A0)
    if n_approx.length < 1e-5:
        n_approx = Vector((0, 1, 0))
    n_approx.normalize()
    # Garantir espessura consistente orientada para +Y (costas)
    if n_approx.y < 0:
        n_approx = -n_approx

    front, back = [], []
    for i in range(nu + 1):
        u = i / nu  # 0 = raiz/pulso, 1 = borda livre externa (A1 -> B1)
        pa = eval_polyline(curva_a, u)
        pb = eval_polyline(curva_b, u)
        col_f, col_b = [], []
        for j in range(nv + 1):
            v = j / nv  # 0 = curva_a, 1 = curva_b
            p = pa.lerp(pb, v)
            # Recorte côncavo de asa de morcego na borda livre (u próximo de 1)
            dir_in = ((A0 + Vector(curva_b[0])) * 0.5 - p)
            if dir_in.length > 1e-4:
                scallop = (u ** 2.2) * math.sin(v * math.pi) * sag
                p = p + dir_in.normalized() * scallop
            # Curvatura aerodinâmica suave
            camber = math.sin(u * math.pi) * math.sin(v * math.pi) * 0.42
            p = p + n_approx * camber
            col_f.append(bm.verts.new(p + n_approx * (esp * 0.5)))
            col_b.append(bm.verts.new(p - n_approx * (esp * 0.5)))
        front.append(col_f)
        back.append(col_b)

    for i in range(nu):
        for j in range(nv):
            bm.faces.new((front[i][j], front[i + 1][j], front[i + 1][j + 1], front[i][j + 1]))
            bm.faces.new((back[i][j], back[i][j + 1], back[i + 1][j + 1], back[i + 1][j]))
    for i in range(nu):
        bm.faces.new((front[i][0], back[i][0], back[i + 1][0], front[i + 1][0]))
        bm.faces.new((front[i][nv], front[i + 1][nv], back[i + 1][nv], back[i][nv]))
    for j in range(nv):
        bm.faces.new((front[0][j], front[0][j + 1], back[0][j + 1], back[0][j]))
        bm.faces.new((front[nu][j], back[nu][j], back[nu][j + 1], front[nu][j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(nome, bm, mat, C, smooth=True)


def construir():
    # ==========================================================
    # 1. QUADRIL / PÉLVIS ORGÂNICA (osso: quadril)
    # ==========================================================
    pelvis = lofta_oval("mv_pelvis", [
        (6.25, 0, 0.08, 1.30, 0.95),
        (7.10, 0, 0.00, 2.25, 1.42),
        (8.05, 0, -0.05, 2.15, 1.35),
        (8.60, 0, -0.10, 1.85, 1.22),
    ], M_DORSO, seg=20)
    add("pelvis", pelvis, "quadril")

    # ==========================================================
    # 2. TRONCO MUSCULOSO + COSTAS + PEITO INTEGRADO (osso: tronco)
    # ==========================================================
    tronco = lofta_oval("mv_tronco", [
        (8.15, 0, -0.08, 1.82, 1.22),
        (9.35, 0, -0.22, 2.15, 1.44),
        (10.85, 0, -0.36, 2.85, 1.78),
        (12.25, 0, -0.38, 3.35, 1.92),
        (13.35, 0, -0.18, 2.85, 1.70),
        (14.00, 0, 0.02, 1.60, 1.28),
    ], M_DORSO, seg=24)
    add("tronco", tronco, "tronco")

    # Peitoral e abdômen esculpidos rentes ao tronco (sem parecer balões colados)
    peito_parts = []
    for s in (1, -1):
        peito_parts.append(lofta_oval(f"peito_{s}", [
            (10.65, s * 1.15, -1.55, 0.85, 0.42),
            (11.65, s * 1.32, -1.86, 1.28, 0.52),
            (12.55, s * 1.25, -1.64, 1.08, 0.44),
        ], M_VENTRE, seg=16))
    # Placa abdominal contínua e musculosa (tom quente terroso)
    peito_parts.append(lofta_oval("ab_base", [
        (8.10, 0, -1.16, 1.10, 0.40),
        (9.30, 0, -1.42, 1.26, 0.44),
        (10.50, 0, -1.58, 1.38, 0.46),
        (11.10, 0, -1.56, 1.18, 0.38),
    ], M_VENTRE, seg=16))
    # Gomos sutis de musculatura abdominal
    for idx, (z0, z1, rx, cy) in enumerate([
        (9.95, 10.65, 0.54, -1.78),
        (9.15, 9.85, 0.50, -1.66),
        (8.35, 9.05, 0.44, -1.50),
    ]):
        for s in (1, -1):
            peito_parts.append(lofta_oval(f"ab_{idx}_{s}", [
                (z0, s * 0.52, cy + 0.08, rx * 0.85, 0.24),
                ((z0 + z1) / 2, s * 0.54, cy, rx, 0.28),
                (z1, s * 0.52, cy + 0.06, rx * 0.85, 0.24),
            ], M_VENTRE, seg=12))
    # Trapézio conectando ombros ao pescoço (silhueta poderosa!)
    for s in (1, -1):
        peito_parts.append(lofta_oval(f"trap_{s}", [
            (12.4, s * 2.15, 0.25, 1.15, 0.95),
            (13.4, s * 1.50, 0.15, 1.05, 0.90),
            (14.1, s * 0.75, -0.05, 0.85, 0.80),
        ], M_DORSO, seg=14))
    add("peito_ventre", join(peito_parts, "peito_ventre"), "tronco")

    # Cristas dorsais e omoplatas fortes nas costas
    espinhos = []
    for i, (z, cy, tam) in enumerate([
        (13.3, 1.60, 0.90), (12.2, 1.70, 1.15), (11.1, 1.60, 1.00),
        (10.0, 1.42, 0.82), (9.0, 1.26, 0.65), (8.1, 1.14, 0.48),
    ]):
        pts = [(0, cy - 0.25, z), (0, cy + tam * 0.65, z + 0.24), (0, cy + tam, z + 0.46)]
        espinhos.append(tubo_var(f"esp_{i}", pts, [0.28, 0.19, 0.03], M_OSSO, seg=8))
    for s in (1, -1):
        espinhos.append(lofta_oval(f"omop_{s}", [
            (11.2, s * 1.50, 1.38, 0.82, 0.60),
            (12.3, s * 1.72, 1.68, 1.02, 0.72),
            (13.3, s * 1.45, 1.38, 0.72, 0.54),
        ], M_DORSO, seg=12))
    add("dorso_cristas", join(espinhos, "dorso_cristas"), "tronco")

    # ==========================================================
    # 3. CABEÇA PREDADORA + CRISTAS ÓSSEAS + OLHOS AMARELOS (osso: cabeca)
    # ==========================================================
    pesc = lofta_oval("mv_pescoco", [
        (13.35, 0, -0.15, 1.32, 1.18),
        (14.15, 0, -0.58, 1.16, 1.06),
        (14.70, 0, -0.92, 1.08, 1.00),
    ], M_DORSO, seg=16)

    cranio = lofta_oval("mv_cranio", [
        (13.80, 0, -1.68, 0.60, 0.62),   # queixo pontudo
        (14.35, 0, -1.56, 0.96, 1.02),   # mandíbula
        (15.10, 0, -1.36, 1.26, 1.38),   # maçãs do rosto
        (15.85, 0, -1.24, 1.32, 1.48),   # testa / arcada
        (16.60, 0, -1.02, 1.14, 1.38),   # topo da cabeça
        (17.12, 0, -0.76, 0.64, 0.90),   # cume traseiro
    ], M_CRANIO, seg=22)

    arcada_pts = []
    for s in (1, -1):
        # Arcada superciliar pesada e inclinada em V feroz
        arcada_pts.append(tubo_var(f"arc_{s}", [
            (s * 0.12, -2.70, 15.62),
            (s * 0.58, -2.74, 15.82),
            (s * 1.04, -2.42, 15.98),
            (s * 1.24, -1.84, 15.84),
        ], [0.24, 0.28, 0.24, 0.16], M_DORSO, seg=10))
        # Maçã do rosto esculpida
        arcada_pts.append(tubo_var(f"zig_{s}", [
            (s * 0.42, -2.56, 14.92),
            (s * 1.02, -2.28, 15.08),
            (s * 1.18, -1.58, 14.94),
        ], [0.22, 0.26, 0.20], M_DORSO, seg=10))
        # Crista lateral atrás das têmporas (perfil icônico da foto)
        arcada_pts.append(tubo_var(f"lat_{s}", [
            (s * 1.20, -1.45, 15.55),
            (s * 1.36, -0.65, 15.72),
            (s * 1.15, 0.10, 15.48),
        ], [0.16, 0.22, 0.08], M_OSSO, seg=8))

    # 5 cristas ósseas longitudinais no topo do crânio (marca registrada da foto!)
    cristas_cab = []
    for idx, (ang_deg, alt, esp_c) in enumerate([
        (0, 0.38, 0.18),
        (24, 0.30, 0.15), (-24, 0.30, 0.15),
        (48, 0.24, 0.13), (-48, 0.24, 0.13),
    ]):
        a = math.radians(ang_deg)
        sx, cz = math.sin(a), math.cos(a)
        pts_c = catmull_pts([
            (sx * 0.90, -2.48 + abs(sx) * 0.35, 15.85 + cz * 0.12),
            (sx * 1.12, -1.78, 16.60 + alt * cz),
            (sx * 1.06, -0.82, 16.92 + alt * 0.9 * cz),
            (sx * 0.78, 0.04, 16.52 + alt * 0.4 * cz),
            (sx * 0.48, 0.54, 15.75),
        ], 4)
        raios_c = [esp_c * (0.45 + 0.55 * math.sin(math.pi * i / (len(pts_c) - 1))) for i in range(len(pts_c))]
        cristas_cab.append(tubo_var(f"cr_{idx}", pts_c, raios_c, M_OSSO, seg=8))

    escuros_cab = []
    for s in (1, -1):
        escuros_cab.append(sphere(f"orb_{s}", (s * 0.54, -2.50, 15.46), 0.34, M_ESCURO, C, sub=2))
    escuros_cab.append(lofta_oval("boca_cav", [
        (14.08, 0, -2.40, 0.50, 0.24),
        (14.40, 0, -2.52, 0.66, 0.28),
        (14.68, 0, -2.44, 0.46, 0.22),
    ], M_ESCURO, seg=14))

    for s in (1, -1):
        cristas_cab.append(tubo_var(f"presa_s_{s}", [
            (s * 0.36, -2.56, 14.62), (s * 0.34, -2.60, 14.30)
        ], [0.095, 0.015], M_OSSO, seg=8))
        cristas_cab.append(tubo_var(f"presa_i_{s}", [
            (s * 0.24, -2.50, 14.16), (s * 0.24, -2.54, 14.38)
        ], [0.08, 0.015], M_OSSO, seg=8))

    add("cabeca", join([pesc, cranio] + arcada_pts + cristas_cab + escuros_cab, "cabeca"), "cabeca")

    # Olhos amarelos emissivos (levemente inclinados para olhar predador)
    for l, s in (("e", 1), ("d", -1)):
        ol = sphere(f"olho_{l}", (s * 0.56, -2.72, 15.48), 0.22, M_OLHO, C, sub=2, scale=(1.22, 0.70, 0.72))
        add(f"olho_{l}", ol, "cabeca")

    # ==========================================================
    # 4. BRAÇOS, ANTEBRAÇOS E MÃOS COM GARRAS (braco_e/d, antebraco_e/d)
    # ==========================================================
    for l, s in (("e", 1), ("d", -1)):
        ombro = sphere(f"omb_{l}", (s * 3.18, -0.15, 12.68), 1.32, M_DORSO, C, sub=2)
        bicep = lofta_oval(f"bic_{l}", [
            (9.45, s * 3.82, -0.25, 0.88, 0.86),
            (10.85, s * 3.68, -0.20, 1.08, 1.04),
            (12.25, s * 3.35, -0.15, 1.14, 1.10),
        ], M_MUSCULO, seg=14)
        add(f"braco_{l}", join([ombro, bicep], f"braco_{l}"), f"braco_{l}")

        ant = lofta_oval(f"ant_{l}", [
            (6.50, s * 4.18, -0.96, 0.70, 0.70),
            (7.95, s * 4.02, -0.62, 0.92, 0.88),
            (9.55, s * 3.82, -0.25, 0.94, 0.90),
        ], M_DORSO, seg=14)
        palma = lofta_oval(f"pal_{l}", [
            (5.40, s * 4.20, -1.26, 0.70, 0.46),
            (6.10, s * 4.20, -1.08, 0.78, 0.58),
            (6.62, s * 4.18, -0.96, 0.68, 0.62),
        ], M_MUSCULO, seg=12)
        garras = [ant, palma]
        finger_specs = [
            (s * 3.78, -1.34, 5.50, s * 3.52, -1.82, 4.68, s * 3.38, -1.70, 3.95),
            (s * 4.20, -1.40, 5.40, s * 4.12, -1.92, 4.52, s * 3.92, -1.78, 3.78),
            (s * 4.60, -1.28, 5.50, s * 4.66, -1.76, 4.68, s * 4.42, -1.62, 3.98),
            (s * 3.62, -1.08, 5.82, s * 3.10, -1.46, 5.24, s * 3.18, -1.60, 4.62),
        ]
        for fi, (x0, y0, z0, x1, y1, z1, x2, y2, z2) in enumerate(finger_specs):
            garras.append(tubo_var(f"ded_{l}_{fi}", [(x0, y0, z0), (x1, y1, z1)], [0.23, 0.16], M_DORSO, seg=8))
            garras.append(tubo_var(f"gar_{l}_{fi}", [(x1, y1, z1), (x2, y2, z2)], [0.16, 0.025], M_GARRA, seg=8))
        add(f"antebraco_{l}", join(garras, f"antebraco_{l}"), f"antebraco_{l}")

    # ==========================================================
    # 5. PERNAS, CANELAS E PÉS COM GARRAS (transição suave do quadril!)
    # ==========================================================
    for l, s in (("e", 1), ("d", -1)):
        # Topo da coxa acompanha organicamente o quadril (sem degrau quadrado)
        coxa = lofta_oval(f"cox_{l}", [
            (3.80, s * 1.98, -0.52, 0.92, 0.96),
            (5.45, s * 1.94, -0.36, 1.24, 1.28),
            (6.75, s * 1.68, -0.10, 1.28, 1.24),
            (7.55, s * 1.25, 0.02, 1.05, 1.05),
        ], M_MUSCULO, seg=16)
        joelho = sphere(f"joe_{l}", (s * 1.98, -0.60, 3.90), 0.90, M_DORSO, C, sub=2)
        add(f"perna_{l}", join([coxa, joelho], f"perna_{l}"), f"perna_{l}")

        canela = lofta_oval(f"can_{l}", [
            (0.65, s * 2.00, 0.12, 0.68, 0.72),
            (2.25, s * 2.02, 0.06, 0.96, 1.04),
            (3.82, s * 1.98, -0.48, 0.88, 0.90),
        ], M_DORSO, seg=14)
        pe = lofta_oval(f"pe_{l}", [
            (0.02, s * 2.00, -0.60, 0.96, 1.32),
            (0.46, s * 2.00, -0.48, 0.90, 1.24),
            (0.86, s * 2.00, -0.06, 0.72, 0.84),
        ], M_DORSO, seg=14)
        pecas_pe = [canela, pe]
        for ti, dx in enumerate((-0.48, 0.0, 0.48)):
            tx = s * 2.00 + dx
            pecas_pe.append(tubo_var(f"gpe_{l}_{ti}", [
                (tx, -1.62, 0.34), (tx, -2.14, 0.24), (tx, -2.48, 0.03)
            ], [0.18, 0.13, 0.025], M_GARRA, seg=8))
        add(f"canela_{l}", join(pecas_pe, f"canela_{l}"), f"canela_{l}")

    # ==========================================================
    # 6. ASAS GIGANTES DE MORCEGO (ZERO FRESTAS — MEMBRANAS SEGUEM OS OSSOS!)
    # ==========================================================
    for l, s in (("e", 1), ("d", -1)):
        P_OMBRO = Vector((s * 1.40, 1.50, 12.45))
        P_COTOV = Vector((s * 4.50, 2.35, 15.20))
        P_PULSO = Vector((s * 7.60, 2.15, 19.00))
        P_PONTA = Vector((s * 18.80, 3.05, 26.80))   # asas ainda mais altas e imponentes (como na foto!)

        P_D1_FIM = Vector((s * 17.20, 3.55, 19.20))
        P_D2_FIM = Vector((s * 13.40, 3.45, 13.00))
        P_D3_FIM = Vector((s * 7.80, 2.75, 9.20))
        P_QUADRIL_ASA = Vector((s * 1.85, 1.35, 8.20))

        # --- Segmento interno (osso: asa_e / asa_d) ---
        arm_in_pts = catmull_pts([P_OMBRO, P_COTOV, P_PULSO], 6)
        arm_in_r = [0.70 - 0.18 * (i / (len(arm_in_pts) - 1)) for i in range(len(arm_in_pts))]
        osso_in = tubo_var(f"asa_osso_in_{l}", arm_in_pts, arm_in_r, M_OSSO, seg=12)

        # Articulação óssea do pulso (fecha e dá peso orgânico)
        junta_pulso = sphere(f"asa_pulso_{l}", tuple(P_PULSO), 0.62, M_OSSO, C, sub=2)

        d3_pts = catmull_pts([P_PULSO, (P_PULSO + P_D3_FIM) * 0.5 + Vector((0, 0.35, 0)), P_D3_FIM], 6)
        d3_r = [0.36 * (1 - 0.72 * i / (len(d3_pts) - 1)) for i in range(len(d3_pts))]
        dedo_in = tubo_var(f"asa_dedo_in_{l}", d3_pts, d3_r, M_OSSO, seg=10)

        # Membrana interna segue EXATAMENTE `arm_in_pts` no topo e `d3_pts` na lateral externa!
        tronco_edge = [P_OMBRO.lerp(P_QUADRIL_ASA, t / 6.0) for t in range(7)]
        # Construir malha quadrada (arm_in_pts[u] <-> tronco_edge/d3_pts)
        bm_in = bmesh.new()
        nu, nv = 12, 8
        n_dir = Vector((0, 1, 0))
        f_g, b_g = [], []
        for i in range(nu + 1):
            u = i / nu
            top = eval_polyline(arm_in_pts, u)
            bot = P_QUADRIL_ASA.lerp(P_D3_FIM, u)
            # Recorte em arco na borda de baixo
            dir_up = (top - bot)
            if dir_up.length > 1e-4:
                bot = bot + dir_up.normalized() * (math.sin(u * math.pi) * 1.45)
            cf, cb = [], []
            for j in range(nv + 1):
                v = j / nv
                # Na borda direita (u=1), acompanha d3_pts exatamente!
                if i == nu:
                    p = eval_polyline(d3_pts, v)
                elif i == 0:
                    p = eval_polyline(tronco_edge, v)
                else:
                    p = top.lerp(bot, v)
                    # Curvatura suave
                    p = p + n_dir * (math.sin(u * math.pi) * math.sin(v * math.pi) * 0.45)
                cf.append(bm_in.verts.new(p + n_dir * 0.07))
                cb.append(bm_in.verts.new(p - n_dir * 0.07))
            f_g.append(cf)
            b_g.append(cb)
        for i in range(nu):
            for j in range(nv):
                bm_in.faces.new((f_g[i][j], f_g[i + 1][j], f_g[i + 1][j + 1], f_g[i][j + 1]))
                bm_in.faces.new((b_g[i][j], b_g[i][j + 1], b_g[i + 1][j + 1], b_g[i + 1][j]))
        for i in range(nu):
            bm_in.faces.new((f_g[i][0], b_g[i][0], b_g[i + 1][0], f_g[i + 1][0]))
            bm_in.faces.new((f_g[i][nv], f_g[i + 1][nv], b_g[i + 1][nv], b_g[i][nv]))
        for j in range(nv):
            bm_in.faces.new((f_g[0][j], f_g[0][j + 1], b_g[0][j + 1], b_g[0][j]))
            bm_in.faces.new((f_g[nu][j], b_g[nu][j], b_g[nu][j + 1], f_g[nu][j + 1]))
        bmesh.ops.recalc_face_normals(bm_in, faces=bm_in.faces)
        memb_in = mesh_obj(f"asa_memb_in_{l}", bm_in, M_MEMBRANA, C, smooth=True)

        add(f"asa_{l}", join([osso_in, junta_pulso, dedo_in, memb_in], f"asa_{l}"), f"asa_{l}")

        # --- Segmento externo (osso: asa_ponta_e / asa_ponta_d) ---
        garra_pulso = tubo_var(f"asa_garra_{l}", [
            P_PULSO + Vector((0, -0.15, 0.15)),
            P_PULSO + Vector((s * 0.30, -0.95, 1.05)),
            P_PULSO + Vector((s * 0.48, -1.65, 0.90)),
        ], [0.28, 0.16, 0.025], M_GARRA, seg=8)

        lead_pts = catmull_pts([
            P_PULSO,
            P_PULSO.lerp(P_PONTA, 0.45) + Vector((0, -0.20, 1.35)),
            P_PONTA,
        ], 8)
        lead_r = [0.52 * (1 - 0.84 * i / (len(lead_pts) - 1)) for i in range(len(lead_pts))]
        osso_lead = tubo_var(f"asa_lead_{l}", lead_pts, lead_r, M_OSSO, seg=12)

        d1_pts = catmull_pts([P_PULSO, (P_PULSO + P_D1_FIM) * 0.5 + Vector((0, 0.25, 0.65)), P_D1_FIM], 7)
        d1_r = [0.36 * (1 - 0.82 * i / (len(d1_pts) - 1)) for i in range(len(d1_pts))]
        osso_d1 = tubo_var(f"asa_d1_{l}", d1_pts, d1_r, M_OSSO, seg=10)

        d2_pts = catmull_pts([P_PULSO, (P_PULSO + P_D2_FIM) * 0.5 + Vector((0, 0.30, 0.35)), P_D2_FIM], 7)
        d2_r = [0.36 * (1 - 0.82 * i / (len(d2_pts) - 1)) for i in range(len(d2_pts))]
        osso_d2 = tubo_var(f"asa_d2_{l}", d2_pts, d2_r, M_OSSO, seg=10)

        # 3 painéis de membrana externos colados EXATAMENTE às curvas dos dedos (ZERO FRESTAS!)
        p_m1 = membrana_curva(f"am1_{l}", lead_pts, d1_pts, sag=1.55, esp=0.13, mat=M_MEMBRANA, nu=12, nv=8)
        p_m2 = membrana_curva(f"am2_{l}", d1_pts, d2_pts, sag=1.75, esp=0.13, mat=M_MEMBRANA, nu=12, nv=8)
        p_m3 = membrana_curva(f"am3_{l}", d2_pts, d3_pts, sag=1.65, esp=0.13, mat=M_MEMBRANA, nu=12, nv=8)

        add(f"asa_ponta_{l}", join([garra_pulso, osso_lead, osso_d1, osso_d2, p_m1, p_m2, p_m3], f"asa_ponta_{l}"), f"asa_ponta_{l}")


construir()

# ==========================================================
# 7. ESQUELETO (rig_monstro_voador)
# ==========================================================
arm = bpy.data.armatures.new("esqueleto_monstro_voador")
rig = bpy.data.objects.new("rig_monstro_voador", arm)
C.objects.link(rig)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="EDIT")
eb = arm.edit_bones


def osso(n, a, b, pai=None):
    x = eb.new(n)
    x.head, x.tail = Vector(a), Vector(b)
    if pai:
        x.parent = eb[pai]


osso("raiz", (0, 0, 0), (0, 1.5, 0))
osso("quadril", (0, 0, 7.6), (0, 0, 9.2), "raiz")
osso("tronco", (0, 0, 7.8), (0, -0.3, 13.6), "quadril")
osso("cabeca", (0, -0.5, 13.6), (0, -1.0, 17.1), "tronco")
for l, s in (("e", 1), ("d", -1)):
    osso(f"braco_{l}", (s * 3.18, -0.15, 12.68), (s * 3.82, -0.25, 9.50), "tronco")
    osso(f"antebraco_{l}", (s * 3.82, -0.25, 9.50), (s * 4.20, -1.18, 5.55), f"braco_{l}")
    osso(f"perna_{l}", (s * 1.55, -0.05, 7.25), (s * 1.98, -0.52, 3.85), "quadril")
    osso(f"canela_{l}", (s * 1.98, -0.52, 3.85), (s * 2.00, -0.20, 0.25), f"perna_{l}")
    osso(f"asa_{l}", (s * 1.40, 1.50, 12.45), (s * 7.60, 2.15, 19.00), "tronco")
    osso(f"asa_ponta_{l}", (s * 7.60, 2.15, 19.00), (s * 18.80, 3.05, 26.80), f"asa_{l}")

bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()

for nome, ob in O.items():
    mw = ob.matrix_world.copy()
    ob.parent = rig
    ob.parent_type = "BONE"
    ob.parent_bone = OSSO[nome]
    bpy.context.view_layer.update()
    ob.matrix_world = mw

print("[monstro_voador] peças:", len(O), "faces:", sum(len(o.data.polygons) for o in O.values()))
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
