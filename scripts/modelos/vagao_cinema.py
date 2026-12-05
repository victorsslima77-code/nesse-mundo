"""VAGÃO CINEMA por dentro (episódio do trem): mesma casca dos vagões (_vagao.py, 56 × 11,2, janelas com céu falso
entreabertas por cortinas pesadas, teto abobadado; piso em z = 0). Tela de cinema luminosa na frente (−Y, y = −19,2)
emoldurada por cortinas vermelhas e caixas de som, 6 fileiras × 2 colunas de poltronas vermelhas em degraus suaves com
frisos dourados iluminados no corredor central livre (x ±2,2; vagas vc_seat_slot_r_c), baldes de pipoca listrados e
copos de refrigerante, projetor de rolos pendurado no teto ao fundo, máquina de pipoca e cartazes de filme no vestíbulo
traseiro, arandelas douradas entre as janelas. Origem no centro do piso; espectadores olham para −Y."""
import os
NOME, NOME_COLECAO = "vagao_cinema", "CENARIO_VAGAO_CINEMA"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())
exec(open(os.path.join(_M, "_vagao.py"), encoding="utf-8").read())
rnd = random.Random(47)

TX_TR = os.path.join(TXR, "trem")

M_CARPETE = mat_tex("vc_carpete", os.path.join(TX_TR, "carpete_cinema.png"), rough=0.92)
M_LAMBRI = mat_pbr("vc_lambri", "dark_wooden_planks", tile=5, tint=(0.45, 0.24, 0.16), tint_fac=0.65)
M_PAREDE = mat_tex("vc_parede", os.path.join(TX_TR, "parede_cinema.png"), rough=0.82)
M_TETO = mat_tex("vc_teto", os.path.join(TX_TR, "teto_cinema.png"), rough=0.88)
M_NERV = mat_pbr("vc_nervura", "dark_wooden_planks", tile=5, tint=(0.35, 0.18, 0.12), tint_fac=0.7)
M_PORTA = mat_flat("vc_porta", (0.28, 0.10, 0.12), rough=0.48)
M_OURO = mat_flat("vc_ouro", (0.86, 0.64, 0.22), rough=0.30, metal=0.85)
M_VELUDO = mat_flat("vc_veludo", (0.56, 0.06, 0.08), rough=0.82)
M_VELUDO_ESC = mat_flat("vc_veludo_esc", (0.34, 0.04, 0.06), rough=0.86)
M_PRETO = mat_flat("vc_preto", (0.06, 0.06, 0.075), rough=0.45)
M_METAL = mat_flat("vc_metal", (0.32, 0.34, 0.38), rough=0.35, metal=0.75)
M_ARANDELA = mat_flat("vc_arandela_luz", (1.0, 0.88, 0.62), rough=0.3, emit=(1.0, 0.80, 0.45), emit_str=3.2)
M_STEP_LUZ = mat_flat("vc_degrau_luz", (1.0, 0.82, 0.38), rough=0.25, emit=(1.0, 0.78, 0.30), emit_str=2.5)
M_PROJ_LUZ = mat_flat("vc_proj_lente", (0.85, 0.94, 1.0), rough=0.1, emit=(0.80, 0.92, 1.0), emit_str=5.0)
M_PIPOCA_BALDE = mat_tex("vc_balde_pipoca", os.path.join(TX_TR, "balde_pipoca.png"), rough=0.55)
M_PIPOCA = mat_flat("vc_pipoca", (0.94, 0.84, 0.46), rough=0.75)
M_COPO = mat_flat("vc_copo", (0.14, 0.42, 0.78), rough=0.45)
M_BRANCO = mat_flat("vc_branco", (0.90, 0.89, 0.85), rough=0.5)
M_VIDRO_M = mat_flat("vc_vidro_maq", (0.82, 0.90, 0.95), rough=0.03, alpha=0.10)

casca("vc", M_CARPETE, M_LAMBRI, M_PAREDE, M_TETO, M_NERV, M_NERV, M_PORTA, M_OURO, z_baixo=3.6, semente=11)
uv_mundo(C.objects["vc_piso"], 6.0)

