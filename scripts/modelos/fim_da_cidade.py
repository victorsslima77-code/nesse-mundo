"""fim_da_cidade: o fim da rua do bairro, onde o mundo se desfaz em cubos e termina num vidro do tamanho do céu.
Episódio "O dia que se repete há 100 anos". A rua segue ao longo de +Y; até y -20 está inteira, de -20 a 60
vira cubos (asfalto, calçada, grama, terra) com uma "língua" central até a borda (y ~58), as últimas casas
estão meio desfeitas em cubos que flutuam, e em y 64 há o vidro gigante (versão inteira e rachada).
Uso: blender -b --factory-startup --python scripts/rascunho/fim_da_cidade.py -- [--saida ...]"""
import bpy, os, sys, argparse, math, random, bmesh
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "fim_da_cidade"
NOME_COLECAO = "CENARIO_FIM_DA_CIDADE"
CATALOGO = "Cenarios"
DESCRICAO = ("Fim da cidade: rua de bairro que se desfaz em cubos até uma borda sobre o vazio, últimas casas meio "
             "desfeitas, vidro do tamanho do céu em y 64 (fc_vidro) com rachaduras (fc_rachaduras, fc_cacos)")
TAGS = ("cenario", "fim do mundo", "cubos", "vidro", "rua", "noite")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

R = random.Random(7)
VOX = 2.0          # célula do chão que se desfaz
Y_CORTE = -20.0    # até aqui o chão está inteiro
Y_BORDA = 60.0     # depois disso não há chão
Y_VIDRO = 64.0
IMPACTO = (0.0, 4.6)   # x, z do soco no vidro


# ---------------- materiais ----------------
M_ASF = mat_pbr("fc_asfalto", "asphalt_02", tile=24, val=0.85, sat=0.6, bump=0.3)
M_CALC = mat_pbr("fc_calcada", "concrete_pavement", tile=10, val=1.15, sat=0.4, bump=0.4)
M_GUIA = mat_pbr("fc_guia", "concrete", tile=6, val=1.25, sat=0.3, bump=0.3)
M_GRAMA = mat_pbr("fc_grama", "leafy_grass", tile=9, tint=(0.30, 0.62, 0.12), tint_fac=1.0, sat=0.25, val=1.9, bump=0.5)
M_TERRA = mat_pbr("fc_terra", "concrete", tile=8, tint=(0.55, 0.36, 0.22), tint_fac=1.0, val=0.75, sat=0.8, bump=0.9)
M_AMAR = mat_flat("fc_tinta_amarela", (0.95, 0.66, 0.06), rough=0.55, noise=0.06, noise_scale=0.8)
M_TIJ = mat_pbr("fc_tijolo", "red_brick", tile=5, bump=0.8)
M_BR = mat_flat("fc_acabamento", (0.86, 0.85, 0.82), rough=0.55)
M_VID_JAN = mat_flat("fc_vidro_janela", (0.10, 0.16, 0.24), rough=0.15, spec=0.8)
M_LUZ_JAN = mat_flat("fc_janela_acesa", (1.0, 0.78, 0.45), rough=0.4, emit=(1.0, 0.72, 0.38), emit_str=1.2)
M_PERS = mat_flat("fc_persiana", (0.06, 0.1, 0.08), rough=0.5)
TELHAS = [mat_pbr("fc_telha_cinza", "grey_roof_tiles", tile=6, val=0.55, sat=0.3, bump=0.6),
          mat_pbr("fc_telha_marrom", "grey_roof_tiles", tile=6, tint=(0.55, 0.35, 0.25), val=0.7, bump=0.6)]
SID = {k: mat_pbr(f"fc_tabuas_{k}", "white_planks_clean", tile=6, tint=c, tint_fac=1.0, val=1.15, sat=0.3,
                  rot=math.pi / 2, bump=0.7)
       for k, c in {"amarela": (1, 0.9, 0.62), "azul": (0.72, 0.84, 0.95), "verde": (0.76, 0.88, 0.72),
                    "bege": (0.95, 0.86, 0.74), "branca": (1, 1, 0.97)}.items()}
PORTAS = [mat_flat(f"fc_porta{i}", c, rough=0.4, coat=0.3) for i, c in
          enumerate([(0.45, 0.08, 0.06), (0.05, 0.12, 0.3), (0.08, 0.22, 0.12)])]
