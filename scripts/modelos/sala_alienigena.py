"""SALA_ALIENIGENA (episódio "O dia que se repete há 100 anos"): sala do alienígena criança, de noite.
Sala 44 x 32 x 14 com piso de tábuas lilás, paredes de reboco verde-água com lambri, sofá orgânico de bolhas (assento z 2,0)
virado para +Y, TV gigante na parede +Y (tela `sa_tela`, UV 0..1, 16:9: o three.js desenha o jogo nela), mesinha com
lanches, janela na parede -X com céu e duas luas, porta aberta e iluminada na parede +X (a mãe é só silhueta, no three.js),
luminárias flutuantes, plantas alienígenas, estante e pôster. Sem teto (luz e câmera de cima).
Uso: blender -b --factory-startup --python scripts/modelos/sala_alienigena.py"""
NOME, NOME_COLECAO = "sala_alienigena", "CENARIO_SALA_ALIENIGENA"
import os
_D = os.path.dirname(os.path.abspath(__file__))
_CAB = os.path.join(_D, "_cab.py") if os.path.exists(os.path.join(_D, "_cab.py")) else os.path.join(os.path.dirname(_D), "modelos", "_cab.py")
exec(open(_CAB, encoding="utf-8").read())
import random
from mathutils import Matrix
TX = os.path.join(ROOT, "biblioteca", "texturas", "sala_alienigena")
R = random.Random(5)
X0, X1, Y0, Y1, HT = -22, 22, -16, 16, 14.0
E = 0.6  # espessura das paredes

