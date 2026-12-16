"""COCO GELADO (prop de mão, filme do seletor): coco verde com a tampa cortada, polpa branca, água, canudo listrado e guarda-chuvinha.
Origem no centro da base (z 0); cabe na mão do avatar (Ø ~1,25 × 1,35 de corpo; ~2,3 com o canudo). Peças: `cg_coco`, `cg_corte`,
`cg_polpa`, `cg_agua`, `cg_canudo` (+ `cg_canudo_listras`), `cg_sombrinha` (+ `cg_sombrinha_cabo`), `cg_gotas`.
Uso: blender -b --factory-startup --python scripts/modelos/coco_gelado.py"""
NOME, NOME_COLECAO = "coco_gelado", "PROP_COCO_GELADO"
import os
_S = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos")
exec(open(os.path.join(_S, "_cab.py"), encoding="utf-8").read())
from mathutils import Matrix
import random
rnd = random.Random(4)
M_V = mat_flat("cg_verde", (0.20, 0.46, 0.10), rough=0.5); M_C = mat_flat("cg_corte", (0.80, 0.74, 0.50), rough=0.75); M_P = mat_flat("cg_polpa", (0.93, 0.92, 0.86), rough=0.6)
M_A = mat_flat("cg_agua", (0.72, 0.86, 0.86), rough=0.12); M_K = mat_flat("cg_canudo", (0.93, 0.92, 0.88), rough=0.5); M_R = mat_flat("cg_vermelho", (0.85, 0.13, 0.10), rough=0.5)
M_O = mat_flat("cg_laranja", (0.95, 0.45, 0.10), rough=0.6); M_Y = mat_flat("cg_amarelo", (0.98, 0.78, 0.22), rough=0.6); M_M = mat_flat("cg_madeira", (0.70, 0.52, 0.32), rough=0.7)
M_G = mat_flat("cg_gota", (0.50, 0.80, 0.95), rough=0.06, alpha=0.45)
n, m = 48, 22
bm = bmesh.new(); anel = []
def raio(u):   # perfil: base achatada, barriga, corte em cima
    return 0.30 + 0.34 * math.sin(math.pi * min(1, u * 1.02)) ** 0.72
for j in range(m + 1):
    u = j / m; z = 1.30 * u; r = 0.64 * math.sqrt(max(0.12, 1 - ((u - 0.46) / 0.58) ** 2)); L = []
    for i in range(n):
        a = math.tau * i / n; k = 1 + 0.035 * math.cos(3 * a) * math.sin(math.pi * u); L.append(bm.verts.new((r * k * math.cos(a), r * k * math.sin(a), z)))
    anel.append(L)
for j in range(m):
    for i in range(n): q = (i + 1) % n; bm.faces.new((anel[j][i], anel[j][q], anel[j + 1][q], anel[j + 1][i]))
bm.faces.new(anel[0][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); mesh_obj("cg_coco", bm, M_V, C, smooth=True)
rt = 0.64 * math.sqrt(1 - (0.54 / 0.58) ** 2) if False else max((v.co.xy.length for v in C.objects["cg_coco"].data.vertices if v.co.z > 1.29))
# facetas do corte de facão ao redor do topo
pe = []
for k in range(7):
    a = math.tau * k / 7 + 0.2; o = box(f"_f{k}", (-0.17, -0.02, -0.15), (0.17, 0.02, 0.15), M_C, C, bev=0.012)
    o.data.transform(Matrix.Rotation(a, 4, "Z") @ Matrix.Translation((0, -(rt + 0.065), 1.21)) @ Matrix.Rotation(-0.62, 4, "X")); pe.append(o)
join(pe, "cg_corte_facetas")
oval("cg_corte", rt + 0.02, rt + 0.02, 1.27, 1.36, M_C, r_in=(rt - 0.07, rt - 0.07), n=48, bev=0.015)
oval("cg_polpa", rt - 0.065, rt - 0.065, 1.16, 1.345, M_P, r_in=(rt - 0.13, rt - 0.13), n=48, bev=0.015)
cyl("cg_agua", 0, 0, 1.15, 1.24, rt - 0.12, mat=M_A, c=C, seg=40)
# canudo dobrável
def trecho(nome, p, q, r, mat):
    d = Vector(q) - Vector(p); o = cyl(nome, 0, 0, 0, d.length, r, mat=mat, c=C, seg=16); o.data.transform(Matrix.Translation(p) @ Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4()); return o
p0, p1, p2 = Vector((0.06, 0.02, 1.16)), Vector((0.20, -0.02, 2.02)), Vector((0.62, -0.16, 2.24))
join([trecho("_k1", p0, p1, 0.045, M_K), trecho("_k2", p1, p2, 0.045, M_K), sphere("_k3", tuple(p1), 0.052, M_K, C, 3)], "cg_canudo")
pe = []
for k in range(5): d = p1 - p0; pe.append(trecho(f"_l{k}", p0 + d * (0.28 + k * 0.145), p0 + d * (0.34 + k * 0.145), 0.048, M_R))
for k in range(3): d = p2 - p1; pe.append(trecho(f"_m{k}", p1 + d * (0.2 + k * 0.28), p1 + d * (0.33 + k * 0.28), 0.048, M_R))
join(pe, "cg_canudo_listras")
# sombrinha de papel
T = Matrix.Translation((-0.13, 0.02, 1.2)) @ Matrix.Rotation(-0.42, 4, "Y") @ Matrix.Rotation(0.2, 4, "X")
o = cyl("cg_sombrinha_cabo", 0, 0, 0, 1.0, 0.018, mat=M_M, c=C, seg=8); o.data.transform(T)
bm = bmesh.new(); top = bm.verts.new((0, 0, 1.02)); g = 16; b0 = [bm.verts.new((0.44 * math.cos(math.tau * i / g), 0.44 * math.sin(math.tau * i / g), 0.80 - 0.02 * (i % 2))) for i in range(g)]
t2 = bm.verts.new((0, 0, 0.985)); b2 = [bm.verts.new((0.44 * math.cos(math.tau * i / g), 0.44 * math.sin(math.tau * i / g), 0.785 - 0.02 * (i % 2))) for i in range(g)]
for i in range(g):
    q = (i + 1) % g; f = bm.faces.new((b0[i], b0[q], top)); f.material_index = (i // 2) % 2; f = bm.faces.new((b2[q], b2[i], t2)); f.material_index = (i // 2) % 2; f = bm.faces.new((b0[q], b0[i], b2[i], b2[q])); f.material_index = (i // 2) % 2
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = mesh_obj("cg_sombrinha", bm, [M_O, M_Y], C); o.data.transform(T)
o = sphere("cg_sombrinha_ponta", (0, 0, 1.03), 0.035, M_R, C, 2); o.data.transform(T)
# gotas de gelado
pe = []
for k in range(22):
    a, z = rnd.uniform(0, math.tau), rnd.uniform(0.25, 1.05); u = z / 1.30; r = 0.64 * math.sqrt(1 - ((u - 0.46) / 0.58) ** 2) * (1 + 0.035 * math.cos(3 * a) * math.sin(math.pi * u)); s = rnd.uniform(0.014, 0.028)
    pe.append(sphere(f"_g{k}", (r * math.cos(a), r * math.sin(a), z), s, M_G, C, 2, (1, 1, 1.4)))
join(pe, "cg_gotas")
fim("Props/Personagem", "Coco verde gelado com canudo listrado e sombrinha de papel, para segurar na mão.", ("prop", "praia", "coco", "bebida"))
