"""CIDADE CHUVA & SOL (cenario reutilizavel): cidade urbana contemporanea partida ao meio no eixo x=0.
- Lado da Chuva (x < 0): asfalto escuro molhado, calhas de drenagem, pocas, grama umida, casas/arvores/postes/carros da biblioteca.
- Lado do Sol (x > 0): asfalto seco empoeirado, terra rachada e grama seca, chafariz seco, quiosque de venda de agua
  com face `ccs_placa_quiosque_face` (UV 0..1), casas/arvores/postes/carros da biblioteca.
- Fronteira (x = 0): faixa luminosa `ccs_linha_fronteira`, muro baixo com postes eletricos (vao central y -14..14),
  placa da regra `ccs_placa_regra_face` (UV 0..1) em (6.5, -16), vaga `torre_slot` em (0, 58, 0) para a `torre_clima`.
- Colinas 360 graus fechando o horizonte (verdes/umidas em x<0, secas/rochosas em x>0).
Uso: blender -b --factory-startup --python scripts/modelos/cidade_chuva_sol.py"""
import os, math, random
from mathutils import Vector

NOME, NOME_COLECAO = "cidade_chuva_sol", "CENARIO_CIDADE_CHUVA_SOL"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

# Materiais PBR fotograficos distintos para Chuva (x<0) vs Sol (x>0)
M_ASF_CHUVA = mat_foto("ccs_asfalto_chuva", "asphalt_02", rough=0.30, tint=(0.40, 0.46, 0.58), normal=0.7, spec=0.65)
M_ASF_SOL   = mat_foto("ccs_asfalto_sol",   "asphalt_02", rough=0.90, tint=(0.82, 0.75, 0.64), normal=0.8, spec=0.25)
M_CALC_CHUVA = mat_foto("ccs_calc_chuva", "concrete_pavement", rough=0.42, tint=(0.55, 0.60, 0.68), normal=0.7)
M_CALC_SOL   = mat_foto("ccs_calc_sol",   "concrete_pavement", rough=0.88, tint=(0.95, 0.88, 0.76), normal=0.8)
M_GRAMA_CHUVA = mat_foto("ccs_grama_chuva", "grass_ground", rough=0.58, tint=(0.48, 0.68, 0.56), normal=0.8)
M_TERRA_SOL   = mat_foto("ccs_terra_sol",   "mud_cracked_dry_03", rough=0.92, tint=(1.05, 0.88, 0.66), normal=1.0)
M_GRAMA_SECA  = mat_foto("ccs_grama_seca",  "withered_grass", rough=0.92, tint=(1.05, 0.90, 0.62), normal=0.9)
M_PRACA = mat_foto("ccs_praca", "interlocking_concrete_pavers", rough=0.75, tint=(0.78, 0.78, 0.80), normal=0.8)
M_MURO = mat_foto("ccs_muro", "concrete", rough=0.84, tint=(0.54, 0.56, 0.60), normal=0.9)
M_TIJ = mat_foto("ccs_tijolo", "red_brick", rough=0.85, tint=(0.92, 0.84, 0.74), normal=0.9)
M_MAD = mat_foto("ccs_madeira", "wood_planks", rough=0.78, tint=(0.88, 0.74, 0.56), normal=0.8)
M_MAD_ESC = mat_foto("ccs_madeira_esc", "dark_wooden_planks", rough=0.80, tint=(0.65, 0.58, 0.52), normal=0.8)
M_MORRO_CHUVA = mat_foto("ccs_morro_chuva", "aerial_grass_rock", rough=0.80, tint=(0.45, 0.58, 0.55), normal=0.9)
M_MORRO_SOL   = mat_foto("ccs_morro_sol",   "rock_boulder_dry", rough=0.92, tint=(1.05, 0.84, 0.62), normal=1.0)

