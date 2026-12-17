"""SALA DE ESTAR da casa do Léo ("O botão de avançar"): piso de tábuas, paredes de reboco pintado bege com rodapé,
janela grande com cortinas para o quintal (grama, cerca, árvores e céu), sofá de três lugares verde-musgo com almofadas,
poltrona, mesa de centro de madeira, tapete vermelho, rack com TV ligada, estante com livros e vaso, abajur, quadros,
porta-retratos na estante, planta e porta para o corredor. Origem no centro do piso; a parede da TV fica em -Y (a
câmera padrão olha do sofá para a TV) e o sofá encosta na parede +Y."""
import os
NOME, NOME_COLECAO = "sala_estar", "CENARIO_SALA_ESTAR"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "sala_estar")
M_PISO = mat_pbr("se_piso", "plank_flooring", tile=18, tint=(1.0, 0.9, 0.8))
M_PAREDE = mat_tex("se_parede", os.path.join(TX, "papel_parede.png"), rough=0.85)
M_RODAPE = mat_flat("se_rodape", (0.92, 0.9, 0.86), rough=0.5)
M_SOFA = mat_flat("se_sofa", (0.25, 0.38, 0.27), rough=0.85)
M_ALMOF = [mat_flat("se_almof_a", (0.9, 0.72, 0.3), rough=0.85), mat_flat("se_almof_b", (0.8, 0.35, 0.28), rough=0.85)]
M_POLTRONA = mat_flat("se_poltrona", (0.55, 0.38, 0.25), rough=0.8)
M_MAD = mat_pbr("se_madeira", "wood_planks", tile=5, tint=(0.85, 0.65, 0.45))
M_MAD_ESC = mat_pbr("se_madeira_escura", "dark_wooden_planks", tile=5)
M_PRETO = mat_flat("se_preto", (0.04, 0.04, 0.045), rough=0.35)
M_CORTINA = mat_flat("se_cortina", (0.85, 0.78, 0.6), rough=0.9)
M_VIDRO = mat_flat("se_vidro", (0.7, 0.8, 0.88), rough=0.05, alpha=0.15)
M_BRANCO = mat_flat("se_branco", (0.92, 0.91, 0.88), rough=0.45)
M_PLANTA = mat_flat("se_planta", (0.16, 0.42, 0.15), rough=0.8); M_VASO = mat_flat("se_vaso", (0.75, 0.42, 0.28), rough=0.6)
M_LUZ = mat_flat("se_abajur", (1, 0.92, 0.75), rough=0.6, emit=(1, 0.85, 0.6), emit_str=1.6)
LX, LY, H = 22, 16, 14
p = plane("se_piso", (-LX, -LY), (LX, LY), 0, M_PISO, C); uv_mundo(p, 18.0)
M_TETO = mat_tex("se_teto", os.path.join(ROOT, "biblioteca", "texturas", "reboco", "creme.png"), rough=0.9)
uv_mundo(bloco("se_teto", (-LX, -LY, H), (LX, LY, H + 0.4), M_TETO, 0), 10.0, "auto")
for k, (mn, mx) in enumerate([((-LX, LY - 0.5, H - 0.6), (LX, LY, H)), ((-LX, -LY, H - 0.6), (LX, -LY + 0.5, H)), ((-LX, -LY, H - 0.6), (-LX + 0.5, LY, H)), ((LX - 0.5, -LY, H - 0.6), (LX, LY, H))]):
    bloco(f"se_sanca_{k}", mn, mx, M_RODAPE, 0.12)
# luminária pendente no centro
cyl("se_pendente_fio", 0, 4, H - 3, H, 0.05, 0.05, mat_flat("se_fio", (0.05, 0.05, 0.05), rough=0.5), C, seg=6)
cyl("se_pendente_cupula", 0, 4, H - 4.2, H - 2.9, 2.2, 0.7, mat_flat("se_cupula", (0.95, 0.92, 0.85), rough=0.7), C, seg=32)
sphere("se_pendente_lampada", (0, 4, H - 4.1), 0.5, mat_flat("se_lampada", (1, 0.95, 0.8), rough=0.3, emit=(1, 0.9, 0.7), emit_str=4.0), C, sub=2)
# paredes (janela na parede -X, porta na parede +X)
paredes = [((-LX, LY, 0), (LX, LY + 0.6, H)), ((-LX, -LY - 0.6, 0), (LX, -LY, H)),
           ((LX, -LY, 0), (LX + 0.6, -2, H)), ((LX, 4.5, 0), (LX + 0.6, LY, H)), ((LX, -2, 10.5), (LX + 0.6, 4.5, H)),
           ((-LX - 0.6, -LY, 0), (-LX, -9, H)), ((-LX - 0.6, 9, 0), (-LX, LY, H)), ((-LX - 0.6, -9, 0), (-LX, 9, 3.5)), ((-LX - 0.6, -9, 11.5), (-LX, 9, H))]
