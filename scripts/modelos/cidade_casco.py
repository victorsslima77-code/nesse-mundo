"""A CIDADE DO CASCO (episódio "A cidade nas costas da tartaruga"): vila de pescadores sobre quase todo o casco da `tartaruga_gigante`
(mesma origem: carregue as duas juntas). Chão de pedra que acompanha o domo do casco, ~200 casinhas coloridas de reboco e
telha em anéis (fundações de pedra nos desníveis), 6 ruas radiais e um anel, praça no topo com coreto e bancos, farol
listrado, mureta de pedra na borda da cidade, portão de madeira com a PLACA DA REGRA na frente (texto no three.js, face
`placa_regra_face`), escadaria descendo até a borda e escada de corda até o pescoço, postes, árvores, píeres com barcos.
Origem: centro do casco na linha d'água; frente (pescoço) para -Y.
Uso: blender -b --factory-startup --python scripts/modelos/cidade_casco.py"""
import os
_D = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(_D) == "rascunho":
    __file__ = os.path.join(os.path.dirname(_D), "modelos", os.path.basename(__file__))
NOME, NOME_COLECAO = "cidade_casco", "CENARIO_CIDADE_CASCO"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tartaruga.py"), encoding="utf-8").read())
CAMS = coll("CAM_CIDADE_CASCO")
rnd = random.Random(21)
E = da_escola(["arvore_d", "arbusto", "poste", "banco"])
ACC = Acc()

# ---------- materiais ----------
M_PISO = mat_foto("cc_piso", "cobblestone_floor_04", rough=0.85, tint=(0.95, 0.9, 0.82), normal=1.0)
M_PRACA = mat_foto("cc_praca", "red_brick_pavers", rough=0.8, tint=(0.95, 0.88, 0.8), normal=1.0)
M_PEDRA = mat_foto("cc_pedra", "stone_wall", rough=0.85, tint=(0.88, 0.84, 0.78), normal=1.1)
CORES = [(0.55, 0.75, 0.95), (1.0, 0.86, 0.45), (0.98, 0.66, 0.66), (0.55, 0.9, 0.8), (0.95, 0.62, 0.42), (1.0, 0.98, 0.94), (0.78, 0.72, 0.95)]
M_REBOCO = [mat_foto(f"cc_reboco_{i}", "white_plaster_rough_01", rough=0.85, tint=c, normal=0.7) for i, c in enumerate(CORES)]
M_TELHA_R = mat_foto("cc_telha", "red_slate_roof_tiles_01", rough=0.8, tint=(1.0, 0.8, 0.72), normal=1.0)
M_TELHA_C = mat_foto("cc_telha_ardosia", "roof_slates_02", rough=0.8, tint=(0.75, 0.82, 0.92), normal=1.0)
M_MAD = mat_foto("cc_madeira", "wood_planks", rough=0.8, tint=(0.95, 0.8, 0.62), normal=1.0)
M_MAD_ESC = mat_foto("cc_madeira_escura", "dark_wooden_planks", rough=0.8, tint=(0.9, 0.8, 0.7), normal=1.0)
M_MOLDURA = mat_flat("cc_moldura", (0.88, 0.86, 0.8), rough=0.6)
M_VIDRO = mat_flat("cc_janela_luz", (0.16, 0.2, 0.24), rough=0.15, spec=0.6, emit=(1.0, 0.78, 0.45), emit_str=0.12)  # à noite suba o emissivo
M_FERRO = mat_flat("cc_ferro", (0.08, 0.08, 0.09), rough=0.45, metal=0.8)
CJ = [(0.15, 0.35, 0.6), (0.15, 0.45, 0.3), (0.6, 0.15, 0.12), (0.9, 0.7, 0.15), (0.9, 0.9, 0.88)]
M_JAN = [mat_flat(f"cc_janela_cor_{i}", c, rough=0.55) for i, c in enumerate(CJ)]
M_FLOR = [mat_flat(f"cc_flor_{i}", c, rough=0.6) for i, c in enumerate([(0.9, 0.15, 0.2), (0.95, 0.5, 0.75), (1.0, 0.85, 0.1)])]
M_FOLHA = mat_flat("cc_folhagem", (0.12, 0.4, 0.12), rough=0.85)
M_VERM = mat_flat("cc_farol_vermelho", (0.72, 0.1, 0.1), rough=0.5)
M_BRANCO = mat_flat("cc_farol_branco", (0.92, 0.9, 0.86), rough=0.5)
M_FAROL_LUZ = mat_flat("cc_farol_luz", (1.0, 0.9, 0.6), rough=0.2, emit=(1.0, 0.85, 0.5), emit_str=0.4)
M_PLACA = mat_flat("cc_placa_face", (0.86, 0.76, 0.56), rough=0.75)
M_CASCO_BARCO = [mat_flat(f"cc_barco_{i}", c, rough=0.5) for i, c in enumerate([(0.15, 0.35, 0.65), (0.75, 0.15, 0.12), (0.95, 0.75, 0.15), (0.2, 0.55, 0.45)])]
M_CORDA = mat_flat("cc_corda", (0.42, 0.3, 0.16), rough=0.95)

