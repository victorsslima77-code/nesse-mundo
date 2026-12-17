# Padaria das nuvens e barbearia flutuante, detalhadas. exec dentro de ceu_ilhas.py (usa bloco, moldura, mats e colocar de lá).
import numpy as np

M_REBOCO_CREME = mat_foto("lj_reboco_creme", "white_plaster_rough_01", rough=0.85, tint=(1.0, 0.9, 0.72), normal=0.8)
M_TIJOLO_V = mat_foto("lj_tijolo", "red_brick", rough=0.85, tint=(1.0, 0.92, 0.85), normal=1.0) if os.path.exists(tex_path("red_brick_diff.jpg")) else M_TIJOLO
M_MAD_PINT = mat_flat("lj_madeira_verde", (0.06, 0.2, 0.12), rough=0.5)
M_DOURADO = mat_flat("lj_dourado", (0.85, 0.6, 0.18), rough=0.3, metal=0.9)
M_PRETO = mat_flat("lj_ferro_preto", (0.03, 0.03, 0.035), rough=0.4, metal=0.6)
M_LOUSA = mat_flat("lj_lousa", (0.05, 0.07, 0.06), rough=0.9)
M_GIZ = mat_flat("lj_giz", (0.92, 0.92, 0.88), rough=0.9)
M_BOLO = mat_flat("lj_bolo", (0.95, 0.75, 0.82), rough=0.6)
M_CROISSANT = mat_flat("lj_croissant", (0.85, 0.55, 0.2), rough=0.6)
M_CESTA = mat_flat("lj_cesta", (0.55, 0.36, 0.17), rough=0.8)
M_TERRACOTA = mat_flat("lj_vaso", (0.62, 0.3, 0.17), rough=0.8)
M_FOLHAGEM = mat_flat("lj_folhagem", (0.08, 0.3, 0.06), rough=0.8)
M_LUZ_PAREDE = mat_flat("lj_luminaria_luz", (1.0, 0.88, 0.6), rough=0.4, emit=(1.0, 0.8, 0.5), emit_str=1.5)
M_MARINHO = mat_flat("lj_azul_marinho", (0.03, 0.07, 0.17), rough=0.55)
M_VINHO = mat_flat("lj_vinho", (0.4, 0.04, 0.05), rough=0.6)
M_COURO = mat_flat("lj_couro_cadeira", (0.38, 0.06, 0.05), rough=0.45, coat=0.4)
M_ESPELHO = mat_flat("lj_espelho", (0.85, 0.88, 0.9), rough=0.03, metal=1.0)
M_FRASCOS = [mat_flat(f"lj_frasco_{i}", c, rough=0.2) for i, c in enumerate([(0.1, 0.45, 0.2), (0.55, 0.3, 0.08), (0.1, 0.25, 0.6), (0.7, 0.7, 0.75)])]
M_VITRINE = mat_flat("lj_vidro_vitrine", (0.2, 0.27, 0.32), rough=0.05, spec=0.5, alpha=0.28)
try:
    M_VITRINE.surface_render_method = "BLENDED"
except Exception:
    M_VITRINE.blend_method = "BLEND"
M_AC = mat_flat("lj_ar_cond", (0.8, 0.8, 0.78), rough=0.5)