# Friso dourado ao longo das paredes (z = 3.6)
for lado in (1, -1):
    x0, x1 = (XI - 0.14, XI) if lado > 0 else (-XI, -XI + 0.14)
    for y0, y1 in menos([(y - PW / 2, y + PW / 2) for y in YP], -L2, L2):
        bloco(f"vc_friso_{lado}", (x0, y0, 3.52), (x1, y1, 3.72), M_OURO, 0.03)

# Cortinas pesadas de veludo emoldurando cada janela espacial (deixando faixa central de ~1.5 aberta para ver o espaço!)
for lado in (1, -1):
    l = "d" if lado > 0 else "e"
    xc0, xc1 = (XI - 0.55, XI - 0.08) if lado > 0 else (-XI + 0.08, -XI + 0.55)
    for i, y in enumerate(YJ, start=1):
        # Varão dourado acima da janela
        bloco(f"vc_varao_{l}_{i}", (xc0, y - 2.15, ZW1 + 0.25), (xc1, y + 2.15, ZW1 + 0.45), M_OURO, 0.04)
        # Duas bandas de cortina com dobras (cobrem as bordas da janela, deixam ver as estrelas no centro)
        for s in (-1, 1):
            for p in range(3):
                yp = y + s * (1.12 + p * 0.32)
                bloco(f"vc_cortina_{l}_{i}_{s}_{p}", (xc0 + 0.05 * (p % 2), yp - 0.18, 3.65), (xc1, yp + 0.18, ZW1 + 0.28), M_VELUDO if p % 2 == 0 else M_VELUDO_ESC, 0.08)

# Arandelas douradas entre as janelas
for lado in (1, -1):
    l = "d" if lado > 0 else "e"
    xw = lado * (XI - 0.12)
    for k, y in enumerate((-12.9, -7.72, -2.57, 2.57, 7.72, 12.9)):
        bloco(f"vc_aran_base_{l}_{k}", (xw - lado * 0.18, y - 0.22, 6.2), (xw + lado * 0.06, y + 0.22, 7.1), M_OURO, 0.04)
        bloco(f"vc_aran_luz_{l}_{k}", (xw - lado * 0.42, y - 0.28, 6.55), (xw - lado * 0.12, y + 0.28, 7.45), M_ARANDELA, 0.08)

# ---------------- palco + tela de cinema na frente (y = -19.2, face para +Y) ----------------
YT = -19.2
bloco("vc_palco", (-XI + 0.05, YT - 0.4, 0), (XI - 0.05, YT + 3.2, 1.35), M_LAMBRI, 0.06)
bloco("vc_palco_borda", (-XI + 0.05, YT + 3.05, 1.25), (XI - 0.05, YT + 3.28, 1.42), M_OURO, 0.03)
bloco("vc_palco_led", (-XI + 0.2, YT + 3.22, 1.18), (XI - 0.2, YT + 3.30, 1.30), M_STEP_LUZ, 0.02)
# Parede/moldura escura atrás da tela
bloco("vc_tela_fundo", (-XI + 0.05, YT - 0.35, 1.35), (XI - 0.05, YT + 0.05, 11.2), M_PRETO, 0.04)
bloco("vc_tela_moldura", (-4.75, YT + 0.02, 2.85), (4.75, YT + 0.20, 9.75), M_OURO, 0.06)
img("vc_tela", (-4.50, YT + 0.16, 3.10), (4.50, YT + 0.26, 9.50), os.path.join(TX_TR, "tela_cinema.png"), "xz", rough=0.45, emit=1.55, flip=True)
# Cortinas de palco laterais + sanefa no topo
for s in (-1, 1):
    for p in range(4):
        xp = s * (4.65 + p * 0.26)
        bloco(f"vc_palco_cort_{s}_{p}", (xp - 0.16, YT + 0.08, 1.35), (xp + 0.16, YT + 0.65 - 0.08 * (p % 2), 10.6), M_VELUDO if p % 2 == 0 else M_VELUDO_ESC, 0.08)
