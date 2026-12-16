exec(open(LIB, encoding="utf-8").read())
SRC = hidden_coll("SRC")
clear_coll("Bairro")
B = coll("Bairro")

M_TIJ = bpy.data.materials["tijolo"]
M_BR = bpy.data.materials["acabamento_branco"]
M_VID = bpy.data.materials["vidro"]
M_PEDRA = bpy.data.materials["pedra_clara"]
M_CALC = bpy.data.materials["calcada"]
M_ASF = bpy.data.materials["asfalto"]
TELHAS = [mat_pbr("telha_cinza", "grey_roof_tiles", tile=6, val=0.55, sat=0.3, bump=0.6),
          mat_pbr("telha_escura", "grey_roof_tiles", tile=6, val=0.38, sat=0.2, bump=0.6),
          mat_pbr("telha_marrom", "grey_roof_tiles", tile=6, tint=(0.55, 0.35, 0.25), val=0.7, bump=0.6)]
SIDING = {k: mat_pbr(f"tabuas_{k}", "white_planks_clean", tile=6, tint=c, tint_fac=1.0, val=1.15, sat=0.3,
                     rot=math.pi / 2, bump=0.7)
          for k, c in {"branca": (1, 1, 0.97), "amarela": (1, 0.9, 0.62), "azul": (0.72, 0.84, 0.95),
                       "verde": (0.76, 0.88, 0.72), "bege": (0.95, 0.86, 0.74)}.items()}
PORTAS = [mat_flat(f"porta_casa{i}", c, rough=0.4, coat=0.3) for i, c in
          enumerate([(0.45, 0.08, 0.06), (0.05, 0.12, 0.3), (0.08, 0.22, 0.12), (0.06, 0.06, 0.06)])]
M_PERS = mat_flat("persiana", (0.06, 0.1, 0.08), rough=0.5)