for k, (mn, mx) in enumerate(paredes): uv_mundo(bloco(f"se_parede_{k}", mn, mx, M_PAREDE, 0), 4.0, "auto")
for k, (mn, mx) in enumerate([((-LX, LY - 0.2, 0), (LX, LY, 0.7)), ((-LX, -LY, 0), (LX, -LY + 0.2, 0.7)), ((LX - 0.2, -LY, 0), (LX, -2, 0.7)), ((LX - 0.2, 4.5, 0), (LX, LY, 0.7)), ((-LX, -LY, 0), (-LX + 0.2, -9, 0.7)), ((-LX, 9, 0), (-LX + 0.2, LY, 0.7))]):
    bloco(f"se_rodape_{k}", mn, mx, M_RODAPE, 0.02)
# janela: caixilho, vidro, peitoril, cortinas
for k, (mn, mx) in enumerate([((-LX - 0.7, -9, 3.3), (-LX + 0.3, 9, 3.6)), ((-LX - 0.7, -9, 11.3), (-LX + 0.3, 9, 11.6)), ((-LX - 0.7, -9.2, 3.3), (-LX + 0.2, -8.8, 11.6)), ((-LX - 0.7, 8.8, 3.3), (-LX + 0.2, 9.2, 11.6)), ((-LX - 0.7, -0.2, 3.3), (-LX + 0.2, 0.2, 11.6))]):
    bloco(f"se_caixilho_{k}", mn, mx, M_BRANCO, 0.04)
bloco("se_vidro", (-LX - 0.35, -9, 3.5), (-LX - 0.3, 9, 11.5), M_VIDRO, 0)
bloco("se_peitoril", (-LX - 0.2, -9.6, 3.1), (-LX + 0.8, 9.6, 3.4), M_BRANCO, 0.05)
cyl("se_varao", 0, 0, 0, 1, 0.1, 0.1, M_PRETO, C).scale = (1, 1, 1)
tube("se_varao_cortina", [(-LX + 0.6, -12, 12.4), (-LX + 0.6, 12, 12.4)], 0.1, M_PRETO, C)
for s in (-1, 1):
    for k in range(6):
        bloco(f"se_cortina_{s}_{k}", (-LX + 0.35, s * 9.5 + (k - 3) * 0.55 * s - 0.3, 0.9), (-LX + 0.85 + 0.15 * (k % 2), s * 9.5 + (k - 3) * 0.55 * s + 0.3, 12.3), M_CORTINA, 0.2)
# quintal lá fora: grama, cerca, árvores e céu pintado
M_GRAMA = mat_flat("se_grama", (0.28, 0.55, 0.18), rough=0.9)
plane("se_quintal", (-90, -60), (-LX - 0.6, 60), -0.1, M_GRAMA, C)
for k in range(22): bloco(f"se_cerca_{k}", (-48, -40 + k * 3.8, 0), (-47.4, -38.8 + k * 3.8, 6), M_BRANCO, 0.08)
bloco("se_cerca_trilho", (-48.2, -42, 4.0), (-47.2, 44, 4.5), M_BRANCO, 0.05)
M_TR = mat_flat("se_tronco", (0.35, 0.22, 0.13), rough=0.9); M_CP = mat_flat("se_copa", (0.22, 0.48, 0.16), rough=0.85)
for k, (x, y, s) in enumerate([(-60, -20, 1.2), (-70, 15, 1.4), (-55, 30, 1.0), (-80, -45, 1.6)]):
    cyl(f"se_arv_tronco_{k}", x, y, 0, 9 * s, 0.9 * s, 0.7 * s, M_TR, C, seg=8); sphere(f"se_arv_copa_{k}", (x, y, 12 * s), 6 * s, M_CP, C, sub=2)
