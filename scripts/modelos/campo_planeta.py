"""CAMPO DO PLANETA (episódio do trem): vale verde vivo e detalhado ao redor do `trilho_anel` (R = 160, base do lastro
em z = −3,2) e do `trem_espacial` na revelação ("Cheiro de grama. Lá fora sempre foi o nosso planeta.").
- Faixa plana em r = 138..184 a z = −3,0 para o `anel_lastro` assentar sem degrau nem vegetação atravessando.
- Clareira da revelação (θ = 0, x = 172..225, y = −45..45): tapete denso de flores silvestres e tufos de capim, grande
  carvalho com balanço de corda em (208, 25), cesta de flores, trilha sinuosa de terra, cerca rústica, fardos de feno e
  casinhas de campo com telhado vermelho nas colinas ao fundo.
- Vale interno: lago azul cristalino em (−42, 34) com píer de madeira, barco a remo, vitórias-régias, taboas/juncos e
  pedras nas margens; moinho de vento e celeiro vermelho nas colinas; vilarejo ao longe.
- Bosques densos (~340 árvores frondosas, floridas e pinheiros) e cordilheira verde/rochosa fechando 360° o horizonte.
Origem no centro do anel; z = −3,0 no nível do campo junto ao trilho."""
import os, random
from mathutils import noise as mnoise
NOME, NOME_COLECAO = "campo_planeta", "CENARIO_CAMPO_PLANETA"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())
rnd = random.Random(67)

GT = os.path.join(ROOT, "biblioteca", "gltf", "tex")
TXR = os.path.join(ROOT, "biblioteca", "texturas")

# ---------------- materiais PBR (verde fresco de primavera + detalhes vivos) ----------------
M_GRAMA = mat_tex("cp_grama", os.path.join(GT, "grama_cor.jpg"), rough=0.88, tint=(0.68, 0.96, 0.56))
M_MORRO = mat_pbr("cp_morro", "aerial_grass_rock", tile=28, tint=(0.24, 0.62, 0.22), tint_fac=0.65, sat=1.30, val=1.02, bump=0.8)
M_TRILHA = mat_pbr("cp_trilha", "gravel_road", tile=8, tint=(0.86, 0.74, 0.56), tint_fac=0.55, bump=0.8)
M_ROCHA = mat_pbr("cp_rocha", "rock_face_03", tile=6, tint=(0.46, 0.48, 0.50), tint_fac=0.55, val=0.88, bump=1.0)
M_NEVE = mat_pbr("cp_neve_pico", "snow_02", tile=14, tint=(0.86, 0.92, 0.98), tint_fac=0.35, bump=0.5)
M_TRONCO = mat_pbr("cp_tronco", "bark_brown_01", tile=4, tint=(0.64, 0.46, 0.32), tint_fac=0.45, bump=0.9)
M_MAD = mat_pbr("cp_madeira", "wood_planks", tile=4, tint=(0.76, 0.54, 0.34), tint_fac=0.55)
M_MAD_ESC = mat_pbr("cp_madeira_esc", "dark_wooden_planks", tile=4, tint=(0.56, 0.38, 0.24), tint_fac=0.55)
M_REBOCO = mat_tex("cp_casa_parede", os.path.join(TXR, "reboco", "creme.png"), rough=0.85)
M_REBOCO2 = mat_tex("cp_casa_parede2", os.path.join(TXR, "reboco", "bege.png"), rough=0.85)
M_TELHA = mat_pbr("cp_telha", "red_slate_roof_tiles_01", tile=5, tint=(0.88, 0.32, 0.20), tint_fac=0.60, bump=0.9)
M_PEDRA_M = mat_pbr("cp_pedra_muro", "stone_wall", tile=5, tint=(0.68, 0.66, 0.62), tint_fac=0.4, bump=0.9)
M_FENO = mat_pbr("cp_feno", "thatch_roof_angled", tile=4, tint=(0.98, 0.80, 0.38), tint_fac=0.82, sat=1.2, val=1.5)

