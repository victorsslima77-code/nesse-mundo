"""ANJO DA GUARDA (episódio 'O Pior Anjo da Guarda'): avatar R6 de anjo da guarda com DUAS variantes completas
no mesmo esqueleto (troque visibilidade no three.js, escalado para ~0,32x como anjinho no ombro):

1) ANJO PERFEITO (bonitinho, das outras crianças):
   - tronco_perf + saia_perf (túnica branca impecável, capa de ombros dourada, broche de estrela no peito, barra pregueada)
   - braco_perf_e/d (mangas certinhas com punho dourado)
   - aureola_perf (anel dourado perfeito + 4 estrelinhas brilhantes)
   - asa_grande_e/d (asas bonitinhas e cheias em 2 camadas de penas curvadas)

2) MILA — ANJINHA ESTRANHA (do protagonista):
   - tronco_mila + saia_mila (túnica creme folgada/torta, cinto dourado escorregando na diagonal, remendo costurado na barra)
   - braco_mila_e/d (mangas largas e compridas demais, desalinhadas)
   - aureola_torta (auréola entortada/amassada com curativo enrolado + faísca)
   - asa_pequena_e/d (asinhas minúsculas assimétricas com peninha espetada fora do lugar, murcham no osso asa_e/d)
   - antena_cabelo (mecha arrepiada no topo da cabeça)

Mesmos ossos e faixa de rosto do kit (biblioteca/rosto/). Personagem liso e fosco (sem granulado)."""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector

D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())

NOME = "anjo_guarda"
NOME_COLECAO = "PERSONAGEM_ANJO_GUARDA"
CATALOGO = "Personagens"
DESCRICAO = ("Avatar R6 de anjo da guarda com duas variantes trocáveis no mesmo rig: Anjo Perfeito (túnica impecável, "
             "broche de estrela, auréola com estrelas, asas duplas cheias) e Mila Estranha (túnica folgada com cinto torto "
             "e remendo, mangas compridas, auréola torta com curativo, asinhas minúsculas assimétricas). Mesmos ossos e rosto do kit.")
TAGS = ("personagem", "anjo", "anjo_da_guarda", "mila", "asas")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

# Materiais lisos e foscos (Biblia de estilo: personagens sem granulado)
M_PELE = mat_flat("ang_pele", (0.95, 0.78, 0.64), rough=0.60)
M_TUNICA = mat_flat("ang_tunica", (0.95, 0.96, 0.99), rough=0.52)
M_TUNICA_AZ = mat_flat("ang_tunica_azul", (0.76, 0.88, 0.98), rough=0.54)
M_FAIXA = mat_flat("ang_faixa", (0.96, 0.78, 0.24), rough=0.38, metal=0.35)
M_ASA_PERF = mat_flat("ang_asa_perf", (0.96, 0.97, 1.0), rough=0.48, emit=(0.94, 0.96, 1.0), emit_str=0.28)
M_ASA_INTER = mat_flat("ang_asa_inter", (0.98, 0.92, 0.72), rough=0.50, emit=(1.0, 0.92, 0.65), emit_str=0.22)
M_AUREOLA = mat_flat("ang_aureola", (1.0, 0.84, 0.22), rough=0.32, metal=0.35, emit=(1.0, 0.86, 0.30), emit_str=1.65)
M_ESTRELA = mat_flat("ang_estrela", (1.0, 0.94, 0.56), rough=0.28, emit=(1.0, 0.92, 0.45), emit_str=1.8)
M_SAPATO = mat_flat("ang_sapato", (0.90, 0.76, 0.36), rough=0.50)

# Materiais da Mila (estranha, fofa-desajeitada)
M_MILA_TUN = mat_flat("mila_tunica", (0.90, 0.86, 0.78), rough=0.64)
M_MILA_REM = mat_flat("mila_remendo", (0.58, 0.74, 0.88), rough=0.72)
M_MILA_COST = mat_flat("mila_costura", (0.28, 0.24, 0.22), rough=0.75)
M_MILA_FAIXA = mat_flat("mila_faixa", (0.86, 0.64, 0.24), rough=0.56)
M_MILA_ASA = mat_flat("mila_asa", (0.92, 0.88, 0.80), rough=0.62, emit=(0.95, 0.88, 0.70), emit_str=0.14)
M_MILA_CUR = mat_flat("mila_curativo", (0.94, 0.76, 0.58), rough=0.65)
M_MILA_AUR = mat_flat("mila_aureola", (0.92, 0.74, 0.24), rough=0.45, metal=0.25, emit=(0.98, 0.76, 0.24), emit_str=1.15)
M_MILA_MEIA = mat_flat("mila_meia", (0.86, 0.36, 0.34), rough=0.65)

