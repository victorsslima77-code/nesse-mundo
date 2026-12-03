exec(open(LIB, encoding="utf-8").read())
SRC = hidden_coll("SRC")
clear_coll("Escola")
E = coll("Escola")

M_TIJ = mat_pbr("tijolo", "red_brick", tile=5.0, sat=1.05, val=0.95, bump=0.8)
M_PEDRA = mat_pbr("pedra_clara", "concrete", tile=6, tint=(0.97, 0.92, 0.82), tint_fac=1.0, val=1.45, sat=0.3, bump=0.2)
M_TELHA = mat_pbr("telhado", "grey_roof_tiles", tile=7, val=0.6, sat=0.4, bump=0.6)
M_BRANCO = mat_flat("acabamento_branco", (0.86, 0.85, 0.82), rough=0.55, noise=0.04, noise_scale=0.6)
M_VIDRO = mat_flat("vidro", (0.03, 0.05, 0.07), rough=0.05, spec=1.0)
M_PORTA = mat_flat("porta_azul", (0.06, 0.18, 0.5), rough=0.35, coat=0.3)
M_COBRE = mat_flat("cobre_verde", (0.33, 0.6, 0.5), rough=0.5, noise=0.12, noise_scale=1.5)
M_OURO = mat_flat("ouro", (0.85, 0.6, 0.2), rough=0.3, metal=1.0)
M_FERRO = bpy.data.materials["ferro_preto"]
M_LUZ = mat_flat("lanterna_vidro2", (1, 0.85, 0.55), rough=0.2, emit=(1, 0.7, 0.35), emit_str=2.2)
M_PISO = mat_pbr("piso_intertravado", "interlocking_concrete_pavers", tile=4.5, tint=(0.95, 0.78, 0.72),
                 tint_fac=0.55, val=1.45, sat=0.75, bump=0.9)
M_CALC = bpy.data.materials["calcada"]
M_TERRA = mat_flat("terra_canteiro", (0.16, 0.09, 0.05), rough=0.95, noise=0.25, noise_scale=1.2)
M_PEDRAS = mat_flat("pedras_borda", (0.55, 0.55, 0.52), rough=0.8, noise=0.25, noise_scale=0.9)
PAPEIS = [mat_flat(f"papel{i}", c, rough=0.7) for i, c in enumerate(
    [(0.95, 0.3, 0.25), (0.98, 0.8, 0.15), (0.25, 0.6, 0.95), (0.4, 0.8, 0.3), (0.95, 0.5, 0.75), (0.98, 0.98, 0.95)])]
FONT = serif_font()

FY, BY, HX = 100.0, 140.0, 60.0   # frente, fundo, meia-largura
PY = 97.0                         # frente do pavilhão central
PX = 18.0
Z_PL, Z_BELT, Z_COR = 2.5, 14.0, 27.4


