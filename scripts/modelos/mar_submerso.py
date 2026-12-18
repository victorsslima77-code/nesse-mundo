"""Mar do lado de fora da muralha_gigante (episódio "A muralha"): oceano em z 92 até o horizonte com prédios
afundados (só os andares de cima para fora). Mesma origem da praca_festival / muralha_gigante.
Versão "vazio": esconda tudo que começa com `ms_vida_` e deixe `ms_janela_luz` apagada (emissivo 0).
Versão "habitado": mostre `ms_vida_*` e acenda `ms_janela_luz` (~2,5) e `ms_vida_lanterna` (~4)."""
import bpy, os, sys, argparse, math, bmesh, random
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "mar_submerso"
NOME_COLECAO = "CENARIO_MAR_SUBMERSO"
CATALOGO = "Cenarios"
DESCRICAO = ("Oceano em z 92 em volta da muralha_gigante com 30 prédios afundados (topos de z 97 a 140) e skyline distante; "
             "camada de vida nos telhados (ms_vida_*: varais, hortas, barracas, pontes e escadas de corda, cordas até a "
             "água, barcos, lanternas e feira flutuante) para alternar entre mundo vazio e habitado.")
TAGS = ("mar", "predios", "submerso", "telhados", "enchente", "veneza")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
rnd = random.Random(11)

MAR = 92.0
ZB = 40.0                       # pé dos prédios (submerso)


def add_box(bm, mn, mx, mi=0):
    vs = [bm.verts.new((x, y, z)) for z in (mn[2], mx[2]) for y in (mn[1], mx[1]) for x in (mn[0], mx[0])]
    for f in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)):
        bm.faces.new([vs[i] for i in f]).material_index = mi


def add_obox(bm, c, s, rz, mi=0, rx=0.0):
    t = bmesh.ops.create_cube(bm, size=1.0)
    M = Matrix.Translation(Vector(c)) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(rx, 4, "X") @ Matrix.Diagonal((*s, 1))
    for v in t["verts"]:
        v.co = M @ v.co
    for f in {f for v in t["verts"] for f in v.link_faces}:
        f.material_index = mi


def add_cyl(bm, c, r, h, mi=0, seg=12):
    t = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    for v in t["verts"]:
        v.co += Vector((c[0], c[1], c[2] + h / 2))
    for f in {f for v in t["verts"] for f in v.link_faces}:
        f.material_index = mi


def add_tube(bm, pts, r, mi=0, n=5):
    for a, b in zip(pts[:-1], pts[1:]):
        d = b - a
        if d.length < 1e-4:
            continue
        z = d.normalized(); x = z.orthogonal().normalized(); y = z.cross(x)
        ring = [[bm.verts.new(p + (x * math.cos(2 * math.pi * i / n) + y * math.sin(2 * math.pi * i / n)) * r) for i in range(n)] for p in (a, b)]
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((ring[0][i], ring[0][j], ring[1][j], ring[1][i])).material_index = mi


def catenaria(a, b, sag, n=14):
    return [a.lerp(b, i / n) - Vector((0, 0, sag * math.sin(math.pi * i / n))) for i in range(n + 1)]


def barco(bm, c, ang, L=7.0, mi_casco=0, mi_borda=1, mi_banco=2):
    """Barquinho a remo: casco por seções (meia elipse), borda e 2 bancos."""
    M = Matrix.Translation(Vector(c)) @ Matrix.Rotation(ang, 4, "Z")
    secs = []
    N = 10
    for i in range(N + 1):
        u = i / N; x = (u - 0.5) * L
        w = 1.25 * math.sin(math.pi * u) ** 0.6 + 0.05
        h = 0.9 * (0.55 + 0.45 * math.sin(math.pi * u) ** 0.5)
        zt = 0.55 + 0.35 * abs(u - 0.5) * 2
        ring = []
        for k in range(9):
            t = math.pi * k / 8
            ring.append(bm.verts.new(M @ Vector((x, -w * math.cos(t), zt - h * math.sin(t)))))
        secs.append(ring)
    for a, b in zip(secs[:-1], secs[1:]):
        for k in range(8):
            bm.faces.new((a[k], b[k], b[k + 1], a[k + 1])).material_index = mi_casco
    for s in (secs[0], secs[-1]):
        bm.faces.new(s).material_index = mi_casco
    for sx in (-0.15, 0.2):
        add_obox(bm, M @ Vector((sx * L, 0, 0.45)), (0.5, 2.0, 0.12), ang, mi_banco)


