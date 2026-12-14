"""ITENS DO SUBMARINO (props, cor chapada):
- `bone_amarelo` (boné do Tobias): JÁ NAS COORDENADAS DO AVATAR R6 (na origem veste a cabeça; prenda ao osso `cabeca`).
  Copa amarela em gomos, botão no topo, aba para −Y acima dos olhos (z ≥ 5,14), fecho atrás. Na mão: solte e posicione.
- `barata` em (4, 0, 0): corpo marrom brilhante ~0,5 de comprimento (cabeça para −Y), 6 patas, antenas. Para o enxame use
  InstancedMesh (milhares) com escala 0,8–1,3 e giro aleatório.
- `racao_tigela` em (8, 0, 0): tigela de lata amassada com a ração marrom em pelotas + colher.
- `banquete` em (16, 0, 0): bolo de dois andares com cobertura e cerejas no prato alto, frango assado dourado na travessa,
  fruteira, jarra de suco e taças. Monta a mesa dos ricos (use sobre a toalha das mesas do `submarino_interior`).
Uso: blender -b --factory-startup --python scripts/modelos/itens_submarino.py"""
NOME, NOME_COLECAO = "itens_submarino", "PROP_ITENS_SUBMARINO"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
from mathutils import Matrix
def torno(name, prof, mat, steps=48, x=0, y=0, z=0):
    bm = bmesh.new(); vs = [bm.verts.new((r, 0, zz)) for r, zz in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(x, y, z)); return mesh_obj(name, bm, mat, C, smooth=True)
M_AMARELO = mat_flat("is_bone_amarelo", (0.98, 0.78, 0.08), rough=0.6)
M_AMARELO_ESC = mat_flat("is_bone_amarelo_escuro", (0.85, 0.58, 0.05), rough=0.6)
M_BARATA = mat_flat("is_barata", (0.32, 0.15, 0.05), rough=0.25, coat=0.6)
M_BARATA_ESC = mat_flat("is_barata_escura", (0.12, 0.06, 0.03), rough=0.35)
M_LATA = mat_flat("is_lata", (0.55, 0.56, 0.58), rough=0.4, metal=0.8)
M_RACAO = mat_flat("is_racao", (0.36, 0.23, 0.12), rough=0.8)
M_BOLO = mat_flat("is_bolo_massa", (0.85, 0.62, 0.35), rough=0.7)
M_COBERTURA = mat_flat("is_cobertura", (0.98, 0.86, 0.9), rough=0.4)
M_CEREJA = mat_flat("is_cereja", (0.75, 0.05, 0.08), rough=0.2, coat=0.6)
M_FRANGO = mat_flat("is_frango", (0.78, 0.42, 0.12), rough=0.35, coat=0.4)
M_PRATO = mat_flat("is_prato", (0.81, 0.78, 0.74), rough=0.62, spec=0.45)
M_PRATA = mat_flat("is_prata", (0.75, 0.76, 0.78), rough=0.3, metal=0.9)
M_FRUTA = [mat_flat(f"is_fruta_{k}", c, rough=0.4) for k, c in enumerate(((0.85, 0.12, 0.1), (0.95, 0.7, 0.1), (0.35, 0.6, 0.15), (0.45, 0.15, 0.45)))]
M_SUCO = mat_flat("is_suco", (0.95, 0.5, 0.08), rough=0.2, alpha=0.85)
M_VIDRO = mat_flat("is_vidro", (0.8, 0.9, 0.95), rough=0.05, alpha=0.25)
# ---- boné (coordenadas da cabeça do avatar: CAB_Z0 4,06, raio 0,74) ----
Z0 = 5.14
copa = [(0.0, Z0 + 0.58), (0.28, Z0 + 0.56), (0.55, Z0 + 0.47), (0.74, Z0 + 0.3), (0.82, Z0 + 0.08), (0.82, Z0 - 0.02), (0.0, Z0 - 0.02)]
b = [torno("bone_copa", copa, M_AMARELO, 48)]
for k in range(6):   # costuras dos gomos
    a = math.tau * k / 6
    pts = [(0.0, 0.0, Z0 + 0.6)] + [((r + 0.012) * math.cos(a), (r + 0.012) * math.sin(a), zz) for r, zz in copa[1:5]]
    b.append(tube(f"bone_costura_{k}", pts, 0.018, M_AMARELO_ESC, C))
