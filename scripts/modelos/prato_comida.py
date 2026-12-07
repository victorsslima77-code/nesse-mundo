"""PRATO DE COMIDA + CACO DE VIDRO (episódio 'O Pior Anjo da Guarda'): prato fundo fosco off-white (#cfc8bc, sem
estourar na luz), comida quente (macarrão/sopa com almôndegas e legumes), colher metálica, copo fosco translúcido
e peça separada pc_caco_vidro (estilhaço brilhante enfiado na comida, visível no flashback do diário).
Origem no centro da base do prato (z = 0)."""
import os
NOME, NOME_COLECAO = "prato_comida", "PROP_PRATO_COMIDA"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

# Louca fosca off-white (#cfc8bc, roughness 0.62, conforme Biblia de estilo)
M_LOUCA = mat_flat("pc_louca", (0.81, 0.78, 0.74), rough=0.62)
M_LOUCA_BORDA = mat_flat("pc_louca_borda", (0.24, 0.48, 0.74), rough=0.58)
M_MOLHO = mat_flat("pc_molho", (0.82, 0.26, 0.12), rough=0.42)
M_MASSA = mat_flat("pc_massa", (0.94, 0.78, 0.34), rough=0.58)
M_CARNE = mat_flat("pc_carne", (0.44, 0.22, 0.12), rough=0.65)
M_VERDE = mat_flat("pc_verde", (0.22, 0.56, 0.20), rough=0.62)
M_METAL = mat_flat("pc_colher_mat", (0.76, 0.78, 0.82), rough=0.32, metal=0.82)
M_COPO = mat_flat("pc_copo_mat", (0.76, 0.88, 0.94), rough=0.14, alpha=0.30)
M_SUCO = mat_flat("pc_suco", (0.96, 0.58, 0.10), rough=0.35)
M_CACO = mat_flat("pc_caco_mat", (0.78, 0.95, 1.0), rough=0.06, alpha=0.62, emit=(0.65, 0.92, 1.0), emit_str=0.85)

# 1. Prato fundo (base + parede externa + aba com friso azul)
p1 = cyl("pc_prato_base", 0, 0, 0.0, 0.14, 0.82, 1.15, M_LOUCA, C, seg=28)
p2 = cyl("pc_prato_borda", 0, 0, 0.14, 0.34, 1.15, 1.38, M_LOUCA, C, seg=28)
pts_fr = [(1.36 * math.cos(a), 1.36 * math.sin(a), 0.34) for a in [math.tau * i / 32 for i in range(33)]]
p3 = tube("pc_prato_friso", pts_fr, 0.035, M_LOUCA_BORDA, C, res=2)
join([p1, p2, p3], "pc_prato")

# 2. Comida dentro do prato (base de molho + montinho de massa + almondegas + legumes)
com_parts = [cyl("pc_molho_base", 0, 0, 0.16, 0.28, 0.98, 1.08, M_MOLHO, C, seg=24)]
for k in range(10):
    a = k * 0.628
    r = 0.28 + (k % 3) * 0.22
    pts_m = [(r * math.cos(a + t * 0.7), r * math.sin(a + t * 0.7), 0.30 + 0.12 * math.sin(t * 2.2)) for t in [0.0, 0.5, 1.0, 1.5, 2.0]]
    com_parts.append(tube(f"pc_massa_{k}", pts_m, 0.055, M_MASSA, C, res=2))
for k, (mx, my, mz) in enumerate([(-0.36, 0.20, 0.42), (0.34, 0.24, 0.44), (0.04, -0.32, 0.43), (-0.18, 0.02, 0.48)]):
    com_parts.append(sphere(f"pc_alm_{k}", (mx, my, mz), 0.18, M_CARNE, C, sub=2))
for k, (vx, vy) in enumerate([(-0.52, -0.22), (0.48, -0.18), (0.12, 0.48), (-0.08, -0.08)]):
    com_parts.append(sphere(f"pc_erd_{k}", (vx, vy, 0.36), 0.075, M_VERDE, C, sub=2))
join(com_parts, "pc_comida")

# 3. Colher metalica ao lado do prato (+X)
c_cab = bloco("pc_col_cabo", (1.62, -0.78, 0.02), (1.76, 0.32, 0.09), M_METAL, 0.02)
c_con = sphere("pc_col_concha", (1.69, 0.56, 0.07), 0.24, M_METAL, C, sub=2, scale=(0.75, 1.25, 0.25))
join([c_cab, c_con], "pc_colher")

# 4. Copo de suco ao lado (-X, +Y)
cp1 = cyl("pc_copo_vidro", -1.65, 0.95, 0.0, 1.08, 0.36, 0.44, M_COPO, C, seg=20)
cp2 = cyl("pc_copo_suco", -1.65, 0.95, 0.06, 0.78, 0.32, 0.38, M_SUCO, C, seg=20)
join([cp1, cp2], "pc_copo")

# 5. CACO DE VIDRO SEPARADO (visivel no flashback do diario!)
bm = bmesh.new()
vs = [
    bm.verts.new((-0.24, -0.02, 0.26)), bm.verts.new((0.26, -0.02, 0.30)),
    bm.verts.new((0.06, -0.02, 0.92)), bm.verts.new((-0.14, -0.02, 0.62)),
    bm.verts.new((-0.24, 0.04, 0.26)), bm.verts.new((0.26, 0.04, 0.30)),
    bm.verts.new((0.06, 0.04, 0.92)), bm.verts.new((-0.14, 0.04, 0.62)),
]
bm.faces.new((vs[0], vs[1], vs[2], vs[3]))
bm.faces.new((vs[7], vs[6], vs[5], vs[4]))
for i in range(4):
    j = (i + 1) % 4
    bm.faces.new((vs[i], vs[j], vs[4 + j], vs[4 + i]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
caco = mesh_obj("pc_caco_vidro", bm, M_CACO, C, smooth=False)
caco.location = (0.08, 0.04, 0.02)
caco.rotation_euler = (0.18, -0.22, 0.35)

fim(
    "Props/Personagem",
    "Conjunto de almoco: prato fundo fosco off-white com macarrao/almondegas, colher, copo de suco e peca separada pc_caco_vidro para o flashback. Origem no centro da base do prato.",
    ("prato", "comida", "almoco", "caco_vidro", "prop"),
)
