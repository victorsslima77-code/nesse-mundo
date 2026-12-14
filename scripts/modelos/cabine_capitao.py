"""CABINE DO CAPITÃO (ponte de comando do submarino): sala 30 × 24 × 13 (x ±15, y −12..12, piso z 0). Frente para −Y.
- Janelão da proa: 3 vigias grandes `vigia_<i>` (vidro `vigia_vidro_<i>`) na parede da frente (y −12), com o mar falso
  `mar_fora_cabine` atrás.
- Console em arco `console` diante das vigias (tampo z 3,6), com o painel do ar `painel_ar_face` (UV 0..1: escreva
  "AR LÁ FORA" + "LIMPO" no three.js) e a luz `luz_ar` (emissivo verde; pisque), radar `radar_tela` (emissivo, gire a
  varredura no three.js), mostradores `mostrador_*`, botões.
- Alavanca de subida `alavanca_subida` (origem no eixo em (8, −8, 3,9); gire em X: 0 = baixo/trás, −1,2 = puxada) na base
  `alavanca_base`, com faixa de aviso.
- Periscópio `periscopio` no centro (0, 0): coluna do piso ao teto, cabeça com ocular `periscopio_ocular` (z 5,4, virada
  para +Y) e alças `periscopio_alca_e/d`.
- Cadeira do capitão `cadeira_capitao` (0, 4), mesa de cartas `mesa_cartas` (−9, 6), quadro do capitão, tapete.
- Grade de ventilação na parede de trás `grade_duto_cabine` (x −11..−7, y 12, z 9,5..11,5; origem na dobradiça de baixo,
  gire em X para abrir): é por ela que o Léo sai do duto.
Uso: blender -b --factory-startup --python scripts/modelos/cabine_capitao.py"""
NOME, NOME_COLECAO = "cabine_capitao", "CENARIO_CABINE_CAPITAO"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_sub.py"), encoding="utf-8").read())
rnd = random.Random(31)
sem_mundo()
M_TAPETE = mat_flat("cc_tapete", (0.42, 0.06, 0.08), rough=0.9)
M_COURO = mat_foto("cc_couro", "brown_leather", rough=0.5, tint=(0.75, 0.45, 0.3), normal=0.7)
M_VERDE_LUZ = mat_flat("cc_luz_ar_mat", (0.2, 1.0, 0.35), rough=0.3, emit=(0.2, 1.0, 0.3), emit_str=3.0)
M_RADAR = mat_flat("cc_radar_mat", (0.05, 0.35, 0.15), rough=0.2, emit=(0.1, 0.8, 0.3), emit_str=1.2)
M_BOTAO = [mat_flat(f"cc_botao_{k}", c, rough=0.3, emit=c, emit_str=0.8) for k, c in enumerate(((1, 0.2, 0.1), (1, 0.8, 0.1), (0.2, 0.6, 1)))]
M_PAINEL = mat_flat("cc_painel_ar_face_mat", (0.04, 0.06, 0.05), rough=0.3)
M_CARTA = mat_flat("cc_carta", (0.85, 0.78, 0.6), rough=0.9, noise=0.25)
X0, X1, Y0, Y1, H = -15, 15, -12, 12, 13
o = plane("cc_piso", (X0, Y0), (X1, Y1), 0, M_TABUA, C); uv_caixa(o, 10)
bloco("cc_tapete", (-7, -4, 0), (7, 8, 0.06), M_TAPETE, 0.02)
for n, mn, mx, m in (("cc_parede_e", (X0 - 0.6, Y0, 0), (X0, Y1, H), M_MADEIRA), ("cc_parede_d", (X1, Y0, 0), (X1 + 0.6, Y1, H), M_MADEIRA),
                     ("cc_parede_tras_a", (X0, Y1, 0), (-11, Y1 + 0.6, H), M_MADEIRA), ("cc_parede_tras_b", (-7, Y1, 0), (X1, Y1 + 0.6, H), M_MADEIRA),
                     ("cc_parede_tras_c", (-11, Y1, 0), (-7, Y1 + 0.6, 9.5), M_MADEIRA), ("cc_parede_tras_d", (-11, Y1, 11.5), (-7, Y1 + 0.6, H), M_MADEIRA),
                     ("cc_teto", (X0, Y0, H), (X1, Y1, H + 0.6), M_CHAPA)):
    uv_caixa(bloco(n, mn, mx, m, 0), 6)