M_CASCA = mat_pbr("fc_casca", "bark_brown_01", tile=3, bump=0.8)
M_FOLHA = mat_flat("fc_folhagem", (0.16, 0.42, 0.10), rough=0.8, noise=0.25, noise_scale=0.6)
M_POSTE = mat_flat("fc_poste", (0.20, 0.22, 0.24), rough=0.45, metal=0.6)
M_LAMP = mat_flat("fc_lampada", (1.0, 0.85, 0.6), rough=0.3, emit=(1.0, 0.78, 0.5), emit_str=6.0)
M_CARRO = mat_flat("fc_carro", (0.62, 0.10, 0.08), rough=0.35, coat=0.6)
M_PNEU = mat_flat("fc_pneu", (0.04, 0.04, 0.04), rough=0.8)
M_PLACA = mat_flat("fc_placa", (0.98, 0.75, 0.05), rough=0.45)
M_PRETO = mat_flat("fc_letra", (0.03, 0.03, 0.03), rough=0.5)
M_CAIXA = mat_flat("fc_caixa_correio", (0.12, 0.25, 0.55), rough=0.4)

M_VIDRO = mat_flat("fc_vidro_ceu", (0.78, 0.9, 1.0), rough=0.04, spec=1.0, alpha=0.09)
M_BRILHO = mat_flat("fc_vidro_brilho", (1, 1, 1), rough=0.1, emit=(0.85, 0.93, 1.0), emit_str=1.0, alpha=0.10)
M_RACHA = mat_flat("fc_rachadura", (0.95, 0.98, 1.0), rough=0.2, emit=(0.8, 0.92, 1.0), emit_str=2.5)
M_CACO = mat_flat("fc_caco", (0.85, 0.95, 1.0), rough=0.05, spec=1.0, alpha=0.45, emit=(0.6, 0.8, 1.0), emit_str=0.4)
M_VAZIO = mat_flat("fc_vazio", (0.006, 0.008, 0.02), rough=1.0)
M_GRADE = mat_flat("fc_grade_vazio", (0.2, 0.3, 1.0), rough=0.5, emit=(0.25, 0.35, 1.0), emit_str=1.6)
for m in (M_VIDRO, M_BRILHO, M_CACO):
    for k, v in (("surface_render_method", "BLENDED"), ("blend_method", "BLEND")):
        try: setattr(m, k, v)
        except Exception: pass
    try: m.use_backface_culling = False
    except Exception: pass


def tipo_x(xc):
    a = abs(xc)
    if a < 12: return "asf"
    if a < 23: return "calc"
    return "grama"

TOPO = {"asf": 0.0, "calc": 0.55, "grama": -0.05}
MAT_TOPO = {"asf": M_ASF, "calc": M_CALC, "grama": M_GRAMA}


# ---------------- chão inteiro (y < Y_CORTE) ----------------
Y0 = -420
box("fc_grama_inteira", (-320, Y0, -0.65), (320, Y_CORTE, -0.05), M_GRAMA, C)
box("fc_terra_inteira", (-320, Y0, -4.5), (320, Y_CORTE, -0.65), M_TERRA, C)
box("fc_rua", (-12, Y0, -0.6), (12, Y_CORTE, 0.0), M_ASF, C)
for s in (1, -1):
    lo, hi = sorted((12 * s, 23 * s))
    box(f"fc_calcada_{'l' if s > 0 else 'o'}", (lo, Y0, -0.6), (hi, Y_CORTE, 0.55), M_CALC, C)
    gx = sorted((12 * s, 12.7 * s))
    box(f"fc_guia_{'l' if s > 0 else 'o'}", (gx[0], Y0, 0.0), (gx[1], Y_CORTE, 0.62), M_GUIA, C, bev=0.12)
boxes("fc_faixa_amarela", [((x0, Y0, 0.0), (x1, Y_CORTE, 0.03)) for x0, x1 in ((0.25, 0.6), (-0.6, -0.25))], M_AMAR, C)

