"""VAGÃO RESIDENCIAL por dentro (episódio do trem): onde Léo mora. Mesmas medidas internas do `trem_espacial`
(vagão de 56 de comprimento, largura interna 11,2), piso em z = 0 (no trem, o piso fica em z 4,5).
Corredor central com tapete; 7 janelas por lado (y = 0, ±5,15, ±10,3, ±15,5; centro z 6,45; vão 3,3 × 3,7) com
cabines de dois bancos estofados frente a frente e mesinha sob a janela; bagageiros de latão com malas; teto abobadado
com nervuras de madeira e luminárias; lambri de madeira embaixo e reboco em cima; cortinas presas; portas laterais
(y ±23) e portas de intercomunicação nas pontas; duas sirenes de alarme sobre as portas das pontas.
Atrás de cada vidro há um painel `ceu_<d|e>_<i>` com um recorte da textura do céu espacial (o céu falso).
Janela que quebra: `janela_d_4` (lado +X, y = 0), com três estados: `janela_d_4_vidro` (inteira),
`janela_d_4_rachado` (rachaduras) e `janela_d_4_cacos` + `cacos_chao` (quebrada). Todas as outras: `janela_<l>_<i>_vidro`.
Origem no centro do piso; frente da composição para −Y."""
import os
NOME, NOME_COLECAO = "vagao_residencial", "CENARIO_VAGAO_RESIDENCIAL"
_D = os.path.dirname(os.path.abspath(__file__))
_CAB = os.path.join(os.path.dirname(_D), "modelos", "_cab.py") if os.path.basename(_D) == "rascunho" else os.path.join(_D, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
import sys as _sys
_REF = "--ref" in _sys.argv
if _REF: _sys.argv.remove("--ref")
exec(open(_CAB, encoding="utf-8").read())
_bloco0 = bloco
def bloco(name, mn, mx, mat, bev=0.08, c=None):
    return _bloco0(name, [min(a, b) for a, b in zip(mn, mx)], [max(a, b) for a, b in zip(mn, mx)], mat, bev, c)

TXR = os.path.join(ROOT, "biblioteca", "texturas")
rnd = random.Random(11)
# ---------------- materiais ----------------
M_PISO = mat_pbr("vr_piso", "plank_flooring", tile=16, tint=(0.95, 0.78, 0.6))
M_LAMBRI = mat_pbr("vr_lambri", "wood_planks", tile=6, tint=(0.62, 0.38, 0.22), tint_fac=0.8, rot=math.pi / 2)
M_MAD = mat_pbr("vr_madeira", "dark_wooden_planks", tile=5, tint=(0.8, 0.55, 0.38), tint_fac=0.5)
M_PAREDE = mat_tex("vr_parede", os.path.join(TXR, "reboco", "bege.png"), rough=0.85)
M_TETO = mat_tex("vr_teto", os.path.join(TXR, "reboco", "creme.png"), rough=0.9)
M_LATAO = mat_flat("vr_latao", (0.85, 0.62, 0.28), rough=0.28, metal=1.0)
M_ESTOFADO = mat_flat("vr_estofado", (0.5, 0.08, 0.1), rough=0.8, noise=0.12)
M_ESTOF2 = mat_flat("vr_estofado_borda", (0.32, 0.05, 0.07), rough=0.8)
M_TAPETE = mat_flat("vr_tapete", (0.42, 0.07, 0.09), rough=0.95, noise=0.1)
M_TAP_BORDA = mat_flat("vr_tapete_borda", (0.85, 0.62, 0.22), rough=0.9)
M_CORTINA = mat_flat("vr_cortina", (0.36, 0.2, 0.12), rough=0.9, noise=0.1)
M_VIDRO = mat_flat("vr_vidro", (0.75, 0.85, 0.92), rough=0.02, alpha=0.05, spec=0.3)
M_VIDRO_C = mat_flat("vr_vidro_caco", (0.8, 0.9, 0.96), rough=0.03, alpha=0.35)
M_PORTA = mat_flat("vr_porta", (0.86, 0.79, 0.62), rough=0.45)
M_LUZ = mat_flat("vr_luz", (1, 0.95, 0.82), rough=0.3, emit=(1, 0.88, 0.66), emit_str=3.0)
M_SIRENE = mat_flat("vr_sirene_cupula", (0.9, 0.06, 0.04), rough=0.15, alpha=0.75, emit=(1, 0.08, 0.03), emit_str=0.6)
M_SIR_LUZ = mat_flat("vr_sirene_luz", (1, 0.3, 0.2), rough=0.2, emit=(1, 0.12, 0.05), emit_str=4.0)
M_PRETO = mat_flat("vr_preto", (0.05, 0.05, 0.055), rough=0.5)
M_CROMO = mat_flat("vr_cromo", (0.8, 0.8, 0.82), rough=0.2, metal=1.0)
M_EXT = mat_flat("vr_extintor", (0.8, 0.05, 0.04), rough=0.3, coat=0.5)
M_PLANTA = mat_flat("vr_planta", (0.17, 0.45, 0.16), rough=0.8, noise=0.2); M_VASO = mat_flat("vr_vaso", (0.72, 0.4, 0.26), rough=0.6)
CORES_MALA = [(0.12, 0.3, 0.55), (0.6, 0.35, 0.15), (0.2, 0.45, 0.3), (0.55, 0.12, 0.12), (0.75, 0.6, 0.35), (0.25, 0.22, 0.3)]
M_MALAS = [mat_flat(f"vr_mala_{k}", c, rough=0.6, noise=0.08) for k, c in enumerate(CORES_MALA)]
M_LIVROS = [mat_flat(f"vr_livro_{k}", c, rough=0.7) for k, c in enumerate([(0.6, 0.12, 0.1), (0.1, 0.25, 0.5), (0.15, 0.4, 0.2), (0.8, 0.65, 0.2)])]
M_MANTA = mat_flat("vr_manta", (0.22, 0.38, 0.55), rough=0.95, noise=0.15)
img_ceu = bpy.data.images.load(os.path.join(TXR, "espaco", "ceu_espacial.jpg"), check_existing=True)
M_CEU = bpy.data.materials.new("vr_ceu_falso"); M_CEU.use_nodes = True
_b = principled(M_CEU); _t = M_CEU.node_tree.nodes.new("ShaderNodeTexImage"); _t.image = img_ceu
M_CEU.node_tree.links.new(_t.outputs["Color"], _b.inputs["Base Color"]); M_CEU.node_tree.links.new(_t.outputs["Color"], _b.inputs["Emission Color"])
_b.inputs["Emission Strength"].default_value = 2.0; _b.inputs["Roughness"].default_value = 1.0
M_RACH = mat_tex_alpha("vr_vidro_rachado", os.path.join(TXR, "trem", "vidro_rachado.png"), rough=0.1)

L2, XI, XO = 28.0, 5.6, 6.0              # meio-comprimento, face interna e externa da parede
ZW0, ZW1, ZTOPO, ZAPICE = 4.6, 8.3, 11.0, 14.0
YJ = [-15.5, -10.3, -5.15, 0.0, 5.15, 10.3, 15.5]
YP = (-23.0, 23.0); PW, PH = 4.4, 9.4


def menos(intervalos, a, b):
    """[a,b] menos a lista de intervalos -> pedaços."""
    out = [(a, b)]
    for c, d in sorted(intervalos):
        nov = []
        for x, y in out:
            if d <= x or c >= y: nov.append((x, y)); continue
            if c > x: nov.append((x, c))
            if d < y: nov.append((d, y))
        out = nov
    return [(x, y) for x, y in out if y - x > 0.02]


def quad_uv(name, pts, uvs, mat):
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in pts]; f = bm.faces.new(vs)
    lay = bm.loops.layers.uv.new("UVMap")
    for l, uv in zip(f.loops, uvs): l[lay].uv = uv
    return mesh_obj(name, bm, mat, C)