bloco("vc_sanefa", (-XI + 0.05, YT + 0.10, 9.8), (XI - 0.05, YT + 0.78, 11.1), M_VELUDO, 0.12)
bloco("vc_sanefa_friso", (-XI + 0.05, YT + 0.65, 9.72), (XI - 0.05, YT + 0.82, 9.95), M_OURO, 0.04)
# Caixas de som nos cantos do palco
for s in (-1, 1):
    xs = s * 4.55
    bloco(f"vc_som_{s}", (xs - 0.72, YT + 0.9, 1.35), (xs + 0.72, YT + 2.2, 4.2), M_PRETO, 0.08)
    for zc, rc in ((2.15, 0.45), (3.35, 0.34)):
        fal = cyl(f"vc_som_cone_{s}_{zc}", 0, 0, -0.06, 0.06, rc, rc, M_METAL, C, seg=20)
        fal.rotation_euler = (math.pi / 2, 0, 0); fal.location = (xs, YT + 2.22, zc)

# ---------------- 6 fileiras × 2 colunas de poltronas em degraus suaves ----------------
# Corredor central livre: x = -2.15 a +2.15 (largura 4.3)
Y_ROWS = [-11.8, -6.4, -1.0, 4.4, 9.8, 15.2]
Z_RISER = [0.0, 0.0, 0.42, 0.84, 1.26, 1.68]
X_SEATS = [-3.85, 3.85]

for r, (y, zr) in enumerate(zip(Y_ROWS, Z_RISER)):
    # Degrau sob a fileira (nas duas laterais + patamar suave no corredor)
    if zr > 0.01:
        y_prev = y - 2.65
        y_next = 18.2 if r == len(Y_ROWS) - 1 else Y_ROWS[r + 1] - 2.65
        uv_mundo(bloco(f"vc_degrau_{r}", (-XI + 0.05, y_prev, 0.0), (XI - 0.05, y_next, zr), M_CARPETE, 0.04), 6.0, "auto")
        bloco(f"vc_degrau_led_{r}", (-2.1, y_prev - 0.04, zr - 0.12), (2.1, y_prev + 0.05, zr + 0.02), M_STEP_LUZ, 0.02)
    for c, x in enumerate(X_SEATS):
        # Poltrona de cinema estofada (largura total 3.0: ±1.5 -> x = ±2.35 a ±5.35, deixa corredor ±2.35 livre!)
        # Base metálica + assento + encosto alto + 2 braços com porta-copos
        bloco(f"vc_polt_base_{r}_{c}", (x - 1.15, y - 0.8, zr), (x + 1.15, y + 1.0, zr + 1.35), M_PRETO, 0.05)
        bloco(f"vc_polt_assento_{r}_{c}", (x - 1.12, y - 1.05, zr + 1.35), (x + 1.12, y + 1.05, zr + 2.10), M_VELUDO, 0.18)
        bloco(f"vc_polt_encosto_{r}_{c}", (x - 1.14, y + 0.72, zr + 1.90), (x + 1.14, y + 1.48, zr + 4.95), M_VELUDO, 0.22)
        bloco(f"vc_polt_cabeca_{r}_{c}", (x - 0.96, y + 0.62, zr + 4.25), (x + 0.96, y + 1.32, zr + 5.05), M_VELUDO_ESC, 0.18)
        for sa in (-1, 1):
            xa = x + sa * 1.28
            bloco(f"vc_polt_braco_{r}_{c}_{sa}", (xa - 0.22, y - 0.95, zr + 1.1), (xa + 0.22, y + 1.25, zr + 2.85), M_VELUDO_ESC, 0.12)
            # Porta-copo na ponta da frente do braço
            cyl(f"vc_porta_copo_{r}_{c}_{sa}", xa, y - 0.65, zr + 2.80, zr + 2.92, 0.18, 0.18, M_PRETO, C, seg=14)
        # Vaga para avatar sentado
        e = bpy.data.objects.new(f"vc_seat_slot_{r}_{c}", None)
        e.location = (x, y + 0.05, zr + 2.0); C.objects.link(e)
        # Copo de refrigerante em alguns porta-copos
        if (r + c) % 2 == 0:
            xa = x + (-1 if c == 1 else 1) * 1.28
            cyl(f"vc_copo_{r}_{c}", xa, y - 0.65, zr + 2.88, zr + 3.65, 0.14, 0.19, M_COPO, C, seg=14)
            cyl(f"vc_copo_tampa_{r}_{c}", xa, y - 0.65, zr + 3.65, zr + 3.74, 0.21, 0.21, M_BRANCO, C, seg=14)
            tube(f"vc_canudo_{r}_{c}", [(xa, y - 0.65, 3.72 + zr), (xa, y - 0.65, 4.10 + zr), (xa + 0.15, y - 0.55, 4.22 + zr)], 0.025, M_BRANCO, C, res=1)
        # Balde de pipoca listrado em 3 poltronas
        if (r, c) in ((0, 1), (2, 0), (4, 1)):
            bx, by, bz = x + 0.25, y - 0.15, zr + 2.10
            bal = cyl(f"vc_pipoca_balde_{r}_{c}", bx, by, bz, bz + 0.92, 0.34, 0.46, M_PIPOCA_BALDE, C, seg=24)
            me = bal.data; uvl = (me.uv_layers.get("UVMap") or me.uv_layers.new(name="UVMap")).data
            for p_ in me.polygons:
                for li in p_.loop_indices:
                    co = me.vertices[me.loops[li].vertex_index].co
                    ang = (math.atan2(co.y - by, co.x - bx) + math.pi) / (2 * math.pi)
                    uvl[li].uv = (ang, (co.z - bz) / 0.92)
            for j in range(10):
                a = j * 0.72
                rr = 0.0 if j < 2 else (0.16 if j < 5 else 0.28)
                sphere(f"vc_pipoca_grao_{r}_{c}_{j}", (bx + rr * math.cos(a), by + rr * math.sin(a), bz + 0.94 + (j % 3) * 0.10), 0.17, M_PIPOCA, C, sub=2)

