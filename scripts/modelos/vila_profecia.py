"""VILA DA PROFECIA (episódio "Cheguei mil anos cedo demais"; serve de vila medieval verde): praça de pedra com a rocha da profecia,
igreja com torre e sino, casas de taipa clara e palha, poço, carroça, barracas, campo de milho, estradas, bosques e colinas em 360°.
Encaixes (empties): `slot_rocha` (asset rocha_profecia), `slot_casinha` (casinha_heroi), `slot_espantalho` (espantalho).
Sino: `vp_sino` (origem no eixo: balance em X). Chão plano (z 0) até ~150 da praça. Norte = +Y (igreja).
Uso: blender -b --factory-startup --python scripts/modelos/vila_profecia.py"""
NOME, NOME_COLECAO = "vila_profecia", "CENARIO_VILA_PROFECIA"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
MOD = os.path.join(SCRIPTS, "modelos")
exec(open(os.path.join(MOD, "_avatar_r6.py"), encoding="utf-8").read())
exec(open(os.path.join(MOD, "_medieval.py"), encoding="utf-8").read())
CAMS = coll("CAM_VILA_PROFECIA"); rnd = random.Random(21)
def pega(nome): i = _dr.index("def " + nome + "("); return _dr[i:_dr.index("\n\n\n", i)]
for n_ in ("poco_seco", "cerca", "carroca", "_arvore_bm"): exec("\n".join(l if "poco_corda" not in l else '    P.append(cyl("poco_corda", 0, 0, 4.9, 8.6, 0.07, mat=M_CORDA, c=C, seg=8))' for l in pega(n_).split("\n")))
CREME = os.path.join(ROOT, "biblioteca", "texturas", "casinha_heroi", "reboco_creme.jpg")
M_TAIPA = mat_tex("vp_reboco_creme", CREME, rough=0.95, spec=0.3); M_TAIPA2 = mat_tex("vp_reboco_ocre", CREME, rough=0.95, spec=0.3, tint=(1.0, 0.84, 0.58)); M_ROSA = mat_tex("vp_reboco_rosado", CREME, rough=0.95, spec=0.3, tint=(1.0, 0.80, 0.70))
M_GRAMA = mat_foto("vp_grama", "grass_ground", rough=0.95, tint=(0.66, 0.92, 0.46), normal=0.6); M_TRILHA = mat_foto("vp_estrada", "gravel_road", rough=0.95, tint=(0.95, 0.86, 0.70), normal=0.8)
M_PRACA = mat_foto("vp_calcamento", "cobblestone_floor_04", rough=0.85, tint=(0.95, 0.90, 0.82)); M_TERRA = mat_foto("vp_terra", "farm_soil", rough=0.95, tint=(0.9, 0.78, 0.64), normal=0.8)
M_IGREJA = mat_foto("vp_pedra_igreja", "stone_wall", rough=0.9, tint=(1.0, 0.95, 0.86)); M_TELHA = mat_foto("vp_telha", "roof_slates_02", rough=0.8, tint=(1.0, 0.50, 0.36))
M_COPA = [mat_flat("vp_copa_a", (0.10, 0.34, 0.05), rough=0.85, spec=0.3), mat_flat("vp_copa_b", (0.17, 0.42, 0.07), rough=0.85, spec=0.3), mat_flat("vp_copa_c", (0.27, 0.46, 0.08), rough=0.85, spec=0.3)]
M_VITRAL = [mat_flat("vp_vitral_azul", (0.05, 0.22, 0.62), rough=0.25, emit=(0.05, 0.22, 0.62), emit_str=0.5), mat_flat("vp_vitral_verm", (0.62, 0.05, 0.05), rough=0.25, emit=(0.62, 0.05, 0.05), emit_str=0.5), mat_flat("vp_vitral_ouro", (0.95, 0.60, 0.08), rough=0.25, emit=(0.95, 0.60, 0.08), emit_str=0.5)]
M_BRONZE = mat_flat("vp_bronze", (0.52, 0.30, 0.09), rough=0.32, metal=0.85); M_MILHO = [mat_flat("vp_milho_folha", (0.16, 0.36, 0.05), rough=0.8), mat_flat("vp_milho_folha2", (0.28, 0.44, 0.09), rough=0.8), mat_flat("vp_milho_espiga", (0.86, 0.56, 0.08), rough=0.5), mat_flat("vp_milho_pendao", (0.66, 0.50, 0.22), rough=0.85)]
M_TOLDO = [mat_flat("vp_toldo_verm", (0.58, 0.06, 0.05), rough=0.85), mat_flat("vp_toldo_creme", (0.86, 0.78, 0.60), rough=0.85), mat_flat("vp_toldo_azul", (0.07, 0.20, 0.40), rough=0.85)]
M_FLORES = [mat_flat("vp_flor_a", (0.90, 0.72, 0.10), rough=0.7), mat_flat("vp_flor_b", (0.86, 0.86, 0.90), rough=0.7), mat_flat("vp_flor_c", (0.72, 0.12, 0.22), rough=0.7)]; M_CAPIM2 = mat_flat("vp_capim", (0.17, 0.40, 0.06), rough=0.9); M_CAPIM2.use_backface_culling = False
ROCHA, CASINHA, ESPANT = (0.0, 6.0), (-96.0, -84.0), (-70.0, -84.0)
ESTR = [[(0, -33), (4, -80), (-6, -150), (20, -260), (-30, -420)], [(-33, 0), (-70, -8), (-130, -30), (-240, -20), (-420, -80)], [(33, 2), (80, 10), (150, 0), (260, 40), (420, 20)], [(-72, -9), (-80, -40), (-82, -64)]]


