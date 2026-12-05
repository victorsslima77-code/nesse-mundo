"""VAGÃO SALA DE AULA por dentro (episódio do trem): mesma casca dos vagões (_vagao.py, 56 × 11,2, janelas com céu
falso, teto abobadado; piso em z = 0). Lousa verde em suporte de madeira na frente (−Y, y = −19,2) voltada para +Y,
mesa do professor com globo, livros e maçã, 2 colunas × 5 fileiras de carteiras com cadeiras (vagas vs_desk_slot_r_c)
deixando corredor central livre (x ±2,4), cadernos/livros/lápis sobre as carteiras, estante de livros e relógio ao fundo,
lixeira, mochila e luminárias fluorescentes no teto. Origem no centro do piso; alunos olham para −Y."""
import os
NOME, NOME_COLECAO = "vagao_sala_aula", "CENARIO_VAGAO_SALA_AULA"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())
exec(open(os.path.join(_M, "_vagao.py"), encoding="utf-8").read())
rnd = random.Random(31)

TX_SA = os.path.join(TXR, "sala_aula")
TX_TR = os.path.join(TXR, "trem")

M_PISO = mat_tex("vs_piso", os.path.join(TX_SA, "piso.png"), rough=0.45)
M_BARRA = mat_tex("vs_barra", os.path.join(TXR, "reboco", "aqua.png"), rough=0.6)
M_PAREDE = mat_tex("vs_parede", os.path.join(TXR, "reboco", "creme.png"), rough=0.85)
M_TETO = mat_tex("vs_teto", os.path.join(TXR, "reboco", "creme.png"), rough=0.9)
M_MAD = mat_pbr("vs_madeira", "wood_planks", tile=4, tint=(0.94, 0.76, 0.52))
M_MAD_ESC = mat_pbr("vs_madeira_esc", "medieval_wood", tile=5, tint=(0.72, 0.54, 0.38), tint_fac=0.55)
M_METAL = mat_flat("vs_metal", (0.18, 0.30, 0.50), rough=0.38, metal=0.45)
M_PORTA = mat_flat("vs_porta", (0.30, 0.48, 0.60), rough=0.45)
M_BRANCO = mat_flat("vs_branco", (0.90, 0.89, 0.86), rough=0.45)
M_PRETO = mat_flat("vs_preto", (0.07, 0.07, 0.08), rough=0.45)
M_LUZ = mat_flat("vs_luminaria", (1.0, 0.97, 0.90), rough=0.3, emit=(1.0, 0.95, 0.86), emit_str=2.6)
M_GLOBO_MAR = mat_flat("vs_globo", (0.20, 0.50, 0.82), rough=0.4)
M_GLOBO_TER = mat_flat("vs_globo_terra", (0.26, 0.62, 0.28), rough=0.5)
M_MACA = mat_flat("vs_maca", (0.82, 0.12, 0.10), rough=0.35, coat=0.4)
M_LIXO = mat_flat("vs_lixo", (0.32, 0.36, 0.40), rough=0.45, metal=0.5)
M_MOCHILA = mat_flat("vs_mochila", (0.78, 0.22, 0.18), rough=0.65)
M_PAPEL = mat_flat("vs_papel", (0.91, 0.89, 0.84), rough=0.75)
M_CORTICA = mat_flat("vs_cortica", (0.64, 0.46, 0.28), rough=0.85)
M_VASO = mat_flat("vs_vaso", (0.68, 0.34, 0.22), rough=0.7)
M_PLANTA = mat_flat("vs_planta", (0.22, 0.55, 0.20), rough=0.75)
M_LIVROS = [
    mat_flat("vs_livro_verm", (0.78, 0.20, 0.18), rough=0.6),
    mat_flat("vs_livro_azul", (0.18, 0.40, 0.76), rough=0.6),
    mat_flat("vs_livro_amar", (0.88, 0.72, 0.20), rough=0.6),
    mat_flat("vs_livro_verd", (0.20, 0.56, 0.30), rough=0.6),
    mat_flat("vs_livro_roxo", (0.48, 0.26, 0.66), rough=0.6),
]

casca("vs", M_PISO, M_BARRA, M_PAREDE, M_TETO, M_MAD_ESC, M_MAD_ESC, M_PORTA, M_METAL, z_baixo=4.0, semente=7)
uv_mundo(C.objects["vs_piso"], 6.0)

# Friso de madeira dividindo a barra verde-água e a parede creme
for lado in (1, -1):
    x0, x1 = (XI - 0.14, XI) if lado > 0 else (-XI, -XI + 0.14)
    for y0, y1 in menos([(y - PW / 2, y + PW / 2) for y in YP], -L2, L2):
        bloco(f"vs_friso_{lado}", (x0, y0, 3.92), (x1, y1, 4.10), M_MAD_ESC, 0.03)

