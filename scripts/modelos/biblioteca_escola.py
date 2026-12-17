"""BIBLIOTECA DA ESCOLA ("O roteirista que não morreu"): sala 48 x 36 x 16 com o centro do piso na origem.
Lambri de madeira até z 4 e reboco creme acima; piso de tábuas. Estantes altas cheias de livros na parede do fundo (+Y),
na parede da janela (-X) e na parede da porta (+X); duas estantes duplas soltas criando um corredor central (x -2 a 2);
mesa de leitura comprida com 6 cadeiras e luminárias verdes (vaga `slot_caderno` no tampo); balcão do bibliotecário em L
perto da porta; janela grande de duas folhas que abrem (`bib_janela_folha_e/d`, origem na dobradiça) com a rua lá fora;
porta com trinco (`bib_porta`, origem na dobradiça); escada de rodinhas, poltrona, tapete, planta, relógio e luminárias
pendentes. Parede da frente (-Y) separada (`bib_parede_frente*`) para esconder nos planos de dentro."""
import os, random
NOME, NOME_COLECAO = "biblioteca_escola", "CENARIO_BIBLIOTECA_ESCOLA"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py") if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py")) else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
R = random.Random(7)
LX, LY, H = 24, 18, 16
# materiais
M_PISO = mat_pbr("bib_piso", "plank_flooring", tile=6, tint=(0.95, 0.72, 0.5))
M_LAMBRI = mat_pbr("bib_lambri", "wood_planks", tile=4, tint=(0.62, 0.4, 0.26), rot=1.5708)
M_REBOCO = mat_pbr("bib_reboco", "white_plaster_rough_01", tile=8, tint=(0.96, 0.86, 0.66))
M_MAD = mat_pbr("bib_madeira", "wood_planks", tile=4, tint=(0.55, 0.33, 0.2))
M_MAD_CLARA = mat_pbr("bib_madeira_clara", "wood_planks", tile=4, tint=(0.85, 0.6, 0.38))
M_TETO = mat_flat("bib_teto", (0.9, 0.86, 0.78), rough=0.9)
M_LATAO = mat_flat("bib_latao", (0.78, 0.6, 0.28), rough=0.35, metal=0.8)
M_PRETO = mat_flat("bib_preto", (0.05, 0.05, 0.06), rough=0.5)
M_VERDE = mat_flat("bib_verde_lampada", (0.08, 0.38, 0.2), rough=0.3, coat=0.4)
M_LUZ = mat_flat("bib_lampada", (1, 0.92, 0.75), rough=0.4, emit=(1, 0.85, 0.6), emit_str=1.8)
M_VIDRO = mat_flat("bib_vidro", (0.7, 0.8, 0.88), rough=0.05, alpha=0.15)
M_CAIXILHO = mat_flat("bib_caixilho", (0.92, 0.9, 0.85), rough=0.45)
M_TECIDO = mat_flat("bib_poltrona", (0.55, 0.12, 0.12), rough=0.8, noise=0.15)
M_TAPETE = mat_flat("bib_tapete", (0.42, 0.14, 0.16), rough=0.95, noise=0.2)
M_TAPETE_B = mat_flat("bib_tapete_borda", (0.85, 0.66, 0.3), rough=0.95)
M_VASO = mat_flat("bib_vaso", (0.72, 0.38, 0.22), rough=0.7)
M_FOLHA = mat_flat("bib_folha", (0.2, 0.45, 0.18), rough=0.8, noise=0.2)
M_BRANCO = mat_flat("bib_branco", (0.93, 0.91, 0.86), rough=0.5)
M_PAPEL = mat_flat("bib_papel", (0.95, 0.92, 0.82), rough=0.8)
CORES = [(0.62, 0.12, 0.1), (0.12, 0.25, 0.5), (0.15, 0.38, 0.2), (0.75, 0.55, 0.18), (0.35, 0.18, 0.4),
         (0.85, 0.82, 0.72), (0.18, 0.15, 0.12), (0.8, 0.35, 0.12), (0.3, 0.45, 0.55)]
M_LIVROS = [mat_flat(f"bib_livro_{i}", c, rough=0.6, noise=0.12) for i, c in enumerate(CORES)]
LIVROS = {i: [] for i in range(len(CORES))}
DOURADO = []  # faixas douradas nas lombadas

