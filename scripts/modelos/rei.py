"""REI: vilão do vídeo 'O rei que prendeu o Natal'. Avatar R6 (mesmos ossos e faixa de rosto do protagonista), velho
e rabugento: barba preta enorme até o peito com as pontas verdes (cabelo também), costeletas, sobrancelhas grossas de bloco (cara amarrada), coroa de
ouro com esmeraldas, túnica verde-escura com cinto de ouro e faixa de pele branca, saia longa da túnica, botas,
manto verde preso nos ombros com gola de pele, e o CETRO (vara de ouro com esfera de esmeralda, objeto 'cetro',
preso ao osso braco_d, na mão direita). Rosto pelo kit de expressões (sugestão: mal_humorado, raiva_contida, bravo).
FIGURANTE (base): aluno/adulto genérico de blocos (R6), roupa simples de uma cor (camiseta de manga curta + calça).
Mesmas medidas, ossos e faixa de rosto do protagonista, para reaproveitar poses e o kit de expressões.
Cores e cabelo são trocados no three.js pelos nomes dos materiais: fig_pele, fig_camiseta, fig_calca, fig_cabelo, fig_sapato.
Cabelos (malhas separadas, presas ao osso cabeca; mostre uma): cabelo_curto, cabelo_longo (rabo de cavalo), cabelo_cacheado.
Uso: blender -b --factory-startup --python scripts/rascunho/figurante.py -- [--saida ...]"""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())

NOME = "rei"
NOME_COLECAO = "PERSONAGEM_REI"
CATALOGO = "Personagens"
DESCRICAO = ("Rei rabugento de blocos: barba branca enorme, coroa de ouro com esmeraldas, túnica e manto verdes com pele branca, "
             "cetro de ouro com esmeralda na mão direita. Mesmos ossos e faixa de rosto do protagonista.")
TAGS = ("personagem", "rei", "vilao", "natal", "avatar")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