# ---------------- lousa em estrutura frontal (y = -19.2, face voltada para +Y) ----------------
YL = -19.2
bloco("vs_lousa_moldura", (-4.6, YL - 0.18, 3.6), (4.6, YL + 0.08, 9.8), M_MAD_ESC, 0.06)
img("vs_lousa", (-4.3, YL + 0.06, 3.9), (4.3, YL + 0.14, 9.5), os.path.join(TX_TR, "lousa_trem.png"), "xz", rough=0.85, flip=True)
bloco("vs_lousa_calha", (-4.4, YL + 0.08, 3.55), (4.4, YL + 0.72, 3.88), M_MAD_ESC, 0.04)
# Pés/colunas que sustentam a lousa até o piso e travessas até o teto
for sx in (-4.45, 4.45):
    bloco(f"vs_lousa_poste_{sx}", (sx - 0.18, YL - 0.22, 0), (sx + 0.18, YL + 0.18, 10.6), M_MAD_ESC, 0.04)
    bloco(f"vs_lousa_pe_{sx}", (sx - 0.28, YL - 1.0, 0), (sx + 0.28, YL + 1.0, 0.35), M_METAL, 0.04)
bloco("vs_lousa_painel_baixo", (-4.3, YL - 0.12, 0.4), (4.3, YL + 0.05, 3.6), M_MAD, 0.04)
# Gizes e apagador na calha
for k in range(4):
    bloco(f"vs_giz_{k}", (-2.8 + k * 0.7, YL + 0.25, 3.88), (-2.3 + k * 0.7, YL + 0.42, 4.02), M_BRANCO, 0.02)
bloco("vs_apagador", (2.0, YL + 0.22, 3.88), (3.1, YL + 0.58, 4.25), M_PRETO, 0.05)

# ---------------- mesa do professor (lado esquerdo, deixando corredor livre) ----------------
bloco("vs_mesa_prof_tampo", (-5.2, -16.8, 3.35), (-1.8, -14.2, 3.65), M_MAD, 0.06)
bloco("vs_mesa_prof_painel", (-5.0, -14.5, 0.5), (-2.0, -14.3, 3.35), M_MAD, 0.04)
for sx in (-5.05, -1.95):
    for sy in (-16.6, -14.4):
        bloco(f"vs_mesa_prof_pe_{sx}_{sy}", (sx - 0.12, sy - 0.12, 0), (sx + 0.12, sy + 0.12, 3.35), M_METAL, 0.03)
# Livros, globo e maçã na mesa do professor
for k in range(3):
    bloco(f"vs_livro_prof_{k}", (-5.0, -16.2, 3.65 + k * 0.32), (-3.6, -14.9, 3.97 + k * 0.32), M_LIVROS[k], 0.03)
cyl("vs_globo_base", -2.5, -15.4, 3.65, 3.85, 0.48, 0.42, M_MAD_ESC, C, seg=18)
cyl("vs_globo_haste", -2.5, -15.4, 3.85, 4.35, 0.10, 0.08, M_METAL, C, seg=12)
sphere("vs_globo", (-2.5, -15.4, 5.05), 0.72, M_GLOBO_MAR, C, sub=3)
sphere("vs_globo_cont", (-2.3, -15.0, 5.2), 0.36, M_GLOBO_TER, C, sub=2, scale=(1.2, 0.7, 0.9))
tube("vs_globo_arco", [(-2.5 + 0.85 * math.sin(math.radians(a)), -15.4, 5.05 + 0.85 * math.cos(math.radians(a))) for a in range(-15, 196, 15)], 0.05, M_METAL, C, res=1)
sphere("vs_maca", (-3.3, -14.7, 3.88), 0.24, M_MACA, C, sub=2)
# Cadeira do professor (atrás da mesa, olhando para +Y)
bloco("vs_cad_prof_ass", (-4.1, -18.5, 2.0), (-2.3, -16.9, 2.25), M_MAD, 0.05)
bloco("vs_cad_prof_enc", (-4.1, -18.5, 2.9), (-2.3, -18.3, 4.6), M_MAD, 0.05)
for sx in (-4.0, -2.4):
    for sy in (-18.4, -17.0):
        bloco(f"vs_cad_prof_pe_{sx}_{sy}", (sx - 0.08, sy - 0.08, 0), (sx + 0.08, sy + 0.08, 4.6 if sy < -18 else 2.0), M_METAL, 0.02)