# piso, teto e paredes
uv_mundo(plane("bib_piso", (-LX, -LY), (LX, LY), 0, M_PISO, C), 6.0)
bloco("bib_teto", (-LX, -LY, H), (LX, LY, H + 0.4), M_TETO, 0)
for k in range(5):
    bloco(f"bib_viga_{k}", (-LX, -LY + 4 + k * 7 - 0.4, H - 0.9), (LX, -LY + 4 + k * 7 + 0.4, H), M_MAD, 0.05)


def parede(nome, mn, mx):
    """lambri até z 4 (com rodatejo) e reboco acima"""
    if mn[2] < 4.0:
        bloco(nome + "_lambri", mn, (mx[0], mx[1], min(mx[2], 4.0)), M_LAMBRI, 0)
    if mx[2] > 4.0:
        bloco(nome + "_reboco", (mn[0], mn[1], max(mn[2], 4.0)), mx, M_REBOCO, 0)


T = 0.6
parede("bib_parede_fundo", (-LX - T, LY, 0), (LX + T, LY + T, H))
# parede da frente (-Y): escondível
parede("bib_parede_frente", (-LX - T, -LY - T, 0), (LX + T, -LY, H))
# parede da janela (-X): vão y -2..6, z 3.2..11.2
JY0, JY1, JZ0, JZ1 = -2.0, 6.0, 3.2, 11.2
parede("bib_parede_janela_a", (-LX - T, -LY, 0), (-LX, JY0, H))
parede("bib_parede_janela_b", (-LX - T, JY1, 0), (-LX, LY, H))
parede("bib_parede_janela_baixo", (-LX - T, JY0, 0), (-LX, JY1, JZ0))
parede("bib_parede_janela_cima", (-LX - T, JY0, JZ1), (-LX, JY1, H))
# parede da porta (+X): vão y -14..-9, até z 10.6
PY0, PY1, PZ = -14.0, -9.0, 10.6
parede("bib_parede_porta_a", (LX, -LY, 0), (LX + T, PY0, H))
parede("bib_parede_porta_b", (LX, PY1, 0), (LX + T, LY, H))
parede("bib_parede_porta_c", (LX, PY0, PZ), (LX + T, PY1, H))
# frisos
for nome, mn, mx in [("fundo", (-LX, LY - 0.15, 3.9), (LX, LY, 4.2)), ("frente", (-LX, -LY, 3.9), (LX, -LY + 0.15, 4.2)),
                     ("esq", (-LX, -LY, 3.9), (-LX + 0.15, LY, 4.2)), ("dir", (LX - 0.15, -LY, 3.9), (LX, LY, 4.2))]:
    bloco(f"bib_friso_{nome}", mn, mx, M_MAD, 0.02)
bloco("bib_cornija", (-LX, LY - 0.4, H - 0.5), (LX, LY, H), M_MAD, 0.03)


def estante(nome, L, mapa, alto=12.4, prof=1.6, niveis=6, fundo=True):
    """estante ao longo de u (0..L), profundidade v (0 = fundo, prof = frente), mapa(u, v, z) -> mundo"""
    sp = []
    def caixa(u0, u1, v0, v1, z0, z1):
        a, b = mapa(u0, v0, z0), mapa(u1, v1, z1)
        sp.append((tuple(min(a[i], b[i]) for i in range(3)), tuple(max(a[i], b[i]) for i in range(3))))
    n_mod = max(1, round(L / 4.0)); w = L / n_mod
    for m_ in range(n_mod + 1):
        caixa(m_ * w - 0.12, m_ * w + 0.12, 0, prof, 0, alto)
    caixa(0, L, 0, prof + 0.15, alto - 0.25, alto)  # tampo
    caixa(0, L, prof - 0.1, prof + 0.05, 0, 0.45)  # rodapé
    if fundo:
        caixa(0, L, 0, 0.08, 0, alto)
    step = (alto - 0.6) / niveis
    for k in range(niveis):
        z = 0.45 + k * step
        caixa(0, L, 0, prof, z - 0.12, z)
        # livros nesta prateleira, por módulo
        for m_ in range(n_mod):
            u = m_ * w + 0.15; fim_ = (m_ + 1) * w - 0.15
            while u < fim_ - 0.3:
                if R.random() < 0.06:
                    u += R.uniform(0.4, 0.9); continue
                bw = R.uniform(0.22, 0.48); bh = min(step - 0.35, R.uniform(1.05, 1.7)); bd = R.uniform(1.0, 1.35)
                if u + bw > fim_:
                    break
                ci = R.randrange(len(CORES))
                a, b = mapa(u, 0.15, z), mapa(u + bw - 0.03, 0.15 + bd, z + bh)
                mn = tuple(min(a[i], b[i]) for i in range(3)); mx = tuple(max(a[i], b[i]) for i in range(3))
                LIVROS[ci].append((mn, mx))
                if R.random() < 0.35:  # faixa dourada na lombada
                    a2, b2 = mapa(u + 0.02, 0.15 + bd, z + bh * 0.72), mapa(u + bw - 0.05, 0.15 + bd + 0.02, z + bh * 0.78)
                    DOURADO.append((tuple(min(a2[i], b2[i]) for i in range(3)), tuple(max(a2[i], b2[i]) for i in range(3))))
                u += bw
    return boxes(nome, sp, M_MAD, C, bev=0.02)


