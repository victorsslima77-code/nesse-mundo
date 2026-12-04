"""ESTÁTUAS DE PEDRA da fronteira: 10 avatares de blocos (mesmo corpo R6 dos personagens) esculpidos em pedra cinza com
veios brancos (marble_rock_01 escurecida = "pedra da velha pedreira"), cada um numa pose congelada, sobre um pedestal
de rocha bruta com musgo na base. Rosto esculpido em relevo (sobrancelhas, nariz, boca), cabelo/elmo/capuz em pedra,
desgaste nas arestas e marcas de cinzel no pedestal. Mais uma versão PARTIDA AO MEIO (estatua_partida: duas metades com
fratura irregular e entulho), usada no momento da revelação.
Cada estátua é um objeto `estatua_<pose>` na origem do seu pedestal, enfileiradas em X a cada 9 (frente para -Y).
Uso: blender -b --factory-startup --python scripts/rascunho/estatuas_pedra.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector, Matrix, Euler, noise
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "estatuas_pedra"
NOME_COLECAO = "PROP_ESTATUAS_PEDRA"
CATALOGO = "Props/Cenario"
DESCRICAO = ("10 estátuas de pedra cinza com veios brancos (avatares de blocos em poses congeladas) sobre pedestais de rocha, "
             "e uma versão partida ao meio com entulho. Altura ~6,6 com pedestal.")
TAGS = ("estatua", "pedra", "fronteira", "marmore", "prop")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
rnd = random.Random(11)

M_PEDRA = mat_foto("est_pedra", "marble_rock_01", rough=0.82, tint=(0.62, 0.63, 0.64), normal=1.1)
M_PEDRA_ESC = mat_foto("est_pedra_sombra", "marble_rock_01", rough=0.85, tint=(0.42, 0.43, 0.44), normal=1.1)
M_BASE = mat_foto("est_pedestal", "quarry_wall", rough=0.9, tint=(0.66, 0.66, 0.66), normal=1.2)
M_MUSGO = mat_foto("est_musgo", "forest_floor", rough=0.95, tint=(0.28, 0.4, 0.2), normal=0.8)
M_FRATURA = mat_foto("est_fratura", "marble_rock_01", rough=0.9, tint=(0.82, 0.83, 0.84), normal=1.6)

UV = 2.2   # textura em escala de pedra talhada (veios visíveis no corpo de 5,3)


def gasto(bm, amp=0.035, freq=2.2, seed=0.0):
    """Desgaste leve: empurra os vértices pelo ruído (arestas irregulares de pedra esculpida à mão)."""
    for v in bm.verts:
        n = v.normal if v.normal.length > 0 else Vector((0, 0, 1))
        v.co += n * noise.noise(v.co * freq + Vector((seed, seed * 0.3, 0))) * amp


def bloco(sx, sy, sz, bev=0.12, sub=2):
    """Bloco de cantos arredondados, centrado na origem, subdividido para o desgaste."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bev, segments=3, affect="EDGES", profile=0.5)
    bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=sub, use_grid_fill=True)
    bm.normal_update()
    return bm


def cabeca_bm():
    """Cabeça cilíndrica arredondada (raio 0,74, altura 1,24, bordas 0,2), pivô no pescoço."""
    bm = bmesh.new()
    perfil = []
    r, h, b = 0.74, 1.24, 0.2
    perfil.append((0, 0))
    for k in range(9):
        a = -math.pi / 2 + (math.pi / 2) * k / 8
        perfil.append((r - b + b * math.cos(a), b + b * math.sin(a)))
    for k in range(9):
        a = (math.pi / 2) * k / 8
        perfil.append((r - b + b * math.cos(a), h - b + b * math.sin(a)))
    perfil.append((0, h))
    seg = 40
    rings = []
    for k in range(seg):
        a = math.tau * k / seg
        rings.append([bm.verts.new((px * math.cos(a), px * math.sin(a), pz)) for px, pz in perfil])
    for k in range(seg):
        A, B = rings[k], rings[(k + 1) % seg]
        for i in range(len(perfil) - 1):
            try:
                bm.faces.new((A[i], B[i], B[i + 1], A[i + 1]))
            except ValueError:
                pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, vec=(0, 0, 0.06), verts=bm.verts)
    return bm


def para_obj(nome, bm, mat, M):
    bm.transform(M)
    ob = mesh_obj(nome, bm, mat, C, smooth=True)
    uv_caixa(ob, UV)
    return ob


