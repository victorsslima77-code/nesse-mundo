"""QUARTO INFANTIL do Léo (episódio 'O Pior Anjo da Guarda'): mesmo padrão de acabamento da sala_estar e sala_aula.
Piso de tábuas PBR, paredes listradas suaves, rodapé, cama com vão livre embaixo (z 0..1,35) para achar o diário,
criado-mudo com abajur solto e tombável (qi_abajur), escrivaninha com cadeira/livros, estante com brinquedos,
tapete com estrela, pôster espacial, porta em +X com viga caída animável (qi_viga_porta), janela em -X com estados
inteira/quebrada (qi_janela_vidro / qi_janela_quebrada + qi_cacos_chao) e tronco de árvore tombável do lado de fora
(qi_arvore_queda), além de teto/vigas centrais separadas (qi_teto_desaba_0..2, qi_viga_queda_0..1, qi_entulho_chao)
para rachar e desabar no clímax. Origem no centro do piso (38 x 32 x 14)."""
import os
NOME, NOME_COLECAO = "quarto_infantil", "CENARIO_QUARTO_INFANTIL"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

TX = os.path.join(ROOT, "biblioteca", "texturas", "anjo_episodio")
TX_SE = os.path.join(ROOT, "biblioteca", "texturas", "sala_estar")

M_PISO = mat_pbr("qi_piso", "plank_flooring", tile=16, tint=(1.0, 0.92, 0.82))
M_PAREDE = mat_tex("qi_parede", os.path.join(TX, "quarto_parede.png"), rough=0.85)
M_TETO = mat_tex("qi_teto", os.path.join(ROOT, "biblioteca", "texturas", "reboco", "creme.png"), rough=0.90)
M_MAD = mat_pbr("qi_madeira", "wood_planks", tile=5, tint=(0.90, 0.72, 0.50))
M_MAD_ESC = mat_pbr("qi_madeira_esc", "dark_wooden_planks", tile=5, tint=(0.76, 0.62, 0.48))
M_VIGA = mat_pbr("qi_viga_mad", "medieval_wood", tile=6, tint=(0.68, 0.54, 0.40))
M_TRONCO = mat_pbr("qi_tronco_arv", "bark_brown_01", tile=5, tint=(0.55, 0.42, 0.34))
M_BRASA = mat_flat("qi_brasa", (0.95, 0.32, 0.06), rough=0.45, emit=(1.0, 0.38, 0.08), emit_str=3.5)

M_RODAPE = mat_flat("qi_rodape", (0.93, 0.92, 0.89), rough=0.48)
M_BRANCO = mat_flat("qi_branco", (0.92, 0.91, 0.88), rough=0.45)
M_CORTINA = mat_flat("qi_cortina", (0.26, 0.46, 0.72), rough=0.88)
M_VIDRO = mat_flat("qi_vidro", (0.72, 0.84, 0.92), rough=0.06, alpha=0.22)
M_COLCHAO = mat_flat("qi_colchao", (0.93, 0.92, 0.90), rough=0.82)
M_COBERTA = mat_flat("qi_coberta", (0.20, 0.44, 0.78), rough=0.85)
M_DOBRA = mat_flat("qi_dobra", (0.92, 0.46, 0.16), rough=0.85)
M_TRAV = mat_flat("qi_travesseiro", (0.95, 0.93, 0.88), rough=0.82)
M_METAL = mat_flat("qi_metal", (0.28, 0.30, 0.34), rough=0.38, metal=0.72)
M_OURO = mat_flat("qi_latao", (0.82, 0.66, 0.28), rough=0.36, metal=0.75)
M_ABAJUR = mat_flat("qi_abajur_luz", (1.0, 0.92, 0.72), rough=0.58, emit=(1.0, 0.86, 0.56), emit_str=1.7)
M_LIVRO_A = mat_flat("qi_livro_a", (0.82, 0.24, 0.22), rough=0.62)
M_LIVRO_B = mat_flat("qi_livro_b", (0.22, 0.58, 0.32), rough=0.62)
M_LIVRO_C = mat_flat("qi_livro_c", (0.92, 0.72, 0.18), rough=0.62)
M_RACHADURA = mat_flat("qi_rachadura", (0.12, 0.10, 0.09), rough=0.92)
M_ENTULHO = mat_pbr("qi_entulho_mat", "concrete", tile=6, tint=(0.82, 0.79, 0.74))