T_MURO = 0.88          # anel da mureta (t normalizado)
RUAS = [math.radians(d) for d in (-90, -30, 30, 90, 150, 210)]   # ângulos paramétricos das ruas radiais


def perto_da_rua(x, y, folga):
    for s in RUAS:
        dv = Vector((A * math.cos(s), B * math.sin(s))).normalized()
        p = Vector((x, y))
        if p.dot(dv) > 0 and abs(p.x * dv.y - p.y * dv.x) < folga:
            return True
    return False


# ---------- 1. chão da cidade (acompanha o domo, 0,25 acima do casco) ----------
NA, NT = 192, 48
bm = bmesh.new()
ctr = bm.verts.new((0, 0, ZTOP + 0.25))
rows = [[bm.verts.new(pt(T_MURO * 1.03 * i / NT, 2 * math.pi * k / NA, 0.25)) for k in range(NA)] for i in range(1, NT + 1)]
for k in range(NA):
    j = (k + 1) % NA
    bm.faces.new((ctr, rows[0][k], rows[0][j])).material_index = 1
    for r in range(NT - 1):
        f = bm.faces.new((rows[r][k], rows[r + 1][k], rows[r + 1][j], rows[r][j]))
        f.material_index = 1 if r < 7 else 0
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
chao = mesh_obj("cc_chao", bm, [M_PISO, M_PRACA], C, smooth=True)
uv_caixa(chao, 8)

# ---------- 2. casas ----------


def P(face, w, d, u, off, z):
    """Ponto local numa fachada: face f (frente -Y), b, l (-X), r (+X); u ao longo da fachada; off para fora."""
    if face == "f": return (u, -d / 2 - off, z)
    if face == "b": return (-u, d / 2 + off, z)
    if face == "l": return (-w / 2 - off, -u, z)
    return (w / 2 + off, u, z)


def caixa_face(key, face, w, d, u0, u1, o0, o1, z0, z1, M):
    a, b = P(face, w, d, u0, o0, z0), P(face, w, d, u1, o1, z1)
    ACC.box(key, [min(a[i], b[i]) for i in range(3)], [max(a[i], b[i]) for i in range(3)], M)


