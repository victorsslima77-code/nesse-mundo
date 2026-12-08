"""POÇO DO PLANETA (cenário do episódio da escotilha): um buraco que atravessa o planeta, com a cidade nas paredes.
Eixo do poço = eixo Z, centro (0, 0). Parede de rocha no raio 90. Sistema do Blender (Z para cima).
- Núcleo (fundo): lago de lava `pp_lava` (emissivo laranja) em z −4, ilhas de rocha, rachaduras brilhando na parede (z −40..40).
- Andares dos POBRES (z 30..294, a cada 24): plataforma em anel r 72..90 de tábuas/chapa, barracos de chapa ondulada colados
  na parede, varais, lampiões, canos, fumaça (no three.js). Pontes de tábua atravessando o poço em 3 andares.
- Zona do meio (z 294..410): rocha, andaimes, canos, escadas longas.
- GRADE (z 410): grade de ferro cobrindo o poço inteiro, com 4 portões `pp_portao_<i>` (pivô na dobradiça, gire em Z para
  fechar: 0 = aberto encostado na parede, −π/2 = fechado), no topo das 4 escadas. Placa da regra `pp_placa_regra_face`
  (UV 0..1, texto no three.js) virada para o centro, logo abaixo da grade.
- Andares dos RICOS (z 430..574, a cada 24): calçada de pedra, sobrados de reboco claro com telhado de ardósia, sacadas,
  floreiras, árvores em vaso, postes.
- Teto (z 590..650): funil de rocha com claraboias `pp_claraboia_*` (emissivo, a luz do dia dos ricos) e o gargalo da
  escotilha (raio 12) em z 650..660. Vaga da escotilha: centro (0, 0, 650), tampa para cima (o chão de fora fica em z 660).
- Escadas: 4 lances por andar nos ângulos 0°, 90°, 180°, 270° (sobem 24 em 28° de arco, r 80..88).
- Canos verticais de z −10 a 650 nos ângulos 50°, 140°, 230°, 320° (r 86,5): é por eles que se escala por fora dos portões.
Uso: blender -b --factory-startup --python scripts/rascunho/poco_planeta.py -- --saida biblioteca/rascunho/poco_planeta/poco_planeta.blend"""
NOME, NOME_COLECAO = "poco_planeta", "CENARIO_POCO_PLANETA"
import os, random
from mathutils import Matrix
_D = os.path.dirname(os.path.abspath(__file__))
_S = _D if os.path.basename(_D) == "scripts" else os.path.dirname(_D)
exec(open(os.path.join(_S, "modelos", "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "assets.py"), encoding="utf-8").read())
rnd = random.Random(7)
TAU = math.tau
R = 90.0                      # raio da parede
R_IN = 72.0                   # borda interna das plataformas
POBRES = [30 + 24 * k for k in range(12)]      # 30..294
RICOS = [430 + 24 * k for k in range(7)]       # 430..574
Z_GRADE = 410.0
ESCADAS = [0, 90, 180, 270]   # graus
CANOS = [50, 140, 230, 320]
ARCO_ESC = 28.0

# ---------------- materiais ----------------
M_ROCHA = mat_foto("pp_rocha", "rock_wall_08", rough=0.9, tint=(0.62, 0.55, 0.5), normal=1.0)
M_ROCHA_QUENTE = mat_foto("pp_rocha_quente", "rocky_terrain_02", rough=0.9, tint=(0.55, 0.38, 0.3), normal=1.0)
M_ROCHA_RICA = mat_foto("pp_rocha_rica", "rock_wall_08", rough=0.9, tint=(0.86, 0.8, 0.72), normal=1.0)
M_CHAPA = [mat_foto(f"pp_chapa_{k}", "corrugated_iron", rough=0.75, tint=t, normal=1.0) for k, t in enumerate(
    ((0.78, 0.36, 0.2), (0.26, 0.42, 0.6), (0.36, 0.55, 0.3), (0.8, 0.62, 0.25), (0.55, 0.55, 0.58), (0.7, 0.25, 0.22)))]
M_FERRUGEM = mat_foto("pp_ferrugem", "rusty_metal_02", rough=0.8, tint=(0.95, 0.85, 0.8), normal=1.0)
M_TABUA = mat_foto("pp_tabua", "dark_wooden_planks", rough=0.85, tint=(0.95, 0.85, 0.72), normal=0.9)
M_MADEIRA = mat_foto("pp_madeira", "wood_planks", rough=0.85, tint=(0.9, 0.8, 0.68), normal=0.8)
M_PISO_POBRE = mat_foto("pp_piso_pobre", "metal_plate", rough=0.75, tint=(0.62, 0.58, 0.55), normal=1.0)
M_PISO_RICO = mat_foto("pp_piso_rico", "interlocking_concrete_pavers", rough=0.8, tint=(0.98, 0.95, 0.9), normal=0.8)
M_REBOCO = [mat_foto(f"pp_reboco_{k}", "white_plaster_rough_01", rough=0.85, tint=t, normal=0.7) for k, t in enumerate(
    ((1.0, 0.97, 0.92), (0.98, 0.9, 0.8), (0.86, 0.93, 0.98), (0.98, 0.88, 0.88)))]
M_TELHA = mat_foto("pp_telha", "roof_slates_02", rough=0.8, tint=(0.55, 0.6, 0.7), normal=1.0)
M_TELHA_V = mat_foto("pp_telha_v", "red_slate_roof_tiles_01", rough=0.8, tint=(0.95, 0.85, 0.8), normal=1.0)
M_ACO = mat_flat("pp_aco", (0.2, 0.21, 0.23), rough=0.45, metal=0.85)
M_ACO_V = mat_flat("pp_aco_verde", (0.16, 0.3, 0.26), rough=0.5, metal=0.7)
M_CANO = mat_flat("pp_cano", (0.45, 0.33, 0.24), rough=0.55, metal=0.7)
M_CANO2 = mat_flat("pp_cano_cinza", (0.5, 0.52, 0.55), rough=0.45, metal=0.8)
M_BRANCO = mat_flat("pp_branco", (0.86, 0.84, 0.8), rough=0.6)
M_JANELA = mat_flat("pp_janela_mat", (1.0, 0.78, 0.45), rough=0.3, emit=(1.0, 0.72, 0.38), emit_str=1.4)
M_JANELA_FRIA = mat_flat("pp_janela_fria_mat", (0.75, 0.85, 0.95), rough=0.15, emit=(0.8, 0.9, 1.0), emit_str=0.5)
M_LAMPADA = mat_flat("pp_lampada_mat", (1.0, 0.85, 0.55), rough=0.3, emit=(1.0, 0.75, 0.4), emit_str=2.0)
M_LAVA = mat_flat("pp_lava_mat", (1.0, 0.3, 0.02), rough=0.6, emit=(1.0, 0.22, 0.01), emit_str=1.3)
M_RACHA = mat_flat("pp_racha_lava_mat", (1.0, 0.35, 0.05), rough=0.6, emit=(1.0, 0.28, 0.02), emit_str=1.4)
M_CLARA = mat_flat("pp_claraboia_mat", (0.95, 0.97, 1.0), rough=0.2, emit=(1.0, 0.97, 0.9), emit_str=3.0)
M_PORTA = mat_flat("pp_porta", (0.42, 0.25, 0.14), rough=0.7)
M_PORTA_RICA = mat_flat("pp_porta_rica", (0.16, 0.28, 0.45), rough=0.5)
M_PANO = [mat_flat(f"pp_pano_{k}", c, rough=0.85) for k, c in enumerate(
    ((0.85, 0.2, 0.2), (0.2, 0.45, 0.8), (0.95, 0.75, 0.2), (0.3, 0.65, 0.35), (0.9, 0.9, 0.88), (0.7, 0.35, 0.7)))]
M_CORDA = mat_flat("pp_corda", (0.55, 0.45, 0.3), rough=0.9)
M_FOLHA = mat_flat("pp_folha", (0.2, 0.5, 0.18), rough=0.8)
M_FLOR = [mat_flat(f"pp_flor_{k}", c, rough=0.7) for k, c in enumerate(((0.9, 0.2, 0.3), (0.95, 0.8, 0.2), (0.6, 0.3, 0.85)))]
M_VASO = mat_flat("pp_vaso", (0.65, 0.32, 0.2), rough=0.8)
M_PLACA = mat_foto("pp_placa_madeira", "medieval_wood", rough=0.8, tint=(0.9, 0.8, 0.65), normal=0.8)
M_PLACA_FACE = mat_flat("pp_placa_regra_face_mat", (0.93, 0.86, 0.7), rough=0.8)
M_BARRIL = mat_flat("pp_barril", (0.25, 0.32, 0.4), rough=0.5, metal=0.5)
M_TOLDO = [mat_flat(f"pp_toldo_{k}", c, rough=0.8) for k, c in enumerate(((0.82, 0.25, 0.22), (0.2, 0.42, 0.62), (0.25, 0.55, 0.4)))]

FONTE = hidden_coll("PP_FONTES")      # peças-fonte (malhas compartilhadas pelas cópias)


def bx(name, mn, mx, mat, c=None, uv=None):
    o = box(name, mn, mx, mat, c or C, bev=0, seg=1)
    if uv: uv_caixa(o, uv)
    return o


def polar(r, th):
    return (r * math.cos(th), r * math.sin(th))


def copia(src, nome, M):
    n = src.copy(); n.data = src.data; C.objects.link(n); n.matrix_world = M @ src.matrix_world; n.name = nome
    return n


def na_parede(th, r_frente, z):
    """matriz que leva o espaço local (frente −Y, fundo +Y) para a parede no ângulo th"""
    x, y = polar(r_frente, th)
    return Matrix.Translation((x, y, z)) @ Matrix.Rotation(th - math.pi / 2, 4, "Z")


def fonte(parts, nome, uv=6):
    """junta as peças-fonte numa malha só (na origem), na coleção oculta"""
    for p in parts:
        if p.data.uv_layers.get("UVMap") is None or uv:
            uv_caixa(p, uv)
    o = join(parts, nome)
    for c in list(o.users_collection): c.objects.unlink(o)
    FONTE.objects.link(o)
    return o


# ---------------- barracos (pobres) ----------------
def barraco(k):
    """barraco de chapa ondulada colado na parede: frente −Y em y=0, fundo em y=10"""
    W = rnd.choice((11, 12.5, 14)); H = rnd.choice((9.5, 11, 12.5)); Dp = 10
    cor = M_CHAPA[k % len(M_CHAPA)]
    ps = []
    ps.append(bx("b_corpo", (-W / 2, 0, 0), (W / 2, Dp, H), cor))
    ps.append(bx("b_remendo", (-W / 2 - 0.1, -0.12, 0.6), (-W / 2 + W * 0.35, 0.1, H * 0.55), M_FERRUGEM if k % 2 else M_TABUA))
    ps.append(bx("b_base", (-W / 2 - 0.2, -0.3, 0), (W / 2 + 0.2, Dp, 0.5), M_TABUA))
    # telhado inclinado (desce para a frente) com beiral
    t = bx("b_teto", (-W / 2 - 0.8, -1.6, 0), (W / 2 + 0.8, Dp + 0.5, 0.35), M_CHAPA[(k + 3) % len(M_CHAPA)])
    t.rotation_euler = (math.radians(-8), 0, 0); t.location = (0, 0, H + 0.4)
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action="DESELECT")
    t.data.transform(t.matrix_basis); t.matrix_basis = Matrix.Identity(4)
    ps.append(t)
    # porta (cortina ou tábuas) e janela acesa com moldura de madeira
    xp = -W / 2 + 2.2 + (k % 3) * 0.6
    ps.append(bx("b_porta", (xp - 1.5, -0.2, 0.5), (xp + 1.5, 0.05, 7.4), M_PORTA))
    xj = W / 2 - 3.2
    ps.append(bx("b_jan_moldura", (xj - 1.9, -0.25, 4.2), (xj + 1.9, 0.05, 7.6), M_MADEIRA))
    ps.append(bx("b_jan_luz", (xj - 1.5, -0.32, 4.6), (xj + 1.5, 0.0, 7.2), M_JANELA))
    ps.append(bx("b_jan_cruz", (xj - 0.12, -0.42, 4.6), (xj + 0.12, -0.3, 7.2), M_MADEIRA))
    # chaminé de lata
    ps.append(cyl("b_chamine", W / 2 - 1.5, Dp - 2.5, H - 1, H + 4.5, 0.45, mat=M_CANO2, c=C, seg=10))
    ps.append(cyl("b_chapeu", W / 2 - 1.5, Dp - 2.5, H + 4.5, H + 4.9, 0.9, 0.3, mat=M_CANO2, c=C, seg=10))
    # caixotes e balde na frente
    if k % 2 == 0:
        ps.append(bx("b_caixote", (W / 2 - 2.6, -3.0, 0.0), (W / 2 - 0.6, -1.0, 1.8), M_MADEIRA))
    else:
        ps.append(cyl("b_barril", -W / 2 + 1.0, -1.8, 0.0, 2.7, 0.9, mat=M_BARRIL, c=C, seg=14))
    o = fonte(ps, f"pp_fonte_barraco_{k}", uv=6)
    return o, W


# ---------------- sobrados (ricos) ----------------
def sobrado(k):
    W = rnd.choice((13, 15)); H = rnd.choice((13, 16)); Dp = 11
    cor = M_REBOCO[k % len(M_REBOCO)]
    ps = []
    ps.append(bx("s_corpo", (-W / 2, 0, 0), (W / 2, Dp, H), cor))
    ps.append(bx("s_cornija", (-W / 2 - 0.4, -0.4, H - 0.6), (W / 2 + 0.4, Dp, H), M_BRANCO))
    ps.append(bx("s_rodape", (-W / 2 - 0.2, -0.2, 0), (W / 2 + 0.2, Dp, 0.9), M_BRANCO))
    # telhado de duas águas (cumeeira paralela à parede)
    th = M_TELHA if k % 2 else M_TELHA_V
    for s, a in ((-1, 1), (1, -1)):
        t = bx("s_telhado", (-W / 2 - 0.9, -Dp / 2 - 0.2, 0), (W / 2 + 0.9, 0.6, 0.45), th) if s < 0 else \
            bx("s_telhado", (-W / 2 - 0.9, -0.6, 0), (W / 2 + 0.9, Dp / 2 + 0.2, 0.45), th)
        t.rotation_euler = (math.radians(28) * a, 0, 0); t.location = (0, Dp / 2, H + 2.9)
        t.data.transform(t.matrix_basis); t.matrix_basis = Matrix.Identity(4)
        ps.append(t)
    ps.append(poly_prism("s_oitao", [(0.0, H), (Dp, H), (Dp / 2, H + 2.9)], -W / 2, W / 2, cor, C, axis="X"))
    # porta com degrau e toldo
    ps.append(bx("s_degrau", (-2.4, -1.4, 0), (2.4, 0, 0.6), M_BRANCO))
    ps.append(bx("s_porta_moldura", (-2.1, -0.2, 0.5), (2.1, 0.05, 8.2), M_BRANCO))
    ps.append(bx("s_porta", (-1.6, -0.3, 0.6), (1.6, 0.0, 7.8), M_PORTA_RICA))
    tol = bx("s_toldo", (-2.8, -2.4, 8.4), (2.8, 0.0, 8.8), M_TOLDO[k % 3]); ps.append(tol)
    # janelas: térreo dos lados, andar de cima com sacada
    for xj in (-W / 2 + 2.6, W / 2 - 2.6):
        ps.append(bx("s_jm", (xj - 1.6, -0.2, 3.0), (xj + 1.6, 0.05, 7.2), M_BRANCO))
        ps.append(bx("s_jv", (xj - 1.25, -0.28, 3.3), (xj + 1.25, 0.0, 6.9), M_JANELA_FRIA))
        ps.append(bx("s_floreira", (xj - 1.7, -1.0, 2.5), (xj + 1.7, 0.0, 3.2), M_VASO))
        for f in range(4):
            ps.append(sphere("s_flor", (xj - 1.2 + f * 0.8, -0.5, 3.45), 0.42, M_FLOR[(f + k) % 3], C, sub=1))
    if H > 14:
        for xj in (-W / 2 + 3.4, 0.0, W / 2 - 3.4):
            ps.append(bx("s_jm2", (xj - 1.3, -0.2, 10.0), (xj + 1.3, 0.05, 13.6), M_BRANCO))
            ps.append(bx("s_jv2", (xj - 1.0, -0.28, 10.3), (xj + 1.0, 0.0, 13.3), M_JANELA_FRIA))
        ps.append(bx("s_sacada", (-W / 2 + 1.2, -2.0, 9.4), (W / 2 - 1.2, 0, 9.8), M_BRANCO))
        grade = [((-W / 2 + 1.2 + i * 0.9, -1.95, 9.8), (-W / 2 + 1.35 + i * 0.9, -1.8, 11.4)) for i in range(int((W - 2.4) / 0.9) + 1)]
        g = boxes("s_grade", grade + [((-W / 2 + 1.2, -2.0, 11.3), (W / 2 - 1.2, -1.75, 11.55))], M_ACO, C); ps.append(g)
    else:
        ps.append(bx("s_jm2", (-1.6, -0.2, 9.0), (1.6, 0.05, 12.0), M_BRANCO))
        ps.append(bx("s_jv2", (-1.25, -0.28, 9.3), (1.25, 0.0, 11.7), M_JANELA_FRIA))
    o = fonte(ps, f"pp_fonte_sobrado_{k}", uv=6)
    return o, W


def arvore_vaso(k):
    ps = [cyl("av_vaso", 0, 0, 0, 2.2, 1.4, 1.1, mat=M_VASO, c=C, seg=16),
          cyl("av_tronco", 0, 0, 2.0, 6.5, 0.28, mat=M_MADEIRA, c=C, seg=8)]
    o = fonte(ps, f"pp_fonte_arvore_vaso_{k}", uv=3)
    copa = blob_mesh(f"pp_fonte_copa_{k}", [(0, 0, 7.6, 2.6), (0.9, 0.4, 8.4, 1.9), (-0.8, -0.3, 8.2, 1.8)], M_FOLHA, FONTE)
    return o, copa


def lampiao():
    ps = [cyl("lp_poste", 0, 0, 0, 8.5, 0.18, mat=M_ACO, c=C, seg=8),
          bx("lp_braco", (-0.12, -1.4, 8.3), (0.12, 0.1, 8.55), M_ACO)]
    o = fonte(ps, "pp_fonte_poste", uv=2)
    luz = sphere("pp_fonte_poste_luz", (0, -1.4, 7.9), 0.55, M_LAMPADA, FONTE, sub=2)
    return o, luz


BARRACOS = [barraco(k) for k in range(6)]
SOBRADOS = [sobrado(k) for k in range(4)]
ARVORES = [arvore_vaso(k) for k in range(2)]
POSTE, POSTE_LUZ = lampiao()


def livre(th_deg, folga):
    """ângulo fora das escadas e canos?"""
    for e in ESCADAS:
        d = (th_deg - e) % 360
        if d < ARCO_ESC + folga or d > 360 - folga: return False
    for cn in CANOS:
        d = abs((th_deg - cn + 180) % 360 - 180)
        if d < 2.5 + folga: return False
    return True


# ---------------- 1. parede, núcleo e teto ----------------
def anel(name, r_out, r_in, z0, z1, mat, n=96, uv=None):
    o = oval(name, r_out, r_out, z0, z1, mat, r_in=(r_in, r_in), n=n, bev=0)
    if uv: uv_caixa(o, uv)
    return o


# parede em faixas (pobre/quente embaixo, comum no meio, clara em cima)
anel("pp_parede_nucleo", R + 20, R, -60, 40, M_ROCHA_QUENTE, uv=24)
anel("pp_parede_pobres", R + 20, R, 40, 410, M_ROCHA, uv=24)
anel("pp_parede_ricos", R + 20, R, 410, 600, M_ROCHA_RICA, uv=24)
# funil do teto (r 90 em z 590 → r 13 em z 650)
bm = bmesh.new(); N = 96; perfil = [(R + 20, 590), (R, 590), (70, 615), (40, 636), (20, 647), (13, 650), (13, 660), (40, 660)]
an = []
for r_, z_ in perfil:
    an.append([bm.verts.new((r_ * math.cos(TAU * i / N), r_ * math.sin(TAU * i / N), z_)) for i in range(N)])
for a, b in zip(an[:-1], an[1:]):
    for i in range(N):
        j = (i + 1) % N; bm.faces.new((a[i], a[j], b[j], b[i]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
teto = mesh_obj("pp_teto_funil", bm, M_ROCHA_RICA, C); uv_caixa(teto, 24)
for f in teto.data.polygons: f.use_smooth = True
# claraboias no funil (luz do dia dos ricos)
cl = []
for i in range(12):
    th = TAU * i / 12 + 0.13
    for r_, z_ in ((76, 609), (52, 627)):
        x, y = polar(r_, th)
        o = sphere(f"pp_claraboia_{i}_{r_}", (x, y, z_), 4.2 if r_ > 60 else 3.2, M_CLARA, C, sub=2, scale=(1, 1, 0.35))
        cl.append(o)
join(cl, "pp_claraboias")
# aros de aço das claraboias
ar = []
for i in range(12):
    th = TAU * i / 12 + 0.13
    for r_, z_, rr in ((76, 609, 4.4), (52, 627, 3.4)):
        x, y = polar(r_, th)
        pts = [(x + rr * math.cos(TAU * q / 16), y + rr * math.sin(TAU * q / 16), z_ - 0.4) for q in range(17)]
        ar.append(tube(f"pp_aro_{i}_{r_}", pts, 0.35, M_ACO, C))
# gargalo da escotilha: anel de aço rebitado em z 646..652
anel("pp_gargalo_aro", 17, 12.4, 646, 652, M_ACO, n=64)
rb = []
for i in range(32):
    x, y = polar(14.7, TAU * i / 32)
    rb.append(sphere(f"pp_rebite_{i}", (x, y, 645.9), 0.35, M_ACO, C, sub=1))
join(rb, "pp_gargalo_rebites")

# núcleo: lago de lava + ilhas de rocha + rachaduras brilhando
cyl("pp_lava", 0, 0, -6, -4, R + 1, mat=M_LAVA, c=C, seg=96)
ilhas = []
for k in range(16):
    th = rnd.uniform(0, TAU); r_ = rnd.uniform(10, 82); x, y = polar(r_, th)
    o = bola(f"pp_ilha_{k}", (x, y, -5), rnd.uniform(4, 10), M_ROCHA_QUENTE, C, escala=(1, 1, 0.45), sub=3, amp=0.25, seed=k)
    uv_caixa(o, 12); ilhas.append(o)
join(ilhas, "pp_ilhas_rocha")
rc = []
for k in range(40):
    th = rnd.uniform(0, TAU); z = rnd.uniform(-4, 60); pts = []
    for s in range(6):
        th2 = th + s * rnd.uniform(-0.02, 0.02) + s * 0.008
        x, y = polar(R - 0.2, th2); pts.append((x, y, z + s * rnd.uniform(2.0, 4.5)))
    rc.append(tube(f"pp_racha_{k}", pts, rnd.uniform(0.25, 0.55), M_RACHA, C, res=3))

# ---------------- 2. plataformas, guarda-corpos, casas ----------------
def plataforma(z, rica, idx):
    mat = M_PISO_RICO if rica else (M_PISO_POBRE if idx % 2 else M_TABUA)
    anel(f"pp_plat_{int(z)}", R + 1, R_IN, z - 1.6, z, mat, uv=10)
    # viga de borda e mãos-francesas por baixo
    anel(f"pp_plat_borda_{int(z)}", R_IN + 0.8, R_IN, z - 2.6, z + 0.2, M_ACO if not rica else M_BRANCO)
    mf = []
    for i in range(36):
        th = TAU * i / 36
        o = bx("mf", (-0.3, 0, -3.6), (0.3, R - R_IN - 1, -1.6), M_ACO)
        o.matrix_world = na_parede(th, R_IN + 0.5, z) @ o.matrix_world
        mf.append(o)
    join(mf, f"pp_maos_francesas_{int(z)}")
    # guarda-corpo (postes + corrimão)
    po = []
    for i in range(120):
        th = TAU * i / 120
        x, y = polar(R_IN + 0.5, th)
        po.append(((x - 0.12, y - 0.12, z), (x + 0.12, y + 0.12, z + 3.6)))
    boxes(f"pp_gc_postes_{int(z)}", po, M_ACO if not rica else M_BRANCO, C)
    pts = [(*polar(R_IN + 0.5, TAU * q / 96), z + 3.6) for q in range(97)]
    tube(f"pp_gc_corrimao_{int(z)}", pts, 0.2, M_ACO if not rica else M_BRANCO, C)
    pts = [(*polar(R_IN + 0.5, TAU * q / 96), z + 1.8) for q in range(97)]
    tube(f"pp_gc_meio_{int(z)}", pts, 0.12, M_ACO if not rica else M_BRANCO, C)


def casas_do_andar(z, rica, idx):
    th_deg = rnd.uniform(0, 8)
    lampadas = []
    while th_deg < 360:
        if not livre(th_deg, 0.8):
            th_deg += 1; continue
        if rica:
            src, W = rnd.choice(SOBRADOS)
        else:
            src, W = rnd.choice(BARRACOS)
        dth = math.degrees((W + (1.6 if rica else 0.3)) / (R - 11))
        if not livre(th_deg + dth, 0.3):
            th_deg += 1; continue
        th = math.radians(th_deg + dth / 2)
        copia(src, f"pp_casa_{int(z)}_{int(th_deg)}", na_parede(th, R - 11.0, z))
        # entre casas: árvore em vaso (ricos) ou varal colorido (pobres)
        th_deg += dth
        if rica and rnd.random() < 0.55 and livre(th_deg + 2, 4):
            a, copa = rnd.choice(ARVORES); M = na_parede(math.radians(th_deg + 1.5), R - 16, z)
            copia(a, f"pp_arvore_{int(z)}_{int(th_deg)}", M); copia(copa, f"pp_copa_{int(z)}_{int(th_deg)}", M)
            th_deg += 3.5
        th_deg += rnd.uniform(0.3, 1.2)
    # postes (ricos) ou lampiões pendurados (pobres) junto ao guarda-corpo
    for i in range(16):
        thd = 360 * i / 16 + 11
        if not livre(thd, 2): continue
        th = math.radians(thd)
        if rica:
            M = na_parede(th, R_IN + 2.2, z) @ Matrix.Rotation(math.pi, 4, "Z")
            copia(POSTE, f"pp_poste_{int(z)}_{i}", M); copia(POSTE_LUZ, f"pp_poste_luz_{int(z)}_{i}", M)
        else:
            x, y = polar(R_IN + 1.0, th)
            lampadas.append(sphere(f"pp_lamp_{int(z)}_{i}", (x, y, z + 6.9), 0.5, M_LAMPADA, C, sub=1))
            lampadas.append(cyl(f"pp_lamp_haste_{int(z)}_{i}", x, y, z + 3.6, z + 6.5, 0.1, mat=M_ACO, c=C, seg=6))
            lampadas.append(cyl(f"pp_lamp_cupula_{int(z)}_{i}", x, y, z + 7.2, z + 7.8, 0.8, 0.2, mat=M_ACO, c=C, seg=10))
    if not rica:
        # varais em zigue-zague acima do caminho, com roupas
        fios, roupas = [], []
        for i in range(10):
            thd = 360 * i / 10 + 20
            if not livre(thd, 6) or not livre(thd + 14, 6): continue
            a = math.radians(thd); b = math.radians(thd + 14)
            p0 = (*polar(R - 11.5, a), z + 9.0); p1 = (*polar(R_IN + 1, (a + b) / 2), z + 7.2); p2 = (*polar(R - 11.5, b), z + 9.0)
            fios.append(tube(f"pp_varal_{int(z)}_{i}", [p0, p1, p2], 0.06, M_CORDA, C, res=3))
            for q in range(5):
                t = 0.15 + q * 0.17
                if t < 0.5:
                    u = t / 0.5; P = [p0[j] + (p1[j] - p0[j]) * u for j in range(3)]
                else:
                    u = (t - 0.5) / 0.5; P = [p1[j] + (p2[j] - p1[j]) * u for j in range(3)]
                ang = math.atan2(P[1], P[0])
                o = bx("roupa", (-0.9, -0.08, -2.2), (0.9, 0.08, 0), M_PANO[(q + i) % 6])
                o.matrix_world = Matrix.Translation(P) @ Matrix.Rotation(ang + math.pi / 2 + (q - 2) * 0.12, 4, "Z") @ o.matrix_world
                roupas.append(o)
        if roupas:
            join(roupas, f"pp_roupas_{int(z)}")
        if lampadas:
            join(lampadas, f"pp_lampioes_{int(z)}")


def escadas_do_andar(z0, z1, rica):
    passos = int(round(z1 - z0)); deg = ARCO_ESC
    for e in ESCADAS:
        ps = []
        for i in range(passos):
            th = math.radians(e + deg * (i + 0.5) / passos)
            o = bx("deg", (-1.4, -0.0, -0.5), (1.4, 8.0, 0.0), M_PISO_RICO if rica else M_TABUA)
            o.matrix_world = na_parede(th, R - 9.0, z0 + (i + 1) * (z1 - z0) / passos) @ o.matrix_world
            ps.append(o)
        o = join(ps, f"pp_escada_{int(z0)}_{e}"); uv_caixa(o, 4)
        # corrimão do lado de dentro
        pts = [(*polar(R - 9.2, math.radians(e + deg * q / 12)), z0 + (z1 - z0) * q / 12 + 3.4) for q in range(13)]
        tube(f"pp_escada_corrimao_{int(z0)}_{e}", pts, 0.18, M_BRANCO if rica else M_ACO, C)


for idx, z in enumerate(POBRES):
    plataforma(z, False, idx); casas_do_andar(z, False, idx)
for idx, z in enumerate(RICOS):
    plataforma(z, True, idx); casas_do_andar(z, True, idx)
for a, b in zip(POBRES[:-1], POBRES[1:]):
    escadas_do_andar(a, b, False)
for a, b in zip(RICOS[:-1], RICOS[1:]):
    escadas_do_andar(a, b, True)
escadas_do_andar(POBRES[-1], Z_GRADE, False)      # escadas longas da zona do meio até a grade
escadas_do_andar(Z_GRADE, RICOS[0], True)

# pontes de tábua atravessando o poço (pobres)
for k, (z, th) in enumerate(((78, 0.35), (174, 1.3), (246, 2.4))):
    d = Vector((math.cos(th), math.sin(th), 0)); nrm = Vector((-d.y, d.x, 0))
    tb = []
    for i in range(int(2 * R_IN / 1.2)):
        s = -R_IN + 0.6 + i * 1.2
        sag = -3.0 * (1 - (s / R_IN) ** 2)
        c0 = d * s + Vector((0, 0, z + sag))
        o = bx("tab", (-0.5, -2.6, -0.3), (0.5, 2.6, 0.0), M_TABUA)
        o.matrix_world = Matrix.Translation(c0) @ Matrix.Rotation(th, 4, "Z") @ o.matrix_world
        tb.append(o)
    join(tb, f"pp_ponte_{k}")
    for lado in (-1, 1):
        pts = [tuple(d * s + nrm * 2.6 * lado + Vector((0, 0, z + 3.2 - 3.0 * (1 - (s / R_IN) ** 2)))) for s in [-R_IN + i * R_IN / 8 for i in range(17)]]
        tube(f"pp_ponte_corda_{k}_{lado}", pts, 0.16, M_CORDA, C, res=3)

# ---------------- 3. canos verticais e andaimes da zona do meio ----------------
for cn in CANOS:
    for j, dr in enumerate((-1.6, 1.6)):
        x, y = polar(R - 2.6, math.radians(cn) + dr / R)
        cyl(f"pp_cano_{cn}_{j}", x, y, -10, 648, 1.2 if j == 0 else 0.8, mat=M_CANO if j == 0 else M_CANO2, c=C, seg=16)
    ab = []
    for z in range(0, 648, 12):
        x, y = polar(R - 1.2, math.radians(cn))
        o = bx("abr", (-2.6, -1.4, -0.3), (2.6, 1.4, 0.3), M_ACO)
        o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(cn) - math.pi / 2, 4, "Z") @ o.matrix_world
        ab.append(o)
    join(ab, f"pp_cano_abracadeiras_{cn}")
# anéis de cano horizontais na zona do meio + luminárias de grade
for z in (320, 352, 384):
    tube(f"pp_cano_anel_{z}", [(*polar(R - 1.5, TAU * q / 96), z) for q in range(97)], 0.9, M_CANO, C, res=6)
lm = []
for z in (310, 340, 370, 400):
    for i in range(12):
        x, y = polar(R - 0.8, TAU * i / 12 + 0.2)
        lm.append(sphere(f"pp_lum_{z}_{i}", (x, y, z), 0.8, M_LAMPADA, C, sub=1, scale=(1, 1, 0.6)))
join(lm, "pp_luminarias_meio")
# andaimes de madeira encostados na parede (zona do meio)
an_ = []
for i in range(10):
    th = TAU * i / 10 + 0.5
    if not livre(math.degrees(th) % 360, 4): continue
    z0 = rnd.choice((300, 330, 360))
    for dz in range(0, 36, 6):
        o = bx("and", (-6, -0.3, -0.3), (6, 0.3, 0.3), M_MADEIRA)
        o.matrix_world = na_parede(th, R - 4, z0 + dz) @ o.matrix_world; an_.append(o)
    for dx in (-6, 6):
        o = bx("and_p", (dx - 0.3, -0.3, 0), (dx + 0.3, 0.3, 36), M_MADEIRA)
        o.matrix_world = na_parede(th, R - 4, z0) @ o.matrix_world; an_.append(o)
if an_:
    o = join(an_, "pp_andaimes"); uv_caixa(o, 4)

# ---------------- 4. GRADE de ferro, portões e placa da regra ----------------
gr = []
for i in range(48):     # vigas radiais
    th = TAU * i / 48
    o = bx("gv", (-0.35, 0, -1.2), (0.35, R + 1, 0), M_ACO_V)
    o.matrix_world = Matrix.Translation((0, 0, Z_GRADE)) @ Matrix.Rotation(th, 4, "Z") @ o.matrix_world; gr.append(o)
join(gr, "pp_grade_vigas")
for r_ in range(4, int(R) + 1, 4):
    n = max(24, int(r_ * 1.4))
    tube(f"pp_grade_anel_{r_}", [(*polar(r_, TAU * q / n), Z_GRADE - 0.3) for q in range(n + 1)], 0.22 if r_ % 12 else 0.4, M_ACO_V, C, res=4)
cyl("pp_grade_centro", 0, 0, Z_GRADE - 1.6, Z_GRADE + 0.4, 5, mat=M_ACO_V, c=C, seg=32)
for e_i, e in enumerate(ESCADAS):
    # moldura do portão no topo de cada escada (na grade) + portão com pivô na dobradiça
    th = math.radians(e + ARCO_ESC)
    Mf = na_parede(th, R - 10.5, Z_GRADE) @ Matrix.Rotation(math.pi / 2, 4, "Z")
    fr = [bx("pf_e", (-5.2, -0.4, 0), (-4.4, 0.4, 11), M_ACO_V), bx("pf_d", (4.4, -0.4, 0), (5.2, 0.4, 11), M_ACO_V),
          bx("pf_t", (-5.2, -0.4, 10.4), (5.2, 0.4, 11.2), M_ACO_V)]
    for o in fr: o.matrix_world = Mf @ o.matrix_world
    join(fr, f"pp_portao_moldura_{e_i}")
    gp = [bx("pg_b", (0.0, -0.15, 0.3), (8.8, 0.15, 0.7), M_ACO), bx("pg_t", (0.0, -0.15, 9.6), (8.8, 0.15, 10.0), M_ACO),
          bx("pg_m", (0.0, -0.15, 5.0), (8.8, 0.15, 5.3), M_ACO)]
    for b in range(12):
        gp.append(cyl("pg_barra", 0.35 + b * 0.75, 0, 0.3, 10.0, 0.13, mat=M_ACO, c=C, seg=6))
    gp.append(bx("pg_cadeado", (7.9, -0.5, 4.6), (8.6, 0.5, 5.8), M_CANO))
    po = join(gp, f"pp_portao_{e_i}")
    # pivô na dobradiça (x=−4,4 da moldura); 0 = aberto (girado para a parede), −π/2 = fechado
    po.matrix_world = Mf @ Matrix.Translation((-4.4, 0, 0)) @ Matrix.Rotation(math.pi / 2, 4, "Z")
# placa da regra logo abaixo da grade, virada para o centro (θ = 225°)
th = math.radians(225)
Mp = na_parede(th, R - 1.2, Z_GRADE - 22)
pl = [bx("pl_moldura", (-11, -0.8, 0), (11, 0.4, 8.5), M_PLACA)]
for o in pl: o.matrix_world = Mp @ o.matrix_world
join(pl, "pp_placa_regra")
f = bx("pp_placa_regra_face", (-10, -0.95, 0.8), (10, -0.8, 7.7), M_PLACA_FACE)
f.matrix_world = Mp @ f.matrix_world
uv_caixa01(f, "xz")
for k, dx in enumerate((-8, 8)):
    o = tube(f"pp_placa_corrente_{k}", [tuple(Mp @ Vector((dx, -0.2, 8.5))), tuple(Mp @ Vector((dx * 0.6, -0.2, 22)))], 0.15, M_ACO, C, res=3)

# ---------------- câmeras ----------------
CC = coll("CAM_POCO_PLANETA")
def add_cam(name, loc, alvo, fov=60):
    cd = bpy.data.cameras.new(name); cd.lens_unit = "FOV"; cd.sensor_fit = "VERTICAL"; cd.angle = math.radians(fov)
    ob = bpy.data.objects.new(name, cd); CC.objects.link(ob); ob.location = loc
    d = Vector(alvo) - Vector(loc); ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return ob
add_cam("cam_pp_fundo", (*polar(40, 0.9), 40), (*polar(20, 4.0), 560), 72)           # de um andar pobre olhando para cima
add_cam("cam_pp_aereo", (0, 0, 640), (0, 0, 0), 62)                          # do gargalo olhando para baixo
add_cam("cam_pp_andar", (*polar(76, 2.0), 128), (*polar(80, 2.5), 134), 64) # nível do caminho num andar pobre
add_cam("cam_pp_grade", (*polar(60, 3.6), 396), (*polar(30, 0.5), 430), 66) # sob a grade, olhando os ricos
add_cam("cam_pp_escotilha", (*polar(30, 1.0), 600), (0, 0, 652), 60)        # subindo até a escotilha
add_cam("cam_pp_nucleo", (*polar(78, 4.0), 34), (0, 0, -6), 70)              # primeiro andar sobre a lava

fim("Cenarios", "Poço que atravessa o planeta com a cidade nas paredes: núcleo de lava, andares dos pobres (barracos de chapa), zona do meio com canos e andaimes, grade de ferro com 4 portões (z 410), andares dos ricos (sobrados claros) e funil com claraboias e o gargalo da escotilha (z 650).",
    ("cenario", "poco", "buraco", "cidade", "ricos", "pobres", "lava", "escotilha"))