# ---------- janela (instância) ----------
def make_window(name, seed, W=5.0, H=7.6):
    c = coll(name, SRC)
    for ob in list(c.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    rnd = random.Random(seed)
    box(name + "_vidro", (-W / 2, -0.15, 0), (W / 2, -0.05, H), M_VIDRO, c)
    f, d = 0.36, -0.5
    fr = [((-W / 2 - f, d, -f), (-W / 2, 0, H + f)), ((W / 2, d, -f), (W / 2 + f, 0, H + f)),
          ((-W / 2, d, H), (W / 2, 0, H + f)), ((-W / 2, d, -f), (W / 2, 0, 0)),
          ((-0.08, -0.3, 0), (0.08, -0.1, H))]
    for k, hz in enumerate([0.25, 0.5, 0.75]):
        t = 0.1 if k != 1 else 0.2
        fr.append(((-W / 2, -0.3 if k != 1 else -0.36, H * hz - t), (W / 2, -0.1, H * hz + t)))
    boxes(name + "_caixilho", fr, M_BRANCO, c)
    # desenhos de crianças colados no vidro
    pp = []
    for i in range(rnd.randint(2, 4)):
        col = rnd.randrange(2); row = rnd.randrange(2)  # só no térreo de cada folha
        x0 = -W / 2 + 0.3 + col * (W / 2) + rnd.uniform(0, 0.6)
        z0 = 0.4 + row * H * 0.25 + rnd.uniform(0, 0.3)
        w, h = rnd.uniform(0.9, 1.5), rnd.uniform(0.9, 1.3)
        m = PAPEIS[rnd.randrange(len(PAPEIS))]
        box(f"{name}_papel{i}", (x0, -0.17, z0), (x0 + w, -0.155, z0 + h), m, c)
    boxes(name + "_pedra", [((-W / 2 - 0.7, -0.9, -0.6), (W / 2 + 0.7, 0, -f)),
                            ((-W / 2 - 0.8, -0.55, H + f), (W / 2 + 0.8, 0, H + f + 1.1)),
                            ((-0.6, -0.75, H + f - 0.2), (0.6, 0, H + f + 1.45))], M_PEDRA, c, bev=0.05)
    return c


WIN = [make_window("janela_a", 1), make_window("janela_b", 2), make_window("janela_c", 3)]


def win(x, y, z, rot=0.0, k=None):
    k = int(abs(x * 7 + z)) % 3 if k is None else k
    return instance("jan", WIN[k], (x, y, z), rot, c=E)


# ---------- corpo do prédio ----------
box("corpo", (-HX, FY, 0), (HX, BY, Z_COR), M_TIJ, E)
box("pavilhao", (-PX, PY, 0), (PX, FY + 0.5, Z_COR), M_TIJ, E)
box("ala_fundos", (-24, BY, 0), (24, BY + 30, Z_COR - 6), M_TIJ, E)
# embasamento, faixa entre andares, cornija
boxes("embasamento", [((-HX - 0.35, FY - 0.35, 0), (HX + 0.35, BY + 0.35, Z_PL)),
                      ((-PX - 0.35, PY - 0.35, 0), (PX + 0.35, FY, Z_PL))], M_PEDRA, E, bev=0.08)
boxes("faixa", [((-HX - 0.3, FY - 0.3, Z_BELT), (HX + 0.3, BY + 0.3, Z_BELT + 0.8)),
                ((-PX - 0.3, PY - 0.3, Z_BELT), (PX + 0.3, FY, Z_BELT + 0.8))], M_PEDRA, E, bev=0.06)
boxes("cornija", [((-HX - 1.2, FY - 1.2, Z_COR), (HX + 1.2, BY + 1.2, Z_COR + 1.4)),
                  ((-HX - 0.6, FY - 0.6, Z_COR - 0.6), (HX + 0.6, BY + 0.6, Z_COR)),
                  ((-PX - 1.2, PY - 1.2, Z_COR), (PX + 1.2, FY, Z_COR + 1.4)),
                  ((-PX - 0.6, PY - 0.6, Z_COR - 0.6), (PX + 0.6, FY, Z_COR))], M_BRANCO, E, bev=0.08)
# dentículos sob a cornija (fachada)
den = []
x = -HX + 0.6
while x < HX - 0.6:
    yy = PY if -PX <= x <= PX else FY
    den.append(((x, yy - 0.95, Z_COR - 1.25), (x + 0.55, yy - 0.6, Z_COR - 0.6)))
    x += 1.2
boxes("denticulos", den, M_BRANCO, E)

# cunhais (pedras alternadas nos cantos)
q = []
for cx, cy, sx in [(-HX, FY, 1), (HX, FY, -1), (-PX, PY, 1), (PX, PY, -1)]:
    for k in range(int((Z_COR - Z_PL) / 1.6)):
        z0 = Z_PL + k * 1.6
        w = 2.6 if k % 2 == 0 else 1.7
        x0, x1 = (cx - 0.25, cx + w) if sx > 0 else (cx - w, cx + 0.25)
        q.append(((x0, cy - 0.25, z0 + 0.08), (x1, cy + (1.7 if k % 2 == 0 else 2.6), z0 + 1.52)))
boxes("cunhais", q, M_PEDRA, E, bev=0.06)

# ---------- telhado de 4 águas ----------
def hip_roof(name, x0, x1, y0, y1, z0, h):
    bm = bmesh.new()
    d = (y1 - y0) / 2
    r0, r1 = x0 + d, x1 - d
    yc = (y0 + y1) / 2
    v = [bm.verts.new(p) for p in [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
                                   (r0, yc, z0 + h), (r1, yc, z0 + h)]]
    for f in [(v[0], v[1], v[5], v[4]), (v[2], v[3], v[4], v[5]), (v[1], v[2], v[5]), (v[3], v[0], v[4]),
              (v[3], v[2], v[1], v[0])]:
        bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, M_TELHA, E)