M_CABELO = mat_flat("ang_cabelo", (0.92, 0.78, 0.36), rough=0.68)
M_ROSTO = mat_flat("ang_rosto", (1, 1, 1), rough=0.62)

Z_QUADRIL, Z_OMBRO = 2.0, 4.0
CAB_Z0, CAB_R, CAB_H, CAB_ARR = 4.06, 0.74, 1.24, 0.2
CAB_MEIO = CAB_Z0 + CAB_H / 2


def bloco(name, mn, mx, mat, bev=0.12):
    return box(name, mn, mx, mat, C, bev=bev, seg=3)


def torno(name, prof, mat, steps=64, z=0.0):
    bm = bmesh.new()
    vs = [bm.verts.new((r, 0, zz)) for r, zz in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, z))
    return mesh_obj(name, bm, mat, C, smooth=True)


def arco(name, a0, a1, r0, r1, z0, z1, mat, n=36):
    bm = bmesh.new(); rings = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n); s, c = math.sin(a), -math.cos(a)
        rings.append([bm.verts.new((r * s, r * c, z)) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1))])
    for i in range(n):
        A, B = rings[i], rings[i + 1]
        for k in range(4):
            bm.faces.new((A[k], B[k], B[(k + 1) % 4], A[(k + 1) % 4]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(name, bm, mat, C, smooth=True); bevel(ob, 0.03, 2, harden=False)
    return ob


def criar_pena(name, comp, larg, esp, mat, loc, rot):
    """Pena organica arredondada (elipsoide achatado e levemente afilado na ponta)."""
    ob = sphere(name, (0, 0, 0), 0.5, mat, C, sub=2, scale=(comp, esp, larg))
    ob.rotation_euler = rot
    ob.location = loc
    return ob


def criar_asa_perfeita(nome, s):
    """Asa bonitinha e fofa em 2 camadas de penas em arco classico de anjo."""
    parts = []
    ox, oy, oz = s * 0.44, 0.55, 3.48
    # Ombro emplumado suave
    parts.append(sphere(f"{nome}_ombro", (ox + s * 0.52, oy + 0.14, oz + 0.25), 0.42, M_ASA_PERF, C, sub=2, scale=(1.55, 0.60, 1.15)))
    # Camada externa (7 penas longas arqueadas formando silhueta de coracao/asa angelical)
    ext = [
        (0.92, 0.16, 0.62, 1.35, 0.44, 0.16, 0.52),
        (1.62, 0.30, 0.80, 1.75, 0.42, 0.15, 0.34),
        (2.18, 0.46, 0.62, 1.85, 0.40, 0.14, 0.08),
        (2.12, 0.48, 0.22, 1.72, 0.38, 0.14, -0.14),
        (1.78, 0.44, -0.18, 1.50, 0.36, 0.13, -0.34),
        (1.36, 0.36, -0.54, 1.24, 0.34, 0.12, -0.54),
        (0.92, 0.26, -0.82, 0.96, 0.30, 0.11, -0.74),
    ]
    for k, (dx, dy, dz, comp, larg, esp, ang) in enumerate(ext):
        parts.append(criar_pena(f"{nome}_e{k}", comp, larg, esp, M_ASA_PERF, (ox + s * dx, oy + dy, oz + dz), (0.0, -s * ang, -s * 0.24)))
    # Camada interna dourada-suave (4 peninhas curtas de cobertura)
    inn = [
        (0.85, 0.08, 0.30, 0.95, 0.34, 0.14, 0.25),
        (1.25, 0.18, 0.15, 1.05, 0.32, 0.13, -0.02),
        (1.08, 0.18, -0.18, 0.92, 0.30, 0.12, -0.28),
        (0.78, 0.14, -0.45, 0.76, 0.28, 0.11, -0.52),
    ]
    for k, (dx, dy, dz, comp, larg, esp, ang) in enumerate(inn):
        parts.append(criar_pena(f"{nome}_i{k}", comp, larg, esp, M_ASA_INTER, (ox + s * dx, oy + dy, oz + dz), (0.0, -s * ang, -s * 0.20)))
    return join(parts, nome)


def criar_asa_estranha(nome, s):
    """Asinha minuscula e assimetrica da Mila: pequenina, desajeitada e com uma peninha arrepiada fora de ordem."""
    parts = []
    ox, oy, oz = s * 0.44, 0.55, 3.42
    # Lado direito um tiquinho menor e mais torto que o esquerdo (assimetria adoravelmente estranha!)
    escala = 1.0 if s > 0 else 0.84
    parts.append(sphere(f"{nome}_ombro", (ox + s * 0.22 * escala, oy + 0.08, oz + 0.02), 0.20 * escala, M_MILA_ASA, C, sub=2, scale=(1.1, 0.55, 0.95)))
    specs = [
        (0.46, 0.14, 0.14, 0.64, 0.22, 0.11, 0.38 if s > 0 else 0.18),
        (0.64, 0.22, -0.08, 0.58, 0.20, 0.10, -0.10 if s > 0 else -0.28),
        (0.42, 0.16, -0.26, 0.46, 0.18, 0.09, -0.48),
    ]
    for k, (dx, dy, dz, comp, larg, esp, ang) in enumerate(specs):
        parts.append(criar_pena(f"{nome}_p{k}", comp * escala, larg * escala, esp, M_MILA_ASA, (ox + s * dx * escala, oy + dy, oz + dz * escala), (0.0, -s * ang, -s * 0.20)))
    # Peninha rebelde espetada para cima/fora!
    rebel_ang = 1.15 if s > 0 else -0.95
    parts.append(criar_pena(f"{nome}_rebel", 0.46, 0.14, 0.08, M_MILA_ASA, (ox + s * 0.52 * escala, oy + 0.18, oz + (0.34 if s > 0 else -0.32)), (0.25, -s * rebel_ang, -s * 0.35)))
    return join(parts, nome)


def construir():
    o = {}

    # === 1. VARIANTE PERFEITA (bonitinha, limpa, radiante) ===
    tp1 = bloco("tp_base", (-1.02, -0.52, Z_QUADRIL), (1.02, 0.52, Z_OMBRO), M_TUNICA, 0.12)
    tp2 = bloco("tp_cinto", (-1.08, -0.58, Z_QUADRIL + 0.14), (1.08, 0.58, Z_QUADRIL + 0.46), M_FAIXA, 0.06)
    tp3 = bloco("tp_gola", (-0.72, -0.56, Z_OMBRO - 0.22), (0.72, 0.56, Z_OMBRO + 0.05), M_TUNICA_AZ, 0.08)
    tp4 = bloco("tp_gola_ouro", (-0.75, -0.58, Z_OMBRO - 0.26), (0.75, 0.58, Z_OMBRO - 0.18), M_FAIXA, 0.03)
    # Estrelinha/broche dourado no peito
    tp5 = sphere("tp_broche", (0, -0.58, Z_OMBRO - 0.55), 0.22, M_ESTRELA, C, sub=2, scale=(1.0, 0.45, 1.0))
    tp6 = bloco("tp_faixa_v", (-0.16, -0.56, Z_QUADRIL + 0.44), (0.16, -0.49, Z_OMBRO - 0.22), M_FAIXA, 0.03)
    o["tronco_perf"] = join([tp1, tp2, tp3, tp4, tp5, tp6], "tronco_perf")

    # Saia/barra evasê bonitinha com pregas e detalhe azul/dourado
    sp1 = bloco("sp_base", (-1.14, -0.60, 1.08), (1.14, 0.60, Z_QUADRIL + 0.10), M_TUNICA, 0.16)
    sp2 = bloco("sp_azul", (-1.17, -0.62, 1.06), (1.17, 0.62, 1.32), M_TUNICA_AZ, 0.05)
    sp3 = bloco("sp_ouro", (-1.18, -0.63, 1.30), (1.18, 0.63, 1.42), M_FAIXA, 0.03)
    o["saia_perf"] = join([sp1, sp2, sp3], "saia_perf")

    # === 2. VARIANTE MILA (estranha, folgada, torta, remendada!) ===
    tm1 = bloco("tm_base", (-1.10, -0.58, Z_QUADRIL - 0.04), (1.10, 0.58, Z_OMBRO + 0.02), M_MILA_TUN, 0.16)
    # Cinto dourado escorregando torto na diagonal
    tm2 = bloco("tm_cinto", (-1.16, -0.63, -0.15), (1.16, 0.63, 0.15), M_MILA_FAIXA, 0.05)
    tm2.location = (0.0, 0.0, Z_QUADRIL + 0.30)
    tm2.rotation_euler = (0.0, 0.16, 0.0)
    # Gola larga meio caida para um ombro
    tm3 = bloco("tm_gola", (-0.82, -0.60, Z_OMBRO - 0.20), (0.82, 0.60, Z_OMBRO + 0.04), M_MILA_FAIXA, 0.05)
    tm3.rotation_euler = (0.0, -0.10, 0.0)
    # Remendo azul costurado na frente do peito/barriga
    tm4 = bloco("tm_remendo", (0.28, -0.62, Z_QUADRIL + 0.72), (0.86, -0.55, Z_QUADRIL + 1.24), M_MILA_REM, 0.03)
    tm5 = bloco("tm_cost1", (0.24, -0.64, Z_QUADRIL + 0.96), (0.36, -0.57, Z_QUADRIL + 1.02), M_MILA_COST, 0.01)
    tm6 = bloco("tm_cost2", (0.78, -0.64, Z_QUADRIL + 0.96), (0.90, -0.57, Z_QUADRIL + 1.02), M_MILA_COST, 0.01)
    tm7 = bloco("tm_cost3", (0.54, -0.64, Z_QUADRIL + 1.18), (0.60, -0.57, Z_QUADRIL + 1.30), M_MILA_COST, 0.01)
    o["tronco_mila"] = join([tm1, tm2, tm3, tm4, tm5, tm6, tm7], "tronco_mila")

    # Barra da tunica da Mila mais comprida e torta + remendo na barra
    sm1 = bloco("sm_base", (-1.20, -0.64, 0.92), (1.20, 0.64, Z_QUADRIL + 0.08), M_MILA_TUN, 0.18)
    sm1.rotation_euler = (0.0, -0.05, 0.0)
    sm2 = bloco("sm_rem", (-0.95, -0.67, 1.06), (-0.32, -0.58, 1.56), M_MILA_REM, 0.03)
    o["saia_mila"] = join([sm1, sm2], "saia_mila")

    # === 3. BRACOS, PERNAS E SAPATOS ===
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.02, s * 0.96))
        # Perna + meia vermelha so na perna esquerda (detalhe excentrico sutil na Mila via sapato!)
        o[f"perna_{lado}"] = bloco(f"perna_{lado}", (x0, -0.46, 0.42), (x1, 0.46, Z_QUADRIL), M_PELE, 0.10)
        o[f"sapato_{lado}"] = bloco(f"sapato_{lado}", (min(0, s), -0.60, 0.0), (max(0, s), 0.48, 0.48), M_SAPATO, 0.10)
        # Meia subida so no pe esquerdo (mostra na Mila, esconde no anjo perfeito)
        if lado == "e":
            o["meia_mila"] = bloco("meia_mila", (x0 - 0.03, -0.49, 0.44), (x1 + 0.03, 0.49, 1.15), M_MILA_MEIA, 0.06)

        ax0, ax1 = sorted((s * 1.02, s * 1.98))
        # Braco perfeito (manga certinha)
        mp1 = bloco(f"mp_m_{lado}", (ax0 - s * 0.04, -0.54, 2.86), (ax1 + s * 0.04, 0.54, Z_OMBRO), M_TUNICA, 0.12)
        mp2 = bloco(f"mp_p_{lado}", (ax0 - s * 0.05, -0.55, 2.82), (ax1 + s * 0.05, 0.55, 2.98), M_FAIXA, 0.04)
        mp3 = bloco(f"mp_h_{lado}", (ax0 + s * 0.04, -0.44, 2.0), (ax1 - s * 0.04, 0.44, 2.92), M_PELE, 0.12)
        o[f"braco_perf_{lado}"] = join([mp1, mp2, mp3], f"braco_perf_{lado}")

        # Braco da Mila (manga comprida e folgada demais, uma mais comprida que a outra!)
        z_manga = 2.28 if lado == "e" else 2.58
        mm1 = bloco(f"mm_m_{lado}", (ax0 - s * 0.10, -0.60, z_manga), (ax1 + s * 0.10, 0.60, Z_OMBRO + 0.04), M_MILA_TUN, 0.14)
        mm2 = bloco(f"mm_h_{lado}", (ax0 + s * 0.06, -0.42, 2.0), (ax1 - s * 0.06, 0.42, z_manga + 0.12), M_PELE, 0.12)
        o[f"braco_mila_{lado}"] = join([mm1, mm2], f"braco_mila_{lado}")

    # === 4. CABECA + ROSTO (padrao kit de expressoes) ===
    o["pescoco"] = cyl("pescoco", 0, 0, Z_OMBRO - 0.04, CAB_Z0 + 0.06, 0.42, mat=M_PELE, c=C, seg=32)
    prof = [(0.0, 0.0), (CAB_R - CAB_ARR, 0.0)]
    for i in range(1, 9):
        a = math.radians(-90 + 90 * i / 8); prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_ARR + CAB_ARR * math.sin(a)))
    for i in range(0, 9):
        a = math.radians(90 * i / 8); prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_H - CAB_ARR + CAB_ARR * math.sin(a)))
    prof.append((0.0, CAB_H))
    o["cabeca"] = torno("cabeca", prof, M_PELE, z=CAB_Z0)

    exec(open(os.path.join(SCRIPTS, "rosto.py"), encoding="utf-8").read(), globals())
    o["rosto"] = faixa_rosto("rosto", C, CAB_MEIO, raio=CAB_R, altura=CAB_H - 2 * CAB_ARR + 0.12, mat=M_ROSTO)

    # === 5. AUREOLAS (Perfeita com estrelinhas vs Torta com curativo!) ===
    pts_au = [(0.70 * math.cos(a), 0.70 * math.sin(a), 5.86) for a in [math.tau * i / 36 for i in range(37)]]
    au_p_parts = [tube("au_p_anel", pts_au, 0.095, M_AUREOLA, C, res=3)]
    for k in range(4):
        ang = k * math.pi * 0.5 + 0.4
        au_p_parts.append(sphere(f"au_p_st_{k}", (0.94 * math.cos(ang), 0.94 * math.sin(ang), 5.92 + 0.08 * (k % 2)), 0.11, M_ESTRELA, C, sub=2))
    o["aureola_perf"] = join(au_p_parts, "aureola_perf")

    # Aureola torta da Mila: oval amassada, inclinada 24 graus, com curativo enrolado no lado!
    pts_t = []
    for i in range(33):
        a = math.tau * i / 32
        r = 0.64 + 0.09 * math.sin(a * 2.0 + 0.5) - 0.06 * math.cos(a * 3.0)
        x = r * math.cos(a) + 0.14
        y = r * math.sin(a)
        z = 5.74 + 0.24 * math.cos(a) + 0.06 * math.sin(a * 2.0)
        pts_t.append((x, y, z))
    au_m1 = tube("au_m_anel", pts_t, 0.085, M_MILA_AUR, C, res=3)
    # Curativo/band-aid enrolado na lateral da aureola torta!
    au_m2 = cyl("au_m_cur", 0.78, 0.0, 5.84, 6.14, 0.13, 0.13, M_MILA_CUR, C, seg=14)
    au_m2.rotation_euler = (0.35, 0.42, 0.0)
    o["aureola_torta"] = join([au_m1, au_m2], "aureola_torta")

    # Cabelo curto opcional (anjos perfeitos dos figurantes) + antena arrepiada opcional (Mila)
    def calota(nome, z_borda):
        f = 0.07
        p = [(CAB_R + f, z_borda)]
        for i in range(0, 9):
            a = math.radians(90 * i / 8)
            p.append((CAB_R - CAB_ARR + (CAB_ARR + f) * math.cos(a), CAB_Z0 + CAB_H - CAB_ARR + (CAB_ARR + f) * math.sin(a)))
        p.append((0.0, CAB_Z0 + CAB_H + f))
        return torno(nome, p, M_CABELO, steps=48)

    topo = CAB_Z0 + CAB_H
    c1 = calota("ac_calota", topo - 0.34)
    c2 = arco("ac_nuca", 70, 290, CAB_R - 0.02, CAB_R + 0.07, topo - 0.65, topo - 0.2, M_CABELO)
    o["cabelo_curto"] = join([c1, c2], "cabelo_curto")

    # Mecha arrepiada "ahoge" no topo da cabeca da Mila (da silhueta engracada/desastrada!)
    pts_ah = [(0.0, 0.02, topo + 0.04), (0.14, -0.04, topo + 0.42), (0.38, -0.10, topo + 0.66), (0.58, -0.12, topo + 0.50)]
    o["antena_mila"] = tube("antena_mila", pts_ah, 0.075, M_CABELO, C, res=3)

    # === 6. ASAS (Grandes Bonitinhas vs Pequenas Estranhas/Assimetricas) ===
    for lado, s in (("e", 1), ("d", -1)):
        o[f"asa_grande_{lado}"] = criar_asa_perfeita(f"asa_grande_{lado}", s)
        o[f"asa_pequena_{lado}"] = criar_asa_estranha(f"asa_pequena_{lado}", s)
    return o