# parede do fundo (+Y): estantes de x -22 a 22, frente para -Y
estante("bib_estante_fundo", 44, lambda u, v, z: (-22 + u, LY - v, z))
# parede da janela (-X): dos lados da janela, frente para +X
estante("bib_estante_janela_a", 12.5, lambda u, v, z: (-LX + v, -17 + u, z))
estante("bib_estante_janela_b", 8, lambda u, v, z: (-LX + v, 8.5 + u, z))
# parede da porta (+X): de y 4 a 16,4, frente para -X
estante("bib_estante_porta", 12, lambda u, v, z: (LX - v, 4 + u, z))
# estantes duplas soltas (corredor central x -2..2), costas com costas em y 9
for lado, x0 in (("e", -13.0), ("d", 2.0)):
    estante(f"bib_estante_solta_{lado}_a", 11, lambda u, v, z, x0=x0: (x0 + u, 9 - 0.05 - v, z), alto=10.2, niveis=5)
    estante(f"bib_estante_solta_{lado}_b", 11, lambda u, v, z, x0=x0: (x0 + u, 9 + 0.05 + v, z), alto=10.2, niveis=5, fundo=False)
for i, sp in LIVROS.items():
    if sp:
        boxes(f"bib_livros_{i}", sp, M_LIVROS[i], C, bev=0.0)
boxes("bib_livros_dourado", DOURADO, M_LATAO, C, bev=0.0)

# escada de rodinhas na estante do fundo
for s in (-1, 1):
    bloco(f"bib_escada_lateral_{s}", (9 + s * 1.0 - 0.1, LY - 3.2, 0.3), (9 + s * 1.0 + 0.1, LY - 1.9, 12.6), M_MAD_CLARA, 0.03)
for k in range(10):
    z = 1.2 + k * 1.15; f = k / 9
    bloco(f"bib_escada_degrau_{k}", (8.0, LY - 3.1 + f * 1.1, z), (10.0, LY - 2.7 + f * 1.1, z + 0.12), M_MAD_CLARA, 0.02)
bloco("bib_escada_trilho", (-21, LY - 1.9, 12.5), (21, LY - 1.7, 12.7), M_LATAO, 0.02)
for s in (-1, 1):
    cyl(f"bib_escada_roda_{s}", 9 + s * 1.0, LY - 3.2, 0, 0.3, 0.25, 0.25, M_PRETO, C, seg=12)

# mesa de leitura e cadeiras (vaga do caderno no centro)
MZ = 3.6
bloco("bib_mesa_tampo", (-8, -6.2, MZ - 0.3), (8, -1.8, MZ), M_MAD, 0.08)
for sx in (-1, 1):
    for sy in (-1, 1):
        bloco(f"bib_mesa_pe_{sx}_{sy}", (sx * 7.3 - 0.25, -4 + sy * 1.8 - 0.25, 0), (sx * 7.3 + 0.25, -4 + sy * 1.8 + 0.25, MZ - 0.3), M_MAD, 0.04)