def construir(C):
    fach = [mat_pbr("ms_fachada_concreto", "concrete", tile=8, tint=(0.86, 0.84, 0.8), tint_fac=0.5),
            mat_pbr("ms_fachada_reboco", "white_plaster_rough_01", tile=8, tint=(0.93, 0.85, 0.72), tint_fac=0.6),
            mat_pbr("ms_fachada_tijolo", "red_brick", tile=8),
            mat_pbr("ms_fachada_azul", "white_plaster_rough_01", tile=8, tint=(0.62, 0.74, 0.82), tint_fac=0.8),
            mat_flat("ms_fachada_vidro", (0.22, 0.36, 0.45), rough=0.12, metal=0.4, spec=0.8, noise=0.12)]
    limo = mat_pbr("ms_limo", "concrete", tile=8, tint=(0.2, 0.3, 0.24), tint_fac=0.95, val=0.6)
    molhado = mat_pbr("ms_molhado", "concrete", tile=8, tint=(0.38, 0.4, 0.36), tint_fac=0.9, val=0.65, rough_add=-0.3)
    janela = mat_flat("ms_janela", (0.05, 0.07, 0.09), rough=0.15, spec=0.8)
    janela_luz = mat_flat("ms_janela_luz", (0.08, 0.08, 0.07), rough=0.2, emit=(1.0, 0.78, 0.45), emit_str=0.0)
    teto = mat_pbr("ms_telhado", "concrete_pavement", tile=6, val=0.9)
    metal = mat_flat("ms_metal", (0.32, 0.34, 0.36), rough=0.45, metal=0.6)
    borda = mat_flat("ms_borda", (0.82, 0.8, 0.76), rough=0.7)
    agua = mat_flat("ms_agua", (0.03, 0.2, 0.27), rough=0.06, spec=0.8)
    longe = mat_flat("ms_longe", (0.5, 0.56, 0.6), rough=0.8, noise=0.15)
    # vida
    madeira = mat_pbr("ms_vida_madeira", "weathered_planks", tile=3)
    corda = mat_flat("ms_vida_corda", (0.62, 0.47, 0.28), rough=0.8)
    verde = mat_flat("ms_vida_verde", (0.2, 0.55, 0.18), rough=0.7, noise=0.25)
    terra = mat_flat("ms_vida_terra", (0.25, 0.17, 0.1), rough=0.9)
    lonas = [mat_flat(n, c, rough=0.75) for n, c in (("ms_vida_lona_laranja", (0.95, 0.45, 0.1)), ("ms_vida_lona_azul", (0.15, 0.4, 0.8)),
                                                      ("ms_vida_lona_vermelha", (0.8, 0.15, 0.12)), ("ms_vida_lona_amarela", (0.95, 0.78, 0.15)))]
    roupas = [mat_flat(f"ms_vida_roupa_{i}", c, rough=0.8) for i, c in enumerate(((0.9, 0.9, 0.88), (0.85, 0.2, 0.25), (0.2, 0.5, 0.85), (0.95, 0.75, 0.2), (0.3, 0.7, 0.35)))]
    lanterna = mat_flat("ms_vida_lanterna", (1.0, 0.85, 0.55), emit=(1.0, 0.7, 0.35), emit_str=0.5)
    casco = mat_flat("ms_vida_casco", (0.55, 0.3, 0.15), rough=0.6, noise=0.15)
    casco2 = mat_flat("ms_vida_casco_azul", (0.15, 0.4, 0.6), rough=0.6)
    VIDA = [madeira, corda, verde, terra] + lonas + roupas + [lanterna, casco, casco2, metal]
    vi = {m.name: i for i, m in enumerate(VIDA)}

    # ---- água de referência (no three.js vira água animada) ----
    bm = bmesh.new(); n = 192; a_in = []; a_out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        a_in.append(bm.verts.new((186 * math.cos(t), 186 * math.sin(t), MAR)))
        a_out.append(bm.verts.new((4000 * math.cos(t), 4000 * math.sin(t), MAR)))
    for k in range(n):
        q = (k + 1) % n
        bm.faces.new((a_in[k], a_out[k], a_out[q], a_in[q]))
    mesh_obj("ms_agua", bm, agua, C)

    # ---- posições: grupo sul (resgate e feira) + espalhados ----
    lugares = [(-150, -250), (-75, -262), (5, -255), (85, -262), (160, -248),
               (-115, -330), (-30, -340), (55, -335), (135, -325),
               (-70, -415), (25, -420), (110, -405)]
    while len(lugares) < 30:
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(270, 1300)
        x, y = r * math.cos(a), r * math.sin(a)
        if all((x - p[0]) ** 2 + (y - p[1]) ** 2 > 110 ** 2 for p in lugares):
            lugares.append((x, y))
    predios = []
    for i, (cx, cy) in enumerate(lugares):
        sul = i < 12
        w, d = rnd.uniform(22, 32), rnd.uniform(20, 30)
        top = rnd.uniform(112, 150) if sul else rnd.uniform(100, 185)
        rot = rnd.uniform(-0.25, 0.25) + (math.atan2(cy, cx) if not sul else 0)
        tilt = 0.0 if sul or rnd.random() < 0.6 else rnd.uniform(-0.07, 0.07)
        M = Matrix.Translation((cx, cy, 0)) @ Matrix.Rotation(rot, 4, "Z") @ Matrix.Rotation(tilt, 4, "X")
        fm = rnd.randrange(5)
        bm = bmesh.new()
        hx, hy = w / 2, d / 2
        add_box(bm, (-hx, -hy, ZB), (hx, hy, MAR - 6), 0)
        add_box(bm, (-hx, -hy, MAR - 6), (hx, hy, MAR + 3), 1)
        add_box(bm, (-hx, -hy, MAR + 3), (hx, hy, top), 2)
        quebrado = (not sul) and rnd.random() < 0.35
        # cornija + parapeito do telhado
        add_box(bm, (-hx - 0.6, -hy - 0.6, top), (hx + 0.6, hy + 0.6, top + 0.8), 6)
        for (a0, a1) in (((-hx - 0.6, -hy - 0.6), (hx + 0.6, -hy + 0.4)), ((-hx - 0.6, hy - 0.4), (hx + 0.6, hy + 0.6)),
                         ((-hx - 0.6, -hy - 0.6), (-hx + 0.4, hy + 0.6)), ((hx - 0.4, -hy - 0.6), (hx + 0.6, hy + 0.6))):
            if quebrado and a0[0] > 0 and a0[1] < 0:
                continue
            add_box(bm, (a0[0], a0[1], top + 0.8), (a1[0], a1[1], top + 2.4), 6)
        add_box(bm, (-hx + 0.4, -hy + 0.4, top + 0.6), (hx - 0.4, hy - 0.4, top + 0.85), 5)       # laje
        # janelas (andares de 6) + peitoris
        z = MAR - 4.0
        while z + 3.4 < top - 1:
            for side in range(4):
                L = w if side < 2 else d
                k = int(L // 5.2)
                for j in range(k):
                    u = -L / 2 + (j + 0.5) * L / k
                    mi = 4 if rnd.random() < 0.4 else 3
                    if side == 0: add_box(bm, (u - 1.2, -hy - 0.15, z), (u + 1.2, -hy + 0.1, z + 3.0), mi); add_box(bm, (u - 1.5, -hy - 0.45, z - 0.3), (u + 1.5, -hy, z), 6)
                    if side == 1: add_box(bm, (u - 1.2, hy - 0.1, z), (u + 1.2, hy + 0.15, z + 3.0), mi); add_box(bm, (u - 1.5, hy, z - 0.3), (u + 1.5, hy + 0.45, z), 6)
                    if side == 2: add_box(bm, (-hx - 0.15, u - 1.2, z), (-hx + 0.1, u + 1.2, z + 3.0), mi); add_box(bm, (-hx - 0.45, u - 1.5, z - 0.3), (-hx, u + 1.5, z), 6)
                    if side == 3: add_box(bm, (hx - 0.1, u - 1.2, z), (hx + 0.15, u + 1.2, z + 3.0), mi); add_box(bm, (hx, u - 1.5, z - 0.3), (hx + 0.45, u + 1.5, z), 6)
            z += 6.0
        # equipamentos do telhado
        add_box(bm, (-hx + 2, hy - 9, top + 0.8), (-hx + 9, hy - 2, top + 5.5), 2)                 # casa de máquinas
        add_cyl(bm, (hx - 5, hy - 5, top + 3.2), 2.2, 3.4, 7)                                     # caixa d'água
        for sx in (-1, 1):
            for sy in (-1, 1):
                add_box(bm, (hx - 5 + sx * 1.6 - 0.15, hy - 5 + sy * 1.6 - 0.15, top + 0.8), (hx - 5 + sx * 1.6 + 0.15, hy - 5 + sy * 1.6 + 0.15, top + 3.2), 7)
        add_cyl(bm, (hx - 8, -hy + 4, top + 0.8), 0.12, 9.0, 7, seg=6)                            # antena
        if quebrado:                                                                              # canto desabado
            for k in range(14):
                add_obox(bm, (hx - rnd.uniform(1, 9), -hy + rnd.uniform(1, 9), top + rnd.uniform(0.6, 1.6)),
                         (rnd.uniform(0.8, 2.4), rnd.uniform(0.8, 2.4), rnd.uniform(0.5, 1.4)), rnd.uniform(0, 3), 0)
        for v in bm.verts:
            v.co = M @ v.co
        ob = mesh_obj(f"ms_predio_{i}", bm, [limo, molhado, fach[fm], janela, janela_luz, teto, borda, metal], C)
        predios.append(dict(i=i, M=M, w=w, d=d, top=top, sul=sul, c=Vector((cx, cy, 0)), rot=rot))

    # ---- skyline distante (prédios simples, r 1500–2600) ----
    bm = bmesh.new()
    for k in range(70):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(1500, 2600)
        h = rnd.uniform(MAR + 4, MAR + 60)
        add_obox(bm, (r * math.cos(a), r * math.sin(a), (MAR - 10 + h) / 2), (rnd.uniform(25, 60), rnd.uniform(25, 60), h - MAR + 10), a)
    mesh_obj("ms_skyline", bm, longe, C)

    # ---- VIDA (ms_vida_*): só na versão habitada ----
    def vida_predio(p):
        M, w, d, top = p["M"], p["w"], p["d"], p["top"]
        hx, hy = w / 2, d / 2
        bm = bmesh.new()
        T = top + 0.85
        # varal
        y0 = rnd.uniform(-hy + 4, hy - 6)
        for x in (-hx + 3, -hx + 13):
            add_box(bm, (x - 0.12, y0 - 0.12, T), (x + 0.12, y0 + 0.12, T + 3.6), vi["ms_vida_madeira"])
        add_tube(bm, catenaria(Vector((-hx + 3, y0, T + 3.4)), Vector((-hx + 13, y0, T + 3.4)), 0.35, 6), 0.05, vi["ms_vida_corda"])
        for k in range(5):
            x = -hx + 4.4 + k * 1.8
            hh = rnd.uniform(1.0, 1.7)
            add_box(bm, (x - 0.6, y0 - 0.04, T + 3.2 - hh), (x + 0.6, y0 + 0.04, T + 3.2), vi[f"ms_vida_roupa_{rnd.randrange(5)}"])
        # horta em caixotes
        for k in range(rnd.randint(2, 4)):
            cx, cy = rnd.uniform(-2, hx - 8), rnd.uniform(-hy + 3, -hy + 8)
            add_box(bm, (cx - 1.6, cy - 0.8, T), (cx + 1.6, cy + 0.8, T + 0.9), vi["ms_vida_madeira"])
            add_box(bm, (cx - 1.45, cy - 0.65, T + 0.85), (cx + 1.45, cy + 0.65, T + 0.95), vi["ms_vida_terra"])
            for j in range(5):
                t = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(0.35, 0.55))
                for v in t["verts"]:
                    v.co = Vector((v.co.x, v.co.y, v.co.z * 1.3)) + Vector((cx - 1.1 + j * 0.55, cy + rnd.uniform(-0.3, 0.3), T + 1.3))
                for f in {f for v in t["verts"] for f in v.link_faces}:
                    f.material_index = vi["ms_vida_verde"]
        # barraca de lona
        lm = vi[lonas[rnd.randrange(4)].name]
        bx, by = rnd.uniform(-hx + 4, 2), rnd.uniform(2, hy - 6)
        for sx in (-2.4, 2.4):
            for sy in (-2.0, 2.0):
                add_box(bm, (bx + sx - 0.1, by + sy - 0.1, T), (bx + sx + 0.1, by + sy + 0.1, T + 3.2), vi["ms_vida_madeira"])
        add_obox(bm, (bx, by - 1.05, T + 3.6), (5.2, 2.4, 0.08), 0, lm, rx=0.35)
        add_obox(bm, (bx, by + 1.05, T + 3.6), (5.2, 2.4, 0.08), 0, lm, rx=-0.35)
        # lanternas num fio
        a = Vector((-hx + 1, -hy + 1, T + 4)); b = Vector((hx - 1, hy - 1, T + 4))
        cat = catenaria(a, b, 1.0, 10)
        add_tube(bm, cat, 0.03, vi["ms_vida_corda"])
        for q in cat[1:-1]:
            add_box(bm, q - Vector((0.25, 0.25, 0.6)), q + Vector((0.25, 0.25, -0.1)), vi["ms_vida_lanterna"])
        # escada de corda e cordas descendo até a água, na face virada para a muralha
        para = M.inverted().to_3x3() @ (-p["c"]).normalized()
        if abs(para.x) > abs(para.y):
            sx = math.copysign(1, para.x); fx = sx * (hx + 0.6)
            topos = [Vector((fx, -hy * 0.4, top + 2.4)), Vector((fx, hy * 0.35, top + 2.4))]
            off = Vector((sx * 0.4, 0, 0)); lat = Vector((0, 0.7, 0))
        else:
            sy = math.copysign(1, para.y); fy = sy * (hy + 0.6)
            topos = [Vector((-hx * 0.4, fy, top + 2.4)), Vector((hx * 0.35, fy, top + 2.4))]
            off = Vector((0, sy * 0.4, 0)); lat = Vector((0.7, 0, 0))
        e = topos[0] + off                                                                        # escada de corda
        for s in (-1, 1):
            add_tube(bm, [e + lat * s, Vector((e.x, e.y, MAR - 0.5)) + lat * s + off * 2], 0.07, vi["ms_vida_corda"])
        z = top + 1.6
        while z > MAR + 0.4:
            f = (top + 2.4 - z) / (top + 2.4 - MAR)
            q = Vector((e.x, e.y, z)) + off * 2 * f
            add_box(bm, q - lat - Vector((0.08, 0.08, 0.06)) + lat * 0.0, q + lat + Vector((0.08, 0.08, 0.06)), vi["ms_vida_madeira"])
            z -= 1.1
        c2 = topos[1] + off                                                                       # corda simples
        add_tube(bm, catenaria(c2, Vector((c2.x, c2.y, MAR - 0.3)) + off * 3, 0.0, 8), 0.08, vi["ms_vida_corda"])
        # barco amarrado ao pé
        pe = Vector((c2.x, c2.y, 0)) + off * 9
        barco(bm, (pe.x, pe.y, MAR - 0.35), math.atan2(lat.y, lat.x), 7.0, vi["ms_vida_casco"], vi["ms_vida_madeira"], vi["ms_vida_madeira"])
        for v in bm.verts:
            v.co = M @ v.co
        mesh_obj(f"ms_vida_predio_{p['i']}", bm, VIDA, C)

    for p in predios:
        if p["sul"] or p["c"].length < 700:
            vida_predio(p)

    # pontes de corda entre telhados vizinhos (grupo sul)
    bm = bmesh.new()
    sulp = [p for p in predios if p["sul"]]
    feitas = 0
    for a_ in range(len(sulp)):
        for b_ in range(a_ + 1, len(sulp)):
            pa, pb = sulp[a_], sulp[b_]
            dv = pb["c"] - pa["c"]
            if dv.length > 82 or feitas >= 9:
                continue
            u = dv.normalized()
            A = pa["c"] + u * (max(pa["w"], pa["d"]) / 2 + 0.6); A.z = pa["top"] + 0.9
            B = pb["c"] - u * (max(pb["w"], pb["d"]) / 2 + 0.6); B.z = pb["top"] + 0.9
            cat = catenaria(A, B, 2.5, max(8, int((B - A).length / 0.75)))
            ang = math.atan2(u.y, u.x)
            nrm = Vector((-u.y, u.x, 0))
            for q in cat[1:-1]:
                add_obox(bm, q, (0.62, 2.0, 0.12), ang, vi["ms_vida_madeira"])
            for s in (-1, 1):
                add_tube(bm, [q2 + nrm * s * 1.0 for q2 in cat], 0.05, vi["ms_vida_corda"])
                add_tube(bm, [q2 + nrm * s * 1.0 + Vector((0, 0, 1.6)) for q2 in cat], 0.06, vi["ms_vida_corda"])
            feitas += 1
    mesh_obj("ms_vida_pontes", bm, VIDA, C)

    # feira flutuante: balsas com bancas entre os prédios do sul
    bm = bmesh.new()
    for k in range(9):
        a = 2 * math.pi * k / 9
        cx, cy = -40 + 34 * math.cos(a), -300 + 22 * math.sin(a)
        ang = a + math.pi / 2
        add_obox(bm, (cx, cy, MAR + 0.15), (9, 6, 0.7), ang, vi["ms_vida_madeira"])
        for j in range(3):
            add_cyl(bm, (cx + math.cos(ang) * (j - 1) * 3, cy + math.sin(ang) * (j - 1) * 3, MAR - 0.6), 0.9, 0.9, vi["ms_metal"], seg=10)
        add_obox(bm, (cx, cy, MAR + 1.5), (5, 2.2, 1.8), ang, vi["ms_vida_madeira"])
        lm = vi[lonas[k % 4].name]
        for sx in (-2.4, 2.4):
            for sy in (-1.6, 1.6):
                add_obox(bm, (cx + math.cos(ang) * sx - math.sin(ang) * sy, cy + math.sin(ang) * sx + math.cos(ang) * sy, MAR + 2.6), (0.2, 0.2, 4.2), ang, vi["ms_vida_madeira"])
        add_obox(bm, (cx, cy, MAR + 4.8), (5.6, 4.0, 0.12), ang, lm, rx=0.12)
        for j in range(6):
            t = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.4)
            q = Vector((cx + math.cos(ang) * (j - 2.5) * 0.8, cy + math.sin(ang) * (j - 2.5) * 0.8, MAR + 2.75))
            for v in t["verts"]:
                v.co += q
            for f in {f for v in t["verts"] for f in v.link_faces}:
                f.material_index = vi[["ms_vida_lona_laranja", "ms_vida_verde", "ms_vida_lona_vermelha", "ms_vida_lona_amarela"][j % 4]]
    for k in range(10):                                                                           # barcos soltos
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(10, 60)
        barco(bm, (-40 + r * math.cos(a) * 1.8, -300 + r * math.sin(a), MAR - 0.35), rnd.uniform(0, 6.3), rnd.uniform(6, 8),
              vi["ms_vida_casco"] if k % 2 else vi["ms_vida_casco_azul"], vi["ms_vida_madeira"], vi["ms_vida_madeira"])
    mesh_obj("ms_vida_feira", bm, VIDA, C)

    # ---- câmeras ----
    CC = coll("CAM_MAR_SUBMERSO")
    def cam(nome, pos, alvo, lens=24):
        cd = bpy.data.cameras.new(nome); cd.lens = lens; cd.clip_end = 6000
        o = bpy.data.objects.new(nome, cd); o.location = pos
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        CC.objects.link(o)
    cam("cam_ms_topo_muralha", (4, -178, 107), (0, -500, 90), 20)
    cam("cam_ms_rasante", (-10, -200, 95), (20, -330, 110), 18)
    cam("cam_ms_feira", (60, -250, 104), (-40, -300, 93), 22)
    cam("cam_ms_telhado", (-60, -285, 122), (-30, -340, 112), 20)
    cam("cam_ms_aerea", (380, -700, 320), (0, -250, 92), 22)
    print("[mar] pontes:", feitas, "predios:", len(predios))


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
