"""SUBMARINO — INTERIOR (cenário do episódio da ração de barata): a cidade inteira dentro de um casco cilíndrico ao longo de Y.
Eixo do casco em z 12, raio interno 28 (sistema do Blender, Z para cima). Pontas (anteparas) em y = ±72.
- ANDAR DE BAIXO (pobres), piso z 0, teto z 13,4: chapa enferrujada, cavernas aparentes, beliches de 3 andares, mesas de
  ferro, fila da ração com balcão e dispensador `dispensador_racao` (bico `dispensador_bico`), canos no teto, duto de
  ventilação `duto_baixo_*` com grades, lâmpadas frias com grade, escotilhas.
  Ponta de trás (y −72): eclusa de saída `porta_eclusa` (volante `porta_eclusa_volante`, gire no eixo Y) com faixa de
  aviso e a placa da regra `placa_regra` (face `placa_regra_face`, UV 0..1, texto no three.js).
- ANDAR DE CIMA (ricos), piso z 14,4: assoalho, tapete vermelho, lambri + reboco, cavernas de latão, mesas de banquete
  com toalha, cadeiras, castiçais, lustres `lustre_*` (lâmpadas emissivas), cortinas nas escotilhas, vasos.
- ÁTRIO: vão no piso de cima (x ±9, y ±28) com guarda-corpo de latão: de cima se vê a fila dos pobres embaixo.
  Escada `escada_atrio` (x 4..8,4) sobe de y −8 (z 0) até y −28 (z 14,4); no topo o portão `portao_escada`
  (pivô na dobradiça em x 4; gire em Z: 0 = aberto encostado, −π/2 = fechado/trancado).
- Portas estanques `porta_estanque_baixo` / `porta_estanque_cima` na ponta da frente (y +72), com volante.
- Escotilhas: 11 por lado e por andar em y −60..60 (z 7 e z 23), vidro `escotilha_vidro_*`; atrás o mar falso
  `mar_fora` (cilindro emissivo, anime peixes/partículas no three.js entre o casco e ele).
- Sirenes `sirene_<i>` (+ `_lampada`) nas anteparas e no casco, nos dois andares.
Uso: python scripts/modelos/submarino_texturas.py && blender -b --factory-startup --python scripts/modelos/submarino_interior.py"""
NOME, NOME_COLECAO = "submarino_interior", "CENARIO_SUBMARINO_INTERIOR"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_sub.py"), encoding="utf-8").read())
rnd = random.Random(11)
sem_mundo()
M_TAPETE = mat_flat("sb_tapete", (0.5, 0.07, 0.09), rough=0.9)
M_TOALHA = mat_flat("sb_toalha", (0.9, 0.88, 0.82), rough=0.8)
M_CORTINA = mat_flat("sb_cortina", (0.45, 0.06, 0.1), rough=0.85)
M_ESTOFADO = mat_flat("sb_estofado", (0.55, 0.1, 0.12), rough=0.8)
M_CADEIRA = mat_flat("sb_cadeira_madeira", (0.32, 0.17, 0.08), rough=0.55)
M_COLCHAO = mat_flat("sb_colchao", (0.55, 0.55, 0.52), rough=0.9)
M_COBERTOR = [mat_flat(f"sb_cobertor_{k}", c, rough=0.9) for k, c in enumerate(((0.38, 0.32, 0.25), (0.3, 0.35, 0.42), (0.45, 0.28, 0.24), (0.32, 0.38, 0.3)))]
M_FOLHA = mat_flat("sb_folha", (0.18, 0.42, 0.16), rough=0.8)
M_VASO = mat_flat("sb_vaso", (0.75, 0.72, 0.65), rough=0.6)
M_PRATO = mat_flat("sb_prato", (0.81, 0.78, 0.74), rough=0.62, spec=0.45)
M_VELA = mat_flat("sb_vela_chama", (1, 0.8, 0.4), rough=0.3, emit=(1, 0.7, 0.3), emit_str=2.0)
M_LATA = mat_flat("sb_lata", (0.55, 0.56, 0.58), rough=0.4, metal=0.8)
M_RACAO = mat_flat("sb_racao", (0.33, 0.22, 0.13), rough=0.85)
M_PANO = [mat_flat(f"sb_pano_{k}", c, rough=0.85) for k, c in enumerate(((0.6, 0.55, 0.45), (0.4, 0.45, 0.5), (0.55, 0.4, 0.35)))]

