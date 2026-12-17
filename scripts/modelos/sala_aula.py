"""SALA DE AULA ("O botão de avançar"): paredes em dois tons (barra verde-água até 5 de altura, creme acima), piso de
ladrilho bege e cinza, lousa verde com giz (HISTÓRIA DO BRASIL), mesa e cadeira do professor, 4 x 4 carteiras com
cadeira (vagas para alunos), janelas grandes na parede -X com vista para o pátio, relógio, cartazes, mapa, armário,
ventiladores de teto e luminárias. Origem no centro; a lousa fica na parede -Y (alunos olham para -Y)."""
import os
NOME, NOME_COLECAO = "sala_aula", "CENARIO_SALA_AULA"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "sala_aula")
M_PISO = mat_tex("sa_piso", os.path.join(TX, "piso.png"), rough=0.45)
M_BARRA = mat_tex("sa_parede_barra", os.path.join(ROOT, "biblioteca", "texturas", "reboco", "verde.png"), rough=0.6)
M_PAREDE = mat_tex("sa_parede", os.path.join(ROOT, "biblioteca", "texturas", "reboco", "creme.png"), rough=0.85)
M_MAD = mat_pbr("sa_madeira", "wood_planks", tile=4, tint=(0.95, 0.78, 0.55))
M_METAL = mat_flat("sa_metal", (0.2, 0.32, 0.55), rough=0.4, metal=0.3)
M_BRANCO = mat_flat("sa_branco", (0.92, 0.91, 0.88), rough=0.45)
M_PRETO = mat_flat("sa_preto", (0.06, 0.06, 0.07), rough=0.4)
M_VIDRO = mat_flat("sa_vidro", (0.7, 0.8, 0.88), rough=0.05, alpha=0.15)
M_LUZ = mat_flat("sa_luminaria", (1, 1, 0.96), rough=0.4, emit=(1, 0.98, 0.92), emit_str=2.0)
LX, LY, H = 24, 20, 14
p = plane("sa_piso", (-LX, -LY), (LX, LY), 0, M_PISO, C); uv_mundo(p, 5.0)
bloco("sa_teto", (-LX, -LY, H), (LX, LY, H + 0.4), M_BRANCO, 0)
def parede(nome, mn, mx):
    """parede com barra verde até z=5 e friso"""
    uv_mundo(bloco(nome + "_barra", mn, (mx[0], mx[1], min(mx[2], 5.0)), M_BARRA, 0), 8.0, "auto")
    if mx[2] > 5.0: uv_mundo(bloco(nome + "_alta", (mn[0], mn[1], max(mn[2], 5.0)), mx, M_PAREDE, 0), 8.0, "auto")
parede("sa_parede_lousa", (-LX, -LY - 0.6, 0), (LX, -LY, H)); parede("sa_parede_fundo", (-LX, LY, 0), (LX, LY + 0.6, H))
parede("sa_parede_porta_a", (LX, -LY, 0), (LX + 0.6, 8, H)); parede("sa_parede_porta_b", (LX, 13, 0), (LX + 0.6, LY, H)); parede("sa_parede_porta_c", (LX, 8, 10.5), (LX + 0.6, 13, H))
parede("sa_parede_jan_baixo", (-LX - 0.6, -LY, 0), (-LX, LY, 4.5)); parede("sa_parede_jan_cima", (-LX - 0.6, -LY, 12), (-LX, LY, H))
for k in range(5): parede(f"sa_pilar_jan_{k}", (-LX - 0.6, -LY + k * 10 - 0.8, 4.5), (-LX, -LY + k * 10 + 0.8, 12)) if k in (0, 4) else uv_mundo(bloco(f"sa_pilar_jan_{k}", (-LX - 0.6, -LY + k * 10 - 0.8, 4.5), (-LX, -LY + k * 10 + 0.8, 12), M_PAREDE, 0), 8.0, "auto")
for k in range(4):
    y0 = -LY + k * 10 + 0.8; y1 = y0 + 8.4
    bloco(f"sa_vidro_{k}", (-LX - 0.35, y0, 4.5), (-LX - 0.3, y1, 12), M_VIDRO, 0)
    for z in (4.5, 8.2, 12): bloco(f"sa_caixilho_{k}_{z}", (-LX - 0.5, y0, z - 0.12), (-LX - 0.1, y1, z + 0.12), M_BRANCO, 0.03)
    bloco(f"sa_caixilho_v_{k}", (-LX - 0.5, (y0 + y1) / 2 - 0.12, 4.5), (-LX - 0.1, (y0 + y1) / 2 + 0.12, 12), M_BRANCO, 0.03)