M_PISO = mat_pbr("sa_piso", "plank_flooring", tile=8, tint=(0.95, 0.85, 1.0), tint_fac=1.0, val=1.35, sat=0.5, bump=0.5)
M_PAREDE = mat_pbr("sa_parede", "concrete", tile=22, tint=(0.62, 0.92, 0.86), tint_fac=1.0, val=1.6, sat=0.15, bump=0.1)
M_TETO = mat_pbr("sa_teto", "concrete", tile=22, tint=(0.85, 0.8, 0.95), tint_fac=1.0, val=1.6, sat=0.15, bump=0.1)
M_LAMBRI = mat_pbr("sa_lambri", "white_planks_clean", tile=4, tint=(0.36, 0.30, 0.55), tint_fac=1.0, val=1.0, rot=math.pi / 2, bump=0.6)
M_RODAPE = mat_flat("sa_rodape", (0.18, 0.14, 0.30), rough=0.5)
M_SOFA = mat_flat("sa_sofa", (0.95, 0.45, 0.30), rough=0.85, noise=0.08, noise_scale=1.5)
M_ALMOF = mat_flat("sa_almofada", (0.98, 0.82, 0.30), rough=0.85)
M_TV = mat_flat("sa_tv_moldura", (0.06, 0.06, 0.08), rough=0.35, coat=0.4)
M_LED = mat_flat("sa_led", (0.4, 1.0, 0.9), rough=0.3, emit=(0.3, 1.0, 0.85), emit_str=4.0)
M_TELA = mat_tex("sa_tela", os.path.join(TX, "tela_jogo.jpg"), rough=0.25)
_b = principled(M_TELA); _t = [n for n in M_TELA.node_tree.nodes if n.type == "TEX_IMAGE"][0]
M_TELA.node_tree.links.new(_t.outputs["Color"], _b.inputs["Emission Color"]); _b.inputs["Emission Strength"].default_value = 1.2
M_CEU = mat_tex("sa_ceu_janela", os.path.join(TX, "ceu_noite.jpg"), rough=1.0)
_b = principled(M_CEU); _t = [n for n in M_CEU.node_tree.nodes if n.type == "TEX_IMAGE"][0]
M_CEU.node_tree.links.new(_t.outputs["Color"], _b.inputs["Emission Color"]); _b.inputs["Emission Strength"].default_value = 1.0
M_POSTER = mat_tex("sa_poster", os.path.join(TX, "poster.jpg"), rough=0.6)
M_LUA1 = mat_flat("sa_lua_verde", (0.75, 1.0, 0.8), emit=(0.7, 1.0, 0.75), emit_str=3.0)
M_LUA2 = mat_flat("sa_lua_rosa", (1.0, 0.7, 0.85), emit=(1.0, 0.65, 0.85), emit_str=3.0)
M_JAN = mat_flat("sa_janela_moldura", (0.92, 0.9, 0.85), rough=0.45)
M_VIDRO = mat_flat("sa_vidro", (0.8, 0.9, 1.0), rough=0.05, alpha=0.12, spec=1.0)
M_PORTA = mat_flat("sa_porta", (0.30, 0.55, 0.85), rough=0.45, coat=0.3)
M_LUZ_PORTA = mat_flat("sa_luz_corredor", (1.0, 0.85, 0.6), emit=(1.0, 0.8, 0.5), emit_str=5.0)
M_FACHO = mat_flat("sa_facho_porta", (1.0, 0.82, 0.55), emit=(1.0, 0.8, 0.5), emit_str=1.2, alpha=0.35)
M_MESA = mat_flat("sa_mesa", (0.35, 0.85, 0.75), rough=0.4, coat=0.5)
M_TIGELA = mat_flat("sa_tigela", (0.85, 0.35, 0.75), rough=0.45)
M_LANCHE = mat_flat("sa_lanche", (0.6, 1.0, 0.3), rough=0.4, emit=(0.5, 1.0, 0.2), emit_str=0.8)
M_COPO = mat_flat("sa_copo", (0.95, 0.95, 1.0), rough=0.3)
M_SUCO = mat_flat("sa_suco", (0.95, 0.3, 0.6), rough=0.2)
M_CANUDO = mat_flat("sa_canudo", (0.2, 0.9, 0.9), rough=0.4)
M_PACOTE = mat_flat("sa_pacote", (0.98, 0.55, 0.1), rough=0.35, coat=0.3)
M_TAPETE = mat_flat("sa_tapete", (0.32, 0.22, 0.55), rough=0.95, noise=0.06, noise_scale=0.4)
M_TAPETE2 = mat_flat("sa_tapete_borda", (0.6, 0.95, 0.85), rough=0.95)
M_LUMI = mat_flat("sa_luminaria", (0.85, 1.0, 0.95), emit=(0.6, 1.0, 0.9), emit_str=3.5)
M_LUMI_CHAP = mat_flat("sa_luminaria_chapeu", (0.85, 0.4, 0.95), rough=0.5)
M_VASO = mat_flat("sa_vaso", (0.95, 0.75, 0.3), rough=0.5)
M_PLANTA = mat_flat("sa_planta", (0.2, 0.75, 0.55), rough=0.6)
M_BULBO = mat_flat("sa_bulbo", (1.0, 0.5, 0.9), emit=(1.0, 0.4, 0.9), emit_str=2.0)
M_ESTANTE = mat_flat("sa_estante", (0.55, 0.35, 0.75), rough=0.5)
M_OBJS = [mat_flat(f"sa_obj{i}", c, rough=0.45) for i, c in enumerate([(0.95, 0.3, 0.3), (0.3, 0.6, 0.95), (0.98, 0.85, 0.2), (0.4, 0.9, 0.5), (0.95, 0.6, 0.9)])]
M_OURO = mat_flat("sa_trofeu", (0.95, 0.72, 0.2), rough=0.25, metal=0.9)
M_CONSOLE = mat_flat("sa_console", (0.92, 0.92, 0.95), rough=0.35)
for m in (M_VIDRO, M_FACHO):
    for k, v in (("surface_render_method", "BLENDED"), ("blend_method", "BLEND")):
        try: setattr(m, k, v)
        except Exception: pass


def blob(name, esferas, mat, sub=3):
    """bolhas (esferas achatadas) juntas numa malha só = forma orgânica"""
    obs = [sphere(f"{name}_{k}", (x, y, z), 1.0, mat, C, sub=sub, scale=s) for k, (x, y, z, s) in enumerate(esferas)]
    return join(obs, name)


