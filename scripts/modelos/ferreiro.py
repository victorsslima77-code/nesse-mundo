"""FERREIRO: o vilão de "As estátuas da FRONTEIRA". Avatar R6 (mesmos ossos e faixa de rosto do protagonista), homem
grandalhão do lado do dia: careca no alto com coroa de cabelo grisalho nas laterais, barba cheia castanho-escura com
fios grisalhos, sobrancelhas grossas de bloco (cara de quem esconde algo), camisa de linho cinza com mangas arregaçadas
(antebraço de fora), AVENTAL DE COURO grosso do peito ao joelho com bolso, rebites e costura, braçadeiras de couro, cinto
com tenaz e bolsinha, calça marrom, botas pesadas com bico reforçado, manchas de fuligem. Na mão direita (osso braco_d)
o MARTELO de ferreiro (objeto 'martelo'). Rosto pelo kit de expressões (sugestão: sorriso_malandro, meme_malvado,
raiva_contida, meme_sorriso_amarelo quando é desmascarado).
Uso: blender -b --factory-startup --python scripts/rascunho/ferreiro.py"""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())

NOME = "ferreiro"
NOME_COLECAO = "PERSONAGEM_FERREIRO"
CATALOGO = "Personagens"
DESCRICAO = ("Ferreiro grandalhão de blocos: careca com cabelo grisalho dos lados, barba castanha cheia, avental de couro com "
             "rebites, braçadeiras, cinto com tenaz, botas pesadas e martelo na mão direita. Mesmos ossos e faixa de rosto do protagonista.")
TAGS = ("personagem", "ferreiro", "vilao", "medieval", "avatar")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

M_PELE = mat_flat("fer_pele", (0.72, 0.47, 0.34), rough=0.62)
M_CAMISA = mat_flat("fer_camisa", (0.42, 0.4, 0.36), rough=0.75)
M_CALCA = mat_flat("fer_calca", (0.24, 0.15, 0.09), rough=0.7)
M_COURO = mat_flat("fer_avental", (0.36, 0.2, 0.1), rough=0.55)
M_COURO_ESC = mat_flat("fer_couro_escuro", (0.16, 0.09, 0.05), rough=0.5)
M_CABELO = mat_flat("fer_cabelo", (0.6, 0.58, 0.55), rough=0.85)
M_BARBA = mat_flat("fer_barba", (0.17, 0.1, 0.06), rough=0.85)
M_GRIS = mat_flat("fer_barba_gris", (0.36, 0.33, 0.3), rough=0.85)
M_SAPATO = mat_flat("fer_bota", (0.09, 0.06, 0.045), rough=0.5)
M_ROSTO = mat_flat("fer_rosto", (1, 1, 1), rough=0.62)
M_FERRO = mat_flat("fer_ferro", (0.09, 0.09, 0.1), rough=0.4, metal=0.85)
M_REBITE = mat_flat("fer_rebite", (0.62, 0.5, 0.3), rough=0.35, metal=0.8)
M_LINHA = mat_flat("fer_costura", (0.8, 0.7, 0.5), rough=0.7)
M_FULIGEM = mat_flat("fer_fuligem", (0.08, 0.07, 0.07), rough=0.9)
M_MAD = mat_flat("fer_cabo", (0.42, 0.28, 0.16), rough=0.7)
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
    """casca cilíndrica (0 graus = frente -Y)."""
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