bloco("bib_mesa_travessa", (-7.3, -4.15, 0.8), (7.3, -3.85, 1.1), M_MAD, 0.02)
for k, x in enumerate((-5, 0, 5)):
    for sy, nm in ((-1, "s"), (1, "n")):
        y = -4 + sy * 3.6
        bloco(f"bib_cadeira_assento_{nm}{k}", (x - 1.3, y - 1.1, 2.0), (x + 1.3, y + 1.1, 2.25), M_MAD_CLARA, 0.06)
        yb = y + sy * 1.0
        bloco(f"bib_cadeira_encosto_{nm}{k}", (x - 1.3, yb - 0.1, 2.9), (x + 1.3, yb + 0.1, 4.7), M_MAD_CLARA, 0.05)
        for px in (-1.15, 1.15):
            for py in (-0.95, 0.95):
                top = 4.7 if py * sy > 0 else 2.0
                bloco(f"bib_cadeira_pe_{nm}{k}_{px}_{py}", (x + px - 0.08, y + py - 0.08, 0), (x + px + 0.08, y + py + 0.08, top), M_MAD_CLARA, 0.02)
for k, x in enumerate((-5.5, 5.5)):
    cyl(f"bib_lampada_mesa_base_{k}", x, -4, MZ, MZ + 0.15, 0.45, 0.45, M_LATAO, C, seg=16)
    cyl(f"bib_lampada_mesa_haste_{k}", x, -4, MZ + 0.15, MZ + 1.3, 0.06, 0.06, M_LATAO, C, seg=8)
    cupula = cyl(f"bib_lampada_mesa_cupula_{k}", x, -4, MZ + 1.25, MZ + 1.6, 0.75, 0.35, M_VERDE, C, seg=20)
    sphere(f"bib_lampada_mesa_luz_{k}", (x, -4, MZ + 1.2), 0.22, M_LUZ, C, sub=2)
for k, (x, n) in enumerate(((-2.8, 3), (3.2, 2))):
    for j in range(n):
        bloco(f"bib_livros_mesa_{k}_{j}", (x - 0.7, -5.5 + j * 0.05, MZ + j * 0.3), (x + 0.7, -4.4 + j * 0.05, MZ + 0.28 + j * 0.3), M_LIVROS[(k * 3 + j) % 9], 0.03)
e = bpy.data.objects.new("slot_caderno", None); e.location = (0, -4, MZ); C.objects.link(e)

# balcão do bibliotecário em L perto da porta (lado de dentro em x 17..23)
bloco("bib_balcao_frente", (14.5, -7.5, 0), (15.7, 1.5, 4.2), M_MAD, 0.08)
bloco("bib_balcao_lado", (14.5, 1.5, 0), (21.5, 2.7, 4.2), M_MAD, 0.08)
bloco("bib_balcao_tampo", (14.2, -7.8, 4.2), (16.0, 2.9, 4.45), M_MAD_CLARA, 0.05)
bloco("bib_balcao_tampo_lado", (14.2, 1.2, 4.2), (21.8, 3.0, 4.45), M_MAD_CLARA, 0.05)
for k in range(4):
    bloco(f"bib_balcao_painel_{k}", (14.4, -7.1 + k * 2.15, 0.6), (14.5, -5.4 + k * 2.15, 3.6), M_MAD_CLARA, 0.02)
cyl("bib_carimbo_base", 15.1, -6.5, 4.45, 4.6, 0.3, 0.3, M_PRETO, C, seg=12)
cyl("bib_carimbo_cabo", 15.1, -6.5, 4.6, 5.2, 0.12, 0.18, M_MAD_CLARA, C, seg=10)
bloco("bib_fichario", (18, 1.5, 4.45), (20.5, 2.8, 5.6), M_MAD_CLARA, 0.05)
for k in range(3):
    bloco(f"bib_fichario_gaveta_{k}", (18.2 + k * 0.8, 1.4, 4.7), (18.85 + k * 0.8, 1.5, 5.35), M_LATAO, 0.02)
for j in range(4):
    bloco(f"bib_livros_balcao_{j}", (15.0 - 0.6, -2.5, 4.45 + j * 0.32), (15.0 + 0.6, -1.0, 4.75 + j * 0.32), M_LIVROS[(j * 2 + 1) % 9], 0.03)