def janela(face, w, d, u, z0, h, M, cj, flores, wj=1.9):
    caixa_face("vidro", face, w, d, u - wj / 2, u + wj / 2, -0.1, 0.04, z0, z0 + h, M)
    for (a0, a1, b0, b1) in [(u - wj / 2 - 0.22, u + wj / 2 + 0.22, z0 - 0.22, z0), (u - wj / 2 - 0.22, u + wj / 2 + 0.22, z0 + h, z0 + h + 0.22),
                             (u - wj / 2 - 0.22, u - wj / 2, z0, z0 + h), (u + wj / 2, u + wj / 2 + 0.22, z0, z0 + h)]:
        caixa_face("moldura", face, w, d, a0, a1, 0, 0.18, b0, b1, M)
    caixa_face("moldura", face, w, d, u - wj / 2 - 0.4, u + wj / 2 + 0.4, 0, 0.38, z0 - 0.42, z0 - 0.22, M)
    if cj is not None:
        for s in (-1, 1):
            caixa_face(f"jan_{cj}", face, w, d, *sorted((u + s * (wj / 2 + 0.25), u + s * (wj / 2 + 1.15))), 0, 0.14, z0, z0 + h, M)
    if flores is not None:
        caixa_face("madeira", face, w, d, u - wj / 2, u + wj / 2, 0.15, 0.7, z0 - 0.95, z0 - 0.42, M)
        caixa_face(f"flor_{flores}", face, w, d, u - wj / 2 + 0.1, u + wj / 2 - 0.1, 0.25, 0.6, z0 - 0.42, z0 - 0.05, M)


def casa(i, cx, cy, rz, w, d, andares, cor, cj, telha):
    R = Matrix.Translation((cx, cy, 0)) @ Matrix.Rotation(rz, 4, "Z")
    zs = [dome_z(*(R @ Vector((sx * w / 2, sy * d / 2, 0)))[:2]) for sx in (-1, 1) for sy in (-1, 1)]
    zb = max(zs) + 0.4
    M = Matrix.Translation((cx, cy, zb)) @ Matrix.Rotation(rz, 4, "Z")
    ACC.box("fund", (-w / 2 - 0.3, -d / 2 - 0.3, min(zs) - zb - 1.5), (w / 2 + 0.3, d / 2 + 0.3, 0.35), M)
    Hh = 7.0 if andares == 1 else 12.2
    hr = d * 0.38
    k = f"casa_{i}"
    ACC.box(k, (-w / 2, -d / 2, 0.35), (w / 2, d / 2, Hh), M)
    ACC.prism(k, [(-d / 2, Hh), (d / 2, Hh), (0, Hh + hr)], -w / 2, w / 2, M)
    e, esp = 0.8, 0.4
    ze = Hh - e * hr / (d / 2)
    ACC.prism(telha, [(-d / 2 - e, ze), (0, Hh + hr), (0, Hh + hr + esp), (-d / 2 - e, ze + esp)], -w / 2 - 0.6, w / 2 + 0.6, M)
    ACC.prism(telha, [(d / 2 + e, ze), (d / 2 + e, ze + esp), (0, Hh + hr + esp), (0, Hh + hr)], -w / 2 - 0.6, w / 2 + 0.6, M)
    ACC.box("moldura", (-w / 2 - 0.7, -0.35, Hh + hr + 0.2), (w / 2 + 0.7, 0.35, Hh + hr + 0.65), M)
    if andares == 2:
        ACC.box("moldura", (-w / 2 - 0.15, -d / 2 - 0.15, 6.6), (w / 2 + 0.15, d / 2 + 0.15, 7.0), M)
    fl = (lambda: rnd.randrange(3) if rnd.random() < 0.4 else None)
    # porta + degrau
    up = 0.0 if w >= 11 else -w * 0.22
    caixa_face(f"jan_{cj}", "f", w, d, up - 1.1, up + 1.1, -0.05, 0.12, 0.35, 5.0, M)
    for (a0, a1, b0, b1) in [(up - 1.35, up - 1.1, 0.35, 5.25), (up + 1.1, up + 1.35, 0.35, 5.25), (up - 1.35, up + 1.35, 5.0, 5.3)]:
        caixa_face("moldura", "f", w, d, a0, a1, 0, 0.2, b0, b1, M)
    caixa_face("degrau", "f", w, d, up - 1.6, up + 1.6, 0, 1.2, -0.6, 0.35, M)
    us = [-w * 0.3, w * 0.3] if w >= 11 else [w * 0.22]
    for u in us:
        janela("f", w, d, u, 2.2, 2.6, M, cj, fl())
    for face in ("l", "r", "b"):
        janela(face, w, d, 0, 2.2, 2.6, M, cj if face != "b" else None, None)
    if andares == 2:
        varanda = rnd.random() < 0.4
        for u in ([-w * 0.3, 0, w * 0.3] if w >= 12 else [-w * 0.25, w * 0.25]):
            janela("f", w, d, u, 8.4, 2.5, M, cj, fl())
        for face in ("l", "r", "b"):
            janela(face, w, d, 0, 8.4, 2.5, M, None, None)
        if varanda:
            caixa_face("moldura", "f", w, d, -2.6, 2.6, 0, 1.7, 7.0, 7.35, M)
            caixa_face("ferro", "f", w, d, -2.6, 2.6, 1.5, 1.65, 8.4, 8.55, M)
            for kk in range(11):
                u = -2.5 + kk * 0.5
                caixa_face("ferro", "f", w, d, u - 0.05, u + 0.05, 1.52, 1.62, 7.35, 8.4, M)
    if rnd.random() < 0.35:
        ACC.box(k, (w * 0.25, d * 0.1, Hh + hr * 0.5), (w * 0.25 + 1.0, d * 0.1 + 1.0, Hh + hr + 1.8), M)
    return (cx, cy, zb, w, d, Hh + hr)


