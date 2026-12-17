"""ROUPAS DE OFÍCIOS ("O dia que se repete"): peças que vestem o `figurante` (avatar R6), cor chapada.
Três conjuntos, cada um filho de um vazio. As peças estão em coordenadas do AVATAR em relação ao vazio: no three.js, zere a
posição do vazio (ou ponha-o na raiz do avatar) e prenda cada peça ao osso indicado com `osso.attach(peca)`.
- `of_padeiro` (x 0): `padeiro_chapeu` (osso cabeca; use com `cabelo_curto` ou sem cabelo), `padeiro_avental` (osso tronco).
- `of_carteiro` (x 6): `carteiro_bolsa` (osso tronco: bolsa atrás do quadril, alça cruzada no peito e cartas saindo),
  `carteiro_carta` (carta solta, origem no centro dela, para a mão). O boné é o `bone_amarelo` de `itens_submarino`, recolorido.
- `of_goleiro` (x 12): `goleiro_luva_e`, `goleiro_luva_d` (ossos braco_e/d), `goleiro_numero` (nº 1 nas costas, osso tronco)."""
import os
NOME, NOME_COLECAO = "roupas_oficios", "PROP_ROUPAS_OFICIOS"
_D = os.path.dirname(os.path.abspath(__file__))
_M = _D if os.path.exists(os.path.join(_D, "_cab.py")) else os.path.join(os.path.dirname(_D), "modelos")
exec(open(os.path.join(_M, "_cab.py"), encoding="utf-8").read())
if "--saida" not in sys.argv and os.path.basename(_D) == "rascunho":
    SAIDA = os.path.join(ROOT, "biblioteca", NOME + ".blend")

M_BRANCO = mat_flat("of_branco", (0.74, 0.71, 0.65), rough=0.75)
M_COSTURA = mat_flat("of_costura", (0.42, 0.36, 0.29), rough=0.8)
M_AVENTAL = mat_flat("of_avental", (0.55, 0.09, 0.06), rough=0.75)
M_COURO = mat_flat("of_couro", (0.27, 0.12, 0.045), rough=0.55)
M_COURO_ESC = mat_flat("of_couro_escuro", (0.13, 0.055, 0.02), rough=0.55)
M_LATAO = mat_flat("of_latao", (0.75, 0.5, 0.14), rough=0.35, metal=0.8)
M_PAPEL = mat_flat("of_papel", (0.78, 0.72, 0.6), rough=0.8)
M_SELO = mat_flat("of_selo", (0.65, 0.07, 0.05), rough=0.6)
M_LUVA = mat_flat("of_luva", (0.18, 0.7, 0.08), rough=0.6)
M_LUVA_ESC = mat_flat("of_luva_escura", (0.03, 0.035, 0.04), rough=0.6)


def raiz(nome, x):
    e = bpy.data.objects.new(nome, None); e.location = (x, 0, 0); C.objects.link(e); return e


def malha(objs, nome, pai):
    """Aplica modificadores/curvas, junta tudo numa malha e prende ao vazio (coordenadas locais = avatar)."""
    dg = bpy.context.evaluated_depsgraph_get(); novos = []
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
        me.transform(o.matrix_world); n = bpy.data.objects.new("t", me); C.objects.link(n); novos.append(n)
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)
    o = join(novos, nome) if len(novos) > 1 else novos[0]
    o.name = nome; o.parent = pai; return o


