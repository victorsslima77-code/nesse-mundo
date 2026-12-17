"""Arena do Torneio: coliseu circular de pedra sobre um abismo de névoa (episódio "Só um termina").
Uso: blender -b --factory-startup --python scripts/rascunho/arena_torneio.py -- [--saida ...]
Origem no centro do abismo; largada ao sul (−Y), portão ao norte (+Y). Topo do percurso em z = 0."""
import bpy, bmesh, os, sys, math, argparse, random
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "arena_torneio"
NOME_COLECAO = "CENARIO_ARENA_TORNEIO"
CATALOGO = "Cenarios"
DESCRICAO = ("Arena do Torneio: coliseu de pedra (raio 78–124) sobre abismo de névoa; largada ao sul, "
             "plataformas suspensas desmontáveis, ponte de tábuas soltas e portão com placa da regra ao norte")
TAGS = ("arena", "torneio", "coliseu", "abismo", "ponte", "portao")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
random.seed(7)

# ---------------- materiais ----------------
M_FACHADA = mat_pbr("at_fachada", "castle_brick_01", tile=8, val=1.05)
M_DEGRAU = mat_pbr("at_degrau", "stone_wall", tile=10, val=0.95, sat=0.8)
M_PISO = mat_pbr("at_piso", "cobblestone_floor_04", tile=7)
M_ROCHA = mat_pbr("at_rocha", "cliff_side", tile=24, val=0.62, sat=0.55)
M_MADEIRA = mat_pbr("at_madeira", "medieval_wood", tile=4)
M_FERRO = mat_flat("at_ferro", (0.09, 0.085, 0.08), rough=0.45, metal=0.8)
M_OURO = mat_flat("at_ouro", (0.85, 0.62, 0.22), rough=0.35, metal=1.0)
M_CORDA = mat_flat("at_corda", (0.55, 0.42, 0.26), rough=0.85)
M_PLACA = mat_flat("at_placa_face", (0.18, 0.13, 0.09), rough=0.7)   # face UV 0..1: texto no three.js
M_LINHA = mat_flat("at_linha_largada", (0.93, 0.91, 0.86), rough=0.6)
M_FOGO = mat_flat("at_fogo", (1.0, 0.45, 0.1), emit=(1.0, 0.5, 0.12), emit_str=6.0)
M_NEVOA = mat_flat("at_nevoa", (0.3, 0.34, 0.42), rough=1.0, spec=0.0, noise=0.3, noise_scale=0.004)
TOLDOS = [mat_flat(f"at_toldo_{i}", c, rough=0.8) for i, c in enumerate(
    [(0.72, 0.12, 0.1), (0.1, 0.32, 0.65), (0.88, 0.62, 0.12), (0.15, 0.5, 0.25)])]


def origin_to(ob, p):
    """Move a origem do objeto para o ponto p (coordenadas do mundo) sem mexer na malha."""
    from mathutils import Vector as V
    d = V(p) - ob.location
    for v in ob.data.vertices:
        v.co -= d
    ob.location = V(p)
    return ob


