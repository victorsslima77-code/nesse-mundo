"""FASE DE LAVA (videogame, design próprio): mar de lava (plano 'lava', trocado no three.js por lava animada) com crostas
escuras, caminho de pedras de basalto flutuando rumo ao fim da fase (+Y), rochas flutuando no ar dos lados, paredões
vulcânicos com cachoeiras de lava e um vulcão ao fundo. No fim: a PLATAFORMA DO BOTÃO (botão de pressão 'botao_pressao'
sobre 'botao_base', trilha de runas até a borda), o VÃO do último pulo, a PEDRA ELEVADORA ('pedra_elevadora', no GLB já
erguida; o three.js a abaixa 17 e sobe quando alguém pisa no botão) e a PLATAFORMA FINAL com o portal de saída
('portal_luz' emissivo) e a vaga da bandeira ('bandeira_slot').
Origem: centro da pedra de início; caminho para +Y. Plataformas: início z 2,2; botão z 3; final z 3,5.
Uso: blender -b --factory-startup --python scripts/modelos/fase_lava.py"""
import os
NOME, NOME_COLECAO = "fase_lava", "CENARIO_FASE_LAVA"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_jogo.py"), encoding="utf-8").read())
CAMS = coll("CAM_FASE_LAVA")
rnd = random.Random(21)
M_TOPO = mat_foto("fl_basalto_topo", "rock_boulder_dry", rough=0.85, tint=(0.42, 0.38, 0.36), normal=1.2)
M_LADO = mat_foto("fl_basalto", "dark_rock", rough=0.8, tint=(0.55, 0.5, 0.5), normal=1.3)
M_PAREDAO = mat_foto("fl_paredao", "cliff_side", rough=0.9, tint=(0.2, 0.19, 0.19), normal=1.4)
M_PEDRA_CL = mat_foto("fl_pedra_talhada", "stone_wall", rough=0.85, tint=(0.5, 0.46, 0.44), normal=1.1)
M_CROSTA = mat_foto("fl_crosta", "dark_rock", rough=0.95, tint=(0.18, 0.15, 0.14), normal=1.0)
M_LAVA = mat_flat("lava", (1.0, 0.32, 0.03), rough=0.6, emit=(1.0, 0.35, 0.04), emit_str=4.0)
M_CACH = mat_flat("lava_cachoeira", (1.0, 0.42, 0.05), rough=0.6, emit=(1.0, 0.42, 0.06), emit_str=5.0)
M_RUNA = mat_flat("runa_luz", (1.0, 0.75, 0.2), rough=0.4, emit=(1.0, 0.7, 0.2), emit_str=3.0)
M_BOT_BASE = mat_flat("botao_base", (0.12, 0.12, 0.14), rough=0.45, metal=0.7)
M_BOT = mat_flat("botao_pressao", (0.9, 0.06, 0.04), rough=0.3, coat=0.7, emit=(1.0, 0.1, 0.05), emit_str=0.6)
M_PORTAL = mat_flat("portal_luz", (1.0, 0.92, 0.6), rough=0.5, emit=(1.0, 0.9, 0.55), emit_str=6.0)
MATS = [M_TOPO, M_LADO]

# lava
plane("lava", (-260, -140), (260, 470), 0.0, M_LAVA, C, sub=4)
for i in range(70):   # crostas flutuando (quebram o liso da lava)
    x, y = rnd.uniform(-150, 150), rnd.uniform(-100, 330)
    if abs(x) < 20 and -15 < y < 235: continue
    r = rnd.uniform(1.5, 6)
    o = bola(f"crosta_{i}", (x, y, 0.0), r, M_CROSTA, C, escala=(1, rnd.uniform(0.6, 1.0), 0.12), sub=2, amp=0.3, seed=i * 1.3)
    uv_caixa(o, 6)

# pedra de início e caminho
pedra("pedra_inicio", 0, -6, 9, 2.2, MATS, seed=0.4)
cam = []
for i in range(22):
    y = 8 + i * 6.6
    x = 9 * math.sin(i * 0.85) + rnd.uniform(-1.5, 1.5)
    r = rnd.uniform(3.0, 4.3); z = 2.2 + rnd.uniform(-0.3, 0.5)
    pedra(f"pedra_{i:02d}", x, y, r, z, MATS, seed=i * 2.1)
    cam.append((x, y, z))
# campo de pedras dos outros jogadores + rochas no ar
k = 0
for i in range(170):
    x, y = rnd.uniform(-75, 75), rnd.uniform(-20, 150)
    if abs(x - 9 * math.sin((y - 8) / 6.6 * 0.85)) < 9: continue
    alta = rnd.random() < 0.3
    z = rnd.uniform(5, 22) if alta else rnd.uniform(1.6, 2.8)
    pedra(f"pedra_campo_{k:03d}", x, y, rnd.uniform(2.6, 5.2), z, MATS, seed=40 + i * 1.7, sub=2, fundo=1.1 if alta else 0.75)
    k += 1
    if k >= 70: break

