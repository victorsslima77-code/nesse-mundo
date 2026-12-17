"""O CÉU DAS ILHAS (episódio das casas que flutuam): cidade de ilhas flutuantes sobre um mar de nuvens. Quanto mais rica
a família, maior e mais alta a ilha. 11 ilhas de moradia (a menor é a do Léo, só uma casinha de madeira e uma árvore; a maior
é a da Nina, com mansão e área de festa), mais a ilha da PADARIA DAS NUVENS e a da BARBEARIA FLUTUANTE, cada uma com vaga
para carro voador. Escada de corda e madeira escondida, pendurada da borda da frente da ilha da Nina até as nuvens.
Origem: centro do tampo da ilha do Léo (z 0). As outras ilhas sobem para +Y (fundo) e +Z. Frente das casas: -Y.
Uso: blender -b --factory-startup --python scripts/modelos/ceu_ilhas.py"""
import os
import numpy as np
NOME, NOME_COLECAO = "ceu_ilhas", "CENARIO_CEU_ILHAS"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ceu.py"), encoding="utf-8").read())
CAMS = coll("CAM_CEU_ILHAS")
rnd = random.Random(11)
E = da_escola(["casa_0", "casa_1", "casa_2", "casa_3", "casa_4", "casa_5", "casa_6", "casa_7",
               "arvore_a", "arvore_b", "arvore_c", "arvore_d", "arbusto", "poste", "banco"])

# ---------- materiais ----------
M_GRAMA = mat_foto("ci_grama", "grass_ground", rough=0.9, tint=(0.78, 0.98, 0.62), normal=0.8)
M_ROCHA = mat_foto("ci_rocha", "cliff_side", rough=0.9, tint=(0.82, 0.76, 0.7), normal=1.2)
M_PEDRA = mat_foto("ci_pedra_escada", "stone_wall", rough=0.85, tint=(0.8, 0.78, 0.74), normal=1.1)
M_PISO = mat_foto("ci_piso_pedra", "cobblestone_floor_04", rough=0.8, tint=(0.95, 0.92, 0.86), normal=1.0)
M_REBOCO = mat_foto("ci_reboco", "white_plaster_rough_01", rough=0.85, tint=(1.0, 0.97, 0.92), normal=0.8)
M_TELHA = mat_foto("ci_telha", "red_slate_roof_tiles_01", rough=0.8, tint=(1.0, 0.8, 0.72), normal=1.0)
M_MADEIRA = mat_foto("ci_madeira", "wood_planks", rough=0.8, tint=(0.95, 0.8, 0.62), normal=1.0)
M_MAD_ESC = mat_foto("ci_madeira_escura", "dark_wooden_planks", rough=0.8, tint=(0.9, 0.8, 0.7), normal=1.0)
M_TIJOLO = mat_foto("ci_tijolo", "castle_brick_01", rough=0.85, tint=(0.95, 0.85, 0.75), normal=1.0)
M_BRANCO = mat_flat("ci_acabamento", (0.86, 0.84, 0.8), rough=0.6)
M_VIDRO = mat_flat("ci_vidro", (0.18, 0.28, 0.36), rough=0.12, spec=0.6)
M_JANELA_LUZ = mat_flat("ci_janela_luz", (0.16, 0.2, 0.24), rough=0.15, spec=0.6, emit=(1.0, 0.78, 0.45), emit_str=0.15)   # vidro; à noite suba o emissivo no three.js
M_PORTA = mat_foto("ci_porta", "dark_wooden_planks", rough=0.7, tint=(0.75, 0.45, 0.3), normal=0.8)
M_FERRO = mat_flat("ci_ferro", (0.08, 0.08, 0.09), rough=0.45, metal=0.8)
M_CROMO = mat_flat("ci_cromo", (0.75, 0.75, 0.78), rough=0.25, metal=1.0)
M_NUVEM = mat_flat("ci_nuvem", (0.95, 0.96, 1.0), rough=1.0)
M_NUVEM_MAR = mat_flat("ci_mar_nuvens", (0.9, 0.92, 0.97), rough=1.0, noise=0.08, noise_scale=0.02)
M_LAMPADA = mat_flat("ci_lampada_luz", (1.0, 0.85, 0.55), rough=0.4, emit=(1.0, 0.8, 0.5), emit_str=2.0)
M_TOALHA = mat_flat("ci_toalha", (0.92, 0.9, 0.86), rough=0.8)
M_FLOR = [mat_flat(f"ci_flor_{i}", c, rough=0.6) for i, c in enumerate([(0.95, 0.2, 0.25), (1.0, 0.85, 0.1), (0.95, 0.95, 0.95), (0.7, 0.3, 0.9)])]
M_PAO = mat_flat("ci_pao", (0.72, 0.42, 0.16), rough=0.7)
M_AZUL_LOJA = mat_flat("ci_azul_barbearia", (0.16, 0.36, 0.62), rough=0.6)
M_VERM = mat_flat("ci_vermelho", (0.75, 0.1, 0.1), rough=0.5)
M_FAIXA_VAGA = mat_flat("ci_faixa_vaga", (0.95, 0.85, 0.2), rough=0.6)