M_COPA0 = mat_flat("cp_copa_0", (0.10, 0.36, 0.10), rough=0.84)
M_COPA1 = mat_flat("cp_copa_1", (0.16, 0.48, 0.13), rough=0.82)
M_COPA2 = mat_flat("cp_copa_2", (0.28, 0.58, 0.15), rough=0.80)
M_COPA_FLOR = mat_flat("cp_copa_florida", (0.94, 0.64, 0.74), rough=0.78)
M_PINH = mat_flat("cp_pinheiro", (0.07, 0.28, 0.11), rough=0.85)
M_ARBUSTO = mat_flat("cp_arbusto", (0.13, 0.44, 0.12), rough=0.84)
M_TUFO = mat_flat("cp_capim", (0.18, 0.56, 0.14), rough=0.80)
M_JUNCO = mat_flat("cp_junco", (0.24, 0.48, 0.16), rough=0.82)
M_JUNCO_PONTA = mat_flat("cp_junco_ponta", (0.34, 0.20, 0.10), rough=0.88)
M_LAGO = mat_flat("cp_lago", (0.10, 0.50, 0.76), rough=0.04, coat=0.96)
M_VITORIA = mat_flat("cp_vitoria", (0.16, 0.52, 0.18), rough=0.65)
M_CELEIRO = mat_flat("cp_celeiro", (0.68, 0.14, 0.11), rough=0.65)
M_BRANCO = mat_flat("cp_branco", (0.90, 0.89, 0.85), rough=0.55)
M_JANELA = mat_flat("cp_janela", (0.96, 0.88, 0.64), rough=0.35, emit=(1.0, 0.88, 0.58), emit_str=0.45)
M_BARCO = mat_flat("cp_barco", (0.18, 0.42, 0.68), rough=0.55)
M_CORDA = mat_flat("cp_corda", (0.76, 0.64, 0.42), rough=0.9)
M_CAULE = mat_flat("cp_flor_caule", (0.15, 0.48, 0.13), rough=0.78)
M_MIOLO = mat_flat("cp_flor_miolo", (0.98, 0.78, 0.12), rough=0.50)
M_FLORES = [
    mat_flat("cp_flor_branca", (0.95, 0.94, 0.90), rough=0.55),
    mat_flat("cp_flor_amarela", (0.98, 0.82, 0.12), rough=0.55),
    mat_flat("cp_flor_rosa", (0.95, 0.34, 0.56), rough=0.55),
    mat_flat("cp_flor_lilas", (0.62, 0.44, 0.94), rough=0.55),
    mat_flat("cp_flor_laranja", (0.96, 0.48, 0.14), rough=0.55),
]

R_ANEL = 160.0
Z_BASE = -3.0
LAGO_X, LAGO_Y, LAGO_RX, LAGO_RY = -36.0, 28.0, 46.0, 34.0


def smoothstep(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3.0 - 2.0 * t)


def h_campo(x, y):
    r = math.hypot(x, y)
    # Faixa plana em volta do trilho (r = 138..184) e na clareira da revelação (x 168..226, |y| < 48)
    dist_anel = abs(r - R_ANEL)
    m_anel = smoothstep(22.0, 56.0, dist_anel)
    d_clar = math.hypot((x - 196.0) / 48.0, y / 56.0)
    m_clar = smoothstep(0.65, 1.35, d_clar)
    plano_w = m_anel * m_clar

    n1 = mnoise.noise(Vector((x * 0.0065, y * 0.0065, 1.3)))
    n2 = mnoise.noise(Vector((x * 0.018, y * 0.018, 4.7)))
    z = Z_BASE + (5.8 * n1 + 1.8 * n2) * plano_w

    # Bacia do lago interno
    dl = math.hypot((x - LAGO_X) / LAGO_RX, (y - LAGO_Y) / LAGO_RY)
    if dl < 1.38:
        bacia = 1.0 - smoothstep(0.55, 1.38, dl)
        z = z * (1.0 - bacia) + (Z_BASE - 5.4) * bacia

    # Colinas verdes suaves e montanhas orgânicas ao redor fechando 360° o horizonte
    if r > 225.0:
        ang = math.atan2(y, x)
        cr = 0.72 + 0.28 * math.sin(ang * 5.0 + 0.5) + 0.22 * math.cos(ang * 8.0 - 1.0) + 0.18 * math.sin(ang * 3.0 + 2.1)
        t_col = smoothstep(225.0, 440.0, r)
        t_mon = smoothstep(410.0, 880.0, r)
        nr1 = abs(mnoise.noise(Vector((x * 0.0038, y * 0.0038, 8.2))))
        nr2 = abs(mnoise.noise(Vector((x * 0.011, y * 0.011, 14.5))))
        ridge = 1.0 - abs(mnoise.noise(Vector((x * 0.0048, y * 0.0048, 2.7))))
        z += t_col * (30.0 * cr + 16.0 * nr1) + (t_mon ** 1.3) * (135.0 * cr + 65.0 * ridge * nr1 + 22.0 * nr2)
    return z


def coords_eixo():
    pts = set()
    for v in range(-920, -480, 36): pts.add(v)
    for v in range(-480, -256, 18): pts.add(v)
    for v in range(-256, 257, 8): pts.add(v)
    for v in range(256, 481, 18): pts.add(v)
    for v in range(480, 921, 36): pts.add(v)
    pts.add(-920); pts.add(920)
    return sorted(pts)


# ---------------- terreno principal ----------------
XS = coords_eixo()
YS = coords_eixo()
bm = bmesh.new()
vs = {}
for j, y in enumerate(YS):
    for i, x in enumerate(XS):
        vs[i, j] = bm.verts.new((x, y, h_campo(x, y)))
uv = bm.loops.layers.uv.new("UVMap")
for j in range(len(YS) - 1):
    for i in range(len(XS) - 1):
        f = bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
        cx = (XS[i] + XS[i + 1]) * 0.5; cy = (YS[j] + YS[j + 1]) * 0.5
        r = math.hypot(cx, cy)
        mi = 1 if r > 350.0 else 0
        tam = 38.0 if mi == 1 else 26.0
        f.material_index = mi
        for l in f.loops:
            l[uv].uv = (l.vert.co.x / tam, l.vert.co.y / tam)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