CASAS = []
i = 0
for t in (0.21, 0.27, 0.33, 0.39, 0.51, 0.57, 0.63, 0.685, 0.735, 0.785, 0.835):
    a = rnd.uniform(0, 0.3)
    w_prev = 0
    while a < 2 * math.pi:
        w = rnd.choice((9.5, 10.5, 11.5, 12.5)) if t < 0.66 else rnd.choice((9.0, 10.0, 11.0))
        d = rnd.choice((8.5, 9.5, 10.0)) if t < 0.66 else 8.0
        ds = math.hypot(A * math.sin(a), B * math.cos(a)) * t
        a += (w_prev / 2 + 2.6 + w / 2) / ds
        x, y = A * t * math.cos(a), B * t * math.sin(a)
        if a < 2 * math.pi and not perto_da_rua(x, y, 6.5 + w / 2) and math.hypot(x, y - 34) > 14:
            cor = rnd.randrange(len(CORES))
            CASAS.append(casa(i, x, y, para_fora(x, y), w, d, 2 if rnd.random() < (0.55 if t < 0.45 else 0.35) else 1,
                              cor, rnd.randrange(len(CJ)), "telha_r" if rnd.random() < 0.75 else "telha_c"))
            ACC.build(f"casa_{i}", f"cc_casa_{i}", M_REBOCO[cor], tam=6, bev=0.06)   # sólido de colisão da casa
            i += 1
            w_prev = w
        else:
            w_prev = 4

# ---------- 3. praça do topo: coreto, bancos, árvores; farol ----------
cz = dome_z(0, -22)
oval("coreto_base", 6.5, 6.5, cz - 1.0, cz + 1.2, M_PEDRA, n=8, bev=0.1)
for k in range(8):
    a = 2 * math.pi * (k + 0.5) / 8
    cyl(f"coreto_coluna_{k}", 5.8 * math.cos(a), -22 + 5.8 * math.sin(a), cz + 1.2, cz + 7.6, 0.45, mat=M_BRANCO, c=C, seg=10)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=7.6, radius2=0.3, depth=4.2)
bmesh.ops.translate(bm, verts=bm.verts, vec=(0, -22, cz + 9.7))
ob = mesh_obj("coreto_telhado", bm, M_TELHA_R, C); uv_caixa(ob, 6)
oval("coreto_friso", 6.3, 6.3, cz + 7.4, cz + 7.9, M_BRANCO, n=8, bev=0.05)
for k in range(6):
    a = 2 * math.pi * k / 6 + 0.3
    x, y = 13 * math.cos(a), -22 + 13 * math.sin(a)
    colocar(E["banco"], f"cc_banco_{k}", (x, y, dome_z(x, y) + 0.25), a + math.pi / 2)
for k in range(9):
    a = 2 * math.pi * k / 9 + 0.2
    x, y = A * 0.15 * math.cos(a), B * 0.15 * math.sin(a)
    if not perto_da_rua(x, y, 7) and math.hypot(x, y - 34) > 9:
        colocar(E["arvore_d"], f"cc_arvore_praca_{k}", (x, y, dome_z(x, y) + 0.2), rnd.uniform(0, 6), 0.8)