# ---------------- casco ----------------
a_deck = ang(Z2 - 0.5)
for lado, (a0, a1) in (("d", (-90 + 0.0, a_deck)), ("e", (180 - a_deck, 270))):
    pass
# faixa de baixo (os dois lados + fundo) e de cima; furos das escotilhas por booleana
casco_b = anel_prisma("casco_baixo", RI, RE, 180 - a_deck, 360 + a_deck, -LY, LY, M_CASCO_BAIXO, 64)
casco_c = anel_prisma("casco_cima", RI, RE, a_deck, 180 - a_deck, -LY, LY, M_REBOCO, 72)
uv_caixa(casco_b, 8.0); uv_caixa(casco_c, 10.0)
cut = []
for z in ZESC:
    for s in (1, -1):
        for y in YESC:
            x = s * xw(z, RI + 0.5); n = Vector((x, 0, z - ZC)).normalized()
            cut.append(disco_normal("corte", Vector((x, y, z)) - n * 1.5, n, 1.55, 3.5, M_ACO, 24))
corte = join(cut, "corte_escotilhas")
for ob in (casco_b, casco_c):
    md = ob.modifiers.new("furos", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = corte; md.solver = "EXACT"
    bpy.context.view_layer.objects.active = ob
    with bpy.context.temp_override(object=ob, active_object=ob): bpy.ops.object.modifier_apply(modifier="furos")
bpy.data.objects.remove(corte, do_unlink=True)
mar_fora("mar_fora", -LY, LY)
# lambri de madeira no andar de cima (faixa até z 19) e rodapé
anel_prisma("lambri_d", RI - 0.25, RI, a_deck, ang(19.5), -LY, LY, M_MADEIRA, 12)
anel_prisma("lambri_e", RI - 0.25, RI, 180 - ang(19.5), 180 - a_deck, -LY, LY, M_MADEIRA, 12)
for o in [bpy.data.objects["lambri_d"], bpy.data.objects["lambri_e"]]: uv_caixa(o, 6.0)
# cavernas (costelas): aço embaixo, latão em cima, a cada 6
for k, y in enumerate([-66 + 6 * i for i in range(23)]):
    anel_prisma(f"caverna_baixo_{k}", RI - 0.7, RI, 180 - a_deck, 360 + a_deck, y - 0.35, y + 0.35, M_ACO, 40)
    anel_prisma(f"caverna_cima_{k}", RI - 0.45, RI, ang(19.6), 180 - ang(19.6), y - 0.22, y + 0.22, M_LATAO, 40)
# anteparas das pontas (discos) com vão de porta embaixo e em cima
def antepara(y, nome, sg):
    zs = []
    for z0, z1 in ((0, 13.4), (13.4, Z2), (Z2, ZC + RI)):
        pass
    # composta por faixas horizontais com o vão da porta (x ±3,2) em z 0..9 e z 14,4..23,4
    faixas = [(-ZC + ZC - 16 + 0, 0, None), (0, 9.0, (-3.2, 3.2)), (9.0, Z2, None), (Z2, Z2 + 9.0, (-3.2, 3.2)), (Z2 + 9.0, ZC + RI, None)]
    for i, (z0, z1, vao) in enumerate([(-16.0, 0.0, None)] + faixas[1:]):
        h = []
        zz = [z0 + (z1 - z0) * t / 8 for t in range(9)]
        xs0 = [-xw(z) for z in zz]; xs1 = [xw(z) for z in zz]
        partes = [(-1, -3.2), (3.2, 1)] if vao else [(-1, 1)]
        for j, (pa, pb) in enumerate(partes):
            pts = [(max(-xw(z), pa if pa > -1 else -xw(z)), z) for z in zz] if False else None
            L = [((-xw(z) if pa == -1 else pa), z) for z in zz]; Rr = [((xw(z) if pb == 1 else pb), z) for z in reversed(zz)]
            o = poly_prism(f"antepara_{nome}_{i}_{j}", L + Rr, y, y + sg * 0.8, M_CHAPA if z1 <= Z2 else M_REBOCO, C, axis="Y")
            uv_caixa(o, 8.0)
for y, nome, sg in ((-LY, "tras", -1), (LY, "frente", 1)): antepara(y, nome, sg)
# ---------------- pisos ----------------
o = plane("piso_baixo", (-xw(0), -LY), (xw(0), LY), 0, M_PISO_GRADE, C); uv_caixa(o, 10.0)
XD = xw(Z2)
lajes = [("laje_d", (9, -LY, Z2 - 1.0), (XD, LY, Z2)), ("laje_e", (-XD, -LY, Z2 - 1.0), (-9, LY, Z2)),
         ("laje_tras", (-9, -LY, Z2 - 1.0), (9, -28, Z2)), ("laje_frente", (-9, 28, Z2 - 1.0), (9, LY, Z2))]
for n, mn, mx in lajes:
    b = bloco(n, mn, mx, M_TABUA, 0); uv_caixa(b, 12.0)
    f = bloco(n + "_forro", (mn[0], mn[1], mn[2] - 0.02), (mx[0], mx[1], mn[2] + 0.02), M_CHAPA, 0); uv_caixa(f, 8.0)
# vigas sob a laje (teto do andar de baixo)
for y in [-66 + 6 * i for i in range(23)]:
    for xa, xb in ((-xw(13.4), -9), (9, xw(13.4))):
        bloco(f"viga_{y}_{xa:.0f}", (xa, y - 0.3, 12.6), (xb, y + 0.3, 13.4), M_ACO, 0.04)
# tapete vermelho em volta do átrio
for n, mn, mx in (("tapete_d", (10.5, -60, Z2), (13.5, 60, Z2 + 0.05)), ("tapete_e", (-13.5, -60, Z2), (-10.5, 60, Z2 + 0.05)),
                  ("tapete_tras", (-10.5, -31.5, Z2), (10.5, -29.5, Z2 + 0.05)), ("tapete_frente", (-10.5, 29.5, Z2), (10.5, 31.5, Z2 + 0.05))):
    bloco(n, mn, mx, M_TAPETE, 0.02)
# guarda-corpo do átrio
pts = []
for x in range(-9, 10, 2): pts += [(x, -28), (x, 28)]
for y in range(-26, 27, 2): pts += [(-9, y), (9, y)]
bm = bmesh.new()
for (x, y) in pts:
    if -8.6 < x < -3.5 and y == -28: continue   # vão da escada (x −8..−4... ver escada)
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.08, radius2=0.08, depth=3.0)
    for v in g["verts"]: v.co += Vector((x, y, Z2 + 1.5))