# texturas desenhadas
_c = np.zeros((256, 256, 3), np.uint8)
yy, xx = np.mgrid[0:256, 0:256]
_c[:] = 235; _c[((xx // 32 + yy // 32) % 2) == 0] = 25
M_XADREZ = mat_tex("lj_piso_xadrez", png("piso_xadrez", _c), rough=0.35)
_toldo = np.zeros((256, 256, 3), np.uint8); _toldo[:] = (240, 236, 226)
for i in range(0, 256, 64): _toldo[:, i:i + 32] = (190, 35, 45)
M_TOLDO2 = mat_tex("lj_toldo_listrado", png("toldo_listrado2", _toldo), rough=0.8)
_tv = np.zeros((256, 256, 3), np.uint8); _tv[:] = (110, 12, 18)
for i in range(0, 256, 64): _tv[:, i:i + 8] = (235, 230, 220)
M_TOLDO_V = mat_tex("lj_toldo_vinho", png("toldo_vinho", _tv), rough=0.8)
# placa redonda com o pão
_p = np.zeros((256, 256, 4), np.uint8)
d = np.hypot(xx - 128, yy - 128)
_p[d < 124] = (30, 60, 40, 255); _p[(d > 110) & (d < 124)] = (210, 160, 50, 255)
e = ((xx - 128) / 80.0) ** 2 + ((yy - 140) / 46.0) ** 2
_p[e < 1] = (200, 130, 50, 255)
for k in (-36, 0, 36):
    _p[(np.abs(xx - 128 - k + (yy - 120) * 0.5) < 4) & (e < 0.8) & (yy < 140)] = (150, 85, 30, 255)
M_PLACA_PAO = mat_tex_alpha("lj_placa_pao", png("placa_pao", _p))
# placa com tesoura
_t = np.zeros((256, 256, 4), np.uint8)
_t[d < 124] = (235, 230, 220, 255); _t[(d > 110) & (d < 124)] = (20, 35, 80, 255)
for s_ in (-1, 1):
    _t[(np.abs((yy - 128) - s_ * (xx - 128) * 0.9) < 7) & (np.abs(xx - 128) < 70) & (xx > 90)] = (25, 25, 30, 255)
    _t[(np.abs(np.hypot(xx - 70, yy - 128 - s_ * 34) - 18) < 6)] = (25, 25, 30, 255)
M_PLACA_TESOURA = mat_tex_alpha("lj_placa_tesoura", png("placa_tesoura", _t))


def cadeira_bistro(nome, x, y, z, rz):
    cyl(nome + "_assento", x, y, z + 2.3, z + 2.5, 0.85, 0.85, M_PRETO, C, seg=16)
    for k in range(3):
        a = rz + k * 2.094
        cyl(f"{nome}_perna_{k}", x + 0.55 * math.cos(a), y + 0.55 * math.sin(a), z, z + 2.3, 0.07, 0.07, M_PRETO, C, seg=6)
    ex, ey = x - 0.75 * math.cos(rz), y - 0.75 * math.sin(rz)
    b = bloco(nome + "_encosto", (ex - 0.08, ey - 0.75, z + 2.5), (ex + 0.08, ey + 0.75, z + 4.2), M_PRETO, 0.04)
    b.rotation_euler = (0, 0, rz); b.location = (0, 0, 0)


def mesa_bistro(nome, x, y, z):
    cyl(nome + "_pe", x, y, z, z + 3.1, 0.12, 0.12, M_PRETO, C, seg=8)
    cyl(nome + "_base", x, y, z, z + 0.12, 0.8, 0.8, M_PRETO, C, seg=16)
    cyl(nome + "_tampo", x, y, z + 3.1, z + 3.25, 1.4, 1.4, mat_flat("lj_marmore", (0.88, 0.87, 0.84), rough=0.3), C, seg=24)
    cyl(nome + "_xicara", x + 0.4, y, z + 3.25, z + 3.65, 0.2, 0.17, M_BRANCO, C, seg=12)


def vaso_planta(nome, x, y, z, s=1.0):
    cyl(nome + "_vaso", x, y, z, z + 1.4 * s, 0.6 * s, 0.85 * s, M_TERRACOTA, C, seg=14)
    sphere(nome + "_folhas", (x, y, z + 2.1 * s), 1.1 * s, M_FOLHAGEM, C, sub=2, scale=(1, 1, 1.1))


def luminaria(nome, x, y, z):
    bloco(nome + "_braco", (x - 0.06, y - 0.7, z + 0.4), (x + 0.06, y, z + 0.52), M_PRETO, 0)
    cyl(nome + "_topo", x, y - 0.75, z + 1.0, z + 1.25, 0.05, 0.42, M_PRETO, C, seg=8)
    cyl(nome + "_vidro", x, y - 0.75, z + 0.1, z + 1.0, 0.3, 0.38, M_LUZ_PAREDE, C, seg=8)


def janela_quadriculada(nome, x0, x1, z0, z1, y, mat_mold, nx=3, nz=2, t=0.25):
    bloco(nome + "_vidro", (x0, y - 0.02, z0), (x1, y + 0.08, z1), M_VITRINE, 0)
    moldura(nome + "_moldura", x0, x1, z0, z1, y, mat_mold, t)
    for i in range(1, nx):
        x = x0 + (x1 - x0) * i / nx
        bloco(f"{nome}_mainel_v_{i}", (x - 0.07, y - 0.1, z0), (x + 0.07, y + 0.02, z1), mat_mold, 0)
    for i in range(1, nz):
        z = z0 + (z1 - z0) * i / nz
        bloco(f"{nome}_mainel_h_{i}", (x0, y - 0.1, z - 0.07), (x1, y + 0.02, z + 0.07), mat_mold, 0)


def toldo_bambinela(nome, x0, x1, y_parede, prof, z_alto, z_baixo, mat):
    """Toldo inclinado com bambinela recortada em ondas na frente."""
    n = 10
    bm = bmesh.new()
    vs = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        vs.append((bm.verts.new((x, y_parede, z_alto)), bm.verts.new((x, y_parede - prof, z_baixo))))
    for i in range(n):
        bm.faces.new((vs[i][0], vs[i + 1][0], vs[i + 1][1], vs[i][1]))
    # bambinela (ondas)
    m = 40
    top, bot = [], []
    for i in range(m + 1):
        x = x0 + (x1 - x0) * i / m
        top.append(bm.verts.new((x, y_parede - prof, z_baixo)))
        bot.append(bm.verts.new((x, y_parede - prof, z_baixo - 0.6 - 0.35 * abs(math.sin(math.pi * i / 4)))))
    for i in range(m):
        bm.faces.new((top[i], top[i + 1], bot[i + 1], bot[i]))
    o = mesh_obj(nome, bm, mat, C)
    # UV: listras ao longo de x
    me = o.data; uv = me.uv_layers.new(name="UVMap").data
    for p in me.polygons:
        for li in p.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            uv[li].uv = ((co.x - x0) / 4.0, (co.z) / 4.0)
    for sx in (x0 + 0.3, x1 - 0.3):   # mãos-francesas
        tube(nome + f"_braco_{sx:.0f}", [(sx, y_parede, z_alto - 2.2), (sx, y_parede - prof * 0.95, z_baixo + 0.05)], 0.06, M_PRETO, C)
    return o


# ======================= PADARIA =======================
def padaria(PX, PY, PZ):
    L = lambda x, y, z: (PX + x, PY + y, PZ + z)
    def B(n, a, b, m, bev=0.08):
        return bloco(n, L(*a), L(*b), m, bev)
    # corpo: térreo 18 x 12 com base de tijolo, sobrado recuado, telhado de duas águas
    uv_caixa(B("padaria_base_tijolo", (-9, -2, 0), (9, 10, 1.4), M_TIJOLO_V), 3)
    uv_caixa(B("padaria_terreo", (-8.9, -1.9, 1.4), (8.9, 9.9, 9.0), M_REBOCO_CREME, 0.1), 5)
    uv_caixa(B("padaria_friso", (-9.2, -2.2, 9.0), (9.2, 10.2, 9.6), M_MAD_ESC, 0.05), 3)
    uv_caixa(B("padaria_sobrado", (-8.4, -1.2, 9.6), (8.4, 9.4, 15.0), M_REBOCO_CREME, 0.1), 5)
    uv_caixa(telhado_duas_aguas("padaria_telhado", PX - 8.4, PX + 8.4, PY - 1.2, PY + 9.4, PZ + 15.0, 4.4, 1.0, M_TELHA, C, esp=0.4), 4)
    for yy_ in (-1.2, 9.3):
        uv_caixa(poly_prism(f"padaria_oitao_{yy_:.0f}", [(PX - 8.4, PZ + 15), (PX + 8.4, PZ + 15), (PX, PZ + 19.4)], PY + yy_, PY + yy_ + 0.1, M_REBOCO_CREME, C, axis="Y"), 4)
    # janelas do sobrado com floreira
    for jx in (-4.5, 4.5):
        janela_quadriculada(f"padaria_janela_sob_{jx:.0f}", PX + jx - 1.5, PX + jx + 1.5, PZ + 10.6, PZ + 13.8, PY - 1.25, M_MAD_PINT, 2, 2)
        B(f"padaria_floreira_{jx:.0f}", (jx - 1.8, -2.1, 10.0), (jx + 1.8, -1.2, 10.6), M_MAD_PINT, 0.05)
        for k in range(5):
            sphere(f"padaria_flor_sob_{jx:.0f}_{k}", L(jx - 1.4 + k * 0.7, -1.65, 10.85), 0.32, rnd.choice(M_FLOR), C, sub=1)
    B("padaria_chamine", (5, 5, 16), (6.6, 6.6, 21), M_TIJOLO_V, 0.05)
    # vitrine grande quadriculada + interior: prateleiras com pães, bolo
    janela_quadriculada("padaria_vitrine", PX - 8.0, PX - 0.9, PZ + 1.8, PZ + 7.2, PY - 1.92, M_MAD_PINT, 4, 2)
    B("padaria_vitrine_peitoril", (-8.3, -2.5, 1.4), (-0.6, -1.7, 1.8), M_MAD_PINT, 0.04)
    B("padaria_interior_fundo", (-8.6, 2.5, 1.4), (8.6, 2.7, 8.9), mat_flat("lj_interior_parede", (0.55, 0.38, 0.22), rough=0.8), 0)
    B("padaria_interior_piso", (-8.6, -1.8, 1.38), (8.6, 2.5, 1.42), M_MAD_ESC, 0)
    for k, z in enumerate((2.6, 4.4, 6.2)):
        B(f"padaria_prateleira_{k}", (-7.8, -1.3, z), (-1.2, 0.4, z + 0.16), M_MAD_ESC, 0.02)
        for i in range(8):
            x = -7.3 + i * 0.85
            tipo = (i + k) % 3
            if tipo == 0:
                sphere(f"padaria_pao_{k}_{i}", L(x, -0.5, z + 0.45), 0.36, M_PAO, C, sub=2, scale=(1.2, 1, 0.75))
            elif tipo == 1:
                sphere(f"padaria_croissant_{k}_{i}", L(x, -0.5, z + 0.35), 0.32, M_CROISSANT, C, sub=2, scale=(1.5, 0.7, 0.6))
            else:
                b = cyl(f"padaria_baguete_{k}_{i}", 0, 0, -0.9, 0.9, 0.16, 0.16, M_PAO, C, seg=8)
                b.location = L(x, 0.0, z + 0.9); b.rotation_euler = (0.35, 0.2, 0)
    cyl("padaria_bolo_prato", PX - 4.5, PY - 1.0, PZ + 1.8, PZ + 2.0, 1.0, 1.0, M_BRANCO, C, seg=20)
    cyl("padaria_bolo", PX - 4.5, PY - 1.0, PZ + 2.0, PZ + 3.0, 0.8, 0.8, M_BOLO, C, seg=20)
    sphere("padaria_bolo_cereja", L(-4.5, -1.0, 3.15), 0.15, M_VERM, C, sub=1)
    # porta de vidro com moldura, puxador, placa ABERTO e degrau
    janela_quadriculada("padaria_porta_vidro", PX + 1.6, PX + 4.6, PZ + 1.5, PZ + 7.2, PY - 1.92, M_MAD_PINT, 1, 3, 0.35)
    cyl("padaria_puxador", PX + 4.1, PY - 2.15, PZ + 3.6, PZ + 5.0, 0.06, 0.06, M_DOURADO, C, seg=6)
    B("padaria_degrau", (1.2, -3.0, 0), (5.0, -1.9, 0.5), M_PEDRA, 0.05)
    B("padaria_capacho", (1.8, -3.0, 0.5), (4.4, -2.2, 0.56), M_CESTA, 0.02)
    ab = text_obj("padaria_aberto", "ABERTO", 0.42, L(3.1, -2.05, 6.3), (math.pi / 2, 0, 0), M_VERM, C, font=fs, extrude=0.02)
    B("padaria_aberto_fundo", (2.2, -2.0, 5.95), (4.0, -1.95, 6.65), M_BRANCO, 0.02)
    # janela à direita da porta
    janela_quadriculada("padaria_janela_dir", PX + 5.6, PX + 8.2, PZ + 2.5, PZ + 7.2, PY - 1.92, M_MAD_PINT, 2, 2)
    # letreiro de madeira com letras douradas
    B("padaria_letreiro_tabua", (-7.6, -2.45, 7.6), (7.6, -2.0, 8.9), M_MAD_PINT, 0.06)
    text_obj("padaria_letreiro", "PADARIA DAS NUVENS", 0.95, L(0, -2.5, 8.25), (math.pi / 2, 0, 0), M_DOURADO, C, font=sf, extrude=0.06)
    # toldo listrado com bambinela
    toldo_bambinela("padaria_toldo", PX - 8.6, PX - 0.3, PY - 2.0, 3.2, PZ + 7.5, PZ + 6.2, M_TOLDO2)
    # placa redonda pendurada com pão
    B("padaria_placa_suporte", (-9.1, -4.0, 8.3), (-8.9, -1.9, 8.45), M_PRETO, 0)
    f = bpy.data.meshes.new("padaria_placa_pao")
    f.from_pydata([L(-9.0, -3.9, 5.6), L(-9.0, -2.1, 5.6), L(-9.0, -2.1, 7.4), L(-9.0, -3.9, 7.4)], [], [(0, 1, 2, 3)])
    po = bpy.data.objects.new("padaria_placa_pao", f); C.objects.link(po); f.materials.append(M_PLACA_PAO); uv_caixa01(po, "yz")
    for sy in (-3.6, -2.4):
        tube(f"padaria_placa_corrente_{sy:.0f}", [L(-9.0, sy, 8.3), L(-9.0, sy, 7.4)], 0.03, M_PRETO, C)
    # luminárias de parede
    luminaria("padaria_lum_e", PX + 0.6, PY - 1.9, PZ + 5.6)
    luminaria("padaria_lum_d", PX + 5.1, PY - 1.9, PZ + 5.6)
    # rua: mesas bistrô, lousa, vasos, caixotes de pão
    for i, (mx, my) in enumerate([(-6.0, -8.5), (7.5, -8.0)]):
        mesa_bistro(f"padaria_mesa_{i}", PX + mx, PY + my, PZ)
        cadeira_bistro(f"padaria_cadeira_{i}_a", PX + mx - 2.1, PY + my, PZ, 0.0)
        cadeira_bistro(f"padaria_cadeira_{i}_b", PX + mx + 2.1, PY + my, PZ, math.pi)
    lx, ly = PX - 1.3, PY - 4.6   # lousa cavalete
    for s_ in (-1, 1):
        o = bloco(f"padaria_lousa_{s_}", (-1.0, -0.08, 0), (1.0, 0.08, 3.4), M_MAD_ESC, 0.03)
        o.location = (lx, ly + s_ * 0.5, PZ); o.rotation_euler = (s_ * 0.18, 0, 0)
        q = bloco(f"padaria_lousa_quadro_{s_}", (-0.8, -0.1, 0.5), (0.8, 0.1, 3.1), M_LOUSA, 0)
        q.location = (lx, ly + s_ * 0.5 - s_ * 0.02, PZ); q.rotation_euler = (s_ * 0.18, 0, 0)
    for k, tx in enumerate(["PÃO", "QUENTINHO"]):
        text_obj(f"padaria_lousa_texto_{k}", tx, 0.34, (lx, ly - 0.75, PZ + 2.3 - k * 0.5), (math.pi / 2 - 0.18, 0, 0), M_GIZ, C, font=fs, extrude=0.01)
    for i, (vx, vy) in enumerate([(-9.6, -2.8), (9.6, -2.8), (5.6, -3.2)]):
        vaso_planta(f"padaria_vaso_{i}", PX + vx, PY + vy, PZ, 0.9)
    for i in range(2):
        cx_, cy_ = PX - 10.5, PY + 1 + i * 1.6
        B(f"padaria_caixote_{i}", (-11.4, 0.2 + i * 1.6, 0), (-9.6, 1.6 + i * 1.6, 1.0), M_MADEIRA, 0.03)
        for k in range(3):
            sphere(f"padaria_caixote_pao_{i}_{k}", (cx_ - 0.5 + k * 0.5, cy_ + 0.1, PZ + 1.15), 0.3, M_PAO, C, sub=1, scale=(1.2, 1, 0.7))
    # lateral: janela e calha
    for yj in (3.0, 7.0):
        bloco(f"padaria_janela_lat_{yj:.0f}", L(8.92, yj - 1.2, 3.0), L(9.0, yj + 1.2, 6.5), M_VIDRO, 0)
        bloco(f"padaria_janela_lat_mold_{yj:.0f}", L(8.95, yj - 1.45, 2.75), L(9.05, yj + 1.45, 3.0), M_MAD_PINT, 0)
    cyl("padaria_calha", PX + 9.1, PY + 9.8, PZ, PZ + 15, 0.15, 0.15, M_PRETO, C, seg=8)


# ======================= BARBEARIA =======================
def barbearia(BX, BY, BZ):
    L = lambda x, y, z: (BX + x, BY + y, BZ + z)
    def B(n, a, b, m, bev=0.08):
        return bloco(n, L(*a), L(*b), m, bev)
    # corpo 16 x 11, laterais de tijolo, fachada azul-marinho com frisos brancos, platibanda com cornija
    uv_caixa(B("barbearia_corpo", (-8, -1.5, 0), (8, 10, 10.5), M_TIJOLO_V, 0.1), 4)
    B("barbearia_fachada", (-8.1, -1.75, 0), (8.1, -1.5, 10.5), M_MARINHO, 0.04)
    for z in (0.0, 8.0, 10.4):
        B(f"barbearia_friso_{z:.0f}", (-8.3, -1.95, z), (8.3, -1.6, z + 0.45), M_BRANCO, 0.04)
    for x in (-8.1, 7.6):
        B(f"barbearia_pilastra_{x:.0f}", (x, -1.95, 0), (x + 0.5, -1.6, 10.4), M_BRANCO, 0.04)
    uv_caixa(B("barbearia_cornija", (-8.6, -2.3, 10.85), (8.6, 10.4, 11.6), M_BRANCO, 0.1), 3)
    # vitrine com letras douradas no vidro
    janela_quadriculada("barbearia_vitrine", BX - 7.0, BX - 0.9, BZ + 1.6, BZ + 7.0, BY - 1.78, M_BRANCO, 2, 1, 0.3)
    text_obj("barbearia_vitrine_letras", "BARBEARIA", 0.62, L(-3.95, -1.84, 5.6), (math.pi / 2, 0, 0), M_DOURADO, C, font=sf, extrude=0.01)
    text_obj("barbearia_vitrine_letras2", "corte  ·  barba", 0.36, L(-3.95, -1.84, 4.9), (math.pi / 2, 0, 0), M_DOURADO, C, font=sf, extrude=0.01)
    # letreiro em cima
    B("barbearia_letreiro_fundo", (-6.8, -2.2, 8.5), (6.8, -1.9, 10.0), M_VINHO, 0.05)
    text_obj("barbearia_letreiro", "BARBEARIA FLUTUANTE", 0.85, L(0, -2.25, 9.25), (math.pi / 2, 0, 0), M_BRANCO, C, font=fs, extrude=0.05)
    # porta de vidro com placa
    janela_quadriculada("barbearia_porta", BX + 1.6, BX + 4.6, BZ + 0.4, BZ + 7.2, BY - 1.78, M_BRANCO, 1, 2, 0.35)
    cyl("barbearia_puxador", BX + 4.1, BY - 2.0, BZ + 3.2, BZ + 4.6, 0.06, 0.06, M_CROMO, C, seg=6)
    B("barbearia_aberto_fundo", (2.3, -1.9, 5.9), (3.9, -1.85, 6.5), M_BRANCO, 0.02)
    text_obj("barbearia_aberto", "ABERTO", 0.36, L(3.1, -1.95, 6.2), (math.pi / 2, 0, 0), M_VERM, C, font=fs, extrude=0.02)
    B("barbearia_degrau", (1.2, -2.8, 0), (5.0, -1.7, 0.4), M_PEDRA, 0.05)
    # toldo vinho listrado
    toldo_bambinela("barbearia_toldo", BX - 7.4, BX - 0.5, BY - 1.75, 2.8, BZ + 7.8, BZ + 6.8, M_TOLDO_V)
    # interior: piso xadrez, 2 cadeiras, bancada com espelhos e frascos, luminárias
    f = bpy.data.meshes.new("barbearia_piso"); f.from_pydata([L(-7.8, -1.4, 0.05), L(7.8, -1.4, 0.05), L(7.8, 9.8, 0.05), L(-7.8, 9.8, 0.05)], [], [(0, 1, 2, 3)])
    po = bpy.data.objects.new("barbearia_piso", f); C.objects.link(po); f.materials.append(M_XADREZ); uv_mundo(po, 4.0, "xy")
    B("barbearia_parede_fundo", (-7.8, 7.6, 0), (7.8, 7.8, 10), mat_flat("lj_parede_verde", (0.12, 0.25, 0.2), rough=0.7), 0)
    B("barbearia_bancada", (-7.2, 6.2, 0), (2.0, 7.6, 3.2), M_MAD_ESC, 0.05)
    for i, cx in enumerate((-5.0, -0.5)):
        B(f"barbearia_espelho_{i}", (cx - 1.6, 7.45, 3.8), (cx + 1.6, 7.6, 7.6), M_ESPELHO, 0.02)
        moldura(f"barbearia_espelho_mold_{i}", BX + cx - 1.6, BX + cx + 1.6, BZ + 3.8, BZ + 7.6, BY + 7.45, M_DOURADO, 0.18)
        cyl(f"barbearia_cad_{i}_base", BX + cx, BY + 3.0, BZ, BZ + 1.6, 0.9, 0.35, M_CROMO, C, seg=16)
        B(f"barbearia_cad_{i}_assento", (cx - 1.1, 2.0, 1.6), (cx + 1.1, 3.9, 2.4), M_COURO, 0.25)
        B(f"barbearia_cad_{i}_encosto", (cx - 1.1, 3.6, 2.4), (cx + 1.1, 4.1, 5.2), M_COURO, 0.25)
        B(f"barbearia_cad_{i}_cabeceira", (cx - 0.5, 3.75, 5.3), (cx + 0.5, 4.1, 6.0), M_COURO, 0.15)
        for s_ in (-1, 1):
            B(f"barbearia_cad_{i}_braco_{s_}", (cx + s_ * 1.1 - 0.2, 2.0, 2.4), (cx + s_ * 1.1 + 0.2, 3.8, 3.0), M_CROMO, 0.08)
        B(f"barbearia_cad_{i}_apoio_pe", (cx - 0.9, 1.2, 0.6), (cx + 0.9, 1.6, 0.8), M_CROMO, 0.05)
        for k in range(4):
            cyl(f"barbearia_frasco_{i}_{k}", BX + cx - 1.3 + k * 0.8, BY + 6.9, BZ + 3.2, BZ + 3.2 + 0.5 + 0.2 * (k % 2), 0.17, 0.17, M_FRASCOS[k], C, seg=8)
        cyl(f"barbearia_luz_teto_{i}", BX + cx, BY + 3.0, BZ + 9.0, BZ + 9.6, 0.6, 0.15, M_LUZ_PAREDE, C, seg=12)
    # poste de barbeiro na parede, ao lado da porta
    cyl("barbearia_poste_listrado", BX + 5.6, BY - 2.6, BZ + 3.0, BZ + 7.0, 0.38, 0.38, M_POSTE_BARB, C, seg=20)
    sphere("barbearia_poste_topo", L(5.6, -2.6, 7.25), 0.45, M_CROMO, C, sub=2)
    cyl("barbearia_poste_base", BX + 5.6, BY - 2.6, BZ + 2.6, BZ + 3.0, 0.25, 0.48, M_CROMO, C, seg=16)
    B("barbearia_poste_suporte", (5.5, -2.6, 4.8), (5.7, -1.75, 5.1), M_CROMO, 0)
    # placa de tesoura pendurada (de lado)
    B("barbearia_placa_suporte", (7.9, -4.0, 8.4), (8.1, -1.7, 8.55), M_PRETO, 0)
    f = bpy.data.meshes.new("barbearia_placa_tesoura")
    f.from_pydata([L(8.0, -3.9, 6.1), L(8.0, -2.1, 6.1), L(8.0, -2.1, 7.9), L(8.0, -3.9, 7.9)], [], [(0, 1, 2, 3)])
    po = bpy.data.objects.new("barbearia_placa_tesoura", f); C.objects.link(po); f.materials.append(M_PLACA_TESOURA); uv_caixa01(po, "yz")
    # banco de espera, vasos, luminárias, ar-condicionado na lateral
    colocar(E["banco"], "barbearia_banco", L(-4.0, -5.2, 0), 0, 0.75)
    vaso_planta("barbearia_vaso_e", BX - 8.8, BY - 2.6, BZ, 0.8)
    vaso_planta("barbearia_vaso_d", BX + 8.8, BY - 2.6, BZ, 0.8)
    luminaria("barbearia_lum", BX + 0.6, BY - 1.75, BZ + 6.0)
    B("barbearia_ar_cond", (8.0, 3.0, 6.0), (9.2, 6.0, 8.0), M_AC, 0.1)
    for k in range(6):
        B(f"barbearia_ar_grade_{k}", (9.2, 3.3 + k * 0.45, 6.3), (9.25, 3.5 + k * 0.45, 7.7), M_FERRO, 0)