# ---------------- piso, tapete ----------------
uv_mundo(plane("vr_piso", (-XI, -L2), (XI, L2), 0, M_PISO, C), 16.0)
bloco("vr_tapete", (-2.1, -L2 + 1.0, 0), (2.1, L2 - 1.0, 0.06), M_TAPETE, 0.02)
boxes("vr_tapete_borda", [((s * 1.85 - 0.12, -L2 + 1.2, 0.05), (s * 1.85 + 0.12, L2 - 1.2, 0.075)) for s in (-1, 1)], M_TAP_BORDA, C)

# ---------------- paredes laterais com vãos ----------------
paredes = []
for lado in (1, -1):
    xa, xb = (XI, XO) if lado > 0 else (-XO, -XI)
    portas = [(y - PW / 2, y + PW / 2) for y in YP]
    jan = [(y - 1.65, y + 1.65) for y in YJ]
    bandas = [(0, 4.0, portas, M_LAMBRI), (4.0, ZW0, portas, M_PAREDE), (ZW0, ZW1, portas + jan, M_PAREDE), (ZW1, PH, portas, M_PAREDE), (PH, ZTOPO, [], M_PAREDE)]
    for k, (z0, z1, buracos, mt) in enumerate(bandas):
        for j, (y0, y1) in enumerate(menos(buracos, -L2, L2)):
            ob = bloco(f"vr_parede_{'d' if lado > 0 else 'e'}_{k}_{j}", (xa, y0, z0), (xb, y1, z1), mt, 0)
            uv_mundo(ob, 4.0 if mt is M_PAREDE else 6.0, "auto"); paredes.append(ob)
    # rodapé, guarda-cadeira de latão e moldura do lambri
    xr = (XI - 0.12, XI) if lado > 0 else (-XI, -XI + 0.12)
    for y0, y1 in menos([(y - PW / 2, y + PW / 2) for y in YP], -L2, L2):
        bloco(f"vr_rodape", (xr[0], y0, 0), (xr[1], y1, 0.55), M_MAD, 0.03)
        bloco(f"vr_guarda", (xr[0] - (0.04 if lado > 0 else 0), y0, 3.92), (xr[1] + (0.04 if lado < 0 else 0), y1, 4.12), M_LATAO, 0.03)