def d_estr(x, y): return min(_seg((x, y), a, b) for pl in ESTR for a, b in zip(pl, pl[1:]))
def _seg(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy))); return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)
def altura(x, y):
    r = math.hypot(x, y); k = sst(150, 330, r)
    return k * (3.0 * f(x, y, 0.008, 3.0) + 2.0) + sst(230, 620, r) * (46 + 40 * f(x, y, 0.0042, 9.0)) + sst(560, 1250, r) * (120 + 90 * f(x, y, 0.0028, 17.0)) * (0.75 + 0.25 * math.sin(math.atan2(y, x) * 3 + 1))


def terreno():
    for nome, ext, S, dz in (("vp_terreno", 240, 4.0, 0.0), ("vp_colinas", 1440, 24.0, -0.5)):
        n = int(2 * ext / S); bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); V = {}
        for i in range(n + 1):
            for j in range(n + 1): x, y = -ext + i * S, -ext + j * S; V[i, j] = bm.verts.new((x, y, altura(x, y) + dz))
        for i in range(n):
            for j in range(n):
                cxp, cyp = -ext + (i + 0.5) * S, -ext + (j + 0.5) * S
                if nome == "vp_colinas" and (max(abs(cxp), abs(cyp)) < 220 or math.hypot(cxp, cyp) > 1430): continue
                fc = bm.faces.new((V[i, j], V[i + 1, j], V[i + 1, j + 1], V[i, j + 1])); fc.smooth = True; m = f(cxp, cyp, 0.006, 5.0, 3); fc.material_index = 0
                for l in fc.loops: l[uvl].uv = (l.vert.co.x / (14 if ext < 300 else 40), l.vert.co.y / (14 if ext < 300 else 40))
        for v in [v for v in bm.verts if not v.link_faces]: bm.verts.remove(v)
        mesh_obj(nome, bm, [M_GRAMA], C, smooth=True)


def faixa(nome, pl, larg, mat, z, uvs=8.0):
    """estrada: fita com bordas irregulares sobre o terreno"""
    pts = []
    for a, b in zip(pl, pl[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, int(L / 3))
        for i in range(k): t = i / k; pts.append(Vector((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 0)))
    pts.append(Vector((*pl[-1], 0)))
    for _ in range(14): pts = [pts[0]] + [(pts[i - 1] + pts[i] * 2 + pts[i + 1]) / 4 for i in range(1, len(pts) - 1)] + [pts[-1]]
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); R_ = []
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); N = Vector((-T.y, T.x, 0)); w = [larg * 0.5 * (1 + 0.28 * noise.noise(Vector((i * 0.35, s * 9, 2)))) for s in (0, 1)]; row = []
        for k in (-1, -0.5, 0, 0.5, 1): q = p + N * (k * (w[0] if k < 0 else w[1])); row.append(bm.verts.new((q.x, q.y, altura(q.x, q.y) + z - (0.14 if abs(k) == 1 else 0))))
        R_.append(row)
    for A, B in zip(R_, R_[1:]):
        for k in range(4):
            fc = bm.faces.new((A[k + 1], A[k], B[k], B[k + 1])); fc.smooth = True
            for l in fc.loops: l[uvl].uv = (l.vert.co.x / uvs, l.vert.co.y / uvs)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for fc in bm.faces:
        if fc.normal.z < 0: fc.normal_flip()
    return mesh_obj(nome, bm, mat, C, smooth=True)


