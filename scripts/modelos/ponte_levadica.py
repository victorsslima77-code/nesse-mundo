"""PONTE LEVADIÇA (episódio do seletor de velocidade): avenida reta de cidade que atravessa um rio largo por uma ponte
levadiça de duas folhas de aço, com pilares de pedra, 4 torres de tijolo, cancelas, semáforos, prédios dos dois lados da
avenida e ao longo do cais, postes, árvores e morros no horizonte.
Origem no centro da ponte, entre as pontas das folhas (piso da pista em z = 0). Avenida ao longo de Y (sul = −Y, norte = +Y);
rio ao longo de X (água em z = −7, cais em y = ±50).
- `plv_folha_s` (origem no eixo em (0, −30, 0), ponta em y ≈ 0): levante girando em X de 0 a +1,25 rad.
- `plv_folha_n` (origem em (0, 30, 0)): levante girando em X de 0 a −1,25 rad.
- `plv_cancela_s/n`: braço listrado; origem no pivô do poste; levante girando em Y (ver INDICE).
- `plv_semaforo_luz_*`: um material por lâmpada (emissivo).
Uso: blender -b --factory-startup --python scripts/rascunho/ponte_levadica.py -- --saida <arquivo.blend>"""
import os
NOME, NOME_COLECAO = "ponte_levadica", "CENARIO_PONTE_LEVADICA"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())
import random
from mathutils import Matrix
rng = random.Random(11)

# ---------------- materiais ----------------
M_ASF = mat_pbr("plv_asfalto", "asphalt_02", tile=14, tint=(0.62, 0.64, 0.68))
M_CALC = mat_pbr("plv_calcada", "concrete_pavement", tile=8, tint=(0.88, 0.86, 0.82))
M_PISO = mat_pbr("plv_piso_cidade", "interlocking_concrete_pavers", tile=10, tint=(0.80, 0.78, 0.74))
M_PEDRA = mat_pbr("plv_pedra", "stone_wall", tile=10, tint=(0.80, 0.76, 0.70))
M_PEDRA_ESC = mat_pbr("plv_pedra_esc", "castle_wall_slates", tile=10, tint=(0.58, 0.56, 0.54))
M_TIJOLO = mat_pbr("plv_tijolo", "red_brick", tile=7, tint=(0.95, 0.88, 0.82))
M_GRAMA = mat_pbr("plv_grama", "leafy_grass", tile=18, tint=(0.62, 0.82, 0.48))
M_TELHA = mat_pbr("plv_telha", "red_slate_roof_tiles_01", tile=5)
FACH = [mat_pbr("plv_fach_tijolo", "red_brick", tile=7, tint=(0.92, 0.80, 0.74)),
        mat_pbr("plv_fach_reboco_creme", "white_plaster_rough_01", tile=9, tint=(0.96, 0.86, 0.66)),
        mat_pbr("plv_fach_reboco_azul", "white_plaster_rough_01", tile=9, tint=(0.62, 0.78, 0.88)),
        mat_pbr("plv_fach_reboco_verde", "clay_plaster", tile=9, tint=(0.72, 0.86, 0.70)),
        mat_pbr("plv_fach_tijolo_claro", "red_brick", tile=7, tint=(1.0, 0.95, 0.86)),
        mat_pbr("plv_fach_reboco_rosa", "white_plaster_rough_01", tile=9, tint=(0.95, 0.72, 0.68))]
M_ACO = mat_flat("plv_aco", (0.08, 0.36, 0.40), rough=0.45, metal=0.35, noise=0.2)
M_ACO_ESC = mat_flat("plv_aco_esc", (0.05, 0.20, 0.23), rough=0.5, metal=0.3)
M_AMAR = mat_flat("plv_amarelo", (0.95, 0.72, 0.05), rough=0.5)
M_PRETO = mat_flat("plv_preto", (0.03, 0.03, 0.035), rough=0.6)
M_BRANCO = mat_flat("plv_branco", (0.92, 0.92, 0.90), rough=0.5)
M_VERM = mat_flat("plv_vermelho", (0.80, 0.06, 0.05), rough=0.45)
M_VIDRO = mat_flat("plv_vidro", (0.10, 0.17, 0.24), rough=0.08, coat=1.0)
M_MOLD = mat_flat("plv_moldura", (0.94, 0.93, 0.89), rough=0.55)
M_FERRO = mat_flat("plv_ferro", (0.10, 0.10, 0.11), rough=0.45, metal=0.7)
M_AGUA = mat_flat("plv_agua", (0.03, 0.15, 0.17), rough=0.06, coat=1.0, noise=0.25, noise_scale=0.6)
M_TRONCO = mat_pbr("plv_tronco", "bark_brown_01", tile=3)
M_FOLHAS = [mat_flat("plv_folha_a", (0.18, 0.42, 0.12), rough=0.7, noise=0.3),
            mat_flat("plv_folha_b", (0.26, 0.50, 0.14), rough=0.7, noise=0.3),
            mat_flat("plv_folha_c", (0.14, 0.36, 0.16), rough=0.7, noise=0.3)]