hip_roof("telhado", -HX - 1.6, HX + 1.6, FY - 1.6, BY + 1.6, Z_COR + 1.4, 11.5)
hip_roof("telhado_fundos", -25.5, 25.5, BY, BY + 31.5, Z_COR - 6 + 0.2, 8)

# frontão triangular do pavilhão (tijolo na frente, telhado nos lados)
def pediment():
    bm = bmesh.new()
    zb, za, xa = Z_COR + 1.4, Z_COR + 11.5, PX + 1.6
    y0, y1 = PY - 1.6, FY + 21
    a = [bm.verts.new(p) for p in [(-xa, y0, zb), (xa, y0, zb), (0, y0, za)]]
    b = [bm.verts.new(p) for p in [(-xa, y1, zb), (xa, y1, zb), (0, y1, za)]]
    f_front = bm.faces.new(a[::-1])
    bm.faces.new(b)
    s1 = bm.faces.new((a[0], a[2], b[2], b[0]))
    s2 = bm.faces.new((a[2], a[1], b[1], b[2]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.material_index = 0 if f in (s1, s2) else 1
    ob = mesh_obj("fronton_telhado", bm, [M_TELHA, M_TIJ], E)
    # tímpano recuado em tijolo + molduras brancas inclinadas
    ang = math.atan2(za - zb, xa)
    L = math.hypot(xa, za - zb)
    for sx in (-1, 1):
        bm2 = bmesh.new()
        bmesh.ops.create_cube(bm2, size=1)
        for v in bm2.verts:
            v.co = Vector((v.co.x * L, v.co.y * 2.2, v.co.z * 1.2))
        ob2 = mesh_obj(f"moldura_rampa{sx}", bm2, M_BRANCO, E)
        ob2.location = (sx * xa / 2, y0 + 0.4, zb + (za - zb) / 2 + 0.5)
        ob2.rotation_euler = (0, sx * ang, 0)
        bevel(ob2, 0.08)
    box("placa_fronton", (-3.2, y0 - 0.25, zb + 2.6), (3.2, y0 + 0.2, zb + 4.8), M_PEDRA, E, bev=0.08)
    text_obj("ano", "DESDE 1958", 0.95, (0, y0 - 0.3, zb + 3.7), (math.radians(90), 0, 0),
             mat_flat("letra_escura", (0.12, 0.1, 0.09), rough=0.6), E, FONT, extrude=0.04)
pediment()

# chaminés
for x in (-38, 38):
    box(f"chamine{x}", (x - 2, 126, Z_COR), (x + 2, 129.5, Z_COR + 15), M_TIJ, E)
    box(f"chamine_topo{x}", (x - 2.4, 125.6, Z_COR + 15), (x + 2.4, 129.9, Z_COR + 15.8), M_PEDRA, E, bev=0.06)

# torre do sino (cúpula)
def cupola(cx=0, cy=121):
    zb = Z_COR + 9.5
    box("cup_base", (cx - 4, cy - 4, zb), (cx + 4, cy + 4, zb + 5), M_BRANCO, E, bev=0.1)
    box("cup_base_cor", (cx - 4.6, cy - 4.6, zb + 5), (cx + 4.6, cy + 4.6, zb + 5.7), M_BRANCO, E, bev=0.08)
    box("cup_interior", (cx - 2.6, cy - 2.6, zb + 5.7), (cx + 2.6, cy + 2.6, zb + 10.5),
        mat_flat("sombra_int", (0.05, 0.05, 0.06), rough=0.9), E)
    posts = [((cx + sx * 3.6 - 0.6, cy + sy * 3.6 - 0.6, zb + 5.7), (cx + sx * 3.6 + 0.6, cy + sy * 3.6 + 0.6, zb + 10.5))
             for sx in (-1, 1) for sy in (-1, 1)]
    posts += [((cx - 3.0, cy - 3.9, zb + 5.7), (cx + 3.0, cy + 3.9, zb + 6.6))]
    boxes("cup_colunas", posts, M_BRANCO, E, bev=0.06)
    cyl("sino", cx, cy, zb + 7.2, zb + 9.6, 1.5, 0.7, M_OURO, E, seg=24)
    box("cup_cornija", (cx - 4.8, cy - 4.8, zb + 10.5), (cx + 4.8, cy + 4.8, zb + 11.4), M_BRANCO, E, bev=0.08)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=4.6 * 1.414, radius2=0.2, depth=6.5)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(45), 3, "Z"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=(cx, cy, zb + 11.4 + 3.25))
    mesh_obj("cup_telhado", bm, M_COBRE, E)
    cyl("cup_mastro", cx, cy, zb + 17.5, zb + 22, 0.12, None, M_FERRO, E, seg=8)
    sphere("cup_bola", (cx, cy, zb + 18.2), 0.45, M_OURO, E, sub=2)
    box("cata_vento", (cx - 2.2, cy - 0.06, zb + 20.5), (cx + 2.2, cy + 0.06, zb + 20.8), M_FERRO, E)
    poly_prism("cata_seta", [(cx + 2.2, zb + 20.1), (cx + 3.2, zb + 20.65), (cx + 2.2, zb + 21.2)], cy - 0.06, cy + 0.06, M_FERRO, E, axis="Y")