# paredes das pontas com porta de intercomunicação
for sg, nm in ((-1, "frente"), (1, "tras")):
    y0, y1 = (sg * L2 - (0.4 if sg < 0 else 0), sg * L2 + (0.4 if sg > 0 else 0))
    for (xa, xb, za, zb) in ((-XO, -1.9, 0, ZAPICE + 0.6), (1.9, XO, 0, ZAPICE + 0.6), (-1.9, 1.9, 10.0, ZAPICE + 0.6)):
        uv_mundo(bloco(f"vr_parede_{nm}", (xa, y0, za), (xb, y1, zb), M_PAREDE, 0), 4.0, "auto")
    yc = sg * L2 - sg * 0.2
    po = bloco(f"vr_porta_inter_{nm}", (-1.9, yc - 0.12, 0), (1.9, yc + 0.12, 10.0), M_PORTA, 0.06)
    vj = bloco(f"vr_porta_inter_{nm}_janela", (-1.0, yc - 0.15, 5.5), (1.0, yc + 0.15, 8.6), M_VIDRO, 0.04)
    pux = bloco(f"vr_porta_inter_{nm}_puxador", (1.2, yc - sg * 0.25, 4.6), (1.5, yc - sg * 0.12, 5.6), M_LATAO, 0.04)
    join([po, vj, pux], f"vr_porta_inter_{nm}")
    boxes(f"vr_batente_{nm}", [((-2.2, yc - sg * 0.3 - 0.1, 0), (-1.9, yc - sg * 0.3 + 0.1, 10.3)), ((1.9, yc - sg * 0.3 - 0.1, 0), (2.2, yc - sg * 0.3 + 0.1, 10.3)), ((-2.2, yc - sg * 0.3 - 0.1, 10.0), (2.2, yc - sg * 0.3 + 0.1, 10.4))], M_MAD, C, bev=0.04)

# ---------------- teto abobadado + nervuras + luminárias ----------------
arco_i = [(XI * math.cos(math.radians(a)), ZTOPO + (ZAPICE - ZTOPO) * math.sin(math.radians(a))) for a in range(0, 181, 6)]
arco_o = [((XO) * math.cos(math.radians(a)), ZTOPO + (ZAPICE + 0.6 - ZTOPO) * math.sin(math.radians(a))) for a in range(180, -1, -6)]
teto = poly_prism("vr_teto", arco_i + arco_o, -L2, L2, M_TETO, C, axis="Y"); uv_mundo(teto, 6.0, "auto")
for k in range(-5, 6):
    y = k * 5.15 - 2.575 if k > 0 else k * 5.15 + 2.575 if k < 0 else None
    if y is None or abs(y) > L2 - 1: continue
    pts = [((XI - 0.15) * math.cos(math.radians(a)), y, ZTOPO + (ZAPICE - 0.15 - ZTOPO) * math.sin(math.radians(a))) for a in range(0, 181, 10)]
    tube(f"vr_nervura", pts, 0.18, M_MAD, C, res=2)
