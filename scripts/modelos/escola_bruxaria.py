"""ESCOLA DE BRUXARIA: claustro gótico de pedra (design próprio) para o vídeo da escola de magia.
Pátio de calçamento 64 x 56 com chafariz de dois níveis no centro, galerias cobertas com arcadas ogivais
(rendilhado de dois arcos) a leste, oeste e sul, portão do claustro no sul (folhas de madeira articuláveis),
salão principal ao norte com portal de arcos escalonados, rosácea, contrafortes com pináculos e estandartes,
torre alta com agulha de ardósia e sacada, torre redonda a oeste, gramado, árvores e montanhas em volta.
Origem no centro do pátio (z = 0); portal do salão para -Y (virado para o pátio), portão do claustro em y ≈ -37.
Uso: python3.11 scripts/rascunho/escola_bruxaria.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "escola_bruxaria"
NOME_COLECAO = "CENARIO_ESCOLA_BRUXARIA"
CATALOGO = "Cenarios"
DESCRICAO = ("Escola de bruxaria gótica (design próprio): claustro com arcadas ogivais, pátio com chafariz, "
             "salão com portal de arcos escalonados e rosácea, torre com agulha de ardósia, montanhas.")
TAGS = ("cenario", "escola", "magia", "bruxaria", "castelo", "gotico", "claustro")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
CAM = coll("CAM_ESCOLA_BRUXARIA")
rnd = random.Random(7)

# ---------- materiais ----------
M_PEDRA = mat_foto("eb_pedra", "castle_brick_01", rough=0.85, tint=(1.0, 0.9, 0.74))          # paredes (arenito quente)
M_TALHA = mat_foto("eb_talha", "castle_brick_01", rough=0.8, tint=(1.05, 0.96, 0.82), normal=0.5)  # arcos, pilares, molduras
M_ARDOSIA = mat_foto("eb_ardosia", "roof_slates_02", rough=0.75, tint=(0.62, 0.68, 0.66))
M_LAJE = mat_foto("eb_laje", "castle_wall_slates", rough=0.85, tint=(0.92, 0.88, 0.8))
M_CALCADA = mat_foto("eb_calcada", "cobblestone_floor_04", rough=0.85, tint=(0.95, 0.9, 0.82))
M_GRAMA = mat_foto("eb_grama", "grass_ground", rough=0.95, tint=(0.62, 0.9, 0.42), normal=0.8)
M_ROCHA = mat_foto("eb_rocha", "rock_face_03", rough=0.9, tint=(0.62, 0.66, 0.7), normal=1.2)
M_MURO = mat_foto("eb_muro", "stone_wall", rough=0.9, tint=(0.9, 0.86, 0.8))
M_MADEIRA = mat_foto("eb_madeira", "medieval_wood", rough=0.75, tint=(0.75, 0.55, 0.4))
M_FERRO = mat_flat("eb_ferro", (0.05, 0.05, 0.055), rough=0.45, metal=0.8)
M_VIDRO = mat_flat("vidro_janela", (0.07, 0.1, 0.16), rough=0.18, emit=(1.0, 0.7, 0.35), emit_str=0.12, spec=0.7)
M_ROSA = mat_flat("eb_vitral", (0.35, 0.18, 0.55), rough=0.25, emit=(0.6, 0.35, 1.0), emit_str=0.35)
M_LANTERNA = mat_flat("eb_lanterna_luz", (1.0, 0.75, 0.4), rough=0.3, emit=(1.0, 0.7, 0.35), emit_str=3.0)
M_AGUA = mat_flat("eb_agua", (0.12, 0.32, 0.42), rough=0.06, spec=0.6)
M_ESCURO = mat_flat("eb_escuro", (0.05, 0.045, 0.04), rough=0.9)
M_ESTANDARTE = mat_flat("eb_estandarte", (0.28, 0.08, 0.4), rough=0.75)
M_OURO = mat_flat("eb_ouro", (0.82, 0.6, 0.2), rough=0.4, metal=0.8)
M_FOLHA = [mat_flat(f"eb_folha_{i}", c, rough=0.85) for i, c in enumerate([(0.13, 0.3, 0.09), (0.18, 0.36, 0.1), (0.1, 0.24, 0.08)])]
M_TRONCO = mat_flat("eb_tronco", (0.24, 0.16, 0.1), rough=0.9)


ESC_UV = {"eb_pedra": 2.3, "eb_talha": 1.8, "eb_muro": 1.6}


def cx(name, mn, mx, mat, bev=0.06, uv=6.0, c=None):
    o = box(name, mn, mx, mat, c or C, bev=0, seg=2)
    uv_caixa(o, uv * ESC_UV.get(mat.name, 1.0))
    if bev:
        bevel(o, bev, 2)
    return o


def arco_pts(x0, x1, zs, n=10, alt=1.0):
    """Curva de arco ogival (equilátero x alt) de (x0, zs) a (x1, zs): lista de (x, z)."""
    w = x1 - x0
    pts = []
    for i in range(n + 1):                       # metade esquerda: centro em x1
        t = math.radians(180 - 60 * i / n)
        pts.append((x1 + w * math.cos(t), zs + w * math.sin(t) * alt))
    for i in range(1, n + 1):                    # metade direita: centro em x0
        t = math.radians(60 - 60 * i / n)
        pts.append((x0 + w * math.cos(t), zs + w * math.sin(t) * alt))
    return pts


def arco_z(x, x0, x1, zs, alt=1.0):
    w = x1 - x0; xm = (x0 + x1) / 2
    cxc = x1 if x <= xm else x0
    return zs + math.sqrt(max(0.0, w * w - (x - cxc) ** 2)) * alt


def prisma(name, pts, y0, y1, mat, uv=6.0, c=None):
    """Polígono (x, z) extrudado em y (y0..y1)."""
    o = poly_prism(name, pts, y0, y1, mat, c or C, axis="Y")
    uv_caixa(o, uv * ESC_UV.get(mat.name, 1.0))
    return o


def colocar(objs, loc, rz):
    for o in objs:
        o.location = loc; o.rotation_euler = (0, 0, rz)
    return objs


# ---------- galeria com arcadas ----------
SPR, TOPO, ESP = 8.6, 16.6, 1.6         # nascimento dos arcos, topo da arcada, espessura
PROF = 9.0                              # profundidade da galeria
Z_PAR = 22.0                            # topo da parede externa


def galeria(pref, e0, e1, a0, a1, portao=False):
    """Galeria em coordenadas locais: arcada ao longo de X em y 0..ESP (pátio em -Y), parede externa em y = PROF."""
    ob = []
    n = max(1, round((a1 - a0) / 7.2))
    if portao and n % 2 == 0:
        n += 1
    bw = (a1 - a0) / n; pw = 1.5
    # pilares (cada um com base e capitel)
    for i in range(n + 1):
        x = a0 + i * bw
        ob.append(cx(f"{pref}_pilar_{i}", (x - pw / 2, 0, 0), (x + pw / 2, ESP, SPR), M_TALHA, 0.05, 4))
        ob.append(cx(f"{pref}_pilar_{i}_base", (x - pw / 2 - 0.25, -0.25, 0), (x + pw / 2 + 0.25, ESP + 0.25, 1.0), M_TALHA, 0.08, 4))
        ob.append(cx(f"{pref}_pilar_{i}_cap", (x - pw / 2 - 0.3, -0.3, SPR - 0.6), (x + pw / 2 + 0.3, ESP + 0.3, SPR), M_TALHA, 0.08, 4))
        # contraforte do lado do pátio
        ob.append(cx(f"{pref}_contraf_{i}", (x - 0.55, -1.3, 0), (x + 0.55, 0, SPR + 3.5), M_PEDRA, 0.06, 5))
        ob.append(prisma(f"{pref}_contraf_{i}_topo", [(x - 0.55, SPR + 3.5), (x + 0.55, SPR + 3.5), (x + 0.55, SPR + 5.2)], -1.3, 0, M_TALHA, 4))
    # vãos: arco + rendilhado
    for i in range(n):
        x0 = a0 + i * bw + pw / 2; x1 = a0 + (i + 1) * bw - pw / 2; xm = (x0 + x1) / 2
        alt = min(1.0, (TOPO - 1.2 - SPR) / ((x1 - x0) * 0.866))
        ap = arco_pts(x0, x1, SPR, 10, alt)
        ob.append(prisma(f"{pref}_timpano_{i}", [(x0, SPR)] + ap[1:-1] + [(x1, SPR), (x1, TOPO), (x0, TOPO)], 0, ESP, M_TALHA, 5))
        if portao and i == n // 2:
            continue
        # rendilhado: mainel central + dois arquinhos, preenchendo até o arco grande
        zs2 = SPR - 0.2
        sub_l = arco_pts(x0, xm - 0.2, zs2, 6, 0.9)
        sub_r = arco_pts(xm + 0.2, x1, zs2, 6, 0.9)
        topo = [(x, arco_z(x, x0, x1, SPR, alt) - 0.02) for x in [x1 - (x1 - x0) * k / 16 for k in range(17)]]
        poly = [(x0, zs2)] + sub_l[1:] + [(xm + 0.2, zs2)] + sub_r[1:-1] + [(x1, zs2)] + topo[1:-1]
        ob.append(prisma(f"{pref}_rendilhado_{i}", poly, 0.55, 1.05, M_TALHA, 4))
        ob.append(cx(f"{pref}_mainel_{i}", (xm - 0.2, 0.55, 1.0), (xm + 0.2, 1.05, zs2 + 0.05), M_TALHA, 0.03, 4))
        ob.append(cyl(f"{pref}_oculo_{i}", xm, 0.5, SPR + (x1 - x0) * 0.42 * alt, SPR + (x1 - x0) * 0.42 * alt + 0.01, 0.01, None, M_TALHA, C, seg=4))
        bpy.data.objects.remove(ob.pop(), do_unlink=True)
    # paredes cheias nas pontas (cantos)
    if a0 > e0:
        ob.append(cx(f"{pref}_canto0", (e0, 0, 0), (a0 - pw / 2, ESP, TOPO), M_PEDRA, 0.05, 6))
    if a1 < e1:
        ob.append(cx(f"{pref}_canto1", (a1 + pw / 2, 0, 0), (e1, ESP, TOPO), M_PEDRA, 0.05, 6))
    # cornija e parapeito sobre a arcada
    ob.append(cx(f"{pref}_cornija", (e0, -0.45, TOPO), (e1, ESP + 0.3, TOPO + 0.7), M_TALHA, 0.12, 4))
    ob.append(cx(f"{pref}_parapeito", (e0, -0.1, TOPO + 0.7), (e1, 0.6, TOPO + 1.7), M_TALHA, 0.08, 4))
    # piso da galeria (um degrau acima do pátio), teto de madeira com vigas
    ob.append(cx(f"{pref}_piso", (e0, ESP, 0), (e1, PROF, 0.35), M_LAJE, 0.0, 6))
    ob.append(cx(f"{pref}_teto", (e0, ESP, TOPO - 0.3), (e1, PROF, TOPO), M_MADEIRA, 0.0, 8))
    nb = int((e1 - e0) / 3.6)
    ob.append(boxes(f"{pref}_vigas", [((e0 + (k + 0.5) * (e1 - e0) / nb - 0.3, ESP, TOPO - 1.1), (e0 + (k + 0.5) * (e1 - e0) / nb + 0.3, PROF, TOPO - 0.3)) for k in range(nb)], M_MADEIRA, C))
    uv_caixa(ob[-1], 6)
    # parede externa com janelas ogivais e porta do portão
    yE = PROF
    if portao:
        gx0 = a0 + (n // 2) * bw + pw / 2; gx1 = a0 + (n // 2 + 1) * bw - pw / 2
        ob.append(cx(f"{pref}_externa_e", (e0, yE, 0), (gx0, yE + 2.2, Z_PAR), M_PEDRA, 0.05, 7))
        ob.append(cx(f"{pref}_externa_d", (gx1, yE, 0), (e1, yE + 2.2, Z_PAR), M_PEDRA, 0.05, 7))
        ap = arco_pts(gx0, gx1, SPR, 10, 0.95)
        ob.append(prisma(f"{pref}_externa_arco", [(gx0, SPR)] + ap[1:-1] + [(gx1, SPR), (gx1, Z_PAR), (gx0, Z_PAR)], yE, yE + 2.2, M_PEDRA, 7))
        ob.append(prisma(f"{pref}_moldura_portao", [(gx0 - 0.9, 0), (gx0, 0), (gx0, SPR)] + ap[1:-1] + [(gx1, SPR), (gx1, 0), (gx1 + 0.9, 0),
                         (gx1 + 0.9, SPR)] + [(x, z + 0.9) for x, z in arco_pts(gx0 - 0.9, gx1 + 0.9, SPR, 12, 0.95)[1:-1][::-1]] + [(gx0 - 0.9, SPR)],
                         yE + 2.2, yE + 2.8, M_TALHA, 4))
        hw = (gx1 - gx0) / 2
        for lado, (xa, xb) in (("e", (gx0, gx0 + hw)), ("d", (gx0 + hw, gx1))):
            f = cx(f"portao_folha_{lado}", (xa + 0.05, yE + 0.7, 0.05), (xb - 0.05, yE + 1.3, SPR + 2.2), M_MADEIRA, 0.05, 4)
            ob.append(f)
            for zz in (2.0, SPR - 0.5):
                ob.append(cx(f"portao_folha_{lado}_ferro_{int(zz)}", (xa + 0.3, yE + 0.6, zz), (xb - 0.3, yE + 0.7, zz + 0.45), M_FERRO, 0.0, 3))
        ob.append(prisma(f"{pref}_timpano_portao", [(gx0, SPR + 2.2)] + [(x, min(z, 99)) for x, z in ap if z >= SPR + 2.2][1:-1] + [(gx1, SPR + 2.2)], yE + 0.8, yE + 1.2, M_MADEIRA, 4))
    else:
        ob.append(cx(f"{pref}_externa", (e0, yE, 0), (e1, yE + 2.2, Z_PAR), M_PEDRA, 0.05, 7))
    nj = int((e1 - e0) / 9)
    for k in range(nj):
        xm = e0 + (k + 0.5) * (e1 - e0) / nj
        if portao and abs(xm - (a0 + a1) / 2) < 7:
            continue
        ap = arco_pts(xm - 1.3, xm + 1.3, 11, 6, 1.0)
        ob.append(prisma(f"{pref}_janela_{k}", [(xm - 1.3, 5)] + ap + [(xm + 1.3, 5)], yE + 2.2, yE + 2.35, M_VIDRO, 3))
        ob.append(prisma(f"{pref}_janela_{k}_mold", [(xm - 1.8, 4.5), (xm + 1.8, 4.5), (xm + 1.8, 11)] + [(x, z + 0.5) for x, z in arco_pts(xm - 1.8, xm + 1.8, 11, 6, 1.0)][::-1][1:-1] + [(xm - 1.8, 11)], yE + 2.2, yE + 2.3, M_TALHA, 3))
        bpy.data.objects.remove(ob.pop(), do_unlink=True)
        ob.append(cx(f"{pref}_janela_{k}_peitoril", (xm - 1.8, yE + 2.2, 4.4), (xm + 1.8, yE + 2.8, 5.0), M_TALHA, 0.06, 3))
    ob.append(cx(f"{pref}_externa_coroa", (e0, yE - 0.3, Z_PAR), (e1, yE + 2.6, Z_PAR + 0.8), M_TALHA, 0.1, 4))
    # telhado de uma água (desce para o pátio)
    tl = poly_prism(f"{pref}_telhado", [(-0.9, TOPO + 1.4), (yE + 0.4, Z_PAR + 0.2), (yE + 0.4, Z_PAR + 0.75), (-0.9, TOPO + 1.95)], e0, e1, M_ARDOSIA, C, axis="X")
    uv_caixa(tl, 7); ob.append(tl)
    return ob


# pátio: x -32..32, y -28..30. Galerias: leste/oeste (y -37..30), sul (x -41..41, arcada em -32..32, portão no meio)
colocar(galeria("gal_sul", -41, 41, -32, 32, portao=True), (0, -28, 0), math.pi)
colocar(galeria("gal_leste", -30, 37, -30, 28), (32, 0, 0), -math.pi / 2)
colocar(galeria("gal_oeste", -37, 30, -28, 30), (-32, 0, 0), math.pi / 2)
for sx in (-1, 1):   # torres de canto do claustro (sudeste/sudoeste)
    x = sx * 41
    o = cyl(f"torre_canto_{'d' if sx > 0 else 'e'}", x, -37, 0, 30, 4.6, 4.6, M_PEDRA, C, seg=28); uv_caixa(o, 6)
    o = cyl(f"torre_canto_{'d' if sx > 0 else 'e'}_cinta", x, -37, 28.5, 31, 5.3, 5.3, M_TALHA, C, seg=28); uv_caixa(o, 4)
    o = cyl(f"torre_canto_{'d' if sx > 0 else 'e'}_teto", x, -37, 31, 45, 5.8, 0.15, M_ARDOSIA, C, seg=28); uv_caixa(o, 6)

# ---------- pátio ----------
o = cx("patio_calcada", (-32, -28, -0.3), (32, 30, 0.0), M_CALCADA, 0.0, 9)
o = cx("patio_meiofio", (-32, -28, -0.3), (32, 30, 0.05), M_TALHA, 0.0, 4); bpy.data.objects.remove(o, do_unlink=True)
# faixa de lajes em cruz até o chafariz
for nome_, mn, mx in (("patio_caminho_ns", (-3, -28, 0), (3, 30, 0.06)), ("patio_caminho_lo", (-32, -3, 0), (32, 3, 0.06))):
    cx(nome_, mn, mx, M_LAJE, 0.0, 6)

# chafariz de dois níveis (centro)
def anel(name, r_out, r_in, z0, z1, mat, seg=8, rot=math.pi / 8):
    bm = bmesh.new()
    def ring(r, z): return [bm.verts.new((r * math.cos(rot + math.tau * i / seg), r * math.sin(rot + math.tau * i / seg), z)) for i in range(seg)]
    oa, ob_, ia, ib = ring(r_out, z0), ring(r_out, z1), ring(r_in, z0), ring(r_in, z1)
    for i in range(seg):
        j = (i + 1) % seg
        bm.faces.new((oa[i], oa[j], ob_[j], ob_[i])); bm.faces.new((ia[j], ia[i], ib[i], ib[j]))
        bm.faces.new((ob_[i], ob_[j], ib[j], ib[i])); bm.faces.new((oa[j], oa[i], ia[i], ia[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm, mat, C); uv_caixa(o, 4); bevel(o, 0.08, 2)
    return o

anel("chafariz_borda", 7.2, 6.2, 0, 1.9, M_TALHA)
anel("chafariz_degrau", 8.2, 7.1, 0, 0.4, M_TALHA)
o = cyl("chafariz_fundo", 0, 0, 0, 0.6, 6.3, 6.3, M_LAJE, C, seg=8); uv_caixa(o, 6)
cyl("chafariz_agua", 0, 0, 1.25, 1.35, 6.25, 6.25, M_AGUA, C, seg=8)
o = cyl("chafariz_coluna", 0, 0, 0, 5.6, 1.1, 0.8, M_TALHA, C, seg=8); uv_caixa(o, 3)
o = cyl("chafariz_taca", 0, 0, 5.2, 6.4, 1.0, 3.2, M_TALHA, C, seg=16); uv_caixa(o, 3)
cyl("chafariz_agua_taca", 0, 0, 6.3, 6.35, 3.0, 3.0, M_AGUA, C, seg=16)
o = cyl("chafariz_pinaculo", 0, 0, 6.3, 8.6, 0.45, 0.25, M_TALHA, C, seg=8); uv_caixa(o, 2)
sphere("chafariz_esfera", (0, 0, 8.9), 0.55, M_OURO, C, sub=2)

# bancos de pedra e lanternas
for i, (bx, by, rz) in enumerate([(-16, 8, 0), (16, 8, 0), (-16, -10, 0), (16, -10, 0), (-9, 18, math.pi / 2), (9, 18, math.pi / 2)]):
    objs = [cx(f"banco_{i}", (-3.2, -0.8, 1.3), (3.2, 0.8, 1.9), M_TALHA, 0.08, 3),
            cx(f"banco_{i}_pe0", (-2.6, -0.6, 0), (-1.8, 0.6, 1.3), M_TALHA, 0.05, 3),
            cx(f"banco_{i}_pe1", (1.8, -0.6, 0), (2.6, 0.6, 1.3), M_TALHA, 0.05, 3)]
    colocar(objs, (bx, by, 0), rz)
for i, (lx, ly) in enumerate([(-24, -20), (24, -20), (-24, 22), (24, 22)]):
    o = cyl(f"lanterna_{i}_poste", lx, ly, 0, 9.5, 0.28, 0.22, M_FERRO, C, seg=10)
    cyl(f"lanterna_{i}_base", lx, ly, 0, 0.9, 0.8, 0.6, M_TALHA, C, seg=8)
    cx(f"lanterna_{i}_caixa", (lx - 0.7, ly - 0.7, 9.5), (lx + 0.7, ly + 0.7, 11.3), M_LANTERNA, 0.05, 2)
    cyl(f"lanterna_{i}_teto", lx, ly, 11.3, 12.5, 1.05, 0.08, M_FERRO, C, seg=4)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        cx(f"lanterna_{i}_haste{k}", (lx + 0.72 * math.cos(a) - 0.08, ly + 0.72 * math.sin(a) - 0.08, 9.4), (lx + 0.72 * math.cos(a) + 0.08, ly + 0.72 * math.sin(a) + 0.08, 11.35), M_FERRO, 0.0, 2)

# canteiros de pedra com arbustos nos cantos do pátio e trepadeiras ao pé das arcadas
def arbusto(name, x, y, z, r, k=0):
    o = bola(name, (x, y, z), r, M_FOLHA[k % 3], C, escala=(1, 1, 0.8), sub=3, amp=0.22, freq=1.4, seed=rnd.random() * 50)
    return o

for i, (px, py) in enumerate([(-27, -23), (27, -23), (-27, 25), (27, 25)]):
    anel(f"canteiro_{i}", 3.6, 3.0, 0, 1.4, M_TALHA, seg=12, rot=0)
    cyl(f"canteiro_{i}_terra", px, py, 0, 1.2, 3.05, 3.05, M_ESCURO, C, seg=12)
    bpy.data.objects[f"canteiro_{i}"].location = (px, py, 0)
    for k in range(3):
        arbusto(f"canteiro_{i}_arbusto{k}", px + rnd.uniform(-1.2, 1.2), py + rnd.uniform(-1.2, 1.2), 2.4 + k * 0.4, rnd.uniform(1.6, 2.2), k)
for k in range(16):
    lado = k % 4
    t = rnd.uniform(-22, 22)
    x, y = [(t, 28.6), (-30.4, t), (30.4, t), (t * 1.2, -26.6)][lado] if lado != 0 else (t, -26.6)
    arbusto(f"trepadeira_{k}", x, y, 0.6, rnd.uniform(0.9, 1.5), k)

# ---------- salão principal (norte) ----------
YF, YFI, HZ, GZ = 30.0, 33.0, 44.0, 60.0     # frente, fundo da parede da frente, altura, cumeeira
XH = 24.0
o = cx("salao_frente_e", (-XH, YF, 0), (-10, YFI, HZ), M_PEDRA, 0.05, 7)
o = cx("salao_frente_d", (10, YF, 0), (XH, YFI, HZ), M_PEDRA, 0.05, 7)
# portal com três arcos escalonados
PZ = 12.0
for k, (hw, y0, y1) in enumerate([(9.0, YF - 0.6, YF + 0.4), (7.6, YF + 0.4, YF + 1.4), (6.2, YF + 1.4, YFI)]):
    ap = arco_pts(-hw, hw, PZ, 14, 1.0 if k < 2 else 0.95)
    mat = M_TALHA if k < 2 else M_PEDRA
    prisma(f"portal_arco_{k}", [(-10, 0), (-hw, 0), (-hw, PZ)] + ap[1:-1] + [(hw, PZ), (hw, 0), (10, 0), (10, HZ), (-10, HZ)], y0, y1, mat, 5 if k < 2 else 7)
# portas do salão (articuláveis) e tímpano de madeira
for lado, (xa, xb) in (("e", (-6.2, 0)), ("d", (0, 6.2))):
    cx(f"portal_folha_{lado}", (xa + 0.05, YFI - 0.2, 0.05), (xb - 0.05, YFI + 0.4, PZ), M_MADEIRA, 0.05, 4)
    for zz in (2.5, 6.5, 10.0):
        cx(f"portal_folha_{lado}_ferro_{int(zz)}", (xa + 0.4, YFI - 0.3, zz), (xb - 0.4, YFI - 0.2, zz + 0.5), M_FERRO, 0.0, 3)
ap = arco_pts(-6.2, 6.2, PZ, 14, 0.95)
prisma("portal_timpano", [(-6.2, PZ)] + ap[1:-1] + [(6.2, PZ)], YFI - 0.1, YFI + 0.3, M_MADEIRA, 4)
cx("portal_degraus_0", (-12, YF - 4.5, 0), (12, YF, 0.45), M_LAJE, 0.06, 6)
cx("portal_degraus_1", (-11, YF - 3.0, 0), (11, YF, 0.9), M_LAJE, 0.06, 6)
cx("portal_degraus_2", (-10, YF - 1.5, 0), (10, YF, 1.35), M_LAJE, 0.06, 6)
# placa sobre o portal
cx("placa_escola", (-7.5, YF - 0.9, 23.2), (7.5, YF - 0.6, 25.6), M_TALHA, 0.08, 3)
f = serif_font()
text_obj("placa_escola_texto", "ESCOLA DE MAGIA", 1.45, (0, YF - 0.95, 24.4), (math.pi / 2, 0, 0), M_OURO, C, font=f, extrude=0.06)
# rosácea
RZ = 32.5
anel("rosacea_aro", 6.4, 5.2, 0, 1.2, M_TALHA, seg=32, rot=0)
bpy.data.objects["rosacea_aro"].rotation_euler = (math.pi / 2, 0, 0); bpy.data.objects["rosacea_aro"].location = (0, YF - 0.65, RZ)
o = cyl("rosacea_vitral", 0, 0, -0.06, 0.06, 5.25, 5.25, M_ROSA, C, seg=32); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, YF - 0.75, RZ)
for k in range(8):
    a = k * math.pi / 8
    o = cx(f"rosacea_raio_{k}", (-5.3, -0.25, -0.22), (5.3, 0.25, 0.22), M_TALHA, 0.0, 2)
    o.rotation_euler = (0, a, 0); o.location = (0, YF - 1.05, RZ)
o = cyl("rosacea_miolo", 0, 0, -0.4, 0.4, 1.3, 1.3, M_TALHA, C, seg=16); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, YF - 1.2, RZ)
# janelas altas laterais na fachada
for sx in (-1, 1):
    xm = sx * 17
    ap = arco_pts(xm - 1.8, xm + 1.8, 23.5, 8, 1.0)
    prisma(f"salao_janela_frente_{'d' if sx > 0 else 'e'}", [(xm - 1.8, 12)] + ap + [(xm + 1.8, 12)], YF - 0.15, YF, M_VIDRO, 3)
    cx(f"salao_janela_frente_{'d' if sx > 0 else 'e'}_mainel", (xm - 0.18, YF - 0.3, 12), (xm + 0.18, YF - 0.1, 26.3), M_TALHA, 0.0, 3)
    cx(f"salao_janela_frente_{'d' if sx > 0 else 'e'}_peitoril", (xm - 2.3, YF - 0.8, 11.4), (xm + 2.3, YF, 12.0), M_TALHA, 0.05, 3)
# frontão e telhado de duas águas ao longo de Y
prisma("salao_frontao", [(-XH, HZ), (XH, HZ), (0, GZ)], YF, YFI, M_PEDRA, 7)
cx("salao_cornija", (-XH - 0.5, YF - 0.6, HZ - 0.4), (XH + 0.5, YFI, HZ + 0.6), M_TALHA, 0.12, 4)
for sx in (-1, 1):
    prisma(f"salao_frontao_beiral_{'d' if sx > 0 else 'e'}", [(0, GZ + 0.2), (0, GZ + 1.4), (sx * (XH + 1.2), HZ + 0.4), (sx * (XH + 1.2), HZ - 0.8)] if sx > 0 else
           [(0, GZ + 1.4), (0, GZ + 0.2), (sx * (XH + 1.2), HZ - 0.8), (sx * (XH + 1.2), HZ + 0.4)], YF - 0.7, YF + 0.3, M_TALHA, 4)
o = cyl("salao_cruz_topo", 0, YF, GZ + 1, GZ + 4.5, 0.5, 0.2, M_TALHA, C, seg=8); uv_caixa(o, 2)
sphere("salao_esfera_topo", (0, YF, GZ + 5), 0.7, M_OURO, C, sub=2)
YB = 92.0
cx("salao_lado_e", (-XH, YFI, 0), (-XH + 2.4, YB, HZ), M_PEDRA, 0.05, 7)
cx("salao_lado_d", (XH - 2.4, YFI, 0), (XH, YB, HZ), M_PEDRA, 0.05, 7)
cx("salao_fundo", (-XH, YB - 2.4, 0), (XH, YB, HZ), M_PEDRA, 0.05, 7)
prisma("salao_frontao_fundo", [(-XH, HZ), (XH, HZ), (0, GZ)], YB - 2.4, YB, M_PEDRA, 7)
for sx in (-1, 1):
    o = poly_prism(f"salao_telhado_{'d' if sx > 0 else 'e'}", [(sx * (XH + 1.5), HZ - 1.0), (0, GZ + 0.3), (0, GZ + 1.1), (sx * (XH + 1.5), HZ - 0.2)],
                   YFI - 0.6, YB + 1.0, M_ARDOSIA, C, axis="Y")
    uv_caixa(o, 8)
    for k in range(5):     # janelas laterais altas + contrafortes
        y = YFI + 8 + k * 11
        ap = arco_pts(y - 1.8, y + 1.8, 30, 8, 1.0)
        o = poly_prism(f"salao_janela_lado_{'d' if sx > 0 else 'e'}_{k}", [(y - 1.8, 14)] + ap + [(y + 1.8, 14)], sx * XH, sx * (XH + 0.15), M_VIDRO, C, axis="X")
        cx(f"salao_contraf_{'d' if sx > 0 else 'e'}_{k}", (min(sx * XH, sx * (XH + 3.2)), y + 4.2, 0), (max(sx * XH, sx * (XH + 3.2)), y + 6.0, 34), M_PEDRA, 0.06, 6)
# contrafortes da fachada com pináculos
for i, x in enumerate((-22.6, -11.4, 11.4, 22.6)):
    h = 50 if abs(x) > 20 else 47
    cx(f"fachada_contraf_{i}", (x - 1.4, YF - 3.4, 0), (x + 1.4, YF, h - 6), M_PEDRA, 0.06, 6)
    cx(f"fachada_contraf_{i}_degrau", (x - 1.4, YF - 4.4, 0), (x + 1.4, YF - 3.4, 16), M_PEDRA, 0.06, 6)
    prisma(f"fachada_contraf_{i}_rampa", [(x - 1.4, 16), (x + 1.4, 16), (x + 1.4, 18)], YF - 4.4, YF - 3.4, M_TALHA, 3)
    cx(f"fachada_pinaculo_{i}_base", (x - 1.6, YF - 3.6, h - 6), (x + 1.6, YF + 0.2, h - 4.8), M_TALHA, 0.08, 3)
    o = cyl(f"fachada_pinaculo_{i}", x, YF - 1.7, h - 4.8, h + 3.5, 1.35, 0.1, M_TALHA, C, seg=4); uv_caixa(o, 3)
# estandartes roxos com estrela dourada
def estrela(name, cxp, y, cz, r, mat):
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.42
        pts.append((cxp + rr * math.cos(a), cz + rr * math.sin(a)))
    return poly_prism(name, pts, y, y + 0.12, mat, C, axis="Y")

for i, x in enumerate((-17, 17)):
    cx(f"estandarte_{i}_haste", (x - 3.0, YF - 2.0, 43.0), (x + 3.0, YF - 1.6, 43.4), M_FERRO, 0.0, 2)
    prisma(f"estandarte_{i}", [(x - 2.7, 43.0), (x + 2.7, 43.0), (x + 2.7, 33.4), (x, 31.8), (x - 2.7, 33.4)], YF - 1.9, YF - 1.7, M_ESTANDARTE, 4)
    prisma(f"estandarte_{i}_borda", [(x - 2.9, 43.0), (x + 2.9, 43.0), (x + 2.9, 33.3), (x, 31.5), (x - 2.9, 33.3)], YF - 1.75, YF - 1.68, M_OURO, 4)
    estrela(f"estandarte_{i}_estrela", x, YF - 2.05, 38.0, 1.7, M_OURO)

# ---------- torre alta (de onde o vilão desce) e torre redonda ----------
TX, TY, TS = 34.0, 64.0, 8.0
cx("torre_alta", (TX - TS, TY - TS, 0), (TX + TS, TY + TS, 78), M_PEDRA, 0.06, 8)
for k, z in enumerate((26, 52, 78)):
    cx(f"torre_alta_cinta_{k}", (TX - TS - 0.6, TY - TS - 0.6, z - 1.2), (TX + TS + 0.6, TY + TS + 0.6, z), M_TALHA, 0.1, 4)
for k in range(12):          # ameias
    for lado in range(4):
        if k % 2:
            continue
        t = -TS - 0.6 + (k + 0.5) * (2 * TS + 1.2) / 12
        w = (2 * TS + 1.2) / 24
        if lado == 0: mn, mx = (TX + t - w, TY - TS - 0.6, 78), (TX + t + w, TY - TS + 0.8, 81)
        elif lado == 1: mn, mx = (TX + t - w, TY + TS - 0.8, 78), (TX + t + w, TY + TS + 0.6, 81)
        elif lado == 2: mn, mx = (TX - TS - 0.6, TY + t - w, 78), (TX - TS + 0.8, TY + t + w, 81)
        else: mn, mx = (TX + TS - 0.8, TY + t - w, 78), (TX + TS + 0.6, TY + t + w, 81)
        cx(f"torre_alta_ameia_{lado}_{k}", mn, mx, M_TALHA, 0.05, 3)
o = cyl("torre_alta_agulha", TX, TY, 79, 122, 9.6, 0.2, M_ARDOSIA, C, seg=8); o.rotation_euler = (0, 0, 0); uv_caixa(o, 7)
for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    o = cyl(f"torre_alta_torrinha_{sx}_{sy}", TX + sx * (TS - 0.4), TY + sy * (TS - 0.4), 74, 84, 1.6, 1.6, M_PEDRA, C, seg=12); uv_caixa(o, 4)
    o = cyl(f"torre_alta_torrinha_{sx}_{sy}_teto", TX + sx * (TS - 0.4), TY + sy * (TS - 0.4), 84, 92, 2.0, 0.08, M_ARDOSIA, C, seg=12); uv_caixa(o, 4)
cyl("torre_alta_esfera", TX, TY, 122, 126, 0.25, 0.25, M_OURO, C, seg=6)
for face, (y0, y1) in (("frente", (TY - TS - 0.15, TY - TS)),):
    for k, z in enumerate((30, 56)):
        ap = arco_pts(TX - 1.9, TX + 1.9, z + 7, 8, 1.0)
        prisma(f"torre_alta_janela_{k}", [(TX - 1.9, z)] + ap + [(TX + 1.9, z)], y0, y1, M_VIDRO if k == 0 else M_ESCURO, 3)
# sacada da torre (z 52) virada para o pátio
cx("torre_sacada_piso", (TX - 5, TY - TS - 4.2, 51.0), (TX + 5, TY - TS, 52.0), M_TALHA, 0.08, 3)
cx("torre_sacada_parapeito", (TX - 5, TY - TS - 4.2, 52.0), (TX + 5, TY - TS - 3.6, 54.6), M_TALHA, 0.06, 3)
for k in range(5):
    x = TX - 4 + k * 2
    o = poly_prism(f"torre_sacada_misula_{k}", [(TY - TS, 51.0), (TY - TS - 4.0, 51.0), (TY - TS, 47.5)], x - 0.4, x + 0.4, M_TALHA, C, axis="X"); uv_caixa(o, 3)
ap = arco_pts(TX - 2.2, TX + 2.2, 57.5, 8, 1.0)
prisma("torre_sacada_porta", [(TX - 2.2, 52)] + ap + [(TX + 2.2, 52)], TY - TS - 0.15, TY - TS, M_ESCURO, 3)
# torre redonda a oeste
o = cyl("torre_redonda", -44, 40, 0, 52, 7.5, 7.5, M_PEDRA, C, seg=36); uv_caixa(o, 7)
o = cyl("torre_redonda_cinta", -44, 40, 50.5, 53, 8.3, 8.3, M_TALHA, C, seg=36); uv_caixa(o, 4)
o = cyl("torre_redonda_teto", -44, 40, 53, 78, 8.8, 0.15, M_ARDOSIA, C, seg=36); uv_caixa(o, 7)
for k, (z, a) in enumerate(((18, -0.9), (32, -0.5), (44, -1.2))):
    x, y = -44 + 7.55 * math.cos(a), 40 + 7.55 * math.sin(a)
    o = cx(f"torre_redonda_janela_{k}", (-0.12, -1.1, z), (0.12, 1.1, z + 4.5), M_VIDRO, 0.0, 3); o.rotation_euler = (0, 0, a); o.location = (x, y, 0)
# ligação torre redonda / galeria oeste
cx("ala_oeste", (-50, 30, 0), (-41, 37, Z_PAR), M_PEDRA, 0.05, 7)
cx("ala_leste", (24, 30, 0), (41, 37, Z_PAR), M_PEDRA, 0.05, 7)
cx("ala_leste_coroa", (24, 29.7, Z_PAR), (41, 37.3, Z_PAR + 0.8), M_TALHA, 0.08, 4)
cx("ala_oeste_coroa", (-50, 29.7, Z_PAR), (-41, 37.3, Z_PAR + 0.8), M_TALHA, 0.08, 4)

# ---------- entorno: terraço, gramado, caminho, árvores, montanhas ----------
o = cx("terraco_base", (-56, -48, -9), (56, 100, -0.3), M_MURO, 0.0, 10)
o = plane("terreno", (-900, -900), (900, 900), -9.0, M_GRAMA, C); uv_caixa(o, 14)
o = cx("gramado_terraco", (-56, -48, -0.32), (56, 100, -0.05), M_GRAMA, 0.0, 9)
cx("caminho_portao", (-5.5, -48, -0.04), (5.5, -37, 0.06), M_CALCADA, 0.0, 9)
# rampa de lajes descendo do terraço
o = poly_prism("rampa_portao", [(-48, -0.05), (-90, -9.0), (-90, -9.3), (-48, -0.4)], -5.5, 5.5, M_CALCADA, C, axis="X"); uv_caixa(o, 9)
for sx in (-1, 1):
    o = poly_prism(f"rampa_mureta_{'d' if sx > 0 else 'e'}", [(-48, 1.2), (-90, -7.8), (-90, -9.3), (-48, -0.4)], sx * 5.5, sx * 6.6, M_MURO, C, axis="X"); uv_caixa(o, 6)

def arvore(name, x, y, z, h):
    cyl(name + "_tronco", x, y, z, z + h * 0.45, h * 0.06, h * 0.045, M_TRONCO, C, seg=8)
    for k in range(4):
        a = rnd.uniform(0, math.tau); d = h * 0.12 if k else 0
        bola(f"{name}_copa{k}", (x + d * math.cos(a), y + d * math.sin(a), z + h * (0.62 + 0.1 * k)), h * rnd.uniform(0.22, 0.3),
             M_FOLHA[rnd.randrange(3)], C, sub=2, amp=0.18, freq=1.5, seed=rnd.random() * 99)

for k in range(46):
    for _ in range(20):
        x, y = rnd.uniform(-260, 260), rnd.uniform(-260, 300)
        if not (-62 < x < 62 and -55 < y < 106) and not (-9 < x < 9 and y < -40):
            break
    arvore(f"arvore_{k}", x, y, -9.0, rnd.uniform(16, 30))
for k in range(18):   # montanhas ao fundo (anel de 500-800)
    a = math.radians(-20 + k * (220 / 17))
    r = rnd.uniform(520, 760)
    x, y = r * math.cos(a), r * math.sin(a)
    h = rnd.uniform(160, 300)
    o = bola(f"montanha_{k}", (x, y, -9), 1.0, M_ROCHA, C, escala=(rnd.uniform(150, 230), rnd.uniform(120, 180), h), sub=4, amp=0.16, freq=1.2, seed=k * 3.1, achatar_base=0.0)
    uv_caixa(o, 60)

# ---------- câmeras ----------
def camera(name, loc, alvo, fov):
    cd = bpy.data.cameras.new(name); cd.angle = math.radians(fov); cd.sensor_fit = "VERTICAL"
    ob = bpy.data.objects.new(name, cd); CAM.objects.link(ob); ob.location = loc
    d = Vector(alvo) - Vector(loc); ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return ob

camera("cam_patio", (6, -22, 4.2), (0, 30, 18), 64)
camera("cam_aereo_escola", (120, -190, 120), (0, 25, 10), 48)
camera("cam_arcada", (-8, -6, 3.2), (32, -14, 9), 62)
camera("cam_patio_aberto", (-24, -24, 3.0), (6, 26, 16), 70)
camera("cam_galeria", (-36.5, -20, 4.0), (-34, 24, 6), 62)
camera("cam_torre", (8, -6, 3.5), (TX, TY - TS, 60), 60)
camera("cam_portao_fora", (6, -78, 6), (0, -37, 12), 58)

sc = bpy.context.scene
sc.camera = bpy.data.objects["cam_patio"]
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
