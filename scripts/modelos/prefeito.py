"""PREFEITO OTAVIO (antagonista reutilizavel): avatar R6 de blocos no padrao da biblioteca
(mesmos ossos, cabeca cilindrica e faixa de rosto do protagonista). Terno azul-marinho escuro,
gravata vermelha, faixa diagonal de prefeito pintada na propria peca, sem cabelo fixo para
receber qualquer cabelo de destaque (neste episodio: `topete` grisalho-escuro de cabelos_destaque.glb).
Uso: blender -b --factory-startup --python scripts/modelos/prefeito.py"""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector

D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())

NOME, NOME_COLECAO, CATALOGO = "prefeito", "PERSONAGEM_PREFEITO", "Personagens"
DESCRICAO = "Prefeito de blocos: terno escuro, camisa branca, gravata vermelha e faixa diagonal verde-dourada pintados na peca; sem cabelo fixo para usar cabelos_destaque."
TAGS = ("personagem", "prefeito", "antagonista", "terno", "avatar")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

TX = os.path.join(ROOT, "biblioteca", "texturas", "prefeito")
M_PELE = mat_flat("pref_pele", (0.76, 0.56, 0.44), rough=0.62)
M_SAPATO = mat_flat("pref_sapato", (0.07, 0.07, 0.08), rough=0.38)
M_SOLA = mat_flat("pref_sola", (0.04, 0.04, 0.05), rough=0.65)
M_ROSTO = mat_flat("pref_rosto", (1, 1, 1), rough=0.62)
M_CINTO = mat_flat("pref_cinto", (0.08, 0.07, 0.07), rough=0.48)
M_FIVELA = mat_flat("pref_fivela", (0.72, 0.56, 0.16), rough=0.45, metal=0.55)
M_GOLA = mat_flat("pref_gola", (0.11, 0.13, 0.21), rough=0.65)
M_FRENTE = mat_tex("pref_terno_frente", os.path.join(TX, "frente.png"), rough=0.68)
M_COSTAS = mat_tex("pref_terno_costas", os.path.join(TX, "costas.png"), rough=0.68)
M_LADO = mat_tex("pref_terno_lado", os.path.join(TX, "lado.png"), rough=0.68)
M_MANGA = mat_tex("pref_terno_manga", os.path.join(TX, "manga.png"), rough=0.68)
M_CALCA = mat_tex("pref_calca", os.path.join(TX, "calca.png"), rough=0.68)
M_CALCA_LISA = mat_flat("pref_calca_lisa", (0.09, 0.11, 0.17), rough=0.68)

Z_QUADRIL, Z_OMBRO = 2.0, 4.0
CAB_Z0, CAB_R, CAB_H, CAB_ARR = 4.06, 0.74, 1.24, 0.2
CAB_MEIO = CAB_Z0 + CAB_H / 2


def bloco(name, mn, mx, mat, bev=0.12):
    return box(name, mn, mx, mat, C, bev=bev, seg=3)


def bloco_faces(name, mn, mx, mats, bev=0.12):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector([(mn[i] + mx[i]) / 2 + v.co[i] * (mx[i] - mn[i]) for i in range(3)])
    uv = bm.loops.layers.uv.new("UVMap"); bm.normal_update()
    ordem = ["frente", "costas", "lado", "topo"]
    for f in bm.faces:
        n = f.normal
        if n.y < -0.5: k, a, b, inv = "frente", 0, 2, False
        elif n.y > 0.5: k, a, b, inv = "costas", 0, 2, True
        elif abs(n.x) > 0.5: k, a, b, inv = "lado", 1, 2, n.x < 0
        else: k, a, b, inv = "topo", 0, 1, False
        f.material_index = ordem.index(k)
        for l in f.loops:
            u = (l.vert.co[a] - mn[a]) / (mx[a] - mn[a])
            w = (l.vert.co[b] - mn[b]) / (mx[b] - mn[b])
            l[uv].uv = (1 - u if inv else u, w)
    ob = mesh_obj(name, bm, [mats.get(k) for k in ordem], C)
    if bev: bevel(ob, bev, 3)
    return ob