def praca():
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); ant = None; c0 = bm.verts.new((0, 0, 0.16)); n = 96
    for r in (11, 22, 33.5, 34.4):
        ring = [bm.verts.new((r * math.cos(math.tau * k / n), r * math.sin(math.tau * k / n), 0.16 if r < 34 else -0.2)) for k in range(n)]
        for k in range(n): j = (k + 1) % n; bm.faces.new((c0, ring[k], ring[j]) if ant is None else (ant[k], ring[k], ring[j], ant[j]))
        ant = ring
    for fc in bm.faces:
        for l in fc.loops: l[uvl].uv = (l.vert.co.x / 9, l.vert.co.y / 9)
    mesh_obj("vp_praca", bm, M_PRACA, C); P = []
    for k in range(84):       # meio-fio de pedras talhadas, aberto nas estradas
        a = math.tau * k / 84; x, y = 34.3 * math.cos(a), 34.3 * math.sin(a)
        if any(abs((math.degrees(a) - g_ + 180) % 360 - 180) < 8 for g_ in (0, 180, 270, 90)): continue
        o = cx("mf", (-1.15, -0.45, -0.3), (1.15, 0.45, 0.50 + 0.12 * rnd.random()), M_CANTARIA, bev=0.12, uv=2); o.rotation_euler = (0, 0, a + math.pi / 2); o.location = (x, y, 0); P.append(o)
    for rr, q in ((14.4, 40),):     # círculo de lajes claras em volta da rocha
        for k in range(q): a = math.tau * k / q; o = cx("lj", (-1.02, -0.7, 0), (1.02, 0.7, 0.26), M_CANTARIA, bev=0.07, uv=2); o.rotation_euler = (0, 0, a + math.pi / 2); o.location = (ROCHA[0] + rr * math.cos(a), ROCHA[1] + rr * 0.86 * math.sin(a), 0); P.append(o)
    juntar(P, "vp_meio_fio")


def ogiva(nome, xc, y, z0, w, h, mats, prof=0.5, n=8):
    """janela ogival (frente −Y) com moldura de pedra e vitral de 3 cores"""
    def arco(w, h, e):
        pts = [(-w / 2 - e, -e), (w / 2 + e, -e)]; hr = h - w * 0.8
        for k in range(n + 1): t = k / n; pts.append(((w / 2 + e) * (1 - t ** 1.7), hr + (w * 0.8 + e * 1.4) * t ** 0.75))
        return pts + [(-x, z) for x, z in pts[2:-1][::-1]]
    o = []; m = poly_prism(nome + "m", [(x, z) for x, z in arco(w, h, 0.42)], 0, prof, M_CANTARIA, C, axis="Y"); uv_caixa(m, 4); o.append(m)
    v = poly_prism(nome + "v", arco(w, h, 0), -0.10, 0.02, mats[0], C, axis="Y"); v.data.materials.clear(); [v.data.materials.append(q) for q in mats]; v.data.uv_layers.new(name="UVMap"); o.append(v)
    for k in range(3): r = 0.26 * w * (1 - 0.1 * k); c_ = cyl("vc", 0, 0, 0, 0.16, r, mat=mats[(k + 1) % 3], c=C, seg=8); c_.rotation_euler = (math.radians(90), 0, math.radians(22.5 * k)); c_.location = (0, -0.06, h * (0.18 + 0.25 * k)); o.append(c_)
    for k in (-1, 1): o.append(cx("vf", (k * w / 6 - 0.05, -0.2, 0), (k * w / 6 + 0.05, -0.08, h * 0.78), M_FERRO, bev=0))
    for k in range(1, 4): o.append(cx("vg", (-w / 2, -0.2, h * 0.21 * k - 0.05), (w / 2, -0.08, h * 0.21 * k + 0.05), M_FERRO, bev=0))
    j = juntar(o, nome); j.location = (xc, y, z0); return j