M_LINHA = mat_flat("ccs_linha_mat", (0.28, 0.82, 1.0), rough=0.25, emit=(0.35, 0.85, 1.0), emit_str=1.8)
M_FAIXA_BR = mat_flat("ccs_faixa_br", (0.82, 0.82, 0.80), rough=0.75)
M_FAIXA_AM = mat_flat("ccs_faixa_am", (0.86, 0.66, 0.12), rough=0.72)
M_ACO = mat_flat("ccs_aco", (0.22, 0.25, 0.30), rough=0.46, metal=0.65)
M_ISOLADOR = mat_flat("ccs_isolador_luz", (0.25, 0.82, 1.0), rough=0.2, emit=(0.30, 0.85, 1.0), emit_str=2.0)
M_POCA = mat_flat("ccs_poca", (0.14, 0.24, 0.36), rough=0.08, spec=0.9)
M_TOLDO_A = mat_flat("ccs_toldo_a", (0.84, 0.56, 0.10), rough=0.65)
M_TOLDO_B = mat_flat("ccs_toldo_b", (0.88, 0.84, 0.74), rough=0.65)
M_PLACA_FACE = mat_flat("ccs_placa_face_mat", (0.88, 0.84, 0.76), rough=0.65)
M_QUIOSQUE_FACE = mat_flat("ccs_quiosque_face_mat", (0.90, 0.82, 0.60), rough=0.65)
M_BARRIL = mat_flat("ccs_barril", (0.16, 0.44, 0.74), rough=0.45)


def bx(name, mn, mx, mat, bev=0.05, uv=None):
    o = box(name, mn, mx, mat, C, bev=bev, seg=2)
    if uv: uv_caixa(o, uv)
    return o


# =========================================================================
# 1. CHAO DIVIDIDO (x < 0 CHUVA | x > 0 SOL)
# =========================================================================
# Terreno base amplo (-280..280)
bx("ccs_terreno_chuva", (-280, -240, -2.0), (0.0, 260, 0.0), M_GRAMA_CHUVA, 0, uv=28)
bx("ccs_terreno_sol",   (0.0, -240, -2.0), (280, 260, 0.0), M_TERRA_SOL, 0, uv=28)

# Manchas de grama seca no lado do sol
for idx, (gx0, gy0, gx1, gy1) in enumerate(((16, -65, 68, -22), (24, 18, 95, 58), (55, -20, 130, 30))):
    bx(f"ccs_grama_seca_{idx}", (gx0, gy0, -0.02), (gx1, gy1, 0.05), M_GRAMA_SECA, 0, uv=18)

# Avenida principal transversal (ao longo de X, y = -16..16) partida em x=0
bx("ccs_rua_x_chuva", (-220, -16, 0.0), (0.0, 16, 0.12), M_ASF_CHUVA, 0, uv=16)
bx("ccs_rua_x_sol",   (0.0, -16, 0.0), (220, 16, 0.12), M_ASF_SOL, 0, uv=16)

# Avenida da fronteira (ao longo de Y, x = -14..14, de y = -180 a 180)
bx("ccs_rua_y_chuva", (-14, -180, 0.0), (0.0, 180, 0.14), M_ASF_CHUVA, 0, uv=16)
bx("ccs_rua_y_sol",   (0.0, -180, 0.0), (14, 180, 0.14), M_ASF_SOL, 0, uv=16)

# Calcadas dos 4 quadrantes (topo z = 0.55)
for qn, x0, x1, y0, y1, mc in (
    ("so", -160, -14, -140, -16, M_CALC_CHUVA),
    ("no", -160, -14,   16, 140, M_CALC_CHUVA),
    ("se",   14, 160, -140, -16, M_CALC_SOL),
    ("ne",   14, 160,   16, 140, M_CALC_SOL),
):
    # Faixa de calcada de 9 unidades ao longo das duas ruas
    bx(f"ccs_calc_y_{qn}", (x1 - 9 if x1 < 0 else x0, y0, 0.0), (x1 if x1 < 0 else x0 + 9, y1, 0.55), mc, 0.04, uv=10)
    bx(f"ccs_calc_x_{qn}", (x0, y1 - 9 if y1 < 0 else y0, 0.0), (x1, y1 if y1 < 0 else y0 + 9, 0.55), mc, 0.04, uv=10)

# Base/praca limpa para a Torre do Clima em (0, 58, 0)
bx("ccs_torre_praca", (-22, 36, 0.0), (22, 80, 0.32), M_PRACA, 0.06, uv=10)

