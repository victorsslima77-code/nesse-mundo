"""DEMÔNIO (transformação final do Nilo, episódio "Cheguei mil anos cedo demais"; design próprio).
Guerreiro alto de pedra vulcânica rachada em brasa, detalhes em carmim, peito aberto com núcleo em brasa atrás de costelas de ferro,
elmo fechado de cavaleiro (`arm_elmo` + `arm_viseira` pontuda com fenda e respiros em brasa; não mostra rosto nem cabelo; `olho_e/d` são
as chamas no fundo da fenda), chifres enrolados que nascem no lugar das duas pontinhas do Nilo, capa queimada e tridente. Altura 7,5 (cabeça); use em escala ~1,7 (cerca de 3x a criança).
TODA a armadura é em peças soltas `arm_*`, cada uma presa ao seu osso, com origem no próprio centro (o `tridente` tem origem na empunhadura): para montar/quebrar a
armadura em cena, anime cada peça. Corpo por baixo: `corpo_*`. Ossos: raiz, quadril, tronco, cabeca, braco_e/d, antebraco_e/d,
perna_e/d, canela_e/d. Não tem faixa de rosto: quando o elmo quebrar, troque pelo asset `nilo`.
Uso: blender -b --factory-startup --python scripts/modelos/demonio.py"""
NOME, NOME_COLECAO = "demonio", "PERSONAGEM_DEMONIO"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
import random
from mathutils import Matrix
MOD = os.path.join(SCRIPTS, "modelos")
_s = open(os.path.join(MOD, "cabelos_destaque.py"), encoding="utf-8").read().replace("esp * (0.4 + 0.6 * (1 - t))", "esp * (0.04 + 0.96 * (1 - t) ** 0.75)")
exec(_s.split("# cabeça padrão", 1)[1].split("\n", 1)[1].split("# ---------------- estilos", 1)[0])
exec(open(os.path.join(MOD, "_avatar_r6.py"), encoding="utf-8").read())
_n = open(os.path.join(MOD, "nilo.py"), encoding="utf-8").read()
TXN = os.path.join(ROOT, "biblioteca", "texturas", "nilo"); TX = TXN
exec("def mat_cabelo" + _n.split("def mat_cabelo", 1)[1].split("def construir", 1)[0].replace("join(TX,", "join(TXN,"))          # cabelo do Nilo, igual
TX = os.path.join(ROOT, "biblioteca", "texturas", "demonio")
DZ = 2.24                                             # cabeça padrão (z 4,06) sobe para 6,30


def com_brilho(nome, cor, brilho, rough, forca, spec=0.5):
    m = mat_tex(nome, os.path.join(TX, cor), rough=rough, spec=spec); b = principled(m); t = m.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(os.path.join(TX, brilho), check_existing=True); t.image.pack()
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = forca
    return m


M_ROCHA = com_brilho("dem_rocha", "rocha.png", "rocha_brilho.png", 0.42, 1.1)
M_CAPA = com_brilho("dem_capa", "capa.png", "capa_brilho.png", 0.9, 1.4, 0.2); M_CAPA.use_backface_culling = False
M_CORPO = mat_flat("dem_corpo", (0.018, 0.014, 0.018), rough=0.7)
M_CARMIM = mat_flat("dem_carmim", (0.42, 0.012, 0.014), rough=0.28, metal=0.55, coat=0.3)
M_FERRO = mat_flat("dem_ferro", (0.055, 0.05, 0.06), rough=0.38, metal=0.85)
M_OLHO = mat_flat("dem_olho", (1.0, 0.12, 0.01), rough=0.5, emit=(1.0, 0.09, 0.004), emit_str=2.4)
M_BRASA = mat_flat("dem_brasa", (0.9, 0.05, 0.01), rough=0.5, emit=(1.0, 0.045, 0.004), emit_str=1.5)
O = {}; OSSO = {}


def add(nome, ob, osso):
    ob.name = nome; O[nome] = ob; OSSO[nome] = osso; return ob