cupola()
# cúpula maior (como na referência): escala 1,35 a partir da base
_p = Vector((0, 121, Z_COR + 9.5))
_M = Matrix.Translation(_p) @ Matrix.Scale(1.35, 4) @ Matrix.Translation(-_p)
for ob in list(E.objects):
    if ob.name.startswith(("cup_", "sino", "cata_")):
        ob.matrix_world = _M @ ob.matrix_world

# mastro com a bandeira do Brasil
def bandeira_img():
    import numpy as np
    W, H = 700, 490
    img = bpy.data.images.get("bandeira_br") or bpy.data.images.new("bandeira_br", W, H)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    px = np.zeros((H, W, 4), np.float32); px[..., 3] = 1
    px[..., :3] = (0.0, 0.42, 0.18)
    cx, cy = W / 2, H / 2
    los = (np.abs(x - cx) / (W / 2 - 60) + np.abs(y - cy) / (H / 2 - 60)) <= 1
    px[los, :3] = (1.0, 0.78, 0.0)
    circ = (x - cx) ** 2 + (y - cy) ** 2 <= (H * 0.25) ** 2
    px[circ, :3] = (0.0, 0.15, 0.5)
    band = circ & (np.abs((y - cy) + (x - cx) * 0.18 + 8) < 10)
    px[band, :3] = (1, 1, 1)
    img.pixels.foreach_set(px.ravel())
    img.pack()
    return img
cyl("mastro", -30, 86, 0, 44, 0.32, 0.2, M_BRANCO, E, seg=12)
sphere("mastro_topo", (-30, 86, 44.4), 0.55, M_OURO, E, sub=2)
mb = bpy.data.materials.get("bandeira") or bpy.data.materials.new("bandeira")
mb.use_nodes = True
_b = principled(mb)
_nt = mb.node_tree
_ti = _nt.nodes.new("ShaderNodeTexImage"); _ti.image = bandeira_img()
_nt.links.new(_ti.outputs[0], _b.inputs["Base Color"])
_b.inputs["Roughness"].default_value = 0.8
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=20, y_segments=14, size=1)
uvl = bm.loops.layers.uv.new()
for f in bm.faces:
    for l in f.loops:
        l[uvl].uv = ((l.vert.co.x + 1) / 2, (l.vert.co.y + 1) / 2)
for v in bm.verts:
    u = (v.co.x + 1) / 2
    v.co = Vector((-30 + 0.3 + u * 10, 86 + math.sin(u * 5.5) * 0.8 * u, 37 + (v.co.y + 1) / 2 * 7))
fl = mesh_obj("bandeira", bm, mb, E, smooth=True)

