"""SALA DA MÁQUINA (interior da torre velha da ponte, episódio "O seletor travado: o filme"): 32 × 24 × 20 (x ±16, y ±12, piso z 0).
Frente da cena = −Y (janelas, varanda); o SELETOR MESTRE fica na parede do fundo (+Y), virado para −Y.
- `sm_roda` (tampa de pote gigante: aro laranja com caneluras `sm_roda_caneluras` e 4 pegas `sm_roda_pegas`): origem no centro
  (0, 7,4, 8,6), raio 5,6; gire em Y no Blender (Z no three.js). `sm_coroa` (engrenagem r 6,6 atrás) gira junto.
- `sm_tela` (disco r 2,5, UV 0..1 virado para −Y: número em canvas), 12 LEDs `sm_led_1..12` (emissivo 0 apagado / ~5 aceso).
- Engrenagens `sm_eng_0..3` (origem no eixo, giram em Y; engrenam com a coroa), tubos de energia `sm_tubo_vidro_0..5` com o miolo
  emissivo `sm_tubo_luz_0..5` (origem na base z 2,2: escale Z de 0 a 1 para encher), nas laterais x ±14,2, y 1 / 4,5 / 8.
- Tablado de pedra com 3 degraus: x ±8, y 1,4 a 12, topo z 1,6 (os personagens ficam aqui, em y ≈ 5, com as mãos no aro).
- Painel `sm_painel` em (−10, −3) com a alavanca `sm_alavanca` (origem no pivô (−10, −3,6, 3,9); gire em X de −0,6 a +0,6).
- Varanda `sm_varanda` (x ±4, y −12 a −17, z 0) com guarda-corpo, atrás do vão central da parede da frente; janelas nos outros vãos.
- Alçapão da escada: vão x 9 a 15, y −10,5 a −4,5, degraus descendo para −X; guarda-corpo em volta.
Uso: blender -b --factory-startup --python scripts/modelos/sala_maquina.py"""
NOME, NOME_COLECAO = "sala_maquina", "CENARIO_SALA_MAQUINA"
import os
_S = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos")
exec(open(os.path.join(_S, "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(_S, "_sub.py"), encoding="utf-8").read())
rnd = random.Random(12)
M_TIJ = mat_foto("sm_tijolo", "red_brick", rough=0.85, tint=(0.92, 0.82, 0.76), normal=1.0)
M_PED = mat_foto("sm_pedra", "stone_wall", rough=0.85, tint=(0.86, 0.84, 0.80), normal=0.9)
M_PISO = mat_foto("sm_assoalho", "dark_wooden_planks", rough=0.65, tint=(1.0, 0.86, 0.70), normal=0.9)
M_TETO = mat_foto("sm_forro", "wood_planks", rough=0.8, tint=(0.72, 0.60, 0.48), normal=0.8)
M_VIGA = mat_foto("sm_viga_mad", "medieval_wood", rough=0.8, tint=(0.75, 0.62, 0.50), normal=0.8)
M_FERRO = mat_flat("sm_ferro", (0.16, 0.18, 0.20), rough=0.5, metal=0.7, noise=0.12)
M_FERRO2 = mat_flat("sm_ferro_azul", (0.20, 0.33, 0.38), rough=0.5, metal=0.45, noise=0.1)
M_LAT = mat_flat("sm_latao", (0.76, 0.55, 0.22), rough=0.36, metal=0.85)
M_COB = mat_flat("sm_cobre", (0.66, 0.34, 0.20), rough=0.4, metal=0.8)
M_ARO = mat_flat("sm_aro", (0.90, 0.38, 0.08), rough=0.42, coat=0.15)
M_PRATO = mat_flat("sm_prato", (0.50, 0.52, 0.55), rough=0.42, metal=0.75)
M_BASE = mat_flat("sm_base", (0.10, 0.11, 0.13), rough=0.5, metal=0.4)
M_TELA = mat_flat("sm_tela", (0.02, 0.025, 0.03), rough=0.25, emit=(1.0, 0.45, 0.08), emit_str=0.05)
M_CAIX = mat_flat("sm_caixilho", (0.80, 0.77, 0.69), rough=0.6)
M_VID = mat_flat("sm_vidro_tubo", (0.75, 0.92, 0.95), rough=0.05, alpha=0.18, spec=0.5)
M_MOST = mat_flat("sm_mostrador", (0.92, 0.88, 0.76), rough=0.6)
M_VERM2 = mat_flat("sm_vermelho", (0.72, 0.10, 0.07), rough=0.45)
M_PRETO = mat_flat("sm_preto", (0.05, 0.05, 0.06), rough=0.6)
M_PAPEL = mat_flat("sm_papel", (0.30, 0.47, 0.66), rough=0.8)
M_CAIXA = mat_foto("sm_caixote", "weathered_planks", rough=0.8, tint=(0.95, 0.78, 0.58), normal=0.7)
M_LAMP = mat_flat("sm_lampada_mat", (1.0, 0.88, 0.6), rough=0.3, emit=(1.0, 0.80, 0.45), emit_str=4.0)
X, Y, H = 16.0, 12.0, 20.0
def B(n, mn, mx, m, tam=8, bev=0.0):
    o = bloco(n, mn, mx, m, bev); uv_caixa(o, tam); return o
def eixo_y(o, loc):
    """malha feita com eixo Z -> eixo Y, frente (+Z) virada para −Y; origem em loc"""
    o.data.transform(Matrix.Rotation(math.pi / 2, 4, "X")); o.location = loc; return o
def engrenagem(nome, loc, r, n, esp, mat, raios=6):
    bm = bmesh.new(); k = n * 4; ri = r * 0.74; prof = (-0.5, -0.5, 0.45, 0.45); h = min(0.75, r * 0.2)
    L = {}
    for z in (-esp / 2, esp / 2):
        for q in ("e", "i"):
            L[q, z] = [bm.verts.new(((r + (h * prof[i % 4] if q == "e" else 0) if q == "e" else ri) * math.cos(math.tau * i / k), (r + h * prof[i % 4] if q == "e" else ri) * math.sin(math.tau * i / k), z)) for i in range(k)]
    a, b = -esp / 2, esp / 2
    for i in range(k):
        j = (i + 1) % k
        bm.faces.new((L["e", a][i], L["e", a][j], L["e", b][j], L["e", b][i])); bm.faces.new((L["i", a][j], L["i", a][i], L["i", b][i], L["i", b][j]))
        bm.faces.new((L["e", b][i], L["e", b][j], L["i", b][j], L["i", b][i])); bm.faces.new((L["e", a][j], L["e", a][i], L["i", a][i], L["i", a][j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    pe = [mesh_obj(nome, bm, mat, C)]
    for q in range(raios):
        o = box(nome + f"_r{q}", (0, -r * 0.09, -esp * 0.32), (r * 0.78, r * 0.09, esp * 0.32), mat, C); o.data.transform(Matrix.Rotation(math.tau * q / raios, 4, "Z")); pe.append(o)
    pe.append(cyl(nome + "_c", 0, 0, -esp * 0.62, esp * 0.62, r * 0.24, mat=mat, c=C, seg=24)); pe.append(cyl(nome + "_p", 0, 0, esp * 0.6, esp * 0.85, r * 0.1, mat=M_LAT, c=C, seg=16))
    o = join(pe, nome); bevel(o, 0.05, 2, harden=False); return eixo_y(o, loc)
def juntar(pe, nome): return join(pe, nome)

# ---------------- casca ----------------
AX0, AX1, AY0, AY1 = 9.0, 15.0, -10.5, -4.5      # alçapão
for i, (a, b) in enumerate((((-X, -Y), (AX0, Y)), ((AX0, AY1), (X, Y)), ((AX0, -Y), (X, AY0)), ((AX1, AY0), (X, AY1)))):
    B(f"sm_piso_{i}", (a[0], a[1], -0.5), (b[0], b[1], 0), M_PISO, 9)
B("sm_parede_fundo", (-X - 0.8, Y, -0.5), (X + 0.8, Y + 0.8, H), M_TIJ, 7)
def parede_vaos(nome, ax, pos, esp, u0, u1, vaos, z0v, z1v, porta=None):
    """parede com vãos; ax 'x' = corre em X (pos = y), 'y' = corre em Y (pos = x)."""
    def bl(n, ua, ub, za, zb, m=M_TIJ, e0=0.0, e1=0.0, t=7, bev=0.0):
        p0, p1 = min(pos, pos + esp) - e0, max(pos, pos + esp) + e1
        return B(n, (ua, p0, za) if ax == "x" else (p0, ua, za), (ub, p1, zb) if ax == "x" else (p1, ub, zb), m, t, bev)
    bl(nome + "_topo", u0, u1, z1v, H); u = u0
    for k, (a, b) in enumerate(vaos):
        z0 = porta[1] if porta and porta[0] == k else z0v
        bl(f"{nome}_pilar_{k}", u, a, -0.5, z1v); u = b
        if z0 > 0: bl(f"{nome}_peitoril_{k}", a, b, -0.5, z0)
        # moldura de pedra + verga + chave
        bl(f"{nome}_mold_{k}_e", a - 0.5, a, z0, z1v + 0.7, M_PED, 0.22, 0.22, 5, 0.06); bl(f"{nome}_mold_{k}_d", b, b + 0.5, z0, z1v + 0.7, M_PED, 0.22, 0.22, 5, 0.06)
        bl(f"{nome}_verga_{k}", a - 0.7, b + 0.7, z1v, z1v + 0.9, M_PED, 0.3, 0.3, 5, 0.06); bl(f"{nome}_chave_{k}", (a + b) / 2 - 0.5, (a + b) / 2 + 0.5, z1v - 0.1, z1v + 1.3, M_PED, 0.42, 0.42, 5, 0.06)
        if z0 > 0: bl(f"{nome}_soleira_{k}", a - 0.7, b + 0.7, z0 - 0.35, z0, M_PED, 0.45, 0.3, 5, 0.06)
        # caixilho
        pm = pos + esp / 2; cx = []
        def cb(ua, ub, za, zb, e=0.14): cx.append(((ua, pm - e, za), (ub, pm + e, zb)) if ax == "x" else ((pm - e, ua, za), (pm + e, ub, zb)))
        if not (porta and porta[0] == k):
            cb(a, a + 0.25, z0, z1v, 0.2); cb(b - 0.25, b, z0, z1v, 0.2); cb(a, b, z0, z0 + 0.25, 0.2); cb(a, b, z1v - 0.25, z1v, 0.2)
            for q in (1, 2): cb(a + (b - a) * q / 3 - 0.09, a + (b - a) * q / 3 + 0.09, z0, z1v)
            for q in (1, 2, 3): cb(a, b, z0 + (z1v - z0) * q / 4 - 0.09, z0 + (z1v - z0) * q / 4 + 0.09)
            boxes(f"{nome}_caixilho_{k}", cx, M_CAIX, C)
    bl(nome + "_pilar_fim", u, u1, -0.5, z1v)
parede_vaos("sm_frente", "x", -Y, -0.8, -X - 0.8, X + 0.8, [(-12.5, -6.5), (-3.2, 3.2), (6.5, 12.5)], 4.2, 13.5, porta=(1, 0.0))
parede_vaos("sm_lado_e", "y", -X, -0.8, -Y, Y, [(-9.0, -3.0)], 4.2, 13.5)
parede_vaos("sm_lado_d", "y", X, 0.8, -Y, Y, [(-9.0, -3.0)], 4.2, 13.5)
# rodapé de pedra, teto e vigas
for n, a, b in (("f", (-X, Y - 0.3, 0), (X, Y, 1.0)), ("e", (-X, -Y, 0), (-X + 0.3, Y, 1.0)), ("d", (X - 0.3, -Y, 0), (X, Y, 1.0))): B("sm_rodape_" + n, a, b, M_PED, 5, 0.05)
B("sm_teto", (-X - 0.8, -Y - 0.8, H), (X + 0.8, Y + 0.8, H + 0.6), M_TETO, 9)
for k, y in enumerate((-9, -3, 3, 9)): B(f"sm_viga_{k}", (-X, y - 0.5, H - 1.3), (X, y + 0.5, H), M_VIGA, 7, 0.08)
for k, x in enumerate((-8, 8)): B(f"sm_viga_l_{k}", (x - 0.4, -Y, H - 0.7), (x + 0.4, Y, H), M_VIGA, 7, 0.06)
for k, y in enumerate((-9, -3, 3, 9)):
    for s in (-1, 1):
        o = poly_prism(f"sm_mao_fr_{k}_{s}", [(s * X, H - 4.6), (s * (X - 0.5), H - 4.6), (s * (X - 3.6), H - 1.3), (s * (X - 4.3), H - 1.3), (s * X, H - 3.4)], y - 0.3, y + 0.3, M_VIGA, C, axis="Y"); uv_caixa(o, 6)
        B(f"sm_pilastra_{k}_{s}", (min(s * X, s * (X - 0.55)), y - 0.6, 0), (max(s * X, s * (X - 0.55)), y + 0.6, H - 4.4), M_PED, 5, 0.06) if y in (3, 9) else None
# varanda
B("sm_varanda", (-5, -17.5, -0.6), (5, -Y - 0.8, 0), M_PED, 5, 0.1)
gr = [((-5, -17.4, 3.1), (5, -17.1, 3.4)), ((-5, -17.4, 3.1), (-4.7, -12.8, 3.4)), ((4.7, -17.4, 3.1), (5, -12.8, 3.4)), ((-5, -17.35, 0.3), (5, -17.15, 0.5))]
gr += [((x / 2 - 0.07, -17.32, 0), (x / 2 + 0.07, -17.18, 3.1)) for x in range(-9, 10)] + [((s * 4.85 - 0.07, y / 2 - 0.07, 0), (s * 4.85 + 0.07, y / 2 + 0.07, 3.1)) for s in (-1, 1) for y in range(-34, -25)]
boxes("sm_varanda_gradil", gr, M_FERRO, C)
# alçapão e escada
for n, a, b in (("a", (AX0 - 0.3, AY0 - 0.3, -9), (AX1 + 0.3, AY0, -0.5)), ("b", (AX0 - 0.3, AY1, -9), (AX1 + 0.3, AY1 + 0.3, -0.5)), ("c", (AX1, AY0, -9), (AX1 + 0.3, AY1, -0.5)), ("d", (AX0 - 0.3, AY0, -9), (AX0, AY1, -0.5))): B("sm_poco_" + n, a, b, M_TIJ, 7)
B("sm_poco_fundo", (AX0, AY0, -9.2), (AX1, AY1, -9), M_PED, 5)
for k in range(9): B(f"sm_degrau_{k}", (AX1 - 0.66 * (k + 1), AY0, -0.95 * (k + 1)), (AX1 - 0.66 * k, AY1, -0.95 * (k + 1) + 0.35), M_PED, 5, 0.04)
gr = []
for a, b in (((AX0 - 0.1, AY0), (AX0 + 0.1, AY1)), ((AX0, AY1 - 0.1), (AX1, AY1 + 0.1)), ((AX0, AY0 - 0.1), (AX1, AY0 + 0.1))):
    for z in (1.6, 3.0): gr.append(((a[0], a[1], z), (b[0], b[1], z + 0.2)))
for x, y in [(AX0, AY0), (AX0, -7.5), (AX0, AY1), (12, AY1), (AX1, AY1), (12, AY0), (AX1, AY0)]: gr.append(((x - 0.14, y - 0.14, 0), (x + 0.14, y + 0.14, 3.2)))
boxes("sm_alcapao_gradil", gr, M_FERRO, C)

# ---------------- tablado e SELETOR MESTRE ----------------
for k, (hx, y0, z) in enumerate(((9.4, 0.0, 0.54), (8.7, 0.7, 1.08), (8.0, 1.4, 1.6))): B(f"sm_tablado_{k}", (-hx, y0, 0 if k == 0 else z - 0.54), (hx, Y, z), M_PED, 5, 0.07)
CX, CY, CZ, R = 0.0, 7.4, 8.6, 5.6
engrenagem("sm_coroa", (CX, 10.4, CZ), 6.6, 44, 0.7, M_FERRO2, 8)
eixo_y(cyl("sm_eixo", 0, 0, -3.8, 0.2, 1.5, mat=M_FERRO, c=C, seg=32), (CX, 8.2, CZ))
b = cyl("sm_base_disco", 0, 0, -0.5, 0.5, R - 0.25, mat=M_BASE, c=C, seg=96); bevel(b, 0.1, 2); eixo_y(b, (CX, CY + 0.5, CZ))
roda = oval("sm_roda", R, R, -0.75, 0.75, M_ARO, r_in=(R - 1.15, R - 1.15), n=120, bev=0.16); eixo_y(roda, (CX, CY, CZ))
pe = []
for k in range(48):
    o = cyl(f"_n{k}", R - 0.02, 0, -0.62, 0.62, 0.2, mat=M_ARO, c=C, seg=12); o.data.transform(Matrix.Rotation(math.tau * k / 48, 4, "Z")); pe.append(o)
s = eixo_y(join(pe, "sm_roda_caneluras"), (CX, CY, CZ)); pe = []
for k in range(4):
    a = math.tau * (k + 0.5) / 4; M = Matrix.Rotation(a, 4, "Z")
    for q in (-0.9, 0.9): o = cyl(f"_p{k}{q}", R - 0.6, q, 0.7, 1.35, 0.17, mat=M_LAT, c=C, seg=14); o.data.transform(M); pe.append(o)
    o = cyl(f"_pb{k}", 0, 0, -1.25, 1.25, 0.2, mat=M_LAT, c=C, seg=16); o.data.transform(M @ Matrix.Translation((R - 0.6, 0, 1.4)) @ Matrix.Rotation(math.pi / 2, 4, "X")); pe.append(o)
h = eixo_y(join(pe, "sm_roda_pegas"), (CX, CY, CZ))
mk = box("sm_roda_marca", (-0.14, R - 1.05, 0.7), (0.14, R - 0.1, 0.86), M_CAIX, C, bev=0.04); eixo_y(mk, (CX, CY, CZ))
for o in (s, h, mk): o.parent = roda; o.matrix_parent_inverse = Matrix.Translation(Vector((CX, CY, CZ))).inverted()
p = oval("sm_moldura", R - 1.15, R - 1.15, 0.0, 0.45, M_PRATO, r_in=(2.5, 2.5), n=96, bev=0.08); eixo_y(p, (CX, CY, CZ))
a_ = oval("sm_moldura_latao", 2.85, 2.85, 0.4, 0.75, M_LAT, r_in=(2.5, 2.5), n=96, bev=0.08); eixo_y(a_, (CX, CY, CZ))
# tela redonda com UV 0..1
bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); n = 72
f = bm.faces.new([bm.verts.new((2.5 * math.cos(math.tau * i / n), 0, 2.5 * math.sin(math.tau * i / n))) for i in range(n)]); bm.normal_update()
if f.normal.y > 0: f.normal_flip()
for l in f.loops: l[lay].uv = (0.5 + l.vert.co.x / 5, 0.5 + l.vert.co.z / 5)
mesh_obj("sm_tela", bm, M_TELA, C, loc=(CX, CY - 0.3, CZ))
for k in range(1, 13):
    phi = math.radians(-150 + (k - 1) * 300 / 11); col = (1.0, 0.12, 0.05) if k > 10 else (0.25, 1.0, 0.5) if k > 3 else (1.0, 0.6, 0.1)
    ml = mat_flat(f"sm_led_{k}", tuple(0.12 + 0.25 * c for c in col), rough=0.3, emit=col, emit_str=1.2 if k == 1 else 0.0)
    eixo_y(cyl(f"_lb{k}", 0, 0, 0, 0.12, 0.34, mat=M_BASE, c=C, seg=20), (CX + 3.65 * math.sin(phi), CY - 0.45, CZ + 3.65 * math.cos(phi)))
    sphere(f"sm_led_{k}", (CX + 3.65 * math.sin(phi), CY - 0.56, CZ + 3.65 * math.cos(phi)), 0.25, ml, C, sub=3, scale=(1, 0.6, 1))
pe = [o for o in C.objects if o.name.startswith("_lb")]; [o.data.transform(o.matrix_basis) or o.matrix_basis.identity() for o in pe]; join(pe, "sm_led_bases")
# mancais de ferro segurando o seletor
for s in (-1, 1):
    o = poly_prism(f"sm_mancal_{s}", [(s * 2.2, 1.6), (s * 5.6, 1.6), (s * 5.0, 3.4), (s * 2.6, 5.4), (s * 1.6, 5.4)], 8.6, 9.8, M_FERRO, C, axis="Y"); bevel(o, 0.08, 2)
# placa SELETOR MESTRE
bloco("sm_placa", (-4.8, 8.05, 16.75), (4.8, 8.3, 18.55), M_BASE, 0.08); bloco("sm_placa_borda", (-5.0, 8.15, 16.55), (5.0, 8.4, 18.75), M_LAT, 0.08)
text_obj("sm_placa_texto", "SELETOR MESTRE", 1.02, (0, 7.98, 17.62), (math.pi / 2, 0, 0), M_LAT, C, font=serif_font(), extrude=0.05)
for q in (-3.8, 3.8): bloco(f"sm_placa_haste_{q}", (q - 0.1, 8.2, 18.7), (q + 0.1, 8.7, 19.2), M_FERRO, 0)
# engrenagens que engrenam com a coroa
for k, (x, z, r, nd, m) in enumerate(((-9.4, 12.02, 3.4, 23, M_LAT), (-12.45, 7.35, 2.2, 15, M_FERRO), (7.54, 13.88, 2.6, 17, M_COB), (10.75, 8.35, 3.8, 25, M_FERRO2))):
    engrenagem(f"sm_eng_{k}", (x, 10.4, z), r, nd, 0.6, m); eixo_y(cyl(f"sm_eng_eixo_{k}", 0, 0, -1.6, 0, 0.35, mat=M_FERRO, c=C, seg=16), (x, 10.4, z))
# ---------------- tubos de energia ----------------
k = 0
for s in (-1, 1):
    for y in (1.0, 4.5, 8.0):
        x = s * 14.2
        cyl(f"sm_tubo_base_{k}", x, y, 0, 2.0, 1.05, 0.9, M_FERRO, C, 28); cyl(f"sm_tubo_colar_{k}", x, y, 1.9, 2.3, 1.0, mat=M_LAT, c=C, seg=28)
        cyl(f"sm_tubo_vidro_{k}", x, y, 2.2, 13.0, 0.78, mat=M_VID, c=C, seg=28, caps=False); cyl(f"sm_tubo_colar2_{k}", x, y, 12.9, 13.3, 1.0, mat=M_LAT, c=C, seg=28); cyl(f"sm_tubo_topo_{k}", x, y, 13.3, 14.6, 0.95, 0.5, M_FERRO, C, 28)
        ml = mat_flat(f"sm_tubo_luz_{k}", (0.02, 0.45, 0.16), rough=0.4, emit=(0.06, 1.0, 0.32), emit_str=0.9)
        o = cyl(f"sm_tubo_luz_{k}", 0, 0, 0, 10.6, 0.5, mat=ml, c=C, seg=20); o.location = (x, y, 2.3)
        for z in (5.8, 9.4): cyl(f"sm_tubo_anel_{k}_{z}", x, y, z, z + 0.25, 0.86, mat=M_LAT, c=C, seg=28)
        tube(f"sm_cano_{k}", [(x, y, 14.5), (x, y, 15.6 + 0.5 * (k % 3)), (x, 11.2, 15.6 + 0.5 * (k % 3)), (s * (5.4 - 0.9 * (k % 3)), 11.2, 15.6 + 0.5 * (k % 3)), (s * (5.4 - 0.9 * (k % 3)), 11.2, 12.5)], 0.22, (M_COB, M_LAT, M_FERRO2)[k % 3], C); k += 1
# ---------------- painel, alavanca, mostradores ----------------
o = poly_prism("sm_painel", [(-4.6, 0), (-1.6, 0), (-1.6, 4.4), (-2.6, 4.4), (-4.6, 3.1)], -13.2, -7.2, M_FERRO2, C, axis="X"); bevel(o, 0.1, 2)
nrm = Vector((0, -1.3, 2.0)).normalized()
def no_painel(x, t): return Vector((x, -4.6 + 2.0 * t, 3.1 + 1.3 * t))
for k, x in enumerate((-12.4, -11.2, -8.0)):
    c = no_painel(x, 0.62); disco_normal(f"sm_man_aro_{k}", c, nrm, 0.52, 0.16, M_LAT, 28); disco_normal(f"sm_man_{k}", c + nrm * 0.16, nrm, 0.43, 0.03, M_MOST, 28)
    v = Vector((math.cos(0.6 + k), 0, 0)) + nrm.cross(Vector((1, 0, 0))) * -math.sin(0.6 + k); disco_normal(f"sm_man_pont_{k}", c + nrm * 0.22, v, 0.035, 0.34, M_VERM2, 8)
for k in range(5): c = no_painel(-12.6 + k * 0.62, 0.2); disco_normal(f"sm_botao_{k}", c, nrm, 0.17, 0.16, (M_VERM2, M_LAT, M_PRETO)[k % 3], 16)
al = [cyl("sm_alavanca", 0, 0, 0, 2.6, 0.14, mat=M_PRATO, c=C, seg=14), sphere("_al2", (0, 0, 2.75), 0.34, M_VERM2, C, 3)]
o = join(al, "sm_alavanca"); o.location = (-9.6, -3.3, 3.8); o.rotation_euler = (-0.35, 0, 0); bloco("sm_alavanca_base", (-9.95, -3.95, 3.35), (-9.25, -2.65, 4.2), M_BASE, 0.06)
for k, (x, z, r) in enumerate(((-13.6, 16.4, 1.1), (13.4, 16.4, 1.1))):
    for q, (rr, e, m) in enumerate(((r, 0.35, M_LAT), (r - 0.18, 0.4, M_MOST))): eixo_y(cyl(f"sm_relogio_{k}_{q}", 0, 0, 0, e, rr, mat=m, c=C, seg=36), (x, Y - 0.02, z))
    bloco(f"sm_relogio_{k}_p", (x - 0.05, Y - 0.5, z), (x + 0.05, Y - 0.44, z + r * 0.65), M_VERM2, 0)
# mesa com o desenho da torre, caixotes, barris, correntes
B("sm_mesa_tampo", (-15.2, -1.0, 3.0), (-10.6, 0.0 + 1.6 - 3.2, 3.2), M_CAIXA, 5) if False else None
for k, (x, y, z, s, a) in enumerate(((5.6, -9.6, 0, 2.6, 0.2), (5.2, -9.8, 2.6, 1.9, -0.25), (-5.6, -10.0, 0, 2.3, -0.1), (-14.0, -10.2, 0, 2.6, 0.12))):
    pe = [box(f"_c{k}", (-s / 2 + 0.08, -s / 2 + 0.08, 0.05), (s / 2 - 0.08, s / 2 - 0.08, s - 0.05), M_CAIXA, C)]
    e = 0.24
    for u in (-1, 1):
        for w in (-1, 1):
            pe.append(box(f"_c{k}a{u}{w}", (u * s / 2 - (e if u > 0 else 0), w * s / 2 - (e if w > 0 else 0), 0), (u * s / 2 + (0 if u > 0 else e), w * s / 2 + (0 if w > 0 else e), s), M_VIGA, C))
            z0 = 0 if u < 0 else s - e
            pe.append(box(f"_c{k}b{u}{w}", (-s / 2, w * s / 2 - (e if w > 0 else 0), z0), (s / 2, w * s / 2 + (0 if w > 0 else e), z0 + e), M_VIGA, C)); pe.append(box(f"_c{k}d{u}{w}", (w * s / 2 - (e if w > 0 else 0), -s / 2, z0), (w * s / 2 + (0 if w > 0 else e), s / 2, z0 + e), M_VIGA, C))
    o = join(pe, f"sm_caixote_{k}"); uv_caixa(o, 4); o.location = (x, y, z); o.rotation_euler = (0, 0, a)
for k, (x, y) in enumerate(((-14.6, -6.6), (-12.6, -7.2))):
    prof = [(0, 0), (0.95, 0), (1.12, 0.9), (1.18, 1.6), (1.12, 2.3), (0.95, 3.2), (0, 3.2)]; o = torno(f"sm_barril_{k}", prof, M_CAIXA, 28); uv_caixa(o, 4); o.location = (x, y, 0)
    for q, z in enumerate((0.45, 1.15, 2.05, 2.75)): cyl(f"sm_barril_aro_{k}_{q}", x, y, z - 0.09, z + 0.09, 1.02 + (0.13 if 1 < z < 2.2 else 0.05), mat=M_FERRO, c=C, seg=28)
for k, (x, y, z) in enumerate(((-7.2, 0.2, 13.2), (7.2, -1.2, 12.4))):
    pe = []
    for q in range(int((H - 1 - z) / 0.42)):
        o = oval(f"_e{k}_{q}", 0.2, 0.28, -0.05, 0.05, M_FERRO, r_in=(0.12, 0.2), n=12, bev=0); o.data.transform(Matrix.Translation((0, 0, z + q * 0.42)) @ Matrix.Rotation((q % 2) * math.pi / 2, 4, "Z") @ Matrix.Rotation(math.pi / 2, 4, "X")); pe.append(o)
    o = join(pe, f"sm_corrente_{k}"); o.location = (x, y, 0)
    cyl(f"sm_contrapeso_{k}", x, y, z - 2.6, z - 0.2, 0.75, mat=M_FERRO, c=C, seg=24); cyl(f"sm_contrapeso_aro_{k}", x, y, z - 1.5, z - 1.2, 0.8, mat=M_LAT, c=C, seg=24)
# lâmpadas pendentes
for k, (x, y) in enumerate(((-8, -3.0), (8, -3.0), (-9, 5), (9, 5), (0, -8))):
    cyl(f"sm_lamp_fio_{k}", x, y, 15.2, H - 0.7, 0.05, mat=M_PRETO, c=C, seg=6); cyl(f"sm_lamp_cupula_{k}", x, y, 14.3, 15.3, 1.25, 0.25, M_FERRO2, C, 28); sphere(f"sm_lampada_{k}", (x, y, 14.25), 0.38, M_LAMP, C, 3)
# canos e quadro de válvulas nas laterais
for s in (-1, 1):
    for k, z in enumerate((2.6, 3.4)): cil_y(f"sm_cano_lat_{s}_{k}", s * (X - 0.45), z, -Y, 0, 0.2, (M_COB, M_LAT)[k], 14)
    volante(f"sm_volante_{s}", (s * (X - 0.8), -10.6, 3.0), (-s, 0, 0), 0.8, M_VERM2)
# plantas da torre presas na parede da frente
for k, (x, z, w, h) in enumerate(((-5.0, 8.0, 2.2, 2.9), (5.0, 8.4, 2.3, 1.7))):
    bloco(f"sm_planta_{k}", (x - w / 2, -Y + 0.02, z - h / 2), (x + w / 2, -Y + 0.07, z + h / 2), M_PAPEL, 0)
    boxes(f"sm_planta_linhas_{k}", [((x - w * 0.3, -Y + 0.07, z - h * 0.35), (x - w * 0.27, -Y + 0.09, z + h * 0.35)), ((x + w * 0.27, -Y + 0.07, z - h * 0.35), (x + w * 0.3, -Y + 0.09, z + h * 0.35)), ((x - w * 0.3, -Y + 0.07, z + h * 0.33), (x + w * 0.3, -Y + 0.09, z + h * 0.35)), ((x - w * 0.3, -Y + 0.07, z - h * 0.05), (x + w * 0.3, -Y + 0.09, z - h * 0.03)), ((x - w * 0.3, -Y + 0.07, z - h * 0.35), (x + w * 0.3, -Y + 0.09, z - h * 0.33))], M_CAIX, C)
    o = oval(f"sm_planta_circ_{k}", h * 0.19, h * 0.19, 0, 0.02, M_CAIX, r_in=(h * 0.17, h * 0.17), n=40, bev=0); o.data.transform(Matrix.Rotation(-math.pi / 2, 4, "X")); o.location = (x, -Y + 0.07, z + h * 0.13)
cameras("CAM_SALA_MAQUINA", [("cam_sm_geral", (-11.5, -9.5, 6.5), (2.0, 7, 7.2), 17), ("cam_sm_frontal", (0, -10.5, 4.2), (0, 8, 7.6), 20), ("cam_sm_tablado", (6.6, 0.2, 3.0), (-1.2, 7.4, 7.6), 18),
                             ("cam_sm_varanda", (0, 3.5, 5.5), (0, -16, 4.2), 20), ("cam_sm_alto", (14.0, -1.5, 13.0), (-3, 2.5, 3.5), 17)])
luzes_revisao([(-8, -3, 13.4), (8, -3, 13.4), (-9, 5, 13.4), (9, 5, 13.4), (0, -2, 13.0)], 1500, (1, 0.86, 0.62))
fim("Cenarios", "Sala da máquina da torre velha da ponte: seletor mestre gigante em forma de tampa de pote, engrenagens, tubos de energia, painel com alavanca, varanda, alçapão com escada.", ("cenario", "torre", "maquina", "seletor", "engrenagens"))