def lofta(nome, secs, mat, bev=0.05):
    """peça facetada: seções (z, cx, cy, meia_x, meia_y, chanfro) ligadas de baixo para cima"""
    bm = bmesh.new(); R_ = []
    for z, cx, cy, hx, hy, ch in secs:
        ch = min(ch, hx * 0.9, hy * 0.9)
        R_.append([bm.verts.new((cx + x, cy + y, z)) for x, y in ((-hx + ch, -hy), (hx - ch, -hy), (hx, -hy + ch), (hx, hy - ch), (hx - ch, hy), (-hx + ch, hy), (-hx, hy - ch), (-hx, -hy + ch))])
    bm.faces.new(R_[0][::-1]); bm.faces.new(R_[-1])
    for A, B in zip(R_, R_[1:]):
        for k in range(8): bm.faces.new((A[k], A[(k + 1) % 8], B[(k + 1) % 8], B[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(nome, bm, mat, C)
    if mat is M_ROCHA: uv_mundo(ob, 5.2, "auto")
    if bev: bevel(ob, bev, 2)
    return ob


def placa(nome, pts, esp, mat, centro, ex, ey, bev=0.05, curva=0.0):
    """chapa poligonal (pontos no plano ex/ey em volta do centro), extrudada na normal; curva = flecha da chapa"""
    ex, ey = Vector(ex).normalized(), Vector(ey).normalized(); n = ex.cross(ey).normalized(); c = Vector(centro); bm = bmesh.new()
    mx = max(abs(a) for a, _ in pts)
    P = lambda a, b, h: c + ex * a + ey * b + n * (h - curva * (a / mx) ** 2)
    v0 = [bm.verts.new(P(a, b, 0)) for a, b in pts]; v1 = [bm.verts.new(P(a * 0.93, b * 0.95, esp)) for a, b in pts]
    k0 = bm.verts.new(P(0, sum(b for _, b in pts) / len(pts), 0)); k1 = bm.verts.new(P(0, sum(b for _, b in pts) / len(pts), esp * 1.35)); N = len(pts)
    for i in range(N):
        j = (i + 1) % N
        bm.faces.new((v0[i], v0[j], v1[j], v1[i])); bm.faces.new((v0[j], v0[i], k0)); bm.faces.new((v1[i], v1[j], k1))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); ob = mesh_obj(nome, bm, mat, C)
    if mat is M_ROCHA: uv_mundo(ob, 5.2, "auto")
    if bev: bevel(ob, bev, 2)
    return ob


def casca(nome, a0, a1, zb, zt, r, esp, mat, n=40):
    """casca em volta da cabeça entre os ângulos a0..a1 (0 = frente), zb(a)/zt(a) = borda de baixo/cima, r(z) = raio"""
    bm = bmesh.new(); L = 4; G_ = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n; s, c = math.sin(math.radians(a)), -math.cos(math.radians(a)); col = []
        for h in range(L + 1):
            z = zb(a) + (zt(a) - zb(a)) * h / L; col.append((bm.verts.new((r(z) * s, r(z) * c, z)), bm.verts.new(((r(z) + esp) * s, (r(z) + esp) * c, z))))
        G_.append(col)
    for i in range(n):
        for h in range(L):
            A, B = G_[i], G_[i + 1]
            bm.faces.new((A[h][1], B[h][1], B[h + 1][1], A[h + 1][1])); bm.faces.new((A[h][0], A[h + 1][0], B[h + 1][0], B[h][0]))
        bm.faces.new((A[0][0], B[0][0], B[0][1], A[0][1])); bm.faces.new((A[L][0], A[L][1], B[L][1], B[L][0]))
    for X in (G_[0], G_[-1]):
        for h in range(L): bm.faces.new((X[h][0], X[h][1], X[h + 1][1], X[h + 1][0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); ob = mesh_obj(nome, bm, mat, C)
    if mat is M_ROCHA: uv_mundo(ob, 5.2, "auto")
    return ob


def tubo_var(nome, pts, raios, mat, seg=14, aneis=0.0, uv=True):
    """tubo de raio variável; aneis = saliência dos gomos (chifre)"""
    pts = [Vector(p) for p in pts]; bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); R_ = []; U = None; n = len(pts); tv = {}
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        U = (T.orthogonal() if U is None else U - T * U.dot(T)).normalized(); V = T.cross(U)
        rr = raios[i] * (1 + (aneis if i % 3 == 0 else 0)); ring = []
        for k in range(seg):
            a = math.tau * k / seg; v = bm.verts.new(p + (U * math.cos(a) + V * math.sin(a)) * rr); tv[v] = i / (n - 1); ring.append(v)
        R_.append(ring)
    bm.faces.new(R_[0][::-1]); bm.faces.new(R_[-1])
    for A, B in zip(R_, R_[1:]):
        for k in range(seg): bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
    for f in bm.faces:
        for l in f.loops: l[uvl].uv = (0.5, min(0.99, max(0.01, tv[l.vert])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(nome, bm, mat, C, smooth=True)


def suave(pts, n=6): return catmull([Vector(p) for p in pts], n)


def construir():
    # ---------- corpo escuro por baixo ----------
    add("corpo_tronco", lofta("ct", [(3.2, 0, 0, 0.78, 0.46, 0.2), (3.9, 0, 0, 0.74, 0.44, 0.2), (5.0, 0, 0.06, 1.2, 0.52, 0.25), (6.0, 0, 0.04, 1.35, 0.5, 0.3), (6.3, 0, 0, 0.6, 0.42, 0.2)], M_CORPO, 0.06), "tronco")
    for l, s in (("e", 1), ("d", -1)):
        add(f"corpo_braco_{l}", lofta("cb", [(4.15, s * 2.12, 0, 0.36, 0.36, 0.14), (5.0, s * 2.1, 0, 0.42, 0.42, 0.16), (5.95, s * 1.95, 0, 0.5, 0.46, 0.18)], M_CORPO), f"braco_{l}")
        add(f"corpo_antebraco_{l}", lofta("ca", [(2.95, s * 2.16, -0.04, 0.3, 0.3, 0.12), (4.3, s * 2.12, 0, 0.36, 0.36, 0.14)], M_CORPO), f"antebraco_{l}")
        add(f"corpo_coxa_{l}", lofta("cx", [(1.75, s * 0.74, 0, 0.4, 0.4, 0.15), (3.35, s * 0.62, 0, 0.5, 0.48, 0.18)], M_CORPO), f"perna_{l}")
        add(f"corpo_canela_{l}", lofta("cc", [(0.3, s * 0.78, 0.04, 0.32, 0.34, 0.12), (1.9, s * 0.74, 0, 0.38, 0.38, 0.14)], M_CORPO), f"canela_{l}")
    # ---------- tronco: peitoral em duas metades com o peito aberto ----------
    nuc = sphere("nuc", (0, -0.42, 5.02), 0.46, M_BRASA, C, sub=3, scale=(0.86, 0.62, 1.15)); add("nucleo", nuc, "tronco")
    cost = [tube(f"cost{k}", [(x, -0.80 - 0.10 * math.cos(x * 1.9), z - 0.12 * abs(x)) for x in (-0.62, -0.4, -0.15, 0.15, 0.4, 0.62)], 0.055, M_FERRO, C) for k, z in enumerate((4.72, 5.0, 5.28))]
    for c_ in cost:
        bpy.context.view_layer.objects.active = c_
        for o_ in bpy.context.selected_objects: o_.select_set(False)
        c_.select_set(True); bpy.ops.object.convert(target="MESH")
    add("arm_costelas", join([bpy.context.scene.objects[c_.name] for c_ in cost], "arm_costelas"), "tronco")
    for l, s in (("e", 1), ("d", -1)):
        bm = bmesh.new()
        # contorno da metade do peitoral (x, z): deixa um losango aberto no centro
        fr = [(0.10, 6.08), (0.95, 6.22), (1.62, 5.95), (1.66, 5.25), (1.22, 4.42), (0.72, 4.12), (0.12, 4.22), (0.50, 4.62), (0.60, 5.05), (0.46, 5.48), (0.10, 5.74)]
        dep = lambda x, z: -0.74 - 0.20 * math.cos(min(1.5, abs(x) * 0.9)) - 0.12 * math.sin(max(0, min(1, (z - 4.1) / 2.1)) * math.pi)
        A = [bm.verts.new((s * x, dep(x, z), z)) for x, z in fr]; Bk = [bm.verts.new((s * x, dep(x, z) + 0.30 + (0.35 if x > 1.2 else 0), z)) for x, z in fr]
        cxz = [((0.98), 5.70), (1.05, 5.1)]
        k1 = bm.verts.new((s * 0.98, -1.10, 5.62)); k2 = bm.verts.new((s * 0.9, -1.02, 4.95))
        n = len(fr)
        for i in (9, 10, 0, 1, 2): bm.faces.new((A[i], A[(i + 1) % n], k1))
        for i in (3, 4, 5, 6, 7, 8): bm.faces.new((A[i], A[(i + 1) % n], k2))
        bm.faces.new((A[3], k2, k1)); bm.faces.new((A[9], k1, k2))
        for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], Bk[(i + 1) % n], Bk[i]))
        bmesh.ops.triangulate(bm, faces=[bm.faces.new(Bk)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        pe = mesh_obj(f"pe_{l}", bm, M_ROCHA, C); uv_mundo(pe, 5.2, "auto"); bevel(pe, 0.04, 2)
        fil = [(0.10, 5.74), (0.46, 5.48), (0.60, 5.05), (0.50, 4.62), (0.12, 4.22)]
        fi = tubo_var("fi", [(s * x, dep(x, z) - 0.03, z) for x, z in fil], [0.06] * 5, M_CARMIM, 8)
        add(f"arm_peito_{l}", join([pe, fi], "x"), "tronco")
        add(f"arm_costas_{l}", lofta("cs", [(4.0, s * 0.45, 0.50, 0.46, 0.16, 0.08), (5.0, s * 0.68, 0.62, 0.66, 0.2, 0.1), (6.1, s * 0.78, 0.56, 0.78, 0.2, 0.1)], M_ROCHA), "tronco")
        # gola levantada
        add(f"arm_gola_{l}", placa("go", [(-0.42, 0), (0.42, 0), (0.34, 0.34), (-0.1, 0.62), (-0.42, 0.40)] if s > 0 else [(-0.42, 0), (0.42, 0), (0.42, 0.40), (0.1, 0.62), (-0.34, 0.34)], 0.1, M_ROCHA, (s * 1.16, 0.14, 6.04), (0.35 * s * -1, -1, 0) if s > 0 else (0.35, 1, 0), (s * 0.35, 0, 1)), "tronco")
        # ombreira: duas lâminas sobrepostas varridas para cima e para fora, filete carmim
        om = [lofta("o1", [(5.35, s * 2.22, 0, 0.62, 0.66, 0.22), (5.8, s * 2.16, 0, 0.74, 0.76, 0.28), (6.16, s * 2.0, 0, 0.62, 0.62, 0.26), (6.34, s * 1.86, 0, 0.34, 0.36, 0.2)], M_ROCHA),
              lofta("o2", [(5.86, s * 2.60, 0.04, 0.30, 0.58, 0.16), (6.34, s * 2.74, 0.08, 0.20, 0.42, 0.12), (6.95, s * 2.98, 0.18, 0.05, 0.10, 0.03)], M_ROCHA),
              lofta("o3", [(5.28, s * 2.24, 0, 0.66, 0.70, 0.24), (5.38, s * 2.24, 0, 0.67, 0.71, 0.24)], M_CARMIM, 0.03)]
        add(f"arm_ombreira_{l}", join(om, "x"), f"braco_{l}")
        add(f"arm_braco_{l}", lofta("ab", [(4.42, s * 2.16, 0, 0.46, 0.46, 0.16), (5.2, s * 2.14, 0, 0.5, 0.52, 0.18)], M_FERRO), f"braco_{l}")
        # manopla alargada no cotovelo, com barbatana para trás
        mn = [lofta("m1", [(2.92, s * 2.18, -0.04, 0.42, 0.44, 0.15), (3.5, s * 2.16, -0.02, 0.5, 0.54, 0.18), (4.2, s * 2.14, 0, 0.60, 0.64, 0.2), (4.42, s * 2.14, 0, 0.5, 0.54, 0.2)], M_ROCHA),
              lofta("m2", [(3.9, s * 2.18, 0.60, 0.12, 0.2, 0.05), (4.45, s * 2.2, 0.86, 0.09, 0.22, 0.04), (5.0, s * 2.24, 1.16, 0.03, 0.06, 0.02)], M_CARMIM, 0.03),
              lofta("m3", [(2.86, s * 2.18, -0.04, 0.46, 0.48, 0.16), (2.98, s * 2.18, -0.04, 0.46, 0.48, 0.16)], M_CARMIM, 0.03)]
        add(f"arm_manopla_{l}", join(mn, "x"), f"antebraco_{l}")
        # mão em garra: palma + 4 dedos fechando em volta do cabo + polegar
        mo = [lofta("p", [(2.40, s * 2.18, -0.02, 0.34, 0.30, 0.1), (2.92, s * 2.18, -0.02, 0.36, 0.34, 0.1)], M_CORPO)]
        for k in range(4):
            y = -0.30 + 0.19 * k
            mo.append(tubo_var(f"d{k}", suave([(s * 2.44, y, 2.62), (s * 2.50, y, 2.36), (s * 2.34, y, 2.14), (s * 2.10, y, 2.10)], 3), [0.10 - 0.0075 * i for i in range(10)], M_CORPO, 8))
        mo.append(tubo_var("pol", suave([(s * 1.90, -0.22, 2.74), (s * 1.80, -0.40, 2.46), (s * 1.96, -0.46, 2.20)], 3), [0.11, 0.105, 0.1, 0.09, 0.075, 0.055, 0.03], M_CORPO, 8))
        add(f"corpo_mao_{l}", join(mo, "x"), f"antebraco_{l}")
        # pernas: coxote, joelheira em lasca, greva, pé com garras
        add(f"arm_coxa_{l}", lofta("co", [(2.0, s * 0.80, -0.04, 0.48, 0.50, 0.16), (2.7, s * 0.78, -0.04, 0.60, 0.60, 0.2), (3.15, s * 0.74, 0, 0.54, 0.54, 0.2)], M_ROCHA), f"perna_{l}")
        jo = [lofta("j1", [(1.42, s * 0.78, -0.50, 0.22, 0.12, 0.05), (1.85, s * 0.78, -0.60, 0.40, 0.20, 0.1), (2.45, s * 0.80, -0.68, 0.06, 0.05, 0.02)], M_CARMIM, 0.03)]
        gr = [lofta("g1", [(0.42, s * 0.80, 0, 0.46, 0.46, 0.15), (1.1, s * 0.78, 0.02, 0.56, 0.58, 0.2), (1.8, s * 0.76, 0, 0.50, 0.50, 0.18)], M_ROCHA)]
        add(f"arm_joelho_{l}", join(jo, "x"), f"canela_{l}"); add(f"arm_greva_{l}", join(gr, "x"), f"canela_{l}")
        pe_ = [lofta("pe", [(0.0, s * 0.80, -0.16, 0.50, 0.74, 0.18), (0.30, s * 0.80, -0.14, 0.50, 0.70, 0.2), (0.56, s * 0.80, 0.04, 0.42, 0.44, 0.18)], M_ROCHA)]
        for k in (-1, 0, 1): pe_.append(tubo_var("ga", suave([(s * 0.80 + k * 0.30, -0.80, 0.20), (s * 0.80 + k * 0.33, -1.02, 0.22), (s * 0.80 + k * 0.34, -1.22, 0.03)], 3), [0.13, 0.125, 0.11, 0.095, 0.07, 0.045, 0.015], M_FERRO, 8))
        add(f"arm_pe_{l}", join(pe_, "x"), f"canela_{l}")
    # abdome em três faixas e cinto com saiote de lascas
    for k, (z0, z1, h) in enumerate(((3.42, 3.74, 0.84), (3.70, 4.0, 0.82), (3.96, 4.30, 0.90))):
        add(f"arm_abdome_{k}", lofta("abd", [(z0, 0, -0.04, h, 0.56, 0.22), (z1, 0, -0.04, h * 1.05, 0.60, 0.22)], M_ROCHA if k != 1 else M_FERRO, 0.04), "tronco")
    add("arm_cinto", join([lofta("ci", [(3.14, 0, 0, 1.08, 0.66, 0.26), (3.42, 0, 0, 1.04, 0.64, 0.26)], M_CARMIM, 0.04),
                           lofta("cf", [(3.02, 0, -0.70, 0.10, 0.06, 0.03), (3.28, 0, -0.74, 0.30, 0.08, 0.06), (3.54, 0, -0.70, 0.10, 0.06, 0.03)], M_BRASA, 0.02)], "x"), "quadril")
    lasca = [(-0.40, 0), (0.40, 0), (0.36, -0.70), (0.10, -1.22), (-0.06, -1.40), (-0.30, -0.80)]
    for nm, ce, ex, ey in (("frente", (0, -0.70, 3.2), (1, 0, 0), (0, 0.10, 1)), ("tras", (0, 0.66, 3.2), (-1, 0, 0), (0, -0.16, 1)),
                           ("lado_e", (1.06, 0, 3.2), (0, 1, 0), (-0.30, 0, 1)), ("lado_d", (-1.06, 0, 3.2), (0, -1, 0), (0.30, 0, 1)),
                           ("diag_e", (0.74, -0.58, 3.2), (0.74, 0.66, 0), (-0.14, 0.16, 1)), ("diag_d", (-0.74, -0.58, 3.2), (0.74, -0.66, 0), (0.14, 0.16, 1))):
        add(f"arm_saiote_{nm}", placa("sa", lasca, 0.09, M_ROCHA, ce, ex, ey, 0.03), "quadril")
    # ---------- elmo fechado de cavaleiro: cúpula, nuca, viseira pontuda com fenda e respiros; dentro só escuro e os olhos em brasa ----------
    mat_cabelo(); principled(bpy.data.materials["nil_cabelo"]).inputs["Emission Strength"].default_value = 2.2      # gradiente dos chifres
    zc = CAB_Z0 + DZ
    add("corpo_cabeca", lofta("cb", [(zc - 0.25, 0, 0, 0.50, 0.50, 0.18), (zc + 0.1, 0, 0, 0.70, 0.70, 0.28), (zc + 1.1, 0, 0, 0.70, 0.70, 0.28)], M_CORPO, 0.08), "cabeca")
    bico = lambda a, z: 0.40 * max(0.0, 1 - abs(a) / 46) ** 1.15 * max(0.0, 1 - ((z - (zc + 0.36)) / 0.62) ** 2)          # quilha da viseira
    rv = lambda a, z: 0.90 + bico(a, z)
    fb = lambda a: zc + 0.56 + 0.17 * min(1, abs(a) / 52); ft = lambda a: fb(a) + 0.15 - 0.05 * (abs(a) / 66) ** 2             # fenda inclinada (brava)
    rcup = lambda t: 0.93 * math.cos(math.radians(90) * t) ** 0.62
    bm = bmesh.new(); na, nt = 72, 14; G_ = []; APICE = zc + 1.58
    for i in range(na):
        an = -180 + 360 * i / na; zb = ft(an) if abs(an) < 66 else zc + 0.83; col = []
        for j in range(nt):
            t = j / nt; z = zb + (APICE - zb) * math.sin(math.radians(90) * t); r_ = rcup(t) + (0.5 * bico(an, zb) + 0.05 * max(0, 1 - abs(an) / 9)) * (1 - t) ** 1.5
            col.append(bm.verts.new((r_ * math.sin(math.radians(an)), -r_ * math.cos(math.radians(an)) + 0.06 * t, z)))
        G_.append(col)
    ap_ = bm.verts.new((0, 0.07, APICE))
    for i in range(na):
        A_, B_ = G_[i], G_[(i + 1) % na]
        for j in range(nt - 1): bm.faces.new((A_[j], B_[j], B_[j + 1], A_[j + 1]))
        bm.faces.new((A_[-1], B_[-1], ap_))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); cup = mesh_obj("cup", bm, M_ROCHA, C, smooth=True); uv_mundo(cup, 5.2, "auto")
    md = cup.modifiers.new("esp", "SOLIDIFY"); md.thickness = 0.07; md.offset = -1
    with bpy.context.temp_override(active_object=cup, object=cup, selected_objects=[cup]): bpy.ops.object.modifier_apply(modifier="esp")
    nuc_ = casca("nu", 58, 302, lambda a: zc - 0.30 - 0.10 * max(0, 1 - abs(a - 180) / 60), lambda a: zc + 0.90, lambda z: 0.88 + 0.10 * max(0, (zc + 0.1 - z)), 0.06, M_ROCHA, 48)
    # crista baixa no meio da cúpula e filete carmim na testa
    cr = []
    for k in range(15):
        t = k / 14; an = math.radians(-8 + 176 * t); cr.append((0, -0.98 * math.cos(an) * (1.0 if t < 0.5 else 0.96) + 0.03, zc + 0.80 + 0.83 * math.sin(an)))
    cri = tubo_var("cri", cr, [0.05 + 0.055 * math.sin(math.pi * k / 14) for k in range(15)], M_CARMIM, 10)
    add("arm_elmo", join([cup, nuc_, cri], "x"), "cabeca")
    # viseira (peça própria: pode levantar ou quebrar), com 4 respiros de brasa por lado, contorno carmim e dobradiças
    def vis(nome, a0, a1, zb, zt, folga, esp, mat, n=44, L=10):
        bm = bmesh.new(); Q = []
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n; s_, c_ = math.sin(math.radians(a)), -math.cos(math.radians(a)); col = []
            for h_ in range(L + 1):
                z = zb(a) + (zt(a) - zb(a)) * h_ / L; r_ = rv(a, z) + folga; col.append((bm.verts.new((r_ * s_, r_ * c_, z)), bm.verts.new(((r_ + esp) * s_, (r_ + esp) * c_, z))))
            Q.append(col)
        for i in range(n):
            A_, B_ = Q[i], Q[i + 1]
            for h_ in range(L):
                bm.faces.new((A_[h_][1], B_[h_][1], B_[h_ + 1][1], A_[h_ + 1][1])); bm.faces.new((A_[h_][0], A_[h_ + 1][0], B_[h_ + 1][0], B_[h_][0]))
            bm.faces.new((A_[0][0], B_[0][0], B_[0][1], A_[0][1])); bm.faces.new((A_[L][0], A_[L][1], B_[L][1], B_[L][0]))
        for X in (Q[0], Q[-1]):
            for h_ in range(L): bm.faces.new((X[h_][0], X[h_][1], X[h_ + 1][1], X[h_ + 1][0]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mesh_obj(nome, bm, mat, C, smooth=False)
    base_v = lambda a: zc - 0.30 + 0.06 * (abs(a) / 70) ** 2
    vs = [vis("v0", -70, 70, base_v, fb, 0.02, 0.06, M_FERRO),
          vis("v1", -70, 70, lambda a: fb(a) - 0.045, lambda a: fb(a) + 0.005, 0.05, 0.07, M_CARMIM, 44, 1), vis("v2", -70, 70, base_v, lambda a: base_v(a) + 0.07, 0.05, 0.07, M_CARMIM, 44, 1)]
    for s in (1, -1):
        for k in range(4):
            a = s * (13 + 9 * k); h0, h1 = zc + 0.02 + 0.03 * k, zc + 0.34 + 0.035 * k
            vs.append(vis(f"rs{s}{k}", a - 1.5, a + 1.5, lambda q, h0=h0: h0, lambda q, h1=h1: h1, 0.07, 0.022, M_BRASA, 2, 5))
        do = cyl("do", 0, 0, 0, 0.12, 0.15, 0.12, mat=M_CARMIM, c=C, seg=18); do.data.transform(Matrix.Translation((s * 0.93, -0.18, zc + 0.62)) @ Matrix.Rotation(math.radians(90 * s), 4, "Y")); vs.append(do)
    add("arm_viseira", join(vs, "x"), "cabeca")
    # olhos: duas chamas oblíquas no fundo da fenda (um objeto por olho, para apertar, arregalar ou apagar)
    for l, s in (("e", 1), ("d", -1)):
        a0, a1 = sorted((s * 9, s * 43))
        add(f"olho_{l}", casca("ol", a0, a1, lambda a: fb(a) - 0.02, lambda a: fb(a) + 0.015 + 0.125 * min(1, max(0, (abs(a) - 9) / 27)) * min(1, max(0, (43 - abs(a)) / 7)), lambda z: 0.80, 0.03, M_OLHO, 16), "cabeca")
    # chifres enrolados que nascem no lugar das duas pontinhas: sobem, abrem, viram para trás e enrolam até apontar para a frente
    for l, s in (("e", 1), ("d", -1)):
        P_ = suave([(s * 0.42, -0.10, zc + 1.06), (s * 0.66, -0.16, zc + 1.52), (s * 1.06, 0.02, zc + 1.86), (s * 1.46, 0.42, zc + 1.74), (s * 1.62, 0.72, zc + 1.18),
                    (s * 1.60, 0.50, zc + 0.62), (s * 1.62, 0.02, zc + 0.48), (s * 1.74, -0.42, zc + 0.74), (s * 1.86, -0.66, zc + 1.16)], 12)
        n = len(P_); add(f"chifre_{l}", tubo_var("ch", P_, [0.27 * (1 - (i / (n - 1)) ** 1.5) + 0.012 for i in range(n)], bpy.data.materials["nil_cabelo"], 22, 0.05), "cabeca")
    # ---------- capa queimada: malha subdividida, barra rasgada ----------
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); nx, nz = 30, 16; rnd = random.Random(4); G_ = []
    fim_ = [0.55 + 1.5 * abs(math.sin(i * 1.7)) * (0.35 + 0.65 * rnd.random()) for i in range(nx + 1)]
    for i in range(nx + 1):
        u = i / nx; col = []
        for j in range(nz + 1):
            t = j / nz; z = 6.12 - (6.12 - fim_[i]) * t; q = (6.12 - z) / 5.6
            x = (u - 0.5) * (2.9 + 2.0 * q); y = 0.80 + 0.75 * q ** 1.3 + 0.13 * q * math.sin(u * 26) - 0.5 * (abs(u - 0.5) * 2) ** 3 * (1 - q)
            col.append((bm.verts.new((x, y, z)), u, 1 - t))
        G_.append(col)
    for i in range(nx):
        for j in range(nz):
            q4 = (G_[i][j], G_[i + 1][j], G_[i + 1][j + 1], G_[i][j + 1]); f = bm.faces.new([a[0] for a in q4])
            for l_, a in zip(f.loops, q4): l_[uvl].uv = (a[1], a[2])
    add("capa", mesh_obj("cp", bm, M_CAPA, C, smooth=True), "tronco")
    # ---------- tridente (mão direita, cabo na vertical) ----------
    tx, ty = -2.18, -0.16
    tr = [cyl("cabo", tx, ty, -0.9 + 1.0, 8.1, 0.10, mat=M_FERRO, c=C, seg=12)]
    for z in (0.35, 1.6, 3.4, 7.2): tr.append(cyl("anel", tx, ty, z, z + 0.16, 0.16, mat=M_CARMIM, c=C, seg=12))
    tr.append(cyl("pont", tx, ty, 0.0, 0.14, 0.02, 0.12, mat=M_FERRO, c=C, seg=12))
    tr.append(lofta("gu", [(7.85, tx, ty, 0.16, 0.14, 0.05), (8.1, tx, ty, 0.30, 0.20, 0.08), (8.35, tx, ty, 0.14, 0.13, 0.05)], M_CARMIM, 0.03))
    for k in (-1, 0, 1):
        if k: pz = suave([(tx, ty, 8.12), (tx + k * 0.50, ty, 8.10), (tx + k * 0.80, ty, 8.42), (tx + k * 0.72, ty, 8.95), (tx + k * 0.70, ty, 9.35)], 4)
        else: pz = suave([(tx, ty, 8.2), (tx, ty, 8.8), (tx, ty, 9.5)], 5)
        tr.append(tubo_var("br", pz, [0.10 - 0.02 * i / len(pz) for i in range(len(pz))], M_FERRO, 8)); x, _, z = pz[-1]
        tr.append(lofta("pt", [(z - 0.12, x, ty, 0.08, 0.07, 0.02), (z + 0.10, x, ty, 0.22, 0.07, 0.03), (z + 0.85, x, ty, 0.012, 0.012, 0.004)], M_BRASA, 0.0))
    t_ = join(tr, "x")          # no repouso a haste fica na horizontal, apontando para a frente (eixo da mão fechada); antebraço a 90° = tridente em pé
    g_ = Vector((tx, ty, 4.3)); t_.data.transform(Matrix.Translation((-2.28, -0.02, 2.36)) @ Matrix.Rotation(math.radians(90), 4, "X") @ Matrix.Translation(-g_))
    add("tridente", t_, "antebraco_d")


construir()
for nome, ob in O.items():      # origem no centro de cada peça (para montar e quebrar a armadura)
    if nome.startswith(("arm_", "chifre", "nucleo", "tridente")):
        cs = [v.co for v in ob.data.vertices]; c0 = Vector([(min(c[i] for c in cs) + max(c[i] for c in cs)) / 2 for i in range(3)])
        if nome == "tridente": c0 = Vector((-2.28, -0.02, 2.36))
        ob.data.transform(Matrix.Translation(-c0)); ob.location = ob.location + c0
arm = bpy.data.armatures.new("esqueleto_demonio"); rig = bpy.data.objects.new("rig_demonio", arm); C.objects.link(rig)
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT"); eb = arm.edit_bones
def osso(n, a, b, pai=None):
    x = eb.new(n); x.head, x.tail = Vector(a), Vector(b)
    if pai: x.parent = eb[pai]
osso("raiz", (0, 0, 0), (0, 0.8, 0)); osso("quadril", (0, 0, 3.3), (0, 0, 3.8), "raiz"); osso("tronco", (0, 0, 3.3), (0, 0, 6.0), "quadril"); osso("cabeca", (0, 0, 6.2), (0, 0, 7.5), "tronco")
for l, s in (("e", 1), ("d", -1)):
    osso(f"braco_{l}", (s * 2.0, 0, 5.75), (s * 2.14, 0, 4.3), "tronco"); osso(f"antebraco_{l}", (s * 2.14, 0, 4.3), (s * 2.18, 0, 2.5), f"braco_{l}")
    osso(f"perna_{l}", (s * 0.70, 0, 3.2), (s * 0.76, 0, 1.85), "quadril"); osso(f"canela_{l}", (s * 0.76, 0, 1.85), (s * 0.8, 0, 0.1), f"perna_{l}")
bpy.ops.object.mode_set(mode="OBJECT"); bpy.context.view_layer.update()
for nome, ob in O.items():
    mw = ob.matrix_world.copy(); ob.parent = rig; ob.parent_type = "BONE"; ob.parent_bone = OSSO[nome]; bpy.context.view_layer.update(); ob.matrix_world = mw
print("[demonio] peças:", len(O), "faces:", sum(len(o.data.polygons) for o in O.values()))
fim("Personagens", "Demônio de pedra vulcânica rachada em brasa (transformação do Nilo): armadura em peças soltas, peito aberto com núcleo, elmo fechado de cavaleiro, chifres enrolados, capa queimada e tridente.", ("personagem", "demonio", "antagonista", "avatar", "fogo", "armadura"))
