"""A TARTARUGA GIGANTE (episódio "A cidade nas costas da tartaruga"): tartaruga marinha colossal que nada na superfície do
mar com uma cidade inteira sobre o casco (a cidade é o asset `cidade_casco`, mesma origem). Casco abaulado de escudos
(sulcos, cracas e algas na linha d'água), pescoço longo e CAMINHÁVEL com dobras de pele que servem de apoio, cabeça com bico,
olhos do tamanho de uma casa (leitosos: ela é cega) com pálpebras móveis, nadadeiras e cauda. Água de referência em z = 0.
Origem: centro do casco na linha d'água; frente (cabeça) para -Y.
Uso: blender -b --factory-startup --python scripts/modelos/tartaruga_gigante.py"""
import os
_D = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(_D) == "rascunho":
    __file__ = os.path.join(os.path.dirname(_D), "modelos", os.path.basename(__file__))
NOME, NOME_COLECAO = "tartaruga_gigante", "CENARIO_TARTARUGA_GIGANTE"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tartaruga.py"), encoding="utf-8").read())
CAMS = coll("CAM_TARTARUGA")
rnd = random.Random(7)

# ---------- materiais ----------
M_CASCO = mat_paleta("tg_casco", "rock_face_03", (0.16, 0.12, 0.07), (0.62, 0.52, 0.33), rough=0.75, normal=1.3)
M_ALGA = mat_paleta("tg_algas", "rock_face_03", (0.04, 0.09, 0.04), (0.26, 0.38, 0.15), rough=0.9, normal=1.2)
M_BARRIGA = mat_flat("tg_barriga", (0.72, 0.64, 0.42), rough=0.7, noise=0.08, noise_scale=0.02)
M_SULCO = mat_flat("tg_sulco", (0.09, 0.07, 0.04), rough=0.9)
M_CRACA = mat_flat("tg_craca", (0.50, 0.48, 0.43), rough=0.85, noise=0.1, noise_scale=0.5)
pc, pn = tex_escamas("tg_pele_v2", (0.42, 0.45, 0.33), (0.17, 0.18, 0.12), seed=3, n=260, var=0.10)
M_PELE = mat_cor_nor("tg_pele", pc, pn, rough=0.7, normal=0.9)
pc2, pn2 = tex_escamas("tg_pele_escura_v2", (0.30, 0.31, 0.23), (0.11, 0.11, 0.08), seed=5, n=200, var=0.10)
M_PELE_ESC = mat_cor_nor("tg_pele_escura", pc2, pn2, rough=0.7, normal=0.9)
M_BICO = mat_flat("tg_bico", (0.24, 0.22, 0.16), rough=0.45, coat=0.2)
M_OLHO = mat_flat("tg_olho", (0.74, 0.79, 0.80), rough=0.22, coat=0.6)          # leitoso: ela é cega
M_IRIS = mat_flat("tg_iris", (0.36, 0.47, 0.54), rough=0.3, coat=0.6)
M_PUPILA = mat_flat("tg_pupila", (0.20, 0.25, 0.30), rough=0.3, coat=0.6)
M_ESCURO = mat_flat("tg_narina", (0.05, 0.05, 0.04), rough=0.8)
M_AGUA = mat_flat("tg_agua_ref", (0.10, 0.45, 0.55), rough=0.05, alpha=0.28)   # transparente: dá para ver a barriga e as nadadeiras
try:
    M_AGUA.surface_render_method = "BLENDED"
except Exception:
    M_AGUA.blend_method = "BLEND"
M_AGUA.use_backface_culling = False