# ---------------- chão que se desfaz em cubos ----------------
cel = {"asf": [], "calc": [], "grama": []}
terra, flut = [], {"asf": [], "calc": [], "grama": [], "terra": []}
faixa_cubos = []
nx = int(160 / VOX)
for i in range(nx):
    xc = -80 + (i + 0.5) * VOX
    for j in range(int((Y_BORDA - Y_CORTE) / VOX)):
        yc = Y_CORTE + (j + 0.5) * VOX
        t = (yc - Y_CORTE) / (Y_BORDA - Y_CORTE)
        lado = max(0.0, abs(xc) - 5)
        s = t * (0.45 if abs(xc) < 5 else 0.9) + 0.014 * lado + R.uniform(-0.17, 0.17)
        vivo = s < 0.6 or (abs(xc) < 4 and yc < Y_BORDA - 2.5)
        tp = tipo_x(xc)
        top = TOPO[tp]
        fundo = -1.2 - R.random() * 3.5 * (1 - t) - 0.6
        if vivo:
            dz = R.uniform(-0.12, 0.08) * t
            cel[tp].append(((xc - VOX / 2, yc - VOX / 2, top - 0.6 + dz), (xc + VOX / 2, yc + VOX / 2, top + dz)))
            terra.append(((xc - VOX / 2, yc - VOX / 2, fundo), (xc + VOX / 2, yc + VOX / 2, top - 0.6 + dz)))
            if tp == "asf" and abs(abs(xc) - 1) < 0.01:
                xs = (0.25, 0.6) if xc > 0 else (-0.6, -0.25)
                faixa_cubos.append(((xs[0], yc - VOX / 2, top + dz), (xs[1], yc + VOX / 2, top + dz + 0.03)))
        elif s < 1.25 and R.random() < 0.33:
            k = R.uniform(0.55, 0.95) * VOX / 2
            up = 1.5 + (s - 0.6) * R.uniform(8, 34)
            ox, oy = R.uniform(-1.5, 1.5), R.uniform(-1, 3)
            cx, cy, cz = xc + ox, yc + oy, top + up
            flut[tp].append(((cx - k, cy - k, cz - k * 0.35), (cx + k, cy + k, cz + k * 0.35)))
            flut["terra"].append(((cx - k, cy - k, cz - k * 1.6), (cx + k, cy + k, cz - k * 0.35)))
for tp, sp in cel.items():
    if sp: boxes(f"fc_cubos_{tp}", sp, MAT_TOPO[tp], C)
boxes("fc_cubos_terra", terra, M_TERRA, C)
boxes("fc_faixa_cubos", faixa_cubos, M_AMAR, C)
for tp, sp in flut.items():
    if sp: boxes(f"fc_soltos_{tp}", sp, M_TERRA if tp == "terra" else MAT_TOPO[tp], C)

# ---------------- casas ----------------
def mapa(lado, xh, yc):
    """local (x ao longo da fachada, y para dentro do lote) -> mundo. lado +1: casa a leste, fachada para -X"""
    if lado > 0:
        return lambda x, y, z: (xh + y, yc - x, z)
    return lambda x, y, z: (-xh - y, yc + x, z)


def bx(f, mn, mx):
    a, b = f(*mn), f(*mx)
    return (tuple(min(a[i], b[i]) for i in range(3)), tuple(max(a[i], b[i]) for i in range(3)))