def rosto(P, Mcab, estilo):
    """Feições em relevo na frente (-Y) da cabeça: sobrancelhas, nariz, lábios, orelhas."""
    def peca(sx, sy, sz, loc, rot=(0, 0, 0), mat=M_PEDRA):
        bm = bloco(sx, sy, sz, bev=min(sx, sy, sz) * 0.45, sub=1)
        M = Mcab @ Matrix.Translation(loc) @ Euler(rot).to_matrix().to_4x4()
        P.append(para_obj("feicao", bm, mat, M))
    zc = 0.66
    inc = {"bravo": 0.35, "triste": -0.3, "medo": -0.4, "neutro": 0.0, "grito": 0.15}[estilo]
    for s in (-1, 1):
        peca(0.34, 0.12, 0.08, (s * 0.24, -0.72, zc + 0.2), (0, s * inc, 0))
        peca(0.2, 0.06, 0.12, (s * 0.24, -0.735, zc + 0.03), mat=M_PEDRA_ESC)        # olho fundo (sombra)
        peca(0.12, 0.26, 0.34, (s * 0.76, 0.0, zc), (0, 0, 0))                       # orelha
    bm = bmesh.new()                                                                  # nariz = cunha
    vs = [bm.verts.new(v) for v in ((-0.09, -0.72, zc + 0.12), (0.09, -0.72, zc + 0.12), (0.12, -0.72, zc - 0.12),
                                     (-0.12, -0.72, zc - 0.12), (0, -0.88, zc - 0.1))]
    for fc in ((0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 3, 2, 1)):
        bm.faces.new([vs[i] for i in fc])
    bm.transform(Mcab); P.append(mesh_obj("nariz", bm, M_PEDRA, C, smooth=False)); uv_caixa(P[-1], UV)
    if estilo == "grito":
        peca(0.3, 0.08, 0.22, (0, -0.72, zc - 0.3), mat=M_PEDRA_ESC)
    else:
        peca(0.32, 0.08, 0.07, (0, -0.73, zc - 0.28), (0, 0.12 if estilo == "triste" else 0, 0))


def cabelo(P, Mcab, tipo):
    if tipo == "careca":
        return
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=0.81)
    for v in list(bm.verts):
        if v.co.z < -0.05:
            v.co.z = -0.05 + (v.co.z + 0.05) * 0.1
    bmesh.ops.scale(bm, vec=(1, 1, 0.62), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0.02, 1.0), verts=bm.verts)
    gasto(bm, 0.03, 4.0, 3)
    P.append(para_obj("cabelo_calota", bm, M_PEDRA, Mcab))
    if tipo in ("longo", "coque", "capuz"):
        nuca = bloco(1.5, 0.5, 0.95 if tipo == "longo" else 0.6, bev=0.22, sub=2)
        gasto(nuca, 0.04, 3.0, 5)
        P.append(para_obj("cabelo_nuca", nuca, M_PEDRA, Mcab @ Matrix.Translation((0, 0.42, 0.62 if tipo == "longo" else 0.9))))
    if tipo == "coque":
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=0.36)
        gasto(bm, 0.03, 5, 8); P.append(para_obj("coque", bm, M_PEDRA, Mcab @ Matrix.Translation((0, 0.35, 1.48))))
    if tipo == "elmo":
        cinta = bloco(1.68, 1.68, 0.22, bev=0.1, sub=1)
        P.append(para_obj("elmo_cinta", cinta, M_PEDRA, Mcab @ Matrix.Translation((0, 0, 0.98))))
        nasal = bloco(0.16, 0.12, 0.55, bev=0.05, sub=1)
        P.append(para_obj("elmo_nasal", nasal, M_PEDRA, Mcab @ Matrix.Translation((0, -0.84, 0.8))))
        crista = bloco(0.18, 1.2, 0.32, bev=0.08, sub=1)
        P.append(para_obj("elmo_crista", crista, M_PEDRA, Mcab @ Matrix.Translation((0, 0.05, 1.58))))
    if tipo == "capuz":
        cap = bloco(1.68, 1.5, 0.3, bev=0.14, sub=2); gasto(cap, 0.04, 2.5, 9)
        P.append(para_obj("capuz", cap, M_PEDRA, Mcab @ Matrix.Translation((0, 0.12, 1.22))))