# ---------- 1. casco: domo de escudos + lábio na linha d'água + plastrão embaixo ----------
NA = 192
TS = [i / 64 for i in range(1, 65)]
LIP = [(1.02, -1.0), (1.04, -5.0), (1.05, -11.0), (1.045, -17.0)]     # (t, dz relativo à borda)
BAIXO = [(0.99, -26.0), (0.88, -40.0), (0.65, -50.0), (0.35, -56.0)]  # (t, z absoluto)
ANG = [2 * math.pi * k / NA for k in range(NA)]
bm = bmesh.new()
top = bm.verts.new((0, 0, ZTOP))
rows = [[bm.verts.new(pt(t, a)) for a in ANG] for t in TS]
rows += [[bm.verts.new((A * t * math.cos(a), B * t * math.sin(a), zr(a) + dz)) for a in ANG] for t, dz in LIP]
rows += [[bm.verts.new((A * t * math.cos(a), B * t * math.sin(a), z)) for a in ANG] for t, z in BAIXO]
bot = bm.verts.new((0, 0, -58))
n_top = len(TS) + len(LIP)
for k in range(NA):
    j = (k + 1) % NA
    bm.faces.new((top, rows[0][k], rows[0][j]))
    for r in range(len(rows) - 1):
        f = bm.faces.new((rows[r][k], rows[r + 1][k], rows[r + 1][j], rows[r][j]))
        zc = f.calc_center_median().z
        f.material_index = 2 if r >= n_top - 1 else (1 if (r >= len(TS) - 1 or zc < 12) else 0)
    bm.faces.new((bot, rows[-1][j], rows[-1][k])).material_index = 2
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
casco = mesh_obj("tg_casco", bm, [M_CASCO, M_ALGA, M_BARRIGA], C, smooth=True)
uv_caixa(casco, 40)

# sulcos entre os escudos (anel dos marginais, divisões radiais e dos costais) e cracas
sul = []
sul.append(tube("tg_sulco_anel", [Vector(pt(0.92, a, 0.3)) for a in ANG[::2]] + [Vector(pt(0.92, 0, 0.3))], 0.9, M_SULCO, C))
for k in range(30):
    a = 2 * math.pi * (k + 0.5) / 30
    sul.append(tube(f"tg_sulco_m{k}", [Vector(pt(0.92 + 0.08 * i / 8, a, 0.3)) for i in range(9)], 0.8, M_SULCO, C))
for k, a in enumerate([math.radians(d) for d in (-62, -22, 22, 62, 118, 158, 202, 242, -118, -158)]):
    sul.append(tube(f"tg_sulco_c{k}", [Vector(pt(0.3 + 0.62 * i / 14, a + 0.08 * math.sin(i), 0.3)) for i in range(15)], 1.0, M_SULCO, C))
join(sul, "tg_sulcos")
bm = bmesh.new()
for i in range(300):
    a = rnd.uniform(0, 2 * math.pi); t = rnd.uniform(0.93, 1.0)
    x, y, z = pt(t, a)
    for k in range(rnd.randint(1, 3)):
        r = rnd.uniform(0.5, 1.4)
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=r, radius2=r * 0.45, depth=r * 0.9)
        bmesh.ops.translate(bm, verts=g["verts"], vec=(x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), z + 0.2))
mesh_obj("tg_cracas", bm, M_CRACA, C)

# ---------- 2. pescoço caminhável (sai por baixo da borda da frente e sobe até a cabeça) ----------
CP = [Vector(p) for p in [(0, -180, -6), (0, -240, 0), (0, -278, 8), (0, -306, 17), (0, -330, 23), (0, -345, 26)]]   # nasce dentro do casco, acima do plastrão


def catmull(P, n=60):
    out = []
    Q = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        for k in range(n):
            s = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * s + (2 * p0 - 5 * p1 + 4 * p2 - p3) * s * s + (-p0 + 3 * p1 - 3 * p2 + p3) * s ** 3))
    out.append(P[-1])
    return out


path = catmull(CP)
L = [0.0]
for i in range(1, len(path)):
    L.append(L[-1] + (path[i] - path[i - 1]).length)