mesh_obj("cp_terreno", bm, [M_GRAMA, M_MORRO], C, smooth=True)

# ---------------- terreno com colinas e cordilheira orgânica contínua ----------------
# (sem cones artificiais: as cristas e montanhas fazem parte da própria malha contínua do terreno)

# ---------------- trilha sinuosa de terra ligando a clareira da revelação até a casinha na colina ----------------
def trilha_fita(nome, pts, largura=5.5):
    bm_t = bmesh.new(); uv_t = bm_t.loops.layers.uv.new("UVMap")
    lefts, rights = [], []
    dist = 0.0; dists = [0.0]
    for k in range(len(pts)):
        p = Vector((pts[k][0], pts[k][1], 0))
        if k > 0: dist += (p - Vector((pts[k - 1][0], pts[k - 1][1], 0))).length; dists.append(dist)
        p_prev = Vector((pts[max(0, k - 1)][0], pts[max(0, k - 1)][1], 0))
        p_next = Vector((pts[min(len(pts) - 1, k + 1)][0], pts[min(len(pts) - 1, k + 1)][1], 0))
        tang = (p_next - p_prev).normalized()
        nor = Vector((-tang.y, tang.x, 0))
        pL = p + nor * (largura * 0.5); pR = p - nor * (largura * 0.5)
        lefts.append(bm_t.verts.new((pL.x, pL.y, h_campo(pL.x, pL.y) + 0.14)))
        rights.append(bm_t.verts.new((pR.x, pR.y, h_campo(pR.x, pR.y) + 0.14)))
    for k in range(len(pts) - 1):
        f = bm_t.faces.new((lefts[k], rights[k], rights[k + 1], lefts[k + 1]))
        uvs_ = [(0, dists[k] / 12.0), (1, dists[k] / 12.0), (1, dists[k + 1] / 12.0), (0, dists[k + 1] / 12.0)]
        for l, uv_ in zip(f.loops, uvs_): l[uv_t].uv = uv_
    bmesh.ops.recalc_face_normals(bm_t, faces=bm_t.faces)
    return mesh_obj(nome, bm_t, M_TRILHA, C, smooth=True)


trilha_fita("cp_trilha_clareira", [
    (175, -18), (186, -12), (196, -3), (208, 4), (222, 12), (238, 22), (255, 32), (270, 38)
], largura=5.8)
trilha_fita("cp_trilha_lago", [
    (142, -10), (118, -8), (90, -2), (62, 6), (34, 14), (10, 22), (-4, 26)
], largura=5.2)

# ---------------- lago interno com píer de madeira, barco a remo, vitórias-régias e taboas ----------------
bm_l = bmesh.new(); n_l = 48
Z_AGUA = Z_BASE - 1.35
v_c = bm_l.verts.new((LAGO_X, LAGO_Y, Z_AGUA))
ring_l = [bm_l.verts.new((LAGO_X + LAGO_RX * 1.05 * math.cos(2 * math.pi * k / n_l),
                          LAGO_Y + LAGO_RY * 1.05 * math.sin(2 * math.pi * k / n_l), Z_AGUA)) for k in range(n_l)]
for k in range(n_l):
    bm_l.faces.new((v_c, ring_l[k], ring_l[(k + 1) % n_l]))
bmesh.ops.recalc_face_normals(bm_l, faces=bm_l.faces)
mesh_obj("cp_lago", bm_l, M_LAGO, C, smooth=True)

# Píer de madeira entrando no lago pela margem leste (x = 4 até x = -14, y = 26)
pier_p = []
for k in range(14):
    px = 4.5 - k * 1.35
    pier_p.append(bloco("cp_pier_tab", (px - 0.58, 22.8, Z_AGUA + 0.85), (px + 0.58, 29.2, Z_AGUA + 1.15), M_MAD, 0.04))
for px in (3.0, -3.5, -10.0, -13.2):
    for py in (23.2, 28.8):
        pier_p.append(cyl("cp_pier_poste", px, py, Z_AGUA - 3.5, Z_AGUA + 2.3, 0.35, 0.32, M_MAD_ESC, C, seg=8))
pier_p.append(bloco("cp_pier_viga_a", (-13.5, 23.4, Z_AGUA + 0.45), (4.8, 23.9, Z_AGUA + 0.85), M_MAD_ESC, 0.03))
pier_p.append(bloco("cp_pier_viga_b", (-13.5, 28.1, Z_AGUA + 0.45), (4.8, 28.6, Z_AGUA + 0.85), M_MAD_ESC, 0.03))
join(pier_p, "cp_pier_lago")