mesh_obj("guarda_corpo_balaustres", bm, M_LATAO, C, smooth=True)
for nm, a, b in (("gc_d", (9, -28), (9, 28)), ("gc_e", (-9, -28), (-9, 28)), ("gc_frente", (-9, 28), (9, 28)), ("gc_tras", (-3.6, -28), (9, -28))):
    for z in (Z2 + 3.0, Z2 + 1.4):
        tube(f"{nm}_corrimao_{z:.0f}", [(a[0], a[1], z), (b[0], b[1], z)], 0.13 if z > Z2 + 2 else 0.07, M_LATAO, C)
# escada do átrio (lado −X, sobe para −Y)
EX0, EX1 = -8.4, -4.0
n_deg = 24
for i in range(n_deg):
    y1 = -8 - i * (20 / n_deg); z1 = (i + 1) * Z2 / n_deg
    bloco(f"escada_atrio_degrau_{i}", (EX0, y1 - 20 / n_deg, z1 - 0.3), (EX1, y1, z1), M_CHAPA, 0.03)
o = poly_prism("escada_atrio_longarina_e", [(-8, 0), (-28, Z2), (-28, Z2 - 1.2), (-8, -1.2)], EX0 - 0.3, EX0, M_ACO, C, axis="X")
poly_prism("escada_atrio_longarina_d", [(-8, 0), (-28, Z2), (-28, Z2 - 1.2), (-8, -1.2)], EX1, EX1 + 0.3, M_ACO, C, axis="X")
for x in (EX0 - 0.15, EX1 + 0.15): tube(f"escada_corrimao_{x:.0f}", [(x, -7, 3.2), (x, -27.5, Z2 + 3.0)], 0.08, M_LATAO, C)
# portão gradeado no topo da escada (pivô em x = EX1, y = −28)
pg = [bloco("portao_quadro", (EX0, -28.15, Z2), (EX1, -27.95, Z2 + 3.4), M_ACO_ESC, 0.03)]
for k in range(9):
    x = EX0 + 0.25 + k * (EX1 - EX0 - 0.5) / 8
    pg.append(cyl(f"portao_barra_{k}", x, -28.05, Z2 + 0.1, Z2 + 3.3, 0.06, mat=M_ACO_ESC, c=C, seg=8))