def corpo(nome, pose, cabelo_tipo, rosto_estilo, extras=None, roupa="tunica"):
    """Monta o avatar de pedra com as rotações da pose (graus): tronco, cabeca, braco_e/d (x, y, z), perna_e/d (x)."""
    P = []
    Rq = lambda k: Euler([math.radians(a) for a in pose.get(k, (0, 0, 0))]).to_matrix().to_4x4()
    zq = pose.get("quadril_z", 2.0)
    Mraiz = Matrix.Translation((0, 0, pose.get("raiz_z", 0.0))) @ Euler([math.radians(a) for a in pose.get("raiz", (0, 0, 0))]).to_matrix().to_4x4()
    Mquad = Mraiz @ Matrix.Translation((0, 0, zq))
    Mtronco = Mquad @ Rq("tronco")
    # tronco (com a borda da túnica / cinto em relevo)
    b = bloco(2.0, 1.0, 2.0, bev=0.12); gasto(b, 0.03, 2.5, 1)
    P.append(para_obj("tronco", b, M_PEDRA, Mtronco @ Matrix.Translation((0, 0, 1.0))))
    cinto = bloco(2.06, 1.06, 0.26, bev=0.08, sub=1)
    P.append(para_obj("cinto", cinto, M_PEDRA_ESC if roupa == "tunica" else M_PEDRA, Mtronco @ Matrix.Translation((0, 0, 0.32))))
    gola = bloco(1.1, 1.04, 0.18, bev=0.07, sub=1)
    P.append(para_obj("gola", gola, M_PEDRA, Mtronco @ Matrix.Translation((0, 0, 1.92))))
    if roupa == "capa":
        capa = bloco(2.1, 0.22, 3.2, bev=0.1, sub=2); gasto(capa, 0.05, 2, 4)
        P.append(para_obj("capa", capa, M_PEDRA, Mtronco @ Matrix.Translation((0, 0.62, 0.4)) @ Euler((math.radians(-6), 0, 0)).to_matrix().to_4x4()))
    if roupa == "vestido":
        saia = bmesh.new()
        bmesh.ops.create_cone(saia, cap_ends=True, segments=24, radius1=1.45, radius2=1.05, depth=1.7)
        bmesh.ops.scale(saia, vec=(1, 0.72, 1), verts=saia.verts)
        gasto(saia, 0.05, 2.5, 6)
        P.append(para_obj("saia", saia, M_PEDRA, Mquad @ Matrix.Translation((0, 0, -0.5))))
    # cabeça
    Mcab = Mtronco @ Matrix.Translation((0, 0, 2.0)) @ Rq("cabeca")
    hb = cabeca_bm(); gasto(hb, 0.02, 3.0, 2)
    P.append(para_obj("cabeca", hb, M_PEDRA, Mcab))
    rosto(P, Mcab, rosto_estilo)
    cabelo(P, Mcab, cabelo_tipo)
    # braços (pivô no ombro) e mãos
    maos = {}
    for s, k in ((1, "braco_e"), (-1, "braco_d")):
        Mb = Mtronco @ Matrix.Translation((s * 1.49, 0, 1.78)) @ Rq(k)
        bb = bloco(0.98, 0.98, 1.56, bev=0.12); gasto(bb, 0.03, 2.5, 3 + s)
        P.append(para_obj(k, bb, M_PEDRA, Mb @ Matrix.Translation((0, 0, -0.78))))
        punho = bloco(1.02, 1.02, 0.22, bev=0.08, sub=1)
        P.append(para_obj("punho", punho, M_PEDRA_ESC, Mb @ Matrix.Translation((0, 0, -1.5))))
        mb = bloco(0.86, 0.86, 0.5, bev=0.16); gasto(mb, 0.025, 4, 7 + s)
        P.append(para_obj("mao", mb, M_PEDRA, Mb @ Matrix.Translation((0, 0, -1.82))))
        maos[k] = Mb @ Matrix.Translation((0, 0, -1.85))
    # pernas e sapatos
    if roupa != "vestido" or pose.get("pernas_visiveis", True):
        for s, k in ((1, "perna_e"), (-1, "perna_d")):
            Mp = Mquad @ Matrix.Translation((s * 0.5, 0, 0)) @ Rq(k)
            pb = bloco(0.98, 0.98, 1.5, bev=0.12); gasto(pb, 0.03, 2.5, 10 + s)
            P.append(para_obj(k, pb, M_PEDRA, Mp @ Matrix.Translation((0, 0, -0.75))))
            sb = bloco(1.0, 1.25, 0.5, bev=0.14); gasto(sb, 0.025, 4, 12 + s)
            P.append(para_obj("sapato", sb, M_PEDRA_ESC, Mp @ Matrix.Translation((0, -0.12, -1.75))))
    if extras:
        extras(P, maos, Mtronco, Mcab)
    return P