cyl("bib_balcao_lampada_base", 15.1, 0.5, 4.45, 4.6, 0.4, 0.4, M_LATAO, C, seg=14)
cyl("bib_balcao_lampada_haste", 15.1, 0.5, 4.6, 5.6, 0.06, 0.06, M_LATAO, C, seg=8)
cyl("bib_balcao_lampada_cupula", 15.1, 0.5, 5.55, 5.9, 0.7, 0.3, M_VERDE, C, seg=18)
sphere("bib_balcao_lampada_luz", (15.1, 0.5, 5.5), 0.2, M_LUZ, C, sub=2)
# cadeira do bibliotecário
bloco("bib_cadeira_bib_assento", (17.5, -3.5, 2.4), (19.7, -1.3, 2.65), M_MAD, 0.06)
bloco("bib_cadeira_bib_encosto", (19.5, -3.5, 3.2), (19.7, -1.3, 5.2), M_MAD, 0.05)
cyl("bib_cadeira_bib_pe", 18.6, -2.4, 0, 2.4, 0.15, 0.15, M_PRETO, C, seg=8)

# porta (origem na dobradiça em (LX, PY0)); fechada = rotação Z 0; abre girando para dentro (rot Z negativa)
porta = bloco("bib_porta", (-0.25, 0, 0), (0, PY1 - PY0, PZ - 0.1), M_MAD, 0.05)
porta.location = (LX, PY0, 0)
for k, (z0, z1) in enumerate(((1.0, 4.8), (5.6, 9.6))):
    a = bloco(f"bib_porta_almofada_{k}", (-0.32, 0.6, z0), (-0.25, PY1 - PY0 - 0.6, z1), M_MAD_CLARA, 0.03)
    a.parent = porta
trinco = bloco("bib_trinco", (-0.5, PY1 - PY0 - 0.9, 4.6), (-0.25, PY1 - PY0 - 0.5, 5.6), M_LATAO, 0.03); trinco.parent = porta
mac = sphere("bib_macaneta", (-0.6, PY1 - PY0 - 0.7, 5.0), 0.22, M_LATAO, C, sub=2); mac.parent = porta
for k, (a_, b_) in enumerate((((LX - 0.1, PY0 - 0.5, 0), (LX + 0.1, PY0, PZ + 0.5)), ((LX - 0.1, PY1, 0), (LX + 0.1, PY1 + 0.5, PZ + 0.5)), ((LX - 0.1, PY0 - 0.5, PZ), (LX + 0.1, PY1 + 0.5, PZ + 0.5)))):
    bloco(f"bib_batente_{k}", a_, b_, M_MAD, 0.03)
txt = text_obj("bib_letreiro", "BIBLIOTECA", 1.1, (LX - 0.12, (PY0 + PY1) / 2, PZ + 1.6), (math.pi / 2, 0, -math.pi / 2), M_LATAO, C, font=serif_font(), extrude=0.05)
bloco("bib_letreiro_placa", (LX - 0.1, PY0 - 1.5, PZ + 0.9), (LX, PY1 + 1.5, PZ + 2.6), M_MAD, 0.03)

# janela de duas folhas (origem na dobradiça; fechadas = rotação Z 0; abrem para fora girando)
for k, (a_, b_) in enumerate((((-LX - T, JY0 - 0.4, JZ0 - 0.3), (-LX + 0.3, JY1 + 0.4, JZ0)), ((-LX - T, JY0 - 0.4, JZ1), (-LX + 0.15, JY1 + 0.4, JZ1 + 0.4)),
                               ((-LX - T, JY0 - 0.4, JZ0), (-LX + 0.15, JY0, JZ1)), ((-LX - T, JY1, JZ0), (-LX + 0.15, JY1 + 0.4, JZ1)))):
    bloco(f"bib_janela_moldura_{k}", a_, b_, M_CAIXILHO, 0.04)
W2 = (JY1 - JY0) / 2
for lado, y_h, sgn in (("e", JY0, 1), ("d", JY1, -1)):
    partes = []
    for (u0, u1, z0, z1) in ((0, W2, 0, 0.25), (0, W2, JZ1 - JZ0 - 0.25, JZ1 - JZ0), (0, 0.25, 0, JZ1 - JZ0), (W2 - 0.25, W2, 0, JZ1 - JZ0), (0, W2, (JZ1 - JZ0) / 2 - 0.1, (JZ1 - JZ0) / 2 + 0.1), (W2 / 2 - 0.08, W2 / 2 + 0.08, 0, JZ1 - JZ0)):
        y0, y1 = sorted((sgn * u0, sgn * u1))
        partes.append(bloco(f"tmp_jan_{lado}_{len(partes)}", (-0.25, y0, z0), (0, y1, z1), M_CAIXILHO, 0.02))
    y0, y1 = sorted((sgn * 0.1, sgn * (W2 - 0.1)))
    partes.append(bloco(f"tmp_jan_{lado}_vidro", (-0.16, y0, 0.1), (-0.1, y1, JZ1 - JZ0 - 0.1), M_VIDRO, 0))
    f = join(partes, f"bib_janela_folha_{lado}")
    f.location = (-LX - 0.3, y_h, JZ0)
