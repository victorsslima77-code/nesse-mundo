"""FÁBRICA DE RAÇÃO (cozinha secreta do capitão, episódio do submarino): sala de chapa 36 × 28 × 14 (x ±18, y ±14, piso z 0).
- Esteira `esteira` (x −14..12, y −1,6..1,6, topo z 3,3) com a correia `esteira_correia` (UV ao longo de x: role o offset no
  three.js) e roletes; as baratas (prop `barata`, em instancing) andam por cima.
- Funil `funil_baratas` (x −14, boca z 12, bico z 4) alimentado pelas gaiolas `gaiola_*` na parede de trás.
- Moedor `moedor` (x 6..11) com engrenagens `engrenagem_0` / `engrenagem_1` (origem no eixo, gire em Y) e bico de saída
  `moedor_bico` → calha `calha_racao` → latas na esteira curta `esteira_latas` (x 12..17, y 2..6).
- Tanques `tanque_racao_<i>` com visor de vidro e a pasta marrom `tanque_nivel_<i>`.
- Grade do duto no teto `grade_duto_fabrica` (x 2..5, y −8..−5, z 14; origem na dobradiça em x 2: gire em Y até ~1,6 para
  "cair" e deixar o Léo despencar), duto `duto_fabrica` por cima.
- Canto do capitão (x 10..18, y −14..−6): fogão de luxo com panelas, balcão de mármore com o frango (use o `banquete`).
- Porta `porta_fabrica` (y = 14, x −2..2) e lâmpadas amareladas `lamp_fabrica_*`.
Uso: blender -b --factory-startup --python scripts/modelos/fabrica_racao.py"""
NOME, NOME_COLECAO = "fabrica_racao", "CENARIO_FABRICA_RACAO"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_sub.py"), encoding="utf-8").read())
rnd = random.Random(21)
sem_mundo()
M_CORREIA = mat_img("fr_correia", "correia.png", rough=0.8)
M_RACAO = mat_flat("fr_racao_pasta", (0.33, 0.21, 0.12), rough=0.75)
M_MARMORE = mat_foto("fr_marmore", "marble_rock_01", rough=0.3, tint=(0.95, 0.95, 0.95), normal=0.5)
M_ESMALTE = mat_flat("fr_fogao", (0.12, 0.2, 0.32), rough=0.35, coat=0.3)
M_LAMP = mat_flat("fr_lampada_mat", (1.0, 0.9, 0.55), rough=0.3, emit=(1.0, 0.85, 0.45), emit_str=3.0)
M_LATA = mat_flat("fr_lata", (0.6, 0.6, 0.62), rough=0.35, metal=0.85)
M_TELA = mat_flat("fr_tela_gaiola", (0.2, 0.2, 0.2), rough=0.5, metal=0.6)
X0, X1, Y0, Y1, H = -18, 18, -14, 14, 14
o = plane("fr_piso", (X0, Y0), (X1, Y1), 0, M_PISO_GRADE, C); uv_caixa(o, 8)
for n, mn, mx in (("fr_parede_tras", (X0, Y0 - 0.6, 0), (X1, Y0, H)), ("fr_parede_e", (X0 - 0.6, Y0, 0), (X0, Y1, H)),
                  ("fr_parede_d", (X1, Y0, 0), (X1 + 0.6, Y1, H)),
                  ("fr_parede_frente_e", (X0, Y1, 0), (-2, Y1 + 0.6, H)), ("fr_parede_frente_d", (2, Y1, 0), (X1, Y1 + 0.6, H)),
                  ("fr_parede_frente_topo", (-2, Y1, 9), (2, Y1 + 0.6, H))):
    uv_caixa(bloco(n, mn, mx, M_CASCO_BAIXO, 0), 6)
for n, mn, mx in (("fr_teto_a", (X0, Y0, H), (2, Y1, H + 0.6)), ("fr_teto_b", (5, Y0, H), (X1, Y1, H + 0.6)),
                  ("fr_teto_c", (2, Y0, H), (5, -8, H + 0.6)), ("fr_teto_d", (2, -5, H), (5, Y1, H + 0.6))):
    uv_caixa(bloco(n, mn, mx, M_CHAPA, 0), 6)
for y in range(-12, 13, 4):
    bloco(f"fr_viga_{y}", (X0, y - 0.25, H - 0.8), (X1, y + 0.25, H), M_ACO, 0.03)
# porta
bloco("porta_fabrica", (-2, Y1 + 0.1, 0), (2, Y1 + 0.4, 9), M_ACO, 0.15)
# esteira
bloco("esteira_corpo", (-14, -1.8, 2.2), (12, 1.8, 3.0), M_CHAPA_VERDE, 0.1)
for x in range(-13, 12, 4):
    for y in (-1.5, 1.5): bloco(f"esteira_pe_{x}_{y}", (x - 0.2, y - 0.2, 0), (x + 0.2, y + 0.2, 2.2), M_ACO, 0.03)