b.append(sphere("bone_botao", (0, 0, Z0 + 0.6), 0.08, M_AMARELO_ESC, C, 2))
aba = poly_prism("bone_aba", [(-0.55, -0.7), (0.55, -0.7), (0.75, -0.95), (0.4, -1.42), (-0.4, -1.42), (-0.75, -0.95)], Z0 - 0.03, Z0 + 0.04, M_AMARELO, C)
aba.data.transform(Matrix.Translation((0, 0, -Z0))); aba.data.transform(Matrix.Rotation(math.radians(-8), 4, "X")); aba.data.transform(Matrix.Translation((0, 0.0, Z0 + 0.02)))
b.append(aba)
b.append(bloco("bone_fecho", (-0.3, 0.74, Z0 + 0.0), (0.3, 0.84, Z0 + 0.14), M_AMARELO_ESC, 0.03))
cv = [o for o in b if o.type != "MESH"]
bn = join([o for o in b if o.type == "MESH"], "bone_amarelo")
for o in cv: o.parent = bn
# ---- barata ----
X = 4.0
br = [sphere("barata_corpo", (X, 0.06, 0.13), 0.16, M_BARATA, C, 3, (1.0, 1.55, 0.45)),
      sphere("barata_pronoto", (X, -0.22, 0.13), 0.13, M_BARATA_ESC, C, 3, (1.1, 0.7, 0.5)),
      sphere("barata_cabeca", (X, -0.33, 0.1), 0.07, M_BARATA_ESC, C, 2)]
for s in (1, -1):
    for k, yy in enumerate((-0.12, 0.02, 0.16)):
        br.append(tube(f"barata_pata_{s}_{k}", [(X + s * 0.1, yy, 0.1), (X + s * 0.25, yy + (k - 1) * 0.08, 0.16), (X + s * 0.36, yy + (k - 1) * 0.16, 0.0)], 0.014, M_BARATA_ESC, C))
    br.append(tube(f"barata_antena_{s}", [(X + s * 0.03, -0.38, 0.12), (X + s * 0.12, -0.55, 0.2), (X + s * 0.25, -0.75, 0.18)], 0.008, M_BARATA_ESC, C))
cv = [o for o in br if o.type != "MESH"]
ba = join([o for o in br if o.type == "MESH"], "barata")
for o in cv: o.parent = ba
# ---- tigela de ração ----
X = 8.0
t = [torno("tigela_lata", [(0.0, 0.0), (0.45, 0.0), (0.6, 0.45), (0.66, 0.5), (0.6, 0.5), (0.54, 0.47), (0.4, 0.06), (0.0, 0.06)], M_LATA, 32, X, 0, 0)]
rnd = random.Random(3)
for k in range(16):
    a = rnd.uniform(0, math.tau); r = rnd.uniform(0, 0.4)
    t.append(bola(f"racao_pelota_{k}", (X + r * math.cos(a), r * math.sin(a), 0.32 + rnd.uniform(0, 0.08)), rnd.uniform(0.1, 0.16), M_RACAO, C, (1, 1, 0.7), 2, 0.3, 2.0, k))
t.append(bloco("racao_colher", (X + 0.1, -0.05, 0.42), (X + 0.9, 0.05, 0.47), M_LATA, 0.02))
t[-1].rotation_euler = (0, math.radians(-20), math.radians(25))
join(t, "racao_tigela")
# ---- banquete ----
X = 16.0
pe = [torno("bolo_prato", [(0, 0), (0.5, 0), (0.15, 0.2), (0.12, 1.0), (1.3, 1.05), (1.3, 1.12), (0, 1.12)], M_PRATA, 40, X - 2.5, 0, 0),
      torno("bolo_andar_1", [(0, 1.12), (1.05, 1.12), (1.08, 1.7), (1.0, 1.78), (0, 1.78)], M_BOLO, 40, X - 2.5, 0, 0),
      torno("bolo_cob_1", [(0, 1.76), (1.03, 1.76), (1.1, 1.72), (1.12, 1.6), (1.07, 1.82), (0, 1.86)], M_COBERTURA, 40, X - 2.5, 0, 0),
      torno("bolo_andar_2", [(0, 1.86), (0.68, 1.86), (0.7, 2.36), (0.64, 2.42), (0, 2.42)], M_BOLO, 40, X - 2.5, 0, 0),
      torno("bolo_cob_2", [(0, 2.4), (0.68, 2.4), (0.74, 2.3), (0.72, 2.45), (0, 2.5)], M_COBERTURA, 40, X - 2.5, 0, 0)]