# Faixas tracejadas nas ruas (X)
faixas = []
for fx in range(-150, 155, 14):
    if abs(fx) < 18: continue
    faixas.append(bx(f"ccs_fx_{fx}", (fx - 3.5, -0.4, 0.12), (fx + 3.5, 0.4, 0.17), M_FAIXA_AM, 0))
join(faixas, "ccs_faixas_rua")

# Calha de drenagem + pocas brilhantes no lado da Chuva (x < 0)
bx("ccs_canal_chuva", (-14.2, -120, 0.05), (-12.4, 120, 0.22), M_ACO, 0.02)
pocas = []
for idx, (px, py, rx, ry) in enumerate((
    (-6.5, -6.0, 3.8, 2.4), (-9.2, 5.5, 4.2, 2.8), (-22, -4, 5.0, 3.2),
    (-18, 9, 4.0, 2.5), (-7.5, 22, 3.5, 4.2), (-32, 3, 5.5, 3.0),
    (-8.0, -24, 3.6, 4.5), (-44, -7, 6.0, 3.5),
)):
    pocas.append(rodar(oval(f"ccs_poca_{idx}", rx, ry, 0.14, 0.17, M_POCA, n=24, bev=0), rz=idx * 0.6, loc=(px, py, 0)))
join(pocas, "ccs_pocas_chuva")

# =========================================================================
# 2. FRONTEIRA ENERGIZADA (x = 0) + PLACA DA REGRA
# =========================================================================
# Faixa luminosa no chao cortando toda a cidade
bx("ccs_linha_fronteira", (-0.65, -180, 0.12), (0.65, 180, 0.24), M_LINHA, 0.02)

# Muro baixo + postes eletricos ao longo de x=0 (deixa vao central de passagem y=-12..12 para a cena do choque e multidões!)
muros = []
for y0, y1 in ((-140, -12), (12, 38), (78, 160)):
    muros.append(bx(f"ccs_muro_base_{y0}", (-0.75, y0, 0.15), (0.75, y1, 2.4), M_MURO, 0.06, uv=8))
    muros.append(bx(f"ccs_muro_faixa_{y0}", (-0.82, y0, 1.9), (0.82, y1, 2.35), M_FAIXA_AM, 0.02))
join(muros, "ccs_muro_fronteira")

# Postes eletricos ao longo da fronteira (inclusive nos limites do vao central y=-12 e y=+12!)
for py in (-90, -64, -38, -12, 12, 36, 82, 110):
    bx(f"ccs_poste_elet_{py}", (-0.65, py - 0.65, 0.15), (0.65, py + 0.65, 10.5), M_ACO, 0.05)
    cyl(f"ccs_isolador_{py}", 0, py, 10.4, 12.2, 0.55, mat=M_ISOLADOR, c=C, seg=14)
    # Aneis de cobre no poste
    for az in (5.0, 7.6, 9.8):
        cyl(f"ccs_elet_anel_{py}_{az}", 0, py, az - 0.15, az + 0.15, 0.85, mat=M_FAIXA_AM, c=C, seg=14)

# Placa da regra em (6.2, -17.5, 0), frente para -Y (visivel no inicio!)
PR_X, PR_Y = 6.2, -17.5
bx("ccs_placa_poste_e", (PR_X - 3.2, PR_Y - 0.25, 0.0), (PR_X - 2.6, PR_Y + 0.25, 8.6), M_ACO, 0.04)
bx("ccs_placa_poste_d", (PR_X + 2.6, PR_Y - 0.25, 0.0), (PR_X + 3.2, PR_Y + 0.25, 8.6), M_ACO, 0.04)
bx("ccs_placa_moldura", (PR_X - 4.1, PR_Y - 0.32, 3.8), (PR_X + 4.1, PR_Y + 0.32, 8.4), M_MAD_ESC, 0.06, uv=6)
# Face UV 0..1 voltada para -Y (texto pintado no three.js!)
pf = bx("ccs_placa_regra_face", (PR_X - 3.8, PR_Y - 0.38, 4.1), (PR_X + 3.8, PR_Y - 0.30, 8.1), M_PLACA_FACE, 0)
uv_caixa01(pf, "xz", flip=False)