LX, LY, H = 19, 16, 14

# 1. Piso e tapete central
piso = plane("qi_piso", (-LX, -LY), (LX, LY), 0, M_PISO, C)
uv_mundo(piso, 16.0)
img("qi_tapete", (-7.5, -5.5, 0.0), (7.5, 7.5, 0.08), os.path.join(TX, "quarto_tapete.png"), "xy", rough=0.92)

# 2. Paredes (janela grande em -X, porta em +X)
paredes = [
    ((-LX, LY, 0), (LX, LY + 0.6, H)),
    ((-LX, -LY - 0.6, 0), (LX, -LY, H)),
    # Parede +X com vao da porta (y -3.5 a 3.5, z 0 a 10.3)
    ((LX, -LY, 0), (LX + 0.6, -3.5, H)),
    ((LX, 3.5, 0), (LX + 0.6, LY, H)),
    ((LX, -3.5, 10.3), (LX + 0.6, 3.5, H)),
    # Parede -X com vao da janela (y -7 a 7, z 3.5 a 11.2)
    ((-LX - 0.6, -LY, 0), (-LX, -7.0, H)),
    ((-LX - 0.6, 7.0, 0), (-LX, LY, H)),
    ((-LX - 0.6, -7.0, 0), (-LX, 7.0, 3.5)),
    ((-LX - 0.6, -7.0, 11.2), (-LX, 7.0, H)),
]
for k, (mn, mx) in enumerate(paredes):
    uv_mundo(bloco(f"qi_parede_{k}", mn, mx, M_PAREDE, 0), 4.0, "auto")

# Rodapes e sancas
for k, (mn, mx) in enumerate([
    ((-LX, LY - 0.2, 0), (LX, LY, 0.7)),
    ((-LX, -LY, 0), (LX, -LY + 0.2, 0.7)),
    ((LX - 0.2, -LY, 0), (LX, -3.5, 0.7)),
    ((LX - 0.2, 3.5, 0), (LX, LY, 0.7)),
    ((-LX, -LY, 0), (-LX + 0.2, LY, 0.7)),
]):
    bloco(f"qi_rodape_{k}", mn, mx, M_RODAPE, 0.02)

for k, (mn, mx) in enumerate([
    ((-LX, LY - 0.45, H - 0.55), (LX, LY, H)),
    ((-LX, -LY, H - 0.55), (LX, -LY + 0.45, H)),
    ((-LX, -LY, H - 0.55), (-LX + 0.45, LY, H)),
    ((LX - 0.45, -LY, H - 0.55), (LX, LY, H)),
]):
    bloco(f"qi_sanca_{k}", mn, mx, M_RODAPE, 0.10)

# 3. Teto fixo nas bordas + zona central destacavel (racha e desaba no climax!)
teto_bordas = [
    ((-LX, -LY, H), (-7.5, LY, H + 0.45)),
    ((7.5, -LY, H), (LX, LY, H + 0.45)),
    ((-7.5, -LY, H), (7.5, -6.5, H + 0.45)),
    ((-7.5, 6.5, H), (7.5, LY, H + 0.45)),
]
for k, (mn, mx) in enumerate(teto_bordas):
    uv_mundo(bloco(f"qi_teto_fixo_{k}", mn, mx, M_TETO, 0), 10.0, "auto")