def gable_mundo(name, f, W, Dp, H, h, roof, end, c):
    bm = bmesh.new()
    e0 = [bm.verts.new(f(*p)) for p in [(-W / 2, 0, H), (-W / 2, Dp, H), (-W / 2, Dp / 2, H + h)]]
    e1 = [bm.verts.new(f(*p)) for p in [(W / 2, 0, H), (W / 2, Dp, H), (W / 2, Dp / 2, H + h)]]
    bm.faces.new(e0); bm.faces.new(e1[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh_obj(name + "_oitao", bm, end, c)
    o = 1.2; dz = h / (Dp / 2) * o
    bm = bmesh.new()
    for quad in ([(-W / 2 - o, -o, H - dz), (W / 2 + o, -o, H - dz), (W / 2 + o, Dp / 2, H + h), (-W / 2 - o, Dp / 2, H + h)],
                 [(-W / 2 - o, Dp / 2, H + h), (W / 2 + o, Dp / 2, H + h), (W / 2 + o, Dp + o, H - dz), (-W / 2 - o, Dp + o, H - dz)]):
        bm.faces.new([bm.verts.new(f(*p)) for p in quad])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    r = mesh_obj(name + "_telhado", bm, roof, c)
    s_ = r.modifiers.new("esp", "SOLIDIFY"); s_.thickness = 0.45; s_.offset = 1


def janela(f, x, z, W=3.2, H=4.8, acesa=False):
    fr = 0.3
    b = [((-W / 2 - fr, -0.35, z - fr), (-W / 2, 0, z + H + fr)), ((W / 2, -0.35, z - fr), (W / 2 + fr, 0, z + H + fr)),
         ((-W / 2, -0.35, z + H), (W / 2, 0, z + H + fr)), ((-W / 2 - 0.4, -0.55, z - fr - 0.3), (W / 2 + 0.4, 0, z - fr)),
         ((-0.07, -0.25, z), (0.07, -0.1, z + H)), ((-W / 2, -0.25, z + H / 2 - 0.08), (W / 2, -0.1, z + H / 2 + 0.08))]
    v = [((-W / 2, -0.12, z), (W / 2, -0.02, z + H))]
    p = [((-W / 2 - fr - 1.5, -0.25, z), (-W / 2 - fr - 0.05, 0, z + H)), ((W / 2 + fr + 0.05, -0.25, z), (W / 2 + fr + 1.5, 0, z + H))]
    sh = lambda L: [bx(f, (a[0] + x, a[1], a[2]), (c_[0] + x, c_[1], c_[2])) for a, c_ in L]
    return sh(b), sh(v), sh(p), acesa


acum = {"br": [], "vid": [], "luz": [], "pers": []}


def casa_inteira(name, lado, yc, sid, roof, porta, kind):
    f = mapa(lado, 34, yc)
    c = C
    if kind == "A":
        W, Dp, H = 22, 16, 15
    else:
        W, Dp, H = 18, 18, 11
    S = SID[sid]
    a, b = bx(f, (-W / 2, 0, 0), (W / 2, Dp, H)); box(name + "_corpo", a, b, S, c)
    a, b = bx(f, (-W / 2 - 0.3, -0.3, 0), (W / 2 + 0.3, Dp + 0.3, 1.6)); box(name + "_base", a, b, M_TIJ, c)
    gable_mundo(name, f, W, Dp, H, 7 if kind == "A" else 8, roof, S, c)
    js = [(-6.5, 2.4), (6.5, 2.4)] + ([(-6.5, 9.4), (6.5, 9.4), (0, 9.4)] if kind == "A" else [])
    for k, (x, z) in enumerate(js):
        bb, vv, pp, _ = janela(f, x, z)
        acum["br"] += bb; acum["pers"] += pp
        (acum["luz"] if R.random() < 0.45 else acum["vid"]).extend(vv)
    a, b = bx(f, (-1.7, -0.25, 1.6), (1.7, 0.05, 8.2)); box(name + "_porta", a, b, porta, c, bev=0.05)
    acum["br"] += [bx(f, *q) for q in [((-2.2, -0.4, 1.6), (-1.7, 0, 8.7)), ((1.7, -0.4, 1.6), (2.2, 0, 8.7)), ((-2.2, -0.4, 8.2), (2.2, 0, 8.7))]]
    acum["br"] += [bx(f, (-3, -3.2, 0), (3, 0, 1.6)), bx(f, (-3, -4.2, 0), (3, -3.2, 0.8))]
    if kind == "A":
        acum["br"] += [bx(f, (x - 0.35, -3.0, 1.6), (x + 0.35, -2.4, 9.4)) for x in (-2.6, 2.6)]
        acum["br"].append(bx(f, (-3.4, -3.4, 9.4), (3.4, 0, 10.0)))
        a, b = bx(f, (W / 2 - 4.5, Dp / 2 + 1, H), (W / 2 - 2, Dp / 2 + 3.5, H + 9)); box(name + "_chamine", a, b, M_TIJ, c)
    # caminho e cerca na frente do lote (frente do lote em y local -11 => calçada em |x| 23)
    acum["calc"].append(bx(f, (-1.8, -11, 0), (1.8, -4.2, 0.08)))
    for i in range(int(36 / 1.2)):
        x = -18 + i * 1.2
        if abs(x) > 2.4:
            acum["br"].append(bx(f, (x - 0.22, -10.8, 0), (x + 0.22, -10.6, 3.0)))
    for x0, x1 in ((-18, -2.4), (2.4, 18)):
        for z in (1.0, 2.2):
            acum["br"].append(bx(f, (x0, -11.0, z), (x1, -10.8, z + 0.3)))
    # caixa de correio
    a, b = bx(f, (3.2, -10.2, 0), (3.5, -9.9, 3.2)); box(name + "_poste_cx", a, b, M_POSTE, c)
    a, b = bx(f, (2.7, -10.6, 3.2), (4.0, -9.5, 4.2)); box(name + "_cx_correio", a, b, M_CAIXA, c, bev=0.1)


acum["calc"] = []


def casa_cubos(name, lado, yc, sid, roof, porta, d):
    """Casa feita de cubos de 1,5 que se desfaz para +Y (rumo à borda) e para cima. d = quanto já sumiu (0..1)."""
    f = mapa(lado, 34, yc)
    v = 1.5; nx_, ny_, nz_ = 12, 10, 7
    W = nx_ * v
    grupos = {k: [] for k in ("sid", "tel", "vid", "luz", "porta", "base")}
    soltos = {k: [] for k in grupos}
    ylo = yc - W / 2
    def cubo(tag, i, j, k, z0=0.0, xo=0.0):
        mn = (-W / 2 + i * v + xo, j * v, z0 + k * v); mx = (mn[0] + v, mn[1] + v, mn[2] + v)
        a, b = bx(f, mn, mx)
        cy = (a[1] + b[1]) / 2; cz = (a[2] + b[2]) / 2
        ty = (cy - ylo) / W; tz = cz / 20.0
        p = d * (0.3 + 0.9 * ty + 0.55 * tz) + R.uniform(-0.22, 0.22)
        if p < 0.5:
            grupos[tag].append((a, b))
        elif R.random() < 0.5 and p < 1.4:
            kk = R.uniform(0.6, 0.9)
            up = 2 + (p - 0.5) * R.uniform(10, 30)
            c0 = [(a[q] + b[q]) / 2 for q in range(3)]
            c0[1] += R.uniform(0, 5); c0[2] += up
            h = v / 2 * kk
            soltos[tag].append((tuple(x - h for x in c0), tuple(x + h for x in c0)))
    jan = {(2, 2), (3, 2), (8, 2), (9, 2), (2, 3), (3, 3), (8, 3), (9, 3)}
    for k in range(nz_):
        for i in range(nx_):
            for j in (0, ny_ - 1):
                if j == 0 and i in (5, 6) and k <= 3: tag = "porta"
                elif (i, k) in jan: tag = "luz" if (i < 6) == (lado > 0) else "vid"
                elif k == 0: tag = "base"
                else: tag = "sid"
                cubo(tag, i, j, k)
        for j in range(1, ny_ - 1):
            for i in (0, nx_ - 1):
                tag = "vid" if j in (4, 5) and k in (2, 3) else ("base" if k == 0 else "sid")
                cubo(tag, i, j, k)
    for layer in range(5):          # telhado em degraus (cumeeira ao longo da fachada)
        for i in range(-1, nx_ + 1):
            for j in range(layer - 1, ny_ - layer + 1):
                if layer < 4 and layer - 1 < j < ny_ - layer and layer > 0:
                    continue       # oco por dentro
                cubo("tel", i, j, layer, z0=nz_ * v)
    mats = {"sid": SID[sid], "tel": roof, "vid": M_VID_JAN, "luz": M_LUZ_JAN, "porta": porta, "base": M_TIJ}
    for tag, sp in grupos.items():
        if sp: boxes(f"{name}_{tag}", sp, mats[tag], C)
    for tag, sp in soltos.items():
        if sp: boxes(f"{name}_solto_{tag}", sp, mats[tag], C)
    acum["calc"].append(bx(f, (-1.8, -11, 0), (1.8, 0, 0.08)))


casa_inteira("fc_casa_l1", 1, -150, "amarela", TELHAS[0], PORTAS[0], "A")
casa_inteira("fc_casa_l2", 1, -110, "azul", TELHAS[1], PORTAS[1], "B")
casa_inteira("fc_casa_o1", -1, -140, "verde", TELHAS[1], PORTAS[2], "B")
casa_inteira("fc_casa_o2", -1, -100, "bege", TELHAS[0], PORTAS[0], "A")
casa_cubos("fc_casa_l3", 1, -68, "branca", TELHAS[0], PORTAS[2], 0.18)
casa_cubos("fc_casa_o3", -1, -58, "amarela", TELHAS[1], PORTAS[1], 0.42)
casa_cubos("fc_casa_l4", 1, -28, "verde", TELHAS[1], PORTAS[0], 0.78)
boxes("fc_acabamentos", acum["br"], M_BR, C)
boxes("fc_vidros_janela", acum["vid"], M_VID_JAN, C)
boxes("fc_janelas_acesas", acum["luz"], M_LUZ_JAN, C)
boxes("fc_persianas", acum["pers"], M_PERS, C)
boxes("fc_caminhos", acum["calc"], M_CALC, C)

# ---------------- árvores, postes, carro, placa ----------------
def arvore(name, x, y, s=1.0, cubos=0.0):
    cyl(name + "_tronco", x, y, -0.05, 7 * s, 0.75 * s, 0.55 * s, M_CASCA, C, seg=12)
    pr = random.Random(int(abs(x) * 13 + abs(y) * 7))
    bols = [(0, 0, 10.5, 4.6), (2.6, 1, 9, 3.4), (-2.4, -1, 9.3, 3.5), (0.8, -2.4, 12.4, 3.2), (-1, 2.2, 12.8, 3.0), (0, 0, 14.4, 2.6)]
    if cubos <= 0:
        objs = [sphere(f"{name}_copa{k}", (x + bx_ * s, y + by * s, bz * s), r * s, M_FOLHA, C, sub=3) for k, (bx_, by, bz, r) in enumerate(bols)]
        join(objs, name + "_copa")
    else:   # copa virando cubos
        sp, so = [], []
        v = 1.2 * s
        for (bx_, by, bz, r) in bols:
            n = int(r * s / v) + 1
            for i in range(-n, n + 1):
                for j in range(-n, n + 1):
                    for k in range(-n, n + 1):
                        px, py, pz = x + bx_ * s + i * v, y + by * s + j * v, bz * s + k * v
                        if (i * i + j * j + k * k) * v * v > (r * s) ** 2 or (i * i + j * j + k * k) * v * v < (r * s - 1.6 * v) ** 2:
                            continue
                        p = cubos * (0.4 + (py - y + 6) / 12 + (pz / 25)) + pr.uniform(-0.2, 0.2)
                        q = ((px - v / 2, py - v / 2, pz - v / 2), (px + v / 2, py + v / 2, pz + v / 2))
                        if p < 0.6: sp.append(q)
                        elif pr.random() < 0.35:
                            up = pr.uniform(2, 14); dy = pr.uniform(0, 5); h = v * 0.35
                            so.append(((px - h, py + dy - h, pz + up - h), (px + h, py + dy + h, pz + up + h)))
        boxes(name + "_copa", sp, M_FOLHA, C)
        if so: boxes(name + "_copa_solta", so, M_FOLHA, C)


for (x, y, s) in [(28, -132, 1.0), (-27, -122, 1.1), (29, -90, 0.9), (-28, -80, 1.0), (60, -170, 1.3), (-62, -165, 1.2),
                  (70, -95, 1.1), (-70, -118, 1.0), (-30, -175, 1.0)]:
    arvore(f"fc_arvore_{x}_{y}", x, y, s)
arvore("fc_arvore_cubos_l", 28, -46, 1.0, cubos=0.55)
arvore("fc_arvore_cubos_o", -28, -32, 1.0, cubos=0.85)


def poste(name, x, y, rot=0.0, z0=0.55, lado=1):
    objs = [cyl(name + "_haste", 0, 0, 0, 12, 0.24, 0.18, M_POSTE, C, seg=12),
            box(name + "_braco", (min(0, 3.2 * lado), -0.12, 11.6), (max(0, 3.2 * lado), 0.12, 11.9), M_POSTE, C)]
    base = join(objs, name)
    lamp = box(name + "_lampada", (2.4 * lado - 0.6, -0.45, 11.1), (2.4 * lado + 0.6, 0.45, 11.6), M_LAMP, C, bev=0.1)
    lamp.parent = base
    base.location = (x, y, z0)
    base.rotation_euler = rot if isinstance(rot, tuple) else (0, 0, rot)
    return base


for k, y in enumerate((-190, -150, -110, -70, -32)):
    s = 1 if k % 2 == 0 else -1
    poste(f"fc_poste_{k}", 14.5 * s, y, lado=-s)
poste("fc_poste_solto", 9, 22, rot=(math.radians(-28), math.radians(18), 0.4), z0=7, lado=1)

# carro estacionado (meio desfeito na traseira)
cx, cy = -9.0, -42.0
carro = [((cx - 2.4, cy - 5, 0.9), (cx + 2.4, cy + 5, 3.0)), ((cx - 2.1, cy - 2.4, 3.0), (cx + 2.1, cy + 2.6, 4.9))]
boxes("fc_carro_lataria", carro, M_CARRO, C, bev=0.25)
boxes("fc_carro_vidros", [((cx - 2.15, cy - 2.2, 3.15), (cx + 2.15, cy + 2.4, 4.7))], M_VID_JAN, C)
boxes("fc_carro_farois", [((cx - 2.0, cy - 5.05, 2.0), (cx - 1.1, cy - 4.95, 2.5)), ((cx + 1.1, cy - 5.05, 2.0), (cx + 2.0, cy - 4.95, 2.5))], M_LAMP, C)
for wy in (-3.2, 3.2):
    for wx in (-2.25, 2.25):
        r_ = cyl(f"fc_carro_roda_{wx}_{wy}", 0, 0, -0.45, 0.45, 1.0, 1.0, M_PNEU, C, seg=16)
        r_.rotation_euler = (0, math.pi / 2, 0); r_.location = (cx + wx, cy + wy, 1.0)
solto_carro = []
for k in range(14):
    h = R.uniform(0.35, 0.6)
    p = (cx + R.uniform(-2, 2), cy + 5 + R.uniform(0, 8), R.uniform(3, 14))
    solto_carro.append((tuple(q - h for q in p), tuple(q + h for q in p)))
boxes("fc_carro_cubos", solto_carro, M_CARRO, C)

# placa "SEM SAÍDA" (losango amarelo) na calçada leste, antes do corte
cyl("fc_placa_haste", 14.2, -24, 0.55, 8.5, 0.12, 0.12, M_POSTE, C, seg=10)
bm = bmesh.new()
pts = [(0, 0, 2.2), (2.2, 0, 0), (0, 0, -2.2), (-2.2, 0, 0)]
vs0 = [bm.verts.new((x, -0.05, z)) for x, _, z in pts]; vs1 = [bm.verts.new((x, 0.05, z)) for x, _, z in pts]
bm.faces.new(vs0); bm.faces.new(vs1[::-1])
for i in range(4):
    j = (i + 1) % 4; bm.faces.new((vs0[i], vs0[j], vs1[j], vs1[i]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
pl = mesh_obj("fc_placa", bm, M_PLACA, C, loc=(14.2, -24.2, 9.4))
tx = text_obj("fc_placa_texto", "SEM\nSAÍDA", 0.62, (14.2, -24.3, 9.4), (math.pi / 2, 0, 0), M_PRETO, C,
              font=sans_font(), extrude=0.02)

# ---------------- vazio, vidro e rachaduras ----------------
box("fc_vazio", (-900, Y_BORDA - 40, -160), (900, 900, -150), M_VAZIO, C)
linhas = [((x - 0.25, Y_BORDA - 40, -150), (x + 0.25, 900, -149.9)) for x in range(-900, 901, 20)]
linhas += [((-900, y - 0.25, -150), (900, y + 0.25, -149.9)) for y in range(int(Y_BORDA - 40), 901, 20)]
boxes("fc_grade_vazio", linhas, M_GRADE, C)
box("fc_vidro", (-900, Y_VIDRO, -150), (900, Y_VIDRO + 0.3, 800), M_VIDRO, C)
# reflexos longos e diagonais no vidro
bm = bmesh.new()
for (x0, w, inc) in ((-260, 26, 0.55), (-200, 9, 0.55), (150, 40, 0.5), (230, 12, 0.5)):
    q = [(x0, -150), (x0 + w, -150), (x0 + w + 950 * inc, 800), (x0 + 950 * inc, 800)]
    bm.faces.new([bm.verts.new((x, Y_VIDRO - 0.05, z)) for x, z in q])
mesh_obj("fc_vidro_brilho", bm, M_BRILHO, C)

ix, iz = IMPACTO
yR = Y_VIDRO - 0.08
rp = random.Random(42)
bm = bmesh.new()


def tira(p0, p1, w0, w1):
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dz) or 1
    nx_, nz_ = -dz / L, dx / L
    q = [(p0[0] + nx_ * w0, p0[1] + nz_ * w0), (p1[0] + nx_ * w1, p1[1] + nz_ * w1),
         (p1[0] - nx_ * w1, p1[1] - nz_ * w1), (p0[0] - nx_ * w0, p0[1] - nz_ * w0)]
    bm.faces.new([bm.verts.new((x, yR, z)) for x, z in q])


raios = []
N = 13
for r in range(N):
    ang = 2 * math.pi * r / N + rp.uniform(-0.15, 0.15)
    L = rp.uniform(25, 80)
    pts = [(ix, iz)]
    a = ang; dist = 0
    while dist < L:
        st = rp.uniform(1.8, 5.5)
        a += rp.uniform(-0.28, 0.28)
        dist += st
        pts.append((pts[-1][0] + math.cos(a) * st, pts[-1][1] + math.sin(a) * st))
    raios.append(pts)
    for k in range(len(pts) - 1):
        w0 = 0.11 * (1 - k / len(pts)) + 0.025; w1 = 0.11 * (1 - (k + 1) / len(pts)) + 0.025
        tira(pts[k], pts[k + 1], w0, w1)
        if rp.random() < 0.15 and k > 1:   # galhos
            b = math.atan2(pts[k + 1][1] - pts[k][1], pts[k + 1][0] - pts[k][0]) + rp.choice((-1, 1)) * rp.uniform(0.5, 1.0)
            q = pts[k]
            for _ in range(rp.randint(2, 4)):
                st = rp.uniform(1.2, 3.5); b += rp.uniform(-0.3, 0.3)
                q2 = (q[0] + math.cos(b) * st, q[1] + math.sin(b) * st); tira(q, q2, 0.04, 0.02); q = q2
# teia (anéis) ligando os raios perto do impacto
for rad in (2.2, 5.0, 9.5, 16.0):
    ring = []
    for pts in raios:
        acc = 0
        for k in range(len(pts) - 1):
            acc += math.hypot(pts[k + 1][0] - pts[k][0], pts[k + 1][1] - pts[k][1])
            if acc >= rad:
                ring.append(pts[k + 1]); break
    for k in range(len(ring)):
        if rp.random() < 0.8:
            a_, b_ = ring[k], ring[(k + 1) % len(ring)]
            m_ = ((a_[0] + b_[0]) / 2 + rp.uniform(-0.6, 0.6), (a_[1] + b_[1]) / 2 + rp.uniform(-0.6, 0.6))
            tira(a_, m_, 0.06, 0.045); tira(m_, b_, 0.045, 0.06)
# miolo estilhaçado
for k in range(10):
    a = rp.uniform(0, 2 * math.pi); r0 = rp.uniform(0.3, 1.6)
    tira((ix, iz), (ix + math.cos(a) * r0, iz + math.sin(a) * r0), 0.13, 0.05)
mesh_obj("fc_rachaduras", bm, M_RACHA, C)

cacos = []
for k in range(14):
    a = rp.uniform(0, 2 * math.pi); r0 = rp.uniform(0.5, 3.0)
    cxk, czk = ix + math.cos(a) * r0, iz + math.sin(a) * r0
    s = rp.uniform(0.25, 0.7)
    tri = [(s * math.cos(t), s * math.sin(t) * rp.uniform(0.5, 1.2)) for t in (0, 2.1 + rp.uniform(-0.3, 0.3), 4.2)]
    ob = poly_prism(f"fc_caco_{k}", tri, -0.03, 0.03, M_CACO, C, axis="Y")
    ob.location = (cxk, Y_VIDRO - 0.6 - rp.uniform(0, 3.5), czk)
    ob.rotation_euler = (rp.uniform(-0.6, 0.6), rp.uniform(-0.6, 0.6), rp.uniform(-0.6, 0.6))
    cacos.append(ob)
join(cacos, "fc_cacos")

# texto -> malha (o GLB não leva curvas)
dg = bpy.context.evaluated_depsgraph_get()
for ob in list(C.objects):
    if ob.type == "FONT":
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        nob = bpy.data.objects.new(ob.name, me); nob.matrix_world = ob.matrix_world.copy()
        C.objects.link(nob); bpy.data.objects.remove(ob, do_unlink=True); nob.name = "fc_placa_texto"

# ---------------- câmeras ----------------
CAMS = coll("CAM_FIM_DA_CIDADE")


def cam(name, loc, alvo, fov=60):
    cd = bpy.data.cameras.new(name); cd.angle = math.radians(fov); cd.clip_end = 3000
    o = bpy.data.objects.new(name, cd); o.location = loc
    o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    CAMS.objects.link(o)


cam("cam_fc_rua", (0, -125, 7), (0, 0, 9), 55)
cam("cam_fc_aerea", (95, -175, 115), (0, -20, 0), 55)
cam("cam_fc_casas", (-14, -175, 9), (30, -60, 8), 50)
cam("cam_fc_casa_cubos", (-6, -48, 4), (34, -24, 12), 62)
cam("cam_fc_borda", (-9, 38, 4.5), (2, 66, 10), 66)
cam("cam_fc_vidro_baixo", (0.5, 53, 2.4), (0, 64, 40), 72)
cam("cam_fc_lado_borda", (28, 50, 6), (0, 62, 2), 58)

mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