pg.append(bloco("portao_cadeado", (EX1 - 0.9, -28.35, Z2 + 1.4), (EX1 - 0.4, -28.1, Z2 + 2.0), M_LATAO, 0.04))
port = join(pg, "portao_escada"); bpy.context.view_layer.update()
# move a origem para a dobradiça (x = EX1, y = −28.05)
port.data.transform(Matrix.Translation((-EX1, 28.05, 0))); port.location = (EX1, -28.05, 0)
port.rotation_euler = (0, 0, math.pi / 2 * 0.98)   # aberto (encostado no guarda-corpo)
# ---------------- andar de baixo ----------------
def beliche(nome, x0, x1, y0, y1, s):
    pe = []
    for (x, y) in ((x0, y0), (x0, y1), (x1, y0), (x1, y1)):
        pe.append(bloco(f"{nome}_pe", (x - 0.15, y - 0.15, 0), (x + 0.15, y + 0.15, 11.0), M_ACO, 0.03))
    join(pe, f"{nome}_estrutura")
    for k, z in enumerate((1.0, 4.4, 7.8)):
        bloco(f"{nome}_estrado_{k}", (x0, y0, z), (x1, y1, z + 0.25), M_ACO_ESC, 0.03)
        bloco(f"{nome}_colchao_{k}", (x0 + 0.1, y0 + 0.1, z + 0.25), (x1 - 0.1, y1 - 0.1, z + 0.85), M_COLCHAO, 0.2)
        c = rnd.choice(M_COBERTOR); f = rnd.uniform(0.3, 0.7)
        bloco(f"{nome}_cobertor_{k}", (x0 + 0.05, y0 + (y1 - y0) * f, z + 0.6), (x1 - 0.05, y1 - 0.05, z + 1.05), c, 0.25)
        xp = x1 - 0.9 if s > 0 else x0 + 0.1
        bloco(f"{nome}_travesseiro_{k}", (x0 + 0.4, y0 + 0.3, z + 0.8), (x1 - 0.4, y0 + 1.5, z + 1.25), M_COLCHAO, 0.25)
    xs = x0 - 0.2 if s > 0 else x1 + 0.2
    for z in (1.6, 3.0, 5.0, 6.4, 8.4, 9.8):
        bloco(f"{nome}_degrau_{z}", (xs - 0.1, y0 + 0.4, z), (xs + 0.1, y0 + 1.6, z + 0.15), M_ACO, 0.02)
for s in (1, -1):
    for i, y in enumerate([-66, -57, -48, -39, 32, 41, 50, 59]):
        x0, x1 = (17.0, 21.5) if s > 0 else (-21.5, -17.0)
        beliche(f"beliche_{'d' if s > 0 else 'e'}_{i}", x0, x1, y, y + 7.6, s)
        # varal com roupa entre beliches
        if i % 2 == 0:
            tube(f"varal_{s}_{i}", [(x0 - 0.5 if s > 0 else x1 + 0.5, y + 7.8, 10.5), (x0 - 0.5 if s > 0 else x1 + 0.5, y + 8.8, 10.5)], 0.03, M_ACO_ESC, C)
# mesas e bancos de ferro (refeitório dos pobres) no átrio e laterais
for j, y in enumerate((-22, -10, 2, 14)):
    for s in (1, -1):
        xm = s * 13.0
        bloco(f"mesa_ferro_{j}_{s}", (xm - 1.6, y - 4.5, 3.2), (xm + 1.6, y + 4.5, 3.55), M_CHAPA_VERDE, 0.05)
        for dy in (-3.8, 3.8):
            bloco(f"mesa_ferro_{j}_{s}_pe{dy}", (xm - 1.3, y + dy - 0.15, 0), (xm + 1.3, y + dy + 0.15, 3.2), M_ACO, 0.03)
        for dx in (-2.9, 2.9):
            bloco(f"banco_ferro_{j}_{s}_{dx}", (xm + dx - 0.6, y - 4.5, 1.9), (xm + dx + 0.6, y + 4.5, 2.15), M_CHAPA_VERDE, 0.04)
            for dy in (-3.8, 3.8): bloco(f"banco_ferro_pe_{j}_{s}_{dx}_{dy}", (xm + dx - 0.12, y + dy - 0.12, 0), (xm + dx + 0.12, y + dy + 0.12, 1.9), M_ACO, 0)
        for k in range(3):
            yy = y - 3 + k * 3; cyl(f"lata_mesa_{j}_{s}_{k}", xm + rnd.uniform(-0.8, 0.8), yy, 3.55, 4.05, 0.38, mat=M_LATA, c=C, seg=16)