# ---------- janelas ----------
Z1, Z2 = 4.4, 17.4
for sx in (-1, 1):
    for x in (25, 32, 39, 46, 53):
        win(sx * x, FY, Z1); win(sx * x, FY, Z2)
    win(sx * 11, PY, Z1); win(sx * 10, PY, Z2)
    for y in (108, 116, 124, 132):
        win(sx * HX, y, Z1, rot=sx * math.pi / 2); win(sx * HX, y, Z2, rot=sx * math.pi / 2)
win(0, PY, Z2)
for x in [v for v in range(-52, 53, 8) if abs(v) > 28]:
    win(x, BY, Z1, rot=math.pi); win(x, BY, Z2, rot=math.pi)

# ---------- entrada ----------
boxes("porta_moldura", [((-6, PY - 0.7, Z_PL), (-4.4, PY, 13.2)), ((4.4, PY - 0.7, Z_PL), (6, PY, 13.2)),
                        ((-6.4, PY - 0.9, 12.4), (6.4, PY, 13.4))], M_PEDRA, E, bev=0.06)
box("porta_fundo", (-4.4, PY - 0.2, Z_PL), (4.4, PY, 12.4), M_PORTA, E)
boxes("porta_folhas", [((-4.2, PY - 0.35, Z_PL), (-0.06, PY - 0.2, 10.8)),
                       ((0.06, PY - 0.35, Z_PL), (4.2, PY - 0.2, 10.8))], M_PORTA, E, bev=0.04)
boxes("porta_vidros", [((-3.6, PY - 0.42, 6.0), (-0.7, PY - 0.34, 10.2)),
                       ((0.7, PY - 0.42, 6.0), (3.6, PY - 0.34, 10.2)),
                       ((-4.2, PY - 0.3, 11.0), (4.2, PY - 0.22, 12.2))], M_VIDRO, E)
boxes("macanetas", [((-0.9, PY - 0.6, 6.2), (-0.5, PY - 0.35, 6.6)), ((0.5, PY - 0.6, 6.2), (0.9, PY - 0.35, 6.6))],
      M_OURO, E)
# faixa com o nome
box("entablamento", (-15, PY - 1.0, 13.6), (15, PY, 16.2), M_PEDRA, E, bev=0.08)
text_obj("nome_escola", "ESCOLA VALE VERDE", 1.35, (0, PY - 1.05, 14.9), (math.radians(90), 0, 0),
         bpy.data.materials["letra_escura"], E, FONT, extrude=0.06)
# lanternas (caixa de ferro com vidro âmbar e telhadinho)
def lantern(nm, x, y, z, face=-1):
    """Lanterna presa à parede; face=-1 -> parede voltada para -Y."""
    boxes(nm + "_ferro", [((x - 0.08, y + face * 1.1, z + 1.2), (x + 0.08, y, z + 1.4)),
                          ((x - 0.55, y + face * 1.65, z), (x + 0.55, y + face * 0.55, z + 0.18)),
                          ((x - 0.55, y + face * 1.65, z + 1.5), (x + 0.55, y + face * 0.55, z + 1.65))]
          + [((x + sx * 0.55 - 0.07, y + face * (1.1 + sy * 0.55) - 0.07, z), (x + sx * 0.55 + 0.07, y + face * (1.1 + sy * 0.55) + 0.07, z + 1.6))
             for sx in (-1, 1) for sy in (-1, 1)], M_FERRO, E)
    box(nm + "_vidro", (x - 0.45, y + face * 1.55 if face < 0 else y + 0.65, z + 0.18),
        (x + 0.45, y + face * 0.65 if face < 0 else y + 1.55, z + 1.5), M_LUZ, E)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=0.95, radius2=0.1, depth=0.7)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(45), 3, "Z"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=(x, y + face * 1.1, z + 2.0))
    mesh_obj(nm + "_tel", bm, M_FERRO, E)
    pl = bpy.data.lights.new(nm + "_luz", "POINT"); pl.energy = 25; pl.color = (1, 0.75, 0.45); pl.shadow_soft_size = 0.3
    po = bpy.data.objects.new(nm + "_luz", pl); po.location = (x, y + face * 1.1, z + 0.85); E.objects.link(po)