M_TOLDOS = [mat_flat(f"plv_toldo_{i}", c, rough=0.7) for i, c in
            enumerate([(0.85, 0.20, 0.15), (0.10, 0.45, 0.30), (0.95, 0.60, 0.10), (0.15, 0.30, 0.65)])]
M_MORRO = mat_pbr("plv_morro", "aerial_grass_rock", tile=120, tint=(0.70, 0.86, 0.62))
M_LUZ = mat_flat("plv_lampada", (1.0, 0.95, 0.80), emit=(1.0, 0.9, 0.7), emit_str=1.5)

RIO_Y = 50.0      # cais em y = ±50
AGUA_Z = -7.0
PIV = 30.0        # eixo das folhas em y = ±30
PISTA = 12.0      # pista em x ±12
CALC = 18.0       # calçada até x ±18

# ---------------- chão, água, cais ----------------
bloco("plv_agua", (-700, -RIO_Y, AGUA_Z - 2), (700, RIO_Y, AGUA_Z), M_AGUA, bev=0)
bloco("plv_leito", (-700, -RIO_Y, -30), (700, RIO_Y, AGUA_Z - 2), M_PEDRA_ESC, bev=0)
for s in (-1, 1):
    y0, y1 = sorted((s * RIO_Y, s * 700))
    bloco(f"plv_chao_{'n' if s > 0 else 's'}", (-700, y0, -14), (700, y1, -0.02), M_PISO, bev=0)
    # muro do cais (pedra) com coroamento e gradil
    yc = s * RIO_Y
    bloco(f"plv_cais_{'n' if s > 0 else 's'}", (-700, min(yc, yc - s * 1.5), -14), (700, max(yc, yc - s * 1.5), 0.0), M_PEDRA, bev=0)
    for xa, xb, q in ((-700, -24, "o"), (24, 700, "l")):
        bloco(f"plv_cais_coroa_{'n' if s > 0 else 's'}_{q}", (xa, min(yc, yc - s * 2.2), 0.0), (xb, max(yc, yc - s * 2.2), 0.5), M_PEDRA_ESC, bev=0.05)
    gr = []
    for x in range(-600, 601, 3):
        if abs(x) < 24:
            continue
        gr.append(((x - 0.08, yc - s * 1.0 - 0.08, 0.5), (x + 0.08, yc - s * 1.0 + 0.08, 3.4)))
    for xa, xb in ((-600, -24), (24, 600)):
        gr.append(((xa, yc - s * 1.0 - 0.12, 3.3), (xb, yc - s * 1.0 + 0.12, 3.6)))
        gr.append(((xa, yc - s * 1.0 - 0.06, 1.8), (xb, yc - s * 1.0 + 0.06, 1.95)))
    boxes(f"plv_gradil_cais_{'n' if s > 0 else 's'}", gr, M_FERRO, C)
    # escadas de pedra e argolas no cais (detalhe)
    for xe in (-160, 140):
        bloco(f"plv_escada_cais_{xe}_{s}", (xe, min(yc, yc - s * 0.6), AGUA_Z), (xe + 6, max(yc, yc - s * 0.6), -0.5), M_PEDRA_ESC, bev=0.05)