TOTAL = L[-1]
NSEG = 56
bm = bmesh.new(); ringv = []
d = 0.0; idx = 0
X = Vector((1, 0, 0))
while d <= TOTAL:
    while idx < len(L) - 2 and L[idx + 1] < d:
        idx += 1
    f = (d - L[idx]) / max(1e-6, L[idx + 1] - L[idx])
    c = path[idx].lerp(path[idx + 1], f)
    T = (path[idx + 1] - path[idx]).normalized()
    N = T.cross(X).normalized()
    if N.z < 0:
        N = -N
    u = d / TOTAL
    r = (24 - 7 * u) * (1 + 0.05 * max(0.0, math.cos(2 * math.pi * d / 6.5)) ** 8)   # dobras de pele (apoio)
    ringv.append([bm.verts.new(c + X * (math.cos(2 * math.pi * k / NSEG) * r * 1.12) + N * (math.sin(2 * math.pi * k / NSEG) * r * 0.95)) for k in range(NSEG)])
    d += 0.8
for a_, b_ in zip(ringv, ringv[1:]):
    for k in range(NSEG):
        j = (k + 1) % NSEG
        bm.faces.new((a_[k], a_[j], b_[j], b_[k]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
pescoco = mesh_obj("pescoco", bm, M_PELE, C, smooth=True)
uv_caixa(pescoco, 26)

# ---------- 3. cabeça ----------
H = Vector((0, -367, 30)); S = Vector((40, 60, 32)); R_OLHO = 9.0


def cabeca_pt(d):
    f = 1 - 0.38 * max(0.0, -d.y) ** 2
    zf = 1 - 0.14 * max(0.0, d.z) ** 2
    return H + Vector((d.x * S.x * f, d.y * S.y, d.z * S.z * f * zf))


def cabeca_nor(d):
    return Vector((d.x / S.x, d.y / S.y, d.z / S.z)).normalized()


bm = bmesh.new()
bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1.0)
for v in bm.verts:
    v.co = cabeca_pt(v.co.normalized())
for f in bm.faces:
    dd = (f.calc_center_median() - H)
    f.material_index = 1 if dd.y < -0.78 * S.y else 0
cab = mesh_obj("cabeca", bm, [M_PELE, M_BICO], C, smooth=True)
uv_caixa(cab, 26)
# boca (linha) e narinas
for s in (-1, 1):
    pts = []
    for k in range(14):
        b = math.radians(-90 + 62 * k / 13)
        dd = Vector((s * math.cos(b) * 0.97, math.sin(b) * 0.97, -0.25)).normalized()
        pts.append(cabeca_pt(dd) + cabeca_nor(dd) * 0.25)
    tube(f"tg_boca_{'d' if s > 0 else 'e'}", pts, 0.55, M_ESCURO, C)
    sphere(f"tg_narina_{'d' if s > 0 else 'e'}", cabeca_pt(Vector((s * 0.12, -0.93, 0.33)).normalized()), 1.3, M_ESCURO, C, sub=2, scale=(1, 1, 0.6))

# ---------- 4. olhos (do tamanho de uma casa) com pálpebras móveis ----------
UP = Vector((0, 0, 1))


def calota(name, c, r, dirv, ang_graus, mat):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=40, radius=r)
    ca = math.cos(math.radians(ang_graus))
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z / r < ca - 1e-4], context="VERTS")
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Vector((0, 0, 1)).rotation_difference(dirv).to_matrix())
    return mesh_obj(name, bm, mat, C, loc=c, smooth=True)


def palpebra(name, sup, pivo, ang):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=R_OLHO + 0.7)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not (v.co.x > -1.5 and ((v.co.z > -0.4) if sup else (v.co.z < 0.4)))], context="VERTS")
    ob = mesh_obj(name, bm, M_PELE_ESC, C, smooth=True)
    sm = ob.modifiers.new("esp", "SOLIDIFY"); sm.thickness = 0.7; sm.offset = 1.0
    ob.parent = pivo; ob.matrix_parent_inverse = Matrix.Identity(4)
    ob.rotation_euler = (0, ang, 0)
    uv_caixa(ob, 20)
    return ob