for y in YJ + [-22.0, 22.0]:
    cyl("vr_lum_aro", 0, y, ZAPICE - 0.35, ZAPICE - 0.05, 0.85, 0.85, M_LATAO, C, seg=24)
    sphere("vr_lum_globo", (0, y, ZAPICE - 0.45), 0.7, M_LUZ, C, sub=2, scale=(1, 1, 0.6))

# ---------------- janelas: moldura, vidro, painel do céu falso, cortinas ----------------
reg = random.Random(3)
for lado in (1, -1):
    l = "d" if lado > 0 else "e"
    for i, y in enumerate(YJ, start=1):
        xi = lado * XI
        fr = [((xi - 0.25, y - 1.9, ZW0 - 0.25), (xi + 0.05, y - 1.65, ZW1 + 0.25)), ((xi - 0.25, y + 1.65, ZW0 - 0.25), (xi + 0.05, y + 1.9, ZW1 + 0.25)),
              ((xi - 0.25, y - 1.9, ZW1), (xi + 0.05, y + 1.9, ZW1 + 0.25))]
        if lado < 0: fr = [((-b[0], a[1], a[2]), (-a[0], b[1], b[2])) for a, b in fr]
        boxes(f"janela_{l}_{i}_moldura", fr, M_MAD, C, bev=0.05)
        sx = (xi - 0.7, xi + 0.05) if lado > 0 else (xi - 0.05, xi + 0.7)
        bloco(f"janela_{l}_{i}_peitoril", (sx[0], y - 1.95, ZW0 - 0.3), (sx[1], y + 1.95, ZW0), M_MAD, 0.05)
        xv = lado * 5.8
        bloco(f"janela_{l}_{i}_vidro", (xv - 0.02, y - 1.65, ZW0), (xv + 0.02, y + 1.65, ZW1), M_VIDRO, 0)
        # céu falso: recorte da textura (mesma escala de pixels nas duas direções)
        du = 0.045; dv = du * 2 * 4.6 / 4.4
        u0 = (0.02 + (i - 1) * 0.06 + (0 if lado > 0 else 0.5)) % 1.0; v0 = reg.uniform(0.4, 0.5)
        xc = lado * 6.35
        pts = [(xc, y + 2.2 * lado, ZW0 - 0.45), (xc, y - 2.2 * lado, ZW0 - 0.45), (xc, y - 2.2 * lado, ZW1 + 0.45), (xc, y + 2.2 * lado, ZW1 + 0.45)]
        quad_uv(f"ceu_{l}_{i}", pts, [(u0, v0), (u0 + du, v0), (u0 + du, v0 + dv), (u0, v0 + dv)], M_CEU)
        # cortinas presas dos dois lados
        for s in (-1, 1):
            xc0, xc1 = (XI - 0.55, XI - 0.1) if lado > 0 else (-XI + 0.1, -XI + 0.55)
            yc = y + s * 1.95
            c1 = bloco(f"janela_{l}_{i}_cortina", (xc0 + 0.08, yc - 0.32, ZW0 + 1.0), (xc1, yc + 0.32, ZW1 + 1.42), M_CORTINA, 0.1)
            c2 = poly_prism(f"janela_{l}_{i}_cortina_b", [(yc - 0.2, ZW0 + 1.0), (yc + 0.2, ZW0 + 1.0), (yc + 0.42, ZW0 - 0.1), (yc - 0.42, ZW0 - 0.1)], xc0 + 0.08, xc1, M_CORTINA, C, axis="X")
            bevel(c2, 0.08, 2)
            bloco(f"janela_{l}_{i}_laco", (xc0 + 0.03, yc - 0.27, ZW0 + 0.9), (xc1 + 0.04, yc + 0.27, ZW0 + 1.12), M_LATAO, 0.05)
        boxes(f"janela_{l}_{i}_varao", [((min(lado * (XI - 0.4), lado * (XI - 0.25)), y - 2.3, ZW1 + 1.45), (max(lado * (XI - 0.4), lado * (XI - 0.25)), y + 2.3, ZW1 + 1.6))], M_LATAO, C)