bloco("sa_friso", (-LX, -LY, 4.9), (-LX + 0.1, LY, 5.1), M_MAD, 0)
# pátio lá fora
plane("sa_patio", (-120, -80), (-LX - 0.6, 80), -0.1, mat_flat("sa_grama", (0.3, 0.56, 0.2), rough=0.9), C)
M_TR = mat_flat("sa_tronco", (0.35, 0.22, 0.13), rough=0.9); M_CP = mat_flat("sa_copa", (0.22, 0.48, 0.16), rough=0.85)
for k, (x, y, s) in enumerate([(-45, -25, 1.3), (-55, 5, 1.6), (-42, 28, 1.1), (-70, 40, 1.8), (-75, -50, 1.5)]):
    cyl(f"sa_arv_tronco_{k}", x, y, 0, 9 * s, 0.9 * s, 0.7 * s, M_TR, C, seg=8); sphere(f"sa_arv_copa_{k}", (x, y, 12 * s), 6 * s, M_CP, C, sub=2)
bloco("sa_ceu", (-140, -120, -5), (-139, 120, 90), mat_flat("sa_ceu", (0.45, 0.7, 0.95), rough=1, emit=(0.55, 0.78, 1.0), emit_str=0.8), 0)
# lousa e mesa do professor
img("sa_lousa", (-14, -LY + 0.05, 4.0), (14, -LY + 0.2, 11.5), os.path.join(TX, "lousa.png"), "xz", rough=0.85, flip=True)
bloco("sa_lousa_moldura", (-14.4, -LY + 0.02, 3.6), (14.4, -LY + 0.15, 11.9), M_MAD, 0.05)
bloco("sa_lousa_calha", (-14, -LY + 0.1, 3.6), (14, -LY + 0.8, 3.9), M_MAD, 0.03)
for k in range(4): bloco(f"sa_giz_{k}", (-8 + k * 1.2, -LY + 0.3, 3.9), (-7.3 + k * 1.2, -LY + 0.5, 4.05), M_BRANCO, 0.02)
bloco("sa_apagador", (6, -LY + 0.25, 3.9), (7.5, -LY + 0.65, 4.3), M_PRETO, 0.05)
bloco("sa_mesa_prof", (-12, -LY + 4, 0), (-3, -LY + 8, 3.6), M_MAD, 0.1)
for k, c in enumerate([(0.85, 0.25, 0.2), (0.2, 0.45, 0.8), (0.95, 0.8, 0.25)]): bloco(f"sa_livro_prof_{k}", (-10.5, -LY + 5, 3.6 + k * 0.35), (-8, -LY + 7, 3.95 + k * 0.35), mat_flat(f"sa_livro_{k}", c, rough=0.6), 0.03)
cyl("sa_globo_pe", -4.5, -LY + 6, 3.6, 4.4, 0.3, 0.2, M_PRETO, C, seg=10); sphere("sa_globo", (-4.5, -LY + 6, 5.2), 0.9, mat_flat("sa_globo", (0.25, 0.55, 0.85), rough=0.4), C, sub=3)
# carteiras 4 x 4 (vagas desk_slot_r_c no centro do assento)
for r in range(4):
    for c in range(4):
        x, y = -13.5 + c * 8.0, -6 + r * 6.2
        bloco(f"sa_carteira_tampo_{r}{c}", (x - 2.4, y - 1.4, 3.3), (x + 2.4, y + 1.2, 3.55), M_MAD, 0.06)
        bloco(f"sa_carteira_estrutura_{r}{c}", (x - 2.2, y - 1.2, 0), (x + 2.2, y + 1.0, 3.3), M_METAL, 0.04) if False else [bloco(f"sa_carteira_pe_{r}{c}_{s}", (x + s * 2.0 - 0.12, y - 1.0, 0), (x + s * 2.0 + 0.12, y + 0.9, 3.3), M_METAL, 0.03) for s in (-1, 1)]
        bloco(f"sa_carteira_porta_livro_{r}{c}", (x - 2.1, y - 1.2, 2.6), (x + 2.1, y + 1.0, 2.7), M_METAL, 0.02)
        bloco(f"sa_cadeira_assento_{r}{c}", (x - 1.4, y + 1.7, 2.0), (x + 1.4, y + 3.9, 2.25), M_MAD, 0.06)
        bloco(f"sa_cadeira_encosto_{r}{c}", (x - 1.4, y + 3.75, 2.9), (x + 1.4, y + 3.95, 4.6), M_MAD, 0.05)
        for sx in (-1, 1):
            for sy in (1.85, 3.75): bloco(f"sa_cadeira_pe_{r}{c}_{sx}_{sy}", (x + sx * 1.25 - 0.08, y + sy - 0.08, 0), (x + sx * 1.25 + 0.08, y + sy + 0.08, 2.0 if sy < 3 else 4.6), M_METAL, 0.02)
        e = bpy.data.objects.new(f"desk_slot_{r}_{c}", None); e.location = (x, y + 2.8, 2.0); C.objects.link(e)
