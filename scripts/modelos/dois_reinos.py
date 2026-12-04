"""DOIS REINOS: vale contínuo cortado ao meio por uma linha reta (x = 0). Lado da NOITE em x < 0, lado do DIA em x > 0
(a luz de cada lado é feita no renderizador; a geometria é contínua). Plantações em retalhos com texturas reais
(trigo, arado, terra rachada pela seca, pasto), sebes, estradas de cascalho, florestas, um castelo e uma vila de cada
lado (dia: taipa ocre + palha; noite: pedra + ardósia com janelas acesas), poço seco na praça do dia, chafariz e lago
do lado da noite, forja do ferreiro, placas da regra nas duas margens da linha, montanha nevada enorme ao centro
fechando o horizonte e cordilheira atrás. A linha tem meio-fio de pedras; os pontos das estátuas ficam marcados por
empties 'estatua_slot_NN'. Frente (câmera aérea) olhando para +Y.
Uso: blender -b --factory-startup --python scripts/rascunho/dois_reinos.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector, Matrix, Euler, noise
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "dois_reinos"
NOME_COLECAO = "CENARIO_DOIS_REINOS"
CATALOGO = "Cenarios"
DESCRICAO = ("Vale dos dois reinos cortado por uma linha reta (noite x<0, dia x>0): plantações em retalhos, sebes, estradas, "
             "florestas, castelo e vila de cada lado, poço seco, lago, forja, placas da regra, montanha nevada central.")
TAGS = ("cenario", "reinos", "medieval", "plantacao", "montanha", "dia", "noite", "fronteira")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
CAMS = coll("CAM_DOIS_REINOS")
rnd = random.Random(42)

# ------------------------------------------------------------------ materiais (todos exportam para glTF)
M_VERDE = mat_foto("dr_pasto", "grass_ground", rough=0.9, tint=(0.78, 0.9, 0.62), normal=0.6)
M_VERDE2 = mat_foto("dr_lavoura_verde", "grass_ground", rough=0.9, tint=(0.52, 0.72, 0.38), normal=0.6)
M_TRIGO = mat_foto("dr_trigo", "withered_grass", rough=0.9, tint=(1.0, 0.86, 0.5), normal=0.6)
M_PALHA = mat_foto("dr_palhada", "withered_grass", rough=0.9, tint=(0.82, 0.66, 0.42), normal=0.6)
M_ARADO = mat_foto("dr_arado", "farm_furrows", rough=0.95, tint=(0.85, 0.72, 0.6), normal=0.9)
M_SOLO = mat_foto("dr_solo", "farm_soil", rough=0.95, tint=(0.9, 0.8, 0.68), normal=0.8)
M_SECA = mat_foto("dr_terra_seca", "mud_cracked_dry_03", rough=0.95, tint=(1.0, 0.86, 0.68), normal=1.0)
M_CAPIM = mat_foto("dr_capim_ralo", "sparse_grass", rough=0.9, tint=(0.85, 0.9, 0.7), normal=0.6)
M_ESTRADA = mat_foto("dr_estrada", "gravel_road", rough=0.95, tint=(0.92, 0.86, 0.76), normal=0.8)
M_CALCADA = mat_foto("dr_calcamento", "cobblestone_floor_04", rough=0.85, tint=(0.92, 0.88, 0.82))
M_MATA = mat_foto("dr_chao_mata", "forest_floor", rough=0.95, tint=(0.7, 0.75, 0.6), normal=0.7)
M_LAMA = mat_foto("dr_lama_seca", "brown_mud_dry", rough=0.95, normal=0.8)
M_SEIXOS = mat_foto("dr_seixos", "river_small_rocks", rough=0.8, normal=0.9)
M_ENCOSTA = mat_foto("dr_encosta", "aerial_grass_rock", rough=0.9, tint=(0.9, 0.95, 0.85), normal=0.8)
M_ROCHA = mat_foto("dr_rocha", "rock_face_03", rough=0.9, tint=(0.82, 0.8, 0.78), normal=1.2)
M_NEVE = mat_foto("dr_neve", "snow_02", rough=0.7, tint=(0.96, 0.98, 1.0), normal=0.7)
M_TAIPA = mat_foto("dr_taipa", "clay_plaster", rough=0.92, tint=(1.0, 0.86, 0.66))
M_TAIPA2 = mat_foto("dr_taipa_clara", "clay_plaster", rough=0.92, tint=(1.0, 0.95, 0.85))
M_PEDRA_CASA = mat_foto("dr_pedra_casa", "stone_wall", rough=0.9, tint=(0.82, 0.84, 0.9))
M_PEDRA_CASA2 = mat_foto("dr_pedra_casa_quente", "stone_wall", rough=0.9, tint=(0.95, 0.88, 0.8))
M_PALHA_TETO = mat_foto("dr_telhado_palha", "thatch_roof_angled", rough=0.95, tint=(1.0, 0.92, 0.75))
M_ARDOSIA = mat_foto("dr_ardosia", "roof_slates_02", rough=0.7, tint=(0.62, 0.68, 0.8))
M_TELHA_VERM = mat_foto("dr_telha_vermelha", "red_slate_roof_tiles_01", rough=0.75)
M_MURALHA = mat_foto("dr_muralha", "castle_wall_slates", rough=0.85, tint=(0.88, 0.86, 0.84))
M_MURALHA_N = mat_foto("dr_muralha_noite", "castle_wall_slates", rough=0.85, tint=(0.78, 0.8, 0.88))
M_CANTARIA = mat_foto("dr_cantaria", "castle_brick_01", rough=0.85, tint=(0.9, 0.88, 0.85))
M_VIGA = mat_foto("dr_viga", "medieval_wood", rough=0.8, tint=(0.55, 0.42, 0.32))
M_TABUA = mat_foto("dr_tabua", "dark_wooden_planks", rough=0.75, tint=(0.78, 0.62, 0.5))
M_TABUA_CLARA = mat_foto("dr_tabua_clara", "wood_planks", rough=0.75, tint=(0.85, 0.72, 0.55))
M_TRONCO = mat_foto("dr_tronco", "bark_brown_01", rough=0.9)
M_FOLHA_D = mat_flat("dr_copa_dia", (0.22, 0.42, 0.08), rough=0.8, spec=0.3)
M_FOLHA_D2 = mat_flat("dr_copa_dia_seca", (0.42, 0.45, 0.12), rough=0.8, spec=0.3)
M_FOLHA_N = mat_flat("dr_copa_noite", (0.07, 0.3, 0.1), rough=0.8, spec=0.3)
M_FOLHA_N2 = mat_flat("dr_copa_noite2", (0.1, 0.36, 0.14), rough=0.8, spec=0.3)
M_SEBE = mat_flat("dr_sebe", (0.12, 0.3, 0.07), rough=0.85, spec=0.3)
M_VIDRO_N = mat_flat("vidro_janela", (0.9, 0.62, 0.3), rough=0.35, emit=(1.0, 0.62, 0.28), emit_str=1.2)
M_VIDRO_D = mat_flat("vidro_janela_dia", (0.08, 0.07, 0.06), rough=0.3)
M_FERRO = mat_flat("dr_ferro", (0.05, 0.05, 0.055), rough=0.45, metal=0.8)
M_AGUA = mat_flat("agua", (0.05, 0.16, 0.24), rough=0.08, spec=0.6)
M_BAND_D = mat_flat("dr_estandarte_dia", (0.86, 0.4, 0.08), rough=0.75)
M_BAND_N = mat_flat("dr_estandarte_noite", (0.06, 0.12, 0.38), rough=0.75)
M_SOL = mat_flat("dr_emblema_sol", (1.0, 0.82, 0.2), rough=0.5)
M_LUA = mat_flat("dr_emblema_lua", (0.9, 0.93, 1.0), rough=0.5)
M_FENO = mat_foto("dr_feno", "withered_grass", rough=0.95, tint=(1.0, 0.85, 0.5), normal=0.7)
M_BRASA = mat_flat("dr_brasa", (1.0, 0.35, 0.05), rough=0.6, emit=(1.0, 0.32, 0.04), emit_str=3.0)
M_LINHA = mat_flat("linha_fronteira", (0.5, 0.49, 0.46), rough=0.85)
M_PLACA = mat_flat("placa_regra_face", (0.85, 0.75, 0.55), rough=0.8)
M_CORDA = mat_flat("dr_corda", (0.6, 0.48, 0.3), rough=0.9)
M_FRUTA = [mat_flat("dr_fruta_verm", (0.75, 0.08, 0.05), rough=0.45), mat_flat("dr_fruta_lar", (0.95, 0.5, 0.05), rough=0.5),
           mat_flat("dr_fruta_ama", (0.95, 0.8, 0.1), rough=0.5), mat_flat("dr_fruta_verde", (0.35, 0.6, 0.1), rough=0.5)]

# ------------------------------------------------------------------ geografia
VD, VN = (175.0, -40.0), (-175.0, -40.0)        # praças das vilas (dia, noite)
CD, CN = (330.0, 300.0), (-330.0, 300.0)        # castelos
ENC = (0.0, -60.0)                               # ponto de encontro na linha (batalha)
LAGO = (-300.0, -260.0, 95.0, 58.0)              # lago da noite (cx, cy, rx, ry)
LAGOA_SECA = (300.0, -260.0, 85.0, 52.0)         # lagoa seca do dia
PEDREIRA = (360.0, 600.0)                         # vaga para o asset velha_pedreira
X0, X1, Y0, Y1 = -1000.0, 1000.0, -800.0, 560.0  # vale
ESTRADAS = [
    [VD, (95, -52), (8, -60)], [VN, (-95, -52), (-8, -60)],
    [VD, (250, 110), (CD[0] - 4, CD[1] - 40)], [VN, (-250, 110), (CN[0] + 4, CN[1] - 40)],
    [VD, (205, -260), (230, -520), (250, -800)], [VN, (-205, -260), (-230, -520), (-250, -800)],
    [(250, 110), (330, 420), (PEDREIRA[0] - 20, PEDREIRA[1] - 50)],
    [(CD[0], CD[1] + 30), (520, 380), (800, 420)], [(CN[0], CN[1] + 30), (-520, 380), (-800, 420)],
]


def f(x, y, esc, seed=0.0, oit=4):
    return noise.fractal(Vector((x * esc + seed, y * esc - seed * 0.6, seed * 0.3)), 0.5, 2.0, oit)


def sst(a, b, v):
    u = min(1.0, max(0.0, (v - a) / (b - a))); return u * u * (3 - 2 * u)


def dist_seg(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def dist_estrada(x, y):
    d = 1e9
    for pl in ESTRADAS:
        for a, b in zip(pl, pl[1:]):
            d = min(d, dist_seg((x, y), a, b))
    return d


def no_lago(x, y, L):
    return ((x - L[0]) / L[2]) ** 2 + ((y - L[1]) / L[3]) ** 2


def montanha(x, y):
    if y < 420:
        return 0.0
    p = Vector((x, y, 0))
    h = 700 * math.exp(-((x / 420) ** 2 + ((y - 1420) / 360) ** 2))                 # pico central (na linha)
    h += 330 * math.exp(-(((x - 700) / 320) ** 2 + ((y - 1300) / 280) ** 2))
    h += 310 * math.exp(-(((x + 720) / 330) ** 2 + ((y - 1320) / 290) ** 2))
    h += 120 * math.exp(-((x / 520) ** 2 + ((y - 980) / 200) ** 2))
    fundo = 330 + 140 * f(x, 0, 0.0022, 21.0) + 90 * (1 - abs(f(x, y, 0.005, 4.0)))
    h = max(h, fundo * sst(1500, 1800, y))
    h += max(0, abs(x) - 1050) * 0.32 * sst(-300, 600, y)                             # morros laterais
    r = 1 - abs(f(x, y, 0.0032, 2.0, 4))
    h += 55 * r ** 2 * min(1, h / 200)
    h += 6 * f(x, y, 0.012, 9.0, 3) * min(1, h / 80)
    return h * sst(460, 820, y + 30 * f(x, y, 0.01, 8.0, 2))


def altura(x, y):
    h = 2.2 * f(x, y, 0.004, 1.0) + 0.9 * f(x, y, 0.015, 3.0)
    for (cx_, cy_) in (CD, CN):
        h += 26 * math.exp(-((x - cx_) ** 2 + (y - cy_) ** 2) / 75 ** 2)
    h += max(0, abs(x) - 780) * 0.32 + max(0, -y - 620) * 0.25
    for (cx_, cy_, r0, r1) in ((VD[0], VD[1], 45, 95), (VN[0], VN[1], 45, 95), (ENC[0], ENC[1], 90, 170)):
        w = sst(r0, r1, math.hypot(x - cx_, y - cy_))
        h = h * w + 0.4 * (1 - w)
    d = no_lago(x, y, LAGO)
    if d < 1.4:
        h -= 4.5 * (1 - sst(0.55, 1.4, d))
    d = no_lago(x, y, LAGOA_SECA)
    if d < 1.4:
        h -= 3.0 * (1 - sst(0.5, 1.4, d))
    return h + montanha(x, y)


def lado(x):
    return "dia" if x > 0 else "noite"


# ------------------------------------------------------------------ retalhos das plantações
ANG = 0.33
TIPOS = {"dia": [(M_TRIGO, 0.3), (M_VERDE2, 0.2), (M_VERDE, 0.14), (M_ARADO, 0.12), (M_PALHA, 0.1), (M_SECA, 0.08), (M_SOLO, 0.06)],
         "noite": [(M_VERDE, 0.28), (M_TRIGO, 0.17), (M_ARADO, 0.17), (M_VERDE2, 0.2), (M_SOLO, 0.1), (M_PALHA, 0.08)]}


def celula(x, y):
    w1 = 7 * f(x, y, 0.008, 31.0, 2); w2 = 7 * f(x, y, 0.008, 47.0, 2)
    u = x * math.cos(ANG) + y * math.sin(ANG) + w1
    v = -x * math.sin(ANG) + y * math.cos(ANG) + w2
    i, j = math.floor(u / 64.0), math.floor(v / 46.0)
    fu, fv = u / 64.0 - i, v / 46.0 - j
    return i, j, min(fu, 1 - fu) * 64.0, min(fv, 1 - fv) * 46.0


def tipo_celula(i, j, ld):
    r = random.Random(i * 7919 + j * 104729 + (1 if ld == "dia" else 2) * 17)
    t = r.random(); acc = 0
    for m, p in TIPOS[ld]:
        acc += p
        if t <= acc:
            return m, r.uniform(0, math.pi)
    return TIPOS[ld][0][0], 0.0


def mata(x, y):
    return f(x, y, 0.0055, 13.0, 3) > 0.32 or (380 < y < 640 and f(x, y, 0.01, 5.0, 2) > -0.05)


def material_chao(x, y):
    """Devolve (material, ângulo do UV) do ponto do vale."""
    ld = lado(x)
    if math.hypot(x - VD[0], y - VD[1]) < 30 or math.hypot(x - VN[0], y - VN[1]) < 30:
        return M_CALCADA, 0.0
    de = dist_estrada(x, y)
    if de < 4.2:
        return M_ESTRADA, 0.0
    if no_lago(x, y, LAGO) < 1.0:
        return M_SEIXOS, 0.0
    if no_lago(x, y, LAGOA_SECA) < 1.0:
        return M_SECA, 0.0
    if no_lago(x, y, LAGOA_SECA) < 1.25 or no_lago(x, y, LAGO) < 1.18:
        return (M_LAMA if ld == "dia" else M_VERDE), 0.0
    d_enc = math.hypot(x - ENC[0], y - ENC[1])
    if d_enc < 120:
        return (M_SECA if (ld == "dia" and d_enc < 45 and f(x, y, 0.04, 2.0, 2) > -0.1) else M_VERDE), 0.0
    if de < 7.5 or math.hypot(x - VD[0], y - VD[1]) < 75 or math.hypot(x - VN[0], y - VN[1]) < 75:
        return (M_CAPIM if ld == "dia" else M_VERDE), 0.0
    if any(math.hypot(x - c[0], y - c[1]) < 85 for c in (CD, CN)):
        return M_VERDE if ld == "noite" else M_CAPIM, 0.0
    if y > 380 or abs(x) > 820:
        return M_MATA if mata(x, y) else (M_CAPIM if ld == "dia" else M_VERDE), 0.0
    if mata(x, y):
        return M_MATA, 0.0
    i, j, bu, bv = celula(x, y)
    if min(bu, bv) < 1.6:
        return (M_CAPIM if ld == "dia" else M_VERDE), 0.0
    return tipo_celula(i, j, ld)


def terreno():
    mats = [M_VERDE, M_VERDE2, M_TRIGO, M_PALHA, M_ARADO, M_SOLO, M_SECA, M_CAPIM, M_ESTRADA, M_CALCADA, M_MATA,
            M_LAMA, M_SEIXOS]
    idx = {m.name: k for k, m in enumerate(mats)}
    S = 5.0
    nx, ny = int((X1 - X0) / S), int((Y1 - Y0) / S)
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UVMap")
    vs = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            x = X0 + i * S; y = Y0 + j * S
            vs[i, j] = bm.verts.new((x, y, altura(x, y)))
    for i in range(nx):
        for j in range(ny):
            fc = bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
            cxp, cyp = X0 + (i + 0.5) * S, Y0 + (j + 0.5) * S
            m, a = material_chao(cxp, cyp)
            fc.material_index = idx[m.name]
            tam = 9.0 if m in (M_ESTRADA, M_CALCADA) else 14.0
            ca, sa = math.cos(a), math.sin(a)
            for lp in fc.loops:
                co = lp.vert.co
                lp[uvl].uv = ((co.x * ca + co.y * sa) / tam, (-co.x * sa + co.y * ca) / tam)
    ob = mesh_obj("terreno_vale", bm, mats, C, smooth=True)
    return ob


def _malha_montanha(nome, xs0, xs1, ys0, ys1, nx, ny, buraco=None):
    dz = -1.5 if buraco else -0.35
    mats = [M_ENCOSTA, M_ROCHA, M_NEVE, M_MATA, M_VERDE]
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
    vs = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            x = xs0 + (xs1 - xs0) * i / nx; y = ys0 + (ys1 - ys0) * j / ny
            vs[i, j] = bm.verts.new((x, y, altura(x, y) + dz))
    for i in range(nx):
        for j in range(ny):
            q = (vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1])
            if buraco:
                cxp = sum(v.co.x for v in q) / 4; cyp = sum(v.co.y for v in q) / 4
                if buraco[0] < cxp < buraco[1] and buraco[2] < cyp < buraco[3]:
                    continue
            bm.faces.new(q)
    bm.normal_update()
    for fc in bm.faces:
        c = fc.calc_center_median(); nz = fc.normal.z
        lim = 370 + 40 * f(c.x, c.y, 0.0035, 3.0, 2)
        if c.z > lim and (nz > 0.22 or c.z > lim + 60):
            fc.material_index = 2
        elif nz < 0.78 or c.z > 250 + 50 * f(c.x, c.y, 0.008, 6.0, 3):
            fc.material_index = 1
        elif c.z < 90 and mata(c.x, c.y):
            fc.material_index = 3
        elif c.z < 45:
            fc.material_index = 4
        else:
            fc.material_index = 0
        tam = 38.0 if fc.material_index in (0, 1, 2) else 14.0
        ax = max(range(3), key=lambda k: abs(fc.normal[k]))
        a_, b_ = [(1, 2), (0, 2), (0, 1)][ax]
        for lp in fc.loops:
            co = lp.vert.co
            lp[uvl].uv = (co[a_] / tam, co[b_] / tam)
    return mesh_obj(nome, bm, mats, C, smooth=True)


def terreno_montanha():
    _malha_montanha("montanha", -1300.0, 1300.0, 500.0, 2000.0, 433, 250)
    _malha_montanha("montanha_fundo", -3200.0, 3200.0, 500.0, 2600.0, 200, 70, buraco=(-1250, 1250, 500, 1950))


# ------------------------------------------------------------------ utilitários de construção
def cx(name, mn, mx, mat, bev=0.06, uv=4.0, c=None):
    o = box(name, mn, mx, mat, c or C, bev=bev, seg=2)
    uv_caixa(o, uv)
    return o


def juntar(objs, nome):
    objs = [o for o in objs if o]
    for o in objs:
        for md in list(o.modifiers):
            with bpy.context.temp_override(object=o, active_object=o):
                bpy.ops.object.modifier_apply(modifier=md.name)
    return join(objs, nome)


def pousar(ob, x, y, rot=0.0, dz=0.0):
    ob.rotation_euler = (0, 0, rot)
    ob.location = (x, y, altura(x, y) + dz)
    return ob


def cone(name, x, y, z0, h, r, mat, seg=24):
    o = cyl(name, x, y, z0, z0 + h, r, 0.02, mat, C, seg=seg)
    uv_caixa(o, 5)
    return o


# ------------------------------------------------------------------ casas
def casa(idx, x, y, rot, larg, prof, andares, ld):
    H1 = 8.4
    h = H1 * andares
    hx, hy = larg / 2, prof / 2
    dia = ld == "dia"
    parede = rnd.choice((M_TAIPA, M_TAIPA2, M_TAIPA)) if dia else rnd.choice((M_PEDRA_CASA, M_PEDRA_CASA2, M_PEDRA_CASA))
    vidro = M_VIDRO_D if dia else M_VIDRO_N
    P = [cx(f"c{idx}_corpo", (-hx, -hy, -3.0), (hx, hy, h), parede, bev=0.05, uv=8)]
    P.append(cx(f"c{idx}_base", (-hx - 0.3, -hy - 0.3, -3.0), (hx + 0.3, hy + 0.3, 1.3), M_CANTARIA, bev=0.1, uv=4))
    if dia:   # enxaimel aparente só na taipa
        vig = []
        e = 0.32
        for face_y, s in ((-hy, -1), (hy, 1)):
            y0_, y1_ = sorted((face_y, face_y + s * e))
            for k in range(andares + 1):
                z = min(k * H1, h - 0.4) if k else 1.3
                vig.append(((-hx - 0.1, y0_, z), (hx + 0.1, y1_, z + 0.42)))
            for xx in (-hx, hx):
                vig.append(((xx - 0.28, y0_, 1.3), (xx + 0.28, y1_, h)))
        for face_x, s in ((-hx, -1), (hx, 1)):
            x0_, x1_ = sorted((face_x, face_x + s * e))
            for k in range(andares + 1):
                z = min(k * H1, h - 0.4) if k else 1.3
                vig.append(((x0_, -hy - 0.1, z), (x1_, hy + 0.1, z + 0.42)))
        o = boxes(f"c{idx}_vigas", vig, M_VIGA, C); uv_caixa(o, 3); P.append(o)
    else:     # pedra: cunhais de cantaria nas quinas
        cun = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                k = 0
                while 1.3 + k * 1.6 + 1.5 < h:
                    z = 1.3 + k * 1.6
                    if k % 2:   # bloco comprido na face da frente/fundo
                        xa, xb = sorted((sx * hx - sx * 1.7, sx * hx + sx * 0.25)); ya, yb = sorted((sy * hy - sy * 0.9, sy * hy + sy * 0.25))
                    else:       # bloco comprido na face lateral
                        xa, xb = sorted((sx * hx - sx * 0.9, sx * hx + sx * 0.25)); ya, yb = sorted((sy * hy - sy * 1.7, sy * hy + sy * 0.25))
                    cun.append(((xa, ya, z), (xb, yb, z + 1.5)))
                    k += 1
        o = boxes(f"c{idx}_cunhais", cun, M_CANTARIA, C); uv_caixa(o, 3); P.append(o)
    # porta + batente + degrau
    P.append(cx(f"c{idx}_porta", (-1.8, -hy - 0.35, 1.3), (1.8, -hy + 0.1, 7.6), M_TABUA, bev=0.05, uv=4))
    P.append(cx(f"c{idx}_batente", (-2.3, -hy - 0.5, 1.3), (2.3, -hy - 0.05, 8.2), M_VIGA, bev=0.05, uv=3))
    P[-2].location.y -= 0.05
    P.append(cx(f"c{idx}_ferragem", (-1.5, -hy - 0.55, 4.0), (1.5, -hy - 0.38, 4.3), M_FERRO, bev=0.0))
    P.append(cx(f"c{idx}_degrau", (-2.8, -hy - 2.0, -1.0), (2.8, -hy - 0.2, 0.8), M_CANTARIA, bev=0.12, uv=4))
    # janelas com venezianas
    jan = []
    for k in range(andares):
        z0 = k * H1 + (3.4 if k == 0 else 1.9)
        for xx in ([-hx * 0.6, hx * 0.6] if larg > 11 else [-hx * 0.55]):
            if k == 0 and abs(xx) < 3.4:
                continue
            jan.append((xx, -hy, z0, 0))
        jan.append((hx, 0.0, z0, 90)); jan.append((-hx, 0.0, z0, -90)); jan.append((0.0, hy, z0, 180))
    for jn, (xx, yy, z0, ang) in enumerate(jan):
        w, hj = 2.4, 3.1
        grp = [cx(f"j{idx}_{jn}_v", (-w / 2, -0.12, 0), (w / 2, 0.05, hj), vidro, bev=0.0),
               cx(f"j{idx}_{jn}_m", (-w / 2 - 0.35, -0.45, -0.35), (w / 2 + 0.35, -0.1, 0.0), M_VIGA, bev=0.04, uv=3),
               cx(f"j{idx}_{jn}_vg", (-w / 2 - 0.35, -0.45, hj), (w / 2 + 0.35, -0.1, hj + 0.4), M_VIGA, bev=0.04, uv=3),
               cx(f"j{idx}_{jn}_cv", (-0.11, -0.25, 0), (0.11, -0.1, hj), M_VIGA, bev=0.0, uv=3),
               cx(f"j{idx}_{jn}_ch", (-w / 2, -0.25, hj * 0.55 - 0.11), (w / 2, -0.1, hj * 0.55 + 0.11), M_VIGA, bev=0.0, uv=3)]
        ven = M_TABUA_CLARA if dia else M_TABUA
        for s in (-1, 1):
            grp.append(cx(f"j{idx}_{jn}_ve", (s * (w / 2 + 0.4), -0.42, 0), (s * (w / 2 + 0.4 + w / 2), -0.18, hj), ven, bev=0.04, uv=2.5))
        if dia and rnd.random() < 0.5:   # floreira de madeira
            grp.append(cx(f"j{idx}_{jn}_fl", (-w / 2, -1.0, -0.9), (w / 2, -0.15, -0.3), M_TABUA_CLARA, bev=0.05, uv=2))
        gj = juntar(grp, f"c{idx}_jan{jn}")
        a = math.radians(ang)
        gj.rotation_euler = (0, 0, a); gj.location = (xx, yy, z0)
        P.append(gj)
    # telhado
    alt = prof * (0.62 if dia else 0.48)
    if dia:
        tel = telhado_duas_aguas(f"c{idx}_telhado", -hx, hx, -hy, hy, h, alt, 1.9, M_PALHA_TETO, C, esp=1.1)
        uv_caixa(tel, 5); bevel(tel, 0.45, 3, harden=False); P.append(tel)
        cum = cx(f"c{idx}_cumeeira", (-hx - 1.9, -0.9, h + alt + 0.6), (hx + 1.9, 0.9, h + alt + 1.6), M_PALHA_TETO, bev=0.4, uv=4)
        P.append(cum)
    else:
        tel = telhado_duas_aguas(f"c{idx}_telhado", -hx, hx, -hy, hy, h, alt, 1.5, M_ARDOSIA, C, esp=0.5)
        uv_caixa(tel, 6); P.append(tel)
        P.append(cx(f"c{idx}_cumeeira", (-hx - 1.5, -0.45, h + alt + 0.25), (hx + 1.5, 0.45, h + alt + 0.85), M_FERRO, bev=0.1, uv=3))
    for xs in (-hx, hx):
        pts = [(-hy, h), (hy, h), (0, h + alt)]
        emp = poly_prism(f"c{idx}_empena", pts, xs - 0.05 if xs < 0 else xs - 0.3, xs + 0.3 if xs < 0 else xs + 0.05, parede, C, axis="X")
        uv_caixa(emp, 8); P.append(emp)
    # chaminé
    cxp = hx * 0.45 * (1 if idx % 2 else -1)
    P.append(cx(f"c{idx}_cham", (cxp - 1.2, 0.6, h), (cxp + 1.2, 3.0, h + alt + 3.6), M_CANTARIA, bev=0.05, uv=4))
    P.append(cx(f"c{idx}_cham_t", (cxp - 1.45, 0.35, h + alt + 3.6), (cxp + 1.45, 3.25, h + alt + 4.1), M_CANTARIA, bev=0.05, uv=4))
    # detalhes de quintal
    if dia:
        for k in range(rnd.randint(1, 3)):
            P.append(cyl(f"c{idx}_barril{k}", hx + 1.6, -hy + 2 + k * 2.4, 0, 2.6, 0.95, 1.05, M_TABUA, C, seg=14))
        if rnd.random() < 0.6:
            cs = cx(f"c{idx}_caixa", (-hx - 3.2, hy - 4, 0), (-hx - 0.6, hy - 1.4, 2.0), M_TABUA_CLARA, bev=0.08, uv=2)
            P.append(cs)
            for q in range(6):
                P.append(sphere(f"c{idx}_fr{q}", (-hx - 2.6 + (q % 3) * 0.8, hy - 3.4 + (q // 3) * 1.1, 2.25), 0.42, rnd.choice(M_FRUTA), C, sub=2))
    else:
        for k in range(rnd.randint(1, 2)):
            P.append(cyl(f"c{idx}_barril{k}", hx + 1.6, -hy + 2 + k * 2.4, 0, 2.6, 0.95, 1.05, M_TABUA, C, seg=14))
            P.append(cyl(f"c{idx}_barril_agua{k}", hx + 1.6, -hy + 2 + k * 2.4, 2.4, 2.62, 0.82, 0.82, M_AGUA, C, seg=14))
    ob = juntar(P, f"casa_{ld}_{idx}")
    return pousar(ob, x, y, rot, -0.2)


def vila(ld, centro):
    cxv, cyv = centro
    s = 1 if ld == "dia" else -1
    n = 0
    # anel em volta da praça (frente para o centro)
    for k in range(9):
        a = math.tau * k / 9 + 0.2
        r = rnd.uniform(44, 50)
        x, y = cxv + r * math.cos(a), cyv + r * math.sin(a)
        if dist_estrada(x, y) < 11:
            continue
        ang = math.atan2(cyv - y, cxv - x)
        casa(n, x, y, ang + math.pi / 2, rnd.uniform(13, 17), rnd.uniform(10, 12), rnd.choice((1, 2, 2)), ld); n += 1
    # casas ao longo das estradas que saem da vila
    for pl in ESTRADAS:
        if pl[0] != centro:
            continue
        for a_, b_ in zip(pl, pl[1:2]):
            L = math.hypot(b_[0] - a_[0], b_[1] - a_[1])
            ux, uy = (b_[0] - a_[0]) / L, (b_[1] - a_[1]) / L
            t = 62
            while t < min(L, 165):
                for lado_ in (-1, 1):
                    if rnd.random() < 0.18:
                        continue
                    x = a_[0] + ux * t - uy * lado_ * rnd.uniform(15, 18)
                    y = a_[1] + uy * t + ux * lado_ * rnd.uniform(15, 18)
                    if abs(x) < 40:
                        continue
                    rot = math.atan2(uy, ux) + (math.pi if lado_ > 0 else 0)
                    casa(n, x, y, rot, rnd.uniform(11, 15), rnd.uniform(9.5, 11.5), rnd.choice((1, 1, 2)), ld); n += 1
                t += rnd.uniform(19, 25)
    return n


# ------------------------------------------------------------------ poço seco, chafariz, forja
def poco_seco(x, y):
    P = []
    seg = 18
    for k in range(seg):                         # anel de pedras talhadas
        a = math.tau * k / seg
        for camada in range(4):
            aa = a + (math.pi / seg if camada % 2 else 0)
            o = cx(f"poco_p{k}_{camada}", (-0.85, -0.55, 0), (0.85, 0.55, 0.95), M_CANTARIA, bev=0.12, uv=2)
            o.rotation_euler = (0, 0, aa + math.pi / 2)
            o.location = (3.0 * math.cos(aa), 3.0 * math.sin(aa), camada * 0.98)
            P.append(o)
    P.append(cyl("poco_borda", 0, 0, 3.9, 4.3, 3.65, 3.65, M_CANTARIA, C, seg=36))
    P.append(cyl("poco_fundo_seco", 0, 0, -0.6, 0.2, 2.5, 2.5, M_SECA, C, seg=24))
    for s in (-1, 1):                            # colunas, travessa e telhadinho
        P.append(cx(f"poco_col{s}", (s * 3.3 - 0.35, -0.35, 3.9), (s * 3.3 + 0.35, 0.35, 10.6), M_VIGA, bev=0.06, uv=3))
        P.append(cx(f"poco_mao{s}", (s * 3.3 - 0.9, -0.2, 3.9), (s * 3.3 + 0.9, 0.2, 4.5), M_VIGA, bev=0.05, uv=3))
    P.append(cyl("poco_rolo", 0, 0, 0, 1, 0.38, 0.38, M_VIGA, C, seg=14))
    P[-1].rotation_euler = (0, math.pi / 2, 0); P[-1].scale = (1, 1, 6.4); P[-1].location = (-3.2, 0, 8.7)
    P.append(cx("poco_manivela", (3.6, -0.1, 8.5), (3.8, 0.1, 9.9), M_FERRO, bev=0.0))
    P.append(cx("poco_manivela2", (3.6, -0.1, 9.75), (4.6, 0.1, 9.95), M_FERRO, bev=0.0))
    tel = telhado_duas_aguas("poco_telhado", -4.2, 4.2, -2.6, 2.6, 10.6, 2.4, 0.6, M_PALHA_TETO, C, esp=0.6)
    uv_caixa(tel, 4); P.append(tel)
    P.append(tube("poco_corda", [(0, 0, 8.6), (0.05, 0, 6.5), (0, 0.02, 4.9)], 0.07, M_CORDA, C))
    P.append(cyl("poco_balde", 0, 0, 3.7, 4.9, 0.55, 0.7, M_TABUA, C, seg=14))     # balde vazio pendurado
    P.append(cyl("poco_balde_aro", 0, 0, 4.75, 4.9, 0.73, 0.73, M_FERRO, C, seg=14))
    o = juntar(P, "poco_seco")
    return pousar(o, x, y, 0.3, -0.3)


def chafariz(x, y):
    P = [cyl("chaf_bacia", 0, 0, 0, 1.6, 7.0, 7.0, M_CANTARIA, C, seg=40),
         cyl("chaf_agua", 0, 0, 1.4, 1.5, 6.3, 6.3, M_AGUA, C, seg=40),
         cyl("chaf_coluna", 0, 0, 1.4, 6.5, 0.9, 0.7, M_CANTARIA, C, seg=20),
         cyl("chaf_prato", 0, 0, 6.2, 6.9, 2.6, 2.9, M_CANTARIA, C, seg=28),
         cyl("chaf_agua2", 0, 0, 6.85, 6.9, 2.5, 2.5, M_AGUA, C, seg=28),
         cyl("chaf_topo", 0, 0, 6.9, 8.6, 0.45, 0.3, M_CANTARIA, C, seg=16),
         sphere("chaf_lua", (0, 0, 9.1), 0.7, M_LUA, C, sub=2)]
    for k in range(10):
        a = math.tau * k / 10
        P.append(cx(f"chaf_borda{k}", (-2.0, -0.45, 1.5), (2.0, 0.45, 2.1), M_CANTARIA, bev=0.1, uv=2))
        P[-1].rotation_euler = (0, 0, a + math.pi / 2); P[-1].location = (6.8 * math.cos(a), 6.8 * math.sin(a), 0)
    o = juntar(P, "chafariz_noite")
    return pousar(o, x, y, 0.0, -0.3)


def forja(x, y, rot):
    P = [cx("forja_piso", (-9, -7, -1.5), (9, 7, 0.4), M_CANTARIA, bev=0.1, uv=4)]
    for sx in (-8.3, 8.3):                       # pilares de madeira (frente aberta)
        for sy in (-6.3, 6.3):
            P.append(cx(f"forja_pilar{sx}{sy}", (sx - 0.5, sy - 0.5, 0.4), (sx + 0.5, sy + 0.5, 10.5), M_VIGA, bev=0.06, uv=3))
    P.append(cx("forja_fundo", (-9, 5.6, 0.4), (9, 7, 10.5), M_PEDRA_CASA2, bev=0.05, uv=6))
    tel = telhado_duas_aguas("forja_telhado", -9, 9, -7, 7, 10.5, 4.5, 1.6, M_TELHA_VERM, C, esp=0.5)
    uv_caixa(tel, 5); P.append(tel)
    P.append(cx("forja_lareira", (-7.5, 2.0, 0.4), (-1.5, 5.6, 4.2), M_CANTARIA, bev=0.1, uv=3))
    P.append(cx("forja_brasas", (-6.8, 2.6, 4.2), (-2.2, 5.0, 4.6), M_BRASA, bev=0.05))
    P.append(cx("forja_chamine", (-6.2, 3.0, 4.2), (-2.8, 6.4, 20.5), M_CANTARIA, bev=0.08, uv=4))
    P.append(cx("forja_chamine_topo", (-6.6, 2.6, 20.5), (-2.4, 6.8, 21.2), M_CANTARIA, bev=0.05, uv=3))
    # bigorna de ferro sobre cepo
    P.append(cyl("forja_cepo", 2.5, 0, 0.4, 2.6, 1.0, 1.1, M_TRONCO, C, seg=14))
    P.append(cx("forja_bigorna_base", (1.8, -0.5, 2.6), (3.2, 0.5, 3.3), M_FERRO, bev=0.08))
    P.append(cx("forja_bigorna_topo", (1.2, -0.65, 3.3), (3.6, 0.65, 4.0), M_FERRO, bev=0.1))
    P.append(cyl("forja_bigorna_bico", 0.6, 0, 0, 1.4, 0.55, 0.05, M_FERRO, C, seg=12))
    P[-1].rotation_euler = (0, -math.pi / 2, 0); P[-1].location = (1.25, 0, 3.65)
    # barris e um tonel cheio de forquilhas de estilingue (à venda)
    for k, (bx, by) in enumerate(((6.2, 3.8), (6.2, 1.2), (4.0, 4.4))):
        P.append(cyl(f"forja_barril{k}", bx, by, 0.4, 3.2, 1.05, 1.15, M_TABUA, C, seg=16))
        P.append(cyl(f"forja_barril{k}_aro", bx, by, 2.4, 2.6, 1.17, 1.17, M_FERRO, C, seg=16))
    for k in range(14):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0, 0.7)
        bx, by = 6.2 + rr * math.cos(a), 3.8 + rr * math.sin(a)
        P.append(tube(f"forja_forq{k}", [(bx, by, 2.6), (bx + 0.1, by, 4.0), (bx - 0.35, by, 4.8)], 0.09, M_TABUA_CLARA, C))
        P.append(tube(f"forja_forq{k}b", [(bx + 0.1, by, 4.0), (bx + 0.5, by + 0.05, 4.8)], 0.09, M_TABUA_CLARA, C))
    P.append(cx("forja_placa", (-3, -7.4, 9.6), (3, -7.1, 11.6), M_TABUA, bev=0.08, uv=2))
    o = juntar(P, "forja_ferreiro")
    return pousar(o, x, y, rot, -0.3)


# ------------------------------------------------------------------ castelos
def castelo(nome, xc, yc, rot, ld):
    dia = ld == "dia"
    MW = M_MURALHA if dia else M_MURALHA_N
    TETO = M_TELHA_VERM if dia else M_ARDOSIA
    BAND = M_BAND_D if dia else M_BAND_N
    EMB = M_SOL if dia else M_LUA
    HX, HY, HM = 40.0, 34.0, 20.0
    P = [cx(f"{nome}_patio", (-HX, -HY, -14), (HX, HY, 0.2), M_CANTARIA, bev=0.3, uv=10)]
    for (x0, y0, x1, y1) in ((-HX, -HY, HX, -HY), (HX, -HY, HX, HY), (HX, HY, -HX, HY), (-HX, HY, -HX, -HY)):
        L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
        mxp, myp = (x0 + x1) / 2, (y0 + y1) / 2
        m = cx(f"{nome}_muro", (-L / 2, -2.4, -14), (L / 2, 2.4, HM), MW, bev=0.1, uv=6)
        m.rotation_euler = (0, 0, math.atan2(uy, ux)); m.location = (mxp, myp, 0); P.append(m)
        n = int(L / 4.2)
        for k in range(0, n, 2):
            t = (k + 0.5) / n - 0.5
            a_ = cx(f"{nome}_ameia", (-L / n / 2, -2.4, HM), (L / n / 2, 2.4, HM + 3.4), MW, bev=0.08, uv=6)
            a_.rotation_euler = (0, 0, math.atan2(uy, ux)); a_.location = (mxp + ux * t * L, myp + uy * t * L, 0); P.append(a_)
    # portão em arco na frente (-Y)
    P.append(cx(f"{nome}_portao_pilar_e", (-9, -HY - 4, -2), (-5, -HY + 3, HM + 8), MW, bev=0.1, uv=6))
    P.append(cx(f"{nome}_portao_pilar_d", (5, -HY - 4, -2), (9, -HY + 3, HM + 8), MW, bev=0.1, uv=6))
    P.append(cx(f"{nome}_portao_verga", (-5, -HY - 4, 13), (5, -HY + 3, HM + 8), MW, bev=0.1, uv=6))
    P.append(cx(f"{nome}_porta", (-5, -HY - 2.6, 0), (5, -HY - 1.8, 13), M_TABUA, bev=0.08, uv=4))
    for k in range(5):
        P.append(cx(f"{nome}_porta_ferro{k}", (-5, -HY - 2.75, 1.5 + k * 2.6), (5, -HY - 2.55, 1.8 + k * 2.6), M_FERRO, bev=0.0))
    # torres
    for (tx, ty) in ((-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)):
        r = 8.0; h = 34
        P.append(cyl(f"{nome}_torre", tx, ty, -14, h, r, r, MW, C, seg=32))
        P.append(cyl(f"{nome}_torre_coroa", tx, ty, h, h + 2.4, r + 1.2, r + 1.2, MW, C, seg=32))
        P.append(cone(f"{nome}_torre_teto", tx, ty, h + 2.4, r * 2.7, r + 1.7, TETO, seg=32))
        P.append(cyl(f"{nome}_torre_mastro", tx, ty, h + 2.4 + r * 2.6, h + 2.4 + r * 2.6 + 8, 0.18, 0.18, M_FERRO, C, seg=6))
        fl = cx(f"{nome}_torre_flamula", (0, -0.08, 0), (5.5, 0.08, 3.2), BAND, bev=0.0)
        fl.location = (tx, ty, h + 2.4 + r * 2.6 + 4.6); P.append(fl)
        for k in range(4):                        # seteiras
            a = math.tau * k / 4 + math.pi / 4
            s_ = cx(f"{nome}_seteira", (-0.35, -0.4, 0), (0.35, 0.4, 3.0), M_VIDRO_D, bev=0.0)
            s_.rotation_euler = (0, 0, a); s_.location = (tx + (r - 0.25) * math.cos(a), ty + (r - 0.25) * math.sin(a), 18); P.append(s_)
    # torre de menagem
    P.append(cx(f"{nome}_menagem", (-14, -4, 0), (14, 22, 46), MW, bev=0.12, uv=6))
    tel = telhado_duas_aguas(f"{nome}_menagem_teto", -14, 14, -4, 22, 46, 13, 1.4, TETO, C, esp=0.8); uv_caixa(tel, 6); P.append(tel)
    for xs in (-14, 14):
        emp = poly_prism(f"{nome}_menagem_empena", [(-4, 46), (22, 46), (9, 59)], xs - 0.05 if xs < 0 else xs - 0.3,
                         xs + 0.3 if xs < 0 else xs + 0.05, MW, C, axis="X"); uv_caixa(emp, 6); P.append(emp)
    jan_mat = M_VIDRO_D if dia else M_VIDRO_N
    for k in range(3):
        for j in range(3):
            P.append(cx(f"{nome}_menagem_jan", (-9 + k * 9 - 1.2, -4.4, 14 + j * 10), (-9 + k * 9 + 1.2, -3.9, 18.5 + j * 10), jan_mat, bev=0.0))
    # estandartes grandes na frente da menagem, com emblema
    for xs in (-8.5, 8.5):
        P.append(cx(f"{nome}_estandarte", (xs - 2.6, -4.5, 16), (xs + 2.6, -4.2, 36), BAND, bev=0.0))
        if dia:
            em = cyl(f"{nome}_emblema", xs, -4.6, 0, 0.2, 1.8, 1.8, EMB, C, seg=24)
            em.rotation_euler = (math.pi / 2, 0, 0); em.location = (xs, -4.5, 29)
            P.append(em)
            for k in range(8):
                ra = cx(f"{nome}_raio", (-0.2, -0.1, 2.0), (0.2, 0.1, 3.0), EMB, bev=0.0)
                ra.rotation_euler = (math.pi / 2, math.tau * k / 8, 0); ra.location = (xs, -4.7, 29); P.append(ra)
        else:
            bmc = bmesh.new()                      # crescente = disco menos disco deslocado (perfil 2D extrudado)
            pts = []
            for k in range(25):
                a = -math.pi * 0.8 + 1.6 * math.pi * k / 24
                pts.append((2.0 * math.cos(a), 2.0 * math.sin(a)))
            for k in range(24, -1, -1):
                a = -math.pi * 0.62 + 1.24 * math.pi * k / 24
                pts.append((0.9 + 1.55 * math.cos(a), 1.55 * math.sin(a)))
            vs_ = [bmc.verts.new((p[0], 0, p[1])) for p in pts]
            fc = bmc.faces.new(vs_)
            bmesh.ops.extrude_face_region(bmc, geom=[fc])
            for v in bmc.verts:
                if abs(v.co.y) < 1e-6 and v not in vs_:
                    pass
            bmesh.ops.translate(bmc, vec=(0, -0.15, 0), verts=[v for v in bmc.verts if v not in vs_])
            lu = mesh_obj(f"{nome}_emblema", bmc, EMB, C)
            lu.location = (xs - 0.4, -4.55, 29); P.append(lu)
    o = juntar(P, nome)
    o.rotation_euler = (0, 0, rot)
    o.location = (xc, yc, altura(xc, yc) - 0.5)
    return o


# ------------------------------------------------------------------ árvores e sebes (malhas juntas por grupo)
def _arvore_bm(seed, h, rad, folha_idx, sub=1):
    r = random.Random(seed)
    bm = bmesh.new()
    t = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=rad * 0.12, radius2=rad * 0.07, depth=h + 2)
    for v in t["verts"]:
        v.co.z += (h + 2) / 2
    for fc in bm.faces:
        fc.material_index = 0
    partes = [(0, 0, h + rad * 0.6, rad * 0.62)]
    for i in range(7):
        a = r.uniform(0, math.tau); el = r.uniform(-0.3, 1.0)
        d = math.cos(el) * rad * 0.75
        partes.append((math.cos(a) * d, math.sin(a) * d, h + rad * 0.6 + math.sin(el) * rad * 0.55, r.uniform(0.32, 0.44) * rad))
    for (x, y, z, rr) in partes:
        g2 = bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=rr)
        for v in g2["verts"]:
            n = v.co.normalized()
            v.co = Vector((v.co.x + x, v.co.y + y, v.co.z * 0.88 + z)) + n * noise.noise(v.co * 0.5 + Vector((seed, 0, 0))) * rr * 0.12
        for fc in {fc for v in g2["verts"] for fc in v.link_faces}:
            fc.material_index = folha_idx
    return bm


def floresta(nome, pontos, mats_folha):
    """pontos: lista de (x, y, escala, rot, variante). Gera uma malha só com troncos (mat 0) e copas."""
    mats = [M_TRONCO] + mats_folha
    modelos = []
    for v in range(12):
        bm = _arvore_bm(100 + v % 6, 7 + (v % 6) * 0.6, 5.5 + (v % 6) * 0.5, 1 + v % len(mats_folha), sub=2 if v < 6 else 1)
        me = bpy.data.meshes.new(f"_arv{v}"); bm.to_mesh(me); bm.free(); modelos.append(me)
    big = bmesh.new()
    for (x, y, s, rot, var) in pontos:
        perto = abs(x) < 380 and y < 300
        me = modelos[(var % 6) + (0 if perto else 6)].copy()
        me.transform(Matrix.Translation((x, y, altura(x, y) - 0.4)) @ Matrix.Rotation(rot, 4, "Z") @ Matrix.Scale(s, 4))
        big.from_mesh(me); bpy.data.meshes.remove(me)
    for me in modelos:
        bpy.data.meshes.remove(me)
    ob = mesh_obj(nome, big, mats, C, smooth=True)
    uv_caixa(ob, 3)
    return ob


def pontos_arvores():
    dia, noite = [], []
    # florestas (ruído) no vale e no pé da montanha
    k = 0
    for i in range(-95, 96):
        for j in range(-78, 64):
            x = i * 10.5 + rnd.uniform(-4, 4); y = j * 10.5 + rnd.uniform(-4, 4)
            if not mata(x, y) or abs(x) < 6 or dist_estrada(x, y) < 9:
                continue
            if no_lago(x, y, LAGO) < 1.3 or no_lago(x, y, LAGOA_SECA) < 1.3 or math.hypot(x - ENC[0], y - ENC[1]) < 130:
                continue
            if math.hypot(x - VD[0], y - VD[1]) < 90 or math.hypot(x - VN[0], y - VN[1]) < 90:
                continue
            if any(math.hypot(x - c[0], y - c[1]) < 70 for c in (CD, CN)):
                continue
            far = abs(x) > 650 or y > 420
            if far and rnd.random() < 0.45:
                continue
            p = (x, y, rnd.uniform(0.75, 1.25), rnd.uniform(0, 6.28), rnd.randint(0, 5))
            (dia if x > 0 else noite).append(p)
    # árvores soltas nas bordas dos campos e nas vilas
    for _ in range(260):
        x = rnd.uniform(-760, 760); y = rnd.uniform(-700, 380)
        if abs(x) < 8 or dist_estrada(x, y) < 8 or math.hypot(x - ENC[0], y - ENC[1]) < 100:
            continue
        if no_lago(x, y, LAGO) < 1.25 or no_lago(x, y, LAGOA_SECA) < 1.2:
            continue
        i, j, bu, bv = celula(x, y)
        if min(bu, bv) > 4 and math.hypot(x - VD[0], y - VD[1]) > 60 and math.hypot(x - VN[0], y - VN[1]) > 60:
            continue
        if math.hypot(x - VD[0], y - VD[1]) < 36 or math.hypot(x - VN[0], y - VN[1]) < 36:
            continue
        p = (x, y, rnd.uniform(0.9, 1.4), rnd.uniform(0, 6.28), rnd.randint(0, 5))
        (dia if x > 0 else noite).append(p)
    return dia, noite


def sebes():
    """Fileiras de arbustos em parte das divisas entre os retalhos (região central do vale)."""
    bm = bmesh.new()
    vistos = set()
    for x in range(-640, 641, 6):
        for y in range(-680, 360, 6):
            i, j, bu, bv = celula(x, y)
            if min(bu, bv) > 3.2:
                continue
            borda = (i, j, bu < bv)
            r = random.Random(i * 31 + j * 97 + (7 if bu < bv else 3))
            if r.random() > 0.3:
                continue
            if abs(x) < 6 or dist_estrada(x, y) < 8 or mata(x, y) or math.hypot(x - ENC[0], y - ENC[1]) < 125:
                continue
            if math.hypot(x - VD[0], y - VD[1]) < 70 or math.hypot(x - VN[0], y - VN[1]) < 70:
                continue
            if no_lago(x, y, LAGO) < 1.25 or no_lago(x, y, LAGOA_SECA) < 1.25 or any(math.hypot(x - c[0], y - c[1]) < 80 for c in (CD, CN)):
                continue
            key = (round(x / 6), round(y / 6))
            if key in vistos:
                continue
            vistos.add(key)
            rr = rnd.uniform(1.8, 2.6)
            g2 = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rr)
            z0 = altura(x, y)
            for v in g2["verts"]:
                n = v.co.normalized()
                v.co = Vector((v.co.x * 1.3 + x, v.co.y * 1.3 + y, v.co.z * 0.8 + z0 + rr * 0.55)) + n * noise.noise(v.co + Vector((x, y, 0)) * 0.1) * 0.4
    return mesh_obj("sebes", bm, M_SEBE, C, smooth=True)


# ------------------------------------------------------------------ a linha, placas, cercas, montes de feno
def linha():
    P = []
    y0, y1 = -800.0, 620.0
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
    n = 284
    vs = []
    for k in range(n + 1):
        y = y0 + (y1 - y0) * k / n
        vs.append((bm.verts.new((-0.8, y, altura(-0.8, y) + 0.06)), bm.verts.new((0.8, y, altura(0.8, y) + 0.06))))
    for k in range(n):
        fc = bm.faces.new((vs[k][0], vs[k][1], vs[k + 1][1], vs[k + 1][0]))
        for lp in fc.loops:
            lp[uvl].uv = (lp.vert.co.x / 1.6, lp.vert.co.y / 1.6)
    mesh_obj("linha_fronteira", bm, M_LINHA, C)
    # lajes de pedra talhada dos dois lados da faixa (trecho central, onde a câmera chega perto)
    lajes = []
    y = -340.0
    while y < 340:
        L = rnd.uniform(1.6, 2.6)
        for sx in (-1, 1):
            x0_ = sx * 0.85; x1_ = sx * rnd.uniform(1.9, 2.2)
            z0 = altura(sx * 1.4, y + L / 2)
            lajes.append(((min(x0_, x1_), y + 0.06, z0 - 0.4), (max(x0_, x1_), y + L - 0.06, z0 + rnd.uniform(0.18, 0.3))))
        y += L
    o = boxes("linha_lajes", lajes, M_CANTARIA, C, bev=0.08); uv_caixa(o, 3)
    # vagas das estátuas (o asset de estátuas é posicionado nelas no renderizador)
    k = 0
    y = -380.0
    while y <= 420:
        e = bpy.data.objects.new(f"estatua_slot_{k:02d}", None)
        e.empty_display_type = "SINGLE_ARROW"; e.empty_display_size = 3
        e.location = (0.0, y, altura(0, y)); e.rotation_euler = (0, 0, (k % 2) * math.pi)
        C.objects.link(e); k += 1
        y += 15.0 + (5 if abs(y - ENC[1]) > 120 else 0)
    return k


def placa(nome, x, y, rot, ld):
    P = []
    for s in (-1, 1):
        P.append(cx(f"{nome}_poste{s}", (s * 5.6 - 0.45, -0.45, -1.5), (s * 5.6 + 0.45, 0.45, 12.5), M_VIGA, bev=0.08, uv=3))
    P.append(cx(f"{nome}_moldura", (-6.0, -0.35, 5.2), (6.0, 0.35, 11.8), M_TABUA, bev=0.12, uv=4))
    P.append(cx(f"{nome}_chapeu", (-6.6, -0.8, 11.8), (6.6, 0.8, 12.4), M_TABUA, bev=0.1, uv=4))
    for s in (-1, 1):
        P.append(cx(f"{nome}_cravo{s}", (s * 5.2 - 0.2, -0.5, 10.9), (s * 5.2 + 0.2, -0.4, 11.3), M_FERRO, bev=0.0))
    o = juntar(P, nome)
    bm = bmesh.new()
    vs_ = [bm.verts.new(v) for v in ((-5.5, -0.37, 5.6), (5.5, -0.37, 5.6), (5.5, -0.37, 11.4), (-5.5, -0.37, 11.4))]
    fc = bm.faces.new(vs_)
    uvl = bm.loops.layers.uv.new("UVMap")
    for lp, uv in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lp[uvl].uv = uv
    face = mesh_obj(f"placa_regra_face_{ld}", bm, M_PLACA, C)
    for ob in (o, face):
        pousar(ob, x, y, rot, -0.2)
    return o


def cerca(nome, a, b):
    P = []
    L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(2, int(L / 4.5))
    for k in range(n + 1):
        x = a[0] + (b[0] - a[0]) * k / n; y = a[1] + (b[1] - a[1]) * k / n
        p = cx(f"{nome}_p{k}", (-0.3, -0.3, -1.0), (0.3, 0.3, 3.4), M_VIGA, bev=0.05, uv=2)
        p.location = (x, y, altura(x, y)); P.append(p)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for zz in (1.3, 2.7):
        for k in range(n):
            x = a[0] + (b[0] - a[0]) * (k + 0.5) / n; y = a[1] + (b[1] - a[1]) * (k + 0.5) / n
            t = cx(f"{nome}_t{k}", (-L / n / 2 - 0.2, -0.12, -0.17), (L / n / 2 + 0.2, 0.12, 0.17), M_TABUA_CLARA, bev=0.03, uv=2)
            t.rotation_euler = (0, 0, ang); t.location = (x, y, altura(x, y) + zz); P.append(t)
    return juntar(P, nome)


def montes_feno():
    P = []
    for k in range(70):
        x = rnd.uniform(40, 700); y = rnd.uniform(-650, 320)
        m, _ = material_chao(x, y)
        if m not in (M_TRIGO, M_PALHA):
            continue
        o = bola(f"feno{k}", (0, 0, 0), rnd.uniform(2.2, 3.2), M_FENO, C, escala=(1, 1, 1.35), sub=2, amp=0.1, seed=k, achatar_base=-0.15)
        uv_caixa(o, 3); P.append(pousar(o, x, y, rnd.uniform(0, 6), 0.6))
    for k in range(50):
        x = -rnd.uniform(40, 700); y = rnd.uniform(-650, 320)
        m, _ = material_chao(x, y)
        if m not in (M_TRIGO, M_PALHA):
            continue
        o = bola(f"feno_n{k}", (0, 0, 0), rnd.uniform(2.2, 3.2), M_FENO, C, escala=(1, 1, 1.35), sub=2, amp=0.1, seed=k + 99, achatar_base=-0.15)
        uv_caixa(o, 3); P.append(pousar(o, x, y, rnd.uniform(0, 6), 0.6))
    return juntar(P, "montes_feno") if P else None


def carroca(nome, x, y, rot, cheia=True):
    P = [cx(f"{nome}_caixa", (-3.6, -1.9, 2.2), (3.6, 1.9, 2.6), M_TABUA_CLARA, bev=0.06, uv=3)]
    for sy in (-1.9, 1.9):
        P.append(cx(f"{nome}_lat{sy}", (-3.6, sy - 0.15, 2.6), (3.6, sy + 0.15, 4.0), M_TABUA_CLARA, bev=0.04, uv=3))
    for sx in (-3.6, 3.6):
        P.append(cx(f"{nome}_tes{sx}", (sx - 0.15, -1.9, 2.6), (sx + 0.15, 1.9, 4.0), M_TABUA_CLARA, bev=0.04, uv=3))
    for sx in (-2.0, 2.0):
        for sy in (-2.25, 2.25):
            rd = cyl(f"{nome}_roda", 0, 0, -0.18, 0.18, 1.7, 1.7, M_TABUA, C, seg=20)
            rd.rotation_euler = (math.pi / 2, 0, 0); rd.location = (sx, sy, 1.7); P.append(rd)
            ar = cyl(f"{nome}_aro", 0, 0, -0.22, 0.22, 1.78, 1.78, M_FERRO, C, seg=20)
            ar.rotation_euler = (math.pi / 2, 0, 0); ar.location = (sx, sy, 1.7); P.append(ar)
    P.append(cx(f"{nome}_lanca", (3.6, -0.2, 2.0), (8.5, 0.2, 2.4), M_VIGA, bev=0.05, uv=2))
    if cheia:
        for q in range(4):
            P.append(cx(f"{nome}_cx{q}", (-3.2 + q * 1.6, -1.5, 2.6), (-1.8 + q * 1.6, 1.5, 4.0), M_TABUA, bev=0.06, uv=2))
            for fq in range(5):
                P.append(sphere(f"{nome}_f{q}_{fq}", (-2.8 + q * 1.6 + (fq % 2) * 0.6, -1.0 + (fq // 2) * 0.9, 4.2), 0.4, rnd.choice(M_FRUTA), C, sub=2))
    o = juntar(P, nome)
    return pousar(o, x, y, rot, 0.0)


def agua():
    bm = bmesh.new()
    pts = []
    for k in range(64):
        a = math.tau * k / 64
        rx = LAGO[2] * (1 + 0.06 * math.sin(a * 3)); ry = LAGO[3] * (1 + 0.05 * math.sin(a * 5 + 1))
        pts.append(bm.verts.new((LAGO[0] + rx * math.cos(a), LAGO[1] + ry * math.sin(a), -2.0)))
    bm.faces.new(pts)
    o = mesh_obj("agua_lago", bm, M_AGUA, C)
    uv_mundo(o, 20, "xy")
    return o


def cameras():
    def cam(nome, loc, alvo, fov):
        cd = bpy.data.cameras.new(nome); cd.angle = math.radians(fov); cd.sensor_fit = "VERTICAL"
        cd.clip_start = 0.5; cd.clip_end = 8000
        ob = bpy.data.objects.new(nome, cd); CAMS.objects.link(ob)
        ob.location = loc
        d = Vector(alvo) - Vector(loc)
        ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        return ob
    cam("cam_aereo_reinos", (0, -980, 330), (0, 650, 40), 56)
    cam("cam_linha_chao", (0, -150, 6.5), (0, 200, 14), 64)
    cam("cam_vila_dia", (120, -120, 24), (178, -38, 10), 60)
    cam("cam_vila_noite", (-120, -120, 24), (-178, -38, 10), 60)
    cam("cam_encontro", (-60, -190, 30), (0, -50, 6), 58)


def construir():
    terreno()
    terreno_montanha()
    agua()
    n = linha()
    nd = vila("dia", VD); nn = vila("noite", VN)
    poco_seco(VD[0], VD[1])
    chafariz(VN[0], VN[1])
    forja(VD[0] + 34, VD[1] + 34, -2.4)
    castelo("castelo_dia", CD[0], CD[1], 0.25, "dia")
    castelo("castelo_noite", CN[0], CN[1], -0.25, "noite")
    placa("placa_regra_dia", 9, ENC[1] - 2, -math.pi / 2, "dia")
    placa("placa_regra_noite", -9, ENC[1] - 2, math.pi / 2, "noite")
    d, nt = pontos_arvores()
    floresta("floresta_dia", d, [M_FOLHA_D, M_FOLHA_D2])
    floresta("floresta_noite", nt, [M_FOLHA_N, M_FOLHA_N2])
    sebes()
    montes_feno()
    for k, (a, b) in enumerate((((12, -95), (12, -150)), ((12, -24), (12, 30)), ((-12, -95), (-12, -150)), ((-12, -24), (-12, 30)))):
        cerca(f"cerca_linha{k}", a, b)
    carroca("carroca_frutas", VD[0] + 26, VD[1] - 22, 0.6)
    carroca("carroca_vazia", VN[0] - 26, VN[1] - 22, -0.6, cheia=False)
    e = bpy.data.objects.new("pedreira_slot", None); e.location = (PEDREIRA[0], PEDREIRA[1], altura(*PEDREIRA)); C.objects.link(e)
    cameras()
    print(f"[dois_reinos] casas dia {nd}, noite {nn}, estátuas {n}, árvores {len(d)}+{len(nt)}")


construir()
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
tot = sum(len(o.data.polygons) for o in C.all_objects if o.type == "MESH")
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects), "faces:", tot)