def pedestal(P, seed, alt=0.9):
    r = random.Random(seed)
    bm = bmesh.new()
    bmesh.ops.create_cylinder(bm, cap_ends=True, segments=10, radius1=2.3, radius2=2.05, depth=alt) if hasattr(bmesh.ops, "create_cylinder") else \
        bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=2.3, radius2=2.05, depth=alt)
    bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=2, use_grid_fill=True)
    for v in bm.verts:
        d = Vector((v.co.x, v.co.y, 0))
        if d.length > 0.1:
            v.co += d.normalized() * noise.noise(v.co * 1.3 + Vector((seed, 0, 0))) * 0.22
        v.co.z += alt / 2 - 0.25
    bm.normal_update()
    o = mesh_obj("pedestal", bm, M_BASE, C, smooth=False); uv_caixa(o, 3); P.append(o)
    # marcas de cinzel: sulcos paralelos na face da frente do pedestal
    for k in range(7):
        x = -1.2 + k * 0.4 + r.uniform(-0.05, 0.05)
        sulco = bloco(0.06, 0.08, alt * 0.55, bev=0.02, sub=0)
        o = para_obj("cinzel", sulco, M_PEDRA_ESC, Matrix.Translation((x, -2.14, alt * 0.45)) @ Euler((0, math.radians(r.uniform(-12, 12)), 0)).to_matrix().to_4x4())
        P.append(o)
    # musgo e terra na base
    for k in range(5):
        a = r.uniform(0, math.tau)
        P.append(bola("musgo", (2.15 * math.cos(a), 2.15 * math.sin(a), 0.0), r.uniform(0.4, 0.75), M_MUSGO, C,
                      escala=(1.6, 1.0, 0.35), sub=2, amp=0.25, seed=seed + k, achatar_base=0.0))
        uv_caixa(P[-1], 2)
    return alt - 0.25


# ------------------------------------------------------------------ acessórios em pedra
def lanca(P, maos, Mt, Mc):
    M = maos["braco_d"]
    haste = bmesh.new(); bmesh.ops.create_cone(haste, cap_ends=True, segments=10, radius1=0.13, radius2=0.11, depth=7.4)
    P.append(para_obj("lanca", haste, M_PEDRA, M @ Matrix.Translation((0, -0.1, 1.0))))
    ponta = bmesh.new(); bmesh.ops.create_cone(ponta, cap_ends=True, segments=4, radius1=0.32, radius2=0.0, depth=1.0)
    P.append(para_obj("lanca_ponta", ponta, M_PEDRA, M @ Matrix.Translation((0, -0.1, 5.2))))
    esc = bloco(0.3, 1.9, 2.4, bev=0.14, sub=2); gasto(esc, 0.04, 2, 3)
    P.append(para_obj("escudo", esc, M_PEDRA, maos["braco_e"] @ Matrix.Translation((0.35, -0.2, 0.3))))


def cesto(P, maos, Mt, Mc):
    c = bmesh.new(); bmesh.ops.create_cone(c, cap_ends=True, segments=20, radius1=0.7, radius2=1.0, depth=1.0)
    gasto(c, 0.03, 4, 2)
    P.append(para_obj("cesto", c, M_PEDRA, Mc @ Matrix.Translation((0, 0, 1.75))))
    for k in range(6):
        fr = bmesh.new(); bmesh.ops.create_uvsphere(fr, u_segments=12, v_segments=8, radius=0.3)
        a = math.tau * k / 6
        P.append(para_obj("fruta", fr, M_PEDRA, Mc @ Matrix.Translation((0.45 * math.cos(a), 0.45 * math.sin(a), 2.3))))


def bengala(P, maos, Mt, Mc):
    h = bmesh.new(); bmesh.ops.create_cone(h, cap_ends=True, segments=10, radius1=0.12, radius2=0.12, depth=2.0)
    P.append(para_obj("bengala", h, M_PEDRA, maos["braco_d"] @ Matrix.Translation((0, -0.1, -0.85))))
    cabo = bloco(0.6, 0.26, 0.26, bev=0.1, sub=1)
    P.append(para_obj("bengala_cabo", cabo, M_PEDRA, maos["braco_d"] @ Matrix.Translation((0.15, -0.1, 0.1))))


