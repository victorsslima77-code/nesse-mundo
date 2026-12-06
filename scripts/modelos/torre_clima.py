"""TORRE DO CLIMA (cenario/estrutura reutilizavel): torre industrial estilizada sobre a fronteira (x=0).
- Base (z 0..14): sala interna dos tubos gigantes que sugam a chuva (-X) para tanques (+X),
  visivel pela grade frontal (y=-11) onde o protagonista espia; porta lateral (+X) para o prefeito.
- Corpo escalavel (z 14..48): estrutura metalica externa, vigas, passarelas e escada frontal-esquerda
  (x=-5.2, y=-9.6) para escalada no meio dos raios.
- Plataforma de controle no topo (z 48..76): piso z=48, guarda-corpo com vao frontal-direito,
  console com alavanca movel (`tc_alavanca`), botao vermelho do alto-falante (`tc_botao_som`),
  microfone (`tc_microfone`), luz emissiva (`tc_luz_mic`), 4 cornetas, nucleo com engrenagens
  giratorias (`tc_engrenagem_0/1`, `tc_nucleo_esfera`) e antena divisora do ceu.
Uso: blender -b --factory-startup --python scripts/modelos/torre_clima.py"""
import os, math
from mathutils import Vector

NOME, NOME_COLECAO = "torre_clima", "CENARIO_TORRE_CLIMA"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

# Materiais PBR fotograficos + metais/emissivos contidos (sem estourar)
M_CONC = mat_foto("tc_concreto", "concrete", rough=0.84, tint=(0.62, 0.65, 0.70), normal=0.9)
M_CONC_ESC = mat_foto("tc_concreto_esc", "quarry_wall", rough=0.86, tint=(0.45, 0.48, 0.54), normal=1.0)
M_TIJ = mat_foto("tc_tijolo", "castle_brick_01", rough=0.85, tint=(0.55, 0.56, 0.60), normal=0.9)
M_PISO = mat_foto("tc_piso", "concrete_pavement", rough=0.80, tint=(0.56, 0.58, 0.62), normal=0.8)

M_ACO = mat_flat("tc_aco", (0.20, 0.23, 0.28), rough=0.48, metal=0.65)
M_ACO_CLARO = mat_flat("tc_aco_claro", (0.42, 0.46, 0.52), rough=0.44, metal=0.60)
M_TUBO = mat_flat("tc_tubo", (0.18, 0.34, 0.52), rough=0.42, metal=0.55)
M_COBRE = mat_flat("tc_cobre", (0.62, 0.38, 0.18), rough=0.46, metal=0.65)
M_OURO = mat_flat("tc_ouro", (0.72, 0.54, 0.16), rough=0.48, metal=0.58)
M_AMARELO = mat_flat("tc_amarelo", (0.82, 0.62, 0.08), rough=0.55)
M_VERM = mat_flat("tc_vermelho", (0.76, 0.12, 0.10), rough=0.45)
M_BOTAO = mat_flat("tc_botao_som", (0.85, 0.10, 0.08), rough=0.35, emit=(0.85, 0.10, 0.08), emit_str=0.45)
M_LUZ_MIC = mat_flat("tc_luz_mic_mat", (0.35, 0.05, 0.05), rough=0.3, emit=(0.95, 0.12, 0.08), emit_str=0.2)
M_AGUA_LUZ = mat_flat("tc_agua_visor", (0.12, 0.65, 0.95), rough=0.2, emit=(0.15, 0.68, 0.98), emit_str=1.2)
M_NUCLEO = mat_flat("tc_nucleo_luz", (0.25, 0.82, 1.0), rough=0.2, emit=(0.30, 0.85, 1.0), emit_str=2.2)
M_ANTENA_LUZ = mat_flat("tc_antena_luz", (0.95, 0.72, 0.25), rough=0.25, emit=(0.95, 0.72, 0.25), emit_str=1.8)
M_TELA = mat_flat("tc_tela_painel", (0.08, 0.24, 0.32), rough=0.25, emit=(0.14, 0.55, 0.72), emit_str=0.9)