OLHOS = {}
for s, lado in ((1, "d"), (-1, "e")):
    dd = Vector((s * 0.80, -0.46, 0.38)).normalized()
    n = cabeca_nor(dd)
    c = cabeca_pt(dd) - n * 2.0
    Zf = (UP - n * UP.dot(n)).normalized(); Yf = Zf.cross(n)
    R = Matrix((n, Yf, Zf)).transposed()   # colunas: X = para fora, Y = eixo da dobradiça, Z = para cima
    sphere(f"olho_{lado}", c, R_OLHO, M_OLHO, C, sub=4)
    olhar = (n + Vector((0, -0.3, 0))).normalized()
    calota(f"iris_{lado}", c, R_OLHO + 0.06, olhar, 34, M_IRIS)
    calota(f"pupila_{lado}", c, R_OLHO + 0.12, olhar, 15, M_PUPILA)
    pivo = empty(f"olho_{lado}_pivo", c)
    pivo.matrix_world = Matrix.Translation(c) @ R.to_4x4()
    palpebra(f"palpebra_sup_{lado}", True, pivo, -1.15)    # 0 = fechada
    palpebra(f"palpebra_inf_{lado}", False, pivo, 0.9)
    anel = [c - n * 2.6 + (Yf * math.cos(2 * math.pi * k / 40) + Zf * math.sin(2 * math.pi * k / 40)) * (R_OLHO + 1.6) for k in range(41)]
    tube(f"tg_orbita_{lado}", anel, 2.2, M_PELE, C)
    OLHOS[lado] = c

# ---------- 5. nadadeiras e cauda ----------


def nadadeira(name, ctr, Lh, W, T, rz):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1.0)
    for v in bm.verts:
        lx = v.co.x; tp = 1 - 0.55 * ((lx + 1) / 2) ** 1.5
        v.co = Vector((lx * Lh, v.co.y * W * tp + 0.18 * W * lx * lx, v.co.z * T * (0.6 + 0.4 * tp)))
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(rz, 3, "Z"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=ctr)
    ob = mesh_obj(name, bm, M_PELE, C, smooth=True); uv_caixa(ob, 30)
    return ob


nadadeira("nadadeira_fd", (A + 40, -150, -5), 78, 26, 6, 0.45)
nadadeira("nadadeira_fe", (-A - 40, -150, -5), 78, 26, 6, math.pi - 0.45)
nadadeira("nadadeira_td", (185, 215, -7), 46, 20, 5, 0.9)
nadadeira("nadadeira_te", (-185, 215, -7), 46, 20, 5, math.pi - 0.9)
bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=9, radius2=1.5, depth=44)
bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(-math.pi / 2, 3, "X"))
bmesh.ops.translate(bm, verts=bm.verts, vec=(0, B + 18, -12))
cauda = mesh_obj("cauda", bm, M_PELE, C, smooth=True); uv_caixa(cauda, 30)

# ---------- 6. água de referência (esconda no three.js: o vídeo usa a água animada) ----------
plane("agua_ref", (-1500, -1500), (1500, 1500), 0.0, M_AGUA, C)

# ---------- câmeras ----------
OD = OLHOS["d"]
camera("cam_tg_aerea", (-460, -720, 320), (0, -60, 30), 50, CAMS)
camera("cam_tg_borda", (45, -232, 44), (0, -360, 36), 62, CAMS)
camera("cam_tg_pescoco", (6, -262, 34), (0, -370, 46), 62, CAMS)
camera("cam_tg_olho", (OD.x + 34, OD.y - 22, OD.z + 10), OD, 50, CAMS)
camera("cam_tg_mar", (-380, -330, 6), (0, -200, 30), 55, CAMS)
camera("cam_tg_agua", (-330, -60, 60), (-120, 20, -30), 55, CAMS)   # de cima, através da água
curvas_para_malha()
print("[modelo] olhos:", {k: tuple(round(x, 1) for x in v) for k, v in OLHOS.items()}, "pescoço:", round(TOTAL, 1))
fim("Cenarios", "Tartaruga marinha colossal (casco 400 x 500, topo z 75; pescoço caminhável de ~170 com dobras de apoio; cabeça com bico; olhos leitosos de raio 9 com pálpebras móveis; nadadeiras e cauda). Feita para levar a cidade_casco nas costas. Água de referência agua_ref em z 0.",
    ("tartaruga", "gigante", "casco", "mar", "olho", "cenario"))