def gable(name, x0, x1, y0, y1, z0, h, mat_roof, mat_end, c, axis="X", over=1.2):
    """Telhado de duas águas com cumeeira ao longo de 'axis'. Oitões com mat_end."""
    bm = bmesh.new()
    if axis == "X":
        yc = (y0 + y1) / 2
        e0 = [bm.verts.new(p) for p in [(x0, y0, z0), (x0, y1, z0), (x0, yc, z0 + h)]]
        e1 = [bm.verts.new(p) for p in [(x1, y0, z0), (x1, y1, z0), (x1, yc, z0 + h)]]
    else:
        xc = (x0 + x1) / 2
        e0 = [bm.verts.new(p) for p in [(x0, y0, z0), (x1, y0, z0), (xc, y0, z0 + h)]]
        e1 = [bm.verts.new(p) for p in [(x0, y1, z0), (x1, y1, z0), (xc, y1, z0 + h)]]
    f0 = bm.faces.new(e0); f1 = bm.faces.new(e1[::-1])
    bm.faces.new((e0[0], e1[0], e1[1], e0[1]))
    bm.faces.new((e0[0], e0[2], e1[2], e1[0]))
    bm.faces.new((e0[1], e1[1], e1[2], e0[2]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.material_index = 1 if f in (f0, f1) else 0
    ob = mesh_obj(name, bm, [mat_end, mat_end], c)
    # telhado separado (placas com beiral) sobre as águas
    bm = bmesh.new()
    if axis == "X":
        yc = (y0 + y1) / 2
        dz = h / ((y1 - y0) / 2) * over
        pts = [[(x0 - over, y0 - over, z0 - dz), (x1 + over, y0 - over, z0 - dz), (x1 + over, yc, z0 + h), (x0 - over, yc, z0 + h)],
               [(x0 - over, yc, z0 + h), (x1 + over, yc, z0 + h), (x1 + over, y1 + over, z0 - dz), (x0 - over, y1 + over, z0 - dz)]]
    else:
        xc = (x0 + x1) / 2
        dz = h / ((x1 - x0) / 2) * over
        pts = [[(x0 - over, y0 - over, z0 - dz), (xc, y0 - over, z0 + h), (xc, y1 + over, z0 + h), (x0 - over, y1 + over, z0 - dz)],
               [(xc, y0 - over, z0 + h), (x1 + over, y0 - over, z0 - dz), (x1 + over, y1 + over, z0 - dz), (xc, y1 + over, z0 + h)]]
    for quad in pts:
        vs = [bm.verts.new(p) for p in quad]
        bm.faces.new(vs)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    r = mesh_obj(name + "_telha", bm, mat_roof, c)
    sol = r.modifiers.new("esp", "SOLIDIFY"); sol.thickness = 0.45; sol.offset = 1
    return ob


def win_casa(c, x, y, z, rot=0, W=3.2, H=4.8, pers=True):
    """Janela com caixilho branco e persianas; frente voltada para -Y (girada por rot em torno de (x,y))."""
    specs_b, specs_v, specs_p = [], [], []
    f = 0.3
    specs_v.append(((-W / 2, -0.12, 0), (W / 2, -0.02, H)))
    specs_b += [((-W / 2 - f, -0.35, -f), (-W / 2, 0, H + f)), ((W / 2, -0.35, -f), (W / 2 + f, 0, H + f)),
                ((-W / 2, -0.35, H), (W / 2, 0, H + f)), ((-W / 2 - 0.4, -0.55, -f - 0.3), (W / 2 + 0.4, 0, -f)),
                ((-0.07, -0.25, 0), (0.07, -0.1, H)), ((-W / 2, -0.25, H / 2 - 0.08), (W / 2, -0.1, H / 2 + 0.08))]
    if pers:
        specs_p += [((-W / 2 - f - 1.5, -0.25, 0), (-W / 2 - f - 0.05, 0, H)),
                    ((W / 2 + f + 0.05, -0.25, 0), (W / 2 + f + 1.5, 0, H))]
    out = []
    for nm, sp, m in (("jc_b", specs_b, M_BR), ("jc_v", specs_v, M_VID), ("jc_p", specs_p, M_PERS)):
        if not sp:
            continue
        ob = boxes(nm, sp, m, c)
        ob.location = (x, y, z)
        ob.rotation_euler = (0, 0, rot)
        out.append(ob)
    return out


def make_house(name, kind, siding, roof, door, seed):
    c = coll(name, SRC)
    for ob in list(c.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    rnd = random.Random(seed)
    S = SIDING[siding]
    if kind == "A":     # sobrado colonial com varanda
        W, D, H = 24, 16, 17
        box("corpo", (-W / 2, 0, 0), (W / 2, D, H), S, c)
        box("base", (-W / 2 - 0.3, -0.3, 0), (W / 2 + 0.3, D + 0.3, 1.6), M_TIJ, c)
        gable("tel", -W / 2, W / 2, 0, D, H, 7, roof, S, c, axis="X")
        for x in (-7.5, 7.5):
            win_casa(c, x, 0, 2.6); win_casa(c, x, 0, 10.5)
        win_casa(c, 0, 0, 10.5)
        box("porta", (-1.7, -0.25, 1.6), (1.7, 0.05, 8.2), door, c, bev=0.05)
        boxes("porta_mold", [((-2.2, -0.4, 1.6), (-1.7, 0, 8.7)), ((1.7, -0.4, 1.6), (2.2, 0, 8.7)),
                             ((-2.2, -0.4, 8.2), (2.2, 0, 8.7))], M_BR, c)
        # varanda
        box("varanda_piso", (-9, -6, 0), (9, 0, 1.6), M_BR, c, bev=0.05)
        boxes("degraus", [((-2.6, -7.6, 0), (2.6, -6, 0.6)), ((-2.6, -6.8, 0.6), (2.6, -6, 1.1))], M_PEDRA, c)
        boxes("colunas", [((x - 0.35, -5.6, 1.6), (x + 0.35, -4.9, 9.4)) for x in (-8.3, -3, 3, 8.3)], M_BR, c, bev=0.1)
        box("varanda_viga", (-9.2, -6.2, 9.4), (9.2, 0, 10.0), M_BR, c)
        bm = bmesh.new()
        vs = [bm.verts.new(p) for p in [(-9.8, -7, 10.0), (9.8, -7, 10.0), (9.8, 0, 11.8), (-9.8, 0, 11.8)]]
        bm.faces.new(vs)
        r = mesh_obj("varanda_tel", bm, roof, c); s_ = r.modifiers.new("e", "SOLIDIFY"); s_.thickness = 0.35
        boxes("guarda", [((-9, -5.5, 2.2), (-3.3, -5.3, 2.4)), ((3.3, -5.5, 2.2), (9, -5.3, 2.4)),
                         ((-9, -5.5, 4.4), (-3.3, -5.3, 4.6)), ((3.3, -5.5, 4.4), (9, -5.3, 4.6))]
              + [((x - 0.08, -5.48, 1.6), (x + 0.08, -5.32, 4.4)) for x in
                 [-9 + i * 0.6 for i in range(10)] + [3.4 + i * 0.6 for i in range(10)]], M_BR, c)
        cx = rnd.choice((-1, 1)) * (W / 2 - 3)
        box("chamine", (cx - 1.4, D / 2 + 1, H), (cx + 1.4, D / 2 + 3.6, H + 10), M_TIJ, c)
    else:               # casa térrea com oitão para a rua e garagem
        W, D, H = 18, 18, 11
        box("corpo", (-W / 2, 0, 0), (W / 2, D, H), S, c)
        box("base", (-W / 2 - 0.3, -0.3, 0), (W / 2 + 0.3, D + 0.3, 1.2), M_TIJ, c)
        gable("tel", -W / 2, W / 2, 0, D, H, 8, roof, S, c, axis="Y")
        win_casa(c, -5.5, 0, 3.2); win_casa(c, 5.5, 0, 3.2)
        win_casa(c, 0, 0, 12.2, W=2.6, H=3.4, pers=False)
        # garagem ao lado
        box("garagem", (W / 2, 3, 0), (W / 2 + 12, D, 9), S, c)
        gable("tel_g", W / 2, W / 2 + 12, 3, D, 9, 3.5, roof, S, c, axis="X", over=0.8)
        box("portao_g", (W / 2 + 1.5, 2.75, 0), (W / 2 + 10.5, 3.05, 7.2),
            mat_pbr("portao_garagem", "white_planks_clean", tile=5, rot=math.pi / 2, val=1.2, bump=1.0), c)
        box("porta", (-1.6, -0.25, 1.2), (1.6, 0.05, 8.2), door, c, bev=0.05)
        boxes("entrada_cob", [((-2.6, -3.2, 8.6), (2.6, 0, 9.0))], M_BR, c)
        box("calc_garagem", (W / 2 + 1, -14, 0), (W / 2 + 11, 3, 0.08), M_CALC, c)
    box("caminho", (-1.8, -14, 0), (1.8, -6 if kind == "A" else 0, 0.08), M_CALC, c)
    # cerca branca baixa na frente do lote
    pick = []
    for i in range(int(36 / 1.2)):
        x = -18 + i * 1.2
        if abs(x) < 2.4:
            continue
        pick.append(((x - 0.22, -14.2, 0), (x + 0.22, -14.0, 3.0)))
    pick += [((-18, -14.4, 1.0), (-2.4, -14.2, 1.3)), ((2.4, -14.4, 1.0), (18, -14.2, 1.3)),
             ((-18, -14.4, 2.2), (-2.4, -14.2, 2.5)), ((2.4, -14.4, 2.2), (18, -14.2, 2.5))]
    if rnd.random() < 0.7:
        boxes("cerca", pick, M_BR, c)
    return c


VARIANTS = []
combos = [("A", "branca", 0, 0), ("B", "amarela", 1, 1), ("A", "azul", 1, 3), ("B", "verde", 0, 2),
          ("A", "bege", 2, 1), ("B", "branca", 2, 0), ("A", "amarela", 1, 2), ("B", "azul", 0, 3)]
for i, (k, s, r, d) in enumerate(combos):
    VARIANTS.append(make_house(f"casa_{i}", k, s, TELHAS[r], PORTAS[d], i))

TR = [bpy.data.collections[n] for n in ("arvore_a", "arvore_b", "arvore_c", "arvore_d")]
BUSH = bpy.data.collections["arbusto"]
rnd = random.Random(5)
TRANSV = (-140, 140)


def free_x(x, half=22):
    return all(abs(x - t) > 12 + half for t in TRANSV)


def row(y_front, facing, x0, x1, step=40):
    """facing=+1: frente voltada para +Y (casa ao sul da rua)."""
    x = x0
    while x <= x1:
        if free_x(x):
            v = VARIANTS[rnd.randrange(len(VARIANTS))]
            rot = math.pi if facing > 0 else 0
            instance("casa", v, (x + rnd.uniform(-2, 2), y_front, 0), rot, 1.0, B)
            # árvores e arbustos no lote
            for _ in range(rnd.randint(1, 2)):
                dx = rnd.choice((-1, 1)) * rnd.uniform(12, 17)
                dy = -facing * rnd.uniform(-8, 6) + facing * 0
                instance("arv", TR[rnd.randrange(4)], (x + dx, y_front + facing * rnd.uniform(4, 9), 0),
                         rnd.uniform(0, 6), rnd.uniform(0.8, 1.1), B)
            for _ in range(2):
                instance("arb", BUSH, (x + rnd.uniform(-10, 10), y_front - facing * 1.5 + facing * 3.0, 0),
                         rnd.uniform(0, 6), rnd.uniform(0.7, 1.0), B)
        x += step


# rua da escola: lado sul (de frente para a escola)
row(-40, +1, -560, 560)
# lado norte, depois do terreno da escola
row(40, -1, -560, -180); row(40, -1, 180, 560)
# quarteirões de trás (vista aérea)
for yb in (-110, -190, -270):
    plane(f"rua_fundo{yb}", (-600, yb - 30 - 12), (600, yb - 30 + 12), 0.0, M_ASF, B)
    row(yb, -1, -560, 560)
    row(yb - 60, +1, -560, 560)
for yb in (250, 330):
    plane(f"rua_norte{yb}", (-600, yb - 30 - 12), (600, yb - 30 + 12), 0.0, M_ASF, B)
    row(yb, -1, -560, 560)
for yb in (110, 180):
    row(yb, -1, -560, -180); row(yb, -1, 180, 560)

# morros ao longe
M_MORRO = mat_flat("morro", (0.42, 0.62, 0.36), rough=0.9, noise=0.15, noise_scale=0.01)
M_MORRO = mat_flat("morro3", (0.42, 0.62, 0.42), rough=0.95)
plane("chao_longe", (-5000, -5000), (5000, 5000), -0.3, mat_flat("chao_longe", (0.25, 0.48, 0.12), rough=0.9,
      noise=0.2, noise_scale=0.004), B)
for i, (x, y, r, h) in enumerate([(-1400, 2200, 900, 160), (200, 2500, 1100, 200), (1500, 2100, 900, 150),
                                   (-2400, 1500, 900, 170), (2500, 1300, 1000, 160), (-500, 3000, 1300, 260)]):
    sphere(f"morro{i}", (x, y, -h * 0.2), r, M_MORRO, B, sub=4, scale=(1, 0.5, h / r))
# mais árvores pelo bairro (quintais, calçadas e fundos)
for k in range(700):
    x = rnd.uniform(-650, 650); y = rnd.uniform(-420, 520)
    if -180 < x < 180 and -25 < y < 230:
        continue    # terreno da escola tem árvores próprias
    if abs(y) < 24 or any(abs(x - t) < 22 for t in TRANSV):
        continue
    if any(abs(y - (yb - 30)) < 14 for yb in (-110, -190, -270, 250, 330)):
        continue
    instance("arv_b", TR[rnd.randrange(4)], (x, y, 0), rnd.uniform(0, 6.3), rnd.uniform(0.75, 1.2), B)

# fundo do bairro (longe da rua da escola): versão leve das árvores
for o in B.objects:
    if o.name.split(".")[0] in ("arv", "arv_b") and not (abs(o.location.x) <= 200 and -80 <= o.location.y <= 80):
        o.instance_collection = bpy.data.collections[o.instance_collection.name + "_longe"]

result = {"n": len(B.objects)}