def igreja(x0, y0):
    P = []; W, L, H = 13.0, 46.0, 21.0; T = 8.4; HT = 46.0; y1 = 15.0
    P += [cx("n0", (-W, y1, -2), (W, y1 + L, H), M_IGREJA, uv=9, bev=0.1), cx("n1", (-W - 0.6, y1 - 0.3, -2), (W + 0.6, y1 + L + 0.6, 2.0), M_CANTARIA, uv=4, bev=0.15)]
    tn = telhado_duas_aguas("tn", -L / 2, L / 2, -W, W, H, 13.5, 1.6, M_TELHA, C, esp=0.7); uv_caixa(tn, 6); tn.rotation_euler = (0, 0, math.pi / 2); tn.location = (0, y1 + L / 2, 0); P.append(tn)
    for yy in (y1 + 0.1, y1 + L - 0.5): e_ = poly_prism("en", [(-W, H), (W, H), (0, H + 13.5)], yy, yy + 0.4, M_IGREJA, C, axis="Y"); uv_caixa(e_, 9); P.append(e_)
    for s in (-1, 1):
        for k in range(5):      # contrafortes e vitrais laterais
            yy = y1 + 3 + k * 10; xa, xb = sorted((s * W, s * (W + 2.2))); P += [cx("cf", (xa, yy - 1.1, -2), (xb, yy + 1.1, 14), M_IGREJA, uv=6, bev=0.12), cx("cg", (min(s * W, s * (W + 1.4)), yy - 1.1, 13.9), (max(s * W, s * (W + 1.4)), yy + 1.1, 17.2), M_CANTARIA, uv=4, bev=0.3)]
            if k < 4: j = ogiva(f"vl{s}{k}", 0, 0, 0, 3.4, 10.5, [M_VITRAL[(k + i) % 3] for i in range(3)]); j.rotation_euler = (0, 0, s * math.pi / 2); j.location = (s * (W + 0.28), yy + 5, 5.0); P.append(j)
    # torre na frente
    P += [cx("t0", (-T, 0, -2), (T, 2 * T, 33), M_IGREJA, uv=9, bev=0.1), cx("t1", (-T - 0.7, -0.7, -2), (T + 0.7, 2 * T + 0.7, 2.4), M_CANTARIA, uv=4, bev=0.18)]
    for z in (18.0, 32.6, HT - 0.2): P.append(cx("t2", (-T - 0.6, -0.6, z), (T + 0.6, 2 * T + 0.6, z + 0.9), M_CANTARIA, uv=4, bev=0.16))
    for sx in (-1, 1):
        for yy in (0.0, 2 * T - 3.4): P.append(cx("t3", (sx * T - (3.4 if sx > 0 else 0), yy, 33), (sx * T + (0 if sx > 0 else 3.4), yy + 3.4, HT), M_IGREJA, uv=9, bev=0.08))
        for q in (0, 1):
            for yy in (0.15, 2 * T - 0.15): pass
    for rot in range(4):        # arcos da sineira
        a = poly_prism("ar", [(-T + 3.3, 0), (-T + 3.3, -0.1)] + [(-(T - 3.3) * math.cos(math.pi * k / 12), -4.6 + 4.4 * math.sin(math.pi * k / 12)) for k in range(13)] + [(T - 3.3, 0)], -0.0, 1.2, M_CANTARIA, C, axis="Y"); uv_caixa(a, 4); a.data.transform(Matrix.Translation((0, -T, HT))); a.data.transform(Matrix.Rotation(rot * math.pi / 2, 4, "Z")); a.location = (0, T, 0); P.append(a)
        b = cx("pb", (-T + 3.2, -T + 0.2, 33), (T - 3.2, -T + 0.8, 35.4), M_CANTARIA, uv=4, bev=0.1); b.data.transform(Matrix.Rotation(rot * math.pi / 2, 4, "Z")); b.location = (0, T, 0); P.append(b)
    P.append(cx("pi", (-T, 0, HT), (T, 2 * T, HT + 0.8), M_IGREJA, uv=9, bev=0))
    ag = cyl("ag", 0, T, HT + 0.7, HT + 27, T * 1.36 + 0.9, 0.12, M_TELHA, C, seg=4, smooth=False); ag.data.transform(Matrix.Translation((0, T, 0)) @ Matrix.Rotation(math.pi / 4, 4, "Z") @ Matrix.Translation((0, -T, 0))); uv_caixa(ag, 6); P.append(ag)
    P += [sphere("bo", (0, T, HT + 27.2), 0.55, M_BRONZE, C, sub=2), cx("c0", (-0.18, T - 0.18, HT + 27.4), (0.18, T + 0.18, HT + 32), M_FERRO, bev=0.04), cx("c1", (-1.35, T - 0.18, HT + 30.1), (1.35, T + 0.18, HT + 30.5), M_FERRO, bev=0.04)]
    # portal, porta dupla, rosácea, degraus
    po = ogiva("po", 0, -0.75, 1.0, 6.6, 12.6, [M_TABUA, M_TABUA, M_TABUA], prof=1.0); P.append(po); po2 = ogiva("pq", 0, -0.35, 1.0, 8.2, 14.0, [M_CANTARIA] * 3, prof=0.6); P.append(po2)
    P += [cx("pm", (-0.12, -1.02, 1.0), (0.12, -0.84, 11.5), M_FERRO, bev=0.03)] + [cx("ph", (s * 0.5 if s > 0 else -3.1, -1.0, z), (3.1 if s > 0 else -0.5, -0.84, z + 0.35), M_FERRO, bev=0.03) for s in (-1, 1) for z in (3.0, 7.2)]
    for k in range(4): P.append(cx("dg", (-6.2 - k * 0.8, -2.2 - k * 1.1, -1), (6.2 + k * 0.8, -0.6, 1.0 - k * 0.25), M_CANTARIA, uv=4, bev=0.08))
    rs = [cyl("r0", 0, 0, 0, 0.5, 3.5, mat=M_CANTARIA, c=C, seg=40), cyl("r1", 0, 0, 0.4, 0.62, 2.9, mat=M_VITRAL[0], c=C, seg=40), cyl("r2", 0, 0, 0.5, 0.72, 0.8, mat=M_VITRAL[2], c=C, seg=20)]
    for k in range(8): a = math.tau * k / 8; rs += [cyl("r3", 1.85 * math.cos(a), 1.85 * math.sin(a), 0.5, 0.70, 0.62, mat=M_VITRAL[1 + k % 2], c=C, seg=16)]
    ro = juntar(rs, "ros"); ro.rotation_euler = (math.radians(90), 0, 0); ro.location = (0, -0.05, 25.4); P.append(ro)
    ig = juntar(P, "vp_igreja"); ig.location = (x0, y0, 0)
    si = [torno("s0", [(0.0, -0.2), (0.5, -0.25), (1.15, -0.7), (1.45, -1.8), (1.75, -3.3), (2.45, -4.4), (2.55, -4.75), (2.25, -4.75), (1.5, -3.3), (0.0, -1.0)], M_BRONZE, 36), cyl("s1", 0, 0, -5.2, -1.0, 0.12, mat=M_FERRO, c=C, seg=8), sphere("s2", (0, 0, -5.1), 0.42, M_FERRO, C, sub=2), cx("s3", (-T + 3.0, -0.35, -0.3), (T - 3.0, 0.35, 0.45), M_VIGA, uv=3)]
    s_ = juntar(si, "vp_sino"); s_.location = (x0, y0 + T, HT - 3.6)


