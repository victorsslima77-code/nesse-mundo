"""SUBMARINO — EXTERIOR + FUNDO DO MAR (cenário): o casco gigante visto de fora, alinhado com o `submarino_interior`
(eixo do casco em z 12 ao longo de Y, proa para −Y? NÃO: proa para +Y, popa/hélice para −Y). Comprimento ~212 (y −106..106), raio 29.
- `sub_casco` (torno), anéis de solda, `sub_vela` (torre) com `sub_escotilha_topo_aro` + `sub_escotilha_topo_tampa`
  (origem na dobradiça; gire em X de 0 = fechada a ~−1,9 = aberta) em (0, 4, 58), `sub_periscopio` (mastro, suba em Z),
  lemes de mergulho `sub_leme_vela_*`, cruz de lemes na popa `sub_leme_popa_*`, `sub_helice` (origem no eixo, gire em Y),
  `sub_farol_*` (emissivos na proa), `sub_janelas_luz` (escotilhas acesas: a cidade lá dentro; emissivo ~2,5, apague no blecaute).
- Fundo do mar `fundo_mar` (z ≈ −24, malha 1200 × 900) com pedras `pedra_*` e algas `alga_*`; a FOSSA começa em x > 90:
  borda `fossa_borda` e paredão até z −420 (escuridão). O submarino desce de lado em direção a ela.
Coordenadas de referência: submarino em (0, 0, 0); fossa: borda em x ≈ 95 a 120 (y −300..300).
Uso: blender -b --factory-startup --python scripts/modelos/submarino_exterior.py"""
NOME, NOME_COLECAO = "submarino_exterior", "CENARIO_SUBMARINO_EXTERIOR"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_sub.py"), encoding="utf-8").read())
rnd = random.Random(5)
M_CASCO = mat_foto("sbx_casco", "rusty_metal_02", rough=0.7, tint=(0.36, 0.44, 0.5), normal=1.0)
M_CASCO_ESC = mat_foto("sbx_casco_escuro", "metal_plate", rough=0.6, tint=(0.22, 0.26, 0.3), normal=1.0)
M_FAIXA = mat_flat("sbx_faixa_vermelha", (0.5, 0.1, 0.07), rough=0.6)
M_JANELA = mat_flat("sbx_janela_luz_mat", (1.0, 0.8, 0.5), rough=0.3, emit=(1.0, 0.72, 0.4), emit_str=2.5)
M_FAROL = mat_flat("sbx_farol_mat", (0.9, 0.97, 1.0), rough=0.2, emit=(0.85, 0.95, 1.0), emit_str=4.0)
M_AREIA = mat_foto("sbx_areia", "river_small_rocks", rough=0.95, tint=(0.42, 0.5, 0.52), normal=1.0)
M_ROCHA = mat_foto("sbx_rocha", "rock_face_03", rough=0.9, tint=(0.36, 0.42, 0.46), normal=1.0)
M_ALGA = [mat_flat(f"sbx_alga_{k}", c, rough=0.7) for k, c in enumerate(((0.12, 0.35, 0.2), (0.25, 0.4, 0.12), (0.3, 0.22, 0.12)))]
M_CORAL = [mat_flat(f"sbx_coral_{k}", c, rough=0.7) for k, c in enumerate(((0.75, 0.3, 0.35), (0.85, 0.55, 0.25), (0.5, 0.3, 0.6)))]
# ---------------- casco (torno ao longo de Y) ----------------
L = 106.0
def raio_y(t):  # t de −1 (popa) a 1 (proa)
    if t > 0.72: u = (t - 0.72) / 0.28; return RE * math.sqrt(max(0, 1 - u ** 2.2))
    if t < -0.6: u = (-0.6 - t) / 0.4; return RE * (1 - 0.86 * u ** 1.5)
    return RE
prof = [(raio_y(-1 + 2 * i / 80), -L + 2 * L * i / 80) for i in range(81)]
prof = [(max(r, 0.0), z) for r, z in prof]; prof[0] = (0.0, prof[0][1]); prof[-1] = (0.0, prof[-1][1])
casco = torno("sub_casco", prof, M_CASCO, steps=72)
casco.data.transform(Matrix.Rotation(-math.pi / 2, 4, "X")); casco.data.transform(Matrix.Translation((0, 0, ZC)))
uv_caixa(casco, 14.0)
for k, y in enumerate(range(-60, 76, 12)):
    r = raio_y(y / L) + 0.15
    o = oval(f"sub_solda_{k}", r, r, 0, 0.5, M_CASCO_ESC, r_in=(r - 0.4, r - 0.4), n=72, bev=0)
    o.data.transform(Matrix.Rotation(-math.pi / 2, 4, "X")); o.location = (0, y, ZC)