# fila da ração: balcão + dispensador (ponta da frente do átrio, y 22..30)
bloco("balcao_racao", (-8.0, 22.0, 0), (8.0, 24.0, 3.6), M_CHAPA, 0.06)
uv_caixa(bpy.data.objects["balcao_racao"], 6)
bloco("balcao_racao_tampo", (-8.3, 21.8, 3.6), (8.3, 24.2, 3.85), M_ACO, 0.04)
bloco("balcao_racao_aviso", (-8.02, 21.95, 2.6), (8.02, 22.0, 3.4), M_AVISO, 0)
uv_caixa01(bpy.data.objects["balcao_racao_aviso"], "xz")
disp = [cyl("disp_tanque", 0, 27.5, 5.0, 11.5, 2.6, mat=M_CHAPA_VERDE, c=C, seg=32),
        cyl("disp_funil", 0, 27.5, 3.6, 5.0, 0.6, 2.6, mat=M_CHAPA_VERDE, c=C, seg=32),
        cyl("disp_cano", 0, 27.5, 11.5, 13.4, 0.7, mat=M_CANO[0], c=C, seg=16)]
for k in range(3): disp.append(bloco(f"disp_pe_{k}", (-2.6 + k * 2.4, 27.3, 0), (-2.3 + k * 2.4, 27.7, 5.0), M_ACO, 0.03))
disp.append(oval("disp_aro", 2.7, 2.7, 8.0, 8.4, M_ACO, r_in=(2.55, 2.55), n=32, bev=0)); disp[-1].location = (0, 27.5, 0)
join(disp, "dispensador_racao")
cil_y("dispensador_bico", 0, 4.0, 23.5, 27.0, 0.35, M_ACO)
bloco("dispensador_alavanca", (1.0, 25.2, 4.2), (1.3, 25.5, 6.0), M_VERMELHO, 0.05)
for k in range(9):   # pilha de bandejas e tigelas no balcão
    cyl(f"tigela_balcao_{k}", -6 + k * 1.4, 23.0, 3.85, 4.25, 0.5, 0.42, mat=M_LATA, c=C, seg=16)
    cyl(f"racao_balcao_{k}", -6 + k * 1.4, 23.0, 4.0, 4.3, 0.4, mat=M_RACAO, c=C, seg=16)
# canos no teto do andar de baixo
for k, (x, r) in enumerate(((-15, 0.5), (-13.6, 0.35), (-20, 0.7), (14.5, 0.55), (16, 0.3), (21, 0.6))):
    cil_y(f"cano_teto_{k}", x, 12.0 - r, -LY, LY, r, M_CANO[k % 4], 16)
    for y in range(-66, 67, 12): cil_y(f"cano_luva_{k}_{y}", x, 12.0 - r, y - 0.3, y + 0.3, r + 0.08, M_ACO, 16)
for k, y in enumerate((-50, -14, 20, 50)):
    volante(f"valvula_{k}", (-15, y, 10.9), (0, 0, -1), 0.6, M_VERMELHO)
# duto de ventilação (por ele o Léo anda): caixa ao longo de Y em x −11, z 9,4..12,6, com grades embaixo
for k, (y0, y1) in enumerate(((-LY, -46), (-46, -20), (-20, 6), (6, 32), (32, LY))):
    o = bloco(f"duto_baixo_{k}", (-12.9, y0, 9.4), (-9.1, y1, 12.6), M_CHAPA, 0.02); uv_caixa(o, 4.0)
    bloco(f"duto_baixo_junta_{k}", (-13.05, y0 - 0.15, 9.25), (-8.95, y0 + 0.15, 12.75), M_ACO, 0.02)
for k, y in enumerate((-40, -8, 18, 44)):
    gr = [bloco(f"duto_grade_{k}_moldura", (-12.4, y - 1.2, 9.3), (-9.6, y + 1.2, 9.42), M_ACO_ESC, 0.02)]
    for j in range(6): gr.append(bloco(f"duto_grade_{k}_{j}", (-12.2, y - 1.0 + j * 0.38, 9.25), (-9.8, y - 0.85 + j * 0.38, 9.38), M_ACO_ESC, 0))
    join(gr, f"duto_grade_{k}")