M_PELE = mat_flat("rei_pele", (0.80, 0.56, 0.44), rough=0.62)
M_CAMISETA = mat_flat("rei_tunica", (0.035, 0.20, 0.09), rough=0.6)
M_CALCA = mat_flat("rei_saia", (0.025, 0.14, 0.065), rough=0.6)
M_CABELO = mat_flat("rei_barba", (0.025, 0.022, 0.02), rough=0.85)
M_PONTA = mat_flat("rei_barba_ponta", (0.06, 0.42, 0.14), rough=0.8)
M_SAPATO = mat_flat("rei_bota", (0.10, 0.06, 0.04), rough=0.5)
M_ROSTO = mat_flat("rei_rosto", (1, 1, 1), rough=0.62)
M_OURO = mat_flat("rei_ouro", (0.85, 0.62, 0.18), rough=0.35, metal=0.85)
M_PELO = mat_flat("rei_pelo", (0.93, 0.92, 0.88), rough=0.95)
M_MANTO = mat_flat("rei_manto", (0.02, 0.17, 0.08), rough=0.55)
M_MANTO_IN = mat_flat("rei_manto_forro", (0.45, 0.05, 0.06), rough=0.6)
M_ESMERALDA = mat_flat("rei_esmeralda", (0.02, 0.45, 0.14), rough=0.15, emit=(0.1, 0.8, 0.3), emit_str=0.5)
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
    o["tronco"] = bloco("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO), M_CAMISETA)
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco(f"perna_{lado}", (x0, -0.49, 0.42), (x1, 0.49, Z_QUADRIL), M_CALCA, 0.1)
        o[f"sapato_{lado}"] = bloco(f"sapato_{lado}", (min(0, s) * 1.02, -0.66, 0.0), (max(0, s) * 1.02, 0.52, 0.75), M_SAPATO, 0.12)
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco(f"manga_{lado}", (ax0 - s * 0.03, -0.52, 2.45), (ax1 + s * 0.03, 0.52, Z_OMBRO), M_CAMISETA, 0.1)
        braco = bloco(f"braco_pele_{lado}", (ax0 + s * 0.02, -0.47, 1.95), (ax1 - s * 0.02, 0.47, 2.5), M_PELE, 0.12)
        o[f"braco_{lado}"] = join([manga, braco], f"braco_{lado}")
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
    topo = CAB_Z0 + CAB_H
    def calota(nome, z_borda, mat=M_CABELO):
        f = 0.07
        p = [(CAB_R + f, z_borda)]
        for i in range(0, 9):
            a = math.radians(90 * i / 8)
            p.append((CAB_R - CAB_ARR + (CAB_ARR + f) * math.cos(a), CAB_Z0 + CAB_H - CAB_ARR + (CAB_ARR + f) * math.sin(a)))
        p.append((0.0, CAB_Z0 + CAB_H + f))
        return torno(nome, p, mat, steps=48)
    # cabelo branco: calota + laterais e nuca
    c1 = calota("rc_calota", topo - 0.32)
    c2 = arco("rc_nuca", 62, 298, CAB_R - 0.02, CAB_R + 0.1, CAB_Z0 + 0.05, topo - 0.2, M_CABELO)
    # barba: casca na mandíbula (abaixo da boca) + costeletas + bloco que desce até o peito + ponta
    b1 = arco("barba_mandibula", -80, 80, CAB_R - 0.03, CAB_R + 0.16, CAB_Z0 - 0.05, CAB_Z0 + 0.3, M_CABELO)
    b2 = arco("costeleta_e", 62, 82, CAB_R - 0.02, CAB_R + 0.12, CAB_Z0, CAB_Z0 + 0.95, M_CABELO)
    b3 = arco("costeleta_d", -82, -62, CAB_R - 0.02, CAB_R + 0.12, CAB_Z0, CAB_Z0 + 0.95, M_CABELO)
    b4 = bloco("barba_peito", (-0.78, -0.98, 2.95), (0.78, -0.42, CAB_Z0 + 0.25), M_CABELO, 0.26)
    b5 = bloco("barba_ponta", (-0.45, -1.02, 2.45), (0.45, -0.55, 3.15), M_PONTA, 0.2)
    b6 = sphere("barba_cacho", (0, -0.86, 2.4), 0.34, M_PONTA, C, sub=3, scale=(1.2, 0.8, 1.1))
    b7 = bloco("barba_franja", (-0.8, -1.0, 2.9), (0.8, -0.4, 3.12), M_PONTA, 0.1)
    b8 = arco("cabelo_pontas", 66, 294, CAB_R + 0.0, CAB_R + 0.13, CAB_Z0 - 0.08, CAB_Z0 + 0.14, M_PONTA)
    b9 = arco("costeleta_ponta_e", 62, 82, CAB_R, CAB_R + 0.14, CAB_Z0 - 0.1, CAB_Z0 + 0.05, M_PONTA)
    b10 = arco("costeleta_ponta_d", -82, -62, CAB_R, CAB_R + 0.14, CAB_Z0 - 0.1, CAB_Z0 + 0.05, M_PONTA)
    # sobrancelhas grossas de bloco, em V (cara amarrada)
    sb = []
    for s_, nome in ((1, "e"), (-1, "d")):
        o_ = bloco(f"sobrancelha_{nome}", (-0.26, -0.13, -0.09), (0.26, 0.13, 0.09), M_CABELO, 0.06)
        o_.location = (s_ * 0.27, -CAB_R - 0.05, CAB_MEIO + 0.27)
        o_.rotation_euler = (0, s_ * -0.32, 0)
        sb.append(o_)
    o["cabelo_barba"] = join([c1, c2, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10] + sb, "cabelo_barba")
    # coroa de ouro com pontas e esmeraldas
    cr = [arco("coroa_aro", 0, 360, CAB_R + 0.04, CAB_R + 0.16, topo - 0.12, topo + 0.32, M_OURO, n=48)]
    gem = []
    for k in range(8):
        a = math.tau * k / 8
        x, y = (CAB_R + 0.1) * math.sin(a), -(CAB_R + 0.1) * math.cos(a)
        cr.append(cyl(f"coroa_ponta{k}", x, y, topo + 0.3, topo + 0.85, 0.13, 0.02, M_OURO, C, seg=4, smooth=False))
        cr.append(sphere(f"coroa_bola{k}", (x, y, topo + 0.87), 0.06, M_OURO, C, sub=2))
        gem.append(sphere(f"coroa_gema{k}", ((CAB_R + 0.17) * math.sin(a), -(CAB_R + 0.17) * math.cos(a), topo + 0.1), 0.09, M_ESMERALDA, C, sub=2, scale=(1, 0.6, 1.2)))
    cr.append(calota("coroa_veludo", topo + 0.05, M_MANTO_IN))
    o["coroa"] = join(cr + gem, "coroa")
    # túnica: cinto de ouro, faixa de pele na frente, saia longa da túnica
    o["cinto"] = join([bloco("cinto", (-1.04, -0.54, 2.05), (1.04, 0.54, 2.38), M_OURO, 0.05),
                       bloco("fivela", (-0.22, -0.6, 2.0), (0.22, -0.5, 2.44), M_ESMERALDA, 0.04),
                       bloco("faixa_pelo", (-0.22, -0.6, 2.4), (0.22, -0.48, 3.98), M_PELO, 0.08)], "cinto")
    o["saia"] = bloco("saia", (-1.08, -0.6, 0.62), (1.08, 0.6, 2.12), M_CALCA, 0.12)
    o["barra_saia"] = bloco("barra_saia", (-1.12, -0.64, 0.55), (1.12, 0.64, 0.8), M_OURO, 0.06)
    # punhos de pele nas mangas
    for lado, s_ in (("e", 1), ("d", -1)):
        ax0, ax1 = sorted((s_ * 0.97, s_ * 2.03))
        o[f"punho_{lado}"] = bloco(f"punho_{lado}", (ax0, -0.56, 2.42), (ax1, 0.56, 2.75), M_PELO, 0.1)
    # manto: casca atrás do corpo (ombro até o tornozelo) + gola de pele
    m1 = arco("manto_fora", 112, 248, 1.18, 1.3, 0.25, 3.95, M_MANTO, n=40)
    m2 = arco("manto_forro", 112, 248, 1.1, 1.18, 0.3, 3.9, M_MANTO_IN, n=40)
    gola = []
    for k in range(22):
        a = math.radians(-105 + 210 * k / 21) + math.pi
        gola.append(sphere(f"gola{k}", (1.05 * math.sin(a), -1.05 * math.cos(a) * 0.62, 4.02), 0.34, M_PELO, C, sub=2, scale=(1, 1, 0.75)))
    o["manto"] = join([m1, m2] + gola, "manto")
    # cetro (mão direita, braco_d): vara de ouro + garras + esfera de esmeralda
    xr = -1.5
    ce = [cyl("cetro_vara", xr, -0.25, 0.4, 5.0, 0.11, 0.11, M_OURO, C, seg=12),
          cyl("cetro_pe", xr, -0.25, 0.25, 0.45, 0.16, 0.08, M_OURO, C, seg=12),
          cyl("cetro_colar", xr, -0.25, 4.85, 5.1, 0.22, 0.26, M_OURO, C, seg=12)]
    for k in range(4):
        a = math.tau * k / 4 + 0.4
        for j in range(7):
            t = j / 6; rr = 0.2 + 0.24 * math.sin(math.pi * t)
            ce.append(sphere(f"cetro_garra{k}_{j}", (xr + rr * math.cos(a), -0.25 + rr * math.sin(a), 5.05 + 0.8 * t), 0.06, M_OURO, C, sub=2))
    orb = sphere("cetro_esfera", (xr, -0.25, 5.45), 0.4, M_ESMERALDA, C, sub=3)
    o["cetro"] = join([b for b in ce] + [orb], "cetro")
    return o


def esqueleto(objs):
    arm = bpy.data.armatures.new("esqueleto_rei")
    rig = bpy.data.objects.new("rig_rei", arm)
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
            "cabelo_barba": "cabeca", "coroa": "cabeca", "cinto": "tronco", "manto": "tronco",
            "saia": "quadril", "barra_saia": "quadril", "cetro": "braco_d"}
    for lado in ("e", "d"):
        liga.update({f"braco_{lado}": f"braco_{lado}", f"perna_{lado}": f"perna_{lado}", f"sapato_{lado}": f"perna_{lado}",
                     f"punho_{lado}": f"braco_{lado}"})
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
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