def faixa(nome, pts, larg, esp, mat):
    """Tira achatada ao longo de pts = [(ponto, normal)]."""
    bm = bmesh.new(); an = []
    for i, (p, n) in enumerate(pts):
        p, n = Vector(p), Vector(n).normalized()
        t = (Vector(pts[min(i + 1, len(pts) - 1)][0]) - Vector(pts[max(i - 1, 0)][0])).normalized()
        s = t.cross(n).normalized() * larg / 2
        an.append([bm.verts.new(p + a * s + b * n * esp) for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1))])
    for A, B in zip(an, an[1:]):
        for k in range(4): bm.faces.new((A[k], A[(k + 1) % 4], B[(k + 1) % 4], B[k]))
    bm.faces.new(an[0][::-1]); bm.faces.new(an[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(nome, bm, mat, C)


def plissado(nome, perfil, mat, gomos=14, n=168):
    """Revolução com pregas: perfil = [(raio, z, amplitude da prega)]."""
    bm = bmesh.new(); an = []
    for r, z, am in perfil:
        an.append([bm.verts.new(((r + am * (abs(math.cos(gomos * math.pi * i / n)) - 0.6)) * math.sin(math.tau * i / n),
                                 -(r + am * (abs(math.cos(gomos * math.pi * i / n)) - 0.6)) * math.cos(math.tau * i / n), z)) for i in range(n)])
    for A, B in zip(an, an[1:]):
        for i in range(n): j = (i + 1) % n; bm.faces.new((A[i], A[j], B[j], B[i]))
    bm.faces.new(an[0][::-1]); bm.faces.new(an[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(nome, bm, mat, C, smooth=True)


# ---------- PADEIRO ----------
P = raiz("of_padeiro", 0)
ch = [cyl("c0", 0, 0, 5.14, 5.62, 0.87, 0.9, M_BRANCO, C, seg=64)]
bevel(ch[0], 0.04, 3)
ch.append(plissado("c1", [(0.8, 5.56, 0.02), (0.95, 5.66, 0.08), (1.14, 5.86, 0.14), (1.22, 6.08, 0.16), (1.16, 6.28, 0.14),
                          (0.95, 6.43, 0.1), (0.6, 6.51, 0.05), (0.2, 6.53, 0.0)], M_BRANCO))
ch.append(tube("c2", [(0.895 * math.sin(math.tau * i / 48), -0.895 * math.cos(math.tau * i / 48), 5.22) for i in range(49)], 0.012, M_COSTURA, C))
malha(ch, "padeiro_chapeu", P)
Y0, Y1 = -0.585, -0.515
av = [bloco("a0", (-0.62, Y0, 2.8), (0.62, Y1, 3.72), M_AVENTAL, 0.03),
      bloco("a1", (-0.97, Y0 - 0.02, 1.35), (0.97, Y1 - 0.005, 2.86), M_AVENTAL, 0.03),
      bloco("a2", (-1.0, Y0 - 0.045, 2.74), (1.0, Y1, 2.94), M_BRANCO, 0.02),
      bloco("a3", (-0.45, Y0 - 0.075, 1.85), (0.45, Y0, 2.45), M_AVENTAL, 0.03),
      bloco("a4", (-0.47, Y0 - 0.095, 2.38), (0.47, Y0, 2.5), M_BRANCO, 0.02),
      bloco("a5", (-1.0, 0.51, 2.74), (1.0, 0.555, 2.94), M_BRANCO, 0.015)]
for s in (1, -1):   # alças do peito até as costas e laço
    av.append(faixa("al", [((s * 0.5, -0.52, 3.6), (0, -1, 0)), ((s * 0.6, -0.515, 3.92), (0, -1, 0)), ((s * 0.64, -0.44, 4.005), (0, -0.4, 1)),
                           ((s * 0.64, 0.44, 4.005), (0, 0.4, 1)), ((s * 0.6, 0.515, 3.92), (0, 1, 0)), ((s * 0.1, 0.515, 2.9), (0, 1, 0))], 0.2, 0.05, M_BRANCO))
    av.append(sphere("no", (s * 0.2, 0.62, 2.86), 0.16, M_BRANCO, C, 3, (1.25, 0.45, 0.75)))
    av.append(faixa("pt", [((s * 0.05, 0.57, 2.84), (0, 1, 0)), ((s * 0.22, 0.6, 2.2), (0, 1, 0))], 0.14, 0.03, M_BRANCO))
    av.append(tube("co", [(s * 0.9, Y0 - 0.025, 2.7), (s * 0.9, Y0 - 0.025, 1.42), (0, Y0 - 0.025, 1.42)], 0.01, M_COSTURA, C))
av.append(sphere("no2", (0, 0.62, 2.85), 0.09, M_BRANCO, C, 3))
malha(av, "padeiro_avental", P)

# ---------- CARTEIRO ----------
K = raiz("of_carteiro", 6)
bx0, bx1, by0, by1, bz0, bz1 = -0.2, 1.3, 0.56, 1.12, 1.55, 2.72
bo = [bloco("b0", (bx0, by0, bz0), (bx1, by1, bz1), M_COURO, 0.1),
      bloco("b1", (bx0 - 0.03, by1 - 0.03, 2.0), (bx1 + 0.03, by1 + 0.06, bz1 + 0.04), M_COURO_ESC, 0.05),
      bloco("b2", (0.43, by1 + 0.02, 1.88), (0.67, by1 + 0.1, 2.16), M_LATAO, 0.03)]
for xx in (bx0 + 0.22, bx1 - 0.22):
    bo.append(bloco("b3", (xx - 0.07, by1 + 0.03, 2.02), (xx + 0.07, by1 + 0.085, bz1), M_COURO, 0.02))
N = [((0.97, 0.5, 2.5), (0, 1, 0)), ((0.3, 0.505, 3.1), (0, 1, 0)), ((-0.62, 0.505, 3.93), (0, 1, 0)), ((-0.72, 0.42, 4.005), (0, 0.4, 1)),
     ((-0.72, -0.42, 4.005), (0, -0.4, 1)), ((-0.62, -0.505, 3.93), (0, -1, 0)), ((0.2, -0.505, 3.15), (0, -1, 0)), ((0.95, -0.505, 2.42), (0, -1, 0))]
bo.append(faixa("al", N, 0.26, 0.055, M_COURO_ESC))
bo.append(bloco("fv", (-0.17, -0.11, -0.19), (0.17, -0.03, 0.19), M_LATAO, 0.03)); bo[-1].location = (-0.21, -0.48, 3.54); bo[-1].rotation_euler = (0, math.radians(43), 0)


def carta(nome, loc, rot, w=0.8, h=0.52):
    t = [bloco("e0", (-w / 2, -0.015, -h / 2), (w / 2, 0.015, h / 2), M_PAPEL, 0.006),
         tube("e1", [(-w / 2 + 0.02, -0.018, h / 2 - 0.02), (0, -0.018, -0.02), (w / 2 - 0.02, -0.018, h / 2 - 0.02)], 0.01, M_COSTURA, C),
         cyl("e2", 0, 0, 0.0, 0.03, 0.07, mat=M_SELO, c=C, seg=20)]
    t[2].rotation_euler = (math.pi / 2, 0, 0); t[2].location = (0, -0.012, -0.03)
    bpy.context.view_layer.update()
    M = __import__("mathutils").Matrix.Translation(loc) @ __import__("mathutils").Euler(rot).to_matrix().to_4x4()
    for o in t: o.matrix_world = M @ o.matrix_world
    return t


for i, (x, y, z, r) in enumerate(((0.2, 0.72, 2.84, 0.14), (0.62, 0.8, 2.9, -0.1), (0.95, 0.88, 2.82, 0.22), (0.4, 0.95, 2.78, -0.2))):
    bo += carta(f"c{i}", (x, y, z), (0.05 * (i - 1), r, math.pi))
bpy.context.view_layer.update()
malha(bo, "carteiro_bolsa", K)
ct = carta("solta", (0, 0, 0), (0, 0, 0), 0.95, 0.62); bpy.context.view_layer.update()
o = malha(ct, "carteiro_carta", K); o.location = (-1.5, -0.62, 2.0)

# ---------- GOLEIRO ----------
G = raiz("of_goleiro", 12)
for lado, s in (("e", 1), ("d", -1)):
    def X(a, b): return sorted((s * a, s * b))
    a, b = X(1.0, 2.06)
    l = [bloco("l0", (a, -0.56, 2.02), (b, 0.56, 2.78), M_LUVA, 0.14),
         bloco("l1", (a - 0.01, -0.575, 2.7), (b + 0.01, 0.575, 2.98), M_LUVA_ESC, 0.06),
         bloco("l2", (X(2.04, 2.1)[0], -0.3, 2.22), (X(2.04, 2.1)[1], 0.34, 2.62), M_BRANCO, 0.03)]
    for k in range(4):   # dedos grossos, lado a lado na profundidade
        y = -0.55 + k * 0.28
        l.append(bloco("d", (a + 0.04, y, 1.55 + (0.07 if k in (0, 3) else 0)), (b - 0.04, y + 0.26, 2.2), M_LUVA, 0.11))
    c, d = X(1.2, 1.62)
    l.append(bloco("pol", (c, -0.82, 1.92), (d, -0.5, 2.45), M_LUVA, 0.12))
    bpy.context.view_layer.update(); malha(l, f"goleiro_luva_{lado}", G)
t = text_obj("n1", "1", 1.75, (0, 0.5, 3.03), (math.pi / 2, 0, math.pi), M_BRANCO, C, font=sans_font(), extrude=0.02)
bpy.context.view_layer.update(); malha([t], "goleiro_numero", G)

fim("Props/Personagem", "Roupas de ofícios para o figurante: chapéu e avental de padeiro, bolsa e carta de carteiro, luvas e número de goleiro.", ("roupa", "padeiro", "carteiro", "goleiro"))
