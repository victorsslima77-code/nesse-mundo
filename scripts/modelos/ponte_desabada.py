"""PONTE DESABADA (episódio 'O Pior Anjo da Guarda'): trecho de rodovia sobre uma ravina profunda com rio lá embaixo,
ponte de concreto com arcos estruturais, asfalto com faixas amarelas, calçadas, guarda-corpos metálicos, postes de luz,
placa de perigo, floresta densa nas encostas e colinas fechando 360° o horizonte.
O vão central quebrado tem lajes tombadas e peças separadas (pd_laje_0..3, pd_entulho_*) para animar o desabamento
no three.js, com vergalhões de aço retorcidos saindo das bordas partidas.
Origem no centro da ponte (piso da estrada em z = 0, eixo da estrada ao longo de Y, vão quebrado em y -16..16)."""
import os
NOME, NOME_COLECAO = "ponte_desabada", "CENARIO_PONTE_DESABADA"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

import random
rng = random.Random(42)

# Materiais PBR fotograficos da biblioteca
M_ASF = mat_pbr("pd_asfalto", "asphalt_02", tile=14, tint=(0.66, 0.68, 0.72))
M_CONC = mat_pbr("pd_concreto", "concrete", tile=12, tint=(0.86, 0.85, 0.82))
M_CONC_ESC = mat_pbr("pd_concreto_esc", "concrete_pavement", tile=10, tint=(0.60, 0.61, 0.64))
M_ROCHA = mat_pbr("pd_rocha", "cliff_side", tile=22, tint=(0.74, 0.70, 0.66))
M_ROCHA_B = mat_pbr("pd_rocha_esc", "rock_face_03", tile=16, tint=(0.56, 0.54, 0.52))
M_GRAMA = mat_pbr("pd_grama", "grass_ground", tile=22, tint=(0.56, 0.78, 0.44))
M_PEDRA_RIO = mat_pbr("pd_pedra_rio", "river_small_rocks", tile=12, tint=(0.66, 0.68, 0.70))

M_FAIXA_AM = mat_flat("pd_faixa_amarela", (0.94, 0.74, 0.12), rough=0.65)
M_FAIXA_BR = mat_flat("pd_faixa_branca", (0.90, 0.90, 0.88), rough=0.65)
M_ACO = mat_flat("pd_aco", (0.34, 0.36, 0.40), rough=0.38, metal=0.78)
M_FERRUGEM = mat_flat("pd_vergalhao", (0.38, 0.20, 0.13), rough=0.62, metal=0.65)
M_POSTE = mat_flat("pd_poste", (0.24, 0.26, 0.30), rough=0.45, metal=0.6)
M_LAMP = mat_flat("pd_lampada", (1.0, 0.88, 0.62), rough=0.3, emit=(1.0, 0.85, 0.55), emit_str=2.2)
M_PLACA_AM = mat_flat("pd_placa_amarela", (0.96, 0.76, 0.08), rough=0.42)
M_PLACA_PR = mat_flat("pd_placa_preta", (0.06, 0.06, 0.07), rough=0.45)
M_AGUA = mat_pbr("pd_agua", "river_small_rocks", tile=18, tint=(0.14, 0.42, 0.56))
M_AGUA_P = principled(M_AGUA)
M_AGUA_P.inputs["Roughness"].default_value = 0.12
M_ESPUMA = mat_flat("pd_espuma", (0.82, 0.90, 0.94), rough=0.42)
M_TRONCO = mat_pbr("pd_tronco", "bark_brown_01", tile=4, tint=(0.76, 0.66, 0.56))
M_FOLHA_A = mat_flat("pd_folha_a", (0.12, 0.34, 0.13), rough=0.85)
M_FOLHA_B = mat_flat("pd_folha_b", (0.18, 0.44, 0.16), rough=0.85)
M_FOLHA_C = mat_flat("pd_folha_c", (0.09, 0.26, 0.12), rough=0.88)
M_FOLHA_D = mat_flat("pd_folha_d", (0.24, 0.48, 0.18), rough=0.85)