# Degrau de descida no fundo (y = 18.2 a 21.0)
for k, (ya, yb, zh) in enumerate([(18.2, 19.2, 1.12), (19.2, 20.2, 0.56)]):
    uv_mundo(bloco(f"vc_degrau_tras_{k}", (-XI + 0.05, ya, 0), (XI - 0.05, yb, zh), M_CARPETE, 0.04), 6.0, "auto")

# ---------------- projetor de cinema suspenso no teto (y = 20.5, z = 10.6) ----------------
YPJ = 20.5
bloco("vc_proj_corpo", (-1.1, YPJ - 1.4, 10.2), (1.1, YPJ + 1.4, 11.7), M_METAL, 0.10)
bloco("vc_proj_suporte", (-0.18, YPJ - 0.18, 11.7), (0.18, YPJ + 0.18, ZAPICE - 0.05), M_PRETO, 0.03)
len_ = cyl("vc_proj_tubo", 0, 0, -0.55, 0.55, 0.38, 0.45, M_PRETO, C, seg=20)
len_.rotation_euler = (math.pi / 2, 0, 0); len_.location = (0, YPJ - 1.75, 10.95)
luz_ = cyl("vc_proj_lente", 0, 0, -0.05, 0.05, 0.32, 0.32, M_PROJ_LUZ, C, seg=20)
luz_.rotation_euler = (math.pi / 2, 0, 0); luz_.location = (0, YPJ - 2.30, 10.95)
# Dois rolos de filme no topo do projetor
for ry in (YPJ - 0.85, YPJ + 0.85):
    rolo = cyl(f"vc_proj_rolo_{ry}", 0, 0, -0.14, 0.14, 0.95, 0.95, M_OURO, C, seg=24)
    rolo.rotation_euler = (0, math.pi / 2, 0); rolo.location = (1.28, ry, 11.95)
    miol = cyl(f"vc_proj_fita_{ry}", 0, 0, -0.11, 0.11, 0.68, 0.68, M_PRETO, C, seg=20)
    miol.rotation_euler = (0, math.pi / 2, 0); miol.location = (1.28, ry, 11.95)