# relógio, cartazes, armário, luminárias, ventiladores
cyl("sa_relogio", 0, 0, -0.1, 0.1, 1.2, 1.2, M_BRANCO, C, seg=32).rotation_euler = (math.pi / 2, 0, 0)
C.objects["sa_relogio"].location = (0, LY - 0.15, 10.5)
bloco("sa_relogio_ponteiro_a", (-0.06, LY - 0.35, 10.5), (0.06, LY - 0.25, 11.4), M_PRETO, 0.01); bloco("sa_relogio_ponteiro_b", (0, LY - 0.35, 10.44), (0.7, LY - 0.25, 10.56), M_PRETO, 0.01)
for k, n in enumerate(["cartaz_a", "cartaz_b", "cartaz_c"]): img(f"sa_{n}", (LX - 0.12, -16 + k * 6.5, 6.2), (LX - 0.05, -12 + k * 6.5, 11.5), os.path.join(TX, n + ".png"), "yz", flip=True)
bloco("sa_armario", (8, LY - 3, 0), (20, LY, 9), mat_flat("sa_armario", (0.75, 0.55, 0.3), rough=0.6), 0.08)
for k in range(4): bloco(f"sa_armario_porta_{k}", (8.4 + k * 2.9, LY - 3.1, 0.4), (11.0 + k * 2.9, LY - 3.0, 8.6), M_MAD, 0.04)
for k, (x, y) in enumerate([(-10, -8), (10, -8), (-10, 10), (10, 10)]): bloco(f"sa_luminaria_{k}", (x - 4, y - 0.6, H - 0.4), (x + 4, y + 0.6, H - 0.1), M_LUZ, 0.05)
for k, (x, y) in enumerate([(0, -8), (0, 10)]):
    cyl(f"sa_vent_haste_{k}", x, y, H - 2, H, 0.1, 0.1, M_BRANCO, C, seg=8); cyl(f"sa_vent_motor_{k}", x, y, H - 2.6, H - 1.9, 0.6, 0.6, M_BRANCO, C, seg=16)
    for a_ in range(3): rodar(bloco(f"sa_vent_pa_{k}_{a_}", (0.4, -0.35, -0.05), (3.8, 0.35, 0.05), M_BRANCO, 0.05), rz=a_ * 2.094, loc=(x, y, H - 2.3))
# porta (parede +X)
bloco("sa_porta", (LX - 0.05, 8, 0), (LX + 0.15, 13, 10.3), M_MAD, 0.05)
fim("Cenarios", "Sala de aula: barra verde, lousa com giz, 16 carteiras (vagas desk_slot_r_c), mesa do professor com globo, janelas para o pátio, relógio, cartazes, armário, ventiladores e luminárias. 48 x 40 x 14.", ("escola", "sala de aula", "interior", "cenario"))