# Vigas fixas nas bordas do teto
for vx in (-13.0, 13.0):
    uv_mundo(bloco(f"qi_viga_fixa_{vx:.0f}", (vx - 0.55, -LY, H - 0.85), (vx + 0.55, LY, H), M_VIGA, 0.05), 6.0, "auto")

# Pecas centrais do teto (animaveis no climax para rachar, balancar e desabar!)
for k, (x0, x1, y0, y1) in enumerate([(-7.5, 0.0, -6.5, 6.5), (0.0, 7.5, -6.5, 0.2), (0.0, 7.5, 0.2, 6.5)]):
    cx, cy = (x0 + x1) * 0.5, (y0 + y1) * 0.5
    hx, hy = (x1 - x0) * 0.5, (y1 - y0) * 0.5
    p = bloco(f"qi_teto_desaba_{k}", (-hx, -hy, -0.22), (hx, hy, 0.22), M_TETO, 0.03)
    uv_mundo(p, 8.0, "auto")
    p.location = (cx, cy, H + 0.22)

# Duas vigas centrais que caem no climax
for k, vx in enumerate((-3.2, 3.2)):
    v = bloco(f"qi_viga_queda_{k}", (-0.52, -7.2, -0.45), (0.52, 7.2, 0.45), M_VIGA, 0.05)
    uv_mundo(v, 6.0, "auto")
    v.location = (vx, 0.0, H - 0.45)

# Rachadura escura no teto (visivel quando o teto comeca a ceder)
pts_r = [(-6.2, -2.5, H - 0.04), (-2.0, -0.8, H - 0.04), (0.5, 1.4, H - 0.04), (3.8, -0.6, H - 0.04), (6.4, 2.2, H - 0.04)]
tube("qi_teto_rachadura", pts_r, 0.14, M_RACHADURA, C, res=2)

# Entulho do teto no chao (mostrado apos BUUUM!)
ent_parts = []
for k, (ex, ey, sx, sy, sz, rz) in enumerate([
    (-1.8, 0.5, 2.4, 1.8, 0.55, 0.35), (1.6, -1.2, 2.2, 1.5, 0.50, -0.42),
    (0.2, 2.2, 1.8, 1.4, 0.48, 0.80), (-2.6, -1.8, 1.4, 1.1, 0.45, -0.25),
    (2.5, 1.6, 1.5, 1.2, 0.42, 0.55), (0.0, 0.0, 3.0, 0.7, 0.65, 0.18),
]):
    ob = bloco(f"qi_ent_{k}", (-sx * 0.5, -sy * 0.5, 0.0), (sx * 0.5, sy * 0.5, sz), M_VIGA if k == 5 else M_ENTULHO, 0.06)
    ob.location = (ex, ey, 0.0)
    ob.rotation_euler = (0.0, 0.0, rz)
    ent_parts.append(ob)
join(ent_parts, "qi_entulho_chao")

# Luminaria pendente no teto
cyl("qi_pendente_fio", 0, 1.0, H - 2.6, H, 0.05, 0.05, M_METAL, C, seg=8)
cyl("qi_pendente_cupula", 0, 1.0, H - 3.6, H - 2.5, 1.9, 0.65, M_BRANCO, C, seg=24)
sphere("qi_pendente_lampada", (0, 1.0, H - 3.45), 0.45, M_ABAJUR, C, sub=2)

# 4. Janela em -X (estados: qi_janela_vidro inteira vs qi_janela_quebrada + qi_cacos_chao)
for k, (mn, mx) in enumerate([
    ((-LX - 0.7, -7.0, 3.3), (-LX + 0.3, 7.0, 3.6)),
    ((-LX - 0.7, -7.0, 11.0), (-LX + 0.3, 7.0, 11.3)),
    ((-LX - 0.7, -7.2, 3.3), (-LX + 0.2, -6.8, 11.3)),
    ((-LX - 0.7, 6.8, 3.3), (-LX + 0.2, 7.2, 11.3)),
    ((-LX - 0.7, -0.18, 3.3), (-LX + 0.2, 0.18, 11.3)),
]):
    bloco(f"qi_caixilho_{k}", mn, mx, M_BRANCO, 0.04)