def crianca_colo(P, maos, Mt, Mc):
    """Bebê de pedra embrulhado (bloco arredondado + cabecinha) apoiado nos dois braços."""
    emb = bloco(1.3, 0.95, 1.7, bev=0.4, sub=2); gasto(emb, 0.05, 2, 4)
    M = Mt @ Matrix.Translation((0, -1.25, 0.55)) @ Euler((0, math.radians(70), 0)).to_matrix().to_4x4()
    P.append(para_obj("bebe_manta", emb, M_PEDRA, M))
    cb = cabeca_bm(); bmesh.ops.scale(cb, vec=(0.55, 0.55, 0.55), verts=cb.verts)
    P.append(para_obj("bebe_cabeca", cb, M_PEDRA, M @ Matrix.Translation((0, 0, 0.75)) @ Euler((0, math.radians(-70), 0)).to_matrix().to_4x4()))


def livro(P, maos, Mt, Mc):
    lv = bloco(1.3, 0.3, 1.0, bev=0.06, sub=1)
    P.append(para_obj("livro", lv, M_PEDRA, Mt @ Matrix.Translation((0, -1.75, 0.55)) @ Euler((math.radians(-55), 0, 0)).to_matrix().to_4x4()))


def martelo(P, maos, Mt, Mc):
    cabo = bmesh.new(); bmesh.ops.create_cone(cabo, cap_ends=True, segments=10, radius1=0.12, radius2=0.12, depth=2.4)
    M = maos["braco_d"] @ Euler((math.radians(90), 0, 0)).to_matrix().to_4x4()
    P.append(para_obj("martelo_cabo", cabo, M_PEDRA, M @ Matrix.Translation((0, 0, 0.8))))
    cab = bloco(0.5, 0.5, 1.1, bev=0.08, sub=1)
    P.append(para_obj("martelo_cabeca", cab, M_PEDRA, M @ Matrix.Translation((0, 0, 1.95)) @ Euler((0, math.radians(90), 0)).to_matrix().to_4x4()))


# ------------------------------------------------------------------ poses
POSES = [
    ("soldado", dict(braco_d=(-20, 0, 0), braco_e=(-45, 0, 20), cabeca=(0, 0, -10), perna_e=(-10, 0, 0), perna_d=(8, 0, 0)), "elmo", "bravo", lanca, "capa"),
    ("mae_bebe", dict(braco_d=(-48, 0, 22), braco_e=(-48, 0, -22), cabeca=(20, 0, 0), tronco=(4, 0, 0)), "longo", "triste", crianca_colo, "vestido"),
    ("velho_bengala", dict(braco_d=(-22, 0, 0), braco_e=(10, 0, 4), tronco=(14, 0, 0), cabeca=(-12, 0, 0), perna_e=(-6, 0, 0)), "careca", "neutro", bengala, "tunica"),
    ("menino_correndo", dict(braco_d=(-70, 0, 0), braco_e=(55, 0, 0), perna_e=(-40, 0, 0), perna_d=(30, 0, 0), tronco=(12, 0, 0), raiz_z=0.25), "curto", "medo", None, "tunica"),
    ("bracos_erguidos", dict(braco_d=(-165, -18, 0), braco_e=(-165, 18, 0), cabeca=(-20, 0, 0)), "curto", "grito", None, "tunica"),
    ("mulher_cesto", dict(braco_d=(-172, -6, 0), braco_e=(-172, 6, 0), perna_e=(-12, 0, 0)), "coque", "neutro", cesto, "vestido"),
    ("ajoelhado", dict(perna_e=(-90, 0, 0), perna_d=(0, 0, 0), quadril_z=1.25, braco_d=(-60, 0, -30), braco_e=(-60, 0, 30), cabeca=(25, 0, 0), tronco=(10, 0, 0)), "capuz", "triste", None, "capa"),
    ("apontando", dict(braco_d=(-90, 0, 0), braco_e=(5, 0, 6), cabeca=(-5, 0, 0), perna_d=(-14, 0, 0)), "curto", "bravo", None, "tunica"),
    ("leitor", dict(braco_d=(-50, 0, 14), braco_e=(-50, 0, -14), cabeca=(30, 0, 0)), "longo", "neutro", livro, "capa"),
    ("ferreiro_martelo", dict(braco_d=(-150, 0, 0), braco_e=(-15, 0, 10), perna_e=(-14, 0, 0), perna_d=(10, 0, 0), tronco=(-6, 0, 0)), "careca", "bravo", martelo, "tunica"),
]


