"""CENÁRIO PRAIA: enseada com faixa de areia, mar raso que vira fundo, coqueiros, guarda-sóis, quiosque,
torre do salva-vidas, pedras, morros verdes nas pontas e calçadão com estacionamento do ônibus.
Sistema do Blender: areia em y < 0, linha d'água em y = 0, mar em y > 0 (a câmera na areia olha para +Y).
O plano 'agua' (z = 0,6) é só referência: no three.js ele é trocado pela água animada.
Uso: blender -b --factory-startup --python scripts/rascunho/praia.py"""
import bpy, bmesh, os, sys, math, random
from mathutils import Vector, Matrix, noise
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
NOME, NOME_COLECAO, CATALOGO = "praia", "CENARIO_PRAIA", "Cenarios"
DESCRICAO = ("Praia em enseada: areia (y<0), mar (y>0) com fundo inclinado até -16, coqueiros, guarda-sóis, quiosque, "
             "torre do salva-vidas, pedras, algas, morros nas pontas e calçadão com o ônibus estacionado.")
TAGS = ("praia", "mar", "areia", "coqueiro", "verão")
SAIDA = os.path.join(ROOT, "biblioteca", NOME + ".blend")
TX = os.path.join(ROOT, "biblioteca", "texturas")
GT = os.path.join(ROOT, "biblioteca", "gltf", "tex")
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

M_AREIA = mat_tex("praia_areia", os.path.join(TX, "praia", "areia_cor.jpg"), rough=0.92, spec=0.3)
M_MOLHADA = mat_tex("praia_areia_molhada", os.path.join(TX, "praia", "areia_molhada_cor.jpg"), rough=0.45, spec=0.5)
M_FUNDO = mat_tex("praia_fundo_mar", os.path.join(TX, "praia", "fundo_mar_cor.jpg"), rough=0.8)
M_PEDRA = mat_tex("praia_pedra", os.path.join(GT, "pedra_clara_cor.jpg"), rough=0.85, tint=(0.62, 0.58, 0.52))
M_MATO = mat_tex("praia_mato", os.path.join(GT, "grama_cor.jpg"), rough=0.9, tint=(0.62, 0.8, 0.5))
M_TRONCO = mat_tex("praia_coqueiro_tronco", os.path.join(TX, "praia", "coqueiro_tronco_cor.jpg"), rough=0.85)
M_FOLHA = mat_tex_alpha("praia_folha_coqueiro", os.path.join(TX, "praia", "folha_coqueiro.png"), rough=0.6)
M_CAPIM = mat_tex_alpha("praia_capim", os.path.join(TX, "praia", "capim.png"), rough=0.8)
M_ONDAS = mat_tex("praia_calcadao_ondas", os.path.join(TX, "praia", "calcadao_ondas_cor.jpg"), rough=0.7)
M_TOALHAS = [mat_tex(f"praia_toalha{i}", os.path.join(TX, "praia", f"toalha{i}.jpg"), rough=0.9) for i in range(4)]
M_ISOPOR = mat_flat("praia_isopor", (0.92, 0.92, 0.9), rough=0.8)
M_LARANJA = mat_flat("praia_laranja", (0.95, 0.42, 0.05), rough=0.5)
M_ROSA = mat_flat("praia_rosa", (0.9, 0.3, 0.5), rough=0.5)
M_REDE = mat_flat("praia_rede", (0.1, 0.1, 0.1), rough=0.8)
M_CASCO_BARCO = mat_flat("praia_barco", (0.15, 0.45, 0.65), rough=0.5)
M_COPA = mat_flat("praia_copa_mata", (0.12, 0.32, 0.10), rough=0.85)
M_COPA2 = mat_flat("praia_copa_mata2", (0.18, 0.40, 0.12), rough=0.85)
M_COCO = mat_flat("praia_coco", (0.30, 0.22, 0.06), rough=0.5)
M_TABUA = mat_tex("praia_tabua", os.path.join(TX, "praia", "tabua_cor.jpg"), rough=0.8)
M_PALHA = mat_flat("praia_palha", (0.62, 0.48, 0.24), rough=0.95)
M_CALCADA = mat_tex("praia_calcada", os.path.join(GT, "calcada_cor.jpg"), rough=0.8)
M_ASFALTO = mat_flat("praia_asfalto", (0.12, 0.12, 0.13), rough=0.9)
M_FAIXA = mat_flat("praia_faixa", (0.9, 0.9, 0.85), rough=0.7)
M_AGUA = mat_flat("agua", (0.05, 0.35, 0.45), rough=0.05, alpha=0.8)
M_ALGA = mat_flat("praia_alga", (0.18, 0.40, 0.10), rough=0.6)
M_VERMELHO = mat_flat("praia_vermelho", (0.80, 0.10, 0.07), rough=0.55)
M_AMARELO = mat_flat("praia_amarelo", (0.95, 0.72, 0.05), rough=0.55)
M_AZUL = mat_flat("praia_azul", (0.05, 0.35, 0.80), rough=0.55)
M_BRANCO = mat_flat("praia_branco", (0.85, 0.84, 0.80), rough=0.55)
M_VERDE = mat_flat("praia_verde", (0.05, 0.55, 0.30), rough=0.55)
M_METAL = mat_flat("praia_metal", (0.6, 0.6, 0.62), rough=0.35, metal=0.8)