# ------------------------------------------------------------------
# 1. TERRENO DA RAVINA + MARGENS SUAVES + RIO + MONTANHAS 360°
# Corredor da estrada suave (sem "fenda vertical" nas colinas!)
# ------------------------------------------------------------------
def smoothstep(edge0, edge1, x):
    t = max(0.0, min(1.0, (x - edge0) / max(1e-6, edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)

def altura_ravina(x, y):
    yc = 12.0 * math.sin(x * 0.014)
    dy = abs(y - yc)
    # Vale da ravina do rio (dy < 22 = leito z -36; dy 22..66 = paredao sobe suave ate 0)
    t_rav = smoothstep(20.0, 65.0, dy)
    z_rav = -36.5 + 36.5 * t_rav
    # Irregularidade rochosa natural nos paredoes
    z_rav += 2.8 * math.sin(x * 0.08 + y * 0.10) * math.sin(t_rav * math.pi)

    # Colinas laterais (sobem gradualmente para longe da estrada |x| > 22, com rampa natural)
    t_lat = smoothstep(22.0, 145.0, abs(x))
    # Nas pontas muito distantes da estrada (|y| > 190), montanhas suaves fecham o horizonte
    t_end = smoothstep(195.0, 380.0, abs(y))
    hills = (
        t_lat * (36.0 + 18.0 * math.sin(x * 0.017 + y * 0.011) + 11.0 * math.cos(x * 0.029 - y * 0.022))
        + t_end * (44.0 + 16.0 * math.sin(x * 0.020) + 12.0 * math.cos(y * 0.018))
    )
    # Colinas so aparecem sobre as margens (ponderadas por t_rav para nao entupir o rio)
    z = z_rav + hills * smoothstep(42.0, 88.0, dy)

    # Nivelar o leito da rodovia suavemente fora da ravina (|y| >= 62, |x| <= 16)
    if abs(y) >= 58.0 and abs(y) <= 235.0:
        w_road = (1.0 - smoothstep(14.5, 28.0, abs(x))) * smoothstep(58.0, 66.0, abs(y)) * (1.0 - smoothstep(195.0, 235.0, abs(y)))
        z = z * (1.0 - w_road) + (-0.18) * w_road
    return z

def criar_terreno():
    bm = bmesh.new()
    nx, ny = 92, 92
    xs = [-420.0 + 840.0 * i / nx for i in range(nx + 1)]
    ys = [-420.0 + 840.0 * j / ny for j in range(ny + 1)]
    grid = []
    for i, x in enumerate(xs):
        row = []
        for j, y in enumerate(ys):
            row.append(bm.verts.new((x, y, altura_ravina(x, y))))
        grid.append(row)
    for i in range(nx):
        for j in range(ny):
            f = bm.faces.new((grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1]))
            yc = 12.0 * math.sin((xs[i] + xs[i + 1]) * 0.5 * 0.014)
            ym = (ys[j] + ys[j + 1]) * 0.5
            zm = (grid[i][j].co.z + grid[i + 1][j + 1].co.z) * 0.5
            dy = abs(ym - yc)
            if zm < -28.0:
                f.material_index = 2  # pedra de rio
            elif dy < 60.0 and zm < -2.2:
                f.material_index = 1  # paredao rochoso da ravina
            else:
                f.material_index = 0  # grama/colinas
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj("pd_terreno", bm, M_GRAMA, C, smooth=True)
    ob.data.materials.append(M_ROCHA)
    ob.data.materials.append(M_PEDRA_RIO)
    uv_mundo(ob, 24.0, "auto")
    return ob

criar_terreno()

# Rio no fundo da ravina (z = -31.5) com textura organica e pedras com espuma em volta
rio = plane("pd_rio", (-420, -48), (420, 48), -31.5, M_AGUA, C)
uv_mundo(rio, 28.0)

# Pedras grandes no leito do rio com anel organico de espuma em volta (corredeira realista!)
for k in range(16):
    rx = -130.0 + k * 17.5 + rng.uniform(-5, 5)
    ry = 12.0 * math.sin(rx * 0.014) + rng.uniform(-12, 12)
    rad = rng.uniform(2.0, 4.4)
    rk = sphere(f"pd_pedra_agua_{k}", (rx, ry, -31.8), rad, M_ROCHA_B, C, sub=2, scale=(1.3, 0.9, 0.65))
    uv_mundo(rk, 6.0, "auto")
    # Coroa organica de espuma atras da pedra (correnteza)
    pts_esp = [
        (rx - rad * 0.9, ry + rng.uniform(-0.4, 0.4), -31.42),
        (rx + rad * 0.6, ry + rad * 0.55, -31.42),
        (rx + rad * 2.2, ry + rng.uniform(-0.5, 0.5), -31.42),
    ]
    tube(f"pd_espuma_{k}", pts_esp, 0.32, M_ESPUMA, C, res=2)

# Rochas salientes nos paredoes da ravina
for k in range(38):
    side = -1 if k % 2 == 0 else 1
    rx = rng.uniform(-115, 115)
    if 6 < abs(rx) < 15:
        rx += 14 * (1 if rx >= 0 else -1)
    yc = 12.0 * math.sin(rx * 0.014)
    ry = yc + side * rng.uniform(22, 54)
    rz = altura_ravina(rx, ry)
    sx, sy, sz = rng.uniform(4.2, 10.5), rng.uniform(3.8, 9.0), rng.uniform(3.2, 8.2)
    ob = sphere(f"pd_rocha_{k}", (rx, ry, rz - sz * 0.28), 1.0, M_ROCHA_B if k % 3 else M_ROCHA, C, sub=2, scale=(sx, sy, sz))
    ob.rotation_euler = (rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), rng.uniform(0, 6.28))
    uv_mundo(ob, 12.0, "auto")

