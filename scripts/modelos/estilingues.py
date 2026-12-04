"""ESTILINGUES E PEDRAS da batalha da fronteira.
- `estilingue_dia` (madeira clara) e `estilingue_noite` (madeira escura): forquilha natural de galho, afinando para as pontas,
  com nós e calos na madeira, cabo descascado com empunhadura de tira de couro em espiral, amarrações de couro nas pontas,
  dois elásticos de borracha (um pouco caídos) e a bolsa de couro com costura. Altura ~1,9 (cabe na mão do avatar).
  Origem no centro da empunhadura (onde a mão segura), forquilha para +Z, frente para -Y.
- `estilingue_puxado`: mesma forquilha com os elásticos esticados para trás e a bolsa com uma pedra (pose de mira).
- `pedra_municao_0..7`: seixos de rio com formatos diferentes (raio 0,18-0,32), textura de rocha real.
- `saco_pedras`: saco de couro com cordão, aberto, cheio de pedras (pendura na cintura).
Uso: blender -b --factory-startup --python scripts/rascunho/estilingues.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector, Matrix, Euler, noise
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "estilingues"
NOME_COLECAO = "PROP_ESTILINGUES"
CATALOGO = "Props/Personagem"
DESCRICAO = ("Estilingues de forquilha natural (madeira clara do dia, escura da noite, e um puxado em mira) com couro e borracha, "
             "8 pedras de munição e um saco de couro com pedras.")
TAGS = ("estilingue", "pedra", "batalha", "couro", "madeira", "prop")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
rnd = random.Random(5)

M_MAD_D = mat_foto("est_madeira_clara", "medieval_wood", rough=0.7, tint=(1.0, 0.82, 0.6), normal=0.9)
M_MAD_N = mat_foto("est_madeira_escura", "medieval_wood", rough=0.7, tint=(0.45, 0.32, 0.24), normal=0.9)
M_CASCA = mat_foto("est_casca", "bark_brown_01", rough=0.9, tint=(0.8, 0.7, 0.6), normal=1.0)
M_COURO = mat_foto("est_couro", "brown_leather", rough=0.9, tint=(0.62, 0.47, 0.34), normal=1.2)
M_COURO_N = mat_foto("est_couro_escuro", "brown_leather", rough=0.6, tint=(0.45, 0.32, 0.25), normal=0.8)
M_BORRACHA = mat_flat("est_borracha", (0.45, 0.24, 0.09), rough=0.4, spec=0.5)
M_LINHA = mat_flat("est_costura", (0.86, 0.78, 0.6), rough=0.7)
M_SEIXO = mat_foto("est_seixo", "rock_boulder_dry", rough=0.75, tint=(0.85, 0.83, 0.8), normal=1.0)
M_SEIXO2 = mat_foto("est_seixo_escuro", "river_small_rocks", rough=0.7, normal=1.0)


def catmull(pts, n=10):
    P = [Vector(p) for p in pts]
    P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2])
    return out


def ramo(bm, pts, r0, r1, seg=12, n=10, nos=0, seed=0.0, idx=0, uvl=None, irreg=0.12):
    """Tubo afinando de r0 a r1 ao longo de uma curva suave, com irregularidade de galho e nós (calos)."""
    C_ = catmull(pts, n)
    anel_ant = None
    L = 0.0
    pos_nos = [rnd.uniform(0.2, 0.8) for _ in range(nos)]
    for i, p in enumerate(C_):
        t = i / (len(C_) - 1)
        d = (C_[min(i + 1, len(C_) - 1)] - C_[max(i - 1, 0)]).normalized()
        a = d.orthogonal().normalized(); b = d.cross(a)
        r = r0 + (r1 - r0) * t
        for pn in pos_nos:
            r *= 1 + 0.35 * math.exp(-((t - pn) / 0.035) ** 2)
        if i:
            L += (C_[i] - C_[i - 1]).length
        anel = []
        for k in range(seg):
            ang = math.tau * k / seg
            rr = r * (1 + irreg * noise.noise(Vector((math.cos(ang) * 2, math.sin(ang) * 2, t * 9 + seed))))
            anel.append(bm.verts.new(p + (a * math.cos(ang) + b * math.sin(ang)) * rr))
        if anel_ant:
            for k in range(seg):
                f = bm.faces.new((anel_ant[k], anel_ant[(k + 1) % seg], anel[(k + 1) % seg], anel[k]))
                f.material_index = idx
                if uvl:
                    for lp, (u, v) in zip(f.loops, ((k / seg, Lp), ((k + 1) / seg, Lp), ((k + 1) / seg, L), (k / seg, L))):
                        lp[uvl].uv = (u * 0.6, v * 1.4)
        Lp = L
        anel_ant = anel
    # tampas arredondadas nas pontas (ponta cortada a faca: plana e levemente chanfrada)
    f = bm.faces.new(list(reversed(anel_ant))); f.material_index = idx
    return C_


def forquilha(nome, mat_mad, mat_couro, puxado=False, x=0.0):
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
    # cabo (de baixo para a forquilha), dois braços que abrem e sobem
    cabo = [(0, 0, -0.75), (0.02, 0.01, -0.3), (0, 0, 0.15), (-0.01, 0, 0.45)]
    ramo(bm, cabo, 0.135, 0.15, seg=14, n=8, nos=1, seed=1, idx=0, uvl=uvl)
    braco_e = [(-0.01, 0, 0.42), (0.14, 0, 0.62), (0.3, 0.02, 0.9), (0.36, 0.0, 1.15)]
    braco_d = [(-0.01, 0, 0.42), (-0.15, 0, 0.62), (-0.31, -0.02, 0.88), (-0.35, 0.0, 1.14)]
    Ce = ramo(bm, braco_e, 0.13, 0.085, seg=12, n=8, nos=1, seed=2, idx=0, uvl=uvl)
    Cd = ramo(bm, braco_d, 0.13, 0.085, seg=12, n=8, nos=1, seed=3, idx=0, uvl=uvl)
    # galhinho cortado (toco) no cabo e casca que sobrou na junção
    ramo(bm, [(0.05, 0, 0.05), (0.16, -0.04, 0.12), (0.22, -0.06, 0.15)], 0.05, 0.035, seg=8, n=4, seed=4, idx=0, uvl=uvl)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(nome, bm, [mat_mad, mat_couro, M_BORRACHA, M_LINHA, M_CASCA], C, smooth=True)
    P = [ob]
    # casca na junção da forquilha (anel irregular)
    bmc = bmesh.new()
    ramo(bmc, [(0, 0, 0.32), (0, 0, 0.5)], 0.16, 0.155, seg=14, n=3, seed=6, idx=0, irreg=0.2)
    P.append(mesh_obj(nome + "_casca", bmc, M_CASCA, C, smooth=True)); uv_caixa(P[-1], 0.6)
    # empunhadura: tira de couro em espiral (hélice achatada)
    bmh = bmesh.new()
    voltas = 7; npt = voltas * 16
    hel = []
    for k in range(npt + 1):
        t = k / npt
        a = t * voltas * math.tau
        z = -0.62 + t * 0.85
        hel.append((math.cos(a) * 0.158, math.sin(a) * 0.158, z))
    ramo(bmh, hel[::2], 0.03, 0.03, seg=6, n=2, seed=7, idx=0, irreg=0.0)
    for v in bmh.verts:
        rr = math.hypot(v.co.x, v.co.y)
        if rr > 0:
            k = 1 - 0.35 * (rr - 0.158) / 0.03 if rr > 0.158 else 1
            v.co.x *= k if rr > 0.158 else 1; v.co.y *= k if rr > 0.158 else 1
    P.append(mesh_obj(nome + "_empunhadura", bmh, mat_couro, C, smooth=True)); uv_caixa(P[-1], 0.4)
    # amarrações de couro nas pontas + pontas dos elásticos
    pontas = [Ce[-3], Cd[-3]]
    for i, pt in enumerate(pontas):
        tor = bmesh.new()
        bmesh.ops.create_cone(tor, cap_ends=True, segments=14, radius1=0.11, radius2=0.11, depth=0.12)
        bmesh.ops.translate(tor, vec=pt, verts=tor.verts)
        P.append(mesh_obj(nome + f"_amarra{i}", tor, mat_couro, C, smooth=True)); uv_caixa(P[-1], 0.3)
    # bolsa de couro + elásticos
    if puxado:
        bolsa_c = Vector((0, 1.15, 0.95))
    else:
        bolsa_c = Vector((0, -0.42, 0.5))
    bmb = bmesh.new()
    bmesh.ops.create_cube(bmb, size=1.0)
    bmesh.ops.scale(bmb, vec=(0.46, 0.08, 0.24), verts=bmb.verts)
    bmesh.ops.bevel(bmb, geom=list(bmb.edges), offset=0.025, segments=2, affect="EDGES")
    bmesh.ops.subdivide_edges(bmb, edges=list(bmb.edges), cuts=3, use_grid_fill=True)
    for v in bmb.verts:                                   # bolsa curvada (côncava para dentro)
        v.co.y += 0.12 * (v.co.x / 0.21) ** 2
    if puxado:
        bmesh.ops.rotate(bmb, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "Z"), verts=bmb.verts)
    bmesh.ops.translate(bmb, vec=bolsa_c, verts=bmb.verts)
    P.append(mesh_obj(nome + "_bolsa", bmb, mat_couro, C, smooth=True)); uv_caixa(P[-1], 0.25)
    # costura da bolsa (pontinhos claros na borda)
    bms = bmesh.new()
    for k in range(14):
        u = -0.17 + 0.34 * k / 13
        for zz in (-0.075, 0.075):
            p = Vector((u, 0.12 * (u / 0.21) ** 2 - 0.035, zz))
            if puxado:
                p = Matrix.Rotation(math.pi / 2, 3, "Z") @ p
            c_ = bmesh.ops.create_cube(bms, size=0.022)
            bmesh.ops.translate(bms, vec=p + bolsa_c, verts=c_["verts"])
    P.append(mesh_obj(nome + "_costura", bms, M_LINHA, C))
    # elásticos: da ponta até a lateral da bolsa, com leve barriga
    for i, pt in enumerate(pontas):
        s = 1 if i == 0 else -1
        if puxado:
            fim = bolsa_c + Vector((s * 0.05, -0.2, 0))
            meio = (Vector(pt) + fim) / 2
        else:
            fim = bolsa_c + Vector((s * 0.21, 0.02, 0))
            meio = (Vector(pt) + fim) / 2 + Vector((0, 0.02, -0.08))
        bme = bmesh.new()
        ramo(bme, [pt, meio, fim], 0.05 if not puxado else 0.036, 0.046 if not puxado else 0.032, seg=8, n=8, seed=9 + i, idx=0, irreg=0.0)
        P.append(mesh_obj(nome + f"_elastico{i}", bme, M_BORRACHA, C, smooth=True))
    if puxado:
        P.append(bola(nome + "_pedra", tuple(bolsa_c + Vector((0, 0.02, 0))), 0.17, M_SEIXO, C, escala=(1.1, 0.9, 0.85), sub=3, amp=0.12, seed=3))
        uv_caixa(P[-1], 0.5)
    uv_caixa(P[0], 0.5) if False else None
    o = join(P, nome)
    o.location.x = x
    return o


def seixos(x0):
    for k in range(8):
        r = rnd.uniform(0.18, 0.32)
        esc = (rnd.uniform(1.0, 1.45), rnd.uniform(0.85, 1.1), rnd.uniform(0.6, 0.85))
        o = bola(f"pedra_municao_{k}", (0, 0, 0), r, M_SEIXO if k % 3 else M_SEIXO2, C, escala=esc, sub=4, amp=0.08, freq=1.2, seed=k * 3.1)
        uv_caixa(o, 0.6)
        for v in o.data.vertices:            # face achatada de seixo de rio
            if v.co.z < -r * esc[2] * 0.6:
                v.co.z = -r * esc[2] * 0.6 + (v.co.z + r * esc[2] * 0.6) * 0.3
        o.location = (x0 + (k % 4) * 0.8, (k // 4) * 0.8, r * esc[2] * 0.62)


def saco(x):
    P = []
    bm = bmesh.new()
    perfil = [(0.0, -0.42), (0.36, -0.42), (0.52, -0.3), (0.58, -0.08), (0.55, 0.12), (0.42, 0.26), (0.3, 0.33), (0.31, 0.42), (0.38, 0.52)]
    seg = 32; rings = []
    for k in range(seg):
        ang = math.tau * k / seg
        fr = 1 + 0.06 * math.sin(ang * 9)          # franzido do couro
        ring = []
        for i, (r_, z_) in enumerate(perfil):
            rr = r_ * (fr if z_ > 0.2 else 1 + 0.045 * math.sin(ang * 7 + z_ * 6) + 0.05 * math.sin(ang * 2))
            ring.append(bm.verts.new((rr * math.cos(ang), rr * math.sin(ang), z_)))
        rings.append(ring)
    for k in range(seg):
        A, B = rings[k], rings[(k + 1) % seg]
        for i in range(len(perfil) - 1):
            try:
                bm.faces.new((A[i], B[i], B[i + 1], A[i + 1]))
            except ValueError:
                pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    for v in bm.verts:
        if Vector((v.co.x, v.co.y, 0)).length > 0.01:
            v.co += Vector((v.co.x, v.co.y, 0)).normalized() * noise.noise(v.co * 4) * 0.05
        v.co.x += 0.08 * max(0, -v.co.z)   # o peso das pedras deixa o saco caído para um lado
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.03)
    o = mesh_obj("saco_couro", bm, M_COURO, C, smooth=True); uv_caixa(o, 0.35); P.append(o)
    # cordão amarrado logo abaixo da borda, com as duas pontas caídas
    bmc = bmesh.new()
    pts = [(0.33 * math.cos(a), 0.33 * math.sin(a), 0.33) for a in [math.tau * k / 24 for k in range(25)]]
    ramo(bmc, pts, 0.028, 0.028, seg=6, n=2, seed=1, irreg=0.0)
    ramo(bmc, [(0.33, 0, 0.33), (0.5, -0.06, 0.15), (0.6, -0.1, -0.12)], 0.026, 0.024, seg=6, n=6, seed=2, irreg=0.0)
    ramo(bmc, [(0.33, 0, 0.33), (0.48, 0.08, 0.12), (0.54, 0.12, -0.16)], 0.026, 0.024, seg=6, n=6, seed=3, irreg=0.0)
    P.append(mesh_obj("saco_cordao", bmc, M_CORDAO, C, smooth=True))
    for k in range(9):
        a = rnd.uniform(0, math.tau); rr = rnd.uniform(0, 0.2)
        p = bola(f"saco_pedra{k}", (rr * math.cos(a), rr * math.sin(a), rnd.uniform(0.36, 0.5)), rnd.uniform(0.12, 0.18),
                 M_SEIXO if k % 2 else M_SEIXO2, C, escala=(1.2, 1.0, 0.8), sub=3, amp=0.1, seed=k)
        uv_caixa(p, 0.5); P.append(p)
    o = join(P, "saco_pedras")
    o.location = (x, 0, 0.42)
    return o


M_CORDAO = mat_flat("est_cordao", (0.32, 0.22, 0.13), rough=0.9)
forquilha("estilingue_dia", M_MAD_D, M_COURO, x=0.0)
forquilha("estilingue_noite", M_MAD_N, M_COURO_N, x=1.4)
forquilha("estilingue_puxado", M_MAD_D, M_COURO, puxado=True, x=2.8)
seixos(4.6)
saco(8.4)
for o in C.objects:
    if o.name.startswith("estilingue"):
        o.location.z = 0.8
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects), "faces:", sum(len(o.data.polygons) for o in C.all_objects if o.type == "MESH"))