def esqueleto(objs):
    arm = bpy.data.armatures.new("esqueleto_anjo_guarda")
    rig = bpy.data.objects.new("rig_anjo_guarda", arm)
    C.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.edit_bones
    def osso(nome, cab, cauda, pai=None):
        b = eb.new(nome); b.head, b.tail = Vector(cab), Vector(cauda)
        if pai: b.parent = eb[pai]
    osso("raiz", (0, 0, 0), (0, 0.8, 0))
    osso("quadril", (0, 0, Z_QUADRIL), (0, 0, Z_QUADRIL + 0.5), "raiz")
    osso("tronco", (0, 0, Z_QUADRIL), (0, 0, Z_OMBRO), "quadril")
    osso("cabeca", (0, 0, Z_OMBRO), (0, 0, CAB_Z0 + CAB_H), "tronco")
    osso("aureola", (0, 0, 5.82), (0, 0, 6.22), "cabeca")
    for lado, s in (("e", 1), ("d", -1)):
        osso(f"braco_{lado}", (s * 1.5, 0, Z_OMBRO - 0.22), (s * 1.5, 0, 2.0), "tronco")
        osso(f"perna_{lado}", (s * 0.5, 0, Z_QUADRIL), (s * 0.5, 0, 0.0), "quadril")
        osso(f"asa_{lado}", (s * 0.44, 0.55, 3.45), (s * 1.85, 0.75, 3.65), "tronco")
    bpy.ops.object.mode_set(mode="OBJECT")
    liga = {
        "tronco_perf": "tronco", "saia_perf": "quadril",
        "tronco_mila": "tronco", "saia_mila": "quadril",
        "meia_mila": "perna_e",
        "pescoco": "cabeca", "cabeca": "cabeca", "rosto": "cabeca",
        "cabelo_curto": "cabeca", "antena_mila": "cabeca",
        "aureola_perf": "aureola", "aureola_torta": "aureola",
    }
    for lado in ("e", "d"):
        liga.update({
            f"braco_perf_{lado}": f"braco_{lado}",
            f"braco_mila_{lado}": f"braco_{lado}",
            f"perna_{lado}": f"perna_{lado}",
            f"sapato_{lado}": f"perna_{lado}",
            f"asa_grande_{lado}": f"asa_{lado}",
            f"asa_pequena_{lado}": f"asa_{lado}",
        })
    bpy.context.view_layer.update()
    for nome, on in liga.items():
        ob = objs[nome]; mw = ob.matrix_world.copy()
        ob.parent = rig; ob.parent_type = "BONE"; ob.parent_bone = on
        bpy.context.view_layer.update(); ob.matrix_world = mw
    return rig


objs = construir()
esqueleto(objs)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