bloco("qi_peitoril", (-LX - 0.2, -7.6, 3.1), (-LX + 0.8, 7.6, 3.4), M_BRANCO, 0.05)
bloco("qi_janela_vidro", (-LX - 0.35, -6.8, 3.6), (-LX - 0.28, 6.8, 11.0), M_VIDRO, 0)

# Vidro quebrado (cacos pontudos na moldura + cacos no chao)
c_mold = []
for k, (cy, cz, sy, sz, rx) in enumerate([
    (-6.1, 4.4, 1.4, 1.6, 0.25), (-5.8, 9.8, 1.6, 1.8, -0.30),
    (5.9, 4.5, 1.6, 1.5, -0.22), (5.8, 10.1, 1.7, 1.5, 0.28),
    (-1.4, 10.4, 1.8, 1.1, 0.18), (1.8, 4.1, 1.9, 1.0, -0.20),
]):
    sh = bloco(f"qi_sh_{k}", (-0.04, -sy * 0.5, -sz * 0.5), (0.04, sy * 0.5, sz * 0.5), M_VIDRO, 0.01)
    sh.location = (-LX - 0.32, cy, cz)
    sh.rotation_euler = (rx, 0.0, 0.0)
    c_mold.append(sh)
join(c_mold, "qi_janela_quebrada")

c_chao = []
for k, (cx, cy, s, rz) in enumerate([
    (-16.5, -3.2, 0.85, 0.4), (-15.2, -0.6, 0.70, 1.2), (-17.1, 2.4, 0.95, 2.1),
    (-14.4, 1.3, 0.65, 0.8), (-16.0, 4.5, 0.78, 1.7), (-13.8, -2.1, 0.60, 2.6),
]):
    sh = bloco(f"qi_cc_{k}", (-s * 0.5, -s * 0.35, 0.02), (s * 0.5, s * 0.35, 0.07), M_VIDRO, 0.01)
    sh.location = (cx, cy, 0.0)
    sh.rotation_euler = (0.0, 0.0, rz)
    c_chao.append(sh)
join(c_chao, "qi_cacos_chao")

# Cortinas laterais
tube("qi_varao_cortina", [(-LX + 0.6, -9.8, 12.1), (-LX + 0.6, 9.8, 12.1)], 0.10, M_METAL, C)
for s in (-1, 1):
    for k in range(5):
        bloco(f"qi_cortina_{s}_{k}", (-LX + 0.35, s * 7.6 + (k - 2) * 0.45 * s - 0.25, 0.9), (-LX + 0.82 + 0.14 * (k % 2), s * 7.6 + (k - 2) * 0.45 * s + 0.25, 12.0), M_CORTINA, 0.16)

# Quintal fora da janela + Arvore grande tombavel (qi_arvore_queda, pivot na base em -26, 0, 0)
M_GRAMA = mat_pbr("qi_grama", "grass_ground", tile=14, tint=(0.68, 0.82, 0.52))
qplane = plane("qi_quintal", (-85, -55), (-LX - 0.6, 55), -0.1, M_GRAMA, C)
uv_mundo(qplane, 14.0)
for k in range(18):
    bloco(f"qi_cerca_{k}", (-44, -34 + k * 4.0, 0), (-43.4, -32.8 + k * 4.0, 5.5), M_BRANCO, 0.06)
bloco("qi_cerca_trilho", (-44.2, -36, 3.8), (-43.2, 36, 4.3), M_BRANCO, 0.04)