# parede da frente com 3 vigias (furos por booleana)
fr = bloco("cc_parede_frente", (X0, Y0 - 0.8, 0), (X1, Y0, H), M_CHAPA, 0); uv_caixa(fr, 6)
cuts = [disco_normal("c", (x, Y0 - 1.5, 7.2), (0, 1, 0), 3.2, 3, M_ACO, 32) for x in (-9, 0, 9)]
ct = join(cuts, "corte"); md = fr.modifiers.new("f", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = ct; md.solver = "EXACT"
with bpy.context.temp_override(object=fr, active_object=fr): bpy.ops.object.modifier_apply(modifier="f")
bpy.data.objects.remove(ct, do_unlink=True)
for k, x in enumerate((-9, 0, 9)):
    disco_normal(f"vigia_{k}", (x, Y0 + 0.2, 7.2), (0, 1, 0), 3.6, 0.6, M_LATAO, 40, 3.15)
    disco_normal(f"vigia_vidro_{k}", (x, Y0 - 0.4, 7.2), (0, 1, 0), 3.2, 0.05, M_VIDRO, 40)
    for j in range(12):
        a = math.tau * j / 12; sphere(f"vigia_rebite_{k}_{j}", (x + 3.38 * math.cos(a), Y0 + 0.85, 7.2 + 3.38 * math.sin(a)), 0.12, M_LATAO, C, 1)
bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap")
vs = [bm.verts.new(p) for p in ((-30, Y0 - 6, -8), (30, Y0 - 6, -8), (30, Y0 - 6, 22), (-30, Y0 - 6, 22))]
fc = bm.faces.new(vs)
for l, uv in zip(fc.loops, ((0, 0.05), (1.2, 0.05), (1.2, 0.95), (0, 0.95))): l[lay].uv = uv
mesh_obj("mar_fora_cabine", bm, M_MAR, C)
# console em arco
pts_o = [(14 * math.sin(math.radians(a)), -12 + 7.5 - 7.5 * math.cos(math.radians(a)) * 0.5 - 0.5) for a in range(-60, 61, 6)]
con = []
for i, a in enumerate(range(-60, 55, 12)):
    x = 11.5 * math.sin(math.radians(a + 6)); y = -8.2 + 2.2 * (1 - math.cos(math.radians(a + 6)))
    b = bloco(f"console_seg_{i}", (-2.3, -1.2, 0), (2.3, 1.2, 3.4), M_CHAPA_VERDE, 0.12)
    t = bloco(f"console_tampo_{i}", (-2.4, -1.4, 3.4), (2.4, 1.4, 3.65), M_ACO_ESC, 0.05)
    for o in (b, t): o.rotation_euler = (0, 0, math.radians(a + 6)); o.location = (x, y, 0)
    con += [b, t]
join(con, "console")
# painel do ar (no meio do console, inclinado)
pa = bloco("painel_ar_moldura", (-2.4, -0.15, 0), (2.4, 0.15, 2.2), M_LATAO, 0.08)
pf = bloco("painel_ar_face", (-2.1, -0.18, 0.2), (2.1, -0.16, 2.0), M_PAINEL, 0); uv_caixa01(pf, "xz")
for o in (pa, pf): o.rotation_euler = (math.radians(-25), 0, 0); o.location = (0, -7.6, 3.75)
sphere("luz_ar", (2.9, -7.9, 5.2), 0.35, M_VERDE_LUZ, C, 2)
disco_normal("luz_ar_aro", (2.9, -7.9, 5.2), (0, 1, 0.4), 0.48, 0.15, M_LATAO, 16, 0.34)
disco_normal("radar_tela", (-4.8, -7.4, 4.6), (0, 1, 0.6), 1.2, 0.08, M_RADAR, 32)
disco_normal("radar_aro", (-4.8, -7.42, 4.6), (0, 1, 0.6), 1.4, 0.2, M_LATAO, 32, 1.2)
for k, (x, y) in enumerate(((-8.5, -6.6), (-7.2, -7.2), (6.4, -7.3), (7.6, -6.8), (-2.8, -7.8))):
    disco_normal(f"mostrador_{k}", (x, y, 4.3), (0, 1, 0.5), 0.55, 0.2, M_LATAO, 24, 0.45)
    disco_normal(f"mostrador_face_{k}", (x, y + 0.05, 4.32), (0, 1, 0.5), 0.46, 0.05, M_PLACA, 24)
for k in range(12):
    a = rnd.uniform(-55, 55); x = 11.3 * math.sin(math.radians(a)); y = -8.0 + 2.2 * (1 - math.cos(math.radians(a)))
    cyl(f"botao_{k}", x, y, 3.65, 3.85, 0.18, mat=rnd.choice(M_BOTAO), c=C, seg=12)
# alavanca de subida
bloco("alavanca_base", (7.2, -8.8, 3.65), (8.8, -7.2, 4.1), M_ACO_ESC, 0.08)
bloco("alavanca_base_aviso", (7.15, -8.85, 3.65), (8.85, -8.8, 4.05), M_AVISO, 0)
al = [cyl("alav_haste", 0, 0, 0, 3.0, 0.12, mat=M_ACO, c=C, seg=12), sphere("alav_punho", (0, 0, 3.1), 0.35, M_VERMELHO, C, 2)]
a = join(al, "alavanca_subida"); a.location = (8, -8, 4.0); a.rotation_euler = (math.radians(25), 0, 0)
# periscópio
cyl("periscopio_coluna", 0, 0, 0, H, 0.55, mat=M_LATAO, c=C, seg=24)
pc = [bloco("peri_cabeca", (-0.9, -0.9, 4.6), (0.9, 0.9, 6.0), M_ACO_ESC, 0.3),
      cyl("peri_anel", 0, 0, 4.3, 4.6, 0.8, mat=M_LATAO, c=C, seg=24)]
join(pc, "periscopio")
o = disco_normal("periscopio_ocular", (0, 0.9, 5.4), (0, 1, 0), 0.38, 0.5, M_BORRACHA, 20)
for s, n in ((1, "e"), (-1, "d")):
    o = cyl(f"periscopio_alca_{n}", 0, 0, 0, 1.3, 0.13, mat=M_ACO_ESC, c=C, seg=10)
    o.data.transform(Matrix.Rotation(math.pi / 2, 4, "Y")); o.location = (s * 0.9 if s > 0 else -2.2 + 0.0, 0.3, 4.9)
# cadeira do capitão
cad = [bloco("cc_cad_assento", (-1.2, -1.2, 2.0), (1.2, 1.2, 2.6), M_COURO, 0.2), bloco("cc_cad_encosto", (-1.2, 0.8, 2.6), (1.2, 1.3, 6.2), M_COURO, 0.2),
       cyl("cc_cad_pe", 0, 0, 0.2, 2.0, 0.25, mat=M_LATAO, c=C, seg=12), cyl("cc_cad_base", 0, 0, 0, 0.2, 1.0, mat=M_LATAO, c=C, seg=16)]
for s in (1, -1): cad.append(bloco(f"cc_cad_braco_{s}", (s * 1.2 - 0.25, -1.0, 2.6), (s * 1.2 + 0.25, 1.0, 3.6), M_COURO, 0.15))
o = join(cad, "cadeira_capitao"); o.location = (0, 4.5, 0)
# mesa de cartas
bloco("mesa_cartas", (-12, 3, 3.3), (-6, 9, 3.6), M_MADEIRA, 0.06)
for (x, y) in ((-11.5, 3.5), (-11.5, 8.5), (-6.5, 3.5), (-6.5, 8.5)): bloco(f"mesa_cartas_pe_{x}_{y}", (x - 0.2, y - 0.2, 0), (x + 0.2, y + 0.2, 3.3), M_MADEIRA, 0.03)
bloco("carta_nautica", (-11.6, 3.4, 3.6), (-6.4, 8.6, 3.63), M_CARTA, 0)
cyl("luneta", -9, 6, 3.7, 3.95, 0.12, mat=M_LATAO, c=C, seg=12)
# quadro do capitão, estante, globo
bloco("quadro_capitao_moldura", (6, Y1 - 0.3, 5), (11, Y1, 11), M_LATAO, 0.1)
bloco("quadro_capitao_tela", (6.4, Y1 - 0.35, 5.4), (10.6, Y1 - 0.3, 10.6), mat_flat("cc_quadro", (0.3, 0.25, 0.35), rough=0.7, noise=0.5), 0)
bloco("estante", (X1 - 2.5, -2, 0), (X1, 8, 10), M_MADEIRA, 0.05)
for j in range(4):
    for k in range(10):
        bloco(f"livro_{j}_{k}", (X1 - 2.2, -1.6 + k * 0.95, 0.6 + j * 2.4), (X1 - 0.6, -0.9 + k * 0.95, 2.2 + j * 2.4 - rnd.uniform(0, 0.5)), rnd.choice(M_BOTAO[:2] + [M_COURO]), 0.04)
# grade do duto na parede de trás (origem na dobradiça de baixo)
gr = [bloco("gd_moldura", (-2, -0.1, 0), (2, 0.1, 2), M_ACO_ESC, 0.03)]
for j in range(6): gr.append(bloco(f"gd_b{j}", (-1.8, -0.12, 0.2 + j * 0.3), (1.8, 0.08, 0.32 + j * 0.3), M_ACO_ESC, 0))
g = join(gr, "grade_duto_cabine"); g.location = (-9, Y1 - 0.1, 9.5)
o = bloco("duto_cabine", (-11, Y1 + 0.6, 9.4), (-7, Y1 + 8, 11.6), M_CHAPA, 0.03); uv_caixa(o, 4)
# luminárias de latão e sirene
for k, (x, y) in enumerate(((-8, -2), (8, -2), (-8, 7), (8, 7))):
    cyl(f"cc_lamp_haste_{k}", x, y, 11.5, H, 0.06, mat=M_LATAO, c=C, seg=8)
    cyl(f"cc_lamp_cupula_{k}", x, y, 10.6, 11.5, 1.0, 0.25, mat=M_LATAO, c=C, seg=20)
    sphere(f"cc_lampada_{k}", (x, y, 10.5), 0.3, M_LAMP_QUENTE, C, 2)
sirene("sirene_cabine", (X0 + 0.3, 0, 10.5), (1, 0, 0))
cameras("CAM_CABINE_CAPITAO", [("cam_cc_geral", (10, 10, 9), (-2, -8, 4), 16), ("cam_cc_painel", (1, -3.5, 6.5), (0, -7.6, 4.6), 26),
                               ("cam_cc_periscopio", (3, 4, 5.8), (0, 0, 5.4), 24), ("cam_cc_grade", (-6, 2, 7), (-9, 12, 10.5), 22),
                               ("cam_cc_alavanca", (5, -3, 6), (8, -8, 5), 24)])
luzes_revisao([(x, y, 10) for x in (-8, 8) for y in (-2, 7)], 2500, (1, 0.85, 0.65))
fim("Cenarios", "Cabine do capitão do submarino: vigias para o mar, console com painel do ar e luz verde, radar, alavanca de subida, periscópio, cadeira, mesa de cartas, grade do duto.",
    ("cenario", "submarino", "ponte de comando", "cabine", "periscopio"))