ceu = mat_flat("se_ceu", (0.45, 0.7, 0.95), rough=1.0, emit=(0.55, 0.78, 1.0), emit_str=0.8)
bloco("se_ceu", (-120, -100, -5), (-119, 100, 80), ceu, 0)
# sofá de 3 lugares encostado em +Y, olhando para -Y
SX, SY = 0, LY - 3.4
bloco("se_sofa_base", (SX - 9, SY - 2.6, 0.5), (SX + 9, SY + 2.4, 2.4), M_SOFA, 0.3)
bloco("se_sofa_encosto", (SX - 9, SY + 1.0, 0.5), (SX + 9, SY + 2.6, 6.0), M_SOFA, 0.4)
for s in (-1, 1): bloco(f"se_sofa_braco_{s}", (SX + s * 9 - 1.2, SY - 2.6, 0.5), (SX + s * 9 + 1.2 * (1 if s > 0 else -1) * 0 + (1.2 if s > 0 else 0) - (0 if s > 0 else 1.2) + 1.2 * (0 if s > 0 else 1) , SY + 2.6, 4.0), M_SOFA, 0.4)
for k in range(3): bloco(f"se_sofa_assento_{k}", (SX - 7.8 + k * 5.2, SY - 2.6, 2.3), (SX - 2.8 + k * 5.2, SY + 1.0, 3.2), M_SOFA, 0.35)
for k, (x, r) in enumerate([(-6.5, 0.2), (6.5, -0.25)]): rodar(bloco(f"se_almofada_{k}", (-1.3, -0.4, -1.2), (1.3, 0.4, 1.2), M_ALMOF[k], 0.4), rx=-0.25, rz=r, loc=(SX + x, SY + 0.4, 4.3))
for s in (-1, 1): [bloco(f"se_sofa_pe_{s}_{t}", (SX + s * 8.6 - 0.25, SY + t * 2 - 0.25, 0), (SX + s * 8.6 + 0.25, SY + t * 2 + 0.25, 0.5), M_MAD_ESC, 0.05) for t in (-1, 1)]
# poltrona (lado +X, virada para o centro)
PX, PY = 15, 4
bloco("se_poltrona_base", (PX - 3, PY - 3, 0.5), (PX + 3, PY + 3, 2.6), M_POLTRONA, 0.35)
bloco("se_poltrona_encosto", (PX + 1.6, PY - 3, 0.5), (PX + 3.2, PY + 3, 6), M_POLTRONA, 0.4)
for s in (-1, 1): bloco(f"se_poltrona_braco_{s}", (PX - 3, PY + s * 3 - (1.2 if s > 0 else 0) , 0.5), (PX + 3, PY + s * 3 + (0 if s > 0 else 1.2), 4), M_POLTRONA, 0.35)
# mesa de centro, tapete
tap = img("se_tapete", (-10, -4, 0.0), (10, 10, 0.08), os.path.join(TX, "tapete.png"), "xy", rough=0.95)
bloco("se_mesa_tampo", (-5, 0.5, 2.2), (5, 5.5, 2.6), M_MAD, 0.1)
for x in (-4.5, 4.5):
    for y in (1, 5): bloco(f"se_mesa_pe_{x}_{y}", (x - 0.25, y - 0.25, 0), (x + 0.25, y + 0.25, 2.2), M_MAD, 0.05)
bloco("se_revista", (-3, 2, 2.6), (-0.6, 4.2, 2.7), mat_flat("se_revista", (0.85, 0.3, 0.3), rough=0.6), 0.02)
cyl("se_caneca", 2.5, 3, 2.6, 3.3, 0.35, 0.35, mat_flat("se_caneca", (0.9, 0.9, 0.86), rough=0.5), C, seg=16)
# rack + TV na parede -Y
bloco("se_rack", (-9, -LY + 0.2, 0), (9, -LY + 3.2, 3.2), M_MAD_ESC, 0.1)
for k in range(3): bloco(f"se_rack_porta_{k}", (-8.5 + k * 5.8, -LY + 3.2, 0.4), (-3.3 + k * 5.8, -LY + 3.3, 2.8), M_MAD, 0.04)
bloco("se_tv_corpo", (-7.5, -LY + 0.6, 4.4), (7.5, -LY + 1.2, 12.6), M_PRETO, 0.1)
img("se_tv_tela", (-7.1, -LY + 1.2, 4.8), (7.1, -LY + 1.25, 12.2), os.path.join(TX, "tv.png"), "xz", rough=0.2, emit=0.7, flip=True)
bloco("se_tv_pe", (-1.5, -LY + 0.8, 3.2), (1.5, -LY + 2.2, 4.4), M_PRETO, 0.05)
# estante com livros (canto -X,-Y) e porta-retratos
EX0, EX1 = -LX + 0.6, -LX + 3.2; EY0, EY1 = -LY + 1, -LY + 9
bloco("se_estante_lado_a", (EX0, EY0, 0), (EX1, EY0 + 0.4, 12), M_MAD_ESC, 0.04); bloco("se_estante_lado_b", (EX0, EY1 - 0.4, 0), (EX1, EY1, 12), M_MAD_ESC, 0.04)
for k in range(5):
    z = 0.3 + k * 2.8; bloco(f"se_prateleira_{k}", (EX0, EY0, z), (EX1, EY1, z + 0.3), M_MAD_ESC, 0.03)
    if k < 4: img(f"se_livros_{k}", (EX0 + 0.5, EY0 + 0.6 + (k % 2) * 1.5, z + 0.3), (EX0 + 2.2, EY1 - 0.6, z + 2.4), os.path.join(TX, "livros.png"), "yz", rough=0.7)