def bx(name, mn, mx, mat, bev=0.08, uv=None):
    o = box(name, mn, mx, mat, C, bev=bev, seg=2)
    if uv: uv_caixa(o, uv)
    return o


def engrenagem(name, cx, cy, cz, r_ext, r_int, esp, dentes, mat, eixo="y"):
    bm = bmesh.new()
    n = dentes * 4
    verts_a, verts_b = [], []
    for i in range(n):
        a = math.tau * i / n
        r = r_ext if (i % 4 in (0, 1)) else r_int
        px, pz = r * math.cos(a), r * math.sin(a)
        if eixo == "y":
            verts_a.append(bm.verts.new((px, -esp / 2, pz)))
            verts_b.append(bm.verts.new((px,  esp / 2, pz)))
        else:
            verts_a.append(bm.verts.new((px, pz, -esp / 2)))
            verts_b.append(bm.verts.new((px, pz,  esp / 2)))
    bm.faces.new(verts_a[::-1])
    bm.faces.new(verts_b)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((verts_a[i], verts_a[j], verts_b[j], verts_b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm, mat, C, smooth=False)
    o.location = (cx, cy, cz)
    return o


# =========================================================================
# 1. BASE & SALA DOS TUBOS GIGANTES (z = 0..14, x = +-13, y = +-11)
# =========================================================================
bx("tc_base_piso", (-13.5, -11.5, 0.0), (13.5, 11.5, 0.8), M_PISO, 0.06, uv=10)
bx("tc_base_teto", (-13.2, -11.2, 13.0), (13.2, 11.2, 14.4), M_CONC_ESC, 0.12, uv=12)

# Paredes da base com abertura frontal para grade (x -5.8..5.8, z 1.6..7.6) e porta lateral (+X, y -3.5..1.5)
bx("tc_base_frente_e", (-13.0, -11.0, 0.8), (-5.8, -9.6, 13.0), M_CONC, 0.08, uv=12)
bx("tc_base_frente_d", (5.8, -11.0, 0.8), (13.0, -9.6, 13.0), M_CONC, 0.08, uv=12)
bx("tc_base_frente_baixo", (-5.8, -11.0, 0.8), (5.8, -9.6, 1.8), M_CONC_ESC, 0.06, uv=8)
bx("tc_base_frente_cima", (-5.8, -11.0, 7.6), (5.8, -9.6, 13.0), M_CONC, 0.08, uv=10)

# Parede fundo (+Y) e laterais (-X e +X)
bx("tc_base_fundo", (-13.0, 9.6, 0.8), (13.0, 11.0, 13.0), M_TIJ, 0.08, uv=12)
bx("tc_base_lat_chuva", (-13.0, -9.6, 0.8), (-11.6, 9.6, 13.0), M_CONC, 0.08, uv=12)
bx("tc_base_lat_sol_a", (11.6, -9.6, 0.8), (13.0, -3.5, 13.0), M_CONC, 0.08, uv=12)
bx("tc_base_lat_sol_b", (11.6, 1.5, 0.8), (13.0, 9.6, 13.0), M_CONC, 0.08, uv=12)
bx("tc_base_lat_sol_c", (11.6, -3.5, 9.2), (13.0, 1.5, 13.0), M_CONC, 0.08, uv=10)

# Porta metalica lateral do prefeito (em x=12.4, y=-3.5..1.5, z=0.8..9.2)
bx("tc_porta_base", (12.0, -3.4, 0.8), (12.8, 1.4, 9.1), M_ACO, 0.05)
bx("tc_porta_faixa", (12.8, -3.3, 4.4), (12.95, 1.3, 5.2), M_AMARELO, 0.02)

# Moldura e barras da grade frontal de inspecao (bem espacadas para ver os tubos dentro!)
bx("tc_grade_mold_t", (-6.0, -11.2, 7.4), (6.0, -9.4, 7.9), M_ACO, 0.04)
bx("tc_grade_mold_b", (-6.0, -11.2, 1.6), (6.0, -9.4, 2.0), M_ACO, 0.04)
grade_barras = []
for gx in (-4.4, -2.6, -0.9, 0.9, 2.6, 4.4):
    grade_barras.append(cyl(f"tc_gb_{gx}", gx, -10.5, 1.9, 7.5, 0.14, mat=M_ACO, c=C, seg=10))
for gz in (3.8, 5.7):
    grade_barras.append(bx(f"tc_gh_{gz}", (-5.8, -10.65, gz - 0.1), (5.8, -10.35, gz + 0.1), M_ACO, 0.02))
join(grade_barras, "tc_grade_frontal")

# Contrafuertes nos 4 cantos da base
for sx in (-1, 1):
    for sy in (-1, 1):
        bx(f"tc_pilar_base_{sx}_{sy}", (sx * 12.2 - 1.2, sy * 10.2 - 1.2, 0.0), (sx * 12.2 + 1.2, sy * 10.2 + 1.2, 14.8), M_CONC_ESC, 0.10, uv=10)

# --- INTERIOR DA BASE: TUBOS GIGANTES ROUBANDO A CHUVA + TANQUES + VALVULAS ---
# Eixo central vertical atravessando a sala
cyl("tc_eixo_central", 0, 1.0, 0.8, 49.0, 2.1, mat=M_ACO, c=C, seg=24)
# Aneis luminosos no eixo central
for az in (3.5, 6.5, 9.5):
    cyl(f"tc_eixo_anel_{az}", 0, 1.0, az - 0.35, az + 0.35, 2.28, mat=M_AGUA_LUZ, c=C, seg=24)

# 3 tubos gigantes vindos do lado da chuva (-X, passando para fora ate x=-20!)
for idx, (ty, tz, r) in enumerate(((-4.2, 4.2, 1.05), (0.8, 6.4, 1.20), (5.2, 4.6, 1.05))):
    t = cyl(f"tc_tubo_chuva_{idx}", 0, 0, -20.0, 8.5, r, mat=M_TUBO, c=C, seg=20)
    t.rotation_euler = (0, math.pi / 2, 0)
    t.location = (0, ty, tz)
    # Flanges de reforco
    for fx in (-16.5, -13.2, -7.5, -3.5, 3.5):
        fl = cyl(f"tc_flange_{idx}_{fx}", 0, 0, -0.22, 0.22, r * 1.24, mat=M_ACO_CLARO, c=C, seg=18)
        fl.rotation_euler = (0, math.pi / 2, 0)
        fl.location = (fx, ty, tz)
    # Visor de agua brilhando dentro do tubo (bem visivel pela grade!)
    vis = cyl(f"tc_visor_agua_{idx}", 0, 0, -1.6, 1.6, r * 1.04, mat=M_AGUA_LUZ, c=C, seg=18)
    vis.rotation_euler = (0, math.pi / 2, 0)
    vis.location = (-5.5 + idx * 2.2, ty, tz)
    # Valvula vermelha frontal
    val = cyl(f"tc_valvula_{idx}", 0, 0, -0.14, 0.14, 0.85, mat=M_VERM, c=C, seg=16)
    val.rotation_euler = (math.pi / 2, 0, 0)
    val.location = (-2.2 + idx * 1.8, ty - r - 0.35, tz)

# Funis/coletores de chuva externos no lado -X (x=-20, captando agua da tempestade!)
for idx, (ty, tz) in enumerate(((-4.2, 4.2), (0.8, 6.4), (5.2, 4.6))):
    cyl(f"tc_coletor_vert_{idx}", -19.5, ty, tz, tz + 6.5, 1.25, mat=M_TUBO, c=C, seg=18)
    cyl(f"tc_coletor_boca_{idx}", -19.5, ty, tz + 6.2, tz + 7.2, 2.2, mat=M_ACO_CLARO, c=C, seg=18)

# 2 tanques de agua gigantes no lado +X (dentro da sala, visiveis pela grade!)
for idx, ty in enumerate((-3.2, 4.2)):
    cyl(f"tc_tanque_{idx}", 7.4, ty, 0.8, 11.2, 3.0, mat=M_ACO_CLARO, c=C, seg=24)
    cyl(f"tc_tanque_visor_{idx}", 7.4, ty, 3.0, 9.0, 3.06, mat=M_AGUA_LUZ, c=C, seg=24)
    cyl(f"tc_tanque_cinta_{idx}", 7.4, ty, 5.7, 6.3, 3.14, mat=M_AMARELO, c=C, seg=24)

# =========================================================================
# 2. CORPO ESCALAVEL DA TORRE (z = 14..48)
# =========================================================================
# Nucleo de concreto com 3 degraus/modulos
bx("tc_corpo_1", (-8.8, -7.8, 14.4), (8.8, 7.8, 26.0), M_CONC, 0.12, uv=12)
bx("tc_corpo_2", (-7.8, -6.8, 26.0), (7.8, 6.8, 38.0), M_TIJ, 0.12, uv=12)
bx("tc_corpo_3", (-7.0, -6.2, 38.0), (7.0, 6.2, 48.0), M_CONC_ESC, 0.12, uv=12)

# Passarelas intermediarias em z=26 e z=38 com faixas amarelas
for kz, rx, ry in ((26.0, 10.2, 9.2), (38.0, 9.2, 8.2)):
    bx(f"tc_colar_{kz}", (-rx, -ry, kz - 0.6), (rx, ry, kz + 0.7), M_ACO, 0.06)
    bx(f"tc_faixa_{kz}", (-rx - 0.08, -ry - 0.08, kz - 0.25), (rx + 0.08, ry + 0.08, kz + 0.35), M_AMARELO, 0.02)

# 4 colunas metalicas externas de canto subindo ate z=48 + tubos laterais
for sx in (-1, 1):
    for sy in (-1, 1):
        bx(f"tc_viga_{sx}_{sy}", (sx * 8.6 - 0.65, sy * 7.6 - 0.65, 14.0), (sx * 8.6 + 0.65, sy * 7.6 + 0.65, 48.0), M_ACO, 0.05)

# Tubos verticais externos de cobre e azul subindo pela torre
for tx, ty, mt in ((-9.4, -2.5, M_TUBO), (-9.4, 2.5, M_TUBO), (9.4, -2.5, M_COBRE), (9.4, 2.5, M_COBRE)):
    cyl(f"tc_tubo_ext_{tx}_{ty}", tx, ty, 12.0, 48.5, 0.75, mat=mt, c=C, seg=14)

# Escada metalica escalavel na frente-esquerda (x = -5.2, y = -9.0, z = 1.0..48.5)
esc = [
    cyl("tc_esc_e", -6.1, -9.2, 0.8, 48.8, 0.14, mat=M_AMARELO, c=C, seg=10),
    cyl("tc_esc_d", -4.3, -9.2, 0.8, 48.8, 0.14, mat=M_AMARELO, c=C, seg=10),
]
for k in range(36):
    rz = 1.6 + k * 1.32
    d = cyl(f"tc_deg_{k}", 0, 0, -0.9, 0.9, 0.09, mat=M_ACO_CLARO, c=C, seg=8)
    d.rotation_euler = (0, math.pi / 2, 0)
    d.location = (-5.2, -9.2, rz)
    esc.append(d)
join(esc, "tc_escada")

# =========================================================================
# 3. PLATAFORMA DE CONTROLE NO TOPO (z = 48..76)
# =========================================================================
# Piso amplo da plataforma (z = 48.0, x +-11.5, y +-10.5)
bx("tc_plataforma_piso", (-11.6, -10.6, 46.8), (11.6, 10.6, 48.0), M_PISO, 0.08, uv=10)
bx("tc_plataforma_borda", (-12.0, -11.0, 46.5), (12.0, 11.0, 47.4), M_ACO, 0.06)
bx("tc_plataforma_faixa", (-12.08, -11.08, 46.8), (12.08, 11.08, 47.2), M_AMARELO, 0.02)

# Guarda-corpo em volta (com VAO aberto em frente-direita x=1.8..6.2, y=-10.6 para cena de quase queda!)
gc = []
# Frente esquerda (x=-11.2..-3.5) e frente extrema direita (x=6.5..11.2) — deixa abertura para escada (-6..-4) e queda (1.8..6.2)
for x0, x1, gy in ((-11.2, -6.4, -10.3), (-3.8, 1.8, -10.3), (6.4, 11.2, -10.3), (-11.2, 11.2, 10.3)):
    gc.append(bx(f"tc_gc_h1_{x0}_{gy}", (x0, gy - 0.12, 50.8), (x1, gy + 0.12, 51.1), M_AMARELO, 0.02))
    gc.append(bx(f"tc_gc_h2_{x0}_{gy}", (x0, gy - 0.10, 49.4), (x1, gy + 0.10, 49.65), M_ACO_CLARO, 0.02))
    for px in (x0, (x0 + x1) / 2, x1):
        gc.append(bx(f"tc_gc_p_{px}_{gy}", (px - 0.14, gy - 0.14, 48.0), (px + 0.14, gy + 0.14, 51.2), M_ACO, 0.02))
for gx in (-11.2, 11.2):
    gc.append(bx(f"tc_gc_s1_{gx}", (gx - 0.12, -10.3, 50.8), (gx + 0.12, 10.3, 51.1), M_AMARELO, 0.02))
    gc.append(bx(f"tc_gc_s2_{gx}", (gx - 0.10, -10.3, 49.4), (gx + 0.10, 10.3, 49.65), M_ACO_CLARO, 0.02))
    for py in (-10.3, -3.5, 3.5, 10.3):
        gc.append(bx(f"tc_gc_sp_{gx}_{py}", (gx - 0.14, py - 0.14, 48.0), (gx + 0.14, py + 0.14, 51.2), M_ACO, 0.02))
join(gc, "tc_guarda_corpo")

# --- CONSOLE DE CONTROLE (y = -6.8, z = 48..51.6) ---
bx("tc_painel_base", (-4.2, -7.8, 48.0), (4.2, -5.6, 51.2), M_CONC_ESC, 0.08, uv=5)
bx("tc_painel_tampo", (-4.4, -8.0, 51.1), (4.4, -5.4, 51.6), M_PISO, 0.06, uv=5)
bx("tc_painel_tela", (-1.1, -6.9, 51.55), (1.1, -5.7, 51.85), M_TELA, 0.03)

# Alavanca gigante de potencia maxima (objeto separado `tc_alavanca`, pivo na base (-2.6, -6.7, 51.5))
bx("tc_alavanca_trilho", (-3.1, -7.5, 51.5), (-2.1, -5.9, 51.9), M_AMARELO, 0.03)
alav_h = cyl("tc_alav_haste", 0, 0, 0.0, 2.2, 0.14, mat=M_ACO_CLARO, c=C, seg=12)
alav_c = cyl("tc_alav_cabo", 0, 0, -0.55, 0.55, 0.24, mat=M_VERM, c=C, seg=14)
alav_c.rotation_euler = (0, math.pi / 2, 0); alav_c.location = (0, 0, 2.25)
tc_alav = join([alav_h, alav_c], "tc_alavanca")
tc_alav.location = (-2.6, -6.7, 51.6)

# BOTAO VERMELHO DO ALTO-FALANTE DA CIDADE (objeto separado `tc_botao_som` em (2.7, -6.8, 51.6))
bx("tc_botao_caixa", (1.9, -7.6, 51.5), (3.5, -6.0, 52.0), M_AMARELO, 0.05)
cyl("tc_botao_som", 2.7, -6.8, 51.95, 52.55, 0.58, mat=M_BOTAO, c=C, seg=24)

# Microfone + luz indicadora emissiva `tc_luz_mic`
cyl("tc_mic_haste", 1.35, -6.1, 51.5, 53.3, 0.08, mat=M_ACO, c=C, seg=10)
sphere("tc_microfone", (1.35, -6.1, 53.45), 0.30, M_ACO_CLARO, C, sub=3)
cyl("tc_luz_mic_base", 2.7, -5.85, 51.5, 52.25, 0.18, mat=M_ACO, c=C, seg=12)
sphere("tc_luz_mic", (2.7, -5.85, 52.52), 0.34, M_LUZ_MIC, C, sub=3)

# --- NUCLEO DA MAQUINA DO CLIMA (centro (0, 1.8, 55.0)) ---
# 4 pilares suportando o arco do nucleo e a antena
for sx in (-1, 1):
    for sy in (-1, 1):
        bx(f"tc_col_topo_{sx}_{sy}", (sx * 6.4 - 0.65, 1.8 + sy * 4.4 - 0.65, 48.0), (sx * 6.4 + 0.65, 1.8 + sy * 4.4 + 0.65, 62.5), M_ACO, 0.06)
bx("tc_teto_nucleo", (-7.4, -3.4, 62.2), (7.4, 7.0, 63.6), M_ACO, 0.10)
bx("tc_base_nucleo", (-5.2, -1.8, 48.0), (5.2, 5.4, 49.4), M_CONC_ESC, 0.08, uv=8)

# Engrenagens giratorias separadas (girar em Y no three.js!)
engrenagem("tc_engrenagem_0", 0.0, 1.8, 55.2, 4.4, 3.6, 0.75, 14, M_OURO, eixo="y")
engrenagem("tc_engrenagem_1", 0.0, 3.0, 55.2, 3.5, 2.8, 0.65, 12, M_COBRE, eixo="y")

# Esfera energetica central do nucleo (arrebentada no climax!)
sphere("tc_nucleo_esfera", (0.0, 1.8, 55.2), 2.35, M_NUCLEO, C, sub=4)
# Bobinas laterais alimentando o nucleo
for sx in (-1, 1):
    t = cyl(f"tc_bobina_lat_{sx}", 0, 0, -1.4, 1.4, 0.9, mat=M_COBRE, c=C, seg=16)
    t.rotation_euler = (0, math.pi / 2, 0)
    t.location = (sx * 4.6, 1.8, 55.2)

# 4 Cornetas gigantes do alto-falante da cidade no alto da estrutura (z=61.5)
for idx, (cx, cy, ang) in enumerate(((-6.2, -3.2, -0.5), (6.2, -3.2, 0.5), (-6.2, 6.2, -2.5), (6.2, 6.2, 2.5))):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.45, radius2=1.45, depth=2.6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    cor = mesh_obj(f"tc_corneta_{idx}", bm, M_ACO_CLARO, C, smooth=True)
    cor.location = (cx, cy, 60.5)
    cor.rotation_euler = (math.radians(82), 0, ang)

# Antena divisora do ceu (z = 63.6..78)
cyl("tc_antena_base", 0, 1.8, 63.6, 67.0, 2.2, mat=M_ACO, c=C, seg=18)
cyl("tc_antena_mastro", 0, 1.8, 67.0, 76.5, 0.72, mat=M_ACO_CLARO, c=C, seg=16)
for kz, kr in ((68.5, 2.1), (70.8, 1.75), (73.0, 1.4)):
    cyl(f"tc_antena_bob_{kz}", 0, 1.8, kz - 0.35, kz + 0.35, kr, mat=M_COBRE, c=C, seg=20)
sphere("tc_antena_ponta", (0, 1.8, 77.2), 1.35, M_ANTENA_LUZ, C, sub=4)

# =========================================================================
# CAMERAS DE REVISAO
# =========================================================================
CC = coll("CAM_TORRE_CLIMA")
def add_cam(name, loc, alvo, fov=58):
    cd = bpy.data.cameras.new(name); cd.angle = math.radians(fov)
    co = bpy.data.objects.new(name, cd); CC.objects.link(co)
    co.location = Vector(loc)
    co.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()

add_cam("cam_tc_frente", (14, -58, 28), (0, 0, 36), 60)
add_cam("cam_tc_grade", (2.5, -24, 5.0), (0, 0, 5.2), 54)
add_cam("cam_tc_topo", (10, -18, 55), (0, -2, 53), 60)
add_cam("cam_tc_nucleo", (-9, -11, 56), (0, 1.8, 54.5), 56)

fim("Cenarios", "Torre do Clima sobre a fronteira: base com grade e tubos gigantes, fachada escalavel e plataforma de controle no topo com alavanca, botao do alto-falante e nucleo.", ("cenario", "torre", "clima", "maquina", "industria"))