for x in (-7.6, 7.6):
    lantern(f"lant{x}", x, PY - 0.3, 8.0)

# degraus
boxes("degraus", [((-9, PY - 4.5, 0), (9, PY, 0.85)), ((-8, PY - 3.0, 0.85), (8, PY, 1.7)),
                  ((-7, PY - 1.5, 1.7), (7, PY, Z_PL))], M_PEDRA, E, bev=0.05)

# ---------- pátio da frente ----------
box("caminho", (-6, 24.6, 0), (6, PY - 4.5, 0.12), M_PISO, E)
box("praca_entrada", (-18, PY - 14, 0), (18, PY - 4.5, 0.12), M_PISO, E)
box("caminho_lateral", (-50, 62, 0), (50, 68, 0.11), M_PISO, E)

# muro baixo + gradil de ferro
GX = 7.5
seg = []
pil = []
for sx in (-1, 1):
    xa, xb = sorted((sx * (GX + 3.5), sx * 160))
    seg.append(((xa, 23.6, 0), (xb, 24.8, 2.4)))
    p = sx * (GX + 3.5) + sx * 24
    while abs(p) < 160:
        pil.append(((p - 1.2, 23.0, 0), (p + 1.2, 25.4, 7.2)))
        p += sx * 24
boxes("muro", seg + pil, M_TIJ, E)
caps = [((s[0][0], 23.3, 2.4), (s[1][0], 25.1, 2.85)) for s in seg]
caps += [((p[0][0] - 0.3, 22.7, 7.2), (p[1][0] + 0.3, 25.7, 7.8)) for p in pil]
boxes("muro_capa", caps, M_PEDRA, E, bev=0.06)

def fence(x0, x1):
    bars = []
    x = x0 + 0.4
    while x < x1 - 0.3:
        bars.append(((x - 0.07, 24.13, 2.85), (x + 0.07, 24.27, 8.0)))
        x += 0.75
    rails = [((x0, 24.05, 3.4), (x1, 24.35, 3.6)), ((x0, 24.05, 7.2), (x1, 24.35, 7.4))]
    return bars + rails

fs = []
for sx in (-1, 1):
    pc = sorted(abs((p[0][0] + p[1][0]) / 2) for p in pil if p[0][0] * sx > 0)
    edges = [GX + 3.5] + [v for c in pc for v in (c - 1.2, c + 1.2)] + [160]
    for i in range(0, len(edges), 2):
        a0, a1 = edges[i], edges[i + 1]
        lo, hi = (a0, a1) if sx > 0 else (-a1, -a0)
        fs += fence(lo, hi)
boxes("grade", fs, M_FERRO, E)

# pilares do portão + lanternas + arco com o nome
for sx in (-1, 1):
    cx = sx * (GX + 1.75)
    box(f"pilar{sx}", (cx - 1.75, 22.6, 0), (cx + 1.75, 26.1, 11.5), M_TIJ, E)
    box(f"pilar_base{sx}", (cx - 2.0, 22.35, 0), (cx + 2.0, 26.35, 1.4), M_PEDRA, E, bev=0.06)
    box(f"pilar_capa{sx}", (cx - 2.2, 22.15, 11.5), (cx + 2.2, 26.55, 12.4), M_PEDRA, E, bev=0.08)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=2.6, radius2=0.5, depth=1.4)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(45), 3, "Z"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=(cx, 24.35, 13.1))
    mesh_obj(f"pilar_pir{sx}", bm, M_PEDRA, E)
    lantern(f"pl{sx}", cx, 22.6, 6.6)
    box(f"placa_bronze{sx}", (cx - 1.0, 22.5, 2.6), (cx + 1.0, 22.65, 4.0), M_OURO, E)

R0, cz = 9.6, 12.2
for k, rr in enumerate((R0, R0 - 1.7)):
    pts = [(rr * math.cos(a), 24.35, cz + rr * math.sin(a) * 0.9) for a in [math.radians(t) for t in range(0, 181, 6)]]
    tube(f"arco{k}", pts, 0.22, M_FERRO, E)
