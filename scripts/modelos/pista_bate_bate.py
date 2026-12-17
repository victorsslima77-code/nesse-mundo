"""PISTA DE BATE-BATE ("O botão de avançar"): pavilhão de parque de diversões. Piso de chapa de aço com relevo,
mureta de borracha preta com pneus e faixa amarela/preta, 8 pilares vermelhos e amarelos, teto de grade metálica
(onde as antenas encostam), toldo listrado vermelho e branco com franja, fileiras de lâmpadas coloridas no beiral,
letreiro "BATE-BATE", cabine do operador, 6 carrinhos da biblioteca (vagas car_slot_0..5) e entorno de parque
(grama, caminho, barraca de pipoca, algodão-doce, roda-gigante ao fundo). Origem no centro da pista, frente -Y."""
import os
NOME, NOME_COLECAO = "pista_bate_bate", "CENARIO_PISTA_BATE_BATE"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "bate_bate")
M_CHAPA = mat_tex("pbb_chapa", os.path.join(TX, "chapa.png"), rough=0.45)
M_BORR = mat_flat("pbb_borracha", (0.05, 0.05, 0.055), rough=0.8)
M_AMAR = mat_flat("pbb_amarelo", (0.95, 0.72, 0.03), rough=0.4)
M_VERM = mat_flat("pbb_vermelho", (0.8, 0.05, 0.05), rough=0.35, coat=0.5)
M_GRADE = mat_flat("pbb_grade", (0.35, 0.36, 0.38), rough=0.4, metal=0.8)
M_LISTRAS = mat_tex("pbb_listras", os.path.join(TX, "listras.png"), rough=0.7)
M_GRAMA = mat_pbr("pbb_grama", "leafy_grass", tile=12) if os.path.exists(os.path.join(TEX, "leafy_grass_diff.jpg")) else mat_flat("pbb_grama", (0.2, 0.45, 0.12), rough=0.9)
M_CAMINHO = mat_pbr("pbb_caminho", "concrete", tile=10, tint=(0.95, 0.88, 0.78))
M_MADEIRA = mat_pbr("pbb_madeira", "wood_planks", tile=6)
LUZES = [mat_flat(f"pbb_lampada_{i}", c, rough=0.3, emit=c, emit_str=3.0) for i, c in enumerate([(1, 0.25, 0.2), (1, 0.85, 0.2), (0.3, 0.9, 0.3), (0.3, 0.6, 1), (1, 0.4, 0.9)])]
LX, LY = 32, 22   # meia largura e meia profundidade da pista
chao = plane("pbb_piso", (-LX, -LY), (LX, LY), 0.3, M_CHAPA, C); uv_mundo(chao, 8.0)
bloco("pbb_base", (-LX - 1.5, -LY - 1.5, 0), (LX + 1.5, LY + 1.5, 0.3), mat_flat("pbb_concreto", (0.55, 0.55, 0.56), rough=0.8), 0.05)
# mureta: tábua amarela com borracha preta por fora e pneus empilhados nos cantos
for nm, mn, mx in (("n", (-LX - 1.5, LY, 0.3), (LX + 1.5, LY + 1.5, 2.6)), ("s1", (-LX - 1.5, -LY - 1.5, 0.3), (-6, -LY, 2.6)), ("s2", (6, -LY - 1.5, 0.3), (LX + 1.5, -LY, 2.6)),
                   ("o", (-LX - 1.5, -LY, 0.3), (-LX, LY, 2.6)), ("l", (LX, -LY, 0.3), (LX + 1.5, LY, 2.6))):
    bloco(f"mureta_{nm}", mn, mx, M_AMAR, 0.1)
    b = bloco(f"mureta_borracha_{nm}", (mn[0] - 0.2 if nm in "o" else mn[0], mn[1] - 0.2 if nm.startswith("s") or nm == "n" else mn[1], 0.8), (mx[0] + 0.2 if nm == "l" else mx[0], mx[1] + 0.2 if nm == "n" else mx[1], 1.8), M_BORR, 0.25)