# lâmpadas frias com gaiola
for y in range(-60, 61, 12):
    for x in (-14, 14, 0):
        if x == 0 and -28 < y < 28: continue
        zt = 12.6 if x != 0 or abs(y) >= 28 else Z2
        cyl(f"lamp_baixo_fio_{x}_{y}", x, y, 10.6, 12.6, 0.04, mat=M_ACO_ESC, c=C, seg=6)
        sphere(f"lamp_baixo_{x}_{y}", (x, y, 10.3), 0.35, M_LAMP_FRIA, C, 2)
        oval(f"lamp_baixo_gaiola_{x}_{y}", 0.55, 0.55, 10.0, 10.7, M_ACO_ESC, r_in=(0.5, 0.5), n=12, bev=0).location = (x, y, 0)
# caixotes e sacos no andar de baixo
for k in range(14):
    y = rnd.choice([-70, -68, 66, 68]) + rnd.uniform(-1, 1); x = rnd.uniform(-20, 20)
    if abs(x) < 4: x += 8
    s = rnd.uniform(1.4, 2.2)
    o = bloco(f"caixote_{k}", (x - s / 2, y - s / 2, 0), (x + s / 2, y + s / 2, s), M_MADEIRA, 0.05); uv_caixa(o, 3.0)
# eclusa de saída (ponta de trás, y = −72) + placa da regra
YE = -LY + 0.0
bloco("eclusa_moldura_aviso", (-3.9, YE + 0.05, 0), (3.9, YE + 0.25, 9.6), M_AVISO, 0)
uv_caixa01(bpy.data.objects["eclusa_moldura_aviso"], "xz")
pe = [bloco("porta_eclusa", (-3.1, YE + 0.3, 0.1), (3.1, YE + 0.9, 8.9), M_ACO, 0.4)]
for k in range(8): pe.append(sphere(f"eclusa_rebite_{k}", (-2.6 + k * 0.75, YE + 0.95, 8.3), 0.1, M_ACO_ESC, C, 1))
pe.append(disco_normal("porta_eclusa_vigia", (0, YE + 0.95, 6.5), (0, 1, 0), 0.9, 0.2, M_LATAO, 24, 0.7))
pe.append(disco_normal("porta_eclusa_vigia_vidro", (0, YE + 0.92, 6.5), (0, 1, 0), 0.72, 0.1, M_VIDRO, 24))
join(pe, "porta_eclusa")
join(volante("porta_eclusa_volante", (0, YE + 1.1, 4.2), (0, 1, 0), 1.2, M_VERMELHO), "porta_eclusa_volante")
bloco("placa_regra", (-7.0, YE + 0.8, 9.9), (7.0, YE + 1.2, 12.3), M_MADEIRA, 0.08)
o = bloco("placa_regra_face", (-6.6, YE + 1.2, 10.15), (6.6, YE + 1.24, 12.05), M_PLACA, 0); uv_caixa01(o, "xz", flip=False)
for x in (-6.5, 6.5): sphere(f"placa_regra_parafuso_{x}", (x, YE + 1.25, 11.1), 0.12, M_LATAO, C, 1)
# luz de alerta sobre a eclusa
for x in (-4.8, 4.8): sirene(f"sirene_eclusa_{'e' if x < 0 else 'd'}", (x, YE + 0.8, 8.0), (0, 1, 0))
# portas estanques na frente (y = +72)
for nome, z0 in (("baixo", 0.0), ("cima", Z2)):
    pe = [bloco(f"porta_estanque_{nome}", (-3.1, LY - 0.9, z0 + 0.1), (3.1, LY - 0.3, z0 + 8.9), M_ACO if nome == "baixo" else M_LATAO, 0.4)]
    join(pe, f"porta_estanque_{nome}")
    join(volante(f"porta_estanque_{nome}_volante", (0, LY - 1.1, z0 + 4.2), (0, -1, 0), 1.2, M_VERMELHO), f"porta_estanque_{nome}_volante")
    sirene(f"sirene_frente_{nome}", (4.8, LY - 0.8, z0 + 8.0), (0, -1, 0))
# sirenes no casco
for k, (y, z) in enumerate(((-36, 10.0), (0, 10.0), (36, 10.0), (-36, 30.0), (36, 30.0))):
    for s in (1, -1):
        x = s * xw(z, RI - 0.1); n = Vector((-x, 0, ZC - z)).normalized()
        sirene(f"sirene_casco_{k}_{'d' if s > 0 else 'e'}", (x, y, z), tuple(n))