fz = dome_z(0, 34)
oval("farol_base", 5.5, 5.5, fz - 1.5, fz + 2.0, M_PEDRA, n=8, bev=0.1)
for k in range(6):
    r0, r1 = 4.4 - 0.15 * k, 4.4 - 0.15 * (k + 1)
    cyl(f"farol_faixa_{k}", 0, 34, fz + 2 + 4.5 * k, fz + 2 + 4.5 * (k + 1), r0, r1, M_VERM if k % 2 == 0 else M_BRANCO, C, seg=28)
ft = fz + 29
oval("farol_varanda", 5.0, 5.0, ft, ft + 0.5, M_FERRO, n=28, bev=0.05)
oval("farol_parapeito", 5.0, 5.0, ft + 1.6, ft + 1.8, M_FERRO, r_in=(4.8, 4.8), n=28, bev=0)
cyl("farol_lanterna", 0, 34, ft + 0.5, ft + 4.5, 2.6, mat=M_FAROL_LUZ, c=C, seg=16)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=3.3, radius2=0.4, depth=2.6)
bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 34, ft + 5.8)); mesh_obj("farol_teto", bm, M_VERM, C)

# ---------- 4. postes nas ruas, arbustos ----------
n = 0
for s in RUAS:
    dv = Vector((A * math.cos(s), B * math.sin(s))).normalized(); nv = Vector((-dv.y, dv.x))
    for tt in (0.2, 0.33, 0.47, 0.6, 0.74, 0.86):
        for sd in (-1, 1):
            x, y = A * tt * math.cos(s) + nv.x * 5.5 * sd, B * tt * math.sin(s) + nv.y * 5.5 * sd
            colocar(E["poste"], f"cc_poste_{n}", (x, y, dome_z(x, y) + 0.25), math.atan2(nv.y, nv.x) * sd); n += 1
for k in range(60):
    a = rnd.uniform(0, 2 * math.pi)
    x, y = A * (T_MURO - 0.015) * math.cos(a), B * (T_MURO - 0.015) * math.sin(a)
    if not perto_da_rua(x, y, 7):
        colocar(E["arbusto"], f"cc_arbusto_{k}", (x, y, dome_z(x, y) + 0.2), rnd.uniform(0, 6), rnd.uniform(0.6, 0.9))

# ---------- 5. mureta da borda da cidade, portão, placa da regra ----------
NM = 220
for k in range(NM):
    a0, a1 = 2 * math.pi * k / NM, 2 * math.pi * (k + 1) / NM
    p0, p1 = Vector(pt(T_MURO, a0)), Vector(pt(T_MURO, a1))
    m = (p0 + p1) / 2
    if m.y < 0 and abs(m.x) < 8.6:
        continue
    L = (p1 - p0).xy.length + 0.15; rz = math.atan2(p1.y - p0.y, p1.x - p0.x)
    Mm = Matrix.Translation((m.x, m.y, 0)) @ Matrix.Rotation(rz, 4, "Z")
    zb, zt = min(p0.z, p1.z) - 1.0, max(p0.z, p1.z) + 2.2
    ACC.box("mureta", (-L / 2, -0.7, zb), (L / 2, 0.7, zt), Mm)
    ACC.box("moldura", (-L / 2, -0.85, zt), (L / 2, 0.85, zt + 0.3), Mm)
