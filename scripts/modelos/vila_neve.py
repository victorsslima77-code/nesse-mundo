"""VILA NA NEVE: vila medieval de casas enxaimel (reboco + vigas de madeira, telhado de ardósia com neve, chaminés,
janelas com venezianas, pingentes de gelo), praça de pedra com o pinheiro antigo no centro, rua principal subindo
para o norte (+Y, na direção da montanha), lampiões de ferro, pinheiros com neve, montes de neve e a placa da regra
(face 'placa_regra_face' com UV 0..1 para o texto ser aplicado no three.js).
Texturas fotográficas Poly Haven (CC0): snow_02, cobblestone_floor_04, white_plaster_rough_01, medieval_wood,
roof_slates_02, castle_brick_01, dark_wooden_planks, wood_planks.
Uso: python3.11 scripts/modelos/vila_neve.py   (ou blender -b --factory-startup --python ...)"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "vila_neve"
NOME_COLECAO = "CENARIO_VILA_NEVE"
CATALOGO = "Cenarios"
DESCRICAO = ("Vila medieval na neve: 26 casas enxaimel com telhado de ardósia nevado, praça de pedra com pinheiro antigo, "
             "rua principal para o norte (montanha), lampiões, pinheiros e a placa da regra. 420 x 420.")
TAGS = ("cenario", "vila", "neve", "inverno", "medieval", "natal")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=True)
C = coll(NOME_COLECAO)
rnd = random.Random(25)

M_NEVE = mat_foto("vn_neve", "snow_02", rough=0.75, tint=(0.93, 0.96, 1.0), normal=0.8)
M_PEDRA = mat_foto("vn_calcamento", "cobblestone_floor_04", rough=0.85, tint=(0.82, 0.84, 0.9))
M_REBOCO = mat_foto("vn_reboco", "white_plaster_rough_01", rough=0.9, tint=(0.95, 0.9, 0.82))
M_REBOCO2 = mat_foto("vn_reboco_ocre", "white_plaster_rough_01", rough=0.9, tint=(0.92, 0.76, 0.55))
M_REBOCO3 = mat_foto("vn_reboco_rosa", "white_plaster_rough_01", rough=0.9, tint=(0.9, 0.7, 0.66))
M_VIGA = mat_foto("vn_viga", "medieval_wood", rough=0.8, tint=(0.55, 0.42, 0.32))
M_ARDOSIA = mat_foto("vn_ardosia", "roof_slates_02", rough=0.7, tint=(0.75, 0.78, 0.85))
M_TIJOLO = mat_foto("vn_tijolo", "castle_brick_01", rough=0.85)
M_TABUA = mat_foto("vn_tabua", "dark_wooden_planks", rough=0.75, tint=(0.75, 0.6, 0.48))
M_TABUA_VERDE = mat_foto("vn_veneziana", "wood_planks", rough=0.7, tint=(0.35, 0.55, 0.42))
M_VIDRO = mat_flat("vidro_janela", (0.9, 0.62, 0.3), rough=0.35, emit=(1.0, 0.62, 0.28), emit_str=1.2)
M_FERRO = mat_flat("vn_ferro", (0.05, 0.05, 0.06), rough=0.45, metal=0.8)
M_GELO = mat_flat("vn_gelo", (0.75, 0.88, 0.98), rough=0.08, alpha=0.75)
M_PINHO = mat_flat("vn_pinho", (0.025, 0.075, 0.04), rough=0.9)
M_TRONCO = mat_foto("vn_tronco", "bark_brown_01", rough=0.9)
M_LAMPADA = mat_flat("vn_lampiao_luz", (1.0, 0.75, 0.4), rough=0.3, emit=(1.0, 0.7, 0.35), emit_str=1.5)
M_PLACA = mat_flat("placa_regra_face", (0.85, 0.75, 0.55), rough=0.8)


def cx(name, mn, mx, mat, bev=0.06, c=None, uv=4.0):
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


# ---------------------------------------------------------------- casas
def casa(idx, x, y, rot, larg, prof, andares, reboco, chamine=True):
    """Casa enxaimel construída na origem, frente para -Y local, depois girada/posicionada."""
    H1 = 8.6
    h = H1 * andares
    hx, hy = larg / 2, prof / 2
    P = []
    corpo = cx(f"casa{idx}_corpo", (-hx, -hy, 0), (hx, hy, h), reboco, bev=0.05, uv=8)
    P.append(corpo)
    # base de pedra
    P.append(cx(f"casa{idx}_base", (-hx - 0.25, -hy - 0.25, 0), (hx + 0.25, hy + 0.25, 1.4), M_TIJOLO, bev=0.08, uv=4))
    vigas = []
    e = 0.35  # espessura que sai da parede
    for face_y, sgn in ((-hy, -1), (hy, 1)):
        yo0, yo1 = sorted((face_y, face_y + sgn * e))
        # horizontais (pisos)
        for k in range(andares + 1):
            z = min(k * H1, h - 0.4) if k else 1.4
            vigas.append(((-hx - 0.1, yo0, z), (hx + 0.1, yo1, z + 0.45)))
        # verticais
        nv = max(3, int(larg / 4.2))
        for i in range(nv + 1):
            xx = -hx + larg * i / nv
            vigas.append(((xx - 0.25, yo0, 1.4), (xx + 0.25, yo1, h)))
    for face_x, sgn in ((-hx, -1), (hx, 1)):
        xo0, xo1 = sorted((face_x, face_x + sgn * e))
        for k in range(andares + 1):
            z = min(k * H1, h - 0.4) if k else 1.4
            vigas.append(((xo0, -hy - 0.1, z), (xo1, hy + 0.1, z + 0.45)))
        nv = max(2, int(prof / 4.2))
        for i in range(nv + 1):
            yy = -hy + prof * i / nv
            vigas.append(((xo0, yy - 0.25, 1.4), (xo1, yy + 0.25, h)))
    vb = boxes(f"casa{idx}_vigas", vigas, M_VIGA, C)
    uv_caixa(vb, 3)
    P.append(vb)
    # diagonais (cruz de santo andré) no andar de cima, frente e fundos
    if andares >= 2:
        for face_y, sgn in ((-hy, -1), (hy, 1)):
            for xa in (-hx + 0.4, hx - larg * 0.28):
                L = math.hypot(larg * 0.24, H1 - 1.2)
                for d in (1, -1):
                    o = cx(f"casa{idx}_diag", (-0.22, -0.17, -L / 2), (0.22, 0.17, L / 2), M_VIGA, bev=0.03, uv=3)
                    o.location = (xa + larg * 0.12, face_y + sgn * 0.17, H1 + H1 / 2)
                    o.rotation_euler = (0, d * math.atan2(larg * 0.24, H1 - 1.2), 0)
                    P.append(o)
    # porta
    P.append(cx(f"casa{idx}_porta", (-1.9, -hy - 0.45, 1.4), (1.9, -hy + 0.1, 8.0), M_TABUA, bev=0.05, uv=4))
    P.append(cx(f"casa{idx}_batente", (-2.3, -hy - 0.55, 1.4), (2.3, -hy - 0.05, 8.5), M_VIGA, bev=0.05, uv=3))
    P[-2].location.y -= 0.05
    # degrau de pedra + neve
    P.append(cx(f"casa{idx}_degrau", (-3.0, -hy - 2.2, 0), (3.0, -hy - 0.2, 0.9), M_TIJOLO, bev=0.12, uv=4))
    # janelas: frente e lados; 2 por andar
    jan = []
    for k in range(andares):
        z0 = k * H1 + (3.6 if k == 0 else 2.0)
        xs = [-hx * 0.62, hx * 0.62] if k == 0 else [-hx * 0.62, 0.0, hx * 0.62] if larg > 15 else [-hx * 0.55, hx * 0.55]
        for xx in xs:
            if k == 0 and abs(xx) < 3.5:
                continue
            jan.append((xx, -hy, z0, 0))
        jan.append((hx, 0.0, z0, 90))
        jan.append((-hx, 0.0, z0, -90))
        jan.append((0.0, hy, z0, 180))
    for j, (xx, yy, z0, ang) in enumerate(jan):
        w, hj = 2.6, 3.4
        grp = []
        grp.append(cx(f"j{idx}_{j}_vidro", (-w / 2, -0.12, 0), (w / 2, 0.05, hj), M_VIDRO, bev=0.0))
        grp.append(cx(f"j{idx}_{j}_moldura", (-w / 2 - 0.35, -0.45, -0.35), (w / 2 + 0.35, -0.1, 0.0), M_VIGA, bev=0.04, uv=3))
        grp.append(cx(f"j{idx}_{j}_verga", (-w / 2 - 0.35, -0.45, hj), (w / 2 + 0.35, -0.1, hj + 0.4), M_VIGA, bev=0.04, uv=3))
        grp.append(cx(f"j{idx}_{j}_cruz_v", (-0.12, -0.25, 0), (0.12, -0.1, hj), M_VIGA, bev=0.0, uv=3))
        grp.append(cx(f"j{idx}_{j}_cruz_h", (-w / 2, -0.25, hj * 0.55 - 0.12), (w / 2, -0.1, hj * 0.55 + 0.12), M_VIGA, bev=0.0, uv=3))
        # venezianas abertas presas na parede
        for s in (-1, 1):
            grp.append(cx(f"j{idx}_{j}_ven", (s * (w / 2 + 0.4), -0.42, 0), (s * (w / 2 + 0.4 + w / 2), -0.18, hj), M_TABUA_VERDE, bev=0.04, uv=2.5))
        # neve no peitoril
        grp.append(cx(f"j{idx}_{j}_neve", (-w / 2 - 0.4, -0.95, -0.05), (w / 2 + 0.4, -0.1, 0.35), M_NEVE, bev=0.15, uv=6))
        g = juntar(grp, f"casa{idx}_janela{j}")
        a = math.radians(ang)
        g.rotation_euler = (0, 0, a)
        nx, ny = math.sin(a), -math.cos(a)
        g.location = (xx + nx * 0.0, yy, z0)
        P.append(g)
    # telhado (cumeeira ao longo de X) + neve por cima
    alt = prof * 0.42
    tel = telhado_duas_aguas(f"casa{idx}_telhado", -hx, hx, -hy, hy, h, alt, 1.6, M_ARDOSIA, C, esp=0.5)
    uv_caixa(tel, 6); P.append(tel)
    neve = telhado_duas_aguas(f"casa{idx}_neve_telhado", -hx + 0.1, hx - 0.1, -hy + 0.2, hy - 0.2, h + 0.5, alt, 1.5, M_NEVE, C, esp=0.9)
    uv_caixa(neve, 8); bevel(neve, 0.35, 3, harden=False); P.append(neve)
    # empena (triângulo de reboco nas laterais)
    for xs in (-hx, hx):
        pts = [(-hy, h), (hy, h), (0, h + alt)]
        emp = poly_prism(f"casa{idx}_empena", pts, xs - 0.05 if xs < 0 else xs - 0.3, xs + 0.3 if xs < 0 else xs + 0.05, reboco, C, axis="X")
        uv_caixa(emp, 8); P.append(emp)
    # pingentes nas beiradas
    zb = h - 1.6 * alt / hy
    P.append(pingentes(f"casa{idx}_ping_f", -hx - 1.2, hx + 1.2, -hy - 1.55, zb + 0.1, M_GELO, C, n=int(larg * 1.1), seed=idx))
    P.append(pingentes(f"casa{idx}_ping_t", -hx - 1.2, hx + 1.2, hy + 1.55, zb + 0.1, M_GELO, C, n=int(larg * 0.8), seed=idx + 50))
    if chamine:
        cxp = hx * 0.45 * (1 if idx % 2 else -1)
        P.append(cx(f"casa{idx}_chamine", (cxp - 1.2, 0.8, h), (cxp + 1.2, 3.2, h + alt + 4.0), M_TIJOLO, bev=0.05, uv=4))
        P.append(cx(f"casa{idx}_chamine_topo", (cxp - 1.45, 0.55, h + alt + 4.0), (cxp + 1.45, 3.45, h + alt + 4.5), M_TIJOLO, bev=0.05, uv=4))
        P.append(tampa_neve(f"casa{idx}_chamine_neve", (cxp - 1.45, 0.55, h + alt + 4.5), (cxp + 1.45, 3.45, 0), 0.5, M_NEVE, C, sobra=0.1))
    # montes de neve encostados nas paredes
    for k in range(5):
        lado = rnd.choice(((0, 1), (1, 0), (-1, 0), (0, 1)))
        px = rnd.uniform(-hx, hx) if lado[0] == 0 else lado[0] * (hx + 0.6)
        py = hy + 0.8 if lado == (0, 1) else rnd.uniform(-hy, hy)
        P.append(bola(f"casa{idx}_monte{k}", (px, py, 0), rnd.uniform(1.6, 2.8), M_NEVE, C, escala=(1.6, 1.0, 0.55), sub=3, amp=0.18, seed=idx * 7 + k, achatar_base=0.0))
    ob = juntar(P, f"casa_{idx}")
    uv_caixa_skip = None
    ob.rotation_euler = (0, 0, rot)
    ob.location = (x, y, 0)
    return ob


def pinheiro(name, x, y, alt, seed):
    """Pinheiro com galhos em leque (camadas de ramos caídos com pontas irregulares) e neve acumulada em cima."""
    r = random.Random(seed)
    P = [cyl(f"{name}_tronco", 0, 0, 0, alt * 0.9, alt * 0.045, alt * 0.01, M_TRONCO, C, seg=10)]
    uv_caixa(P[0], 3)
    bmv = bmesh.new(); bmn = bmesh.new()
    camadas = 9
    for i in range(camadas):
        t = i / (camadas - 1)
        z = alt * (0.14 + 0.8 * t)
        R = alt * (0.36 * (1 - t) ** 1.05 + 0.035)
        nr = max(5, int(12 * (1 - t)) + 5)
        for k in range(nr):
            a = math.tau * k / nr + r.uniform(-0.2, 0.2) + i * 0.4
            L = R * r.uniform(0.8, 1.1)
            w = L * 0.42
            caida = L * r.uniform(0.35, 0.5)
            # ramo = pirâmide achatada (base no tronco, ponta para fora e para baixo)
            ca, sa = math.cos(a), math.sin(a)
            def P3(u, v, h):  # u = para fora, v = lateral, h = altura
                return (u * ca - v * sa, u * sa + v * ca, z + h)
            g = [bmv.verts.new(P3(0, -w * 0.5, 0.25 * L)), bmv.verts.new(P3(0, w * 0.5, 0.25 * L)),
                 bmv.verts.new(P3(L, 0, -caida)), bmv.verts.new(P3(L * 0.35, 0, -caida * 0.2 - 0.12 * L)),
                 bmv.verts.new(P3(L * 0.45, -w * 0.62, -caida * 0.45)), bmv.verts.new(P3(L * 0.45, w * 0.62, -caida * 0.45))]
            for f in ((0, 4, 2), (0, 2, 5, 1), (0, 1, 3), (0, 3, 4), (1, 5, 3), (4, 3, 2), (3, 5, 2)):
                try: bmv.faces.new([g[q] for q in f])
                except ValueError: pass
            # neve no dorso do ramo
            if r.random() < 0.85:
                e = 0.06 * L + 0.05
                n = [bmn.verts.new(P3(L * 0.08, -w * 0.32, 0.25 * L * 0.8 + e)), bmn.verts.new(P3(L * 0.08, w * 0.32, 0.25 * L * 0.8 + e)),
                     bmn.verts.new(P3(L * 0.82, 0, -caida * 0.78 + e)), bmn.verts.new(P3(L * 0.45, -w * 0.45, -caida * 0.4 + e)),
                     bmn.verts.new(P3(L * 0.45, w * 0.45, -caida * 0.4 + e)), bmn.verts.new(P3(L * 0.45, 0, -caida * 0.3 + e * 2.4))]
                for f in ((0, 3, 5, 1), (1, 5, 4), (3, 2, 5), (5, 2, 4), (0, 1, 4, 2, 3)):
                    try: bmn.faces.new([n[q] for q in f])
                    except ValueError: pass
    bmesh.ops.recalc_face_normals(bmv, faces=bmv.faces)
    bmesh.ops.recalc_face_normals(bmn, faces=bmn.faces)
    P.append(mesh_obj(f"{name}_galhos", bmv, M_PINHO, C, smooth=False))
    nv = mesh_obj(f"{name}_neve_galhos", bmn, M_NEVE, C, smooth=True); uv_caixa(nv, 5); P.append(nv)
    P.append(bola(f"{name}_base", (0, 0, 0), alt * 0.24, M_NEVE, C, escala=(1.3, 1.3, 0.22), sub=3, amp=0.15, seed=seed, achatar_base=0.0))
    o = juntar(P, name)
    o.location = (x, y, 0)
    o.rotation_euler = (0, 0, r.uniform(0, 6.28))
    return o


def lampiao(name, x, y):
    P = [cyl(f"{name}_poste", 0, 0, 0, 11, 0.28, 0.2, M_FERRO, C, seg=10),
         cyl(f"{name}_pe", 0, 0, 0, 0.9, 0.6, 0.45, M_FERRO, C, seg=10),
         cx(f"{name}_braco", (-0.1, -0.1, 10.6), (2.2, 0.1, 10.85), M_FERRO, bev=0.0)]
    P.append(cx(f"{name}_luz", (1.5, -0.55, 8.6), (2.6, 0.55, 10.3), M_LAMPADA, bev=0.05))
    P.append(cyl(f"{name}_chapeu", 2.05, 0, 10.3, 11.0, 0.95, 0.15, M_FERRO, C, seg=4))
    P.append(cyl(f"{name}_chapeu_neve", 2.05, 0, 10.55, 11.15, 0.8, 0.12, M_NEVE, C, seg=4))
    P.append(cx(f"{name}_fundo", (1.4, -0.65, 8.4), (2.7, 0.65, 8.65), M_FERRO, bev=0.0))
    o = juntar(P, name)
    o.location = (x, y, 0)
    return o


def placa(name, x, y, rot):
    P = []
    for s in (-1, 1):
        p = cx(f"{name}_poste{s}", (s * 6.2 - 0.45, -0.45, 0), (s * 6.2 + 0.45, 0.45, 13.5), M_VIGA, bev=0.08, uv=3)
        P.append(p)
        P.append(tampa_neve(f"{name}_neve_poste{s}", (s * 6.2 - 0.45, -0.45, 13.5), (s * 6.2 + 0.45, 0.45, 0), 0.4, M_NEVE, C, sobra=0.12))
    P.append(cx(f"{name}_moldura", (-6.6, -0.35, 5.6), (6.6, 0.35, 12.6), M_TABUA, bev=0.12, uv=4))
    P.append(tampa_neve(f"{name}_neve_topo", (-6.6, -0.35, 12.6), (6.6, 0.35, 0), 0.55, M_NEVE, C, sobra=0.2))
    P.append(bola(f"{name}_monte", (0, 0, 0), 4.5, M_NEVE, C, escala=(1.8, 0.8, 0.35), sub=3, amp=0.15, seed=9, achatar_base=0.0))
    o = juntar(P, name)
    # face com o texto (UV 0..1, frente -Y)
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in ((-6.1, -0.37, 6.0), (6.1, -0.37, 6.0), (6.1, -0.37, 12.2), (-6.1, -0.37, 12.2))]
    f = bm.faces.new(vs)
    uvl = bm.loops.layers.uv.new("UVMap")
    for lp, uv in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lp[uvl].uv = uv
    face = mesh_obj("placa_regra_face", bm, M_PLACA, C)
    for ob in (o, face):
        ob.location = (x, y, 0); ob.rotation_euler = (0, 0, rot)
    return o


# ---------------------------------------------------------------- terreno
def terreno():
    bm = bmesh.new()
    N = 90; S = 420.0
    vs = {}
    for i in range(N + 1):
        for j in range(N + 1):
            x = -S / 2 + S * i / N; y = -S / 2 + S * j / N
            d = math.hypot(x, y)
            z = 0.6 * ruido(Vector((x, y, 0)), 0.03, 3, 3.0)
            if abs(x) > 34 or y < -40:   # fora da rua: neve mais alta e ondulada
                z += 1.2 + 1.4 * ruido(Vector((x, y, 0)), 0.015, 3, 7.0)
            if d > 150:
                z += (d - 150) * 0.12
            if abs(x) < 22 and -30 < y < 30 or (abs(x) < 9 and y > 20):
                z = min(z, 0.15)
            vs[i, j] = bm.verts.new((x, y, z - 0.25))
    for i in range(N):
        for j in range(N):
            bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
    o = mesh_obj("terreno_neve", bm, M_NEVE, C, smooth=True)
    uv_mundo(o, 18, "xy")
    # calçamento da praça (disco irregular) e da rua
    bm = bmesh.new()
    pts = []
    for k in range(48):
        a = math.tau * k / 48
        r = 22 + 1.2 * math.sin(a * 5) + 0.8 * math.sin(a * 11)
        pts.append(bm.verts.new((r * math.cos(a), r * math.sin(a), 0.02)))
    bm.faces.new(pts)
    praca = mesh_obj("praca_calcamento", bm, M_PEDRA, C)
    uv_mundo(praca, 9, "xy")
    rua = plane("rua_calcamento", (-8, 18), (8, 210), 0.02, M_PEDRA, C)
    uv_mundo(rua, 9, "xy")
    # manchas de neve pisada sobre a pedra
    for k in range(14):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(6, 20)
        bola(f"mancha_neve{k}", (r * math.cos(a), r * math.sin(a), 0.0), rnd.uniform(1.5, 3.5), M_NEVE, C,
             escala=(1.8, 1.1, 0.06), sub=3, amp=0.25, seed=k, achatar_base=0.0)
    for k in range(6):
        x = rnd.choice((-1, 1)) * rnd.uniform(5, 8); y = rnd.uniform(25, 200)
        bola(f"mancha_rua{k}", (x, y, 0.0), rnd.uniform(1.5, 3.5), M_NEVE, C, escala=(1.0, 2.2, 0.08), sub=3, amp=0.25, seed=k + 40, achatar_base=0.0)


def construir():
    terreno()
    # casas em volta da praça (viradas para o centro) e ao longo da rua norte
    i = 0
    ring = [(-40, -8), (-36, 18), (36, 18), (40, -8), (-30, -36), (-6, -44), (22, -40), (44, -30)]
    for (x, y) in ring:
        rot = math.atan2(-x, y)   # frente (-Y local) apontando para o centro
        rot = math.atan2(x, -y) + math.pi
        ang = math.atan2(-y, -x)  # direção para o centro
        rot = ang - math.pi / 2 + math.pi
        casa(i, x, y, ang + math.pi / 2, rnd.uniform(14, 18), rnd.uniform(11, 13), rnd.choice((2, 2, 3)),
             rnd.choice((M_REBOCO, M_REBOCO2, M_REBOCO3, M_REBOCO))); i += 1
    for k in range(9):
        y = 40 + k * 19
        for s in (-1, 1):
            casa(i, s * (22 + rnd.uniform(0, 3)), y, -s * math.pi / 2, rnd.uniform(13, 16), rnd.uniform(11, 12.5),
                 rnd.choice((2, 2, 3)), rnd.choice((M_REBOCO, M_REBOCO2, M_REBOCO3))); i += 1
    # pinheiro antigo da praça (onde ficava a árvore de Natal)
    pinheiro("pinheiro_praca", 0, 0, 34, 1)
    # cerca de pedra baixa em volta do pinheiro
    for k in range(16):
        a = math.tau * k / 16
        bola(f"pedra_canteiro{k}", (7 * math.cos(a), 7 * math.sin(a), 0), 1.1, M_TIJOLO, C, escala=(1.2, 1, 0.7), sub=2, amp=0.2, seed=k + 3, achatar_base=0.0)
    # pinheiros em volta da vila
    k = 0
    for _ in range(90):
        x = rnd.uniform(-200, 200); y = rnd.uniform(-200, 210)
        if abs(x) < 34 and y > -20 or math.hypot(x, y) < 58:
            continue
        pinheiro(f"pinheiro_{k}", x, y, rnd.uniform(18, 34), k + 10); k += 1
    # lampiões
    j = 0
    for a in range(0, 360, 60):
        r = 18
        lampiao(f"lampiao_{j}", r * math.cos(math.radians(a + 30)), r * math.sin(math.radians(a + 30))); j += 1
    for y in range(40, 200, 28):
        for s in (-1, 1):
            lampiao(f"lampiao_{j}", s * 11, y); j += 1
    # placa da regra na entrada da praça (de frente para o sul, -Y)
    placa("placa_regra", 12, -20, 0.25)


construir()
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