for k, (x, y) in enumerate([(-LX + 2, -LY + 2), (LX - 2, -LY + 2), (-LX + 2, LY - 2), (LX - 2, LY - 2)]):
    for h in range(3):
        oval(f"pneu_{k}_{h}", 1.4, 1.4, 0.3 + h * 0.85, 1.1 + h * 0.85, M_BORR, r_in=(0.7, 0.7), n=32, bev=0.15).location = (x, y, 0)
# pilares, teto de grade, toldo e lâmpadas
H = 13.0
for k, (x, y) in enumerate([(sx * (LX + 0.7), sy * (LY + 0.7)) for sx in (-1, 1) for sy in (-1, 1)] + [(0, LY + 0.7), (0, -LY - 0.7), (-LX - 0.7, 0), (LX + 0.7, 0)]):
    cyl(f"pilar_{k}", x, y, 0.3, H, 0.6, 0.6, M_VERM if k % 2 == 0 else M_AMAR, C, seg=16)
bloco("pbb_teto_moldura", (-LX - 1, -LY - 1, H - 0.4), (LX + 1, LY + 1, H), M_GRADE, 0.05)
grade = []
for k in range(int(2 * LX / 2) + 1): grade.append(((-LX + k * 2 - 0.06, -LY, H - 0.55), (-LX + k * 2 + 0.06, LY, H - 0.45)))
for k in range(int(2 * LY / 2) + 1): grade.append(((-LX, -LY + k * 2 - 0.06, H - 0.6), (LX, -LY + k * 2 + 0.06, H - 0.5)))
boxes("pbb_teto_grade", grade, M_GRADE, C)
bm = bmesh.new()   # toldo em pirâmide baixa listrado
a = [bm.verts.new((sx * (LX + 3), sy * (LY + 3), H)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; top = bm.verts.new((0, 0, H + 7))
for i in range(4): bm.faces.new((a[i], a[(i + 1) % 4], top))
A = [tuple(v.co) for v in a]
tol = mesh_obj("pbb_toldo", bm, M_LISTRAS, C); uv_mundo(tol, 12.0, "auto")
for i in range(4):
    for k in range(40):
        t = k / 40; x0, y0 = A[i][0], A[i][1]; x1, y1 = A[(i + 1) % 4][0], A[(i + 1) % 4][1]
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        bm2 = bmesh.new(); vs = [bm2.verts.new(v) for v in ((x - 0.95, y if abs(y0 - y1) < 1 else y, H), (x + 0.95 if abs(y0 - y1) < 1 else x, y if abs(y0 - y1) < 1 else y + 0.95, H), (x, y, H - 1.4))]
        bm2.faces.new(vs); mesh_obj(f"franja_{i}_{k}", bm2, M_VERM if k % 2 else mat_flat("pbb_branco", (0.95, 0.95, 0.92), rough=0.6), C)
        if k % 2 == 0: sphere(f"lampada_{i}_{k}", (x * 1.0, y * 1.0, H - 0.2), 0.32, LUZES[(k // 2 + i) % 5], C, sub=2)
img("pbb_letreiro", (-12, -LY - 3.1, H + 0.6), (12, -LY - 2.9, H + 6.6), os.path.join(TX, "letreiro.png"), "xz", emit=0.6)
# cabine do operador
bloco("cabine", (LX + 3, -10, 0), (LX + 9, -3, 7), M_VERM, 0.15); bloco("cabine_janela", (LX + 2.9, -9, 3.5), (LX + 3.0, -4, 6), mat_flat("pbb_vidro", (0.5, 0.7, 0.85), rough=0.1), 0)
bloco("cabine_teto", (LX + 2.5, -10.5, 7), (LX + 9.5, -2.5, 7.6), M_AMAR, 0.1)
# vagas dos carrinhos (empties) — o three.js põe o carrinho_bate_bate em cada uma
for k, (x, y, r) in enumerate([(-18, -8, 0.4), (-4, 6, -1.2), (12, -4, 2.2), (22, 10, 3.6), (-22, 12, 1.0), (6, -14, -0.4)]):
    e = bpy.data.objects.new(f"car_slot_{k}", None); e.location = (x, y, 0.3); e.rotation_euler = (0, 0, r); C.objects.link(e)
# entorno de parque
gr = plane("pbb_grama", (-260, -260), (260, 260), -0.02, M_GRAMA, C); uv_mundo(gr, 12.0)
cm = plane("pbb_caminho", (-10, -260), (10, -LY - 1.5), 0.01, M_CAMINHO, C); uv_mundo(cm, 10.0)
cm2 = plane("pbb_caminho2", (-200, -60), (200, -44), 0.01, M_CAMINHO, C); uv_mundo(cm2, 10.0)
# barracas (pipoca / algodão-doce): caixa + toldo listrado
for k, (x, y, cor) in enumerate([(-34, -52, (0.95, 0.85, 0.3)), (30, -54, (0.95, 0.55, 0.75)), (-70, -40, (0.4, 0.75, 0.95))]):
    bloco(f"barraca_{k}", (x - 4, y - 3, 0), (x + 4, y + 3, 6), mat_flat(f"pbb_barraca_{k}", cor, rough=0.5), 0.15)
    t = bloco(f"barraca_toldo_{k}", (x - 5, y - 4, 6), (x + 5, y + 4, 6.6), M_LISTRAS, 0.1); uv_mundo(t, 6.0, "auto")
    bloco(f"barraca_balcao_{k}", (x - 4.2, y - 3.6, 2.8), (x + 4.2, y - 3, 3.2), M_MADEIRA, 0.05)
# roda-gigante ao fundo
RX, RY, RZ, RR = 60, 150, 52, 42
for k in range(2):
    o = oval(f"roda_aro_{k}", RR, RR, -0.5, 0.5, M_VERM, r_in=(RR - 1.2, RR - 1.2), n=96, bev=0.0); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (RX, RY + (k * 6 - 3), RZ)
for k in range(16):
    a_ = k * math.pi / 8
    tube(f"roda_raio_{k}", [(RX, RY, RZ), (RX + RR * math.cos(a_), RY, RZ + RR * math.sin(a_))], 0.3, M_GRADE, C)
    bloco(f"roda_cabine_{k}", (RX + RR * math.cos(a_) - 2.2, RY - 3, RZ + RR * math.sin(a_) - 5.5), (RX + RR * math.cos(a_) + 2.2, RY + 3, RZ + RR * math.sin(a_) - 1.5), LUZES[k % 5] if False else mat_flat(f"pbb_cab_{k%5}", [(0.9, 0.2, 0.2), (0.95, 0.8, 0.2), (0.2, 0.7, 0.3), (0.2, 0.5, 0.95), (0.9, 0.4, 0.8)][k % 5], rough=0.4), 0.3)
for s in (-1, 1): tube(f"roda_perna_{s}", [(RX + s * 30, RY, 0), (RX, RY, RZ)], 1.0, M_GRADE, C)
# entrada: portal em arco com lâmpadas, catraca, placa de regras, bancos, postes de luz e lixeiras
for s_ in (-1, 1): cyl(f"portal_pilar_{s_}", s_ * 6, -LY - 4, 0, 9, 0.5, 0.5, M_AMAR, C, seg=14)
tube("portal_arco", [(-6, -LY - 4, 9)] + [(6 * math.cos(math.pi - k * math.pi / 12), -LY - 4, 9 + 3 * math.sin(k * math.pi / 12)) for k in range(1, 12)] + [(6, -LY - 4, 9)], 0.35, M_VERM, C)
for k in range(13): sphere(f"portal_lamp_{k}", (6 * math.cos(math.pi - k * math.pi / 12), -LY - 4.4, 9 + 3 * math.sin(k * math.pi / 12)), 0.28, LUZES[k % 5], C, sub=2)
bloco("catraca_base", (-1.2, -LY - 2.6, 0.3), (1.2, -LY - 1.6, 3.4), M_GRADE, 0.1)
for k in range(3): rodar(bloco(f"catraca_braco_{k}", (0, -0.1, -0.1), (1.8, 0.1, 0.1), M_GRADE, 0.03), rz=0, ry=k * 2.09, loc=(1.2, -LY - 2.1, 3.0))
img("placa_regras", (-11.5, -LY - 2.2, 4), (-7.5, -LY - 2.0, 8.5), os.path.join(TX, "regras.png"), "xz", rough=0.6)
for s_ in (-1, 1): cyl(f"placa_regras_poste_{s_}", -9.5 + s_ * 1.8, -LY - 2.1, 0, 4.2, 0.12, 0.12, M_GRADE, C, seg=8)
M_BANCO = mat_pbr("pbb_banco", "wood_planks", tile=4, tint=(0.95, 0.75, 0.5))
for k, (x, y, r) in enumerate([(-20, -34, 0), (20, -34, 0), (-46, -30, 0.3), (44, -30, -0.3)]):
    for t in range(3): rodar(bloco(f"banco_tabua_{k}_{t}", (-3.5, -0.3 + t * 0.7, 0), (3.5, 0.3 + t * 0.7, 0.25), M_BANCO, 0.05), rz=r, loc=(x, y, 2.0))
    rodar(bloco(f"banco_encosto_{k}", (-3.5, 1.6, 2.4), (3.5, 1.9, 4.2), M_BANCO, 0.05), rz=r, loc=(x, y, 0))
    for sx in (-1, 1): rodar(bloco(f"banco_pe_{k}_{sx}", (sx * 3.0 - 0.15, -0.3, 0), (sx * 3.0 + 0.15, 1.9, 2.0), M_GRADE, 0.03), rz=r, loc=(x, y, 0))
for k, x in enumerate([-28, 28, -60, 60]):
    cyl(f"poste_luz_{k}", x, -40, 0, 16, 0.3, 0.22, M_GRADE, C, seg=10); sphere(f"poste_luz_globo_{k}", (x, -40, 16.6), 0.9, mat_flat("pbb_globo", (1, 0.95, 0.85), rough=0.3, emit=(1, 0.92, 0.75), emit_str=1.5), C, sub=2)
    cyl(f"lixeira_{k}", x + 3, -40, 0, 3, 0.9, 1.0, mat_flat("pbb_lixeira", (0.2, 0.55, 0.3), rough=0.5), C, seg=16)
# bandeirolas entre os pilares
for k in range(30):
    t = k / 29; x = -LX - 0.7 + t * (2 * LX + 1.4); z = H + 2.5 - 1.6 * math.sin(math.pi * t)
    bm3 = bmesh.new(); vs = [bm3.verts.new(v) for v in ((x - 0.7, -LY - 0.8, z), (x + 0.7, -LY - 0.8, z), (x, -LY - 0.8, z - 1.4))]; bm3.faces.new(vs)
    mesh_obj(f"bandeirola_{k}", bm3, mat_flat(f"pbb_band_{k%4}", [(0.9, 0.2, 0.2), (0.95, 0.8, 0.2), (0.2, 0.6, 0.9), (0.3, 0.75, 0.35)][k % 4], rough=0.7), C)
tube("bandeirola_fio", [(-LX - 0.7 + t / 20 * (2 * LX + 1.4), -LY - 0.8, H + 2.5 - 1.6 * math.sin(math.pi * t / 20)) for t in range(21)], 0.04, M_GRADE, C)
# árvores simples ao redor
M_TRONCO = mat_flat("pbb_tronco", (0.32, 0.2, 0.12), rough=0.9); M_COPA = mat_flat("pbb_copa", (0.18, 0.42, 0.14), rough=0.85)
rnd = __import__("random").Random(5)
for k in range(40):
    a_ = rnd.random() * math.tau; r = 70 + rnd.random() * 150; x, y = r * math.cos(a_), r * math.sin(a_)
    if abs(x - RX) < 50 and abs(y - RY) < 20: continue
    if abs(x) < 14 and y < 0: continue
    h = 8 + rnd.random() * 6; cyl(f"arv_tronco_{k}", x, y, 0, h, 0.8, 0.6, M_TRONCO, C, seg=8)
    sphere(f"arv_copa_{k}", (x, y, h + 3), 5 + rnd.random() * 2, M_COPA, C, sub=2, scale=(1, 1, 0.85))
fim("Cenarios", "Pista de bate-bate em parque: piso de chapa, mureta com pneus, pilares, teto de grade, toldo listrado com lâmpadas, letreiro, cabine, barracas e roda-gigante ao fundo. 6 vagas car_slot_*.", ("parque", "bate-bate", "diversao", "cenario"))
