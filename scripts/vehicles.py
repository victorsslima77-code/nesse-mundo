exec(open(LIB, encoding="utf-8").read())
SRC = hidden_coll("SRC")
clear_coll("Veiculos")
V = coll("Veiculos")
M_VID = bpy.data.materials["vidro"]
M_PRETO = mat_flat("borracha", (0.02, 0.02, 0.02), rough=0.8)
M_CROMO = mat_flat("cromo", (0.8, 0.8, 0.8), rough=0.15, metal=1.0)
M_AMAR = mat_flat("onibus_amarelo", (0.98, 0.62, 0.02), rough=0.35, coat=0.4)
M_FAROL = mat_flat("farol", (1, 1, 0.95), rough=0.1, emit=(1, 1, 0.9), emit_str=0.5)
M_LANT = mat_flat("lanterna_tras", (0.8, 0.05, 0.03), rough=0.2, emit=(1, 0.1, 0.05), emit_str=0.4)
FONT = sans_font()


def wheel(c, x, y, r=1.6, w=1.2):
    ob = cyl("roda", 0, 0, -w / 2, w / 2, r, None, M_PRETO, c, seg=24)
    ob.location = (x, y, r); ob.rotation_euler = (math.pi / 2, 0, 0)
    hb = cyl("calota", 0, 0, -w / 2 - 0.05, w / 2 + 0.05, r * 0.5, None, M_CROMO, c, seg=16)
    hb.location = (x, y, r); hb.rotation_euler = (math.pi / 2, 0, 0)


def make_bus():
    c = coll("onibus", SRC)
    for ob in list(c.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    L, Wd = 34.0, 9.0   # frente em +X
    box("carroceria", (-L / 2, -Wd / 2, 1.4), (L / 2 - 5, Wd / 2, 10.2), M_AMAR, c, bev=0.7, seg=3)
    box("capo", (L / 2 - 5.5, -Wd / 2 + 0.4, 1.4), (L / 2, Wd / 2 - 0.4, 5.6), M_AMAR, c, bev=0.6, seg=3)
    box("grade", (L / 2 - 0.05, -2.6, 2.2), (L / 2 + 0.15, 2.6, 4.8), M_CROMO, c)
    box("para_choque", (L / 2 - 0.2, -Wd / 2, 1.0), (L / 2 + 0.6, Wd / 2, 2.0), M_PRETO, c, bev=0.15)
    box("para_choque_t", (-L / 2 - 0.6, -Wd / 2, 1.0), (-L / 2 + 0.2, Wd / 2, 2.0), M_PRETO, c, bev=0.15)
    # faixa de janelas com colunas amarelas
    win = [((-L / 2 + 1.5, -Wd / 2 - 0.06, 6.0), (L / 2 - 6.2, Wd / 2 + 0.06, 9.0))]
    box("janelas", *win[0], M_VID, c)
    cols = []
    x = -L / 2 + 1.5
    while x < L / 2 - 6.4:
        cols.append(((x - 0.25, -Wd / 2 - 0.12, 6.0), (x + 0.25, Wd / 2 + 0.12, 9.0)))
        x += 3.05
    boxes("colunas", cols, M_AMAR, c)
    box("parabrisa", (L / 2 - 5.2, -Wd / 2 + 0.6, 5.8), (L / 2 - 4.9, Wd / 2 - 0.6, 9.3), M_VID, c)
    # frisos pretos laterais
    fr = [((-L / 2 + 0.3, -Wd / 2 - 0.1, z), (L / 2 - 5.3, Wd / 2 + 0.1, z + 0.28)) for z in (3.0, 4.6, 5.65)]
    boxes("frisos", fr, M_PRETO, c)
    for sy in (-1, 1):
        box(f"farol{sy}", (L / 2 + 0.05, sy * 3.2 - 0.6, 3.0), (L / 2 + 0.2, sy * 3.2 + 0.6, 4.2), M_FAROL, c)
        box(f"lant{sy}", (-L / 2 - 0.2, sy * 3.4 - 0.5, 7.5), (-L / 2 - 0.05, sy * 3.4 + 0.5, 8.5), M_LANT, c)
        box(f"espelho{sy}", (L / 2 - 1.2, sy * (Wd / 2 + 0.9) - 0.4, 6.5), (L / 2 - 0.9, sy * (Wd / 2 + 0.9) + 0.4, 8.2), M_PRETO, c)
        for x in (L / 2 - 4.5, -L / 2 + 6.5):
            wheel(c, x, sy * (Wd / 2 - 0.4))
        t = text_obj(f"escolar{sy}", "ESCOLAR", 1.3, (-3, sy * (Wd / 2 + 0.07), 3.85),
                     (math.radians(90), 0, 0 if sy < 0 else math.pi), M_PRETO, c, FONT, extrude=0.03)
    box("porta_vid", (L / 2 - 6.4, -Wd / 2 - 0.08, 1.8), (L / 2 - 5.6, -Wd / 2 + 0.2, 9.0), M_VID, c)
    return c


def make_car(name, color, seed):
    c = coll(name, SRC)
    for ob in list(c.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    M = mat_flat(f"pintura_{name}", color, rough=0.25, coat=0.6)
    box("corpo", (-7, -3, 1.0), (7, 3, 3.6), M, c, bev=0.6, seg=3)
    box("cabine", (-4.2, -2.6, 3.4), (2.8, 2.6, 5.6), M_VID, c, bev=0.6, seg=3)
    box("teto", (-3.8, -2.5, 5.3), (2.2, 2.5, 5.8), M, c, bev=0.25)
    for sy in (-1, 1):
        for x in (4.5, -4.5):
            wheel(c, x, sy * 2.7, r=1.25, w=0.9)
        box(f"farol{sy}", (6.95, sy * 2.1 - 0.5, 2.4), (7.1, sy * 2.1 + 0.5, 3.0), M_FAROL, c)
        box(f"lant{sy}", (-7.1, sy * 2.1 - 0.5, 2.4), (-6.95, sy * 2.1 + 0.5, 3.0), M_LANT, c)
    return c


BUS = make_bus()
CARS = [make_car(f"carro{i}", col, i) for i, col in enumerate(
    [(0.7, 0.05, 0.04), (0.05, 0.2, 0.6), (0.85, 0.85, 0.85), (0.25, 0.27, 0.3), (0.1, 0.35, 0.2)])]

# ônibus estacionados em frente à escola e no estacionamento
instance("onibus1", BUS, (45, 6, 0), math.pi, 1.0, V)
instance("onibus2", BUS, (82, 6, 0), math.pi, 1.0, V)
M_ASF = bpy.data.materials["asfalto"]
box("estacionamento", (70, 60, 0), (150, 150, 0.06), M_ASF, V)
stripes = [((74 + i * 9, 95, 0.06), (74.4 + i * 9, 115, 0.09)) for i in range(9)]
boxes("vagas", stripes, bpy.data.materials["tinta_branca"], V)
instance("onibus3", BUS, (110, 75, 0), 0, 1.0, V)
instance("onibus4", BUS, (110, 86, 0), 0, 1.0, V)
rnd = random.Random(3)
for i in range(8):
    instance("carro", CARS[rnd.randrange(5)], (78.5 + i * 9, 105, 0), math.pi / 2 * rnd.choice((1, -1)), 1.0, V)
# carros na rua e nas garagens do bairro
for (x, y, r) in [(-60, -6, 0), (-210, 6, math.pi), (230, -6, 0), (-320, -6, 0), (330, 6, math.pi)]:
    instance("carro_rua", CARS[rnd.randrange(5)], (x, y, 0), r, 1.0, V)
result = {"n": len(V.objects)}