o = bloco("esteira_correia", (-14, -1.6, 3.0), (12, 1.6, 3.3), M_CORREIA, 0); uv_caixa01(o, "yx")
for x in range(-14, 13, 2): cil_y(f"esteira_rolete_{x}", x, 3.0, -1.7, 1.7, 0.22, M_ACO, 12)
bloco("esteira_guarda_e", (-14, -1.9, 3.0), (12, -1.6, 4.0), M_AVISO, 0); bloco("esteira_guarda_d", (-14, 1.6, 3.0), (12, 1.9, 4.0), M_AVISO, 0)
for n in ("esteira_guarda_e", "esteira_guarda_d"): uv_caixa(bpy.data.objects[n], 2.0)
# funil das baratas + gaiolas
f = [cyl("funil_cone", -14, 0, 4.2, 9.0, 0.7, 3.5, mat=M_CHAPA, c=C, seg=32), cyl("funil_boca", -14, 0, 9.0, 11.6, 3.5, mat=M_CHAPA, c=C, seg=32)]
for k in range(3): f.append(bloco(f"funil_pe_{k}", (-14 + 3.2 * math.cos(k * 2.1) - 0.2, 3.2 * math.sin(k * 2.1) - 0.2, 0), (-14 + 3.2 * math.cos(k * 2.1) + 0.2, 3.2 * math.sin(k * 2.1) + 0.2, 9.0), M_ACO, 0.03))
join(f, "funil_baratas")
for i in range(4):
    for j in range(3):
        x = -16 + i * 4.2; z = 0.2 + j * 3.6
        g = [bloco(f"gaiola_{i}_{j}_base", (x, Y0 + 0.2, z), (x + 3.8, Y0 + 3.6, z + 0.25), M_ACO_ESC, 0.03)]
        for k in range(10): g.append(bloco(f"gaiola_{i}_{j}_b{k}", (x + 0.1 + k * 0.38, Y0 + 3.5, z + 0.25), (x + 0.18 + k * 0.38, Y0 + 3.58, z + 3.3), M_TELA, 0))
        g.append(bloco(f"gaiola_{i}_{j}_tampa", (x, Y0 + 0.2, z + 3.3), (x + 3.8, Y0 + 3.6, z + 3.45), M_ACO_ESC, 0.03))
        join(g, f"gaiola_{i}_{j}")