def torno(name, prof, mat, steps=64, z=0.0):
    bm = bmesh.new()
    vs = [bm.verts.new((r, 0, zz)) for r, zz in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, z))
    return mesh_obj(name, bm, mat, C, smooth=True)


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO),
                              {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_LADO, "topo": M_LADO})
    gola = [
        bloco("gola_e", (0.18, -0.55, 3.80), (0.64, -0.40, 4.04), M_GOLA, 0.04),
        bloco("gola_d", (-0.64, -0.55, 3.80), (-0.18, -0.40, 4.04), M_GOLA, 0.04),
        bloco("gola_nuca", (-0.64, -0.42, 3.88), (0.64, 0.53, 4.07), M_GOLA, 0.04),
    ]
    o["gola"] = join(gola, "gola")
    cinto = [
        bloco("cinto_base", (-1.02, -0.52, 1.96), (1.02, 0.52, 2.15), M_CINTO, 0.04),
        bloco("cinto_fivela", (-0.16, -0.56, 1.97), (0.16, -0.48, 2.14), M_FIVELA, 0.02),
    ]
    o["cinto"] = join(cinto, "cinto")

    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.49, 0.42), (x1, 0.49, Z_QUADRIL),
                                         {"frente": M_CALCA, "costas": M_CALCA, "lado": M_CALCA, "topo": M_CALCA_LISA}, 0.1)
        sap = bloco(f"sapato_c_{lado}", (min(0, s), -0.68, 0.10), (max(0, s), 0.50, 0.50), M_SAPATO, 0.13)
        sola = bloco(f"sola_{lado}", (min(0, s) * 1.02, -0.71, 0.0), (max(0, s) * 1.02, 0.53, 0.12), M_SOLA, 0.04)
        o[f"sapato_{lado}"] = join([sap, sola], f"sapato_{lado}")

        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco_faces(f"manga_{lado}", (ax0 - s * 0.02, -0.51, 2.46), (ax1 + s * 0.02, 0.51, Z_OMBRO),
                            {"frente": M_MANGA, "costas": M_MANGA, "lado": M_MANGA, "topo": M_LADO}, 0.1)
        mao = bloco(f"mao_{lado}", (ax0 + s * 0.04, -0.45, 1.96), (ax1 - s * 0.04, 0.45, 2.50), M_PELE, 0.12)
        o[f"braco_{lado}"] = join([manga, mao], f"braco_{lado}")

    o["pescoco"] = cyl("pescoco", 0, 0, Z_OMBRO - 0.04, CAB_Z0 + 0.06, 0.44, mat=M_PELE, c=C, seg=32)
    prof = [(0.0, 0.0), (CAB_R - CAB_ARR, 0.0)]
    for i in range(1, 9):
        a = math.radians(-90 + 90 * i / 8)
        prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_ARR + CAB_ARR * math.sin(a)))
    for i in range(0, 9):
        a = math.radians(90 * i / 8)
        prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_H - CAB_ARR + CAB_ARR * math.sin(a)))
    prof.append((0.0, CAB_H))
    o["cabeca"] = torno("cabeca", prof, M_PELE, z=CAB_Z0)
    exec(open(os.path.join(SCRIPTS, "rosto.py"), encoding="utf-8").read(), globals())
    o["rosto"] = faixa_rosto("rosto", C, CAB_MEIO, raio=CAB_R, altura=CAB_H - 2 * CAB_ARR + 0.12, mat=M_ROSTO)
    return o


def esqueleto(objs):
    arm = bpy.data.armatures.new("esqueleto_prefeito")
    rig = bpy.data.objects.new("rig_prefeito", arm)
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
    liga = {"tronco": "tronco", "gola": "tronco", "cinto": "tronco",
            "pescoco": "cabeca", "cabeca": "cabeca", "rosto": "cabeca"}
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