# Lixeira e vaso do outro lado da frente
cyl("vs_lixo", 4.6, -16.2, 0, 1.9, 0.62, 0.78, M_LIXO, C, seg=18)
cyl("vs_vaso_frente", 4.6, -18.2, 0, 1.6, 0.55, 0.72, M_VASO, C, seg=16)
for j in range(5):
    a = j * 1.25
    sphere(f"vs_planta_f_{j}", (4.6 + 0.38 * math.cos(a), -18.2 + 0.38 * math.sin(a), 2.1 + (j % 2) * 0.4), 0.55, M_PLANTA, C, sub=2, scale=(1, 1, 1.2))

# ---------------- 10 carteiras (2 colunas × 5 fileiras, corredor livre x ±2.4) ----------------
Y_ROWS = [-10.5, -4.3, 1.9, 8.1, 14.3]
X_COLS = [-3.85, 3.85]
for r, y in enumerate(Y_ROWS):
    for c, x in enumerate(X_COLS):
        # Carteira (largura 2.9: ±1.45 -> x = ±2.40 a ±5.30)
        bloco(f"vs_carteira_tampo_{r}_{c}", (x - 1.45, y - 1.15, 3.32), (x + 1.45, y + 1.05, 3.55), M_MAD, 0.06)
        bloco(f"vs_carteira_porta_{r}_{c}", (x - 1.3, y - 1.0, 2.58), (x + 1.3, y + 0.9, 2.68), M_METAL, 0.02)
        for sx in (-1.3, 1.3):
            for sy in (-0.95, 0.85):
                bloco(f"vs_carteira_pe_{r}_{c}_{sx}_{sy}", (x + sx - 0.09, y + sy - 0.09, 0), (x + sx + 0.09, y + sy + 0.09, 3.32), M_METAL, 0.02)
        # Cadeira (atrás da carteira em +Y, aluno olha para -Y)
        bloco(f"vs_cadeira_assento_{r}_{c}", (x - 1.15, y + 1.45, 2.0), (x + 1.15, y + 3.45, 2.25), M_MAD, 0.06)
        bloco(f"vs_cadeira_encosto_{r}_{c}", (x - 1.15, y + 3.30, 2.9), (x + 1.15, y + 3.50, 4.6), M_MAD, 0.05)
        for sx in (-1.02, 1.02):
            for sy in (1.58, 3.38):
                bloco(f"vs_cadeira_pe_{r}_{c}_{sx}_{sy}", (x + sx - 0.08, y + sy - 0.08, 0), (x + sx + 0.08, y + sy + 0.08, 2.0 if sy < 2.5 else 4.6), M_METAL, 0.02)
        # Empty de vaga sentado
        e = bpy.data.objects.new(f"vs_desk_slot_{r}_{c}", None)
        e.location = (x, y + 2.45, 2.0); C.objects.link(e)
        # Caderno + lápis / livro sobre a carteira (variação controlada)
        mat_cad = M_LIVROS[(r * 2 + c) % len(M_LIVROS)]
        bloco(f"vs_caderno_{r}_{c}", (x - 0.85, y - 0.65, 3.55), (x + 0.35, y + 0.45, 3.68), mat_cad, 0.02)
        bloco(f"vs_folha_{r}_{c}", (x - 0.78, y - 0.58, 3.68), (x + 0.28, y + 0.38, 3.72), M_PAPEL, 0.01)
        bloco(f"vs_lapis_{r}_{c}", (x + 0.55, y - 0.5, 3.55), (x + 0.68, y + 0.45, 3.66), M_LIVROS[2], 0.02)
        if (r + c) % 2 == 0:
            bloco(f"vs_estojo_{r}_{c}", (x - 1.25, y - 0.95, 3.55), (x - 0.45, y - 0.68, 3.82), M_LIVROS[(r + c + 1) % len(M_LIVROS)], 0.05)

# Mochila encostada no pé da mesa do professor (fora do corredor central)
moch = [bloco("vs_mochila_corpo", (-0.42, -0.55, 0), (0.42, 0.55, 1.75), M_MOCHILA, 0.18),
        bloco("vs_mochila_bolso", (0.32, -0.4, 0.18), (0.50, 0.4, 0.92), M_PRETO, 0.08)]
m_ob = join(moch, "vs_mochila"); m_ob.location = (-4.8, -13.2, 0); m_ob.rotation_euler = (0, 0, math.radians(-22))