# =========================================================================
# 3. QUIOSQUE DE VENDA DE AGUA ("AGUA = OURO") NO LADO DO SOL (22, -24)
# =========================================================================
QX, QY = 23.0, -25.0
# Piso do quiosque
bx("ccs_quiosque_piso", (QX - 7.0, QY - 4.5, 0.50), (QX + 7.0, QY + 4.5, 0.90), M_MAD, 0.05, uv=6)
# Balcao frontal (virado para +Y, para a avenida principal!)
bx("ccs_quiosque_balcao", (QX - 6.2, QY + 2.2, 0.90), (QX + 6.2, QY + 4.0, 3.45), M_TIJ, 0.06, uv=6)
bx("ccs_quiosque_tampo",  (QX - 6.6, QY + 1.9, 3.40), (QX + 6.6, QY + 4.3, 3.80), M_MAD, 0.05, uv=6)
# Parede de fundo + 4 pilares
bx("ccs_quiosque_fundo", (QX - 6.4, QY - 4.2, 0.90), (QX + 6.4, QY - 3.2, 8.8), M_TIJ, 0.06, uv=8)
for sx in (-6.2, 6.2):
    for sy in (-3.6, 3.6):
        bx(f"ccs_qp_{sx}_{sy}", (QX + sx - 0.35, QY + sy - 0.35, 0.90), (QX + sx + 0.35, QY + sy + 0.35, 9.2), M_MAD_ESC, 0.04, uv=6)
# Toldo listrado em 6 faixas alternadas
for i in range(6):
    x0 = QX - 7.2 + i * 2.4
    mt = M_TOLDO_A if i % 2 == 0 else M_TOLDO_B
    o = bx(f"ccs_toldo_{i}", (x0, QY - 4.8, 8.9), (x0 + 2.4, QY + 5.2, 9.45), mt, 0.03)
    o.rotation_euler = (math.radians(-6), 0, 0)
# Letreiro do quiosque (face UV 0..1 voltada para +Y, para a rua!)
bx("ccs_quiosque_placa_mold", (QX - 5.2, QY + 3.8, 9.3), (QX + 5.2, QY + 4.4, 12.2), M_MAD_ESC, 0.05)
qf = bx("ccs_placa_quiosque_face", (QX - 4.8, QY + 4.38, 9.6), (QX + 4.8, QY + 4.46, 11.9), M_QUIOSQUE_FACE, 0)
uv_caixa01(qf, "xz", flip=True)
# Barris de agua atras do balcao (tesouro do prefeito!)
for idx, (bx_, by_) in enumerate(((-4.2, -1.8), (-1.4, -2.0), (1.4, -1.8), (4.2, -2.0))):
    cyl(f"ccs_barril_{idx}", QX + bx_, QY + by_, 0.90, 4.1, 1.15, mat=M_BARRIL, c=C, seg=18)

# Chafariz seco no lado do Sol (32, 28) — reforca a seca!
cyl("ccs_chafariz_bacia", 32, 28, 0.55, 2.2, 5.2, mat=M_MURO, c=C, seg=24)
cyl("ccs_chafariz_centro", 32, 28, 0.55, 6.2, 1.2, mat=M_MURO, c=C, seg=18)
cyl("ccs_chafariz_topo", 32, 28, 5.8, 6.6, 2.6, mat=M_MURO, c=C, seg=20)
bx("ccs_chafariz_terra", (27.5, 23.5, 1.4), (36.5, 32.5, 1.9), M_TERRA_SOL, 0.05, uv=6)

# =========================================================================
# 4. REAPROVEITAR CASAS, ARVORES, POSTES, BANCOS E CARROS DA BIBLIOTECA
# =========================================================================
ESCOLA_BLEND = os.path.join(ROOT, "biblioteca", "escola.blend")
want_cols = [f"casa_{i}" for i in range(8)] + ["arvore_a", "arvore_b", "arvore_c", "arvore_d", "arbusto", "poste", "banco"] + [f"carro{i}" for i in range(5)]
loaded = {}
with bpy.data.libraries.load(ESCOLA_BLEND, link=False) as (data_from, data_to):
    data_to.collections = [c for c in want_cols if c in data_from.collections]