def costa(x):
    """deslocamento da linha d'água (enseada orgânica)."""
    return 7 * math.sin(x * 0.018 + 0.4) + 3 * math.sin(x * 0.061 + 1.3) + 1.2 * math.sin(x * 0.17)


def h_terreno(x, y):
    """altura do terreno (areia e fundo do mar)."""
    y = y - costa(x)
    if y <= 0:
        z = 0.6 + (-y) * 0.028 + 0.5 * noise.noise(Vector((x * 0.03, y * 0.03, 0)))
        if y < -70:
            z += min(4.0, (-y - 70) * 0.12)                     # duna antes do calçadão
        z -= max(0.0, 1.0 - (-y) / 5) * 0.4                     # suaviza na beira
        if y < -93:
            z = min(z, 4.0)                                       # some debaixo do calçadão e da avenida
    else:
        z = 0.2 - y * 0.32 if y < 40 else 0.2 - 40 * 0.32 - (y - 40) * 0.04
        z += 0.6 * noise.noise(Vector((x * 0.05, y * 0.05, 1)))
        z = max(z, -22)
    # enseada: morros nas pontas
    for cx, cy, r, hh in ((-235, 40, 130, 70), (245, 60, 140, 80)):
        d = math.hypot((x - cx) / r, (y - cy) / (r * 1.3))
        if d < 1:
            z = max(z, hh * (1 - d) ** 1.6 + 0.6 * noise.noise(Vector((x * 0.08, y * 0.08, 2))))
    return z


def terreno():
    bm = bmesh.new()
    xs = [x for x in range(-320, 321, 4)]
    ys = [y for y in range(-130, 361, 4)]
    vs = {}
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            vs[i, j] = bm.verts.new((x, y, h_terreno(x, y)))
    uv = bm.loops.layers.uv.new("UVMap")
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            f = bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
            cx = (xs[i] + xs[i + 1]) / 2; cy = (ys[j] + ys[j + 1]) / 2
            hz = h_terreno(cx, cy)
            yc = cy - costa(cx)
            f.material_index = 3 if hz > 6 else (0 if yc < -7 + 2 * math.sin(cx * 0.09) else (1 if yc < 6 else 2))
            for l in f.loops:
                tam = 24.0 if f.material_index != 3 else 30.0
                l[uv].uv = (l.vert.co.x / tam, l.vert.co.y / tam)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj("terreno", bm, [M_AREIA, M_MOLHADA, M_FUNDO, M_MATO], C, smooth=True)
    return ob