# ---------------- escotilhas (aro de latão + vidro) ----------------
for li, z in enumerate(ZESC):
    for s in (1, -1):
        for i, y in enumerate(YESC):
            x = s * xw(z, RI); n = Vector((x, 0, z - ZC)).normalized()
            c = Vector((x, y, z))
            disco_normal(f"escotilha_aro_{li}_{s}_{i}", c - n * 0.35, n, 1.85, 0.5, M_LATAO if li else M_ACO, 32, 1.5)
            disco_normal(f"escotilha_vidro_{li}_{s}_{i}", c + n * 0.4, n, 1.52, 0.06, M_VIDRO, 32)
            for k in range(8):
                a = math.tau * k / 8; t = n.orthogonal().normalized(); b = n.cross(t)
                sphere(f"escotilha_rebite_{li}_{s}_{i}_{k}", tuple(c - n * 0.4 + (t * math.cos(a) + b * math.sin(a)) * 1.68), 0.09, M_LATAO, C, 1)
            if li == 1:  # cortinas presas dos lados (andar dos ricos)
                for sy in (-1, 1):
                    o = bloco(f"cortina_{s}_{i}_{sy}", (c.x - n.x * 1.3 - 0.25, y + sy * 1.9 - 0.45, z - 3.2), (c.x - n.x * 1.3 + 0.25, y + sy * 1.9 + 0.45, z + 2.6), M_CORTINA, 0.2)
                tube(f"varao_{s}_{i}", [(c.x - n.x * 1.4, y - 2.8, z + 2.7), (c.x - n.x * 1.4, y + 2.8, z + 2.7)], 0.07, M_LATAO, C)
# ---------------- andar de cima (ricos) ----------------
def cadeira(nome, x, y, rz):
    pe = [bloco(nome + "_assento", (-0.75, -0.75, 2.0), (0.75, 0.75, 2.35), M_ESTOFADO, 0.1),
          bloco(nome + "_encosto", (-0.75, 0.55, 2.35), (0.75, 0.75, 5.0), M_CADEIRA, 0.08),
          bloco(nome + "_encosto_estof", (-0.55, 0.5, 2.8), (0.55, 0.56, 4.6), M_ESTOFADO, 0.05)]
    for dx in (-0.6, 0.6):
        for dy in (-0.6, 0.6): pe.append(bloco(nome + "_perna", (dx - 0.1, dy - 0.1, 0), (dx + 0.1, dy + 0.1, 2.0), M_CADEIRA, 0.02))
    o = join(pe, nome); o.data.transform(Matrix.Rotation(rz, 4, "Z")); o.location = (x, y, Z2)
for s in (1, -1):
    for j, y in enumerate((-56, -38, -20, -2, 16, 34, 52)):
        xm = s * 17.0
        bloco(f"mesa_banquete_{j}_{s}", (xm - 2.2, y - 6.0, Z2 + 3.3), (xm + 2.2, y + 6.0, Z2 + 3.6), M_CADEIRA, 0.06)
        bloco(f"mesa_banquete_{j}_{s}_toalha", (xm - 2.35, y - 6.15, Z2 + 2.4), (xm + 2.35, y + 6.15, Z2 + 3.65), M_TOALHA, 0.12)
        for dy in (-5, 5): bloco(f"mesa_banquete_{j}_{s}_pe{dy}", (xm - 0.3, y + dy - 0.3, Z2), (xm + 0.3, y + dy + 0.3, Z2 + 2.4), M_CADEIRA, 0.05)
        for k in range(4):
            yy = y - 4.5 + k * 3
            cadeira(f"cadeira_{j}_{s}_{k}_a", xm - 3.3, yy, math.pi / 2); cadeira(f"cadeira_{j}_{s}_{k}_b", xm + 3.3, yy, -math.pi / 2)
            for dx in (-1.4, 1.4):
                cyl(f"prato_{j}_{s}_{k}_{dx}", xm + dx, yy, Z2 + 3.65, Z2 + 3.75, 0.62, mat=M_PRATO, c=C, seg=24)
                cyl(f"taca_{j}_{s}_{k}_{dx}", xm + dx * 0.6, yy + 0.9, Z2 + 3.65, Z2 + 4.5, 0.1, 0.22, mat=M_VIDRO, c=C, seg=12)
        for k, dy in enumerate((-3, 3)):
            cyl(f"castical_{j}_{s}_{k}", xm, y + dy, Z2 + 3.65, Z2 + 5.2, 0.12, mat=M_LATAO, c=C, seg=12)
            cyl(f"castical_vela_{j}_{s}_{k}", xm, y + dy, Z2 + 5.2, Z2 + 5.8, 0.1, mat=M_TOALHA, c=C, seg=10)
            sphere(f"castical_chama_{j}_{s}_{k}", (xm, y + dy, Z2 + 6.0), 0.12, M_VELA, C, 1, (1, 1, 1.6))