def barraca(nome, x, y, rot, cores):
    P = [cx("b0", (-4.4, -1.5, 2.6), (4.4, 1.5, 2.95), M_TABUA_CLARA, uv=3)] + [cx("b1", (sx * 4.2 - 0.2, sy * 1.7 - 0.2, 0), (sx * 4.2 + 0.2, sy * 1.7 + 0.2, 8.0 if sy > 0 else 6.9), M_VIGA, uv=2) for sx in (-1, 1) for sy in (-1, 1)] + [cx("b2", (-4.3, -1.45, 0.2), (4.3, -1.2, 2.6), M_TABUA, uv=3)]
    for k in range(8):
        a = -4.8 + 1.2 * k; t = poly_prism("tl", [(-2.9, 6.55), (2.3, 8.25), (2.3, 8.4), (-2.9, 6.7)], a, a + 1.2, cores[k % 2], C, axis="X"); P.append(t); v = cyl("tv", a + 0.6, -2.9, 5.95, 6.65, 0.35, 0.6, cores[k % 2], C, seg=10); v.scale = (1, 0.12, 1); v.location = (0, -2.55, 0); P.append(v)
    for k in range(3):
        P.append(cx("bx", (-4.0 + 2.8 * k, -1.2, 2.95), (-1.8 + 2.8 * k, 1.2, 3.5), M_TABUA, uv=2))
        for q in range(10): P.append(sphere("fq", (-3.7 + 2.8 * k + 0.42 * (q % 5), -0.7 + 1.1 * (q // 5), 3.65), 0.33, M_FRUTA[(k + q % 2 * 3) % 4], C, sub=1))
    for p in P:
        if not p.data.uv_layers: p.data.uv_layers.new(name="UVMap")
    return pousar(juntar(P, nome), x, y, rot)


def milharal():
    R_ = random.Random(4); bm = bmesh.new()
    def folha(b, a, L, inc, mi):
        e = Vector((math.cos(a), math.sin(a), 0)); g_ = Vector((-e.y, e.x, 0)); ant = None
        for i in range(5):
            t = i / 4; w = 0.20 * math.sin(math.pi * min(1, 0.25 + 0.75 * t)) + (0.0 if i < 4 else -0.0); p = b + e * (L * t) + Vector((0, 0, inc * t - 1.5 * inc * t * t)); at = [bm.verts.new(p - g_ * w), bm.verts.new(p + g_ * w)]
            if ant: fc = bm.faces.new((ant[0], ant[1], at[1], at[0])); fc.material_index = mi
            ant = at
    for i in range(17):
        for j in range(16):
            x, y = -184 + i * 3.1 + R_.uniform(-0.35, 0.35), -136 + j * 4.2 + R_.uniform(-0.4, 0.4); h = R_.uniform(6.6, 8.2); b = Vector((x, y, altura(x, y)))
            s = bmesh.ops.create_cone(bm, cap_ends=False, segments=5, radius1=0.16, radius2=0.07, depth=h)
            for v in s["verts"]: v.co += b + Vector((0, 0, h / 2))
            for k in range(7): folha(b + Vector((0, 0, h * (0.16 + 0.105 * k))), 2.4 * k + R_.uniform(-0.3, 0.3), R_.uniform(1.7, 2.4), R_.uniform(0.9, 1.5), k % 2)
            for k in range(5): folha(b + Vector((0, 0, h - 0.1)), 1.26 * k, 0.6, 1.6, 3)
            for k in range(2):
                a = R_.uniform(0, 6.28); e = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
                for v in e["verts"]: v.co = Vector((v.co.x * 0.22, v.co.y * 0.22, v.co.z * 0.62)) + b + Vector((0.30 * math.cos(a), 0.30 * math.sin(a), h * (0.45 + 0.12 * k)))
                for fc in {q for v in e["verts"] for q in v.link_faces}: fc.material_index = 2
    ob = mesh_obj("vp_milharal", bm, M_MILHO, C, smooth=True); ob.data.uv_layers.new(name="UVMap")
    for m in M_MILHO: m.use_backface_culling = False


def arvores():
    R_ = random.Random(7); pts = {"perto": [], "meio": [], "longe": []}
    casas = [(o.location.x, o.location.y) for o in C.objects if o.name.startswith("casa_")] + [CASINHA, (0, 85), (0, 110)]
    def livre(x, y, d): return d_estr(x, y) > 9 and all(math.hypot(x - a, y - b) > d for a, b in casas) and not (-192 < x < -126 and -144 < y < -62) and math.hypot(x - ESPANT[0], y - ESPANT[1]) > 16
    tent = 0
    while len(pts["perto"]) < 46 and tent < 4000:
        tent += 1; a, r = R_.uniform(0, math.tau), R_.uniform(52, 200); x, y = r * math.cos(a), r * math.sin(a)
        if livre(x, y, 17) and all(math.hypot(x - p[0], y - p[1]) > 14 for p in pts["perto"]): pts["perto"].append((x, y))
    for _ in range(9000):
        a, r = R_.uniform(0, math.tau), 190 + 1000 * R_.random() ** 1.25; x, y = r * math.cos(a), r * math.sin(a); g_ = "meio" if r < 330 else "longe"
        if f(x, y, 0.006, 5.0, 3) < (0.05 if g_ == "longe" else 0.0) or not livre(x, y, 15) or len(pts[g_]) >= (170 if g_ == "meio" else 820): continue
        if g_ == "meio" and any(math.hypot(x - p[0], y - p[1]) < 10 for p in pts["meio"]): continue
        pts[g_].append((x, y))
    print("[vila] árvores:", {k: len(v) for k, v in pts.items()})
    for g_, sub in (("perto", 2), ("meio", 1), ("longe", 1)):
        mod = []
        for v in range(6):
            if g_ == "longe":
                bm = bmesh.new()
                for q, (dx, dy, dz, rr) in enumerate(((0, 0, 9.5, 5.4), (3.2, 1.0, 8.0, 3.8), (-2.8, -1.4, 8.3, 4.0))):
                    s = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rr)
                    for w in s["verts"]: w.co = w.co * (1 + 0.14 * noise.noise(w.co * 0.6 + Vector((v, q, 0)))) + Vector((dx, dy, dz))
                for fc in bm.faces: fc.material_index = 1 + v % 3
            else: bm = _arvore_bm(100 + v, 7 + v * 0.6, 5.5 + v * 0.5, 1 + v % 3, sub=sub)
            me = bpy.data.meshes.new("_a"); bm.to_mesh(me); bm.free(); mod.append(me)
        set_ = {}
        for (x, y) in pts[g_]: set_.setdefault(int((math.atan2(y, x) + math.pi) / math.tau * (6 if g_ != "perto" else 4)) % 6, []).append((x, y))
        for s_, L in set_.items():
            big = bmesh.new()
            for (x, y) in L:
                me = mod[R_.randrange(6)].copy(); me.transform(Matrix.Translation((x, y, altura(x, y) - 0.4)) @ Matrix.Rotation(R_.uniform(0, 6.28), 4, "Z") @ Matrix.Scale(R_.uniform(0.8, 1.3) * (1.45 if g_ == "longe" else 1), 4)); big.from_mesh(me); bpy.data.meshes.remove(me)
            o = mesh_obj(f"vp_arvores_{g_}_{s_}", big, [M_TRONCO] + M_COPA, C, smooth=True); uv_caixa(o, 3)
        for me in mod: bpy.data.meshes.remove(me)


def capim_flores():
    R_ = random.Random(12); bm = bmesh.new(); q = 0; t_ = 0
    while q < 1500 and t_ < 30000:
        t_ += 1; a, r = R_.uniform(0, math.tau), 35.5 + 130 * R_.random() ** 1.4; x, y = r * math.cos(a), r * math.sin(a)
        if d_estr(x, y) < 5.2 or math.hypot(x - CASINHA[0], y - CASINHA[1]) < 17 or (abs(x) < 16 and 45 < y < 112) or any(math.hypot(x - o.location.x, y - o.location.y) < 10 for o in CASAS): continue
        q += 1; z = altura(x, y) - 0.05; flor = R_.random() < 0.22
        for k in range(5):
            b = R_.uniform(0, 6.28); w = Vector((math.cos(b), math.sin(b), 0)) * 0.08; i_ = Vector((R_.uniform(-0.45, 0.45), R_.uniform(-0.45, 0.45), 0)); h = R_.uniform(0.55, 1.25); p = Vector((x + R_.uniform(-0.3, 0.3), y + R_.uniform(-0.3, 0.3), z))
            bm.faces.new([bm.verts.new(p - w), bm.verts.new(p + w), bm.verts.new(p + i_ + Vector((0, 0, h)))])
            if flor and k < 2:
                e = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.17); m = 1 + R_.randrange(3)
                for v in e["verts"]: v.co += p + i_ + Vector((0, 0, h + 0.05))
                for fc in {g_ for v in e["verts"] for g_ in v.link_faces}: fc.material_index = m
    o = mesh_obj("vp_capim", bm, [M_CAPIM2] + M_FLORES, C); o.data.uv_layers.new(name="UVMap")


CASAS = []
def construir():
    global M_TAIPA
    terreno(); praca(); faixa("vp_estrada_s", ESTR[0], 9.5, M_TRILHA, 0.10); faixa("vp_estrada_o", ESTR[1], 9.0, M_TRILHA, 0.10); faixa("vp_estrada_l", ESTR[2], 9.0, M_TRILHA, 0.10); faixa("vp_trilha_casinha", ESTR[3], 5.2, M_TRILHA, 0.12); faixa("vp_adro", [(0, 33), (0, 60)], 13.0, M_PRACA, 0.14, 9)
    faixa("vp_terra_milho", [(-160, -142), (-160, -68)], 54, M_TERRA, 0.14, 12)
    igreja(0, 62); n = 0; base = (M_TAIPA, M_TAIPA2, M_ROSA)
    def poe(x, y, rot, l, p, a): nonlocal n; global M_TAIPA, M_TAIPA2; c_ = base[n % 3]; M_TAIPA = M_TAIPA2 = c_; CASAS.append(casa(n, x, y, rot, l, p, a, "dia")); n += 1
    for g_, r, a in ((24, 56, 2), (49, 59, 1), (131, 59, 2), (156, 56, 1), (203, 55, 2), (232, 57, 1), (308, 57, 2), (336, 55, 1)):
        t = math.radians(g_); x, y = r * math.cos(t), r * math.sin(t); poe(x, y, math.atan2(-y, -x) + math.pi / 2, rnd.uniform(13, 16.5), rnd.uniform(10, 12), a)
    for x, y, rot, a in ((20, -84, -90, 1), (-14, -100, 90, 2), (19, -112, -90, 2), (-19, -128, 90, 1), (86, 27, 0, 2), (98, -10, 180, 1), (114, 25, 0, 1), (126, -18, 180, 2), (-108, 0, 8, 1), (-132, -8, 10, 2)):
        poe(x, y, math.radians(rot), rnd.uniform(12, 15), rnd.uniform(9.5, 11.5), a)
    poco_seco(-21, -12); carroca("vp_carroca", 21, -15, math.radians(28)); barraca("vp_barraca_1", 25, 9, math.radians(-112), (M_TOLDO[0], M_TOLDO[1])); barraca("vp_barraca_2", -25, 10, math.radians(112), (M_TOLDO[2], M_TOLDO[1]))
    cerca("vp_cerca_milho_s", (-190, -142), (-128, -142)); cerca("vp_cerca_milho_l", (-128, -142), (-128, -104)); cerca("vp_cerca_milho_n", (-190, -66), (-128, -66)); cerca("vp_cerca_quintal", (-76, -104), (-56, -92)); cerca("vp_cerca_quintal2", (-56, -92), (-56, -74))
    milharal(); P = []
    R_ = random.Random(3)       # muro baixo de pedras (beco onde o Nilo é cercado) e fardos de feno
    for k in range(15):
        for j in range(3): o = cx("mr", (-1.0, -0.7, 0), (1.0, 0.7, 0.98), M_CANTARIA, bev=0.14, uv=2); o.rotation_euler = (0, 0, R_.uniform(-0.06, 0.06)); o.location = (27 + 1.98 * k + (0.9 if j % 2 else 0), -44 + R_.uniform(-0.08, 0.08), 0.96 * j); P.append(o)
    juntar(P, "vp_muro_beco"); P = []
    for k, (x, y) in enumerate(((-62, -100), (-65.5, -101), (-63.5, -100.4), (34, -36), (37.5, -37))): o = cyl("ff", 0, 0, -1.7, 1.7, 1.5, mat=M_FENO, c=C, seg=20); o.rotation_euler = (math.radians(90), 0, R_.uniform(0, 3)); o.location = (x, y, 1.45 + (2.6 if k == 2 else 0)); uv_caixa(o, 3); P.append(o)
    juntar(P, "vp_fardos"); capim_flores(); arvores()
    for nm, (x, y), rot in (("slot_rocha", ROCHA, 0), ("slot_casinha", CASINHA, 128), ("slot_espantalho", ESPANT, 150)): e = bpy.data.objects.new(nm, None); e.empty_display_size = 4; e.location = (x, y, 0.16 if nm == "slot_rocha" else 0.0); e.rotation_euler = (0, 0, math.radians(rot)); C.objects.link(e)
    for n_, loc, al, an in (("cam_vp_aerea", (70, -190, 120), (0, 20, 4), 55), ("cam_vp_praca", (8, -33, 5), (0, 20, 17), 70), ("cam_vp_casinha", (-58, -62, 9), (-100, -86, 7), 60), ("cam_vp_rua", (3, -128, 6), (0, 0, 16), 50), ("cam_vp_milho", (-112, -112, 5), (-60, -40, 14), 60)):
        cd = bpy.data.cameras.new(n_); cd.angle = math.radians(an); cd.clip_end = 4000; o = bpy.data.objects.new(n_, cd); CAMS.objects.link(o); o.location = loc; o.rotation_euler = (Vector(al) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    dg = bpy.context.evaluated_depsgraph_get(); print("[vila] faces:", sum(len(o.evaluated_get(dg).data.polygons) for o in C.objects if o.type == "MESH"))


construir()
fim("Cenarios", "Vila da profecia: praça com vaga para a rocha, igreja com sino, casas claras de palha, poço, barracas, milharal, colinas e bosques 360°.", ("cenario", "vila", "medieval", "igreja", "dia"))