# ---------------- avenida (pista, calçadas, faixas) ----------------
for s in (-1, 1):
    tag = "n" if s > 0 else "s"
    y0, y1 = sorted((s * PIV, s * 700))
    bloco(f"plv_pista_{tag}", (-PISTA, y0, -0.3), (PISTA, y1, 0.0), M_ASF, bev=0)
    for sx in (-1, 1):
        bloco(f"plv_calcada_{tag}_{'e' if sx > 0 else 'd'}", (min(sx * PISTA, sx * CALC), y0, -0.3),
              (max(sx * PISTA, sx * CALC), y1, 0.35), M_CALC, bev=0.04)
    fx = []
    yy = s * (PIV + 2)
    while abs(yy) < 690:
        fx.append(((-0.25, yy, 0.0), (0.25, yy + s * 5, 0.03)))
        yy += s * 9
    for sx in (-1, 1):
        fx.append(((sx * (PISTA - 0.7) - 0.15, y0, 0.0), (sx * (PISTA - 0.7) + 0.15, y1, 0.03)))
    # faixa de pedestres antes da ponte
    for k in range(-5, 6):
        fx.append(((k * 2.0 - 0.6, s * 62 - 2.5, 0.0), (k * 2.0 + 0.6, s * 62 + 2.5, 0.03)))
    boxes(f"plv_faixas_{tag}", fx, M_BRANCO, C)
    # linha de PARE amarela
    bloco(f"plv_linha_pare_{tag}", (-PISTA, s * 57 - 0.4, 0.0), (PISTA, s * 57 + 0.4, 0.035), M_AMAR, bev=0)

# ---------------- pilares de pedra das folhas ----------------
for s in (-1, 1):
    tag = "n" if s > 0 else "s"
    y0, y1 = sorted((s * (PIV - 2), s * RIO_Y))
    bloco(f"plv_pilar_{tag}", (-24, y0, -14), (24, y1, -0.3), M_PEDRA, bev=0.1)
    # quebra-mar (bico) de pedra virado para a corrente
    poly_prism(f"plv_pilar_bico_{tag}_l", [(-24, y0), (-31, (y0 + y1) / 2), (-24, y1)], -14, -1.5, M_PEDRA_ESC, C)
    poly_prism(f"plv_pilar_bico_{tag}_r", [(24, y1), (31, (y0 + y1) / 2), (24, y0)], -14, -1.5, M_PEDRA_ESC, C)
    # faixa de cantaria e marcas d'água
    bloco(f"plv_pilar_cinta_{tag}", (-24.3, y0 - 0.3, -2.0), (24.3, y1 + 0.3, -1.2), M_PEDRA_ESC, bev=0.05)

# ---------------- folhas levadiças ----------------
def folha(tag, s):
    """s = −1 (sul) ou +1 (norte). Construída deitada; depois a origem vai para o eixo."""
    ya, yb = s * PIV, s * 0.12            # eixo -> ponta
    y0, y1 = sorted((ya, yb))
    parts = []
    parts.append(box("_d", (-PISTA, y0, -0.9), (PISTA, y1, 0.0), M_ASF, C))
    for sx in (-1, 1):
        parts.append(box("_c", (min(sx * PISTA, sx * 15), y0, -0.9), (max(sx * PISTA, sx * 15), y1, 0.35), M_CALC, C))
    aco = []
    for sx in (-1, 1):
        xa, xb = sorted((sx * 15, sx * 16.2))
        aco.append(((xa, y0, -3.2), (xb, y1, 3.2)))                   # viga-parapeito
        aco.append(((min(sx * 14.6, sx * 16.6), y0, 3.0), (max(sx * 14.6, sx * 16.6), y1, 3.5)))   # aba superior
        aco.append(((min(sx * 14.6, sx * 16.6), y0, -3.4), (max(sx * 14.6, sx * 16.6), y1, -2.9)))  # aba inferior
        n = int(PIV / 2.5)
        for k in range(n + 1):                                         # nervuras verticais
            yk = ya + (yb - ya) * k / n
            aco.append(((min(sx * 14.8, sx * 16.4), yk - 0.18, -3.0), (max(sx * 14.8, sx * 16.4), yk + 0.18, 3.0)))
    for k in range(int(PIV / 3) + 1):                                  # transversinas embaixo
        yk = ya + (yb - ya) * k / int(PIV / 3)
        aco.append(((-15, yk - 0.4, -2.6), (15, yk + 0.4, -0.9)))
    aco.append(((-15, y0, -1.6), (15, y1, -0.9)))                     # chapa de fundo
    parts.append(boxes("_a", aco, M_ACO, C, bev=0.03))
    escur = [((-15.0, y0, -2.6), (-14.4, y1, -0.9)), ((14.4, y0, -2.6), (15.0, y1, -0.9))]
    parts.append(boxes("_e", escur, M_ACO_ESC, C))
    rebites = []
    for sx in (-1, 1):
        for k in range(int(PIV / 1.25)):
            yk = ya + (yb - ya) * (k + 0.5) / int(PIV / 1.25)
            for zz in (2.6, -2.5):
                xo = sx * 14.92
                rebites.append(((xo - 0.08, yk - 0.08, zz - 0.08), (xo + 0.08, yk + 0.08, zz + 0.08)))
    parts.append(boxes("_r", rebites, M_ACO_ESC, C))
    # ponta: friso amarelo e preto (zebrado) + junta de dentes
    zeb = [];
    for k in range(-12, 12):
        zeb.append(((k * 1.25, min(yb, yb - s * 0.6), 0.0), (k * 1.25 + 0.62, max(yb, yb - s * 0.6), 0.04)))
    parts.append(boxes("_z", zeb, M_AMAR, C))
    parts.append(box("_zp", (-PISTA, min(yb, yb - s * 0.6), -0.02), (PISTA, max(yb, yb - s * 0.6), 0.02), M_PRETO, C))
    # faixa central tracejada na folha
    fx = []
    yy = ya
    while abs(yy) > 4:
        fx.append(((-0.25, min(yy, yy - s * 5), 0.0), (0.25, max(yy, yy - s * 5), 0.03)))
        yy -= s * 9
    parts.append(boxes("_f", fx, M_BRANCO, C))
    # guarda-corpo de pedestre no lado de dentro da viga
    gc = []
    for sx in (-1, 1):
        for k in range(int(PIV / 2) + 1):
            yk = ya + (yb - ya) * k / int(PIV / 2)
            gc.append(((sx * 14.7 - 0.07, yk - 0.07, 0.35), (sx * 14.7 + 0.07, yk + 0.07, 3.0)))
        gc.append(((sx * 14.7 - 0.1, y0, 2.9), (sx * 14.7 + 0.1, y1, 3.05)))
    parts.append(boxes("_g", gc, M_FERRO, C))
    ob = join(parts, f"plv_folha_{tag}")
    ob.data.transform(Matrix.Translation((0, -ya, 0)))
    ob.location = (0, ya, 0)
    return ob