# faixa vermelha na linha d'água (embaixo)
anel_prisma("sub_faixa", RE, RE + 0.12, 200, 340, -64, 76, M_FAIXA, 30)
# janelas acesas (as escotilhas do interior, por fora)
bm = bmesh.new()
for z in ZESC:
    for s in (1, -1):
        for y in YESC:
            x = s * xw(z, RE + 0.05); n = Vector((x, 0, z - ZC)).normalized()
            g = bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=1.5, radius2=1.5, depth=0.2)
            q = Vector((0, 0, 1)).rotation_difference(n).to_matrix()
            for v in g["verts"]: v.co = q @ v.co + Vector((x, y, z))
mesh_obj("sub_janelas_luz", bm, M_JANELA, C)
for z in ZESC:
    for s in (1, -1):
        for y in YESC:
            x = s * xw(z, RE); n = Vector((x, 0, z - ZC)).normalized()
            disco_normal(f"sub_janela_aro_{z}_{s}_{y}", Vector((x, y, z)) - n * 0.1, n, 1.9, 0.45, M_CASCO_ESC, 24, 1.5)
# vela (torre)
ZT = ZC + RE - 2
vela = [poly_prism("sub_vela_corpo", [(-4.5, 0), (4.5, 0), (4.5, 20), (3.5, 24), (-3.5, 24), (-4.5, 20)], -14, 22, M_CASCO, C, axis="Y")]
vela[0].location = (0, 0, ZT); uv_caixa(vela[0], 8.0)
oval("sub_vela_proa", 4.5, 6, ZT, ZT + 24, M_CASCO, n=40, bev=0.3).location = (0, 22, 0)
oval("sub_vela_popa", 4.5, 4, ZT, ZT + 24, M_CASCO, n=40, bev=0.3).location = (0, -14, 0)
bloco("sub_vela_topo", (-3.6, -16, ZT + 24), (3.6, 26, ZT + 24.6), M_CASCO_ESC, 0.2)
for k, y in enumerate((-8, 0, 8, 16)):
    for s in (1, -1):
        disco_normal(f"sub_vela_vigia_{k}_{s}", (s * 4.4, y, ZT + 19), (s, 0, 0), 0.9, 0.3, M_JANELA, 16)
# escotilha do topo (aro + tampa com dobradiça em y = 2,3)
ZE = ZT + 24.6
oval("sub_escotilha_topo_aro", 2.4, 2.4, ZE, ZE + 0.9, M_CASCO_ESC, r_in=(1.8, 1.8), n=40, bev=0.1).location = (0, 4, 0)
tampa = [cyl("tampa_disco", 0, 0, 0, 0.5, 2.3, mat=M_CASCO, c=C, seg=40)]
tampa += volante("tampa_volante", (0, 0, 0.7), (0, 0, 1), 1.2, M_FAIXA)
curvas = [o for o in tampa if o.type != "MESH"]
t = join([o for o in tampa if o.type == "MESH"], "sub_escotilha_topo_tampa")
t.data.transform(Matrix.Translation((0, -2.3, 0))); t.location = (0, 4 + 2.3, ZE + 0.9)
bpy.context.view_layer.update()
for o in curvas: o.location = (0, 2.3, 0); o.parent = t
# periscópio e antenas
cyl("sub_periscopio", 1.0, 12, ZE, ZE + 9, 0.45, mat=M_CASCO_ESC, c=C, seg=16)
bloco("sub_periscopio_cabeca", (0.4, 11.0, ZE + 8.4), (1.6, 13.2, ZE + 9.6), M_CASCO_ESC, 0.2)
cyl("sub_antena", -1.2, 18, ZE, ZE + 12, 0.15, mat=M_CASCO_ESC, c=C, seg=8)
# lemes de mergulho na vela e cruz de lemes na popa
for s in (1, -1):
    poly_prism(f"sub_leme_vela_{'d' if s > 0 else 'e'}", [(12, -0.4), (18, -0.4), (18, 0.4), (12, 0.6)], 4.4 * s, 13 * s, M_CASCO_ESC, C, axis="X").location = (0, 0, ZT + 14)
for k, a in enumerate((0, 90, 180, 270)):
    o = poly_prism(f"sub_leme_popa_{k}", [(-98, 0), (-84, 0), (-90, 18), (-100, 18)], -0.5, 0.5, M_CASCO_ESC, C, axis="X")
    o.data.transform(Matrix.Rotation(math.radians(a), 4, "Y")); o.location = (0, 0, ZC)