# ------------------------------------------------------------------
# 2. ESTRADA + PONTE DE CONCRETO + ARCOS + POSTES CORRETAMENTE CONECTADOS
# ------------------------------------------------------------------
def construir_trecho_estrada(prefixo, y0, y1):
    p = bloco(f"{prefixo}_asfalto", (-10.5, y0, -0.35), (10.5, y1, 0.0), M_ASF, 0.02)
    uv_mundo(p, 14.0, "auto")
    for s, tag in ((-1, "e"), (1, "d")):
        x0, x1 = (10.5, 13.5) if s > 0 else (-13.5, -10.5)
        c = bloco(f"{prefixo}_calcada_{tag}", (x0, y0, -0.45), (x1, y1, 0.45), M_CONC, 0.05)
        uv_mundo(c, 8.0, "auto")
    for dx in (-0.42, 0.42):
        bloco(f"{prefixo}_fam_{'e' if dx < 0 else 'd'}", (dx - 0.16, y0 + 0.5, 0.0), (dx + 0.16, y1 - 0.5, 0.05), M_FAIXA_AM, 0.0)
    for s, tag in ((-1, "e"), (1, "d")):
        bloco(f"{prefixo}_fbr_{tag}", (s * 9.7 - 0.16, y0 + 0.5, 0.0), (s * 9.7 + 0.16, y1 - 0.5, 0.05), M_FAIXA_BR, 0.0)

construir_trecho_estrada("pd_acesso_sul", -210.0, -64.0)
construir_trecho_estrada("pd_acesso_norte", 64.0, 210.0)

for tag, y0, y1 in (("sul", -64.0, -16.0), ("norte", 16.0, 64.0)):
    construir_trecho_estrada(f"pd_ponte_{tag}", y0, y1)
    laje = bloco(f"pd_tabuleiro_{tag}", (-13.6, y0, -2.4), (13.6, y1, -0.35), M_CONC_ESC, 0.08)
    uv_mundo(laje, 10.0, "auto")
    for vx in (-11.2, -4.0, 4.0, 11.2):
        v = bloco(f"pd_viga_{tag}_{vx:.0f}", (vx - 0.85, y0, -4.2), (vx + 0.85, y1, -2.2), M_CONC, 0.06)
        uv_mundo(v, 8.0, "auto")
    for s, stag in ((-1, "e"), (1, "d")):
        gx = s * 13.0
        m = bloco(f"pd_mureta_{tag}_{stag}", (gx - 0.45, y0, 0.45), (gx + 0.45, y1, 1.45), M_CONC, 0.06)
        uv_mundo(m, 6.0, "auto")
        for gz in (2.35, 3.15):
            bloco(f"pd_guard_{tag}_{stag}_{gz:.1f}", (gx - 0.16, y0, gz - 0.14), (gx + 0.16, y1, gz + 0.14), M_ACO, 0.03)
        yy = y0 + 2.0
        idx = 0
        while yy <= y1 - 1.5:
            bloco(f"pd_pilarete_{tag}_{stag}_{idx}", (gx - 0.24, yy - 0.24, 1.4), (gx + 0.24, yy + 0.24, 3.45), M_CONC_ESC, 0.04)
            yy += 6.0
            idx += 1