def ring(name, r0, r1, z0, z1, mat, a0=0.0, a1=360.0, seg=96, c=C):
    """Anel (ou arco de anel) maciço entre raios r0..r1 e alturas z0..z1; ângulos em graus a partir de +X."""
    bm = bmesh.new()
    full = abs(a1 - a0) >= 360
    n = seg if full else max(2, int(seg * abs(a1 - a0) / 360))
    cols = []
    for i in range(n if full else n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        ca, sa = math.cos(a), math.sin(a)
        cols.append([bm.verts.new((r * ca, r * sa, z)) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1))])
    m = len(cols)
    for i in range(m if full else m - 1):
        A, B = cols[i], cols[(i + 1) % m]
        for k in range(4):
            bm.faces.new((A[k], B[k], B[(k + 1) % 4], A[(k + 1) % 4]))
    if not full:
        bm.faces.new(cols[0][::-1]); bm.faces.new(cols[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat, c)


# ---------------- abismo e névoa ----------------
ring("parede_abismo", 66, 80, -70, 0, M_ROCHA, seg=120)
plane("nevoa_mar", (-1400, -1400), (1400, 1400), -42, M_NEVOA, C, sub=8)
# pilares de rocha ao longe, saindo da névoa (profundidade do fundo)
for i in range(14):
    a = math.radians(i * 360 / 14 + random.uniform(-9, 9))
    r = random.uniform(230, 520); h = random.uniform(20, 110); rb = random.uniform(16, 34)
    cyl(f"pilar_rocha_{i}", r * math.cos(a), r * math.sin(a), -60, h, rb, rb * 0.45, M_ROCHA, C, seg=9, smooth=False)

# ---------------- arquibancada (gap ao norte para o portão) ----------------
GAP = (70, 110)                       # graus: portão ao norte (+Y = 90°)
A0, A1 = GAP[1], GAP[0] + 360
ring("anel_borda", 66, 80, -2, 0, M_PISO, seg=120)          # passarela de pedra na beira do abismo
ring("mureta_borda", 79.2, 80.4, 0, 2.4, M_DEGRAU, A0, A1)  # mureta entre passarela e plateia
for k in range(10):                                          # 10 degraus de plateia
    ring(f"degrau_{k}", 80.4 + k * 4.0, 124, 2.4 + k * 3.2, 2.4 + (k + 1) * 3.2, M_DEGRAU, A0, A1)
ring("fachada", 124, 128, 0, 46, M_FACHADA, A0, A1)
ring("cornija", 123, 129.5, 46, 47.6, M_DEGRAU, A0, A1)
# pilares e arcos da galeria no topo
for i in range(48):
    ang = A0 + (A1 - A0) * (i + 0.5) / 48
    a = math.radians(ang)
    box(f"_pil_{i}", (-1.3, -1.3, 34.4), (1.3, 1.3, 46), M_FACHADA, C, bev=0.15)
    ob = bpy.data.objects[f"_pil_{i}"]; ob.location = (125.5 * math.cos(a), 125.5 * math.sin(a), 0)
    ob.rotation_euler = (0, 0, a)
pils = [o for o in C.objects if o.name.startswith("_pil_")]
for o in pils:
    bpy.context.view_layer.objects.active = o
join(pils, "galeria_pilares")
# toldos coloridos (faixas) presos à cornija, para cor e escala
for i in range(16):
    ang = A0 + (A1 - A0) * (i + 0.5) / 16
    a = math.radians(ang)
    ob = box(f"toldo_{i}", (-0.2, -6, -10), (0.2, 6, 0), TOLDOS[i % 4], C, bev=0.1)
    ob.location = (128.8 * math.cos(a), 128.8 * math.sin(a), 46); ob.rotation_euler = (0, 0, a)
# braseiros na mureta + vagas para bandeiras no topo
for i in range(12):
    ang = A0 + (A1 - A0) * (i + 0.5) / 12
    a = math.radians(ang); x, y = 79.8 * math.cos(a), 79.8 * math.sin(a)
    cyl(f"braseiro_{i}", x, y, 2.4, 4.6, 0.9, 1.5, M_FERRO, C, seg=12)
    sphere(f"braseiro_fogo_{i}", (x, y, 5.0), 1.0, M_FOGO, C, sub=2, scale=(1, 1, 1.4))
for i in range(24):
    ang = A0 + (A1 - A0) * (i + 0.5) / 24
    a = math.radians(ang)
    cyl(f"mastro_topo_{i}", 127 * math.cos(a), 127 * math.sin(a), 47.6, 60, 0.22, 0.18, M_FERRO, C, seg=8)
    e = bpy.data.objects.new(f"slot_bandeira_{i}", None)
    e.location = (127 * math.cos(a), 127 * math.sin(a), 60); e.rotation_euler = (0, 0, a + math.pi / 2)
    C.objects.link(e)

# ---------------- largada (sul) ----------------
poly_prism("largada", [(-18, -80), (18, -80), (14, -56), (-14, -56)], -3, 0, M_PISO, C)
cyl("largada_rocha", 0, -66, -26, -3, 13, 4, M_ROCHA, C, seg=10, smooth=False)
box("linha_largada", (-15.2, -59.4, 0), (15.2, -58.4, 0.04), M_LINHA, C)
for s in (-1, 1):
    cyl(f"largada_coluna_{'e' if s < 0 else 'd'}", s * 16, -60, 0, 12, 1.0, 0.85, M_DEGRAU, C, seg=12)
    cyl(f"largada_coluna_topo_{'e' if s < 0 else 'd'}", s * 16, -60, 12, 12.8, 1.4, 1.4, M_DEGRAU, C, seg=12)
tube("largada_faixa", [(-16, -60, 11.4), (-8, -60, 10.4), (0, -60, 10.1), (8, -60, 10.4), (16, -60, 11.4)], 0.18, M_CORDA, C)

# ---------------- plataformas suspensas (soltas para desabar) ----------------
PLATS = [(-7, -48), (7, -38), (-6, -27), (8, -16), (-5, -5), (7, 6), (-2, 16)]
for i, (x, y) in enumerate(PLATS):
    r = 6.2 if i % 2 else 5.6
    o1 = cyl(f"plataforma_{i}", x, y, -2.2, 0, r, r, M_PISO, C, seg=8, smooth=False)
    o2 = cyl(f"plataforma_{i}_rocha", x, y, -14 - random.uniform(0, 6), -2.2, 1.2, r * 0.92, M_ROCHA, C, seg=8, smooth=False)
    origin_to(o1, (x, y, 0)); origin_to(o2, (x, y, 0))
    o2.parent = o1; o2.location = (0, 0, 0)

# ---------------- ponte final (tábuas soltas) ----------------
Y0, Y1, W = 27.0, 56.0, 2.6
cyl("ponte_cabeceira_s", 0, 25, -8, -0.6, 5.5, 4.5, M_ROCHA, C, seg=9, smooth=False)
box("ponte_cabeceira_s_piso", (-5, 22.5, -0.6), (5, 27.5, 0), M_PISO, C, bev=0.1)
n_tab = 30
for i in range(n_tab):
    ya = Y0 + 1 + (Y1 - Y0 - 2) * i / n_tab; yb = ya + (Y1 - Y0 - 2) / n_tab - 0.12
    tz = -0.35 * math.sin(math.pi * i / (n_tab - 1))              # leve barriga
    tb = box(f"ponte_tabua_{i:02d}", (-W + random.uniform(0, 0.3), ya, tz - 0.32),
             (W - random.uniform(0, 0.3), yb, tz), M_MADEIRA, C, bev=0.05)
    origin_to(tb, (0, (ya + yb) / 2, tz))
for s, lado in ((-1, "e"), (1, "d")):
    pts = [(s * (W + 0.25), Y0 + 1 + (Y1 - Y0 - 2) * t / 12, 2.6 - 0.9 * math.sin(math.pi * t / 12)) for t in range(13)]
    tube(f"ponte_corrimao_{lado}", pts, 0.16, M_CORDA, C)
    pts2 = [(s * (W + 0.25), Y0 + 1 + (Y1 - Y0 - 2) * t / 12, -0.5 - 0.35 * math.sin(math.pi * t / 12)) for t in range(13)]
    tube(f"ponte_cabo_{lado}", pts2, 0.14, M_CORDA, C)
    for t in range(13):
        y = Y0 + 1 + (Y1 - Y0 - 2) * t / 12
        tube(f"_pend_{lado}_{t}", [(s * (W + 0.25), y, -0.5 - 0.35 * math.sin(math.pi * t / 12)),
                                   (s * (W + 0.25), y, 2.6 - 0.9 * math.sin(math.pi * t / 12))], 0.06, M_CORDA, C)
    for y in (Y0 + 0.6, Y1 - 0.6):
        cyl(f"ponte_poste_{lado}_{int(y)}", s * (W + 0.25), y, -1, 3.4, 0.32, 0.28, M_MADEIRA, C, seg=10)

# ---------------- terraço e portão (norte) ----------------
poly_prism("terraco_portao", [(-24, 56), (24, 56), (22, 86), (-22, 86)], -3, 0, M_PISO, C)
cyl("terraco_rocha", 0, 66, -30, -3, 16, 5, M_ROCHA, C, seg=10, smooth=False)
for s, lado in ((-1, "e"), (1, "d")):
    box(f"torre_{lado}", (s * 10.5 - 4.5, 72, 0), (s * 10.5 + 4.5, 82, 34), M_FACHADA, C, bev=0.2)
    box(f"torre_{lado}_cornija", (s * 10.5 - 5.2, 71.3, 34), (s * 10.5 + 5.2, 82.7, 35.4), M_DEGRAU, C, bev=0.1)
    for k in range(3):                                           # ameias
        x = s * 10.5 - 3.6 + k * 3.6
        box(f"torre_{lado}_ameia_{k}", (x - 0.9, 71.3, 35.4), (x + 0.9, 72.6, 37.6), M_DEGRAU, C, bev=0.08)
    cyl(f"tocha_{lado}", s * 6.6, 71.6, 10, 13, 0.25, 0.5, M_FERRO, C, seg=8)
    sphere(f"tocha_fogo_{lado}", (s * 6.6, 71.6, 13.5), 0.55, M_FOGO, C, sub=2, scale=(1, 1, 1.5))
for s_, lado in ((-1, "e"), (1, "d")):           # muralhas que fecham o vão da arquibancada
    box(f"muralha_portao_{lado}", (min(s_ * 15, s_ * 46), 73, 0), (max(s_ * 15, s_ * 46), 81, 30), M_FACHADA, C, bev=0.2)
    box(f"muralha_portao_{lado}_cornija", (min(s_ * 15, s_ * 46), 72.4, 30), (max(s_ * 15, s_ * 46), 81.6, 31.2), M_DEGRAU, C, bev=0.1)
    for k in range(7):
        x = s_ * (17.5 + k * 4.2)
        box(f"muralha_portao_{lado}_ameia_{k}", (x - 1, 72.4, 31.2), (x + 1, 73.8, 33.2), M_DEGRAU, C, bev=0.08)
box("arco_lintel", (-6, 72, 22), (6, 82, 34), M_FACHADA, C, bev=0.2)
# moldura do vão e folhas do portão (dobradiças em x = ±6, y = 72,6)
box("portao_moldura", (-6.4, 71.6, 21.4), (6.4, 72.2, 22.4), M_DEGRAU, C, bev=0.08)
for s, lado in ((-1, "e"), (1, "d")):
    f = box(f"portao_folha_{lado}", (0, -0.5, 0), (6.0, 0.5, 21.4), M_MADEIRA, C, bev=0.06)
    if s > 0:                                                    # folha direita cresce para −x a partir da dobradiça
        for v in f.data.vertices:
            v.co.x = -v.co.x
        f.data.flip_normals()
    f.location = (6.0 * s, 72.6, 0)
    for k, z in enumerate((3, 10.5, 18)):
        b = box(f"portao_folha_{lado}_banda_{k}", (0, -0.62, z), (6.0, 0.62, z + 0.7), M_FERRO, C)
        if s > 0:
            for v in b.data.vertices:
                v.co.x = -v.co.x
            b.data.flip_normals()
        b.parent = f
    for k in range(4):
        sphere(f"portao_folha_{lado}_rebite_{k}", (s * -1 * (1.0 + k * 1.3) if s > 0 else 1.0 + k * 1.3, -0.62, 6.8), 0.18, M_FERRO, C, sub=1).parent = f
    sphere(f"portao_argola_{lado}", ((-5.2 if s > 0 else 5.2), -0.75, 9.5), 0.45, M_OURO, C, sub=2, scale=(1, 0.4, 1)).parent = f
box("portao_vao_fundo", (-6, 81.5, 0), (6, 82, 22), mat_flat("at_vao_escuro", (0.03, 0.025, 0.02), rough=1), C)
# placa da regra sobre o arco (face UV 0..1 virada para −Y; texto "SÓ UM TERMINA" no three.js)
box("placa_regra", (-8.5, 70.6, 24.5), (8.5, 72.0, 31.5), M_FACHADA, C, bev=0.25)
bm = bmesh.new()
vs = [bm.verts.new(p) for p in ((-7.6, 70.55, 25.2), (7.6, 70.55, 25.2), (7.6, 70.55, 30.8), (-7.6, 70.55, 30.8))]
fc = bm.faces.new(vs)
uv = bm.loops.layers.uv.new("UVMap")
for lp, co in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
    lp[uv].uv = co
mesh_obj("placa_regra_face", bm, M_PLACA, C)
for x in (-7.9, 7.9):
    for z in (25.0, 31.0):
        sphere(f"placa_prego_{x}_{z}", (x, 70.5, z), 0.28, M_OURO, C, sub=1)

# ---------------- câmeras prontas ----------------
CC = coll("CAM_ARENA_TORNEIO")
def cam(nome, loc, alvo, lens=24):
    cd = bpy.data.cameras.new(nome); cd.lens = lens
    o = bpy.data.objects.new(nome, cd); CC.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
cam("cam_largada", (5, -76, 4.5), (0, -20, 2), 20)
cam("cam_aerea", (60, -150, 120), (0, 0, 0), 22)
cam("cam_ponte", (9, 30, 3), (0, 60, 6), 20)
cam("cam_portao_baixo", (0, 50, 1.6), (0, 72, 22), 18)
cam("cam_plateia", (-96, -50, 30), (0, 10, 0), 24)

# linha de referência: bloco de 5,3 só na revisão
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