# hélice
hel = [cyl("helice_cubo", 0, 0, 0, 3, 1.8, 1.2, mat=M_LATAO, c=C, seg=24)]
for k in range(5):
    p = poly_prism(f"helice_pa_{k}", [(1.2, -0.5), (9.5, -1.5), (10.5, 0.8), (1.2, 1.5)], -0.2, 0.2, M_LATAO, C, axis="Z")
    p.data.transform(Matrix.Rotation(math.radians(22), 4, "X")); p.data.transform(Matrix.Rotation(math.tau * k / 5, 4, "Z")); p.data.transform(Matrix.Translation((0, 0, 1.5)))
    hel.append(p)
h = join(hel, "sub_helice"); h.data.transform(Matrix.Rotation(math.pi / 2, 4, "X")); h.location = (0, -L - 2, ZC)
# faróis na proa
for k, (x, z) in enumerate(((-8, ZC + 3), (8, ZC + 3), (0, ZC - 6))):
    disco_normal(f"sub_farol_{k}", (x, L - 22 + abs(x) * 0.3, z), (x * 0.05, 1, 0.1), 1.6, 0.6, M_FAROL, 24)
# ---------------- fundo do mar + fossa ----------------
NX, NY = 120, 90
bm = bmesh.new(); vs = []
for j in range(NY + 1):
    row = []
    for i in range(NX + 1):
        x = -600 + 1200 * i / NX; y = -450 + 900 * j / NY
        z = -24 + 5 * ruido(Vector((x, y, 0)), 0.012, 4, 1.3) + 2 * ruido(Vector((x, y, 0)), 0.05, 3, 4.1)
        bx = 100 + 12 * ruido(Vector((0, y, 0)), 0.01, 3, 7)
        if x > bx: z = -24 - min(400, (x - bx) ** 1.35 * 2.2)
        row.append(bm.verts.new((x, y, z)))
    vs.append(row)
for j in range(NY):
    for i in range(NX): bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
fundo = mesh_obj("fundo_mar", bm, [M_AREIA, M_ROCHA], C, smooth=True)
mat_por_normal(fundo, 0.7, 0, 1); uv_caixa(fundo, 16.0)
for k in range(30):
    y = -420 + k * 29 + rnd.uniform(-8, 8)
    bola(f"fossa_borda_{k}", (102 + rnd.uniform(-6, 10), y, -26), rnd.uniform(8, 16), M_ROCHA, C, (1.2, 1.0, 0.7), 3, 0.35, 1.2, k)
for k in range(70):
    x, y = rnd.uniform(-400, 90), rnd.uniform(-420, 420)
    if abs(x) < 45 and abs(y) < 130: continue
    o = bola(f"pedra_{k}", (x, y, -24), rnd.uniform(2, 9), M_ROCHA, C, (1, rnd.uniform(0.7, 1.3), rnd.uniform(0.5, 0.9)), 3, 0.3, 1.4, k)
    uv_caixa(o, 6.0)
for k in range(160):
    x, y = rnd.uniform(-300, 95), rnd.uniform(-400, 400)
    if abs(x) < 40 and abs(y) < 120: continue
    h = rnd.uniform(6, 22); m = rnd.choice(M_ALGA); w = rnd.uniform(0, 6)
    pts = [(x + math.sin(t * 2 + w) * 0.9 * t, y + math.cos(t * 1.3 + w) * 0.6 * t, -24 + h * t / 4) for t in range(5)]
    tube(f"alga_{k}", pts, rnd.uniform(0.25, 0.5), m, C)
for k in range(45):
    x, y = rnd.uniform(-250, 95), rnd.uniform(-380, 380)
    if abs(x) < 40 and abs(y) < 120: continue
    bola(f"coral_{k}", (x, y, -24), rnd.uniform(1.2, 3.5), rnd.choice(M_CORAL), C, (1, 1, 1.4), 2, 0.5, 2.5, k)
cameras("CAM_SUBMARINO_EXTERIOR", [
    ("cam_ext_lado", (-150, -40, 20), (0, 0, 14), 20),
    ("cam_ext_proa", (60, 190, 10), (0, 40, 14), 22),
    ("cam_ext_fossa", (-60, -120, 70), (110, 40, -60), 16),
    ("cam_ext_vela", (-30, 40, 70), (0, 4, 62), 24),
])
luzes_revisao([(0, 0, 400)], 6.0, (0.6, 0.8, 1.0), "SUN")
fim("Cenarios", "Submarino gigante por fora (casco, vela com escotilha do topo, periscópio, lemes, hélice, faróis, janelas acesas) + fundo do mar com pedras, algas, corais e a borda da fossa.",
    ("cenario", "submarino", "exterior", "mar", "fundo do mar", "fossa"))