# janela que quebra (d_4): rachaduras e cacos
quad_uv("janela_d_4_rachado", [(5.77, 1.65, ZW0), (5.77, -1.65, ZW0), (5.77, -1.65, ZW1), (5.77, 1.65, ZW1)], [(0, 0), (1, 0), (1, 1), (0, 1)], M_RACH)
bm = bmesh.new()
per = []
for t in [k / 40 for k in range(40)]:
    p = t * 2 * (3.3 + 3.7)
    if p < 3.3: per.append((-1.65 + p, ZW0))
    elif p < 7.0: per.append((1.65, ZW0 + p - 3.3))
    elif p < 10.3: per.append((1.65 - (p - 7.0), ZW1))
    else: per.append((-1.65, ZW1 - (p - 10.3)))
cen = (0.0, (ZW0 + ZW1) / 2)
inn = []
for k, (py, pz) in enumerate(per):
    f = rnd.uniform(0.08, 0.45) if k % 2 == 0 else rnd.uniform(0.02, 0.18)
    inn.append((py + (cen[0] - py) * f, pz + (cen[1] - pz) * f))
vo = [bm.verts.new((5.79, py, pz)) for py, pz in per]; vi = [bm.verts.new((5.79, py, pz)) for py, pz in inn]
for k in range(len(per)):
    j = (k + 1) % len(per)
    if rnd.random() < 0.88: bm.faces.new((vo[k], vo[j], vi[j], vi[k]))
mesh_obj("janela_d_4_cacos", bm, M_VIDRO_C, C)
bm = bmesh.new()
for _ in range(70):
    px = rnd.uniform(1.0, 5.4); py = rnd.gauss(0, 1.6); pz = 0.08
    if abs(py) < 0.95 and px > 3.4: pz = 3.66                        # alguns em cima da mesa
    elif 1.1 < abs(py) < 2.3 and px > 2.4: pz = 2.06                 # e nos bancos
    a = rnd.uniform(0, 6.28); s_ = rnd.uniform(0.08, 0.3)
    vs = [bm.verts.new((px + s_ * math.cos(a + k * 2.2 + rnd.uniform(-0.3, 0.3)), py + s_ * math.sin(a + k * 2.2), pz)) for k in range(3)]
    bm.faces.new(vs)
mesh_obj("cacos_chao", bm, M_VIDRO_C, C)

# ---------------- portas laterais (por dentro) ----------------
for lado in (1, -1):
    l = "d" if lado > 0 else "e"
    for k, y in enumerate(YP, start=1):
        x0, x1 = (XI + 0.05, XI + 0.2) if lado > 0 else (-XI - 0.2, -XI - 0.05)
        po = bloco(f"porta_{l}_{k}", (x0, y - PW / 2, 0), (x1, y + PW / 2, PH), M_PORTA, 0.06)
        vj = bloco(f"porta_{l}_{k}_janela", (x0 - 0.03, y - 1.1, 5.3), (x1 + 0.03, y + 1.1, 8.3), M_VIDRO, 0.04)
        pux = bloco(f"porta_{l}_{k}_puxador", (x0 - (0.25 if lado > 0 else 0), y + 1.5, 3.8), (x1 + (0.25 if lado < 0 else 0), y + 1.8, 5.2), M_LATAO, 0.04)
        join([po, vj, pux], f"porta_{l}_{k}")
        xc = lado * 6.35
        quad_uv(f"ceu_porta_{l}_{k}", [(xc, y + 1.4 * lado, 5.0), (xc, y - 1.4 * lado, 5.0), (xc, y - 1.4 * lado, 8.6), (xc, y + 1.4 * lado, 8.6)],
                [(0.6 + 0.1 * k, 0.45), (0.65 + 0.1 * k, 0.45), (0.65 + 0.1 * k, 0.53), (0.6 + 0.1 * k, 0.53)], M_CEU)
        boxes(f"porta_{l}_{k}_batente", [((min(lado * XI, lado * (XI - 0.25)), y - PW / 2 - 0.3, 0), (max(lado * XI, lado * (XI - 0.25)), y - PW / 2, PH + 0.3)),
                                        ((min(lado * XI, lado * (XI - 0.25)), y + PW / 2, 0), (max(lado * XI, lado * (XI - 0.25)), y + PW / 2 + 0.3, PH + 0.3)),
                                        ((min(lado * XI, lado * (XI - 0.25)), y - PW / 2 - 0.3, PH), (max(lado * XI, lado * (XI - 0.25)), y + PW / 2 + 0.3, PH + 0.3))], M_MAD, C, bev=0.04)