ACC.build("mureta", "mureta", M_PEDRA, tam=6, bev=0.05)
yg = -B * math.sqrt(T_MURO ** 2 - (7.5 / A) ** 2)
zg = dome_z(0, yg)
for s in (-1, 1):
    bloco(f"portao_pilar_{'d' if s > 0 else 'e'}", (s * 7.5 - 0.9, yg - 0.9, zg - 1.0), (s * 7.5 + 0.9, yg + 0.9, zg + 14.0), M_PEDRA, 0.08)
    bloco(f"portao_pilar_capa_{'d' if s > 0 else 'e'}", (s * 7.5 - 1.2, yg - 1.2, zg + 14.0), (s * 7.5 + 1.2, yg + 1.2, zg + 14.6), M_MOLDURA, 0.05)
    # folha do portão: origem na dobradiça (gire em Z); fechada = 0
    h = Vector((s * 6.6, yg, zg + 0.3))
    f = bloco(f"portao_folha_{'d' if s > 0 else 'e'}", (min(0, -s * 6.5) + 0.0, -0.2, 0), (max(0, -s * 6.5), 0.2, 6.2), M_MAD_ESC, 0.05)
    f.location = h
    for kk in range(4):
        x0 = -s * (0.6 + kk * 1.6)
        bloco(f"portao_ripa_{'d' if s > 0 else 'e'}_{kk}", (x0 - 0.2, -0.35, 0.3), (x0 + 0.2, 0.35, 6.5), M_MAD, 0.04).parent = f
    bloco(f"portao_travessa_{'d' if s > 0 else 'e'}", (min(0, -s * 6.3), -0.4, 2.8), (max(0, -s * 6.3), 0.4, 3.4), M_MAD, 0.04).parent = f
# placa da regra sobre o portão (texto no three.js, na face +Y: lida de dentro da cidade)
bloco("placa_regra", (-8.8, yg - 0.35, zg + 9.6), (8.8, yg + 0.35, zg + 13.4), M_MAD_ESC, 0.08)
face = plane("placa_regra_face_tmp", (-8.2, zg + 9.9), (8.2, zg + 13.1), 0, M_PLACA, C)
face.rotation_euler = (math.pi / 2, 0, math.pi); face.location = (0, yg + 0.37, 0)
bpy.context.view_layer.update(); face.data.transform(face.matrix_world); face.matrix_world = Matrix.Identity(4)
face.name = "placa_regra_face"; uv_caixa01(face, "xz", flip=True)

# ---------- 6. escadaria do portão até a borda da frente, patamar e escada de corda até o pescoço ----------
y = yg - 1.5
k = 0
while y > -252:
    z = dome_z(0, y)
    ACC.box("madeira", (-3.2, y - 0.75, z - 0.8), (3.2, y + 0.75, z + 0.35))
    if k % 4 == 0:
        for s in (-1, 1):
            ACC.box("madeira", (s * 3.4 - 0.2, y - 0.2, z), (s * 3.4 + 0.2, y + 0.2, z + 3.4))
    y -= 1.5; k += 1
zl = dome_z(0, -250)
bloco("patamar", (-5, -260, zl - 0.8), (5, -249, zl + 0.4), M_MAD, 0.05)
for s in (-1, 1):
    tube(f"corrimao_{'d' if s > 0 else 'e'}", [Vector((s * 3.4, yy, dome_z(0, yy) + 3.3)) for yy in [yg - 1.5 - 1.5 * q for q in range(0, 46, 3)] if yy > -251], 0.18, M_CORDA, C)
escada_corda("escada_pescoco", 0, -260.5, 25.5, zl + 0.4, rz=0.0, seed=2, balanco=0.4)
empty("slot_portao_dentro", (0, yg + 6, dome_z(0, yg + 6) + 0.25), 0)
empty("slot_patamar", (0, -255, zl + 0.4), 0)

# ---------- 7. píeres e barcos ----------


def barco(name, loc, rz, cor):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 0.2], context="VERTS")
    for v in bm.verts:
        v.co = Vector((v.co.x * 2.6, v.co.y * 7.0 * (1 - 0.25 * max(0, v.co.y)), v.co.z * 1.8))
    ob = mesh_obj(name, bm, M_CASCO_BARCO[cor], C, smooth=True)
    md = ob.modifiers.new("esp", "SOLIDIFY"); md.thickness = 0.2
    for q in (-2.5, 0.5, 3.0):
        b = bloco(f"{name}_banco_{q}", (-2.3, q - 0.35, -0.6), (2.3, q + 0.35, -0.35), M_MAD, 0.03); b.parent = ob
    ob.location = loc; ob.rotation_euler = (0, 0, rz)
    return ob