for k, q in enumerate(["quadro_a", "quadro_b"]):
    img(f"se_{q}", (-8 + k * 11, LY - 0.05 - 0.1, 7.4 + k * 0.6), (-2 + k * 11, LY - 0.05, 11.4 + k * 0.6), os.path.join(TX, q + ".png"), "xz", rough=0.6)
    bloco(f"se_moldura_{k}", (-8.3 + k * 11, LY - 0.08, 7.1 + k * 0.6), (-1.7 + k * 11, LY + 0.0, 11.7 + k * 0.6), M_MAD_ESC, 0.04)
for k in range(3): rodar(bloco(f"se_porta_retrato_{k}", (-0.05, -0.6, 0), (0.05, 0.6, 1.4), M_MAD, 0.03), loc=(EX0 + 1.4, EY0 + 1.5 + k * 1.6 if False else -LY + 2.0 + k * 2.5, 11.4 if False else 3.4), rz=0) if False else None
bloco("se_porta_retrato_rack_a", (5.5, -LY + 1.6, 3.2), (7.0, -LY + 1.9, 4.6), M_MAD, 0.03); bloco("se_porta_retrato_rack_b", (-7.2, -LY + 1.6, 3.2), (-5.6, -LY + 1.9, 4.3), M_MAD, 0.03)
# abajur e planta
cyl("se_abajur_pe", 11, LY - 3, 0, 6.5, 0.18, 0.18, M_PRETO, C, seg=10); bloco("se_abajur_base", (10.2, LY - 3.8, 0), (11.8, LY - 2.2, 0.3), M_PRETO, 0.05)
cyl("se_abajur_cupula", 11, LY - 3, 6.2, 8.2, 1.4, 0.9, M_LUZ, C, seg=24)
cyl("se_vaso", -15, LY - 3, 0, 2.6, 1.3, 1.0, M_VASO, C, seg=20)
for k in range(9):
    a_ = k * 0.7; rodar(bloco(f"se_folha_{k}", (-0.35, -0.08, 0), (0.35, 0.08, 3.6), M_PLANTA, 0.12), rx=0.45 * math.cos(a_), ry=0.45 * math.sin(a_), loc=(-15, LY - 3, 2.4))
# mesinhas laterais do sofá, manta, mais almofadas, relógio, prateleira sobre a TV, cesto, livros na mesa
for s_ in (-1, 1):
    x = SX + s_ * 11.8
    bloco(f"se_mesinha_{s_}", (x - 1.3, SY - 1.3, 3.2), (x + 1.3, SY + 1.3, 3.5), M_MAD, 0.06)
    for dx in (-1, 1):
        for dy in (-1, 1): bloco(f"se_mesinha_pe_{s_}_{dx}_{dy}", (x + dx * 1.05 - 0.12, SY + dy * 1.05 - 0.12, 0), (x + dx * 1.05 + 0.12, SY + dy * 1.05 + 0.12, 3.2), M_MAD, 0.03)