# Barco a remo atracado ao lado do píer
bx, by, bz = -10.5, 19.2, Z_AGUA + 0.15
barco = [
    bloco("cp_barco_casco", (bx - 3.2, by - 1.35, bz), (bx + 3.2, by + 1.35, bz + 1.15), M_BARCO, 0.35),
    bloco("cp_barco_int", (bx - 2.6, by - 0.95, bz + 0.45), (bx + 2.6, by + 0.95, bz + 1.25), M_MAD, 0.12),
    bloco("cp_barco_b1", (bx - 1.2, by - 1.1, bz + 0.78), (bx - 0.5, by + 1.1, bz + 0.98), M_MAD_ESC, 0.04),
    bloco("cp_barco_b2", (bx + 0.8, by - 1.1, bz + 0.78), (bx + 1.5, by + 1.1, bz + 0.98), M_MAD_ESC, 0.04),
]
b_ob = join(barco, "cp_barco"); b_ob.rotation_euler = (0, 0, math.radians(18))

# Vitórias-régias + flores rosas sobre a água e taboas/juncos na margem
vit_p, junc_p, junc_top = [], [], []
for _ in range(28):
    ang = rnd.uniform(0, 2 * math.pi); fr = rnd.uniform(0.55, 0.88)
    vx = LAGO_X + LAGO_RX * fr * math.cos(ang); vy = LAGO_Y + LAGO_RY * fr * math.sin(ang)
    if vx > -15 and abs(vy - 26) < 8: continue
    vit_p.append(cyl("cp_vit", vx, vy, Z_AGUA + 0.02, Z_AGUA + 0.10, rnd.uniform(0.9, 1.8), rnd.uniform(0.9, 1.8), M_VITORIA, C, seg=12))
for k in range(42):
    ang = k * (2 * math.pi / 42) + rnd.uniform(-0.08, 0.08)
    jx = LAGO_X + (LAGO_RX + rnd.uniform(-1.5, 2.5)) * math.cos(ang)
    jy = LAGO_Y + (LAGO_RY + rnd.uniform(-1.5, 2.5)) * math.sin(ang)
    if jx > -4 and abs(jy - 26) < 7: continue
    jz = h_campo(jx, jy)
    for m in range(3):
        ox, oy = rnd.uniform(-0.8, 0.8), rnd.uniform(-0.8, 0.8)
        jh = rnd.uniform(2.6, 4.2)
        junc_p.append(cyl("cp_jc", jx + ox, jy + oy, jz - 0.2, jz + jh, 0.10, 0.06, M_JUNCO, C, seg=6))
        if m == 0:
            junc_top.append(cyl("cp_jct", jx + ox, jy + oy, jz + jh - 0.85, jz + jh - 0.15, 0.18, 0.18, M_JUNCO_PONTA, C, seg=8))
if vit_p: join(vit_p, "cp_vitorias_regias")
if junc_p: join(junc_p, "cp_juncos")
if junc_top: join(junc_top, "cp_juncos_pontas")

# ---------------- casinhas de campo, celeiro vermelho e moinho nas colinas (mostra que é um planeta vivo!) ----------------
def add_casinha(nome, x, y, rz=0.0, sc=1.0, parede_mat=M_REBOCO):
    z0 = h_campo(x, y) - 1.2
    w, d, h = 11.0 * sc, 9.0 * sc, 8.2 * sc
    pts = []
    pts.append(bloco(nome + "_base", (-w / 2 - 0.4, -d / 2 - 0.4, 0), (w / 2 + 0.4, d / 2 + 0.4, 1.8 * sc), M_PEDRA_M, 0.08))
    pts.append(bloco(nome + "_corpo", (-w / 2, -d / 2, 1.6 * sc), (w / 2, d / 2, h), parede_mat, 0.06))
    # Telhado duas águas
    tel = poly_prism(nome + "_tel", [(-w / 2 - 1.2 * sc, h - 0.3 * sc), (w / 2 + 1.2 * sc, h - 0.3 * sc), (0, h + 5.8 * sc)],
                     -d / 2 - 1.0 * sc, d / 2 + 1.0 * sc, M_TELHA, C, axis="Y")
    pts.append(tel)
    # Chaminé
    pts.append(bloco(nome + "_cham", (w * 0.22, -d * 0.18, h + 1.5 * sc), (w * 0.38, d * 0.08, h + 6.8 * sc), M_PEDRA_M, 0.06))
    # Porta e janelas luminosas aconchegantes
    pts.append(bloco(nome + "_porta", (-1.2 * sc, -d / 2 - 0.18, 1.6 * sc), (1.2 * sc, -d / 2 + 0.08, 5.6 * sc), M_MAD_ESC, 0.04))
    for sx in (-3.2, 3.2):
        pts.append(bloco(nome + "_jan", (sx * sc - 1.0 * sc, -d / 2 - 0.15, 3.8 * sc), (sx * sc + 1.0 * sc, -d / 2 + 0.08, 6.2 * sc), M_JANELA, 0.04))
        pts.append(bloco(nome + "_jan_m", (sx * sc - 1.15 * sc, -d / 2 - 0.10, 3.65 * sc), (sx * sc + 1.15 * sc, -d / 2 + 0.05, 6.35 * sc), M_MAD_ESC, 0.03))
    for sy in (-1.8, 1.8):
        pts.append(bloco(nome + "_jan_l", (w / 2 - 0.08, sy * sc - 0.9 * sc, 3.8 * sc), (w / 2 + 0.15, sy * sc + 0.9 * sc, 6.0 * sc), M_JANELA, 0.04))
        pts.append(bloco(nome + "_jan_l2", (-w / 2 - 0.15, sy * sc - 0.9 * sc, 3.8 * sc), (-w / 2 + 0.08, sy * sc + 0.9 * sc, 6.0 * sc), M_JANELA, 0.04))
    # Alpendre frontal + floreiras na janela
    pts.append(bloco(nome + "_alp_piso", (-2.6 * sc, -d / 2 - 2.6 * sc, 1.0 * sc), (2.6 * sc, -d / 2, 1.65 * sc), M_MAD, 0.05))
    pts.append(bloco(nome + "_alp_teto", (-2.8 * sc, -d / 2 - 2.8 * sc, 5.7 * sc), (2.8 * sc, -d / 2, 6.1 * sc), M_TELHA, 0.05))
    for sx in (-2.3, 2.3):
        pts.append(bloco(nome + "_alp_col", (sx * sc - 0.18 * sc, -d / 2 - 2.5 * sc, 1.6 * sc), (sx * sc + 0.18 * sc, -d / 2 - 2.15 * sc, 5.75 * sc), M_MAD_ESC, 0.03))
    ob = join(pts, nome); ob.location = (x, y, z0); ob.rotation_euler = (0, 0, rz)
    return ob