folha("s", -1)
folha("n", 1)
# tampas da junta no eixo (fixas) e fosso escuro atrás do eixo
for s in (-1, 1):
    tag = "n" if s > 0 else "s"
    bloco(f"plv_junta_{tag}", (-16.5, min(s * PIV, s * (PIV + 1.2)), -0.8), (16.5, max(s * PIV, s * (PIV + 1.2)), 0.02), M_ACO_ESC, bev=0.02)
    y0, y1 = sorted((s * (PIV + 1.2), s * RIO_Y))
    bloco(f"plv_pista_pilar_{tag}", (-PISTA, y0, -0.9), (PISTA, y1, 0.0), M_ASF, bev=0)
    for sx in (-1, 1):
        bloco(f"plv_calcada_pilar_{tag}_{sx}", (min(sx * PISTA, sx * 16), y0, -0.9), (max(sx * PISTA, sx * 16), y1, 0.35), M_CALC, bev=0.03)

# ---------------- torres de tijolo nos cantos dos pilares ----------------
def torre(nome, cx, cy):
    tw = 3.6
    bloco(f"{nome}_base", (cx - tw - 0.5, cy - tw - 0.5, -0.3), (cx + tw + 0.5, cy + tw + 0.5, 2.0), M_PEDRA_ESC, bev=0.08)
    bloco(f"{nome}_corpo", (cx - tw, cy - tw, 2.0), (cx + tw, cy + tw, 24.0), M_TIJOLO, bev=0.05)
    bloco(f"{nome}_cornija", (cx - tw - 0.4, cy - tw - 0.4, 23.6), (cx + tw + 0.4, cy + tw + 0.4, 24.6), M_PEDRA, bev=0.06)
    # cabine de vidro do operador
    bloco(f"{nome}_cabine_piso", (cx - tw - 0.3, cy - tw - 0.3, 24.6), (cx + tw + 0.3, cy + tw + 0.3, 25.2), M_PEDRA, bev=0.04)
    bloco(f"{nome}_cabine_vidro", (cx - tw + 0.2, cy - tw + 0.2, 25.2), (cx + tw - 0.2, cy + tw - 0.2, 30.0), M_VIDRO, bev=0.02)
    mon = []
    for dx in (-1, 1):
        for dy in (-1, 1):
            mon.append(((cx + dx * (tw - 0.2) - 0.3, cy + dy * (tw - 0.2) - 0.3, 25.2), (cx + dx * (tw - 0.2) + 0.3, cy + dy * (tw - 0.2) + 0.3, 30.0)))
    mon.append(((cx - tw, cy - tw, 27.4), (cx + tw, cy + tw, 27.7)))
    boxes(f"{nome}_cabine_montantes", mon, M_MOLD, C)
    tel = cyl(f"{nome}_telhado", 0, 0, 30.0, 35.5, tw * 1.55, 0.0, M_TELHA, C, seg=4, smooth=False)
    tel.rotation_euler = (0, 0, math.pi / 4); tel.location = (cx, cy, 0)
    cyl(f"{nome}_ponta", cx, cy, 35.3, 37.0, 0.18, 0.05, M_FERRO, C, seg=8)
    # janelas estreitas nas 4 faces
    jv, jm = [], []
    for zz in (6.0, 12.0, 18.0):
        for ax, sgn in (("x", -1), ("x", 1), ("y", -1), ("y", 1)):
            if ax == "x":
                xo = cx + sgn * tw
                jm.append(((min(xo, xo + sgn * 0.25), cy - 0.9, zz - 0.25), (max(xo, xo + sgn * 0.25), cy + 0.9, zz + 3.25)))
                jv.append(((min(xo, xo + sgn * 0.12), cy - 0.6, zz), (max(xo, xo + sgn * 0.12), cy + 0.6, zz + 3.0)))
            else:
                yo = cy + sgn * tw
                jm.append(((cx - 0.9, min(yo, yo + sgn * 0.25), zz - 0.25), (cx + 0.9, max(yo, yo + sgn * 0.25), zz + 3.25)))
                jv.append(((cx - 0.6, min(yo, yo + sgn * 0.12), zz), (cx + 0.6, max(yo, yo + sgn * 0.12), zz + 3.0)))
    boxes(f"{nome}_janelas_moldura", jm, M_PEDRA, C)
    boxes(f"{nome}_janelas_vidro", jv, M_VIDRO, C)
    cyl(f"{nome}_luz", cx, cy, 37.0, 37.6, 0.25, None, M_VERM, C, seg=12)