for k in range(8):
    a = math.tau * k / 8; pe.append(sphere(f"cereja_{k}", (X - 2.5 + 0.85 * math.cos(a), 0.85 * math.sin(a), 1.92), 0.1, M_CEREJA, C, 2))
pe.append(sphere("cereja_topo", (X - 2.5, 0, 2.58), 0.12, M_CEREJA, C, 2))
join(pe, "bolo")
fr = [torno("travessa", [(0, 0), (1.2, 0), (1.5, 0.12), (1.55, 0.16), (0, 0.06)], M_PRATA, 40, X + 0.5, 0, 0)]
fr[0].scale = (1.0, 0.7, 1.0)
fr.append(sphere("frango_corpo", (X + 0.5, 0, 0.5), 0.55, M_FRANGO, C, 3, (1.0, 1.3, 0.75)))
for s in (1, -1):
    fr.append(sphere(f"frango_coxa_{s}", (X + 0.5 + s * 0.48, -0.35, 0.45), 0.28, M_FRANGO, C, 3, (1, 1.4, 0.8)))
    fr.append(cyl(f"frango_osso_{s}", X + 0.5 + s * 0.55, -0.8, 0.45, 0.55, 0.06, mat=M_PRATO, c=C, seg=8))
    fr.append(sphere(f"frango_asa_{s}", (X + 0.5 + s * 0.55, 0.35, 0.5), 0.2, M_FRANGO, C, 2, (1, 1.5, 0.7)))
for k in range(6):
    a = math.tau * k / 6; fr.append(sphere(f"guarnicao_{k}", (X + 0.5 + 1.15 * math.cos(a), 0.8 * math.sin(a), 0.2), 0.15, M_FRUTA[2] if k % 2 else M_FRUTA[0], C, 2))
join(fr, "frango_travessa")
fu = [torno("fruteira", [(0, 0), (0.35, 0), (0.15, 0.3), (0.9, 0.5), (0.95, 0.55), (0, 0.38)], M_PRATA, 32, X + 3.2, 0, 0)]
for k in range(9):
    a = math.tau * k / 9; r = 0.45 if k < 8 else 0
    fu.append(sphere(f"fruta_{k}", (X + 3.2 + r * math.cos(a), r * math.sin(a), 0.75 + (0.25 if k == 8 else 0)), 0.26, M_FRUTA[k % 4], C, 2))
join(fu, "fruteira")
j = [torno("jarra", [(0, 0), (0.4, 0), (0.45, 0.6), (0.32, 1.2), (0.36, 1.4), (0, 1.4)], M_VIDRO, 32, X + 5.0, 0, 0),
     torno("jarra_suco", [(0, 0.04), (0.38, 0.04), (0.42, 0.6), (0.33, 0.95), (0, 0.95)], M_SUCO, 32, X + 5.0, 0, 0)]
join(j, "jarra_suco")
for k in range(2):
    torno(f"taca_{k}", [(0, 0), (0.25, 0), (0.04, 0.08), (0.04, 0.5), (0.22, 0.6), (0.26, 0.95), (0.0, 0.62)], M_VIDRO, 24, X + 6.0 + k * 0.7, 0.3, 0)
cameras = None
fim("Props/Personagem", "Itens do submarino: boné amarelo do Tobias (nas coordenadas do avatar), barata (para enxame), tigela de ração de lata e o banquete (bolo de dois andares, frango assado, fruteira, jarra e taças).",
    ("prop", "submarino", "bone", "barata", "racao", "banquete", "comida"))