bloco("se_mesinha_livros", (-12.6, SY - 0.8, 3.5), (-11.0, SY + 0.6, 4.0), mat_flat("se_livro_verde", (0.2, 0.45, 0.35), rough=0.6), 0.03)
cyl("se_mesinha_vaso", -11.6, SY + 0.2, 4.0, 5.0, 0.35, 0.25, M_VASO, C, seg=16)
for k in range(5): rodar(bloco(f"se_flor_{k}", (-0.06, -0.06, 0), (0.06, 0.06, 1.4), M_PLANTA, 0.03), rx=0.25 * math.cos(k * 1.3), ry=0.25 * math.sin(k * 1.3), loc=(-11.6, SY + 0.2, 4.9))
for k in range(5): sphere(f"se_flor_cab_{k}", (-11.6 + 0.35 * math.sin(k * 1.3), SY + 0.2 - 0.35 * math.cos(k * 1.3), 6.3), 0.22, mat_flat("se_flor", (0.95, 0.45, 0.35) if k % 2 else (0.98, 0.85, 0.3), rough=0.6), C, sub=2)
rodar(bloco("se_manta", (-0.25, -2.4, -1.4), (0.25, 2.4, 1.4), mat_flat("se_manta", (0.75, 0.62, 0.42), rough=0.95), 0.2), loc=(SX + 8.6, SY - 0.4, 3.7), ry=0.15)
for k, (x, c) in enumerate([(-3.2, (0.3, 0.45, 0.7)), (2.8, (0.9, 0.72, 0.3))]): rodar(bloco(f"se_almofada_extra_{k}", (-1.2, -0.4, -1.1), (1.2, 0.4, 1.1), mat_flat(f"se_almof_extra_{k}", c, rough=0.85), 0.4), rx=-0.3, rz=0.1 * (k - 0.5), loc=(SX + x, SY + 0.6, 4.1))
cyl("se_relogio", 0, 0, -0.1, 0.1, 1.1, 1.1, M_BRANCO, C, seg=32).rotation_euler = (math.pi / 2, 0, 0); C.objects["se_relogio"].location = (LX - 0.25 if False else 0, -LY + 0.15, 13.0 - 0.4) if False else (14, LY - 0.15, 10)
bloco("se_relogio_aro", (12.8, LY - 0.12, 8.8), (15.2, LY - 0.02, 11.2), M_MAD_ESC, 0.5)
bloco("se_relogio_pont_a", (13.95, LY - 0.4, 10), (14.05, LY - 0.3, 10.8), M_PRETO, 0.01); bloco("se_relogio_pont_b", (14, LY - 0.4, 9.95), (14.6, LY - 0.3, 10.05), M_PRETO, 0.01)
bloco("se_prateleira_tv", (-9, -LY + 0.2, 13.0 - 0.2 - 0.0), (9, -LY + 1.6, 13.0), M_MAD_ESC, 0.05) if False else bloco("se_prateleira_tv", (-11, -LY + 0.2, 12.9 - 0.25), (-7.6, -LY + 1.6, 12.9), M_MAD_ESC, 0.04)
cyl("se_cesto", 13, -LY + 3, 0, 2.2, 1.2, 1.4, mat_flat("se_vime", (0.72, 0.55, 0.32), rough=0.9), C, seg=20)
for k in range(3): sphere(f"se_novelo_{k}", (12.6 + k * 0.5, -LY + 3 + (k - 1) * 0.4, 2.3), 0.5, mat_flat(f"se_novelo_{k}", [(0.85, 0.3, 0.3), (0.3, 0.5, 0.85), (0.95, 0.85, 0.4)][k], rough=0.95), C, sub=2)
bloco("se_mesa_livro_a", (0.5, 1.2, 2.6), (3.6, 3.4, 2.9), mat_flat("se_livro_mesa_a", (0.2, 0.3, 0.55), rough=0.6), 0.03)
bloco("se_controle", (-0.4, 4.4, 2.6), (0.2, 5.2, 2.75), M_PRETO, 0.05)
# porta para o corredor (parede +X), aberta para dentro
bloco("se_porta", (LX - 0.1, -2, 0), (LX + 0.1, 4.5, 10.3), M_MAD, 0.05).rotation_euler = (0, 0, 0)
bloco("se_corredor_fundo", (LX + 8, -6, 0), (LX + 8.4, 8, H), M_PAREDE, 0)
plane("se_corredor_piso", (LX, -6), (LX + 8, 8), 0, M_PISO, C)
fim("Cenarios", "Sala de estar: piso de tábuas, paredes bege, janela com cortinas para o quintal, sofá verde, poltrona, mesa de centro, tapete, rack com TV, estante com livros, abajur, planta, quadros, porta. 44 x 32 x 14.", ("casa", "sala", "interior", "cenario"))