for i, (cx, cy) in enumerate([(-20.0, -38.0), (20.0, -38.0), (-20.0, 38.0), (20.0, 38.0)]):
    torre(f"plv_torre_{i}", cx, cy)
# placa com o nome da ponte na torre sul-direita
M_PLACA = mat_flat("plv_placa", (0.10, 0.22, 0.18), rough=0.5)
M_LETRA = mat_flat("plv_letra", (0.95, 0.85, 0.50), rough=0.4, metal=0.6)
bloco("plv_placa_nome", (-16.4, -41.6, 13.6), (-16.15, -34.4, 16.8), M_PLACA, bev=0.05)
t = text_obj("plv_placa_texto", "PONTE DO\nRIO CLARO", 0.95, (-16.1, -38.0, 15.2), (math.pi / 2, 0, math.pi / 2), M_LETRA, C,
             font=serif_font(), extrude=0.03)

# ---------------- cancelas e semáforos ----------------
M_LUZ_SEM = {}
for s in (-1, 1):
    tag = "n" if s > 0 else "s"
    yc = s * 56.0
    px = -s * (PISTA + 2.0)                  # poste à direita de quem chega
    bloco(f"plv_cancela_poste_{tag}", (px - 0.7, yc - 0.7, 0.35), (px + 0.7, yc + 0.7, 4.2), M_BRANCO, bev=0.15)
    arm = []
    L = 2 * PISTA + 0.5
    for k in range(10):
        xa = px + s * (k * L / 10); xb = px + s * ((k + 1) * L / 10)
        arm.append(((min(xa, xb), yc - 0.22, 3.4), (max(xa, xb), yc + 0.22, 3.9)))
    a1 = boxes(f"plv_cancela_{tag}", arm[0::2], M_VERM, C, bev=0.03)
    a2 = boxes("_cb", arm[1::2], M_BRANCO, C, bev=0.03)
    a = join([a1, a2], f"plv_cancela_{tag}")
    a.data.transform(Matrix.Translation((-px, -yc, -3.65))); a.location = (px, yc, 3.65)
    # semáforos dos dois lados
    for sx in (-1, 1):
        sxp = sx * (PISTA + 3.5)
        cyl(f"plv_semaforo_poste_{tag}_{sx}", sxp, yc + s * 3, 0.35, 9.5, 0.22, None, M_FERRO, C, seg=12)
        bloco(f"plv_semaforo_caixa_{tag}_{sx}", (sxp - 0.8, yc + s * 3 - 0.5, 6.2), (sxp + 0.8, yc + s * 3 + 0.5, 9.8), M_PRETO, bev=0.15)
        for j, (cor, z) in enumerate([((1, 0.08, 0.05), 9.0), ((1, 0.7, 0.05), 8.0), ((0.1, 1, 0.3), 7.0)]):
            nm = f"plv_semaforo_luz_{tag}_{sx}_{j}"
            ml = mat_flat(nm, tuple(c * 0.3 for c in cor), rough=0.3, emit=cor, emit_str=6.0 if j == 0 else 0.0)
            sphere(nm, (sxp, yc + s * 3 + s * 0.52, z), 0.38, ml, C, sub=2, scale=(1, 0.5, 1))
    # placa de aviso
    bloco(f"plv_aviso_poste_{tag}", (-s * (PISTA + 5.5) - 0.12, yc + s * 14 - 0.12, 0.35), (-s * (PISTA + 5.5) + 0.12, yc + s * 14 + 0.12, 7.0), M_FERRO, bev=0)
    bloco(f"plv_aviso_{tag}", (-s * (PISTA + 5.5) - 2.6, yc + s * 14 - 0.08, 7.0), (-s * (PISTA + 5.5) + 2.6, yc + s * 14 + 0.08, 9.6), M_AMAR, bev=0.1)
    text_obj(f"plv_aviso_texto_{tag}", "PONTE MÓVEL\nPARE NO SINAL", 0.62, (-s * (PISTA + 5.5), yc + s * 14 + s * 0.12, 8.3),
             (math.pi / 2, 0, 0 if s < 0 else math.pi), M_PRETO, C, font=sans_font(), extrude=0.0)