nb = 0
for kp, ad in enumerate((160, 20, 125, 55)):
    a = math.radians(ad)
    p = Vector((A * 1.0 * math.cos(a), B * 1.0 * math.sin(a), 0))
    g = Vector((p.x / A ** 2, p.y / B ** 2, 0)).normalized()
    rz = math.atan2(g.y, g.x) - math.pi / 2
    Mp = Matrix.Translation((p.x, p.y, 0)) @ Matrix.Rotation(rz, 4, "Z")
    ACC.box("pier", (-3.5, -4, 2.0), (3.5, 48, 2.6), Mp)
    for yy in range(0, 48, 6):
        for s in (-1, 1):
            ACC.box("pier_poste", (s * 3.3 - 0.35, yy - 0.35, -6), (s * 3.3 + 0.35, yy + 0.35, 4.2), Mp)
    for yy, s in ((14, 1), (28, -1), (40, 1)):
        q = Mp @ Vector((s * 7.5, yy, 0.6))
        barco(f"barco_{nb}", q, rz + rnd.uniform(-0.1, 0.1), nb % 4); nb += 1
ACC.build("pier", "piers", M_MAD, tam=8, bev=0.04)
ACC.build("pier_poste", "piers_postes", M_MAD_ESC, tam=8)

# ---------- 8. malhas juntadas por material ----------
ACC.build("fund", "cc_fundacoes", M_PEDRA, tam=6, bev=0.05)
ACC.build("telha_r", "cc_telhados", M_TELHA_R, tam=6, bev=0.04)
ACC.build("telha_c", "cc_telhados_ardosia", M_TELHA_C, tam=6, bev=0.04)
ACC.build("moldura", "cc_molduras", M_MOLDURA, tam=6)
ACC.build("vidro", "cc_janelas", M_VIDRO, tam=6)
ACC.build("ferro", "cc_ferro", M_FERRO, tam=6)
ACC.build("degrau", "cc_degraus", M_PEDRA, tam=6)
ACC.build("madeira", "cc_madeira", M_MAD, tam=6, bev=0.03)
for q in range(len(CJ)):
    ACC.build(f"jan_{q}", f"cc_portas_janelas_{q}", M_JAN[q], tam=6, bev=0.03)
for q in range(3):
    ACC.build(f"flor_{q}", f"cc_flores_{q}", M_FLOR[q], tam=6)

# ---------- câmeras ----------
camera("cam_cc_aerea", (-330, -520, 260), (0, -20, 50), 50, CAMS)
camera("cam_cc_praca", (12, -36, dome_z(12, -36) + 5), (-2, 10, 80), 62, CAMS)
camera("cam_cc_rua", (A * 0.55 * math.cos(RUAS[2]) - 3, B * 0.55 * math.sin(RUAS[2]), dome_z(A * 0.55 * math.cos(RUAS[2]), B * 0.55 * math.sin(RUAS[2])) + 5), (0, 0, 80), 62, CAMS)
camera("cam_cc_portao", (5, yg + 16, zg + 9), (0, yg, zg + 8), 60, CAMS)
camera("cam_cc_quadro0", (9, yg - 22, zg + 2), (-6, yg + 80, zg + 26), 62, CAMS)
uv_faltando()
curvas_para_malha()
print("[modelo] casas:", len(CASAS), "portão y/z:", round(yg, 1), round(zg, 1), "coreto z:", round(cz, 1), "farol z:", round(fz, 1), "patamar z:", round(zl, 1))
fim("Cenarios", "Vila de pescadores sobre o casco da tartaruga_gigante (mesma origem): chão de pedra no domo, ~200 casinhas coloridas em anéis, 6 ruas radiais, praça no topo com coreto, farol listrado, mureta da borda, portão com a placa da regra (face placa_regra_face), escadaria até a borda da frente e escada de corda até o pescoço, postes, árvores, píeres com barcos.",
    ("cidade", "vila", "pescadores", "tartaruga", "farol", "portao", "cenario"))