# lustres
for k, y in enumerate((-56, -38, -20, -2, 16, 34, 52)):
    for x in (-17, 17):
        cyl(f"lustre_corrente_{k}_{x}", x, y, Z2 + 13.5, ZC + RI - 0.5, 0.06, mat=M_LATAO, c=C, seg=6)
        lu = [oval(f"lustre_aro_{k}_{x}", 1.8, 1.8, Z2 + 13.0, Z2 + 13.3, M_LATAO, r_in=(1.6, 1.6), n=32, bev=0),
              cyl(f"lustre_haste_{k}_{x}", x, y, Z2 + 13.3, Z2 + 15.0, 0.1, mat=M_LATAO, c=C, seg=8)]
        lu[0].location = (x, y, 0)
        join(lu, f"lustre_{k}_{x}")
        for a in range(8):
            ax, ay = x + 1.7 * math.cos(math.tau * a / 8), y + 1.7 * math.sin(math.tau * a / 8)
            sphere(f"lustre_lampada_{k}_{x}_{a}", (ax, ay, Z2 + 13.6), 0.22, M_LAMP_QUENTE, C, 1, (1, 1, 1.3))
# vasos com plantas, quadros nas anteparas
for k, (x, y) in enumerate(((-24, -66), (24, -66), (-24, 66), (24, 66), (-11, -33), (11, -33), (-11, 33), (11, 33))):
    cyl(f"vaso_{k}", x, y, Z2, Z2 + 2.2, 0.9, 1.1, mat=M_VASO, c=C, seg=24)
    for j in range(5): bola(f"planta_{k}_{j}", (x + rnd.uniform(-0.6, 0.6), y + rnd.uniform(-0.6, 0.6), Z2 + 3.2 + j * 0.45), rnd.uniform(0.8, 1.2), M_FOLHA, C, sub=2, amp=0.25, seed=k + j)
for k, x in enumerate((-14, -6, 6, 14)):
    for y, sg in ((-LY + 0.8, 1), (LY - 0.8, -1)):
        bloco(f"quadro_moldura_{k}_{sg}", (x - 2.2, y - 0.1 * sg, Z2 + 9.5), (x + 2.2, y + 0.2 * sg, Z2 + 14.5), M_LATAO, 0.08)
        bloco(f"quadro_tela_{k}_{sg}", (x - 1.9, y + 0.15 * sg, Z2 + 9.8), (x + 1.9, y + 0.25 * sg, Z2 + 14.2),
              mat_flat(f"sb_quadro_{k}", [(0.2, 0.35, 0.5), (0.5, 0.3, 0.15), (0.25, 0.4, 0.25), (0.45, 0.2, 0.25)][k], rough=0.7, noise=0.4), 0)
# ---------------- câmeras de revisão ----------------
cameras("CAM_SUBMARINO_INTERIOR", [
    ("cam_atrio", (-4, -2, 3.5), (4, 20, 18), 16),
    ("cam_fila_racao", (3, 10, 5.0), (0, 26, 4), 18),
    ("cam_banquete", (17, -66, Z2 + 9), (15, 0, Z2 + 3), 18),
    ("cam_balcao_ricos", (11, -20, Z2 + 6), (-6, 10, 2), 18),
    ("cam_eclusa", (2, -50, 6.5), (0, -72, 8), 22),
    ("cam_corredor_baixo", (15, -45, 6), (15, 30, 6), 18),
    ("cam_escotilha", (-20, -1, 6.5), (-27, 0, 7), 24),
])
luzes_revisao([(x, y, 10.0) for x in (-14, 0, 14) for y in (-60, -36, -12, 12, 36, 60)], 6000, (0.85, 0.92, 1.0))
luzes_revisao([(x, y, Z2 + 12) for x in (-17, 17) for y in (-56, -20, 16, 52)], 15000, (1, 0.82, 0.6))
fim("Cenarios", "Submarino gigante por dentro: andar dos pobres (chapa, beliches, fila da ração, dutos) e dos ricos (banquete, lustres), átrio com escada e portão, eclusa com a placa da regra, escotilhas com mar falso.",
    ("cenario", "submarino", "interior", "navio", "ricos", "pobres"))