# ---------------- prédios ----------------
def predio(nome, x0, x1, y0, y1, h, fach, frente):
    """frente: lista de faces com janelas: 'x-', 'x+', 'y-', 'y+'."""
    bloco(f"{nome}", (x0, y0, -0.05), (x1, y1, h), fach, bev=0.06)
    bloco(f"{nome}_cornija", (x0 - 0.5, y0 - 0.5, h - 0.2), (x1 + 0.5, y1 + 0.5, h + 0.8), M_MOLD, bev=0.08)
    bloco(f"{nome}_platibanda", (x0 + 0.3, y0 + 0.3, h + 0.8), (x1 - 0.3, y1 - 0.3, h + 1.6), fach, bev=0.04)
    vid, mol, peit = [], [], []
    for f in frente:
        ax, sg = f[0], (1 if f[1] == "+" else -1)
        a0, a1 = (y0, y1) if ax == "x" else (x0, x1)
        w = a1 - a0
        n = max(1, int((w - 2) / 4.6))
        step = w / n
        z = 7.0
        while z + 3.6 < h - 1.0:
            for k in range(n):
                c = a0 + step * (k + 0.5)
                if ax == "x":
                    xo = x1 if sg > 0 else x0
                    mol.append(((min(xo, xo + sg * 0.3), c - 1.4, z - 0.3), (max(xo, xo + sg * 0.3), c + 1.4, z + 3.6)))
                    vid.append(((min(xo, xo + sg * 0.36), c - 1.05, z), (max(xo, xo + sg * 0.36), c + 1.05, z + 3.2)))
                    peit.append(((min(xo, xo + sg * 0.55), c - 1.5, z - 0.5), (max(xo, xo + sg * 0.55), c + 1.5, z - 0.2)))
                else:
                    yo = y1 if sg > 0 else y0
                    mol.append(((c - 1.4, min(yo, yo + sg * 0.3), z - 0.3), (c + 1.4, max(yo, yo + sg * 0.3), z + 3.6)))
                    vid.append(((c - 1.05, min(yo, yo + sg * 0.36), z), (c + 1.05, max(yo, yo + sg * 0.36), z + 3.2)))
                    peit.append(((c - 1.5, min(yo, yo + sg * 0.55), z - 0.5), (c + 1.5, max(yo, yo + sg * 0.55), z - 0.2)))
            z += 5.6
        # térreo: loja com vitrine e toldo
        if ax == "x":
            xo = x1 if sg > 0 else x0
            vid.append(((min(xo, xo + sg * 0.36), a0 + 1.5, 0.6), (max(xo, xo + sg * 0.36), a1 - 1.5, 4.6)))
            mol.append(((min(xo, xo + sg * 0.3), a0 + 1.2, 0.3), (max(xo, xo + sg * 0.3), a1 - 1.2, 5.0)))
            bloco(f"{nome}_toldo_{f}", (min(xo, xo + sg * 2.6), a0 + 1.0, 5.0), (max(xo, xo + sg * 2.6), a1 - 1.0, 5.5),
                  M_TOLDOS[rng.randrange(4)], bev=0.06)
        else:
            yo = y1 if sg > 0 else y0
            vid.append(((a0 + 1.5, min(yo, yo + sg * 0.36), 0.6), (a1 - 1.5, max(yo, yo + sg * 0.36), 4.6)))
            mol.append(((a0 + 1.2, min(yo, yo + sg * 0.3), 0.3), (a1 - 1.2, max(yo, yo + sg * 0.3), 5.0)))
            bloco(f"{nome}_toldo_{f}", (a0 + 1.0, min(yo, yo + sg * 2.6), 5.0), (a1 - 1.0, max(yo, yo + sg * 2.6), 5.5),
                  M_TOLDOS[rng.randrange(4)], bev=0.06)
    if mol:
        boxes(f"{nome}_molduras", mol, M_MOLD, C)
        boxes(f"{nome}_vidros", vid, M_VIDRO, C)
        boxes(f"{nome}_peitoris", peit, M_MOLD, C)

