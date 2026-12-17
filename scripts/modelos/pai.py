"""PAI do Léo ("O botão de avançar"): adulto de blocos (R6, mesmos ossos e faixa de rosto do protagonista), SEM bigode.
Cabelo castanho curto penteado de lado, camisa xadrez azul e vinho de manga comprida (traços à mão pintados na própria
peça: carcela com botões, bolso, gola, punhos), calça jeans escura, sapato marrom, relógio no pulso esquerdo.
Use em escala 1,1 no three.js para ficar mais alto que o Léo. Rosto pelo kit de expressões (sorriso, feliz, pensativo).
Uso: blender -b --factory-startup --python scripts/rascunho/pai.py"""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
NOME, NOME_COLECAO, CATALOGO = "pai", "PERSONAGEM_PAI", "Personagens"
DESCRICAO = "Pai de blocos, sem bigode: cabelo castanho curto de lado, camisa xadrez azul/vinho com traços à mão, jeans escuro, sapato marrom, relógio."
TAGS = ("personagem", "pai", "adulto", "avatar")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
TX = os.path.join(ROOT, "biblioteca", "texturas", "pai")
M_PELE = mat_flat("pai_pele", (0.66, 0.43, 0.3), rough=0.62)
M_CABELO = mat_flat("pai_cabelo", (0.16, 0.09, 0.05), rough=0.85)
M_SAPATO = mat_flat("pai_sapato", (0.26, 0.14, 0.07), rough=0.5)
M_SOLA = mat_flat("pai_sola", (0.08, 0.06, 0.05), rough=0.6)
M_ROSTO = mat_flat("pai_rosto", (1, 1, 1), rough=0.62)
M_RELOGIO = mat_flat("pai_relogio", (0.1, 0.1, 0.11), rough=0.4)
M_VIDRO = mat_flat("pai_relogio_vidro", (0.75, 0.78, 0.8), rough=0.25, metal=0.6)
M_FRENTE = mat_tex("pai_camisa_frente", os.path.join(TX, "frente.png"), rough=0.75)
M_COSTAS = mat_tex("pai_camisa_costas", os.path.join(TX, "costas.png"), rough=0.75)
M_XADREZ = mat_tex("pai_camisa_xadrez", os.path.join(TX, "xadrez.png"), rough=0.75)
M_MANGA = mat_tex("pai_camisa_manga", os.path.join(TX, "manga.png"), rough=0.75)
M_CALCA = mat_tex("pai_calca", os.path.join(TX, "calca.png"), rough=0.7)
M_CALCA_LISA = mat_flat("pai_calca_lisa", (0.1, 0.16, 0.3), rough=0.7)
Z_QUADRIL, Z_OMBRO = 2.0, 4.0
CAB_Z0, CAB_R, CAB_H, CAB_ARR = 4.06, 0.74, 1.24, 0.2
CAB_MEIO = CAB_Z0 + CAB_H / 2


def bloco(name, mn, mx, mat, bev=0.12):
    return box(name, mn, mx, mat, C, bev=bev, seg=3)


def bloco_faces(name, mn, mx, mats, bev=0.12):
    """Caixa com material e UV 0..1 por face. mats = dict(frente,costas,lado,topo) (frente = -Y)."""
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
            u = (l.vert.co[a] - mn[a]) / (mx[a] - mn[a]); w = (l.vert.co[b] - mn[b]) / (mx[b] - mn[b])
            l[uv].uv = (1 - u if inv else u, w)
    ob = mesh_obj(name, bm, [mats.get(k) for k in ordem], C)
    if bev: bevel(ob, bev, 3)
    return ob


def torno(name, prof, mat, steps=64, z=0.0):
    bm = bmesh.new()
    vs = [bm.verts.new((r, 0, zz)) for r, zz in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, z))
    return mesh_obj(name, bm, mat, C, smooth=True)


