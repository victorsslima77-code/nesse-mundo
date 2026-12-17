"""FIGURANTE: aluno/adulto genérico de blocos (R6), roupa simples de uma cor (camiseta de manga curta + calça).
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

NOME = "figurante"
NOME_COLECAO = "PERSONAGEM_FIGURANTE"
CATALOGO = "Personagens"
DESCRICAO = ("Figurante de blocos (5,3 de altura): camiseta de manga curta e calça de uma cor só, tênis, 3 cabelos trocáveis. "
             "Mesmos ossos e faixa de rosto do protagonista; cores por material (fig_*).")
TAGS = ("personagem", "figurante", "aluno", "avatar")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

M_PELE = mat_flat("fig_pele", (0.62, 0.38, 0.24), rough=0.62)
M_CAMISETA = mat_flat("fig_camiseta", (0.10, 0.35, 0.75), rough=0.6)
M_CALCA = mat_flat("fig_calca", (0.08, 0.09, 0.14), rough=0.6)
M_CABELO = mat_flat("fig_cabelo", (0.03, 0.025, 0.02), rough=0.85)
M_SAPATO = mat_flat("fig_sapato", (0.85, 0.85, 0.85), rough=0.5)
M_ROSTO = mat_flat("fig_rosto", (1, 1, 1), rough=0.62)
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
        o[f"sapato_{lado}"] = bloco(f"sapato_{lado}", (min(0, s), -0.62, 0.0), (max(0, s), 0.5, 0.5), M_SAPATO, 0.12)
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco(f"manga_{lado}", (ax0 - s * 0.03, -0.52, 3.15), (ax1 + s * 0.03, 0.52, Z_OMBRO), M_CAMISETA, 0.1)
        braco = bloco(f"braco_pele_{lado}", (ax0 + s * 0.02, -0.47, 2.0), (ax1 - s * 0.02, 0.47, 3.2), M_PELE, 0.12)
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
    # calota comum (topo da cabeça + 0,07)
    def calota(nome, z_borda):
        f = 0.07
        p = [(CAB_R + f, z_borda)]
        for i in range(0, 9):
            a = math.radians(90 * i / 8)
            p.append((CAB_R - CAB_ARR + (CAB_ARR + f) * math.cos(a), CAB_Z0 + CAB_H - CAB_ARR + (CAB_ARR + f) * math.sin(a)))
        p.append((0.0, CAB_Z0 + CAB_H + f))
        return torno(nome, p, M_CABELO, steps=48)
    topo = CAB_Z0 + CAB_H
    # curto: calota + faixa atrás (0,6)
    c1 = calota("cc_calota", topo - 0.34)
    c2 = arco("cc_nuca", 70, 290, CAB_R - 0.02, CAB_R + 0.07, topo - 0.6 - 0.05, topo - 0.2, M_CABELO)
    o["cabelo_curto"] = join([c1, c2], "cabelo_curto")
    # longo: calota + faixa atrás longa (1,15) + rabo de cavalo (cápsula)
    l1 = calota("cl_calota", topo - 0.36)
    l2 = arco("cl_nuca", 62, 298, CAB_R - 0.02, CAB_R + 0.08, topo - 1.15, topo - 0.2, M_CABELO)
    l3 = sphere("cl_rabo", (0, CAB_R + 0.32, topo - 0.75), 0.3, M_CABELO, C, sub=3, scale=(1, 1, 2.3))
    l4 = sphere("cl_prendedor", (0, CAB_R + 0.12, topo - 0.15), 0.22, M_CABELO, C, sub=3, scale=(1.2, 1, 1))
    o["cabelo_longo"] = join([l1, l2, l3, l4], "cabelo_longo")
    # cacheado: calota + bolinhas por cima e atrás
    k = [calota("ck_calota", topo - 0.3)]
    i = 0
    for ring, (zz, rr) in enumerate(((topo + 0.02, 0.55), (topo - 0.22, CAB_R + 0.05), (topo - 0.5, CAB_R + 0.04))):
        n = 7 + ring * 4
        for j in range(n):
            a = math.tau * j / n + ring * 0.3
            if ring > 0 and abs(math.atan2(math.sin(a), -math.cos(a))) < math.radians(0) :
                continue
            ang = math.degrees(a) % 360
            if ring == 2 and (ang < 70 or ang > 290):
                continue   # não cobre o rosto
            if ring == 1 and (ang < 40 or ang > 320):
                continue
            k.append(sphere(f"ck_{i}", (rr * math.sin(a), -rr * math.cos(a), zz), 0.24, M_CABELO, C, sub=2)); i += 1
    k.append(sphere("ck_topo", (0, 0.05, topo + 0.18), 0.4, M_CABELO, C, sub=3, scale=(1.2, 1.2, 0.6)))
    o["cabelo_cacheado"] = join(k, "cabelo_cacheado")
    return o


def esqueleto(objs):
    arm = bpy.data.armatures.new("esqueleto_figurante")
    rig = bpy.data.objects.new("rig_figurante", arm)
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
            "cabelo_curto": "cabeca", "cabelo_longo": "cabeca", "cabelo_cacheado": "cabeca"}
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
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