pi = 0
# ao longo da avenida (fachadas viradas para a pista)
for s in (-1, 1):
    y = s * 60.0
    while abs(y) < 420:
        L = rng.uniform(18, 30)
        ya, yb = sorted((y, y + s * L))
        for sx in (-1, 1):
            x0, x1 = (CALC + 0.5, CALC + rng.uniform(16, 24)) if sx > 0 else (-CALC - rng.uniform(16, 24), -CALC - 0.5)
            fr = ["x-" if sx > 0 else "x+"]
            if abs(ya if s > 0 else yb) < 70:
                fr.append("y-" if s > 0 else "y+")
            predio(f"plv_predio_{pi}", x0, x1, ya, yb, rng.choice([18, 23.6, 29.2, 34.8, 40.4]), FACH[rng.randrange(len(FACH))], fr)
            pi += 1
        y += s * (L + rng.uniform(1.0, 3.0))
# ao longo do cais (fachadas viradas para o rio)
for s in (-1, 1):
    for sx in (-1, 1):
        x = sx * 44.0
        while abs(x) < 330:
            L = rng.uniform(18, 28)
            xa, xb = sorted((x, x + sx * L))
            y0, y1 = sorted((s * (RIO_Y + 12), s * (RIO_Y + 12 + rng.uniform(16, 22))))
            predio(f"plv_predio_{pi}", xa, xb, y0, y1, rng.choice([18, 23.6, 29.2, 34.8]), FACH[rng.randrange(len(FACH))],
                   ["y-" if s > 0 else "y+"])
            pi += 1
            x += sx * (L + rng.uniform(1.0, 3.0))
# rua do cais (asfalto) entre o cais e os prédios
for s in (-1, 1):
    y0, y1 = sorted((s * (RIO_Y + 2.2), s * (RIO_Y + 11.5)))
    bloco(f"plv_rua_cais_{'n' if s > 0 else 's'}", (-700, y0, -0.25), (700, y1, 0.0), M_ASF, bev=0)
# skyline ao fundo (prédios altos simples)
SKY = mat_pbr("plv_skyline", "concrete", tile=20, tint=(0.70, 0.74, 0.80))
sk = []
for s in (-1, 1):
    for k in range(40):
        x = rng.uniform(-420, 420); y = s * rng.uniform(440, 620)
        w = rng.uniform(18, 40); d = rng.uniform(18, 40); h = rng.uniform(40, 110)
        sk.append(((x - w / 2, y - d / 2, 0), (x + w / 2, y + d / 2, h)))
boxes("plv_skyline", sk, SKY, C)