def construir():
    o = {}
    o["tronco"] = bloco("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO), M_CAMISA)
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco(f"perna_{lado}", (x0, -0.49, 0.42), (x1, 0.49, Z_QUADRIL), M_CALCA, 0.1)
        bota = bloco(f"bota_{lado}", (min(0, s) * 1.03, -0.7, 0.0), (max(0, s) * 1.03, 0.54, 0.95), M_SAPATO, 0.14)
        bico = bloco(f"bico_{lado}", (min(0, s) * 0.95 + s * 0.04, -0.76, 0.0), (max(0, s) * 0.95 - s * 0.04 + s * 0.0, -0.4, 0.42), M_FERRO, 0.1)
        dobra = bloco(f"dobra_{lado}", (min(0, s) * 1.06, -0.58, 0.82), (max(0, s) * 1.06, 0.58, 1.12), M_COURO_ESC, 0.08)
        o[f"sapato_{lado}"] = join([bota, bico, dobra], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco(f"manga_{lado}", (ax0 - s * 0.03, -0.52, 3.05), (ax1 + s * 0.03, 0.52, Z_OMBRO), M_CAMISA, 0.1)
        arreg = bloco(f"manga_arregacada_{lado}", (ax0 - s * 0.06, -0.56, 2.9), (ax1 + s * 0.06, 0.56, 3.2), M_CAMISA, 0.12)
        braco = bloco(f"braco_pele_{lado}", (ax0 + s * 0.02, -0.47, 1.95), (ax1 - s * 0.02, 0.47, 3.0), M_PELE, 0.12)
        bracad = bloco(f"bracadeira_{lado}", (ax0 - s * 0.03, -0.52, 2.1), (ax1 + s * 0.03, 0.52, 2.62), M_COURO_ESC, 0.08)
        tiras = [bloco(f"tira_{lado}{k}", (ax0 - s * 0.06, -0.55, 2.2 + k * 0.24), (ax1 + s * 0.06, 0.55, 2.27 + k * 0.24), M_REBITE, 0.02) for k in range(2)]
        fulig = bloco(f"fuligem_{lado}", (ax0 + s * 0.2, -0.48, 2.7), (ax0 + s * 0.6, -0.46, 2.88), M_FULIGEM, 0.02)
        o[f"braco_{lado}"] = join([manga, arreg, braco, bracad, fulig] + tiras, f"braco_{lado}")
    o["pescoco"] = cyl("pescoco", 0, 0, Z_OMBRO - 0.04, CAB_Z0 + 0.06, 0.44, mat=M_PELE, c=C, seg=32)
    prof = [(0.0, 0.0), (CAB_R - CAB_ARR, 0.0)]
    for i in range(1, 9):
        a = math.radians(-90 + 90 * i / 8); prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_ARR + CAB_ARR * math.sin(a)))
    for i in range(0, 9):
        a = math.radians(90 * i / 8); prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_H - CAB_ARR + CAB_ARR * math.sin(a)))
    prof.append((0.0, CAB_H))
    o["cabeca"] = torno("cabeca", prof, M_PELE, z=CAB_Z0)
    exec(open(os.path.join(SCRIPTS, "rosto.py"), encoding="utf-8").read(), globals())
    o["rosto"] = faixa_rosto("rosto", C, CAB_MEIO, raio=CAB_R, altura=CAB_H - 2 * CAB_ARR + 0.12, mat=M_ROSTO)
    topo = CAB_Z0 + CAB_H
    # careca no alto: coroa de cabelo grisalho só nas laterais e na nuca
    c1 = arco("cabelo_lados", 58, 302, CAB_R - 0.02, CAB_R + 0.12, CAB_Z0 + 0.2, CAB_Z0 + 0.95, M_CABELO)
    # barba cheia: mandíbula + costeletas + bloco que cobre o queixo e desce até o peito, com mechas grisalhas
    b1 = arco("barba_mandibula", -86, 86, CAB_R - 0.03, CAB_R + 0.2, CAB_Z0 - 0.1, CAB_Z0 + 0.36, M_BARBA)
    b2 = arco("costeleta_e", 60, 86, CAB_R - 0.02, CAB_R + 0.15, CAB_Z0, CAB_Z0 + 0.9, M_BARBA)
    b3 = arco("costeleta_d", -86, -60, CAB_R - 0.02, CAB_R + 0.15, CAB_Z0, CAB_Z0 + 0.9, M_BARBA)
    b4 = bloco("barba_peito", (-0.72, -1.0, 3.2), (0.72, -0.44, CAB_Z0 + 0.3), M_BARBA, 0.28)
    b5 = bloco("barba_ponta", (-0.48, -1.02, 2.9), (0.48, -0.58, 3.4), M_BARBA, 0.22)
    g1 = bloco("mecha_gris_e", (0.3, -1.03, 3.35), (0.4, -0.96, 3.85), M_GRIS, 0.03)
    g2 = bloco("mecha_gris_d", (-0.36, -1.03, 3.5), (-0.27, -0.96, 3.9), M_GRIS, 0.03)
    bigode = []
    for s_ in (1, -1):
        bg = bloco(f"bigode_{s_}", (-0.3, -0.13, -0.08), (0.3, 0.13, 0.08), M_BARBA, 0.07)
        bg.location = (s_ * 0.24, -CAB_R - 0.06, CAB_Z0 + 0.36); bg.rotation_euler = (0, s_ * 0.28, 0); bigode.append(bg)
    sb = []
    for s_, nome in ((1, "e"), (-1, "d")):
        o_ = bloco(f"sobrancelha_{nome}", (-0.24, -0.1, -0.075), (0.24, 0.1, 0.075), M_BARBA, 0.05)
        o_.location = (s_ * 0.27, -CAB_R - 0.04, CAB_MEIO + 0.34)
        o_.rotation_euler = (0, s_ * -0.18, 0)
        sb.append(o_)
    o["cabelo_barba"] = join([c1, b1, b2, b3, b4, b5, g1, g2] + bigode + sb, "cabelo_barba")
    # avental de couro: peitilho + saia do avental até o joelho, alças, bolso, rebites e costura
    av = [bloco("avental_peito", (-0.82, -0.6, 2.5), (0.82, -0.5, 3.75), M_COURO, 0.06),
          bloco("avental_saia", (-1.02, -0.66, 1.0), (1.02, -0.5, 2.55), M_COURO, 0.08),
          bloco("avental_bolso", (-0.55, -0.72, 1.55), (0.55, -0.64, 2.25), M_COURO_ESC, 0.05),
          bloco("avental_barra", (-1.04, -0.7, 0.96), (1.04, -0.52, 1.1), M_COURO_ESC, 0.04),
          bloco("avental_queimado", (0.3, -0.7, 2.75), (0.62, -0.66, 3.05), M_FULIGEM, 0.03)]
    for s_ in (1, -1):
        av.append(bloco(f"alca_frente_{s_}", (s_ * 0.6 - 0.14, -0.62, 3.7), (s_ * 0.6 + 0.14, -0.48, 4.02), M_COURO_ESC, 0.04))
        av.append(bloco(f"alca_ombro_{s_}", (s_ * 0.6 - 0.14, -0.6, 3.96), (s_ * 0.6 + 0.14, 0.6, 4.06), M_COURO_ESC, 0.04))
        av.append(bloco(f"alca_costas_{s_}", (s_ * 0.6 - 0.14, 0.48, 2.3), (s_ * 0.6 + 0.14, 0.6, 4.02), M_COURO_ESC, 0.04))
        for k in range(3):
            av.append(sphere(f"rebite_{s_}{k}", (s_ * 0.6, -0.64, 3.0 + k * 0.33), 0.06, M_REBITE, C, sub=2))
    for k in range(9):   # costura em volta do bolso
        av.append(bloco(f"costura_b{k}", (-0.5 + k * 0.125, -0.74, 2.17), (-0.45 + k * 0.125, -0.72, 2.2), M_LINHA, 0.0))
    for k in range(12):  # costura na barra
        av.append(bloco(f"costura_s{k}", (-0.95 + k * 0.17, -0.71, 1.15), (-0.88 + k * 0.17, -0.69, 1.18), M_LINHA, 0.0))
    o["avental"] = join(av, "avental")
    # cinto com fivela de ferro, tenaz pendurada e bolsinha
    ci = [bloco("cinto", (-1.04, -0.56, 2.0), (1.04, 0.56, 2.3), M_COURO_ESC, 0.05),
          bloco("fivela", (-0.22, -0.74, 1.96), (0.22, -0.52, 2.34), M_FERRO, 0.04),
          bloco("bolsinha", (0.75, -0.3, 1.45), (1.15, 0.3, 2.05), M_COURO, 0.08)]
    for s_ in (0.05, -0.05):  # tenaz: duas hastes cruzadas
        h = bloco(f"tenaz_{s_}", (-0.05, -0.05, -0.75), (0.05, 0.05, 0.75), M_FERRO, 0.02)
        h.location = (-1.12, 0.1, 1.55); h.rotation_euler = (0, s_ * 2.5, 0); ci.append(h)
    o["cinto"] = join(ci, "cinto")
    # martelo de ferreiro na mão direita (braco_d): cabo de madeira com cunha, cabeça de ferro com face e pena
    xr = -1.5
    mt = [cyl("martelo_cabo", xr, -0.3, 0.55, 2.6, 0.11, 0.1, M_MAD, C, seg=12),
          bloco("martelo_cabeca", (xr - 0.22, -0.95, 0.15), (xr + 0.22, 0.3, 0.62), M_FERRO, 0.07),
          bloco("martelo_face", (xr - 0.27, -1.02, 0.1), (xr + 0.27, -0.8, 0.67), M_FERRO, 0.05)]
    o["martelo"] = join(mt, "martelo")
    return o


def esqueleto(objs):
    arm = bpy.data.armatures.new("esqueleto_ferreiro")
    rig = bpy.data.objects.new("rig_ferreiro", arm)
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
    for lado, s in (("e", 1), ("d", -1)):
        osso(f"braco_{lado}", (s * 1.5, 0, Z_OMBRO - 0.22), (s * 1.5, 0, 2.0), "tronco")
        osso(f"perna_{lado}", (s * 0.5, 0, Z_QUADRIL), (s * 0.5, 0, 0.0), "quadril")
    bpy.ops.object.mode_set(mode="OBJECT")
    liga = {"tronco": "tronco", "pescoco": "cabeca", "cabeca": "cabeca", "rosto": "cabeca",
            "cabelo_barba": "cabeca", "cinto": "tronco", "avental": "tronco", "martelo": "braco_d"}
    for lado in ("e", "d"):
        liga.update({f"braco_{lado}": f"braco_{lado}", f"perna_{lado}": f"perna_{lado}", f"sapato_{lado}": f"perna_{lado}"})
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