cortina = [("e", JY0 - 2.2, JY0 - 0.3), ("d", JY1 + 0.3, JY1 + 2.2)]
M_CORT = mat_flat("bib_cortina", (0.5, 0.15, 0.15), rough=0.85, noise=0.2)
for lado, y0, y1 in cortina:
    for k in range(5):
        yy = y0 + (y1 - y0) * k / 5
        bloco(f"bib_cortina_{lado}_{k}", (-LX + 0.15, yy, 2.4), (-LX + 0.55 + (k % 2) * 0.2, yy + (y1 - y0) / 5 + 0.05, JZ1 + 0.8), M_CORT, 0.15)
bloco("bib_cortina_varao", (-LX + 0.2, JY0 - 2.6, JZ1 + 0.9), (-LX + 0.45, JY1 + 2.6, JZ1 + 1.1), M_LATAO, 0.05)

# rua lá fora (vista da janela)
M_GRAMA = mat_pbr("bib_fora_grama", "leafy_grass", tile=10)
M_CALC = mat_pbr("bib_fora_calcada", "interlocking_concrete_pavers", tile=6)
plane("bib_fora_grama", (-140, -80), (-LX - T, 80), -0.6, M_GRAMA, C)
plane("bib_fora_calcada", (-40, -80), (-LX - T - 2, 80), -0.5, M_CALC, C)
M_TR = mat_pbr("bib_fora_tronco", "bark_brown_01", tile=3)
M_CP = mat_flat("bib_fora_copa", (0.16, 0.36, 0.14), rough=0.85, noise=0.3)
for k, (x, y, s) in enumerate([(-48, -20, 1.3), (-56, 14, 1.6), (-46, 34, 1.1), (-72, -2, 1.8), (-80, 40, 1.5)]):
    cyl(f"bib_fora_arv_tronco_{k}", x, y, -0.6, 9 * s, 0.9 * s, 0.7 * s, M_TR, C, seg=10)
    for j, (dx, dy, dz, r) in enumerate(((0, 0, 12, 6), (3, 2, 10, 4.5), (-3, -1, 10.5, 4.5), (1, -3, 14, 4))):
        sphere(f"bib_fora_arv_copa_{k}_{j}", (x + dx * s, y + dy * s, dz * s), r * s, M_CP, C, sub=2)
cyl("bib_fora_poste", -36, 12, -0.5, 14, 0.25, 0.2, M_PRETO, C, seg=10)
sphere("bib_fora_poste_luz", (-36, 12, 14.4), 0.7, M_LUZ, C, sub=2)
bloco("bib_ceu", (-160, -140, -5), (-159, 140, 110), mat_flat("bib_ceu", (0.2, 0.28, 0.5), rough=1, emit=(0.25, 0.35, 0.6), emit_str=0.6), 0)

# luminárias pendentes
for k, (x, y) in enumerate(((-8, -4), (8, -4), (-8, 6), (8, 6), (0, 13.5))):
    cyl(f"bib_pendente_fio_{k}", x, y, 12.4, H - 0.9, 0.04, 0.04, M_PRETO, C, seg=6)
    cyl(f"bib_pendente_cupula_{k}", x, y, 11.6, 12.5, 1.5, 0.35, M_LATAO, C, seg=24)
    sphere(f"bib_pendente_luz_{k}", (x, y, 11.7), 0.4, M_LUZ, C, sub=2)

# canto de leitura: poltrona, tapete, planta, mesinha
bloco("bib_tapete", (-21, -16, 0), (-12, -9, 0.06), M_TAPETE, 0.02)
bloco("bib_tapete_borda", (-21.3, -16.3, 0), (-11.7, -8.7, 0.04), M_TAPETE_B, 0.02)
bloco("bib_poltrona_assento", (-20, -15, 0.3), (-16.6, -11.6, 2.3), M_TECIDO, 0.35)
bloco("bib_poltrona_encosto", (-20.6, -15, 0.3), (-19.6, -11.6, 5.4), M_TECIDO, 0.35)
for s, y in (("a", -15.6), ("b", -11.6)):
    bloco(f"bib_poltrona_braco_{s}", (-20.6, y, 0.3), (-16.6, y + 0.6 if s == "a" else y + 0.6, 3.3), M_TECIDO, 0.3)