SRC = bpy.data.collections.new("CCS_PROPS_SRC")
for col in data_to.collections:
    if col:
        loaded[col.name] = col
print("[cidade] colecoes reaproveitadas de escola.blend:", sorted(loaded.keys()))


def instanciar(col_name, inst_name, loc, rz=0.0, scale=1.0):
    col = loaded.get(col_name)
    if not col:
        return None
    from mathutils import Matrix
    meshes = [o for o in col.all_objects if o.type == "MESH"]
    if not meshes:
        return None
    # Centraliza a colecao na origem local (cx, cy, min_z) antes de posicionar!
    pts = [o.matrix_world @ Vector(co) for o in meshes for co in o.bound_box]
    cx = 0.5 * (min(p.x for p in pts) + max(p.x for p in pts))
    cy = 0.5 * (min(p.y for p in pts) + max(p.y for p in pts))
    mz = min(p.z for p in pts)
    T_center = Matrix.Translation(Vector((-cx, -cy, -mz)))
    M = Matrix.Translation(Vector(loc)) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Scale(scale, 4) @ T_center
    objs = []
    for o in meshes:
        no = o.copy()
        no.data = o.data
        C.objects.link(no)
        no.matrix_world = M @ o.matrix_world
        no.name = f"{inst_name}_{o.name}"
        objs.append(no)
    return objs


rnd = random.Random(42)

# Casas nos 2 lados da cidade (garantindo |x| >= 44 e |y| >= 44 para avenidas 100% livres!)
casas_chuva = [
    (-48, -46, 0), (-82, -46, 0), (-116, -46, 0),
    (-48,  46, math.pi), (-82,  46, math.pi), (-116,  46, math.pi),
    (-48,  92, math.pi/2), (-48, 128, math.pi/2),
    (-48, -92, math.pi/2), (-88, -92, 0),
    (-88,  94, math.pi), (-126, 94, math.pi),
]
for i, (cx, cy, rz) in enumerate(casas_chuva):
    instanciar(f"casa_{i % 8}", f"ccs_casa_c_{i}", (cx, cy, 0.55), rz=rz, scale=1.0)

casas_sol = [
    (60, -46, 0), (94, -46, 0), (128, -46, 0),
    (58,  46, math.pi), (92,  46, math.pi), (126,  46, math.pi),
    (50,  92, -math.pi/2), (50, 128, -math.pi/2),
    (52, -92, -math.pi/2), (92, -92, 0),
    (92,  94, math.pi), (130, 94, math.pi),
]
for i, (cx, cy, rz) in enumerate(casas_sol):
    instanciar(f"casa_{(i + 3) % 8}", f"ccs_casa_s_{i}", (cx, cy, 0.55), rz=rz, scale=1.0)

# Postes de iluminacao nas calcadas dos dois lados (fora da linha de visao central!)
for px in (-28, -60, -96, 28, 60, 96):
    instanciar("poste", f"ccs_poste_n_{px}", (px,  19.0, 0.55), rz=math.pi)
    instanciar("poste", f"ccs_poste_s_{px}", (px, -19.0, 0.55), rz=0)
for py in (-56, -30, 30, 96):
    instanciar("poste", f"ccs_poste_yc_{py}", (-17.5, py, 0.55), rz=-math.pi/2)
    instanciar("poste", f"ccs_poste_ys_{py}", ( 17.5, py, 0.55), rz= math.pi/2)

# Bancos nas calcadas
for bx_, by_, rz in ((-22, 23, math.pi), (-22, -23, 0), (22, 23, math.pi), (44, -22, 0)):
    instanciar("banco", f"ccs_banco_{bx_}_{by_}", (bx_, by_, 0.55), rz=rz)

# Carros estacionados (fora do palco central!)
carros = [
    (-38, -10.5, 0, "carro1"), (-72, 10.5, math.pi, "carro3"),
    (42, -10.5, math.pi, "carro0"), (76, 10.5, 0, "carro2"),
    (22, 34, -math.pi/2, "carro3"), (-30, 62, math.pi/2, "carro4"),
]
for idx, (cx, cy, rz, cname) in enumerate(carros):
    instanciar(cname, f"ccs_carro_{idx}", (cx, cy, 0.14), rz=rz)