def coqueiro(nome, x, y, altura, incl, ang):
    z0 = h_terreno(x, y) - 0.3
    pts = []
    for k in range(10):
        t = k / 8
        dx = math.sin(ang) * incl * altura * (t ** 1.6)
        dy = math.cos(ang) * incl * altura * (t ** 1.6)
        pts.append(Vector((x + dx, y + dy, z0 + altura * t)))
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    seg = 12; rings = []
    for k, p in enumerate(pts):
        r = 0.75 - 0.3 * k / 8
        rings.append([bm.verts.new(p + Vector((r * math.cos(math.tau * s / seg), r * math.sin(math.tau * s / seg), 0))) for s in range(seg)])
    for k in range(len(rings) - 1):
        for s in range(seg):
            f = bm.faces.new((rings[k][s], rings[k][(s + 1) % seg], rings[k + 1][(s + 1) % seg], rings[k + 1][s]))
            for l, (u, v) in zip(f.loops, ((s, k), (s + 1, k), (s + 1, k + 1), (s, k + 1))):
                l[uv].uv = (u / seg, v * altura / 8 / 6)
    tronco = mesh_obj(nome + "_tronco", bm, M_TRONCO, C, smooth=True)
    topo = pts[-1]
    folhas = []
    for f in range(9):
        a = math.tau * f / 9 + random.random() * 0.4
        L = 9 + random.random() * 3
        bm = bmesh.new(); uvf = bm.loops.layers.uv.new("UVMap")
        prev = None
        for k in range(10):
            t = k / 9
            w = 2.6 * math.sin(math.pi * min(1, t * 1.15)) + 0.2
            dist = L * t
            zz = 1.4 * t - 5.0 * t * t
            c = topo + Vector((math.cos(a) * dist, math.sin(a) * dist, zz))
            side = Vector((-math.sin(a), math.cos(a), 0)) * w
            droop = Vector((0, 0, -0.5 * w))
            v1 = bm.verts.new(c + side + droop); v2 = bm.verts.new(c + Vector((0, 0, 0.15))); v3 = bm.verts.new(c - side + droop)
            if prev:
                f1 = bm.faces.new((prev[0], prev[1], v2, v1)); f2 = bm.faces.new((prev[1], prev[2], v3, v2))
                for ff, us in ((f1, (0.0, 0.5, 0.5, 0.0)), (f2, (0.5, 1.0, 1.0, 0.5))):
                    for l, uu, vv in zip(ff.loops, us, ((k - 1) / 9, (k - 1) / 9, k / 9, k / 9)):
                        l[uvf].uv = (uu, vv)
            prev = (v1, v2, v3)
        folhas.append(mesh_obj(f"{nome}_folha{f}", bm, M_FOLHA, C, smooth=True))
    cocos = [sphere(f"{nome}_coco{k}", topo + Vector((math.cos(k * 2.1) * 0.6, math.sin(k * 2.1) * 0.6, -0.5)), 0.42, M_COCO, C, sub=2) for k in range(4)]
    fo = join(folhas, nome + "_folhas")
    fo.data.materials[0].use_backface_culling = False
    return [tronco, fo, join(cocos, nome + "_cocos")]


def guarda_sol(nome, x, y, cores):
    z = h_terreno(x, y)
    poste = cyl(nome + "_poste", x, y, z - 0.5, z + 9, 0.12, mat=M_BRANCO, c=C, seg=10)
    bm = bmesh.new(); n = 16; R = 5.0; topo = Vector((x, y, z + 9.6))
    centro = bm.verts.new(topo)
    borda = [bm.verts.new((x + R * math.cos(math.tau * i / n), y + R * math.sin(math.tau * i / n), z + 8.0)) for i in range(n)]
    for i in range(n):
        f = bm.faces.new((centro, borda[i], borda[(i + 1) % n])); f.material_index = i % 2
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    lona = mesh_obj(nome + "_lona", bm, [cores[0], cores[1]], C)
    canga = box(nome + "_canga", (x - 2.5, y - 4.5, z - 0.05), (x + 2.5, y - 0.8, z + 0.06), cores[0], C)
    canga.rotation_euler.z = random.random() * 0.4
    return [poste, lona, canga]