for tag, py in (("sul", -46.0), ("norte", 46.0)):
    cab = bloco(f"pd_cabeceira_{tag}", (-15.0, py - (18.0 if py < 0 else -10.0), -24.0), (15.0, py + (-10.0 if py < 0 else 18.0), -0.4), M_CONC_ESC, 0.15)
    uv_mundo(cab, 12.0, "auto")

for tag, py in (("sul", -22.0), ("norte", 22.0)):
    for s, stag in ((-1, "e"), (1, "d")):
        px = s * 8.6
        col = bloco(f"pd_pilar_{tag}_{stag}", (px - 2.4, py - 2.6, -38.0), (px + 2.4, py + 2.6, -2.2), M_CONC, 0.16)
        uv_mundo(col, 10.0, "auto")
        sap = bloco(f"pd_sapata_{tag}_{stag}", (px - 3.3, py - 3.5, -38.5), (px + 3.3, py + 3.5, -31.0), M_CONC_ESC, 0.18)
        uv_mundo(sap, 8.0, "auto")
    for tz in (-10.0, -21.0):
        tr = bloco(f"pd_travessa_{tag}_{int(abs(tz))}", (-9.0, py - 1.4, tz - 1.1), (9.0, py + 1.4, tz + 1.1), M_CONC_ESC, 0.1)
        uv_mundo(tr, 8.0, "auto")
    sgn = -1.0 if py < 0 else 1.0
    for s, stag in ((-1, "e"), (1, "d")):
        px = s * 9.5
        pts = [(px, py + sgn * (k / 12.0 * 36.0), -19.0 + 15.0 * math.sin((k / 12.0) * math.pi)) for k in range(13)]
        tube(f"pd_arco_{tag}_{stag}", pts, 1.35, M_CONC, C, res=3)

# Postes de iluminacao com braco curvo em tubo apontando PARA DENTRO da pista e luminaria conectada na ponta!
for py in (-78, -52, -28, 28, 52, 78):
    for s, stag in ((-1, "e"), (1, "d")):
        px = s * 13.0
        # Haste vertical + braco curvo continuo ate (px - s*3.4, py, 17.6)
        pts_p = [
            (px, py, 0.45),
            (px, py, 15.2),
            (px - s * 0.8, py, 16.8),
            (px - s * 2.2, py, 17.45),
            (px - s * 3.4, py, 17.65),
        ]
        tube(f"pd_poste_{py}_{stag}", pts_p, 0.24, M_POSTE, C, res=3)
        # Carcaca metalica + lampada na ponta exata do braco
        lx = px - s * 3.6
        bloco(f"pd_poste_capa_{py}_{stag}", (lx - 0.80, py - 0.50, 17.55), (lx + 0.80, py + 0.50, 17.95), M_POSTE, 0.06)
        bloco(f"pd_poste_lum_{py}_{stag}", (lx - 0.65, py - 0.38, 17.36), (lx + 0.65, py + 0.38, 17.58), M_LAMP, 0.03)

# Placa triangular/losango amarela de perigo antes da ponte
cyl("pd_placa_mastro", 12.2, -52.0, 0.45, 8.2, 0.16, 0.16, M_POSTE, C, seg=8)
rodar(bloco("pd_placa_losango", (-1.8, -0.12, -1.8), (1.8, 0.12, 1.8), M_PLACA_AM, 0.06), ry=math.pi / 4, loc=(12.2, -52.0, 8.6))
rodar(bloco("pd_placa_borda", (-1.55, -0.15, -1.55), (1.55, 0.0, 1.55), M_PLACA_PR, 0.03), ry=math.pi / 4, loc=(12.2, -52.0, 8.6))
rodar(bloco("pd_placa_miolo", (-1.38, -0.17, -1.38), (1.38, 0.0, 1.38), M_PLACA_AM, 0.02), ry=math.pi / 4, loc=(12.2, -52.0, 8.6))
bloco("pd_placa_excl_a", (11.95, -52.22, 8.35), (12.45, -52.14, 9.65), M_PLACA_PR, 0.02)
bloco("pd_placa_excl_b", (11.95, -52.22, 7.65), (12.45, -52.14, 8.10), M_PLACA_PR, 0.02)