# ---------------- cabines: bancos frente a frente + mesinha ----------------
for lado in (1, -1):
    l = "d" if lado > 0 else "e"
    xa, xb = (2.45, XI) if lado > 0 else (-XI, -2.45)
    for i, y in enumerate(YJ, start=1):
        # mesa presa na parede
        mt = bloco(f"vr_mesa_{l}_{i}", ((3.5 if lado > 0 else -XI), y - 0.9, 3.45), ((XI if lado > 0 else -3.5), y + 0.9, 3.62), M_MAD, 0.05)
        pe = bloco(f"vr_mesa_{l}_{i}_pe", (lado * 4.1 - 0.12, y - 0.12, 0), (lado * 4.1 + 0.12, y + 0.12, 3.45), M_LATAO, 0.04)
        for sg in (-1, 1):
            ys0, ys1 = sorted((y + sg * 1.12, y + sg * 2.27))
            yb0, yb1 = sorted((y + sg * 2.27, y + sg * 2.55))
            bloco(f"vr_banco_{l}_{i}_{'a' if sg < 0 else 'b'}_base", (xa, ys0, 0), (xb, ys1, 1.45), M_MAD, 0.06)
            bloco(f"vr_banco_{l}_{i}_{'a' if sg < 0 else 'b'}_assento", (xa + 0.05, ys0, 1.45), (xb - 0.05, ys1 + (0.05 if sg < 0 else -0.05), 2.0), M_ESTOFADO, 0.18)
            bloco(f"vr_banco_{l}_{i}_{'a' if sg < 0 else 'b'}_encosto", (xa + 0.05, yb0, 1.45), (xb - 0.05, yb1, 5.6), M_ESTOFADO, 0.18)
            bloco(f"vr_banco_{l}_{i}_{'a' if sg < 0 else 'b'}_moldura", (xa, yb0 - 0.03, 5.5), (xb, yb1 + 0.03, 5.85), M_MAD, 0.05)
            boxes(f"vr_banco_{l}_{i}_capitone", [((xa + 0.3 + c * 0.7, (yb0 if sg > 0 else yb1) - 0.04 * sg - 0.03, 2.9 + rr * 0.85), (xa + 0.38 + c * 0.7, (yb0 if sg > 0 else yb1) - 0.04 * sg + 0.03, 2.98 + rr * 0.85)) for c in range(4) for rr in range(3)], M_ESTOF2, C)
        # coisas da casa em cima da mesa
        xm = lado * 4.6
        coisa = rnd.random()
        if coisa < 0.35:
            for b in range(3): bloco(f"vr_livro_{l}_{i}", (xm - 0.45, y - 0.55 + b * 0.02, 3.62 + b * 0.16), (xm + 0.45, y + 0.05 + b * 0.02, 3.76 + b * 0.16), M_LIVROS[(i + b) % 4], 0.03)
        elif coisa < 0.7:
            cyl(f"vr_caneca_{l}_{i}", xm, y + 0.3, 3.62, 4.1, 0.2, 0.2, M_LIVROS[i % 4], C, seg=16)
            cyl(f"vr_abajur_pe_{l}_{i}", xm + lado * 0.2, y - 0.4, 3.62, 4.6, 0.07, 0.07, M_LATAO, C, seg=8)
            cyl(f"vr_abajur_cup_{l}_{i}", xm + lado * 0.2, y - 0.4, 4.4, 5.0, 0.42, 0.22, M_LUZ, C, seg=20)
        else:
            cyl(f"vr_vaso_mesa_{l}_{i}", xm, y, 3.62, 4.05, 0.25, 0.2, M_VASO, C, seg=16)
            for f in range(4): sphere(f"vr_folhas_{l}_{i}", (xm + rnd.uniform(-0.15, 0.15), y + rnd.uniform(-0.15, 0.15), 4.3 + f * 0.12), 0.28, M_PLANTA, C, sub=1)
        if rnd.random() < 0.4:   # manta dobrada no banco
            ys = y + rnd.choice((-1, 1)) * 1.7
            bloco(f"vr_manta_{l}_{i}", (lado * 4.4 - 0.7, ys - 0.45, 2.0), (lado * 4.4 + 0.7, ys + 0.45, 2.3), M_MANTA, 0.1)