# Arvore gigante de fora (pivot na base em x = -27, y = 0, z = 0; ao girar ry = +1.15 tomba direto na janela!)
arv_parts = []
tr = cyl("qi_arvq_tr", 0, 0, 0, 17.0, 1.55, 0.95, M_TRONCO, C, seg=10)
uv_mundo(tr, 5.0, "auto")
arv_parts.append(tr)
# Galhos saindo do topo + brasas emissivas (visiveis quando o raio acerta)
for k, (ang, z0, comp, rad) in enumerate([(0.3, 10.5, 6.2, 0.48), (-0.4, 12.2, 5.8, 0.42), (1.1, 13.5, 5.2, 0.38), (-1.2, 11.4, 5.5, 0.40)]):
    g_ob = cyl(f"qi_arvq_g{k}", 0, 0, 0, comp, rad, rad * 0.4, M_TRONCO, C, seg=7)
    g_ob.rotation_euler = (math.sin(ang) * 0.75, math.cos(ang) * 0.75, 0.0)
    g_ob.location = (0, 0, z0)
    arv_parts.append(g_ob)
    br = sphere(f"qi_arvq_br{k}", (math.cos(ang) * comp * 0.45, math.sin(ang) * comp * 0.45, z0 + comp * 0.55), 0.75, M_BRASA, C, sub=2)
    arv_parts.append(br)
arvq = join(arv_parts, "qi_arvore_queda")
arvq.location = (-27.0, 0.0, 0.0)

# 5. Cama contra a parede -Y (canto -X, -Y) com vao livre embaixo (z = 0..1.35) para o diario!
BX0, BX1, BY0, BY1 = -14.8, -4.6, -15.2, -5.2
# 4 pes altos da cama deixando vao claro embaixo
for ix, x in enumerate((BX0 + 0.35, BX1 - 0.35)):
    for iy, y in enumerate((BY0 + 0.35, BY1 - 0.35)):
        bloco(f"qi_cama_pe_{ix}_{iy}", (x - 0.32, y - 0.32, 0.0), (x + 0.32, y + 0.32, 1.45), M_MAD_ESC, 0.05)
bloco("qi_cama_estrut", (BX0, BY0, 1.35), (BX1, BY1, 2.20), M_MAD, 0.08)
bloco("qi_cama_cabeceira", (BX0 - 0.15, BY0 - 0.25, 0.0), (BX1 + 0.15, BY0 + 0.40, 6.2), M_MAD_ESC, 0.12)
bloco("qi_cama_colchao", (BX0 + 0.25, BY0 + 0.42, 2.15), (BX1 - 0.25, BY1 - 0.25, 3.35), M_COLCHAO, 0.22)
bloco("qi_cama_coberta", (BX0 + 0.12, BY0 + 2.8, 2.55), (BX1 - 0.12, BY1 - 0.05, 3.52), M_COBERTA, 0.24)
bloco("qi_cama_dobra", (BX0 + 0.10, BY0 + 2.4, 3.22), (BX1 - 0.10, BY0 + 4.1, 3.62), M_DOBRA, 0.18)
for k, px in enumerate((-12.2, -7.2)):
    bloco(f"qi_travesseiro_{k}", (px - 2.0, BY0 + 0.65, 3.30), (px + 2.0, BY0 + 2.35, 4.15), M_TRAV, 0.32)

# 6. Criado-mudo ao lado da cama + ABAJUR SOLTO (qi_abajur, pivot na base em (0.5, -13.2, 3.25) para tombar no final!)
CX, CY = 0.5, -13.2
bloco("qi_criado", (CX - 2.0, CY - 1.8, 0.0), (CX + 2.0, CY + 1.8, 3.25), M_MAD, 0.08)
bloco("qi_criado_gav1", (CX - 1.7, CY + 1.75, 1.8), (CX + 1.7, CY + 1.92, 2.95), M_MAD_ESC, 0.04)
bloco("qi_criado_gav2", (CX - 1.7, CY + 1.75, 0.45), (CX + 1.7, CY + 1.92, 1.60), M_MAD_ESC, 0.04)
sphere("qi_criado_pux1", (CX, CY + 2.02, 2.38), 0.16, M_OURO, C, sub=2)
sphere("qi_criado_pux2", (CX, CY + 2.02, 1.02), 0.16, M_OURO, C, sub=2)