# Casinha da menina na colina logo além da clareira (visível pela janela quebrada!) + pequeno vilarejo nas colinas
add_casinha("cp_casa_clareira", 276, 40, math.radians(-115), 1.05, M_REBOCO)
add_casinha("cp_casa_vila_0", 295, -58, math.radians(-70), 1.10, M_REBOCO2)
add_casinha("cp_casa_vila_1", 322, -26, math.radians(-105), 0.95, M_REBOCO)
add_casinha("cp_casa_vila_2", 185, 255, math.radians(-165), 1.15, M_REBOCO2)
add_casinha("cp_casa_vila_3", 130, 272, math.radians(170), 1.00, M_REBOCO)
add_casinha("cp_casa_vila_4", -185, 230, math.radians(145), 1.15, M_REBOCO)
add_casinha("cp_casa_vila_5", -230, 195, math.radians(125), 1.05, M_REBOCO2)

# Celeiro vermelho com telhado e silo numa colina suave em (260, -135)
def add_celeiro(x, y, rz):
    z0 = h_campo(x, y) - 1.5
    p = []
    p.append(bloco("cp_cel_corpo", (-10, -14, 0), (10, 14, 11), M_CELEIRO, 0.08))
    p.append(poly_prism("cp_cel_tel", [(-11.2, 10.6), (11.2, 10.6), (7.5, 16.5), (0, 19.5), (-7.5, 16.5)], -15, 15, M_MAD_ESC, C, axis="Y"))
    p.append(bloco("cp_cel_porta", (-3.5, -14.2, 0.2), (3.5, -13.8, 7.2), M_BRANCO, 0.05))
    p.append(bloco("cp_cel_x1", (-3.2, -14.3, 0.5), (3.2, -14.1, 6.9), M_CELEIRO, 0.03))
    p.append(cyl("cp_cel_silo", 13.5, 6.0, 0, 22, 4.4, 4.4, M_PEDRA_M, C, seg=18))
    p.append(sphere("cp_cel_silo_t", (13.5, 6.0, 22), 4.5, M_TELHA, C, sub=2))
    ob = join(p, "cp_celeiro"); ob.location = (x, y, z0); ob.rotation_euler = (0, 0, rz)


add_celeiro(268, -132, math.radians(-55))

# Moinho de vento na colina norte-oeste (-95, 275) — marco visual incrível no plano aberto/aéreo!
def add_moinho(x, y, rz):
    z0 = h_campo(x, y) - 1.5
    p = []
    p.append(cyl("cp_moi_torre", 0, 0, 0, 26, 6.2, 3.8, M_REBOCO, C, seg=14))
    p.append(cyl("cp_moi_base", 0, 0, 0, 4.5, 6.6, 6.0, M_PEDRA_M, C, seg=14))
    p.append(cyl("cp_moi_teto", 0, 0, 25.5, 32.5, 4.4, 0.4, M_TELHA, C, seg=14))
    p.append(cyl("cp_moi_eixo", 0, 0, -5.8, -3.5, 0.65, 0.65, M_MAD_ESC, C, seg=12))
    p[-1].rotation_euler = (math.pi / 2, 0, 0); p[-1].location = (0, 0, 23.0)
    # 4 pás grandes do moinho
    for k in range(4):
        a = k * math.pi / 2 + 0.35
        pa = bloco("cp_moi_pa", (-0.35, -0.15, 0), (0.35, 0.15, 16.5), M_MAD_ESC, 0.03)
        vela = bloco("cp_moi_vela", (0.35, -0.06, 3.0), (3.1, 0.06, 15.8), M_BRANCO, 0.02)
        g_ = join([pa, vela], f"cp_moi_p_{k}")
        g_.location = (0, -5.4, 23.0); g_.rotation_euler = (0, a, 0)
        p.append(g_)
    ob = join(p, "cp_moinho"); ob.location = (x, y, z0); ob.rotation_euler = (0, 0, rz)


