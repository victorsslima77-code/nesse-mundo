"""VELHA PEDREIRA: pedreira de pedra cinza com veios brancos (a mesma das estátuas) cortada em degraus na encosta.
Paredes de corte em blocos com linhas de serra, três bancadas, rocha bruta e mato no alto; no chão, blocos já
cortados, duas ESTÁTUAS INACABADAS saindo do bloco (a prova do segredo), guindaste de madeira com roldana e um bloco
pendurado, andaime com rampa de tábuas, bancada com ferramentas (picareta, marreta, maço, cinzéis, balde), carrinho de
mão com entulho, montes de lascas e uma cancela com corrente e placa (face 'placa_pedreira_face' para o texto).
Origem no centro do piso, paredes para +Y (encosta), entrada para -Y. Piso 90 x 70; paredes até ~32.
Uso: blender -b --factory-startup --python scripts/rascunho/velha_pedreira.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector, Matrix, Euler, noise
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "velha_pedreira"
NOME_COLECAO = "CENARIO_VELHA_PEDREIRA"
CATALOGO = "Cenarios"
DESCRICAO = ("Velha pedreira de pedra cinza com veios brancos: paredes de corte em bancadas, blocos cortados, duas estátuas "
             "inacabadas, guindaste de madeira, andaime, ferramentas, carrinho de mão e cancela com placa. 90 x 70.")
TAGS = ("cenario", "pedreira", "pedra", "estatua", "medieval", "ferramentas")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
CAMS = coll("CAM_VELHA_PEDREIRA")
rnd = random.Random(8)

M_CORTE = mat_foto("vp_corte", "marble_rock_01", rough=0.8, tint=(0.66, 0.67, 0.68), normal=1.1)      # face serrada (mesma pedra das estátuas)
M_PAREDE = mat_foto("vp_parede", "quarry_wall", rough=0.9, tint=(0.75, 0.75, 0.76), normal=1.3)        # face bruta de pedreira
M_BRUTA = mat_foto("vp_rocha", "rock_face_03", rough=0.9, tint=(0.78, 0.77, 0.76), normal=1.2)
M_PISO = mat_foto("vp_piso", "rocky_terrain_02", rough=0.95, tint=(0.82, 0.8, 0.78), normal=1.0)
M_PO = mat_foto("vp_po", "gravel_road", rough=0.95, tint=(0.9, 0.9, 0.9), normal=0.8)
M_MATO = mat_foto("vp_mato", "sparse_grass", rough=0.9, tint=(0.85, 0.9, 0.7), normal=0.6)
M_MAD = mat_foto("vp_madeira", "medieval_wood", rough=0.8, tint=(0.6, 0.48, 0.36))
M_TABUA = mat_foto("vp_tabua", "wood_planks", rough=0.8, tint=(0.75, 0.62, 0.48))
M_FERRO = mat_flat("vp_ferro", (0.07, 0.07, 0.075), rough=0.4, metal=0.85)
M_FERRO_GASTO = mat_flat("vp_ferro_gasto", (0.28, 0.2, 0.15), rough=0.7, metal=0.4)
M_CORDA = mat_flat("vp_corda", (0.62, 0.5, 0.32), rough=0.9)
M_LONA = mat_flat("vp_lona", (0.62, 0.55, 0.42), rough=0.95)
M_PLACA = mat_flat("placa_pedreira_face", (0.85, 0.75, 0.55), rough=0.8)
M_SEBE = mat_flat("vp_arbusto", (0.16, 0.32, 0.08), rough=0.85)

BANC = [(22.0, 0.0, 11.0), (30.0, 11.0, 21.0), (38.0, 21.0, 32.0)]   # (y da face, z base, z topo)



def tubo(name, pts, r, mat, c=None, seg=10):
    """Tubo de malha (não curva) passando pelos pontos: exporta para glTF e junta com as outras peças."""
    bm = bmesh.new()
    P = [Vector(p) for p in pts]
    aneis = []
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        a = d.orthogonal().normalized(); b = d.cross(a)
        aneis.append([bm.verts.new(p + (a * math.cos(t) + b * math.sin(t)) * r) for t in [math.tau * k / seg for k in range(seg)]])
    for A, B in zip(aneis, aneis[1:]):
        for k in range(seg):
            bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
    bm.faces.new(list(reversed(aneis[0]))); bm.faces.new(aneis[-1])
    o = mesh_obj(name, bm, mat, c or C, smooth=True)
    uv_caixa(o, 2)
    return o


def cx(name, mn, mx, mat, bev=0.06, uv=4.0):
    o = box(name, mn, mx, mat, C, bev=bev, seg=2)
    uv_caixa(o, uv)
    return o


def juntar(objs, nome):
    objs = [o for o in objs if o]
    for o in objs:
        for md in list(o.modifiers):
            with bpy.context.temp_override(object=o, active_object=o):
                bpy.ops.object.modifier_apply(modifier=md.name)
    return join(objs, nome)


def parede_blocos(nome, x0, x1, yf, z0, z1, prof=10.0, eixo="y", sinal=1):
    """Parede de corte formada por blocos serrados (faces planas, linhas de serra entre eles, leve desalinhamento)."""
    specs = []
    z = z0
    while z < z1 - 0.5:
        hb = min(rnd.uniform(3.2, 4.6), z1 - z)
        x = x0 + rnd.uniform(-2, 0)
        while x < x1:
            wb = rnd.uniform(4.5, 8.0)
            d = rnd.uniform(-0.45, 0.35)
            a, b = max(x, x0), min(x + wb, x1)
            if b - a > 0.6:
                if eixo == "y":
                    specs.append(((a + 0.06, yf + d * sinal, z + 0.06), (b - 0.06, yf + sinal * prof, z + hb - 0.06)) if sinal > 0 else
                                 ((a + 0.06, yf - prof, z + 0.06), (b - 0.06, yf + d, z + hb - 0.06)))
                else:
                    specs.append(((yf + d * sinal, a + 0.06, z + 0.06), (yf + sinal * prof, b - 0.06, z + hb - 0.06)) if sinal > 0 else
                                 ((yf - prof, a + 0.06, z + 0.06), (yf + d, b - 0.06, z + hb - 0.06)))
            x += wb
        z += hb
    specs = [((min(a[0], b[0]), min(a[1], b[1]), min(a[2], b[2])), (max(a[0], b[0]), max(a[1], b[1]), max(a[2], b[2]))) for a, b in specs]
    o = boxes(nome, specs, M_CORTE, C, bev=0.05)
    uv_caixa(o, 6)
    # rejunte escuro por trás (as linhas de serra mostram fundo escuro, não o céu)
    if eixo == "y":
        cx(nome + "_fundo", (x0, yf + 0.3, z0), (x1, yf + prof, z1), M_PAREDE, bev=0.0, uv=8)
    else:
        lo, hi = sorted((yf + 0.3 * sinal, yf + sinal * prof))
        cx(nome + "_fundo", (lo, x0, z0), (hi, x1, z1), M_PAREDE, bev=0.0, uv=8)
    return o


def piso():
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
    N = 60; vs = {}
    for i in range(N + 1):
        for j in range(N + 1):
            x = -60 + 120 * i / N; y = -50 + 100 * j / N
            z = 0.25 * noise.noise(Vector((x * 0.08, y * 0.08, 0)))
            if abs(x) > 44 or y < -38:          # fora da pedreira o terreno sobe um pouco (barranco de entulho)
                z += min(6, (max(abs(x) - 44, 0) + max(-38 - y, 0)) * 0.5)
            vs[i, j] = bm.verts.new((x, y, z))
    for i in range(N):
        for j in range(N):
            f = bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
            c_ = f.calc_center_median()
            f.material_index = 1 if (abs(c_.x) < 10 and c_.y < 10) or (abs(c_.x + 18) < 8 and abs(c_.y - 2) < 8) else 0
            for lp in f.loops:
                lp[uvl].uv = (lp.vert.co.x / 9, lp.vert.co.y / 9)
    return mesh_obj("piso_pedreira", bm, [M_PISO, M_PO], C, smooth=True)


def bancadas():
    for k, (yf, z0, z1) in enumerate(BANC):
        parede_blocos(f"corte_fundo_{k}", -42 + k * 3, 42 - k * 3, yf, z0, z1, prof=9.0)
        # piso da bancada de cima (pó e lascas)
        cx(f"bancada_{k}", (-44, yf, z1 - 0.3), (44, yf + 8.2, z1), M_PO, bev=0.0, uv=9)
    for s in (-1, 1):   # paredes laterais em degraus, voltadas para o centro
        for k, (yf, z0, z1) in enumerate(BANC):
            xf = s * (44 - k * 3)
            parede_blocos(f"corte_lado{'e' if s > 0 else 'd'}_{k}", -40 + k * 4, yf, xf, z0, z1, prof=10.0, eixo="x", sinal=s)
    # rocha bruta e mato no alto (onde ninguém cortou)
    for k in range(26):
        x = rnd.uniform(-60, 60); y = rnd.uniform(40, 62)
        o = bola(f"rocha_alto{k}", (x, y, 27 + rnd.uniform(-3, 0)), rnd.uniform(5, 9), M_PAREDE, C, escala=(1.4, 1.0, 0.7), sub=3, amp=0.25, seed=k)
        uv_caixa(o, 10)
    for s in (-1, 1):
        for k in range(10):
            y = rnd.uniform(-40, 40); x = s * rnd.uniform(54, 66)
            o = bola(f"rocha_lado{k}_{s}", (x, y, rnd.uniform(4, 14)), rnd.uniform(6, 11), M_PAREDE, C, escala=(1.0, 1.3, 1.1), sub=3, amp=0.25, seed=k + 40 * s)
            uv_caixa(o, 10)
    cx("mato_alto", (-70, 44, 29.5), (70, 80, 31.0), M_MATO, bev=0.0, uv=12)
    for k in range(40):
        x = rnd.uniform(-60, 60); y = rnd.uniform(44, 70)
        bola(f"arbusto_alto{k}", (x, y, 31), rnd.uniform(1.4, 2.6), M_SEBE, C, escala=(1.3, 1.1, 0.8), sub=2, amp=0.3, seed=k)


def blocos_cortados():
    pilhas = [(-28, 8, 3), (-24, -10, 2), (26, 4, 3), (30, -14, 1), (10, 14, 2), (-8, -22, 1)]
    for k, (x, y, n) in enumerate(pilhas):
        z = 0
        for j in range(n):
            w = rnd.uniform(4, 6.5); d = rnd.uniform(2.6, 3.6); h = rnd.uniform(2.2, 3.0)
            o = cx(f"bloco_{k}_{j}", (-w / 2, -d / 2, 0), (w / 2, d / 2, h), M_CORTE, bev=0.12, uv=5)
            o.location = (x + rnd.uniform(-0.4, 0.4), y + rnd.uniform(-0.4, 0.4), z)
            o.rotation_euler = (0, 0, rnd.uniform(-0.12, 0.12))
            z += h
    # lascas e montes de entulho
    for k in range(14):
        x = rnd.uniform(-38, 38); y = rnd.uniform(-30, 18)
        if abs(x) < 6 and y < 10:
            continue
        o = bola(f"entulho_{k}", (x, y, 0), rnd.uniform(1.2, 2.6), M_CORTE, C, escala=(1.5, 1.2, 0.5), sub=3, amp=0.4, freq=3.0, seed=k, achatar_base=0.0)
        uv_caixa(o, 4)
    bm = bmesh.new()
    for k in range(260):
        x = rnd.uniform(-40, 40); y = rnd.uniform(-34, 20); rr = rnd.uniform(0.15, 0.5)
        g2 = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rr)
        for v in g2["verts"]:
            v.co = Vector((v.co.x * 1.4 + x, v.co.y + y, v.co.z * 0.6 + rr * 0.3)) + v.co.normalized() * noise.noise(v.co * 5 + Vector((x, y, 0))) * rr * 0.3
    o = mesh_obj("lascas", bm, M_CORTE, C); uv_caixa(o, 2)


def estatua_inacabada(nome, x, y, rot, progresso):
    """Bloco de pedra com um avatar saindo dele: em cima já esculpido (cabeça, ombros), em baixo ainda bloco bruto."""
    P = []
    hb = 7.2 - progresso * 2.2
    P.append(cx(nome + "_bloco", (-2.1, -1.6, 0), (2.1, 1.6, hb), M_CORTE, bev=0.1, uv=4))
    # marcas de ponteiro/cinzel nas faces do bloco (sulcos diagonais)
    for k in range(18):
        z = rnd.uniform(0.6, hb - 0.4); xx = rnd.uniform(-1.8, 1.8)
        s_ = cx(nome + "_sulco", (-0.05, -1.68, -0.35), (0.05, -1.58, 0.35), M_PAREDE, bev=0.0, uv=1)
        s_.location = (xx, 0, z); s_.rotation_euler = (0, rnd.uniform(0.4, 0.8), 0); P.append(s_)
    zt = hb
    # tronco (meio desbastado) + braços colados + cabeça cilíndrica
    tr = cx(nome + "_tronco", (-1.0, -0.5, 0), (1.0, 0.5, 2.0), M_CORTE, bev=0.12, uv=3); tr.location.z = zt - 0.6; P.append(tr)
    for s in (-1, 1):
        b_ = cx(nome + "_braco", (-0.49, -0.49, 0), (0.49, 0.49, 1.6 + progresso * 0.4), M_CORTE, bev=0.12, uv=3)
        b_.location = (s * 1.49, 0, zt + 1.4 - (1.6 + progresso * 0.4)); P.append(b_)
    cab = cyl(nome + "_cabeca", 0, 0, zt + 1.42, zt + 1.42 + 1.24, 0.74, 0.74, M_CORTE, C, seg=32)
    bevel(cab, 0.2, 3, harden=False); uv_caixa(cab, 3); P.append(cab)
    if progresso > 0.5:   # nariz e sobrancelhas já marcados
        P.append(cx(nome + "_nariz", (-0.1, -0.86, zt + 1.8), (0.1, -0.7, zt + 2.05), M_CORTE, bev=0.03, uv=1))
        for s in (-1, 1):
            P.append(cx(nome + "_sobr", (s * 0.24 - 0.17, -0.8, zt + 2.2), (s * 0.24 + 0.17, -0.7, zt + 2.28), M_CORTE, bev=0.02, uv=1))
    # pó de pedra em volta
    P.append(bola(nome + "_po", (0, 0, 0), 3.2, M_PO, C, escala=(1.3, 1.1, 0.12), sub=3, amp=0.3, seed=hash(nome) % 50, achatar_base=0.0))
    o = juntar(P, nome)
    o.location = (x, y, 0); o.rotation_euler = (0, 0, rot)
    return o


def guindaste(x, y, rot):
    P = []
    P.append(cx("gui_base", (-3.5, -3.5, 0), (3.5, 3.5, 1.0), M_MAD, bev=0.08, uv=3))
    P.append(cyl("gui_mastro", 0, 0, 1.0, 21, 0.55, 0.45, M_MAD, C, seg=12)); uv_caixa(P[-1], 3)
    for a in (0.8, 2.9, 5.0):     # escoras
        tip = Vector((0, 0, 9)); base = Vector((4.2 * math.cos(a), 4.2 * math.sin(a), 0.5))
        P.append(tubo("gui_escora", [tuple(base), tuple(tip)], 0.28, M_MAD, C))
    # lança inclinada com roldana na ponta
    ponta = Vector((0, -14, 19))
    P.append(tubo("gui_lanca", [(0, 0, 5), tuple(ponta)], 0.38, M_MAD, C))
    P.append(tubo("gui_estai", [(0, 0, 21), tuple(ponta)], 0.06, M_CORDA, C))
    rol = cyl("gui_roldana", 0, 0, -0.18, 0.18, 0.75, 0.75, M_FERRO_GASTO, C, seg=20)
    rol.rotation_euler = (0, math.pi / 2, 0); rol.location = ponta + Vector((0, 0, -0.5)); P.append(rol)
    # corda descendo com um bloco preso (correntes em X)
    zb = 6.5
    P.append(tubo("gui_corda", [tuple(ponta + Vector((0, 0, -1.2))), (0, -14, zb + 3.2)], 0.09, M_CORDA, C))
    P.append(cx("gui_bloco", (-2.2, -15.6, zb), (2.2, -12.4, zb + 2.6), M_CORTE, bev=0.1, uv=4))
    for s in (-1, 1):
        P.append(tubo("gui_cinta", [(s * 2.25, -14, zb), (s * 2.25, -14, zb + 2.65), (0, -14, zb + 3.2)], 0.07, M_CORDA, C))
    # sarilho (manivela) na base
    sar = cyl("gui_sarilho", 0, 0, -1.6, 1.6, 0.4, 0.4, M_MAD, C, seg=14)
    sar.rotation_euler = (0, math.pi / 2, 0); sar.location = (0, 1.2, 3.0); P.append(sar)
    for s in (-1, 1):
        P.append(cx("gui_manivela", (s * 1.7 - 0.08, 1.1, 2.0), (s * 1.7 + 0.08, 1.3, 3.1), M_FERRO, bev=0.0))
    o = juntar(P, "guindaste")
    o.location = (x, y, 0); o.rotation_euler = (0, 0, rot)
    return o


def andaime(x0, x1, y, z):
    P = []
    xs = [x0 + (x1 - x0) * k / 5 for k in range(6)]
    for xx in xs:
        for yy in (y - 3.0, y - 0.5):
            P.append(cx("and_poste", (xx - 0.25, yy - 0.25, 0), (xx + 0.25, yy + 0.25, z + 3.2), M_MAD, bev=0.04, uv=2))
    for k in range(int((x1 - x0) / 0.95)):
        xx = x0 + k * 0.95
        P.append(cx("and_tabua", (xx, y - 3.3, z), (xx + 0.88, y - 0.2, z + 0.25), M_TABUA, bev=0.03, uv=2))
    P.append(cx("and_guarda", (x0, y - 3.25, z + 2.6), (x1, y - 3.05, z + 2.85), M_MAD, bev=0.03, uv=2))
    for k in range(len(xs) - 1):        # diagonais
        a = Vector((xs[k], y - 3.0, 0.2)); b = Vector((xs[k + 1], y - 3.0, z - 0.2))
        P.append(tubo("and_diag", [tuple(a), tuple(b)], 0.12, M_MAD, C))
    # rampa de tábuas até o andaime
    L = math.hypot(14, z); ang = math.atan2(z, 14)
    rp = cx("and_rampa", (0, -1.4, -0.12), (L, 1.4, 0.12), M_TABUA, bev=0.03, uv=2)
    rp.rotation_euler = (0, -ang, 0); rp.location = (x1, y - 1.8, z); rp.rotation_euler = (0, ang, 0)
    rp.location = (x1, y - 1.8, z); P.append(rp)
    for k in range(10):
        t = (k + 0.5) / 10
        rip = cx("and_ripa", (-0.12, -1.4, 0.1), (0.12, 1.4, 0.26), M_MAD, bev=0.02, uv=2)
        rip.location = (x1 + 14 * t, y - 1.8, z * (1 - t)); P.append(rip)
    rp.rotation_euler = (0, math.atan2(z, 14), 0)
    rp.location = (x1, y - 1.8, z)
    o = juntar(P, "andaime")
    return o


def ferramentas(x, y, rot):
    P = []
    P.append(cx("banc_tampo", (-3.5, -1.3, 2.6), (3.5, 1.3, 3.0), M_TABUA, bev=0.05, uv=2))
    for sx in (-3.1, 3.1):
        for sy in (-1.0, 1.0):
            P.append(cx("banc_pe", (sx - 0.2, sy - 0.2, 0), (sx + 0.2, sy + 0.2, 2.6), M_MAD, bev=0.03, uv=2))
    # picareta apoiada na bancada
    P.append(tubo("pic_cabo", [(3.9, -0.8, 0.1), (4.2, -0.6, 3.6)], 0.11, M_MAD, C))
    P.append(tubo("pic_cabeca", [(3.4, -0.65, 3.3), (4.2, -0.6, 3.75), (5.0, -0.55, 3.45)], 0.13, M_FERRO, C))
    # marreta deitada
    P.append(tubo("mar_cabo", [(-2.6, -0.5, 3.12), (0.2, -0.3, 3.12)], 0.09, M_MAD, C))
    P.append(cx("mar_cabeca", (-3.1, -0.85, 2.95), (-2.4, -0.05, 3.55), M_FERRO, bev=0.06))
    # maço de madeira e cinzéis enfileirados
    P.append(cyl("maco_cabeca", 0, 0, -0.45, 0.45, 0.42, 0.42, M_MAD, C, seg=14)); P[-1].rotation_euler = (0, math.pi / 2, 0); P[-1].location = (1.2, 0.6, 3.45)
    P.append(tubo("maco_cabo", [(1.65, 0.6, 3.45), (2.7, 0.75, 3.15)], 0.07, M_MAD, C))
    for k in range(5):
        xx = -1.2 + k * 0.45
        P.append(tubo(f"cinzel{k}", [(xx, 0.2, 3.05), (xx + 0.05, 1.0, 3.05)], 0.05, M_FERRO, C))
        P.append(cx(f"cinzel{k}_gume", (xx - 0.09, -0.05, 3.0), (xx + 0.09, 0.22, 3.1), M_FERRO, bev=0.0))
    # balde e trapo
    P.append(cyl("balde", -4.6, 0.6, 0, 1.4, 0.65, 0.8, M_TABUA, C, seg=16))
    P.append(cyl("balde_aro", -4.6, 0.6, 1.1, 1.25, 0.82, 0.82, M_FERRO, C, seg=16))
    P.append(cx("trapo", (-1.0, 0.4, 3.0), (0.4, 1.2, 3.08), M_LONA, bev=0.02))
    o = juntar(P, "bancada_ferramentas")
    o.location = (x, y, 0); o.rotation_euler = (0, 0, rot)
    return o


def carrinho(x, y, rot):
    P = []
    bm = bmesh.new()     # caçamba trapezoidal
    vs = [bm.verts.new(v) for v in ((-1.0, -0.8, 1.0), (1.0, -0.8, 1.0), (1.0, 0.8, 1.0), (-1.0, 0.8, 1.0),
                                     (-1.6, -1.1, 2.1), (1.4, -1.1, 2.1), (1.4, 1.1, 2.1), (-1.6, 1.1, 2.1))]
    for f in ((0, 3, 2, 1), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.12)
    cc = mesh_obj("carr_cacamba", bm, M_TABUA, C); uv_caixa(cc, 2); P.append(cc)
    rd = cyl("carr_roda", 0, 0, -0.15, 0.15, 0.75, 0.75, M_MAD, C, seg=18); rd.rotation_euler = (math.pi / 2, 0, 0); rd.location = (2.0, 0, 0.75); P.append(rd)
    for s in (-1, 1):
        P.append(tubo("carr_braco", [(2.0, s * 0.4, 0.75), (0.5, s * 0.9, 1.4), (-3.0, s * 0.9, 1.6)], 0.1, M_MAD, C))
        P.append(cx("carr_pe", (-1.2, s * 0.9 - 0.1, 0), (-1.0, s * 0.9 + 0.1, 1.3), M_MAD, bev=0.02))
    for k in range(10):
        P.append(bola(f"carr_pedra{k}", (rnd.uniform(-0.9, 0.9), rnd.uniform(-0.6, 0.6), 2.0 + rnd.uniform(0, 0.5)), rnd.uniform(0.3, 0.5),
                      M_CORTE, C, escala=(1.2, 1, 0.8), sub=2, amp=0.3, freq=3, seed=k))
    o = juntar(P, "carrinho_mao")
    o.location = (x, y, 0); o.rotation_euler = (0, 0, rot)
    return o


def cancela(y):
    P = []
    for s in (-1, 1):
        P.append(cx(f"canc_poste{s}", (s * 7 - 0.5, -0.5, 0), (s * 7 + 0.5, 0.5, 6.0), M_MAD, bev=0.08, uv=2))
    P.append(cx("canc_barra", (-6.6, -0.25, 3.6), (6.6, 0.25, 4.2), M_MAD, bev=0.06, uv=2))
    for k in range(13):     # corrente (elos alternados)
        xx = -6 + k
        el = cx(f"canc_elo{k}", (-0.38, -0.08, -0.18), (0.38, 0.08, 0.18), M_FERRO, bev=0.06)
        el.location = (xx, -0.4, 2.2 - 0.35 * math.sin(math.pi * k / 12)); el.rotation_euler = ((k % 2) * math.pi / 2, 0, 0); P.append(el)
    P.append(cx("canc_cadeado", (-0.35, -0.6, 1.4), (0.35, -0.3, 2.0), M_FERRO, bev=0.08))
    P.append(cx("canc_placa", (-2.6, -0.55, 4.5), (2.6, -0.25, 6.6), M_TABUA, bev=0.08, uv=2))
    o = juntar(P, "cancela")
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in ((-2.4, -0.57, 4.7), (2.4, -0.57, 4.7), (2.4, -0.57, 6.4), (-2.4, -0.57, 6.4))]
    f = bm.faces.new(vs); uvl = bm.loops.layers.uv.new("UVMap")
    for lp, uv in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lp[uvl].uv = uv
    face = mesh_obj("placa_pedreira_face", bm, M_PLACA, C)
    for ob in (o, face):
        ob.location.y = y
    return o


def cameras():
    def cam(nome, loc, alvo, fov):
        cd = bpy.data.cameras.new(nome); cd.angle = math.radians(fov); cd.sensor_fit = "VERTICAL"; cd.clip_end = 3000
        ob = bpy.data.objects.new(nome, cd); CAMS.objects.link(ob)
        ob.location = loc; ob.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cam("cam_pedreira_entrada", (0, -46, 9), (0, 20, 12), 62)
    cam("cam_pedreira_aerea", (28, -52, 40), (0, 12, 6), 58)
    cam("cam_estatuas_inacabadas", (-3, -12, 10), (-13, 7, 6), 58)
    cam("cam_parede_corte", (10, 6, 3), (4, 22, 8), 66)


piso()
bancadas()
blocos_cortados()
estatua_inacabada("estatua_inacabada_0", -16, 6, 0.25, 0.3)
estatua_inacabada("estatua_inacabada_1", -10, 9, -0.2, 0.8)
guindaste(18, 16, 0.4)
andaime(-34, -18, 21.5, 11.0)
ferramentas(6, -6, 0.15)
carrinho(14, -12, -0.7)
cancela(-40)
cameras()
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects), "faces:", sum(len(o.data.polygons) for o in C.all_objects if o.type == "MESH"))