# ---------------- vestíbulo traseiro (+Y): carrinho/máquina de pipoca + cartazes ----------------
# Máquina de pipoca retrô no canto -X
bloco("vc_maq_base", (-5.2, 24.8, 0), (-2.6, 27.2, 3.2), M_VELUDO, 0.08)
bloco("vc_maq_faixa", (-5.25, 24.75, 2.95), (-2.55, 27.25, 3.28), M_OURO, 0.04)
bloco("vc_maq_vidro", (-5.05, 24.95, 3.28), (-2.75, 27.05, 6.2), M_VIDRO_M, 0.04)
for sx in (-5.08, -2.72):
    for sy in (24.92, 27.08):
        bloco(f"vc_maq_col_{sx}_{sy}", (sx - 0.08, sy - 0.08, 3.25), (sx + 0.08, sy + 0.08, 6.3), M_OURO, 0.02)
bloco("vc_maq_teto", (-5.25, 24.75, 6.2), (-2.55, 27.25, 6.85), M_VELUDO, 0.10)
# Panela dourada suspensa + pilha de pipocas granuladas dentro da máquina
cyl("vc_maq_panela", -3.9, 26.0, 4.9, 5.55, 0.55, 0.48, M_OURO, C, seg=18)
cyl("vc_maq_haste", -3.9, 26.0, 5.55, 6.2, 0.09, 0.09, M_METAL, C, seg=10)
pip_m = []
for px in (-4.6, -4.15, -3.7, -3.25):
    for py in (25.3, 25.8, 26.3, 26.75):
        h_ = 0.4 + 0.45 * (1.0 - min(1.0, math.hypot(px + 3.9, py - 26.0) / 1.3))
        pip_m.append(sphere("vc_maq_pip", (px + rnd.uniform(-0.1, 0.1), py + rnd.uniform(-0.1, 0.1), 3.45 + h_), 0.34, M_PIPOCA, C, sub=2))
join(pip_m, "vc_maq_pipoca_pilha")
# Cartaz de filme iluminado na parede traseira (+X)
bloco("vc_poster_mold", (2.4, 27.45, 3.8), (5.2, 27.70, 8.8), M_OURO, 0.05)
img("vc_poster", (2.58, 27.38, 4.0), (5.02, 27.50, 8.6), os.path.join(TX_TR, "tela_cinema.png"), "xz", rough=0.5, emit=0.35, flip=False)

# Luzinhas suaves no teto
for y in (-14.0, -4.0, 6.0, 16.0):
    for s in (-1, 1):
        sphere(f"vc_teto_luz_{y}_{s}", (s * 2.8, y, 12.9), 0.32, M_ARANDELA, C, sub=2, scale=(1, 1, 0.5))

# ---------------- câmeras e luzes de revisão ----------------
cameras("CAM_VAGAO_CINEMA", [
    ("cam_cn_corredor", (0.0, 17.5, 6.8), (0.0, -19.0, 5.6), 18),
    ("cam_cn_frente", (2.0, -15.5, 5.5), (-1.2, 10.0, 4.8), 18),
    ("cam_cn_poltronas", (-1.8, 8.5, 5.0), (3.8, -4.0, 3.2), 22),
    ("cam_cn_pipoca", (1.8, 17.5, 5.2), (-3.5, 26.0, 4.2), 22),
])
luzes_revisao([(0, y, 11.8) for y in (-14, -4, 6, 16, 23)], energia=650, cor=(1.0, 0.84, 0.62))

fim("Cenarios", "Vagão cinema por dentro (episódio do trem): tela iluminada com cortinas de veludo e caixas de som, 12 poltronas vermelhas em 6 fileiras com degraus e frisos dourados (vagas vc_seat_slot_r_c), corredor central livre, pipocas/copos, projetor de rolos no teto, máquina de pipoca e cortinas entreabertas revelando as janelas espaciais. 12 x 56,8 x 14,6.", ("trem", "vagao", "cinema", "interior"))