add_moinho(-115, 225, math.radians(-18))

# ---------------- grande carvalho herói com balanço de corda + cesta de flores na clareira da revelação ----------------
troncos = []
copas = [[], [], []]
copas_flor = []
pinh_copas = []


def add_arvore(x, y, sc=1.0, tipo=0, florida=False):
    z0 = h_campo(x, y) - 0.6
    h_tr = (10.0 + rnd.uniform(-1.5, 2.5)) * sc
    r_b = 1.15 * sc; r_t = 0.64 * sc
    troncos.append(cyl("cp_tr", x, y, z0, z0 + h_tr, r_b, r_t, M_TRONCO, C, seg=8))
    zc = z0 + h_tr + 2.8 * sc
    r_c = 5.6 * sc
    offs = [(0, 0, 1.4, 1.0), (0.68, 0.36, -0.2, 0.80), (-0.62, 0.42, 0.0, 0.78),
            (0.28, -0.68, -0.1, 0.76), (-0.52, -0.52, -0.35, 0.74), (0.0, 0.1, 2.5, 0.64)]
    mt = M_COPA_FLOR if florida else [M_COPA0, M_COPA1, M_COPA2][tipo]
    dest = copas_flor if florida else copas[tipo]
    for ox, oy, oz, fr in offs:
        dest.append(sphere("cp_cp", (x + ox * r_c, y + oy * r_c, zc + oz * sc * 2.0), r_c * fr, mt, C, sub=2, scale=(1.0, 1.0, 0.85)))


def add_pinheiro(x, y, sc=1.0):
    z0 = h_campo(x, y) - 0.8
    h_tr = 7.0 * sc
    troncos.append(cyl("cp_ptr", x, y, z0, z0 + h_tr, 0.9 * sc, 0.55 * sc, M_TRONCO, C, seg=7))
    for zb, zt, rb, rt in [(4.5, 13.5, 5.4, 0.4), (9.5, 18.5, 4.2, 0.3), (14.5, 23.0, 2.9, 0.1)]:
        pinh_copas.append(cyl("cp_pcp", x, y, z0 + zb * sc, z0 + zt * sc, rb * sc, rt * sc, M_PINH, C, seg=9))


# Carvalho herói da clareira em (208, 25) com galho lateral e balanço de madeira!
add_arvore(208, 25, 1.55, 1)
z_oak = h_campo(208, 25)
balanco = [
    tube("cp_oak_galho", [(208, 25, z_oak + 13.0), (204, 20.5, z_oak + 12.6), (200.5, 17.5, z_oak + 12.0)], 0.65, M_TRONCO, C, res=2),
    tube("cp_bal_c1", [(202.2, 19.0, z_oak + 12.2), (202.2, 19.0, z_oak + 2.4)], 0.09, M_CORDA, C, res=1),
    tube("cp_bal_c2", [(200.8, 17.8, z_oak + 12.0), (200.8, 17.8, z_oak + 2.4)], 0.09, M_CORDA, C, res=1),
    bloco("cp_bal_ass", (200.4, 17.3, z_oak + 2.2), (202.6, 19.5, z_oak + 2.55), M_MAD, 0.06),
]
join(balanco, "cp_balanco_arvore")

# Cesta de piquenique/flores + banco de madeira perto da clareira
z_b = h_campo(198, -16)
banco_p = [
    bloco("cp_banco_ass", (196.2, -17.2, z_b + 1.9), (200.8, -15.4, z_b + 2.25), M_MAD, 0.06),
    bloco("cp_banco_enc", (196.2, -15.5, z_b + 2.9), (200.8, -15.2, z_b + 4.3), M_MAD, 0.05),
    bloco("cp_banco_p1", (196.6, -17.0, z_b), (197.1, -15.5, z_b + 4.3), M_MAD_ESC, 0.04),
    bloco("cp_banco_p2", (199.9, -17.0, z_b), (200.4, -15.5, z_b + 4.3), M_MAD_ESC, 0.04),
]
join(banco_p, "cp_banco_clareira")

# Fardos de feno redondos na campina lateral (perto da cerca rústica)
fenos = []
for fx, fy, rz in [(226, -42, 0.4), (233, -46, -0.3), (229, -52, 0.8), (242, -98, 0.2), (250, -105, 1.1)]:
    fz = h_campo(fx, fy)
    f_ = cyl("cp_fn", 0, 0, -2.0, 2.0, 2.3, 2.3, M_FENO, C, seg=16)
    f_.rotation_euler = (math.pi / 2, 0, rz); f_.location = (fx, fy, fz + 2.15)
    fenos.append(f_)
join(fenos, "cp_fardos_feno")