tube("fr_cano_gaiolas", [(-10, Y0 + 2, 11.5), (-14, -4, 12.5), (-14, -1, 11.6)], 0.6, M_CANO[0], C)
# moedor com engrenagens
bloco("moedor", (6, -2.5, 3.3), (11, 2.5, 9.5), M_CHAPA_VERDE, 0.25); uv_caixa(bpy.data.objects["moedor"], 4)
bloco("moedor_boca", (5.2, -1.8, 8.0), (6.2, 1.8, 10.5), M_ACO, 0.1)
for k, (y, r) in enumerate(((-2.7, 2.2), (2.7, 1.5))):
    pts = []
    for i in range(48):
        a = math.tau * i / 48; rr = r + (0.3 if (i // 2) % 2 == 0 else 0)
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    g = poly_prism(f"engrenagem_{k}", pts, -0.25, 0.25, M_LATAO, C, axis="Y")
    g.location = (8.5 - k * 1.5, y - 0.3 * (1 if y < 0 else -1) * 0 + (-0.25 if y < 0 else 0.25), 6.5 + k * 2.6)
bloco("moedor_bico", (4.0, -0.6, 4.2), (6.0, 0.6, 5.0), M_ACO, 0.1)
o = poly_prism("calha_racao", [(11, 4.5), (15.5, 3.2), (15.5, 2.8), (11, 4.1)], -0.8, 0.8, M_ACO, C, axis="Y"); o.location = (0, 0, 0)
bloco("esteira_latas", (11, 2, 2.2), (17.5, 6, 3.0), M_CHAPA_VERDE, 0.1)
for k in range(8):
    x = 11.6 + k * 0.8
    cyl(f"lata_racao_{k}", x, 4, 3.0, 3.7, 0.33, mat=M_LATA, c=C, seg=16)
for k in range(5):
    for j in range(3):
        for i in range(4):
            cyl(f"pilha_latas_{k}_{j}_{i}", 14 + i * 0.8, 9 + k * 0.8, j * 0.72, j * 0.72 + 0.7, 0.34, mat=M_LATA, c=C, seg=12)
# tanques
for k, x in enumerate((-10, -4, 2)):
    cyl(f"tanque_racao_{k}", x, 10.5, 0, 11, 2.4, mat=M_CHAPA, c=C, seg=32)
    cyl(f"tanque_tampa_{k}", x, 10.5, 11, 11.6, 2.5, 1.2, mat=M_ACO, c=C, seg=32)
    bloco(f"tanque_visor_{k}", (x - 0.5, 8.0, 1.5), (x + 0.5, 8.2, 9.5), M_VIDRO, 0.05)
    bloco(f"tanque_nivel_{k}", (x - 0.42, 8.15, 1.6), (x + 0.42, 8.18, 3 + k * 2.2), M_RACAO, 0)
    tube(f"tanque_cano_{k}", [(x, 10.5, 11.6), (x, 10.5, 12.8), (x + 3, 6, 12.8), (8.5, 0, 12.8), (8.5, 0, 9.5)], 0.35, M_CANO[k % 4], C)
# canto do capitão (cozinha de luxo)
bloco("fogao_luxo", (11, -13.6, 0), (17.5, -10.5, 3.6), M_ESMALTE, 0.12)
bloco("fogao_tampo", (11, -13.6, 3.6), (17.5, -10.5, 3.8), M_ACO_ESC, 0.04)
for k in range(4): cyl(f"fogao_boca_{k}", 12.2 + k * 1.6, -12, 3.8, 3.9, 0.55, mat=M_ACO, c=C, seg=16)
for k in range(2):
    cyl(f"panela_{k}", 12.2 + k * 3.2, -12, 3.9, 5.0, 0.7, mat=M_LATAO, c=C, seg=24)
o = bloco("balcao_marmore", (11, -8.5, 0), (17.5, -6.0, 3.6), M_MARMORE, 0.08); uv_caixa(o, 4)
for k in range(5): bloco(f"panela_pendurada_{k}", (11.5 + k * 1.2, -13.9, 6.5), (12.3 + k * 1.2, -13.7, 8.0), M_LATAO, 0.1)
# grade do duto no teto (cai) + duto por cima
gr = [bloco("grade_duto_moldura", (0, -1.5, -0.1), (3, 1.5, 0.1), M_ACO_ESC, 0.03)]
for j in range(7): gr.append(bloco(f"grade_duto_b{j}", (0.2 + j * 0.4, -1.4, -0.12), (0.35 + j * 0.4, 1.4, 0.08), M_ACO_ESC, 0))
g = join(gr, "grade_duto_fabrica"); g.location = (2, -6.5, H)
o = bloco("duto_fabrica", (1.6, -14, H + 0.6), (5.4, 4, H + 4.0), M_CHAPA, 0.03); uv_caixa(o, 4)
# lâmpadas
for k, (x, y) in enumerate(((-12, -6), (-4, -6), (4, -6), (12, -6), (-12, 6), (-4, 6), (4, 6), (12, 6))):
    cyl(f"lamp_fabrica_fio_{k}", x, y, 11.5, H - 0.8, 0.04, mat=M_ACO_ESC, c=C, seg=6)
    cyl(f"lamp_fabrica_cupula_{k}", x, y, 10.8, 11.6, 1.2, 0.2, mat=M_CHAPA_VERDE, c=C, seg=20)
    sphere(f"lamp_fabrica_{k}", (x, y, 10.7), 0.3, M_LAMP, C, 2)
# canos e manômetros nas paredes
for k, z in enumerate((5, 7.5, 10)):
    cil_x(f"fr_cano_parede_{k}", Y0 + 0.6 + 0 * k, z, X0, X1, 0.25 + 0.1 * k, M_CANO[(k + 1) % 4], 12)
for k, x in enumerate((-8, 0, 8)):
    disco_normal(f"manometro_{k}", (x, Y0 + 0.3, 8.6), (0, 1, 0), 0.6, 0.3, M_LATAO, 24)
    disco_normal(f"manometro_vidro_{k}", (x, Y0 + 0.62, 8.6), (0, 1, 0), 0.5, 0.03, M_PLACA, 24)
sirene("sirene_fabrica", (-17.6, 0, 11), (1, 0, 0))
cameras("CAM_FABRICA_RACAO", [("cam_fr_geral", (16, 12, 10), (-8, -6, 3), 16), ("cam_fr_esteira", (-6, -5, 5.5), (0, 0, 3.3), 20),
                              ("cam_fr_duto", (3.5, -6.5, 12.5), (-4, 0, 2), 16), ("cam_fr_capitao", (2, -2, 6), (14, -10, 4), 20)])
luzes_revisao([(x, y, 10.5) for x in (-10, 0, 10) for y in (-6, 6)], 3000, (1, 0.9, 0.6))
fim("Cenarios", "Fábrica de ração escondida (cozinha do capitão): esteira, funil e gaiolas das baratas, moedor com engrenagens, tanques, latas, fogão de luxo, grade do duto que cai.",
    ("cenario", "submarino", "fabrica", "cozinha", "baratas", "racao"))