# plataforma do botão
pedra("plataforma_botao", 0, 164, 15, 3.0, MATS, seed=7.7, ry=0.9, sub=4)
cyl("botao_base", -7, 163, 2.9, 3.35, 2.3, 2.5, M_BOT_BASE, C, seg=40)
cyl("botao_pressao", -7, 163, 3.35, 3.85, 1.75, 1.6, M_BOT, C, seg=40)
for j in range(9):   # trilha de runas do botão até a borda do vão
    t = (j + 1) / 10
    bloco(f"trilha_botao_{j}", (-7 * (1 - t) - 0.35, 163 + t * 13 - 0.35, 2.98), (-7 * (1 - t) + 0.35, 163 + t * 13 + 0.35, 3.04), M_RUNA, 0.05)
# vão + pedra elevadora (erguida)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=3.6, radius2=4.2, depth=17.0)
bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 186, 3.0 - 8.5))
pe = mesh_obj("pedra_elevadora", bm, M_PEDRA_CL, C); uv_caixa(pe, 4); bevel(pe, 0.15, 2)
oval("runa_elevadora", 3.4, 3.4, 3.0, 3.06, M_RUNA, r_in=(2.7, 2.7), n=6, bev=0); bpy.data.objects["runa_elevadora"].location = (0, 186, 0)
# plataforma final + portal
pedra("plataforma_final", 0, 210, 15, 3.5, MATS, seed=9.9, ry=1.0, sub=4)
for s in (-1, 1):
    p = bloco(f"portal_pilar_{s}", (s * 7 - 1.6, 219, 3.2), (s * 7 + 1.6, 222.2, 18), M_PEDRA_CL, 0.2); uv_caixa(p, 4)
    o = bloco(f"portal_base_{s}", (s * 7 - 2.2, 218.4, 3.0), (s * 7 + 2.2, 222.8, 4.6), M_PEDRA_CL, 0.2); uv_caixa(o, 4)
lt = bloco("portal_verga", (-9.4, 218.6, 18), (9.4, 222.6, 21), M_PEDRA_CL, 0.25); uv_caixa(lt, 4)
pl = bloco("portal_luz", (-5.4, 220.2, 3.3), (5.4, 220.9, 18), M_PORTAL, 0)
empty("bandeira_slot", (10.5, 214, 3.5))
empty("slot_pai", (0, 175.5, 3.0), rz=math.pi)
empty("slot_botao", (-7, 163, 3.85))
empty("slot_inicio", (0, -6, 2.2))

# paredões e cachoeiras
for lado in (-1, 1):
    for i in range(9):
        y = -60 + i * 48 + rnd.uniform(-8, 8)
        x = lado * rnd.uniform(110, 135)
        h = rnd.uniform(45, 90)
        o = bola(f"paredao_{'e' if lado > 0 else 'd'}_{i}", (x, y, h * 0.3), rnd.uniform(28, 40), M_PAREDAO, C,
                 escala=(0.9, 1.1, h / 34), sub=4, amp=0.22, seed=i * 3.3 + lado)
        uv_caixa(o, 14)
        if i % 3 == 1:
            bloco(f"lava_cachoeira_{lado}_{i}", (x - lado * 26 - 1.5, y - 3, 0), (x - lado * 26 + 1.5, y + 3, h * 0.85), M_CACH, 0)
for i in range(7):   # fundo
    x = -150 + i * 50 + rnd.uniform(-10, 10)
    o = bola(f"paredao_fundo_{i}", (x, 330 + rnd.uniform(-10, 15), 20), rnd.uniform(30, 45), M_PAREDAO, C,
             escala=(1.1, 0.8, rnd.uniform(1.4, 2.2)), sub=4, amp=0.22, seed=50 + i)
    uv_caixa(o, 14)
# vulcão
bm = bmesh.new(); n, anel = 48, []
for j, (r, z) in enumerate([(170, 0), (120, 60), (70, 120), (38, 160), (30, 152)]):
    anel.append([bm.verts.new((r * (1 + 0.08 * _nz.noise(Vector((math.cos(2 * math.pi * i / n) * 3, math.sin(2 * math.pi * i / n) * 3, j)))) * math.cos(2 * math.pi * i / n),
                               430 + r * math.sin(2 * math.pi * i / n), z)) for i in range(n)])
for a, b in zip(anel, anel[1:]):
    for i in range(n): jj = (i + 1) % n; bm.faces.new((a[i], a[jj], b[jj], b[i]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
vul = mesh_obj("vulcao", bm, M_PAREDAO, C, smooth=True); uv_caixa(vul, 20)
cyl("vulcao_cratera", 0, 430, 150, 151, 30, 30, M_LAVA, C, seg=48)
camera("cam_lava_inicio", (6, -26, 9), (0, 40, 4), 60, CAMS)
camera("cam_lava_aereo", (40, -60, 70), (0, 120, 0), 50, CAMS)
camera("cam_lava_fim", (16, 150, 9), (0, 200, 6), 62, CAMS)
fim("Cenarios", "Fase de lava de videogame: mar de lava, caminho de pedras flutuantes, botão de pressão, pedra elevadora, plataforma final com portal, paredões com cachoeiras de lava e vulcão. 520 x 610.", ("jogo", "videogame", "lava", "vulcao", "fase", "cenario"))