def quiosque(x, y):
    z = h_terreno(x, y)
    o = [box("quiosque_deck", (x - 9, y - 7, z - 0.2), (x + 9, y + 7, z + 0.6), M_TABUA, C, bev=0.05)]
    for px in (-8, 8):
        for py in (-6, 6):
            o.append(cyl(f"quiosque_poste{px}{py}", x + px, y + py, z, z + 9, 0.35, mat=M_TABUA, c=C, seg=8))
    o.append(box("quiosque_balcao", (x - 7, y - 1, z + 0.6), (x + 7, y + 1, z + 4.0), M_TABUA, C, bev=0.05))
    bm = bmesh.new()
    vs = [bm.verts.new((x + sx * 11, y + sy * 9, z + 9)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    top = bm.verts.new((x, y, z + 15))
    for i in range(4):
        bm.faces.new((vs[i], vs[(i + 1) % 4], top))
    bm.faces.new(list(reversed(vs)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o.append(mesh_obj("quiosque_telhado", bm, M_PALHA, C))
    placa = box("quiosque_placa", (x - 5, y - 9.3, z + 9.5), (x + 5, y - 9.0, z + 11.5), M_AZUL, C, bev=0.05)
    o.append(placa)
    txt = text_obj("quiosque_texto", "COCO GELADO", 1.3, (x, y - 9.35, z + 10.5), (math.radians(90), 0, 0), M_BRANCO, C, font=sans_font(), extrude=0.02)
    o.append(txt)
    return o


def torre_salva_vidas(x, y):
    z = h_terreno(x, y)
    o = []
    for px in (-2.5, 2.5):
        for py in (-2.5, 2.5):
            o.append(box(f"torre_pe{px}{py}", (x + px - 0.3, y + py - 0.3, z - 0.5), (x + px + 0.3, y + py + 0.3, z + 10), M_BRANCO, C))
    o.append(box("torre_piso", (x - 3.5, y - 3.5, z + 10), (x + 3.5, y + 3.5, z + 10.6), M_TABUA, C))
    o.append(box("torre_cabine", (x - 3, y - 2, z + 10.6), (x + 3, y + 3, z + 15), M_VERMELHO, C, bev=0.1))
    o.append(box("torre_janela", (x - 2.2, y - 2.1, z + 12.5), (x + 2.2, y - 1.9, z + 14.4), M_AZUL, C))
    o.append(box("torre_teto", (x - 3.8, y - 2.8, z + 15), (x + 3.8, y + 3.8, z + 15.6), M_AMARELO, C))
    o.append(cyl("torre_mastro", x + 3, y + 3, z + 15, z + 22, 0.1, mat=M_METAL, c=C, seg=8))
    o.append(box("torre_bandeira", (x + 3.1, y + 2.95, z + 19.5), (x + 6.5, y + 3.05, z + 21.6), M_VERMELHO, C))
    for k in range(8):
        o.append(box(f"torre_degrau{k}", (x - 1.2, y - 3.6 - k * 0.9, z + 10 - k * 1.25 - 0.15), (x + 1.2, y - 2.8 - k * 0.9, z + 10 - k * 1.25), M_TABUA, C))
    return o


def pedra(nome, x, y, r, z=None):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r)
    sd = random.random() * 10
    for v in bm.verts:
        v.co *= 1 + 0.25 * noise.noise(v.co * (1.2 / r) + Vector((sd, 0, 0)))
        v.co.z *= 0.65
    uv = bm.loops.layers.uv.new("UVMap")
    zz = (h_terreno(x, y) if z is None else z) - r * 0.25
    for f in bm.faces:
        for l in f.loops:
            l[uv].uv = ((l.vert.co.x + l.vert.co.y) / 6, l.vert.co.z / 6)
    ob = mesh_obj(nome, bm, M_PEDRA, C, smooth=True)
    ob.location = (x, y, zz)
    return ob


def alga(nome, x, y):
    z = h_terreno(x, y)
    bm = bmesh.new(); prev = None
    hh = 3 + random.random() * 4; ph = random.random() * 6
    for k in range(8):
        t = k / 7
        c = Vector((x + 0.6 * math.sin(ph + t * 3), y + 0.3 * math.cos(ph + t * 2), z + hh * t))
        w = 0.35 * (1 - t) + 0.05
        a, b = bm.verts.new(c + Vector((w, 0, 0))), bm.verts.new(c - Vector((w, 0, 0)))
        if prev:
            bm.faces.new((prev[0], prev[1], b, a))
        prev = (a, b)
    return mesh_obj(nome, bm, M_ALGA, C)


objs = [terreno()]
# água (referência)
agua = plane("agua", (-600, -6, 0), (600, 700, 0), 0.6, M_AGUA, C)
# calçadão, mureta e avenida com ônibus estacionado (ônibus vem da biblioteca no three.js)
objs.append(box("calcadao", (-300, -112, 0), (300, -96, 4.9), M_CALCADA, C))
uv_mundo(objs[-1], 12, "auto")
objs.append(plane("calcadao_ondas", (-300, -111, 0), (300, -97, 0), 4.92, M_ONDAS, C)); uv_mundo(objs[-1], 16)
objs.append(box("mureta", (-300, -96.6, 4.4), (300, -95.4, 6.2), M_BRANCO, C, bev=0.1))
objs.append(box("avenida", (-300, -150, 0), (300, -112, 4.7), M_ASFALTO, C))
for k in range(-30, 31):
    objs.append(box(f"faixa{k}", (k * 10 - 3, -131.3, 4.7), (k * 10 + 3, -130.7, 4.72), M_FAIXA, C))
# coqueiros: fileira do calçadão + alguns na areia
for k, x in enumerate(range(-200, 201, 22)):
    objs += coqueiro(f"coqueiro_c{k}", x + random.uniform(-3, 3), -90 + random.uniform(-2, 2), 24 + random.uniform(-3, 4), 0.12, random.uniform(0, math.tau))
for k, (x, y) in enumerate(((-60, -40), (-42, -30), (70, -45), (95, -32), (140, -50), (-120, -55), (30, -60))):
    objs += coqueiro(f"coqueiro_a{k}", x, y, 20 + random.uniform(-2, 5), 0.25, random.uniform(0, math.tau))
# guarda-sóis
cores = [(M_VERMELHO, M_BRANCO), (M_AZUL, M_AMARELO), (M_VERDE, M_BRANCO), (M_AMARELO, M_VERMELHO), (M_AZUL, M_BRANCO)]
for k, (x, y) in enumerate(((-30, -22), (-12, -30), (18, -26), (40, -20), (58, -34), (-55, -28), (85, -22), (-85, -18), (115, -30))):
    objs += guarda_sol(f"guarda_sol{k}", x, y, cores[k % len(cores)])
objs += quiosque(-25, -62)
objs += torre_salva_vidas(150, -18)
# pedras na areia, nas pontas e no fundo
for k in range(14):
    x = random.choice((-1, 1)) * random.uniform(150, 215); y = random.uniform(-20, 60)
    objs.append(pedra(f"pedra_ponta{k}", x, y, random.uniform(5, 12)))
for k, (x, y, r) in enumerate(((-12, 30, 3.5), (8, 44, 5), (-28, 52, 4), (22, 26, 2.5), (35, 60, 6), (-40, 35, 3), (0, 70, 7))):
    objs.append(pedra(f"pedra_fundo{k}", x, y, r))
for k in range(60):
    x = random.uniform(-60, 60); y = random.uniform(34, 100)
    objs.append(alga(f"alga{k}", x, y))
exec(open(os.path.join(D, "praia_detalhes.py"), encoding="utf-8").read())
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA, len(C.all_objects))