# Abajur construido em volta da origem local e movido para o topo do criado-mudo!
ab_base = cyl("qi_ab_base", 0, 0, 0.0, 0.28, 0.82, 0.68, M_OURO, C, seg=20)
ab_haste = cyl("qi_ab_haste", 0, 0, 0.25, 1.65, 0.14, 0.12, M_OURO, C, seg=14)
ab_cup = cyl("qi_ab_cupula", 0, 0, 1.35, 2.75, 1.08, 0.64, M_ABAJUR, C, seg=24)
abajur = join([ab_base, ab_haste, ab_cup], "qi_abajur")
abajur.location = (CX, CY, 3.25)

# 7. Escrivaninha e cadeira contra a parede +Y (x -12..-2)
DX0, DX1, DY0, DY1 = -12.5, -2.5, 11.4, 15.4
bloco("qi_escrivaninha_tampo", (DX0, DY0, 3.45), (DX1, DY1, 3.80), M_MAD, 0.06)
bloco("qi_escrivaninha_lat_e", (DX0 + 0.2, DY0 + 0.2, 0.0), (DX0 + 0.7, DY1 - 0.2, 3.45), M_MAD_ESC, 0.04)
bloco("qi_escrivaninha_gav", (DX1 - 2.6, DY0 + 0.2, 0.0), (DX1 - 0.2, DY1 - 0.2, 3.45), M_MAD_ESC, 0.06)
bloco("qi_escrivaninha_livro1", (-11.2, 12.6, 3.80), (-8.8, 14.4, 4.15), M_LIVRO_A, 0.03)
bloco("qi_escrivaninha_livro2", (-10.9, 12.8, 4.15), (-9.0, 14.3, 4.45), M_LIVRO_B, 0.03)
cyl("qi_porta_lapis", -4.6, 14.0, 3.80, 4.65, 0.36, 0.36, M_LIVRO_C, C, seg=16)
# Cadeira da escrivaninha
bloco("qi_cadeira_assento", (-9.0, 8.8, 1.95), (-6.0, 11.2, 2.25), M_COBERTA, 0.12)
bloco("qi_cadeira_encosto", (-9.0, 8.6, 2.25), (-6.0, 9.0, 4.85), M_COBERTA, 0.12)
for sx in (-8.7, -6.3):
    for sy in (9.0, 10.9):
        bloco(f"qi_cad_pe_{sx:.0f}_{sy:.0f}", (sx - 0.14, sy - 0.14, 0.0), (sx + 0.14, sy + 0.14, 1.95), M_METAL, 0.03)

# 8. Estante de livros e brinquedos contra +Y (x 5..14)
EX0, EX1, EY0, EY1 = 5.0, 14.5, 12.8, 15.6
bloco("qi_estante_e", (EX0, EY0, 0), (EX0 + 0.45, EY1, 11.5), M_MAD_ESC, 0.04)
bloco("qi_estante_d", (EX1 - 0.45, EY0, 0), (EX1, EY1, 11.5), M_MAD_ESC, 0.04)
for k in range(5):
    z = 0.35 + k * 2.65
    bloco(f"qi_prateleira_{k}", (EX0, EY0, z), (EX1, EY1, z + 0.32), M_MAD_ESC, 0.03)
    if k < 3:
        img(f"qi_livros_{k}", (EX0 + 0.7, EY0 + 0.5, z + 0.32), (EX1 - 0.7, EY1 - 0.4, z + 2.25), os.path.join(TX_SE, "livros.png"), "xz", rough=0.72)