def parede_furo(name, eixo, pos, a0, a1, furos, mat, base_mat):
    """parede ao longo de 'eixo' ('x' ou 'y') em pos, de a0 a a1, com furos [(b0, b1, z0, z1)]"""
    cortes = sorted(set([a0, a1] + [f[0] for f in furos] + [f[1] for f in furos]))
    specs, lamb = [], []
    for u0, u1 in zip(cortes, cortes[1:]):
        livre = [(0, HT)]
        for b0, b1, z0, z1 in furos:
            if b0 <= u0 and u1 <= b1:
                novo = []
                for (c0, c1) in livre:
                    if z1 <= c0 or z0 >= c1: novo.append((c0, c1)); continue
                    if z0 > c0: novo.append((c0, z0))
                    if z1 < c1: novo.append((z1, c1))
                livre = novo
        for c0, c1 in livre:
            if eixo == "x":
                specs.append(((u0, pos - E / 2, c0), (u1, pos + E / 2, c1)))
            else:
                specs.append(((pos - E / 2, u0, c0), (pos + E / 2, u1, c1)))
    boxes(name, specs, mat, C)


def construir():
    # piso, rodapés e paredes
    box("sa_piso", (X0 - E, Y0 - E, -0.4), (X1 + E, Y1 + E, 0), M_PISO, C)
    parede_furo("sa_parede_fundo", "x", Y1 + E / 2, X0 - E, X1 + E, [], M_PAREDE, None)
    parede_furo("sa_parede_frente", "x", Y0 - E / 2, X0 - E, X1 + E, [], M_PAREDE, None)
    box("sa_teto", (X0 - E, Y0 - E, HT), (X1 + E, Y1 + E, HT + 0.4), M_TETO, C)
    boxes("sa_lambri_frente", [((X0, Y0, 0), (X1, Y0 + 0.15, 4.0))], M_LAMBRI, C)
    parede_furo("sa_parede_janela", "y", X0 - E / 2, Y0, Y1, [(-9, 5, 4.2, 11.4)], M_PAREDE, None)
    parede_furo("sa_parede_porta", "y", X1 + E / 2, Y0, Y1, [(-12, -5, 0, 10.2)], M_PAREDE, None)
    # lambri (meia parede) e rodapé, interrompidos na porta
    lb = [((X0 + 0.0, Y1 - 0.15, 0), (X1, Y1, 4.0)),
          ((X0, Y0, 0), (X0 + 0.15, Y1, 4.0)),
          ((X1 - 0.15, Y0, 0), (X1, -12, 4.0)), ((X1 - 0.15, -5, 0), (X1, Y1, 4.0))]
    boxes("sa_lambri", lb, M_LAMBRI, C)
    rd = [((X0, Y1 - 0.3, 3.9), (X1, Y1 - 0.1, 4.25)), ((X0 + 0.1, Y0, 3.9), (X0 + 0.3, Y1, 4.25)),
          ((X1 - 0.3, Y0, 3.9), (X1 - 0.1, -12, 4.25)), ((X1 - 0.3, -5, 3.9), (X1 - 0.1, Y1, 4.25)),
          ((X0, Y1 - 0.35, 0), (X1, Y1 - 0.12, 0.6)), ((X0 + 0.12, Y0, 0), (X0 + 0.35, Y1, 0.6)),
          ((X1 - 0.35, Y0, 0), (X1 - 0.12, -12, 0.6)), ((X1 - 0.35, -5, 0), (X1 - 0.12, Y1, 0.6))]
    boxes("sa_rodape", rd, M_RODAPE, C)

    # janela (parede -X): moldura arredondada, vidro, céu e duas luas
    fr = [((X0 - 0.7, -9.4, 3.8), (X0 + 0.35, 5.4, 4.2)), ((X0 - 0.7, -9.4, 11.4), (X0 + 0.35, 5.4, 11.8)),
          ((X0 - 0.7, -9.4, 4.2), (X0 + 0.35, -9.0, 11.4)), ((X0 - 0.7, 5.0, 4.2), (X0 + 0.35, 5.4, 11.4)),
          ((X0 - 0.5, -2.15, 4.2), (X0 + 0.1, -1.85, 11.4)), ((X0 - 0.2, -9.6, 3.5), (X0 + 0.9, 5.6, 3.8))]
    boxes("sa_janela_moldura", fr, M_JAN, C, bev=0.06)
    box("sa_janela_vidro", (X0 - 0.25, -9, 4.2), (X0 - 0.2, 5, 11.4), M_VIDRO, C)
    ceu = box("sa_ceu", (X0 - 30.2, -60, -10), (X0 - 30, 60, 40), M_CEU, C)
    uv_caixa01(ceu, "yz", flip=True)
    sphere("sa_lua_grande", (X0 - 26, -5.0, 9.2), 3.6, M_LUA1, C, sub=4)
    sphere("sa_lua_pequena", (X0 - 25, 2.5, 7.4), 1.4, M_LUA2, C, sub=3)

    # porta (parede +X): batente, folha aberta para dentro e corredor iluminado
    bt = [((X1 - 0.2, -12.4, 0), (X1 + 1.0, -12, 10.6)), ((X1 - 0.2, -5, 0), (X1 + 1.0, -4.6, 10.6)),
          ((X1 - 0.2, -12.4, 10.2), (X1 + 1.0, -4.6, 10.6))]
    boxes("sa_batente", bt, M_JAN, C, bev=0.05)
    folha = box("sa_porta", (0, -0.15, 0.05), (6.8, 0.15, 10.1), M_PORTA, C, bev=0.06)
    mac = sphere("sa_macaneta", (6.2, -0.35, 5.0), 0.25, M_OURO, C, sub=2)
    folha = join([folha, mac], "sa_porta")
    folha.location = (X1 - 0.3, -4.9, 0); folha.rotation_euler = (0, 0, math.radians(115))
    box("sa_corredor_luz", (X1 + 6, -14, 0), (X1 + 6.2, -3, 11), M_LUZ_PORTA, C)
    box("sa_corredor_piso", (X1 + E, -14, -0.4), (X1 + 6, -3, 0), M_PISO, C)
    boxes("sa_corredor_paredes", [((X1 + E, -14.4, 0), (X1 + 6, -14, 12)), ((X1 + E, -3, 0), (X1 + 6, -2.6, 12))], M_PAREDE, C)
    bm = bmesh.new()   # facho de luz no chão saindo da porta
    q = [(X1 - 0.1, -12, 0.02), (X1 - 0.1, -5, 0.02), (X1 - 9, -2.5, 0.02), (X1 - 10, -13.5, 0.02)]
    bm.faces.new([bm.verts.new(p) for p in q]); mesh_obj("sa_facho_porta", bm, M_FACHO, C)

    # TV gigante na parede +Y (tela 16:9 de 24 x 13,5, centro z 8)
    TW, TH, TZ = 24.0, 13.5, 8.2
    box("sa_tv_moldura", (-TW / 2 - 0.5, Y1 - 1.0, TZ - TH / 2 - 0.5), (TW / 2 + 0.5, Y1 - 0.2, TZ + TH / 2 + 0.5), M_TV, C, bev=0.3)
    tela = box("sa_tela", (-TW / 2, Y1 - 1.05, TZ - TH / 2), (TW / 2, Y1 - 1.0, TZ + TH / 2), M_TELA, C)
    uv_caixa01(tela, "xz")
    box("sa_tv_led", (-TW / 2, Y1 - 0.9, TZ - TH / 2 - 0.65), (TW / 2, Y1 - 0.4, TZ - TH / 2 - 0.5), M_LED, C)
    # rack com console
    box("sa_rack", (-10, Y1 - 3.2, 0), (10, Y1 - 0.3, 1.2), M_ESTANTE, C, bev=0.2)
    blob("sa_console", [(0, Y1 - 1.8, 1.7, (1.8, 1.0, 0.5))], M_CONSOLE)
    box("sa_console_luz", (-1.2, Y1 - 2.85, 1.55), (1.2, Y1 - 2.75, 1.75), M_LED, C)

    # sofá orgânico virado para a TV (+Y); assento z 2,0, centro do assento em y -4
    SY = -4.0
    esf = []
    for k in range(5):     # assento
        x = -7.2 + k * 3.6
        esf.append((x, SY - 0.4, 1.25, (2.4, 2.6, 0.85)))
    for k in range(6):     # encosto em arco
        x = -8.5 + k * 3.4
        esf.append((x, SY - 2.8 - 0.25 * abs(x) / 8, 3.4, (2.1, 1.2, 2.2)))
    for s in (-1, 1):      # braços
        esf.append((s * 10.0, SY - 0.8, 2.4, (1.4, 3.0, 1.4)))
    for k in range(4):     # pés-bolha
        esf.append((-8 + k * 5.3, SY - 0.6, 0.45, (0.8, 0.8, 0.5)))
    blob("sa_sofa", esf, M_SOFA)
    blob("sa_almofadas", [(-6.5, SY - 1.6, 3.0, (1.3, 0.55, 1.1)), (6.8, SY - 1.6, 3.1, (1.2, 0.55, 1.0))], M_ALMOF)

    # mesinha com lanches
    MY = 4.0
    blob("sa_mesinha", [(0, MY, 1.6, (4.2, 2.4, 0.35)), (0, MY, 0.8, (0.9, 0.9, 0.9))], M_MESA)
    tig = cyl("sa_tigela", -1.6, MY, 1.95, 2.75, 1.0, 1.35, M_TIGELA, C, seg=32)
    lan = [sphere(f"l{k}", (-1.6 + R.uniform(-0.8, 0.8), MY + R.uniform(-0.8, 0.8), 2.75 + R.uniform(0, 0.3)), R.uniform(0.2, 0.3), M_LANCHE, C, sub=2) for k in range(12)]
    join(lan, "sa_lanches")
    for k, (x, y) in enumerate(((1.4, MY - 0.6), (2.6, MY + 0.5))):
        cyl(f"sa_copo_{k}", x, y, 1.95, 3.25, 0.42, 0.5, M_COPO, C, seg=20)
        cyl(f"sa_suco_{k}", x, y, 2.9, 3.2, 0.46, 0.46, M_SUCO, C, seg=20)
        c_ = cyl(f"sa_canudo_{k}", 0, 0, 0, 1.6, 0.06, 0.06, M_CANUDO, C, seg=8)
        c_.location = (x, y, 2.6); c_.rotation_euler = (0.25, 0.2, 0)
    pac = blob("sa_pacote", [(3.0, MY - 1.4 + 0.2, 1.95, (0.9, 0.55, 0.18))], M_PACOTE)
    pac.rotation_euler = (0, 0, 0.4)
    farelos = [sphere(f"f{k}", (R.uniform(-3, 3), MY + R.uniform(-1.8, 1.8), 1.98), 0.09, M_LANCHE, C, sub=1) for k in range(10)]
    join(farelos, "sa_farelos")

    # tapete oval
    oval("sa_tapete_borda", 13.5, 9.0, 0.0, 0.06, M_TAPETE2, bev=0)
    t = oval("sa_tapete", 12.8, 8.4, 0.0, 0.08, M_TAPETE, bev=0)
    for ob in ("sa_tapete_borda", "sa_tapete"):
        bpy.data.objects[ob].location = (0, 0.5, 0)

    # luminárias flutuantes (cogumelo) e plantas alienígenas
    for k, (x, y, z) in enumerate(((-14, -10, 10.5), (13, 9, 11.0), (-15, 11, 9.5))):
        blob(f"sa_luminaria_{k}", [(x, y, z, (0.7, 0.7, 0.7))], M_LUMI)
        blob(f"sa_luminaria_chapeu_{k}", [(x, y, z + 0.6, (1.6, 1.6, 0.6))], M_LUMI_CHAP)
    for k, (x, y) in enumerate(((-19, 13), (18, 12.5), (-19, -13))):
        cyl(f"sa_vaso_{k}", x, y, 0, 2.2, 1.1, 1.4, M_VASO, C, seg=24)
        partes = []
        rr = random.Random(k)
        for j in range(5):
            a = j * 2 * math.pi / 5 + rr.uniform(-0.3, 0.3)
            pts = [(x, y, 2.0)]
            for s_ in range(1, 6):
                pts.append((x + math.cos(a) * s_ * 0.35, y + math.sin(a) * s_ * 0.35, 2.0 + s_ * 1.1 - 0.06 * s_ * s_))
            for (p0, p1) in zip(pts, pts[1:]):
                v = Vector(p1) - Vector(p0)
                c_ = cyl(f"talo_{k}{j}", 0, 0, 0, v.length, 0.16, 0.12, M_PLANTA, C, seg=8)
                c_.location = p0; c_.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
                bpy.context.view_layer.update(); c_.data.transform(c_.matrix_basis); c_.matrix_basis = Matrix.Identity(4)
                partes.append(c_)
            partes.append(sphere(f"bulbo_{k}{j}", pts[-1], 0.38, M_BULBO, C, sub=2))
        join(partes, f"sa_planta_{k}")

    # estante na parede de fundo (à esquerda da TV) com objetos e troféu
    EX = -18.0
    boxes("sa_estante", [((EX - 2.6, Y1 - 2.4, 0), (EX + 2.6, Y1 - 0.3, 0.4)), ((EX - 2.6, Y1 - 2.4, 0), (EX - 2.3, Y1 - 0.3, 10)),
                          ((EX + 2.3, Y1 - 2.4, 0), (EX + 2.6, Y1 - 0.3, 10))] +
          [((EX - 2.6, Y1 - 2.4, z), (EX + 2.6, Y1 - 0.3, z + 0.3)) for z in (3.2, 6.4, 9.7)], M_ESTANTE, C, bev=0.06)
    for k in range(7):   # cartuchos de jogo
        boxes(f"sa_cartucho_{k}", [((EX - 2.1 + k * 0.6, Y1 - 1.8, 3.5), (EX - 1.65 + k * 0.6, Y1 - 0.6, 5.3 - (k % 2) * 0.3))], M_OBJS[k % 5], C, bev=0.05)
    cyl("sa_trofeu_base", EX - 1.0, Y1 - 1.3, 6.7, 7.1, 0.5, 0.5, M_OURO, C)
    cyl("sa_trofeu_haste", EX - 1.0, Y1 - 1.3, 7.1, 7.8, 0.12, 0.12, M_OURO, C)
    cyl("sa_trofeu_taca", EX - 1.0, Y1 - 1.3, 7.8, 8.9, 0.25, 0.65, M_OURO, C)
    sphere("sa_globo", (EX + 1.2, Y1 - 1.3, 7.6), 0.8, M_OBJS[1], C, sub=3)
    blob("sa_bicho_pelucia", [(EX + 0.8, Y1 - 1.3, 1.3, (0.8, 0.7, 0.8)), (EX + 0.8, Y1 - 1.3, 2.3, (0.6, 0.55, 0.55))], M_OBJS[3])
    # pôster na parede de fundo (à direita da TV)
    p = box("sa_poster", (14.0, Y1 - 0.08, 5.5), (19.0, Y1 - 0.02, 12.2), M_POSTER, C)
    uv_caixa01(p, "xz")


construir()

CAMS = coll("CAM_SALA_ALIENIGENA")
def cam(name, loc, alvo, fov=60):
    cd = bpy.data.cameras.new(name); cd.angle = math.radians(fov)
    o = bpy.data.objects.new(name, cd); o.location = loc
    o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    CAMS.objects.link(o)
cam("cam_sa_tela", (0, 13.5, 6.5), (0, -6, 4.5), 62)         # de dentro da TV olhando o sofá (o "outro lado do vidro")
cam("cam_sa_aberta", (14, 14, 22), (-2, -3, 2), 62)
cam("cam_sa_sofa_costas", (-3, -14.5, 10.5), (0, 14, 6.5), 60)  # por trás do sofá, TV ao fundo
cam("cam_sa_janela", (8, 2, 6.5), (-22, -2, 9), 55)
cam("cam_sa_porta", (-8, 4, 5.5), (22, -8.5, 5.5), 55)
fim("Cenarios", "Sala do alienígena: sofá orgânico de bolhas, TV gigante (tela sa_tela 16:9 com UV), lanches, janela com duas luas, porta aberta iluminada, luminárias flutuantes, plantas alienígenas, estante.",
    ("cenario", "sala", "alienigena", "tv", "noite"))