# ---------------- fundo (+Y): estante, mural e relógio ----------------
bloco("vs_estante", (-5.4, 25.8, 0), (-2.3, 27.6, 8.6), M_MAD_ESC, 0.06)
for zp in (0.4, 2.5, 4.6, 6.7):
    bloco(f"vs_estante_prat_{zp}", (-5.3, 25.7, zp), (-2.4, 27.5, zp + 0.22), M_MAD, 0.02)
    for k in range(7):
        bx = -5.15 + k * 0.38
        bh = 1.1 + (k % 3) * 0.28
        bloco(f"vs_estante_livro_{zp}_{k}", (bx, 25.9, zp + 0.22), (bx + 0.28, 27.1, zp + 0.22 + bh), M_LIVROS[(k + int(zp)) % len(M_LIVROS)], 0.02)
# Mural de avisos (parede +Y, lado direito)
bloco("vs_mural_mold", (2.3, 27.45, 4.4), (5.3, 27.7, 8.4), M_MAD_ESC, 0.04)
bloco("vs_mural", (2.48, 27.38, 4.58), (5.12, 27.55, 8.22), M_CORTICA, 0.02)
for k, (px, pz, cw, ch) in enumerate([(2.7, 6.6, 0.9, 1.1), (3.85, 6.4, 1.0, 1.2), (2.8, 5.0, 1.1, 1.0), (4.1, 5.1, 0.85, 0.95)]):
    bloco(f"vs_aviso_{k}", (px, 27.32, pz), (px + cw, 27.40, pz + ch), M_PAPEL if k % 2 == 0 else M_LIVROS[2], 0.01)
# Relógio acima da porta traseira
rel = cyl("vs_relogio", 0, 0, -0.12, 0.12, 1.05, 1.05, M_BRANCO, C, seg=28)
rel.rotation_euler = (math.pi / 2, 0, 0); rel.location = (0, 27.6, 11.4)
aro = cyl("vs_relogio_aro", 0, 0, -0.15, 0.15, 1.15, 1.15, M_PRETO, C, seg=28)
aro.rotation_euler = (math.pi / 2, 0, 0); aro.location = (0, 27.65, 11.4)
bloco("vs_relogio_p1", (-0.05, 27.40, 11.4), (0.05, 27.50, 12.15), M_PRETO, 0.01)
bloco("vs_relogio_p2", (0.0, 27.40, 11.35), (0.62, 27.50, 11.45), M_PRETO, 0.01)

# Cartazes escolares entre as janelas (paredes laterais)
for k, (lado, y, nome_img) in enumerate([(1, -12.9, "cartaz_a.png"), (-1, -7.7, "cartaz_b.png"), (1, 2.55, "cartaz_c.png"), (-1, 7.7, "cartaz_a.png")]):
    x0, x1 = (XI - 0.10, XI - 0.02) if lado > 0 else (-XI + 0.02, -XI + 0.10)
    img(f"vs_cartaz_{k}", (x0, y - 0.72, 5.1), (x1, y + 0.72, 7.6), os.path.join(TX_SA, nome_img), "yz", rough=0.7, flip=(lado > 0))

# ---------------- luminárias fluorescentes no teto ----------------
for y in (-15.0, -5.0, 5.0, 15.0, 22.0):
    bloco(f"vs_lum_caixa_{y}", (-0.55, y - 2.6, 12.85), (0.55, y + 2.6, 13.15), M_METAL, 0.04)
    bloco(f"vs_lum_luz_{y}", (-0.42, y - 2.45, 12.68), (0.42, y + 2.45, 12.88), M_LUZ, 0.04)
    for sy in (-2.0, 2.0):
        tube(f"vs_lum_cabo_{y}_{sy}", [(0, y + sy, 13.15), (0, y + sy, ZAPICE - 0.05)], 0.04, M_METAL, C, res=1)

# ---------------- câmeras e luzes de revisão ----------------
cameras("CAM_VAGAO_SALA_AULA", [
    ("cam_sa_corredor", (0.0, 22.0, 6.8), (0.0, -14.0, 4.8), 18),
    ("cam_sa_frente", (2.2, -16.5, 6.4), (-1.5, 8.0, 3.6), 18),
    ("cam_sa_lousa", (1.6, -5.5, 5.2), (-0.8, -19.2, 5.6), 22),
    ("cam_sa_carteiras", (-1.5, 11.5, 4.8), (3.8, -2.0, 3.4), 22),
])
luzes_revisao([(0, y, 12.0) for y in (-20, -10, 0, 10, 20)], energia=950, cor=(1.0, 0.96, 0.88))

fim("Cenarios", "Vagão sala de aula por dentro (episódio do trem): lousa verde com esquema da órbita do Expresso Círculo, mesa do professor com globo, 10 carteiras em 2 colunas com corredor livre (vagas vs_desk_slot_r_c), estante, mural, relógio, cartazes e janelas com céu espacial falso. 12 x 56,8 x 14,6.", ("trem", "vagao", "escola", "sala de aula", "interior"))