for t in range(10, 171, 16):
    a = math.radians(t)
    tube(f"arco_raio{t}", [((R0 - 1.7) * math.cos(a), 24.35, cz + (R0 - 1.7) * math.sin(a) * 0.9),
                           (R0 * math.cos(a), 24.35, cz + R0 * math.sin(a) * 0.9)], 0.1, M_FERRO, E)
txt = "ESCOLA VALE VERDE"
n = len(txt)
for i, ch in enumerate(txt):
    if ch == " ":
        continue
    t = math.radians(152 - (152 - 28) * i / (n - 1))
    rr = R0 - 0.85
    x, z = rr * math.cos(t), cz + rr * math.sin(t) * 0.9
    text_obj(f"arco_letra{i}", ch, 1.25, (x, 24.0, z), (math.radians(90), math.pi / 2 - t, 0), M_OURO, E, FONT,
             extrude=0.08)

# canteiros redondos com borda de pedra
def canteiro(cx, cy, r):
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=r)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(cx, cy, 0.18))
    mesh_obj(f"terra_{cx}_{cy}", bm, M_TERRA, E)
    rnd = random.Random(int(cx * 13 + cy))
    st = []
    nst = int(2 * math.pi * r / 1.15)
    for k in range(nst):
        a = 2 * math.pi * k / nst
        x, y = cx + math.cos(a) * (r + 0.4), cy + math.sin(a) * (r + 0.4)
        s = rnd.uniform(0.42, 0.55)
        st.append(((x - s, y - s, 0), (x + s, y + s, rnd.uniform(0.55, 0.8))))
    boxes(f"borda_{cx}_{cy}", st, M_PEDRAS, E, bev=0.18)
    instance("arb_canteiro", bpy.data.collections["arbusto"], (cx, cy, 0), rnd.uniform(0, 6), 1.3, E)
    fl = []
    for k in range(int(r * 6)):
        a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(r * 0.45, r * 0.9)
        fl.append((cx + math.cos(a) * d, cy + math.sin(a) * d))
    for j, (x, y) in enumerate(fl):
        m = PAPEIS[j % 5]
        sphere(f"flor_{cx}_{j}", (x, y, 0.55), 0.38, m, E, sub=1)

for sx in (-1, 1):
    canteiro(sx * 30, 45, 6.5)
    canteiro(sx * 30, 82, 5.0)

# arbustos junto à fachada
for x in list(range(-56, -19, 5)) + list(range(20, 57, 5)):
    instance("arb_fachada", bpy.data.collections["arbusto"], (x, FY - 3.2, 0), x * 0.7, 1.0, E)
for x in (-16, -12, 12, 16):
    instance("arb_fachada", bpy.data.collections["arbusto"], (x, PY - 2.6, 0), x * 0.7, 0.9, E)

# bancos ao longo do caminho
for sx in (-1, 1):
    for y in (40, 75):
        instance("banco", bpy.data.collections["banco"], (sx * 11, y, 0.1), -sx * math.pi / 2, 1.0, E)

# árvores do pátio
TR = [bpy.data.collections[n] for n in ("arvore_a", "arvore_b", "arvore_c", "arvore_d")]
rnd = random.Random(11)
for (x, y) in [(-48, 38), (48, 36), (-75, 55), (60, 48), (-100, 35), (102, 40), (-80, 95),
               (-110, 80), (160, 45), (-20, 52), (21, 56), (-70, 150), (72, 155), (-35, 185), (40, 190),
               (0, 195), (-120, 140), (60, 175)]:
    instance("arvore", TR[rnd.randrange(4)], (x, y, 0), rnd.uniform(0, 6.28), rnd.uniform(0.95, 1.2), E)

result = {"objs": len(E.objects)}

# mais árvores no entorno do terreno (laterais e fundos), fora do prédio e do estacionamento
for k in range(90):
    x = rnd.uniform(-175, 175); y = rnd.uniform(30, 225)
    if -75 < x < 75 and 80 < y < 185:
        continue
    if 62 < x < 155 and 52 < y < 158:
        continue
    if -14 < x < 14 or (-40 < x < 40 and y < 100):
        continue
    instance("arvore", TR[rnd.randrange(4)], (x, y, 0), rnd.uniform(0, 6.28), rnd.uniform(0.9, 1.25), E)