# Arvores espalhadas nos quintais e fundo (mantendo ruas e praca central 100% livres!)
arv_nomes = ["arvore_a", "arvore_b", "arvore_c", "arvore_d"]
for i in range(52):
    side = -1 if i % 2 == 0 else 1
    ax = side * rnd.uniform(32, 175)
    ay = rnd.uniform(-145, 165)
    if abs(ay) < 30: continue
    if abs(ax) < 34 and 22 < ay < 95: continue
    if 10 < ax < 42 and -42 < ay < -12: continue
    if abs(ay) < 62 and 34 < abs(ax) < 142: continue
    instanciar(arv_nomes[i % 4], f"ccs_arv_{i}", (ax, ay, 0.0), rz=rnd.uniform(0, math.tau), scale=rnd.uniform(0.85, 1.25))

# Remove colecoes/objetos temporarios carregados de escola.blend que nao pertencem a C!
for col in list(loaded.values()):
    for o in list(col.objects):
        if o.name not in C.objects:
            bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(col)
bpy.data.collections.remove(SRC)

# =========================================================================
# 5. COLINAS 360 GRAUS FECHANDO O HORIZONTE (CHUVA vs SOL)
# =========================================================================
def anel_colinas(name, ang0, ang1, mat, seed):
    bm = bmesh.new()
    nr, na = 5, 32
    raios = [195, 250, 330, 420, 520]
    rings = []
    for ri, r in enumerate(raios):
        ring = []
        for ai in range(na + 1):
            a = ang0 + (ang1 - ang0) * ai / na
            x, y = r * math.cos(a), r * math.sin(a)
            if ri == 0:
                z = -2.0
            else:
                h = (ri / (nr - 1)) * 68.0
                n = ruido(Vector((x * 0.008, y * 0.008, seed)), 1.0, 3, seed)
                z = max(-1.0, h * (0.65 + 0.55 * abs(n)))
            ring.append(bm.verts.new((x, y, z)))
        rings.append(ring)
    for ri in range(nr - 1):
        for ai in range(na):
            bm.faces.new((rings[ri][ai], rings[ri][ai + 1], rings[ri + 1][ai + 1], rings[ri + 1][ai]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm, mat, C, smooth=True)
    uv_caixa(o, 65)
    return o

# x < 0: angulos pi/2 .. 3*pi/2 (Chuva) | x > 0: -pi/2 .. pi/2 (Sol)
anel_colinas("ccs_colinas_chuva", math.pi / 2, 3 * math.pi / 2, M_MORRO_CHUVA, 1.7)
anel_colinas("ccs_colinas_sol", -math.pi / 2, math.pi / 2, M_MORRO_SOL, 4.3)

# Empty indicando a vaga exata da Torre do Clima
slot = bpy.data.objects.new("torre_slot", None)
slot.location = (0, 58, 0)
C.objects.link(slot)

# =========================================================================
# CAMERAS DE REVISAO
# =========================================================================
CC = coll("CAM_CIDADE_CHUVA_SOL")
def add_cam(name, loc, alvo, fov=60):
    cd = bpy.data.cameras.new(name); cd.angle = math.radians(fov)
    co = bpy.data.objects.new(name, cd); CC.objects.link(co)
    co.location = Vector(loc)
    co.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()

add_cam("cam_ccs_aereo", (0, -110, 68), (0, 35, 8), 58)
add_cam("cam_ccs_fronteira", (3, -34, 7.5), (0, 40, 12), 62)
add_cam("cam_ccs_quiosque", (8, -6, 6.5), (23, -25, 5.0), 58)
add_cam("cam_ccs_placa", (6.2, -32, 6.2), (6.2, -17.5, 6.0), 50)

fim("Cenarios", "Cidade dividida ao meio (Chuva x<0, Sol x>0) com fronteira energizada, placa da regra, quiosque de agua, casas/arvores da biblioteca e colinas 360.", ("cenario", "cidade", "chuva", "sol", "fronteira"))