cyl("bib_mesinha_tampo", -14.4, -10.2, 2.6, 2.8, 1.1, 1.1, M_MAD, C, seg=20)
cyl("bib_mesinha_pe", -14.4, -10.2, 0, 2.6, 0.15, 0.15, M_MAD, C, seg=10)
bloco("bib_mesinha_livro", (-14.9, -10.6, 2.8), (-13.9, -9.9, 3.05), M_LIVROS[0], 0.03)
cyl("bib_vaso", -20.5, -3.4, 0, 2.2, 0.9, 1.1, M_VASO, C, seg=16)
for j in range(7):
    a = j * 0.9
    sphere(f"bib_planta_{j}", (-20.5 + 0.9 * math.cos(a), -3.4 + 0.9 * math.sin(a), 3.2 + (j % 3) * 0.8), 1.0, M_FOLHA, C, sub=2, scale=(1, 1, 1.4))
# relógio e quadros
rel = cyl("bib_relogio", 0, 0, -0.1, 0.1, 1.0, 1.0, M_BRANCO, C, seg=32); rel.rotation_euler = (math.pi / 2, 0, 0); rel.location = (0, LY - 0.2, 14.0)
aro = cyl("bib_relogio_aro", 0, 0, -0.08, 0.08, 1.12, 1.12, M_LATAO, C, seg=32); aro.rotation_euler = (math.pi / 2, 0, 0); aro.location = (0, LY - 0.12, 14.0)
bloco("bib_relogio_ponteiro_a", (-0.05, LY - 0.4, 14.0), (0.05, LY - 0.3, 14.75), M_PRETO, 0.01)
bloco("bib_relogio_ponteiro_b", (0, LY - 0.4, 13.95), (0.6, LY - 0.3, 14.05), M_PRETO, 0.01)
# quadro de avisos e placa SILÊNCIO na parede da frente (-Y)
bloco("bib_quadro_avisos", (-10, -LY + 0.05, 6), (-2, -LY + 0.25, 10.5), mat_flat("bib_cortica", (0.7, 0.5, 0.3), rough=0.95, noise=0.2), 0.05)
for k in range(5):
    bloco(f"bib_aviso_{k}", (-9.4 + k * 1.5, -LY + 0.25, 7 + (k % 2) * 1.3), (-8.3 + k * 1.5, -LY + 0.3, 8.4 + (k % 2) * 1.3), M_PAPEL, 0.01)
bloco("bib_placa_silencio", (3, -LY + 0.05, 8), (9, -LY + 0.2, 9.6), M_MAD, 0.04)
text_obj("bib_placa_silencio_txt", "SILÊNCIO", 0.9, (6, -LY + 0.25, 8.45), (math.pi / 2, 0, math.pi), M_BRANCO, C, font=serif_font(), extrude=0.03)

# câmeras
CC = coll("CAM_BIBLIOTECA_ESCOLA")
def cam(nome, loc, alvo, lens=24):
    cd = bpy.data.cameras.new(nome); cd.lens = lens; o = bpy.data.objects.new(nome, cd); CC.objects.link(o)
    o.location = loc; d = Vector(alvo) - Vector(loc); o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
cam("cam_bib_geral", (14, -16, 11), (-4, 6, 3), 20)
cam("cam_bib_mesa", (3, -9, 7.5), (0, -4, 3.6), 30)
cam("cam_bib_porta", (8, -6, 5), (24, -11.5, 5), 24)
cam("cam_bib_janela", (-10, 0, 5), (-24, 2, 7), 24)
cam("cam_bib_corredor", (0, 2.5, 5.5), (0, 16, 6.5), 22)
fim("Cenarios", "Biblioteca da escola: estantes altas cheias de livros, corredor entre estantes, mesa de leitura com luminárias verdes (slot_caderno), balcão do bibliotecário, porta com trinco e janela de duas folhas que abrem para a rua. 48 x 36 x 16.", ("escola", "biblioteca", "interior", "cenario", "livros"))