# ------------------------------------------------------------------
# 3. VAO CENTRAL DESABADO (apoiado de forma realista e dramatica, sem cubos "flutuando"!)
# ------------------------------------------------------------------
# Vergalhoes retorcidos saindo das duas bordas partidas
for tag, y_edge, sgn in (("sul", -16.0, 1.0), ("norte", 16.0, -1.0)):
    for k in range(14):
        vx = -12.0 + k * 1.85 + rng.uniform(-0.22, 0.22)
        vz = rng.uniform(-2.0, -0.35)
        comp = rng.uniform(2.8, 5.6)
        ang_z = rng.uniform(-0.22, 0.22)
        pts = [
            (vx, y_edge, vz),
            (vx + math.sin(ang_z) * comp * 0.5, y_edge + sgn * comp * 0.5, vz - 0.55),
            (vx + math.sin(ang_z) * comp, y_edge + sgn * comp, vz - rng.uniform(1.4, 3.0)),
        ]
        tube(f"pd_vergalhao_{tag}_{k}", pts, 0.11, M_FERRUGEM, C, res=2)

# 2 grandes metades do vao central tombadas em rampa dos pilares ate o leito do rio!
# (Sao objetos separados pd_laje_0 e pd_laje_1 para o three.js animar caindo do plano horizontal ate essa posicao!)
def criar_laje_quebrada(nome, sx, sy, sz, pos, rot):
    hx, hy, hz = sx * 0.5, sy * 0.5, sz * 0.5
    p1 = bloco(f"{nome}_b", (-hx, -hy, -hz), (hx, hy, hz * 0.65), M_CONC_ESC, 0.10)
    uv_mundo(p1, 8.0, "auto")
    p2 = bloco(f"{nome}_a", (-hx * 0.84, -hy * 0.96, hz * 0.62), (hx * 0.84, hy * 0.96, hz), M_ASF, 0.04)
    uv_mundo(p2, 10.0, "auto")
    # Faixas amarelas continuando na laje tombada!
    f1 = bloco(f"{nome}_fe", (-0.58, -hy * 0.92, hz), (-0.26, hy * 0.92, hz + 0.05), M_FAIXA_AM, 0.0)
    f2 = bloco(f"{nome}_fd", (0.26, -hy * 0.92, hz), (0.58, hy * 0.92, hz + 0.05), M_FAIXA_AM, 0.0)
    ob = join([p1, p2, f1, f2], nome)
    ob.location = pos
    ob.rotation_euler = rot
    return ob

# Metade sul pendurada/tombada encostando no pilar sul e mergulhando para o rio
criar_laje_quebrada("pd_laje_0", 24.0, 20.0, 2.3, (-0.5, -10.5, -10.2), (-0.78, 0.08, -0.05))
# Metade norte ja mergulhada pela metade na agua do rio
criar_laje_quebrada("pd_laje_1", 23.0, 19.0, 2.3, (1.2, 11.5, -24.5), (0.64, -0.12, 0.09))

# Blocos de entulho de concreto pousados de verdade no leito raso/margem do rio (z = -31.5..-29.5)
for k in range(14):
    ex = rng.uniform(-16.0, 16.0)
    ey = rng.uniform(-16.0, 16.0)
    s = rng.uniform(1.1, 2.6)
    ob = bloco(f"pd_entulho_{k}", (-s, -s * 0.8, -s * 0.55), (s, s * 0.8, s * 0.55), M_CONC if k % 2 else M_CONC_ESC, 0.12)
    ob.location = (ex, ey, -31.4 + s * 0.35)
    ob.rotation_euler = (rng.uniform(-0.4, 0.4), rng.uniform(-0.4, 0.4), rng.uniform(0, 6.28))