# Bola e caixas na prateleira de cima
sphere("qi_bola", (7.5, 14.2, 9.35), 0.95, M_DOBRA, C, sub=3)
bloco("qi_caixa_brinq", (10.2, 13.4, 8.62), (13.4, 15.2, 10.4), M_LIVRO_B, 0.08)

# Quadros / Poster nas paredes
img("qi_poster_espaco", (-10.5, LY - 0.12, 5.4), (-4.5, LY - 0.04, 12.4), os.path.join(TX, "quarto_poster.png"), "xz", rough=0.62)
bloco("qi_poster_mold", (-10.8, LY - 0.08, 5.1), (-4.2, LY + 0.02, 12.7), M_MAD_ESC, 0.04)
img("qi_quadro_cama", (-12.5, -LY + 0.04, 6.8), (-6.5, -LY + 0.12, 10.8), os.path.join(TX_SE, "quadro_a.png"), "xz", rough=0.62, flip=True)
bloco("qi_quadro_mold", (-12.8, -LY - 0.02, 6.5), (-6.2, -LY + 0.08, 11.1), M_MAD_ESC, 0.04)

# 9. Porta em +X + Viga travando a porta (qi_viga_porta) + corredor atras
bloco("qi_porta_bat_a", (LX - 0.15, -3.75, 0), (LX + 0.65, -3.45, 10.5), M_BRANCO, 0.04)
bloco("qi_porta_bat_b", (LX - 0.15, 3.45, 0), (LX + 0.65, 3.75, 10.5), M_BRANCO, 0.04)
bloco("qi_porta_bat_t", (LX - 0.15, -3.75, 10.25), (LX + 0.65, 3.75, 10.6), M_BRANCO, 0.04)
bloco("qi_porta", (LX - 0.05, -3.45, 0.05), (LX + 0.35, 3.45, 10.25), M_MAD, 0.06)
sphere("qi_macaneta", (LX - 0.25, -2.55, 4.4), 0.26, M_OURO, C, sub=2)
# Viga pesada caída na diagonal travando a porta (toggled visible na catastrofe!)
vp = bloco("qi_viga_porta", (-0.52, -4.6, -0.52), (0.52, 4.6, 0.52), M_VIGA, 0.06)
uv_mundo(vp, 5.0, "auto")
vp.location = (LX - 1.15, 0.0, 3.4)
vp.rotation_euler = (0.48, 0.0, 0.0)
# Corredor atras da porta
bloco("qi_corredor_fundo", (LX + 7.5, -6, 0), (LX + 8.0, 6, H), M_PAREDE, 0)
plane("qi_corredor_piso", (LX, -6), (LX + 7.5, 6), 0, M_PISO, C)

# 10. Cameras de revisao
CC = coll("CAM_QUARTO_INFANTIL")
for nome, p, t, lente in [
    ("cam_qi_geral", (15.5, -13.5, 8.2), (-5.5, 1.5, 3.8), 20),
    ("cam_qi_cama", (6.5, 3.5, 4.5), (-8.5, -10.5, 2.2), 24),
    ("cam_qi_janela", (8.5, -6.5, 6.0), (-18.5, 0.5, 6.2), 22),
    ("cam_qi_porta", (-8.5, -7.5, 5.8), (18.5, 0.0, 4.8), 24),
]:
    cd = bpy.data.cameras.new(nome); cd.lens = lente
    ob = bpy.data.objects.new(nome, cd); CC.objects.link(ob)
    ob.location = p; ob.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()

fim(
    "Cenarios",
    "Quarto infantil do Leo: piso de tabuas PBR, paredes listradas, cama com vao embaixo, criado-mudo com abajur solto (qi_abajur), escrivaninha, estante, tapete, poster, porta com viga travando (qi_viga_porta), janela inteira/quebrada com arvore tombavel (qi_arvore_queda) e teto central destacavel para desabamento. 38 x 32 x 14.",
    ("casa", "quarto", "interior", "cenario", "abajur"),
)