# ---------------- bagageiros de latão + malas ----------------
for lado in (1, -1):
    l = "d" if lado > 0 else "e"
    xs = [lado * (XI - 0.3), lado * 4.6, lado * 3.9]
    for x in xs:
        tube(f"vr_bagageiro_{l}_tubo", [(x, -18.0, 10.1), (x, 18.0, 10.1)], 0.07, M_LATAO, C, res=2)
    for y in [-18.0 + 5.15 * k for k in range(8)]:
        tube(f"vr_bagageiro_{l}_suporte", [(lado * (XI - 0.05), y, 9.4), (lado * (XI - 0.3), y, 10.1), (lado * 3.9, y, 10.1)], 0.07, M_LATAO, C, res=2)
    y = -17.5
    while y < 17.0:
        w = rnd.uniform(1.6, 2.8); h = rnd.uniform(0.8, 1.4); d = rnd.uniform(1.0, 1.5)
        x0 = lado * (XI - 0.35); x1 = x0 - lado * d
        mm = M_MALAS[rnd.randrange(len(M_MALAS))]
        mala = bloco(f"vr_mala_{l}", (min(x0, x1), y, 10.18), (max(x0, x1), y + w, 10.18 + h), mm, 0.12)
        bloco(f"vr_mala_{l}_alca", (min(x0, x1) + 0.25, y + w / 2 - 0.35, 10.18 + h), (max(x0, x1) - 0.25, y + w / 2 + 0.35, 10.3 + h), M_PRETO, 0.04)
        boxes(f"vr_mala_{l}_cintas", [((min(x0, x1) - 0.02, y + w * f - 0.08, 10.16), (max(x0, x1) + 0.02, y + w * f + 0.08, 10.2 + h)) for f in (0.25, 0.75)], M_PRETO, C)
        y += w + rnd.uniform(0.2, 1.4)
    for yv in (-8.0, 9.0):     # vasos pendurados no bagageiro
        cyl(f"vr_vaso_pend_{l}", lado * 4.25, yv, 8.6, 9.3, 0.4, 0.3, M_VASO, C, seg=16)
        tube(f"vr_vaso_pend_{l}_fio", [(lado * 4.25, yv, 9.3), (lado * 4.25, yv, 10.1)], 0.03, M_PRETO, C, res=1)
        for f in range(6):
            a = f * 1.05
            tube(f"vr_vaso_pend_{l}_rama", [(lado * 4.25, yv, 9.2), (lado * 4.25 + 0.5 * math.cos(a), yv + 0.5 * math.sin(a), 8.7), (lado * 4.25 + 0.7 * math.cos(a), yv + 0.7 * math.sin(a), 7.6 + 0.3 * (f % 2))], 0.09, M_PLANTA, C, res=1)

# ---------------- vestíbulos: extintor, cabideiro, planta ----------------
for sg in (-1, 1):
    y = sg * 26.6
    cyl(f"vr_extintor_{sg}", -4.9, sg * 26.0, 1.0, 3.4, 0.38, 0.38, M_EXT, C, seg=18)
    cyl(f"vr_extintor_{sg}_bico", -4.9, sg * 26.0, 3.4, 3.9, 0.12, 0.12, M_PRETO, C, seg=10)
    bloco(f"vr_cabideiro_{sg}", (XI - 0.15, y - 1.0, 8.0), (XI, y + 1.0, 8.3), M_MAD, 0.04)
    for k in range(4): tube(f"vr_gancho_{sg}", [(XI - 0.1, y - 0.9 + k * 0.6, 8.15), (XI - 0.45, y - 0.9 + k * 0.6, 8.0), (XI - 0.5, y - 0.9 + k * 0.6, 8.25)], 0.05, M_LATAO, C, res=1)
    bloco(f"vr_casaco_{sg}", (XI - 0.9, y - 0.75, 5.3), (XI - 0.2, y + 0.05, 8.1), M_MALAS[(sg + 2) % 6], 0.25)
    cyl(f"vr_vaso_chao_{sg}", -4.3, sg * 22.5, 0, 1.6, 0.7, 0.55, M_VASO, C, seg=20)
    for f in range(7):
        sphere(f"vr_planta_chao_{sg}", (-4.3 + rnd.uniform(-0.5, 0.5), sg * 22.5 + rnd.uniform(-0.5, 0.5), 2.0 + f * 0.35), rnd.uniform(0.45, 0.7), M_PLANTA, C, sub=2)