def arco(name, a0, a1, r0, r1, z0, z1, mat, n=36):
    bm = bmesh.new(); rings = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n); s, c = math.sin(a), -math.cos(a)
        rings.append([bm.verts.new((r * s, r * c, z)) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1))])
    for i in range(n):
        A, B = rings[i], rings[i + 1]
        for k in range(4): bm.faces.new((A[k], B[k], B[(k + 1) % 4], A[(k + 1) % 4]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(name, bm, mat, C, smooth=True); bevel(ob, 0.03, 2, harden=False)
    return ob


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO), {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_XADREZ, "topo": M_XADREZ})
    gola = [bloco("gola_e", (0.12, -0.56, 3.78), (0.62, -0.42, 4.02), M_XADREZ, 0.05), bloco("gola_d", (-0.62, -0.56, 3.78), (-0.12, -0.42, 4.02), M_XADREZ, 0.05),
            bloco("gola_nuca", (-0.62, -0.44, 3.88), (0.62, 0.52, 4.06), M_XADREZ, 0.05)]
    o["gola"] = join(gola, "gola")
    o["cinto"] = bloco("cinto", (-1.02, -0.52, 1.96), (1.02, 0.52, 2.16), M_SOLA, 0.04)
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.49, 0.42), (x1, 0.49, Z_QUADRIL), {"frente": M_CALCA, "costas": M_CALCA, "lado": M_CALCA, "topo": M_CALCA_LISA}, 0.1)
        sap = bloco(f"sapato_c_{lado}", (min(0, s), -0.66, 0.1), (max(0, s), 0.5, 0.52), M_SAPATO, 0.14)
        sola = bloco(f"sola_{lado}", (min(0, s) * 1.02, -0.7, 0.0), (max(0, s) * 1.02, 0.53, 0.12), M_SOLA, 0.05)
        o[f"sapato_{lado}"] = join([sap, sola], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco_faces(f"manga_{lado}", (ax0 - s * 0.02, -0.51, 2.48), (ax1 + s * 0.02, 0.51, Z_OMBRO), {"frente": M_MANGA, "costas": M_MANGA, "lado": M_MANGA, "topo": M_XADREZ}, 0.1)
        mao = bloco(f"mao_{lado}", (ax0 + s * 0.04, -0.45, 1.96), (ax1 - s * 0.04, 0.45, 2.52), M_PELE, 0.12)
        parts = [manga, mao]
        if lado == "e":
            parts += [bloco("relogio_pulseira", (ax0 - s * 0.05, -0.55, 2.52), (ax1 + s * 0.05, 0.55, 2.66), M_RELOGIO, 0.03),
                      bloco("relogio_mostrador", (1.3, -0.62, 2.48), (1.7, -0.5, 2.7), M_VIDRO, 0.03)]
        o[f"braco_{lado}"] = join(parts, f"braco_{lado}")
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
    # cabelo curto: calota achatada + nuca + topete penteado de lado (sem bigode, sem barba)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=CAB_R + 0.08)
    for v in list(bm.verts):
        if v.co.z < -0.02: bm.verts.remove(v)
    for v in bm.verts: v.co.z = v.co.z * 0.55
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0.02, topo - 0.2))
    cal = mesh_obj("cabelo_calota", bm, M_CABELO, C, smooth=True)
    nuca = arco("cabelo_nuca", 70, 290, CAB_R - 0.02, CAB_R + 0.09, CAB_Z0 + 0.45, topo - 0.12, M_CABELO)
    lat = [arco("cabelo_lado_e", 62, 90, CAB_R - 0.02, CAB_R + 0.08, CAB_Z0 + 0.62, topo - 0.12, M_CABELO),
           arco("cabelo_lado_d", 270, 298, CAB_R - 0.02, CAB_R + 0.08, CAB_Z0 + 0.62, topo - 0.12, M_CABELO)]
    franja = arco("cabelo_franja", -62, 62, CAB_R - 0.02, CAB_R + 0.11, topo - 0.34, topo - 0.06, M_CABELO)
    onda = sphere("cabelo_onda", (0.22, -0.32, topo + 0.06), 0.5, M_CABELO, C, sub=3, scale=(1.15, 0.9, 0.42))
    o["cabelo"] = join([cal, nuca, franja, onda] + lat, "cabelo")
    return o


def esqueleto(objs):
    arm = bpy.data.armatures.new("esqueleto_pai"); rig = bpy.data.objects.new("rig_pai", arm); C.objects.link(rig)
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT"); eb = arm.edit_bones
    def osso(nome, cab, cauda, pai=None):
        b = eb.new(nome); b.head, b.tail = Vector(cab), Vector(cauda)
        if pai: b.parent = eb[pai]
    osso("raiz", (0, 0, 0), (0, 0.8, 0)); osso("quadril", (0, 0, Z_QUADRIL), (0, 0, Z_QUADRIL + 0.5), "raiz")
    osso("tronco", (0, 0, Z_QUADRIL), (0, 0, Z_OMBRO), "quadril"); osso("cabeca", (0, 0, Z_OMBRO), (0, 0, CAB_Z0 + CAB_H), "tronco")
    for lado, s in (("e", 1), ("d", -1)):
        osso(f"braco_{lado}", (s * 1.5, 0, Z_OMBRO - 0.22), (s * 1.5, 0, 2.0), "tronco")
        osso(f"perna_{lado}", (s * 0.5, 0, Z_QUADRIL), (s * 0.5, 0, 0.0), "quadril")
    bpy.ops.object.mode_set(mode="OBJECT")
    liga = {"tronco": "tronco", "gola": "tronco", "cinto": "tronco", "pescoco": "cabeca", "cabeca": "cabeca", "rosto": "cabeca", "cabelo": "cabeca"}
    for lado in ("e", "d"):
        liga.update({f"braco_{lado}": f"braco_{lado}", f"perna_{lado}": f"perna_{lado}", f"sapato_{lado}": f"perna_{lado}"})
    bpy.context.view_layer.update()
    for nome, on in liga.items():
        ob = objs[nome]; mw = ob.matrix_world.copy(); ob.parent = rig; ob.parent_type = "BONE"; ob.parent_bone = on
        bpy.context.view_layer.update(); ob.matrix_world = mw
    return rig


objs = construir(); esqueleto(objs)
mark_asset(C, CATALOGO, DESCRICAO, TAGS); save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