# ------------------------------------------------------------------
# 4. FLORESTA DENSA (pinheiros + arvores frondosas) nas encostas e colinas
# ------------------------------------------------------------------
def arvore_pinheiro(idx, x, y, sc):
    z = altura_ravina(x, y) - 0.8
    tr = cyl(f"pd_arv_t_{idx}", x, y, z, z + 6.5 * sc, 0.75 * sc, 0.45 * sc, M_TRONCO, C, seg=7)
    mat_f = [M_FOLHA_A, M_FOLHA_B, M_FOLHA_C][idx % 3]
    parts = [tr]
    for tier, (z0, z1, r0, r1) in enumerate([(4.5, 11.5, 4.6, 0.8), (8.8, 15.2, 3.6, 0.5), (12.6, 18.2, 2.4, 0.15)]):
        parts.append(cyl(f"pd_arv_c_{idx}_{tier}", x, y, z + z0 * sc, z + z1 * sc, r0 * sc, r1 * sc, mat_f, C, seg=9))
    return join(parts, f"pd_arvore_{idx}")

def arvore_frondosa(idx, x, y, sc):
    z = altura_ravina(x, y) - 0.8
    tr = cyl(f"pd_fr_t_{idx}", x, y, z, z + 7.2 * sc, 0.80 * sc, 0.55 * sc, M_TRONCO, C, seg=7)
    mat_f = [M_FOLHA_B, M_FOLHA_D, M_FOLHA_A][idx % 3]
    c1 = sphere(f"pd_fr_c1_{idx}", (x, y, z + 10.5 * sc), 4.6 * sc, mat_f, C, sub=2)
    c2 = sphere(f"pd_fr_c2_{idx}", (x + 2.4 * sc, y - 1.5 * sc, z + 9.2 * sc), 3.2 * sc, mat_f, C, sub=2)
    c3 = sphere(f"pd_fr_c3_{idx}", (x - 2.1 * sc, y + 1.8 * sc, z + 9.4 * sc), 3.4 * sc, mat_f, C, sub=2)
    return join([tr, c1, c2, c3], f"pd_arvore_{idx}")

arv_idx = 0
for _ in range(260):
    ax = rng.uniform(-260.0, 260.0)
    ay = rng.uniform(-240.0, 240.0)
    # Manter o leito da estrada livre (|x| < 21 enquanto |y| < 210)
    if abs(ax) < 21.0 and abs(ay) < 210.0:
        continue
    yc = 12.0 * math.sin(ax * 0.014)
    if abs(ay - yc) < 52.0:
        continue
    sc = rng.uniform(0.95, 1.85)
    if arv_idx % 3 == 0:
        arvore_frondosa(arv_idx, ax, ay, sc)
    else:
        arvore_pinheiro(arv_idx, ax, ay, sc)
    arv_idx += 1

# ------------------------------------------------------------------
# 5. CAMERAS DE REVISAO (colecao CAM_PONTE_DESABADA)
# ------------------------------------------------------------------
CC = coll("CAM_PONTE_DESABADA")
cams = [
    ("cam_pd_aereo", (-44.0, -68.0, 26.0), (1.0, 2.0, -10.0), 26),
    ("cam_pd_estrada", (3.8, -54.0, 5.2), (-0.5, 8.0, -2.0), 24),
    ("cam_pd_abismo", (-32.0, -14.0, -22.0), (1.0, 4.0, -6.0), 22),
    ("cam_pd_lateral", (-66.0, 2.0, 4.0), (0.0, 0.0, -12.0), 26),
]
for nome, p, t, lente in cams:
    cd = bpy.data.cameras.new(nome)
    cd.lens = lente
    cd.clip_end = 2500.0
    ob = bpy.data.objects.new(nome, cd)
    CC.objects.link(ob)
    ob.location = p
    ob.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()

fim(
    "Cenarios",
    "Ponte rodoviaria de concreto sobre ravina com rio ao fundo, arcos estruturais, postes, placa de perigo, floresta densa e colinas 360 graus, com vao central desabado em lajes e entulho separados para animacao. 840 x 840.",
    ("ponte", "desabamento", "ravina", "rio", "estrada", "cenario"),
)