# Árvores heróis emoldurando a clareira (incluindo 2 árvores floridas cor-de-rosa que trazem cor mágica!)
for (ax, ay, sc, tp, fl) in [
    (222, -26, 1.35, 0, False), (246, 12, 1.50, 2, False), (234, 42, 1.35, 1, True),
    (206, -58, 1.25, 1, False), (192, 50, 1.28, 0, False), (236, -44, 1.20, 2, True),
    (254, -18, 1.40, 1, False), (126, 20, 1.25, 1, False), (122, -26, 1.15, 2, False),
    (108, 52, 1.35, 0, False), (106, -54, 1.30, 1, True),
]:
    add_arvore(ax, ay, sc, tp, florida=fl)

# Bosques densos (~310 árvores) no vale interno, margens e encostas das colinas
casas_pos = [(276, 40), (295, -58), (322, -26), (185, 255), (130, 272), (-185, 230), (-230, 195), (268, -132), (-92, 278)]
for _ in range(320):
    if rnd.random() < 0.22:
        ang = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(22, 132)
    else:
        ang = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(194, 520)
    ax, ay = r * math.cos(ang), r * math.sin(ang)
    # Não tampar lago nem a vista da câmera do lago
    if math.hypot((ax - LAGO_X) / (LAGO_RX + 14), (ay - LAGO_Y) / (LAGO_RY + 14)) < 1.0:
        continue
    if 15 < ax < 95 and -55 < ay < 15:  # corredor limpo para cam_cp_vale ver o lago e o píer!
        continue
    if 168 < ax < 236 and abs(ay) < 22:  # clareira da revelação aberta
        continue
    if any(math.hypot(ax - cx, ay - cy) < 22 for cx, cy in casas_pos):
        continue
    sc = rnd.uniform(0.95, 1.95) * (1.28 if r > 280 else 1.0)
    if r > 260 and rnd.random() < 0.45:
        add_pinheiro(ax, ay, sc * 1.1)
    else:
        add_arvore(ax, ay, sc, rnd.randint(0, 2), florida=(rnd.random() < 0.06))

join(troncos, "cp_arvores_troncos")
for k in range(3):
    if copas[k]: join(copas[k], f"cp_arvores_copas_{k}")
if copas_flor: join(copas_flor, "cp_arvores_floridas")
if pinh_copas: join(pinh_copas, "cp_pinheiros_copas")

# ---------------- arbustos, pedras e tufos de capim 3D ----------------
arbustos, pedras, tufos = [], [], []
for _ in range(160):
    if rnd.random() < 0.40:
        ax = rnd.uniform(182, 245); ay = rnd.choice([-1, 1]) * rnd.uniform(14, 56)
    else:
        ang = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(30, 134) if rnd.random() < 0.4 else rnd.uniform(188, 360)
        ax, ay = r * math.cos(ang), r * math.sin(ang)
    if math.hypot((ax - LAGO_X) / (LAGO_RX + 5), (ay - LAGO_Y) / (LAGO_RY + 5)) < 1.0:
        continue
    z0 = h_campo(ax, ay)
    for j in range(3):
        arbustos.append(sphere("cp_arb", (ax + rnd.uniform(-1.1, 1.1), ay + rnd.uniform(-1.1, 1.1), z0 + 0.9),
                               rnd.uniform(1.1, 1.9), M_ARBUSTO, C, sub=2, scale=(1.1, 1.0, 0.72)))

for k in range(72):
    if k < 24:
        ang = k * (2 * math.pi / 24) + rnd.uniform(-0.12, 0.12)
        ax = LAGO_X + (LAGO_RX + rnd.uniform(-1.5, 4.5)) * math.cos(ang)
        ay = LAGO_Y + (LAGO_RY + rnd.uniform(-1.5, 4.5)) * math.sin(ang)
        if ax > -2 and abs(ay - 26) < 7: continue
        rr = rnd.uniform(1.4, 3.4)
    else:
        ang = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(195, 440)
        ax, ay = r * math.cos(ang), r * math.sin(ang)
        rr = rnd.uniform(2.0, 6.2)
    z0 = h_campo(ax, ay)
    pedras.append(sphere("cp_pedra", (ax, ay, z0 + rr * 0.25), rr, M_ROCHA, C, sub=2,
                         scale=(rnd.uniform(0.9, 1.4), rnd.uniform(0.8, 1.3), rnd.uniform(0.45, 0.72))))

# Tufos de capim 3D densos na clareira da revelação
for _ in range(210):
    gx = rnd.uniform(172, 228) if rnd.random() < 0.78 else rnd.uniform(118, 147)
    gy = rnd.uniform(-48, 48)
    gz = h_campo(gx, gy)
    for j in range(4):
        a = j * 1.55 + rnd.uniform(-0.3, 0.3)
        tufos.append(tube("cp_tf", [(gx, gy, gz - 0.05), (gx + 0.38 * math.cos(a), gy + 0.38 * math.sin(a), gz + 0.80),
                                    (gx + 0.76 * math.cos(a), gy + 0.76 * math.sin(a), gz + 1.15)], 0.09, M_TUFO, C, res=1))

if arbustos: join(arbustos, "cp_arbustos")
if pedras: join(pedras, "cp_pedras")
if tufos: join(tufos, "cp_capim_tufos")

# ---------------- tapete rico de flores silvestres coloridas ----------------
caules, miolos = [], []
petalas = [[] for _ in range(len(M_FLORES))]