# ---------------- sirenes de alarme (sobre as portas das pontas) ----------------
for sg, nm in ((-1, "frente"), (1, "tras")):
    y = sg * (L2 - 0.55)
    bloco(f"sirene_{nm}_base", (-0.7, y - 0.35, 11.0), (0.7, y + 0.35, 11.4), M_PRETO, 0.08)
    cyl(f"sirene_{nm}_cupula", 0, y, 11.4, 12.5, 0.55, 0.45, M_SIRENE, C, seg=24)
    sphere(f"sirene_{nm}_tampa", (0, y, 12.5), 0.45, M_SIRENE, C, sub=2, scale=(1, 1, 0.5))
    refl = bloco(f"sirene_{nm}_refletor", (-0.32, -0.06, -0.35), (0.32, 0.06, 0.35), M_CROMO, 0.03)
    refl.location = (0, y, 11.95)
    sphere(f"sirene_{nm}_lampada", (0, y, 11.95), 0.18, M_SIR_LUZ, C, sub=2)
    bloco(f"sirene_{nm}_caixa_som", (-0.9, y - 0.3, 10.45), (0.9, y + 0.3, 10.95), M_PRETO, 0.08)
    boxes(f"sirene_{nm}_grade", [((-0.8 + k * 0.2, y - sg * 0.32 - 0.02, 10.55), (-0.72 + k * 0.2, y - sg * 0.32 + 0.02, 10.85)) for k in range(9)], M_CROMO, C)

# ---------------- luzes só para revisão no Blender (fora da coleção do asset; o three.js usa as próprias) ----------------
LZ = coll("LUZES_VAGAO_REVISAO")
for y in YJ + [-22.0, 22.0]:
    ld = bpy.data.lights.new(f"luz_{y}", "POINT"); ld.energy = 900; ld.color = (1, 0.88, 0.7); ld.shadow_soft_size = 1.2
    lo = bpy.data.objects.new(f"luz_{y}", ld); lo.location = (0, y, 12.6); LZ.objects.link(lo)

# ---------------- câmeras prontas ----------------
CC = coll("CAM_VAGAO_RESIDENCIAL")
def cam(nome, p, t, lente):
    cd = bpy.data.cameras.new(nome); cd.lens = lente; ob = bpy.data.objects.new(nome, cd); CC.objects.link(ob)
    ob.location = p; ob.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
cam("cam_corredor", (0, -26.5, 7.5), (0, 10, 5.5), 18)
cam("cam_janela_d4", (0.8, -1.8, 6.0), (5.8, 0, 6.4), 22)
cam("cam_cabine", (-1.2, 6.0, 7.0), (4.6, -1.0, 4.0), 22)
cam("cam_contra", (0.3, -3.6, 1.0), (5.0, 0.6, 7.5), 16)
cam("cam_sirene", (0, 18, 6.5), (0, 27.4, 11.6), 26)

if _REF:
    R_ = coll("REF_ESCALA")
    box("ref_avatar", (-1.0, -6.0, 0), (1.0, -5.0, 5.3), mat_flat("ref", (1, 0.3, 0.1)), R_)
    box("ref_sentado", (3.0, 1.5, 2.0), (5.0, 2.5, 5.6), mat_flat("ref", (1, 0.3, 0.1)), R_)

fim("Cenarios", "Vagão residencial por dentro (episódio do trem): corredor com tapete, 14 janelas com o céu falso atrás do vidro, cabines com bancos estofados e mesinhas, bagageiros com malas, teto abobadado, portas laterais e de intercomunicação, 2 sirenes; janela d_4 com estados inteira/rachada/quebrada. 12 x 56 x 14,6.", ("trem", "vagao", "interior", "janela"))