def montar(nome, pose, cab, rost, extra, roupa, x):
    P = []
    alt = pedestal(P, hash(nome) % 100)
    pose = dict(pose); pose["raiz_z"] = pose.get("raiz_z", 0.0) + alt
    if pose.get("quadril_z") is None:
        pose["quadril_z"] = 2.0
    P += corpo(nome, pose, cab, rost, extra, roupa)
    ob = join(P, f"estatua_{nome}")
    ob.location.x = x
    return ob


def partida(x):
    """Estátua (pose 'apontando') partida em diagonal na cintura: metade de cima tombada ao lado, fratura clara e entulho."""
    P = []
    alt = pedestal(P, 77)
    base_pose = dict(POSES[7][1]); base_pose["raiz_z"] = alt
    partes = corpo("partida", base_pose, "curto", "medo", None, "tunica")
    baixo, cima = [], []
    corte_z = alt + 2.0 + 0.7
    for o in partes:
        zc_ = sum(v.co.z for v in o.data.vertices) / max(1, len(o.data.vertices))
        (cima if zc_ > corte_z + 0.4 or o.name.startswith(("cabeca", "cabelo", "feicao", "nariz", "braco", "punho", "mao", "gola")) else baixo).append(o)
    # tronco: corta em dois com bisect (fratura diagonal irregular)
    tronco = [o for o in partes if o.name.startswith("tronco")][0]
    t2 = tronco.copy(); t2.data = tronco.data.copy(); C.objects.link(t2)
    for ob, manter_cima in ((tronco, False), (t2, True)):
        bm = bmesh.new(); bm.from_mesh(ob.data)
        pl_co = Vector((0, 0, corte_z)); pl_no = Vector((0.35, 0.1, 1)).normalized()
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        res = bmesh.ops.bisect_plane(bm, geom=geom, plane_co=pl_co, plane_no=pl_no, clear_outer=manter_cima is False, clear_inner=manter_cima)
        corte = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
        if corte:
            fill = bmesh.ops.holes_fill(bm, edges=corte, sides=0)
            for fc in fill["faces"]:
                fc.material_index = 1
                for v in fc.verts:
                    v.co += pl_no * noise.noise(v.co * 3.0) * 0.12
        bm.to_mesh(ob.data); bm.free()
        ob.data.materials.append(M_FRATURA)
        uv_caixa(ob, UV)
    if tronco in cima:
        cima.remove(tronco)
    if tronco not in baixo:
        baixo.append(tronco)
    cima.append(t2)
    if t2 in baixo:
        baixo.remove(t2)
    sup = join(cima, "estatua_partida_cima")
    # metade de cima tomba para o lado (+X, frente da câmera) e fica caída no chão
    piv = Vector((1.2, 0, corte_z))
    sup.data.transform(Matrix.Translation(-piv))
    sup.location = piv + Vector((2.6, -0.8, -corte_z + 1.05))
    sup.rotation_euler = (0, math.radians(84), math.radians(18))
    inf = join(P + baixo, "estatua_partida_base")
    # entulho: lascas da fratura espalhadas
    for k in range(16):
        a = rnd.uniform(-1.2, 1.6); rr = rnd.uniform(1.8, 4.5)
        lasca = bola(f"entulho{k}", (rr * math.cos(a), rr * math.sin(a) - 0.5, 0.15), rnd.uniform(0.15, 0.45), [M_FRATURA, M_PEDRA], C,
                     escala=(1.3, 1.0, 0.7), sub=1, amp=0.35, seed=k, achatar_base=-0.2)
        for p_ in lasca.data.polygons:
            p_.material_index = 0 if rnd.random() < 0.5 else 1
        uv_caixa(lasca, UV)
        lasca.parent = inf
    for ob in (inf, sup):
        ob.location.x += x
    return inf, sup


xs = 0.0
for (nome, pose, cab, rost, extra, roupa) in POSES:
    montar(nome, pose, cab, rost, extra, roupa, xs)
    xs += 9.0
partida(xs + 2)

mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects), "faces:", sum(len(o.data.polygons) for o in C.all_objects if o.type == "MESH"))