# ---------------- postes e árvores na avenida ----------------
postes, lamp = [], []
arv_t, arv_f = [], [[], [], []]
for s in (-1, 1):
    y = s * 64.0
    while abs(y) < 400:
        for sx in (-1, 1):
            x = sx * (PISTA + 1.2)
            postes.append(cyl("_p", x, y, 0.35, 11.0, 0.2, 0.14, M_FERRO, C, seg=10))
            postes.append(box("_pb", (min(x, x - sx * 2.6), y - 0.12, 10.8), (max(x, x - sx * 2.6), y + 0.12, 11.1), M_FERRO, C))
            lamp.append(box("_l", (x - sx * 2.6 - 0.5, y - 0.35, 10.4), (x - sx * 2.6 + 0.5, y + 0.35, 10.8), M_LUZ, C))
            xt = sx * (CALC - 2.0)
            yt = y + s * 10
            arv_t.append(cyl("_t", xt, yt, 0.35, 5.5, 0.35, 0.25, M_TRONCO, C, seg=8))
            i = rng.randrange(3)
            for (dx, dy, dz, r) in [(0, 0, 7.6, 2.6), (1.3, 0.5, 6.6, 1.8), (-1.2, -0.6, 6.8, 1.9), (0.2, -1.1, 8.6, 1.7)]:
                arv_f[i].append(sphere("_f", (xt + dx, yt + dy, dz), r, M_FOLHAS[i], C, sub=2))
            bloco("_cant", (xt - 1.2, yt - 1.2, 0.35), (xt + 1.2, yt + 1.2, 0.6), M_PEDRA_ESC, bev=0.04, c=C).name = "_cant"
        y += s * 20.0
# postes ornamentais na ponte (sobre as vigas fixas do pilar)
for s in (-1, 1):
    for sx in (-1, 1):
        x, y = sx * 16.0, s * 44.0
        postes.append(cyl("_p", x, y, 0.35, 9.5, 0.22, 0.16, M_FERRO, C, seg=10))
        lamp.append(sphere("_l", (x, y, 10.0), 0.6, M_LUZ, C, sub=2))
join(postes, "plv_postes")
join(lamp, "plv_lampadas")
join(arv_t, "plv_arvores_tronco")
for i in range(3):
    join(arv_f[i], f"plv_arvores_copa_{i}")
cants = [o for o in C.objects if o.name.startswith("_cant")]
join(cants, "plv_canteiros")

# ---------------- morros no horizonte e barcos ----------------
mor = []
for k in range(26):
    a = k * math.tau / 26 + rng.uniform(-0.08, 0.08)
    r = rng.uniform(820, 980)
    mor.append(sphere("_m", (r * math.cos(a), r * math.sin(a), -40), rng.uniform(120, 220), M_MORRO, C, sub=3,
                      scale=(1.4, 1.4, 0.45)))
join(mor, "plv_morros")
M_BARCO = mat_flat("plv_barco", (0.85, 0.30, 0.12), rough=0.5)
for i, (bx, by) in enumerate([(-120.0, 40.0), (150.0, -42.0)]):
    bloco(f"plv_barco_{i}", (bx - 9, by - 3, AGUA_Z - 0.8), (bx + 9, by + 3, AGUA_Z + 1.6), M_BARCO, bev=0.6)
    bloco(f"plv_barco_cabine_{i}", (bx - 2, by - 2, AGUA_Z + 1.6), (bx + 4, by + 2, AGUA_Z + 4.4), M_BRANCO, bev=0.2)

# ---------------- câmeras ----------------
CC = coll("CAM_PONTE_LEVADICA")
cams = [
    ("cam_plv_avenida", (0.0, -150.0, 7.0), (0.0, 0.0, 6.0), 30),
    ("cam_plv_aereo", (-70.0, -175.0, 95.0), (0.0, 0.0, 0.0), 26),
    ("cam_plv_rio", (-120.0, -6.0, -3.0), (0.0, 0.0, 4.0), 28),
    ("cam_plv_borda", (5.0, -9.0, 4.5), (0.0, 8.0, -7.0), 18),
    ("cam_plv_agua", (8.0, -18.0, -5.5), (0.0, 0.0, 6.0), 20),
]
for nome, p, t, lente in cams:
    cd = bpy.data.cameras.new(nome); cd.lens = lente; cd.clip_end = 3000.0
    ob = bpy.data.objects.new(nome, cd); CC.objects.link(ob)
    ob.location = p
    ob.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()

fim("Cenarios",
    "Avenida de cidade sobre rio largo com ponte levadiça de duas folhas de aço (plv_folha_s/n giráveis), pilares de pedra, "
    "4 torres de tijolo com cabine de vidro, cancelas, semáforos, prédios com lojas, cais com gradil, postes, árvores e morros.",
    ("ponte", "levadiça", "rio", "avenida", "cidade", "cenario"))