def add_flor(x, y, sc=1.0, ci=0):
    z0 = h_campo(x, y)
    h = 0.88 * sc
    caules.append(cyl("cp_fc", x, y, z0 - 0.1, z0 + h, 0.06 * sc, 0.04 * sc, M_CAULE, C, seg=5))
    miolos.append(sphere("cp_fm", (x, y, z0 + h + 0.08 * sc), 0.15 * sc, M_MIOLO, C, sub=1))
    for p in range(5):
        a = p * (2 * math.pi / 5) + x
        petalas[ci].append(sphere("cp_fp", (x + 0.26 * sc * math.cos(a), y + 0.26 * sc * math.sin(a), z0 + h + 0.04 * sc),
                                  0.17 * sc, M_FLORES[ci], C, sub=1, scale=(1.1, 1.1, 0.45)))


for _ in range(130):
    cx = rnd.uniform(172, 224) if rnd.random() < 0.78 else rnd.uniform(118, 146)
    cy = rnd.uniform(-46, 46)
    ci = rnd.randint(0, len(M_FLORES) - 1)
    for _ in range(rnd.randint(4, 6)):
        add_flor(cx + rnd.uniform(-2.4, 2.4), cy + rnd.uniform(-2.4, 2.4), rnd.uniform(0.9, 1.5), ci)

for _ in range(180):
    ang = rnd.uniform(0, 2 * math.pi)
    r = rnd.uniform(128, 147) if rnd.random() < 0.45 else rnd.uniform(173, 212)
    add_flor(r * math.cos(ang), r * math.sin(ang), rnd.uniform(0.95, 1.55), rnd.randint(0, len(M_FLORES) - 1))

# Flores e capim extras na margem do lago (deixa a vista do lago cheia de vida!)
for _ in range(38):
    fx = rnd.uniform(-10, 48); fy = rnd.uniform(-24, 14)
    if math.hypot((fx - LAGO_X) / (LAGO_RX + 2), (fy - LAGO_Y) / (LAGO_RY + 2)) < 1.0:
        continue
    ci = rnd.randint(0, len(M_FLORES) - 1)
    for _ in range(3):
        add_flor(fx + rnd.uniform(-1.8, 1.8), fy + rnd.uniform(-1.8, 1.8), rnd.uniform(0.9, 1.4), ci)

join(caules, "cp_flores_caules")
join(miolos, "cp_flores_miolos")
for k, lst in enumerate(petalas):
    if lst: join(lst, f"cp_flores_cor_{k}")

# ---------------- cerca rústica de madeira na campina (com abertura para a trilha da casinha!) ----------------
cerca_p = []
for faixa in (range(-11, 0), range(3, 12)):
    pts_c = list(faixa)
    for idx, k in enumerate(pts_c):
        a0 = math.radians(k * 2.6)
        x0, y0 = 216.0 * math.cos(a0), 216.0 * math.sin(a0)
        z0 = h_campo(x0, y0)
        cerca_p.append(bloco("cp_cerca_post", (x0 - 0.26, y0 - 0.26, z0 - 0.2), (x0 + 0.26, y0 + 0.26, z0 + 3.5), M_MAD, 0.04))
        if idx < len(pts_c) - 1:
            a1 = math.radians(pts_c[idx + 1] * 2.6)
            x1, y1 = 216.0 * math.cos(a1), 216.0 * math.sin(a1)
            z1 = h_campo(x1, y1)
            for zr in (1.2, 2.55):
                cerca_p.append(tube("cp_cerca_trav", [(x0, y0, z0 + zr), (x1, y1, z1 + zr)], 0.16, M_MAD, C, res=1))
join(cerca_p, "cp_cerca_campo")

# ---------------- câmeras de revisão ----------------
CC = coll("CAM_CAMPO_PLANETA")
for nome, p, t, lente in [
    ("cam_cp_aereo", (0.0, -340.0, 175.0), (0.0, 35.0, -3.0), 26),
    ("cam_cp_janela", (166.0, -4.0, 7.2), (242.0, 24.0, 8.0), 22),
    ("cam_cp_trilho", (184.0, -56.0, 6.2), (186.0, 36.0, 6.0), 22),
    ("cam_cp_vale", (42.0, -28.0, 16.0), (-36.0, 34.0, 2.0), 22),
]:
    cd = bpy.data.cameras.new(nome); cd.lens = lente; ob = bpy.data.objects.new(nome, cd); CC.objects.link(ob)
    ob.location = p; ob.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()

fim("Cenarios", "Campo do planeta ao redor do trilho em anel (episódio do trem): vale verde vivo em z = −3 na faixa do anel (R = 160), clareira florida em θ = 0 com grande carvalho de balanço, banco, trilha de terra, cerca rústica e fardos de feno; lago com píer de madeira, barco, vitórias-régias e taboas; casinhas de campo, celeiro vermelho e moinho nas colinas; bosques densos (~330 árvores) e cordilheira fechando 360° o horizonte. 1840 × 1840.", ("trem", "planeta", "campo", "natureza", "vale", "vilarejo", "exterior"))