# texturas desenhadas: toldo listrado e poste de barbeiro
_t = np.zeros((256, 256, 3), np.uint8); _t[:] = (235, 232, 225)
for i in range(0, 256, 64): _t[:, i:i + 32] = (200, 40, 45)
M_TOLDO = mat_tex("ci_toldo_listrado", png("toldo_listrado", _t), rough=0.8)
_p = np.zeros((256, 256, 3), np.uint8); _p[:] = (240, 240, 240)
yy, xx = np.mgrid[0:256, 0:256]; band = ((xx + yy) // 32) % 3
_p[band == 0] = (200, 30, 40); _p[band == 2] = (30, 60, 170)
M_POSTE_BARB = mat_tex("ci_poste_barbeiro", png("poste_barbeiro", _p), rough=0.3)

ILHAS = {}


def moldura(name, x0, x1, z0, z1, y, mat, t=0.3, prof=0.14):
    """Moldura de 4 barras (não cobre o vidro) na fachada de frente para -Y, em y."""
    for k, (a, b) in enumerate([((x0 - t, z0 - t), (x1 + t, z0)), ((x0 - t, z1), (x1 + t, z1 + t)), ((x0 - t, z0), (x0, z1)), ((x1, z0), (x1 + t, z1))]):
        bloco(f"{name}_{k}", (a[0], y - prof, a[1]), (b[0], y + 0.02, b[1]), mat, 0.02)


def ilha(name, x, y, r, ztop, seed, arbustos=True):
    o = ilha_ref(name, x, y, r, ztop, seed=int(seed * 1000) % 9973, moitas=arbustos)
    ILHAS[name] = (x, y, r, ztop, o)
    return o


def vaga(name, x, y, z, rz=0.0):
    """Vaga de carro voador: laje de pedra 18 x 9 com faixas amarelas e o empty 'name' no centro."""
    ca, sa = math.cos(rz), math.sin(rz)
    p = bloco(name + "_laje", (-9, -4.5, z - 0.4), (9, 4.5, z + 0.12), M_PISO, 0.1); p.location = (x, y, 0); p.rotation_euler = (0, 0, rz); uv_caixa(p, 4)
    for s in (-1, 1):
        f = bloco(name + f"_faixa_{s}", (-8.5, s * 4.0 - 0.18, z + 0.12), (8.5, s * 4.0 + 0.18, z + 0.16), M_FAIXA_VAGA, 0)
        f.location = (x, y, 0); f.rotation_euler = (0, 0, rz)
    return empty(name, (x, y, z + 0.12), rz)


# ---------- 1. ilha do Léo (a menor): casinha de madeira + uma árvore ----------
ilha("ilha_leo", 0, 0, 15, 0.0, 3)
X, Y, Z = 2.0, 3.0, 0.0      # casinha 11 x 8, frente para -Y
cas = [bloco("leo_casa_paredes", (X - 5.5, Y - 4, Z), (X + 5.5, Y + 4, Z + 7.5), M_MADEIRA, 0.1),
       bloco("leo_casa_base", (X - 5.8, Y - 4.3, Z - 0.2), (X + 5.8, Y + 4.3, Z + 0.6), M_PEDRA, 0.08)]
for o in cas: uv_caixa(o, 4)
uv_caixa(telhado_duas_aguas("leo_casa_telhado", X - 5.5, X + 5.5, Y - 4, Y + 4, Z + 7.5, 3.6, 0.9, M_TELHA, C, esp=0.4), 4)
uv_caixa(poly_prism("leo_casa_oitao_f", [(X - 5.5, Z + 7.5), (X + 5.5, Z + 7.5), (X, Z + 11.0)], Y - 4.0, Y - 3.9, M_MADEIRA, C, axis="Y"), 4)
uv_caixa(poly_prism("leo_casa_oitao_t", [(X - 5.5, Z + 7.5), (X + 5.5, Z + 7.5), (X, Z + 11.0)], Y + 3.9, Y + 4.0, M_MADEIRA, C, axis="Y"), 4)
bloco("leo_casa_porta", (X - 1.3, Y - 4.08, Z + 0.6), (X + 1.3, Y - 3.98, Z + 5.6), M_PORTA, 0.05)
for jx in (X - 3.6, X + 3.6):
    bloco(f"leo_casa_janela_{jx:.0f}", (jx - 1.1, Y - 4.08, Z + 2.8), (jx + 1.1, Y - 3.98, Z + 5.0), M_JANELA_LUZ, 0)
    moldura(f"leo_casa_moldura_{jx:.0f}", jx - 1.1, jx + 1.1, Z + 2.8, Z + 5.0, Y - 4.08, M_BRANCO, 0.25)
bloco("leo_casa_chamine", (X + 2.5, Y + 0.5, Z + 8), (X + 3.7, Y + 1.7, Z + 12.5), M_TIJOLO, 0.05)
bloco("leo_casa_degrau", (X - 1.8, Y - 5.0, Z), (X + 1.8, Y - 4.0, Z + 0.6), M_PEDRA, 0.05)
colocar(E["arvore_d"], "leo_arvore", (-8.5, 4.0, 0), rz=0.6, s=0.62)
empty("vaga_lata_velha", (-5.0, -7.5, 0.0), rz=math.radians(15))
empty("slot_leo_casa_porta", (X, Y - 5.4, Z))

# ---------- 2. ilhas da cidade (sobem e crescem com a riqueza) ----------
CIDADE = [  # nome, x, y, r, ztop, casas [(asset, dx, dy, rz, s)], árvores [(asset, dx, dy, s)]
    ("ilha_1", -72, 70, 20, 22, [("casa_5", 0, 2, 0, 0.5)], [("arvore_d", 11, 5, 0.6)]),
    ("ilha_2", 62, 92, 22, 38, [("casa_1", -1, 3, 0, 0.5)], [("arvore_b", -13, 2, 0.55)]),
    ("ilha_3", -40, 150, 26, 60, [("casa_0", 0, 3, 0, 0.58)], [("arvore_a", -15, 0, 0.6), ("arvore_d", 14, 6, 0.55)]),
    ("ilha_4", 92, 192, 28, 82, [("casa_2", 0, 3, 0, 0.58)], [("arvore_c", 16, 2, 0.55)]),
    ("ilha_5", -112, 222, 32, 104, [("casa_4", -9, 4, 0, 0.55), ("casa_7", 12, 0, 0.3, 0.45)], [("arvore_b", -2, -12, 0.5)]),
    ("ilha_6", 32, 262, 34, 128, [("casa_6", 0, 4, 0, 0.62)], [("arvore_a", -18, -2, 0.6), ("arvore_c", 18, 0, 0.6), ("arvore_d", 2, -16, 0.5)]),
    ("ilha_7", -52, 322, 40, 152, [("casa_2", -12, 6, 0, 0.6), ("casa_1", 14, 2, -0.2, 0.55)], [("arvore_c", 0, -14, 0.6)]),
    ("ilha_8", 122, 342, 44, 176, [("casa_0", -14, 6, 0, 0.62), ("casa_3", 14, 4, 0, 0.6), ("casa_6", 0, 22, math.pi, 0.55)], [("arvore_a", -2, -18, 0.6)]),
    ("ilha_9", -152, 382, 46, 190, [("casa_4", -14, 6, 0.1, 0.62), ("casa_5", 15, 2, -0.1, 0.62)], [("arvore_b", 0, -16, 0.6), ("arvore_c", 28, 12, 0.6)]),
]
for nm, x, y, r, z, casas, arvs in CIDADE:
    ilha(nm, x, y, r, z, seed=x * 0.013 + y * 0.007)
    for k, (a, dx, dy, rz, s) in enumerate(casas):
        colocar(E[a], f"{nm}_casa_{k}", (x + dx, y + dy, z), rz, s)
    for k, (a, dx, dy, s) in enumerate(arvs):
        colocar(E[a], f"{nm}_arvore_{k}", (x + dx, y + dy, z), rnd.uniform(0, 6), s)
    colocar(E["poste"], f"{nm}_poste", (x + r * 0.45, y - r * 0.5, z), 0, 0.7)

# ---------- 3 e 4. padaria das nuvens e barbearia flutuante (detalhadas em _lojas_ceu.py) ----------
fs, sf = sans_font(), serif_font()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_lojas_ceu.py"), encoding="utf-8").read())
PX, PY, PZ = -122, 118, 48
ilha("ilha_padaria", PX, PY, 27, PZ, 4.4)
padaria(PX, PY, PZ)
colocar(E["arvore_d"], "padaria_arvore", (PX - 16, PY + 8, PZ), 1.0, 0.5)
vaga("vaga_padaria", PX - 1, PY - 17, PZ, 0)
BX, BY, BZ = 142, 128, 66
ilha("ilha_barbearia", BX, BY, 25, BZ, 7.7)
barbearia(BX, BY, BZ)
colocar(E["arvore_b"], "barbearia_arvore", (BX + 14, BY + 9, BZ), 2.0, 0.45)
vaga("vaga_barbearia", BX + 1, BY - 15, BZ, 0)

# ---------- 5. ilha da Nina (a maior): mansão e festa ----------
NX, NY, NR, NZ = 0, 432, 75, 215
nina = ilha("ilha_nina", NX, NY, NR, NZ, 9.1)
MY = 452   # mansão: corpo central 56 x 24, frente em y 440
uv_caixa(bloco("mansao_corpo", (NX - 28, MY - 12, NZ), (NX + 28, MY + 12, NZ + 22), M_REBOCO, 0.15), 6)
uv_caixa(bloco("mansao_base", (NX - 28.6, MY - 12.6, NZ - 0.2), (NX + 28.6, MY + 12.6, NZ + 1.4), M_PEDRA, 0.1), 4)
uv_caixa(telhado_duas_aguas("mansao_telhado", NX - 28, NX + 28, MY - 12, MY + 12, NZ + 22, 9, 1.6, M_TELHA, C, esp=0.6), 5)
uv_caixa(bloco("mansao_cornija", (NX - 28.8, MY - 12.8, NZ + 21.2), (NX + 28.8, MY + 12.8, NZ + 22.2), M_BRANCO, 0.1), 4)
for s in (-1, 1):   # alas laterais
    uv_caixa(bloco(f"mansao_ala_{s}", (NX + s * 28, MY - 8, NZ), (NX + s * 44, MY + 10, NZ + 15), M_REBOCO, 0.15), 6)
    uv_caixa(telhado_duas_aguas(f"mansao_ala_telhado_{s}", min(NX + s * 28, NX + s * 44), max(NX + s * 28, NX + s * 44), MY - 8, MY + 10, NZ + 15, 6, 1.2, M_TELHA, C, esp=0.5), 5)
# pórtico com colunas e frontão
uv_caixa(bloco("mansao_portico_laje", (NX - 10, MY - 20, NZ + 16), (NX + 10, MY - 12, NZ + 17.2), M_BRANCO, 0.1), 4)
uv_caixa(poly_prism("mansao_frontao", [(NX - 10.5, NZ + 17.2), (NX + 10.5, NZ + 17.2), (NX, NZ + 23)], MY - 20, MY - 18.6, M_BRANCO, C, axis="Y"), 4)
for i in range(6):
    cyl(f"mansao_coluna_{i}", NX - 8.5 + i * 3.4, MY - 18.8, NZ + 1.4, NZ + 16, 0.75, 0.65, M_BRANCO, C, seg=16)
uv_caixa(bloco("mansao_escadaria", (NX - 11, MY - 22, NZ), (NX + 11, MY - 12.6, NZ + 1.4), M_PEDRA, 0.08), 3)
bloco("mansao_porta", (NX - 2.6, MY - 12.1, NZ + 1.4), (NX + 2.6, MY - 11.95, NZ + 10.5), M_PORTA, 0.05)
for fl, zz in ((0, NZ + 3.5), (1, NZ + 13.5)):    # janelas acesas
    for k in range(-3, 4):
        if fl == 0 and abs(k) < 1: continue
        jx = NX + k * 7.2
        bloco(f"mansao_janela_{fl}_{k}", (jx - 1.6, MY - 12.1, zz), (jx + 1.6, MY - 11.95, zz + 5.2), M_JANELA_LUZ, 0)
        moldura(f"mansao_moldura_{fl}_{k}", jx - 1.6, jx + 1.6, zz, zz + 5.2, MY - 12.1, M_BRANCO, 0.3)
    for s in (-1, 1):
        for k in range(2):
            jx = NX + s * (32 + k * 7)
            if fl == 1: continue
            bloco(f"mansao_ala_janela_{s}_{k}", (jx - 1.6, MY - 8.1, zz), (jx + 1.6, MY - 7.95, zz + 5.2), M_JANELA_LUZ, 0)
# terraço de pedra da festa
uv_caixa(bloco("festa_terraco", (NX - 40, 388, NZ - 0.2), (NX + 40, 432, NZ + 0.15), M_PISO, 0.05), 4)
for i, (tx, ty) in enumerate([(-26, 400), (-12, 414), (0, 398), (12, 414), (26, 400), (-30, 422), (30, 422)]):
    cyl(f"festa_mesa_pe_{i}", tx, ty, NZ, NZ + 2.6, 0.25, 0.25, M_FERRO, C, seg=8)
    cyl(f"festa_mesa_tampo_{i}", tx, ty, NZ + 2.6, NZ + 2.8, 2.2, 2.2, M_TOALHA, C, seg=24)
    cyl(f"festa_mesa_toalha_{i}", tx, ty, NZ + 1.6, NZ + 2.6, 2.4, 2.25, M_TOALHA, C, seg=24, caps=False)
    sphere(f"festa_mesa_vela_{i}", (tx, ty, NZ + 3.05), 0.22, M_LAMPADA, C, sub=1)
# postes e cordões de luz
PL = [(-38, 390), (-38, 432), (38, 390), (38, 432), (0, 388)]
for i, (lx, ly) in enumerate(PL):
    cyl(f"festa_poste_{i}", lx, ly, NZ, NZ + 11, 0.25, 0.2, M_FERRO, C, seg=8)
for i, (a, b2) in enumerate([(0, 4), (4, 2), (1, 3), (0, 1), (2, 3), (4, 1), (4, 3)]):
    (ax, ay), (bx, by) = PL[a], PL[b2]
    pts = []
    n = 14
    for k in range(n + 1):
        t = k / n; pts.append((ax + (bx - ax) * t, ay + (by - ay) * t, NZ + 11 - 2.5 * math.sin(math.pi * t)))
    tube(f"festa_cordao_{i}", pts, 0.05, M_FERRO, C)
    for k in range(1, n):
        sphere(f"festa_lampada_{i}_{k}", (pts[k][0], pts[k][1], pts[k][2] - 0.3), 0.28, M_LAMPADA, C, sub=1)
# mureta na borda da frente (com vão onde a escada escondida chega)
atualizar()
ANG_ESCADA = math.radians(-96)
segs = []
for k in range(48):
    a0 = math.radians(195 + k * 3.1); a1 = a0 + math.radians(3.1)
    if abs(((a0 + a1) / 2 - ANG_ESCADA + math.pi) % (2 * math.pi) - math.pi) < math.radians(4.5):
        continue
    rb = borda_topo(NX, NY, NZ, (a0 + a1) / 2, NR, nina) - 2.2
    segs.append(((NX + rb * math.cos(a0), NY + rb * math.sin(a0)), (NX + rb * math.cos(a1), NY + rb * math.sin(a1))))
bm = bmesh.new()
for (x0, y0), (x1, y1) in segs:
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx_, ny_ = -dy / L * 0.6, dx / L * 0.6
    vs = [bm.verts.new(v) for v in [(x0 - nx_, y0 - ny_, NZ - 0.3), (x1 - nx_, y1 - ny_, NZ - 0.3), (x1 + nx_, y1 + ny_, NZ - 0.3), (x0 + nx_, y0 + ny_, NZ - 0.3),
                                    (x0 - nx_, y0 - ny_, NZ + 2.4), (x1 - nx_, y1 - ny_, NZ + 2.4), (x1 + nx_, y1 + ny_, NZ + 2.4), (x0 + nx_, y0 + ny_, NZ + 2.4)]]
    for f in [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]:
        bm.faces.new([vs[i] for i in f])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
uv_caixa(mesh_obj("nina_mureta", bm, M_PEDRA, C), 3)
rb = borda_topo(NX, NY, NZ, ANG_ESCADA, NR, nina)
empty("slot_nina_borda", (NX + (rb - 1.5) * math.cos(ANG_ESCADA), NY + (rb - 1.5) * math.sin(ANG_ESCADA), NZ), ANG_ESCADA + math.pi / 2)
for i, (vx, vy, rz) in enumerate([(-52, 440, 0.2), (52, 440, -0.2), (-48, 470, 0), (50, 468, 0)]):
    empty(f"vaga_mansao_{i}", (NX + vx, vy, NZ), rz)
for i, (a, dx, dy, s) in enumerate([("arvore_a", -56, 468, 0.65), ("arvore_c", 58, 478, 0.65), ("arvore_b", -20, 482, 0.6), ("arvore_b", 22, 484, 0.6)]):
    colocar(E[a], f"nina_arvore_{i}", (NX + dx, dy, NZ), i * 1.3, s)
for i in range(16):   # cerca viva baixa nas laterais do terraço
    for s in (-1, 1):
        sphere(f"nina_cerca_viva_{s}_{i}", (NX + s * 42, 390 + i * 2.8, NZ + 0.9), 1.6, mat_flat("ci_arbusto_escuro", (0.13, 0.36, 0.11), rough=0.85), C, sub=2, scale=(0.9, 1, 0.8))

# ---------- 6. escada escondida: escada de corda e madeira pendurada da borda da frente da ilha da Nina até as nuvens ----------
rb = borda_topo(NX, NY, NZ, ANG_ESCADA, NR, nina)
ex, ey = NX + (rb + 0.06 * NR + 0.8) * math.cos(ANG_ESCADA), NY + (rb + 0.06 * NR + 0.8) * math.sin(ANG_ESCADA)   # passa por fora do beiral de grama
escada_corda("escada_nina", ex, ey, -60, NZ + 0.2, rz=ANG_ESCADA + math.pi / 2, seed=3, balanco=1.2)
for s_ in (-1, 1):   # estacas onde as cordas se prendem na borda
    a_ = ANG_ESCADA + s_ * 1.9 / rb
    cyl(f"escada_nina_estaca_{s_}", NX + (rb - 0.6) * math.cos(a_), NY + (rb - 0.6) * math.sin(a_), NZ - 0.5, NZ + 1.6, 0.3, 0.25, M_MAD_ESC, C, seg=8)
empty("escada_nina_topo", (ex, ey, NZ), ANG_ESCADA + math.pi / 2)

# ---------- 7. mar de nuvens ----------
plane("mar_nuvens_base", (-700, -500), (700, 900), -48, M_NUVEM_MAR, C)
for i in range(110):
    x, y = rnd.uniform(-500, 500), rnd.uniform(-350, 800)
    z = rnd.uniform(-46, -26)
    for k in range(3):
        sphere(f"nuvem_{i}_{k}", (x + rnd.uniform(-12, 12), y + rnd.uniform(-8, 8), z + rnd.uniform(-1, 2)), rnd.uniform(9, 20), M_NUVEM, C, sub=2, scale=(1.5, 1.1, 0.45))
for i in range(14):   # nuvens soltas no alto, longe das ilhas
    x, y, z = rnd.choice([-1, 1]) * rnd.uniform(220, 420), rnd.uniform(-100, 700), rnd.uniform(120, 300)
    for k in range(3):
        sphere(f"nuvem_alta_{i}_{k}", (x + rnd.uniform(-10, 10), y + rnd.uniform(-6, 6), z), rnd.uniform(8, 14), M_NUVEM, C, sub=2, scale=(1.6, 1, 0.5))

# ---------- câmeras ----------
camera("cam_ci_quadro0", (3, -22, 4.5), (-2, 120, 75), 62, CAMS)
camera("cam_ci_cidade", (-60, -120, 40), (0, 250, 120), 55, CAMS)
camera("cam_ci_padaria", (PX + 10, PY - 34, PZ + 8), (PX, PY, PZ + 5), 55, CAMS)
camera("cam_ci_barbearia", (BX - 12, BY - 30, BZ + 7), (BX, BY, BZ + 5), 55, CAMS)
camera("cam_ci_festa", (NX + 6, 372, NZ + 6), (NX, 452, NZ + 12), 62, CAMS)
camera("cam_ci_borda_nina", (NX - 22, NY - 95, NZ - 6), (NX - 7, NY - 68, NZ - 4), 60, CAMS)
fim("Cenarios", "O céu das ilhas: 11 ilhas flutuantes de moradia (a menor, do Léo, com casinha de madeira e uma árvore; a maior, da Nina, com mansão e área de festa com mesas e cordões de luz), padaria das nuvens e barbearia flutuante com vagas de carro voador, escada de corda e madeira escondida pendurada da borda da ilha da Nina e mar de nuvens. ~1000 x 1000.",
    ("ceu", "ilhas", "flutuante", "nuvens", "mansao", "padaria", "barbearia", "cenario"))
