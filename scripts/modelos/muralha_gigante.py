"""Muralha gigante de pedra antiga em anel em volta da cidade (episódio "A muralha").
Mesma origem da praca_festival. Mar do lado de fora com nível em z 92 (ver mar_submerso).
Setor sul (az -90° ± 20°) feito de blocos soltos `mg_bloco_<col>_<lin>` para rachar e desabar."""
import bpy, os, sys, argparse, math, bmesh, random
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "muralha_gigante"
NOME_COLECAO = "CENARIO_MURALHA_GIGANTE"
CATALOGO = "Cenarios"
DESCRICAO = ("Muralha anelar de pedra antiga (raio ~170-192, altura 100 acima da cidade, base em z -30) em volta da "
             "praca_festival, com contrafortes, cornijas, passarela com ameias e lanternas no topo, corda de subida, "
             "placa da regra e setor sul em blocos soltos com rachaduras para a enchente. Mar de fora em z 92 (8 abaixo do topo).")
TAGS = ("muralha", "pedra", "cidade", "anel", "enchente")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
random.seed(7)

Z0, Z1 = -30.0, 100.0          # base (submersa por fora) e topo
NIVEL_MAR = 92.0
SUL = -math.pi / 2
SETOR = math.radians(20)       # meia-largura do setor de blocos soltos
NCOL, NLIN = 8, 8              # blocos do setor: 5° x 20


def rin(z):
    return 168.0 + 4.0 * (z - Z0) / (Z1 - Z0)


def rout(z):
    return 192.0 - 8.0 * (z - Z0) / (Z1 - Z0)


def angdiff(a, b):
    return abs((a - b + math.pi) % (2 * math.pi) - math.pi)


def P(r, a, z):
    return Vector((r * math.cos(a), r * math.sin(a), z))


def prisma(bm, a0, a1, z0, z1, cortes_in=(), cortes_out=(), mi=None):
    """Trecho de parede entre os ângulos a0..a1 e alturas z0..z1. Faces internas/externas divididas
    nos cortes de z (para trocar de material). mi(face_lado, zmeio) -> índice de material."""
    def coluna(cortes, f):
        zs = [z0] + [c for c in cortes if z0 < c < z1] + [z1]
        return zs
    def faixa(rf, zs, lado, inv):
        for i in range(len(zs) - 1):
            za, zb = zs[i], zs[i + 1]
            v = [bm.verts.new(P(rf(za), a0, za)), bm.verts.new(P(rf(za), a1, za)),
                 bm.verts.new(P(rf(zb), a1, zb)), bm.verts.new(P(rf(zb), a0, zb))]
            f = bm.faces.new(v[::-1] if inv else v)
            if mi: f.material_index = mi(lado, (za + zb) / 2)
    faixa(rout, coluna(cortes_out, rout), "fora", False)
    faixa(rin, coluna(cortes_in, rin), "dentro", True)
    for z, inv in ((z1, False), (z0, True)):                      # topo e fundo
        v = [bm.verts.new(P(rin(z), a0, z)), bm.verts.new(P(rout(z), a0, z)),
             bm.verts.new(P(rout(z), a1, z)), bm.verts.new(P(rin(z), a1, z))]
        f = bm.faces.new(v[::-1] if inv else v)
        if mi: f.material_index = mi("topo", z)
    for a, inv in ((a0, True), (a1, False)):                      # tampas laterais
        v = [bm.verts.new(P(rin(z0), a, z0)), bm.verts.new(P(rout(z0), a, z0)),
             bm.verts.new(P(rout(z1), a, z1)), bm.verts.new(P(rin(z1), a, z1))]
        f = bm.faces.new(v[::-1] if inv else v)
        if mi: f.material_index = mi("lado", (z0 + z1) / 2)


CORTES_IN = (8.0,)
CORTES_OUT = (NIVEL_MAR - 12, NIVEL_MAR + 4)


def mi_parede(lado, z):
    if lado == "dentro" and z < 8: return 1                       # musgo na base de dentro
    if lado == "fora" and z < NIVEL_MAR - 12: return 2            # submerso: limo
    if lado == "fora" and z < NIVEL_MAR + 4: return 3             # linha d'água molhada
    return 0


def obox_r(bm, a, r0, r1, z0, z1, larg):
    """Caixa radial (de r0 a r1) centrada no ângulo a, largura tangencial larg."""
    t = Vector((-math.sin(a), math.cos(a), 0)) * (larg / 2)
    q = [P(r0, a, 0) - t, P(r1, a, 0) - t, P(r1, a, 0) + t, P(r0, a, 0) + t]
    bot = [bm.verts.new((p.x, p.y, z0)) for p in q]
    top = [bm.verts.new((p.x, p.y, z1)) for p in q]
    bm.faces.new(bot[::-1]); bm.faces.new(top)
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((bot[i], bot[j], top[j], top[i]))


def topo_trecho(bm, a0, a1):
    """Parapeito interno baixo + parapeito externo com ameias no trecho a0..a1."""
    am = (a0 + a1) / 2
    w = (a1 - a0) * rin(Z1)
    obox_r(bm, am, rin(Z1), rin(Z1) + 1.3, Z1, Z1 + 3.2, w + 0.05)
    obox_r(bm, am, rout(Z1) - 1.6, rout(Z1), Z1, Z1 + 2.6, w + 0.05)
    n = max(1, round(w / 5.0))
    for k in range(n):
        ak = a0 + (a1 - a0) * (k + 0.5) / n
        obox_r(bm, ak, rout(Z1) - 1.6, rout(Z1), Z1 + 2.6, Z1 + 5.4, 2.6)


def construir(C):
    pedra = mat_pbr("mg_pedra", "castle_brick_01", tile=18, tint=(1.0, 0.95, 0.86), tint_fac=0.45, val=1.35)
    musgo = mat_pbr("mg_pedra_musgo", "castle_brick_01", tile=18, tint=(0.45, 0.62, 0.3), tint_fac=0.85, val=0.85)
    limo = mat_pbr("mg_pedra_limo", "castle_brick_01", tile=18, tint=(0.22, 0.34, 0.26), tint_fac=0.95, val=0.6)
    molhada = mat_pbr("mg_pedra_molhada", "castle_brick_01", tile=18, tint=(0.42, 0.42, 0.38), tint_fac=0.9, val=0.7, rough_add=-0.3)
    cornija = mat_pbr("mg_cornija", "stone_wall", tile=6, tint=(0.8, 0.76, 0.7), tint_fac=0.6)
    chao = mat_pbr("mg_chao", "sparse_grass", tile=12)
    terra = mat_pbr("mg_terra", "gravel_road", tile=10)
    racha = mat_flat("mg_racha", (0.02, 0.018, 0.016), rough=0.9)
    madeira = mat_pbr("mg_madeira", "medieval_wood", tile=3)
    ferro = mat_flat("mg_ferro", (0.08, 0.08, 0.09), rough=0.45, metal=0.8)
    corda_m = mat_flat("mg_corda", (0.62, 0.47, 0.28), rough=0.8, noise=0.1)
    lamp = mat_flat("mg_lanterna_luz", (1.0, 0.8, 0.5), emit=(1.0, 0.72, 0.4), emit_str=3.0)
    placa = mat_flat("mg_placa_face", (0.86, 0.8, 0.66), rough=0.75)
    mats = [pedra, musgo, limo, molhada]

    # ---- anel principal (fora do setor sul) ----
    bm = bmesh.new()
    N = 288
    for i in range(N):
        a0, a1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
        if angdiff((a0 + a1) / 2, SUL) < SETOR:
            continue
        prisma(bm, a0, a1, Z0, Z1, CORTES_IN, CORTES_OUT, mi_parede)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01)
    mesh_obj("mg_anel", bm, mats, C)

    # ---- topo, cornijas e contrafortes (fora do setor) ----
    bm = bmesh.new(); bc = bmesh.new()
    for i in range(N):
        a0, a1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
        am = (a0 + a1) / 2
        if angdiff(am, SUL) < SETOR:
            continue
        topo_trecho(bm, a0, a1)
        w = (a1 - a0) * 190 + 0.05
        for zc in (30.0, 62.0, 90.0):
            obox_r(bc, am, rin(zc) - 1.0, rin(zc) + 0.5, zc, zc + 1.6, w * rin(zc) / 190)
            if zc > NIVEL_MAR:
                obox_r(bc, am, rout(zc) - 0.5, rout(zc) + 1.0, zc, zc + 1.6, w * rout(zc) / 190)
    for k in range(48):                                           # contrafortes por dentro, a cada 7,5°
        a = 2 * math.pi * (k + 0.5) / 48
        if angdiff(a, SUL) < SETOR + math.radians(2):
            continue
        for j, (z0, z1, d) in enumerate(((0, 30, 7.0), (30, 62, 4.5), (62, 88, 2.2))):
            obox_r(bc, a, rin(z1) - d, rin(z0) + 0.5, z0, z1, 9.0 - j * 1.2)
    mesh_obj("mg_topo", bm, pedra, C)
    mesh_obj("mg_cornijas", bc, cornija, C)

    # ---- setor sul em blocos soltos (inteiro por padrão; anime para desabar) ----
    dz = (Z1 - Z0) / NLIN
    for c in range(NCOL):
        a0 = SUL - SETOR + 2 * SETOR * c / NCOL
        a1 = SUL - SETOR + 2 * SETOR * (c + 1) / NCOL
        for l in range(NLIN):
            z0, z1 = Z0 + l * dz, Z0 + (l + 1) * dz
            bm = bmesh.new()
            sub = 3
            for s in range(sub):
                prisma(bm, a0 + (a1 - a0) * s / sub, a0 + (a1 - a0) * (s + 1) / sub, z0, z1, CORTES_IN, CORTES_OUT, mi_parede)
            for zc in (30.0, 62.0, 90.0):
                if z0 <= zc < z1:
                    am = (a0 + a1) / 2; w = (a1 - a0) * 190
                    obox_r(bm, am, rin(zc) - 1.0, rin(zc) + 0.5, zc, zc + 1.6, w * rin(zc) / 190)
                    if zc > NIVEL_MAR:
                        obox_r(bm, am, rout(zc) - 0.5, rout(zc) + 1.0, zc, zc + 1.6, w * rout(zc) / 190)
            if l == NLIN - 1:
                topo_trecho(bm, a0, a1)
            bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01)
            cen = sum((v.co for v in bm.verts), Vector()) / len(bm.verts)
            for v in bm.verts:
                v.co -= cen
            ob = mesh_obj(f"mg_bloco_{c}_{l}", bm, mats + [cornija], C, loc=cen)
            for f in ob.data.polygons:                            # cornijas e ameias com material de cornija? mantém pedra
                pass

    # ---- rachaduras (setor sul, dentro e fora): esconda para a versão inteira ----
    def racha_linha(nome, lado, a_ini, z_ini, z_fim, ramos=3):
        pts = []; a = a_ini; z = z_ini
        while z > z_fim:
            pts.append((a, z)); z -= random.uniform(3.0, 6.5); a += random.uniform(-0.012, 0.012)
        pts.append((a, z_fim))
        bm = bmesh.new()
        def tira(pp, larg):
            for (aa, za), (ab, zb) in zip(pp[:-1], pp[1:]):
                off = 0.18
                r = (lambda z: rin(z) - off) if lado == "dentro" else (lambda z: rout(z) + off)
                pa, pb = P(r(za), aa, za), P(r(zb), ab, zb)
                t = Vector((-math.sin(aa), math.cos(aa), 0)) * larg
                v = [bm.verts.new(pa - t), bm.verts.new(pa + t), bm.verts.new(pb + t), bm.verts.new(pb - t)]
                bm.faces.new(v if lado == "fora" else v[::-1])
        tira(pts, 0.45)
        for _ in range(ramos if len(pts) > 3 else 0):
            k = random.randrange(1, len(pts) - 1)
            a, z = pts[k]; rp = [(a, z)]
            dirc = random.choice((-1, 1))
            for _ in range(random.randint(3, 6)):
                a += dirc * random.uniform(0.006, 0.02); z -= random.uniform(1.5, 4)
                rp.append((a, z))
            tira(rp, 0.25)
        mesh_obj(nome, bm, racha, C)
        return pts
    jatos = []
    for k, (aa, zi, zf) in enumerate(((SUL - 0.05, 98, 0), (SUL + 0.12, 74, 2), (SUL - 0.22, 60, 4))):
        p = racha_linha(f"mg_racha_dentro_{k}", "dentro", aa, zi, zf)
        jatos += [p[len(p) * 3 // 4], p[-2]]
        racha_linha(f"mg_racha_fora_{k}", "fora", aa + 0.01, zi - 2, max(zf, 20))
    for i, (a, z) in enumerate(jatos):                            # onde sai a água (aponta para o centro)
        e = bpy.data.objects.new(f"mg_jato_{i}", None); e.empty_display_size = 3
        e.location = P(rin(z) - 0.3, a, z); e.rotation_euler = (0, math.pi / 2, a + math.pi)
        C.objects.link(e)

    # ---- chão entre a cidade e a muralha ----
    bm = bmesh.new()
    for i in range(N):
        a0, a1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
        v = [bm.verts.new(P(138, a0, 0.02)), bm.verts.new(P(rin(0) + 0.5, a0, 0.02)),
             bm.verts.new(P(rin(0) + 0.5, a1, 0.02)), bm.verts.new(P(138, a1, 0.02))]
        bm.faces.new(v)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01)
    mesh_obj("mg_chao", bm, chao, C)
    bm = bmesh.new()                                              # trilha de terra ao pé do muro
    for i in range(N):
        a0, a1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
        v = [bm.verts.new(P(rin(0) - 9, a0, 0.06)), bm.verts.new(P(rin(0) + 0.4, a0, 0.06)),
             bm.verts.new(P(rin(0) + 0.4, a1, 0.06)), bm.verts.new(P(rin(0) - 9, a1, 0.06))]
        bm.faces.new(v)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01)
    mesh_obj("mg_trilha", bm, terra, C)
    # pedras soltas e entulho no pé do muro (variedade)
    bm = bmesh.new()
    for k in range(260):
        a = random.uniform(0, 2 * math.pi); r = rin(0) - random.uniform(0.5, 8)
        s = random.uniform(0.5, 1.8)
        t = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=s)
        for v in t["verts"]:
            v.co = Vector((v.co.x * random.uniform(0.8, 1.3), v.co.y, v.co.z * 0.6)) + P(r, a, s * 0.25)
    mesh_obj("mg_pedras_pe", bm, cornija, C)

    # ---- lanternas no topo (a cada 15°) ----
    bm = bmesh.new(); bl = bmesh.new()
    for k in range(24):
        a = 2 * math.pi * (k + 0.25) / 24
        x = P(rin(Z1) + 0.65, a, 0)
        t = bmesh.ops.create_cone(bm, segments=8, radius1=0.25, radius2=0.2, depth=6)
        for v in t["verts"]:
            v.co += Vector((x.x, x.y, Z1 + 3.2 + 3))
        t = bmesh.ops.create_cube(bl, size=1.0)
        for v in t["verts"]:
            v.co = Vector((v.co.x * 0.9, v.co.y * 0.9, v.co.z * 1.3)) + Vector((x.x, x.y, Z1 + 9.9))
    mesh_obj("mg_lanterna_poste", bm, ferro, C)
    mesh_obj("mg_lanterna_luz", bl, lamp, C)

    # ---- corda de subida (az -78°, por dentro) com gancho no parapeito ----
    a = math.radians(-78)
    topo = P(rin(Z1) + 0.6, a, Z1 + 3.4)
    pts = []
    for i in range(41):
        z = Z1 + 3.0 - (Z1 + 3.0) * i / 40
        r = rin(z) - 0.6 - 0.9 * math.sin(math.pi * i / 40)       # pendurada, um pouco afastada da pedra
        pts.append(P(r, a, z))
    tube("mg_corda", [topo] + pts, 0.14, corda_m, C, res=6)
    bm = bmesh.new()
    for ang in (0, 2.1, 4.2):
        tg = Vector((-math.sin(a), math.cos(a), 0))
        d = (Vector((math.cos(a), math.sin(a), 0)) * math.cos(ang) + tg * math.sin(ang)) * 0.6
        t = bmesh.ops.create_cube(bm, size=1.0)
        for v in t["verts"]:
            v.co = Vector((v.co.x * 0.12, v.co.y * 0.12, v.co.z * 0.7)) + topo + d + Vector((0, 0, 0.3))
    mesh_obj("mg_gancho", bm, ferro, C)
    rolo = []                                                     # rolo de corda no chão (espiral)
    base = P(rin(0) - 2.0, a + 0.02, 0)
    for i in range(80):
        t = i / 79 * 4 * 2 * math.pi
        rr = 0.95 - 0.12 * (i / 79) * 4 / 4
        rolo.append(base + Vector((rr * math.cos(t), rr * math.sin(t), 0.15 + 0.28 * i / 79)))
    tube("mg_corda_rolo", rolo, 0.14, corda_m, C, res=6)

    # ---- placa da regra no fim da rua da escola (x ±6, frente para +Y) ----
    yb = -152.0
    for x in (8.5, 17.5):
        box(f"mg_placa_poste_{int(x)}", (x - 0.3, yb - 0.3, 0), (x + 0.3, yb + 0.3, 8.6), madeira, C, bev=0.05)
    box("mg_placa_moldura", (7.6, yb - 0.25, 4.4), (18.4, yb + 0.05, 9.2), madeira, C, bev=0.08)
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    vs = [bm.verts.new(p) for p in ((8.0, yb + 0.1, 4.8), (18.0, yb + 0.1, 4.8), (18.0, yb + 0.1, 8.8), (8.0, yb + 0.1, 8.8))]
    f = bm.faces.new(vs)
    for l, u in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        l[uv].uv = u
    mesh_obj("mg_placa_face", bm, placa, C)

    # ---- câmeras ----
    CC = coll("CAM_MURALHA_GIGANTE")
    def cam(nome, pos, alvo, lens=24):
        cd = bpy.data.cameras.new(nome); cd.lens = lens; cd.clip_end = 4000
        o = bpy.data.objects.new(nome, cd); o.location = pos
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        CC.objects.link(o)
    cam("cam_mg_aerea", (-330, -420, 230), (0, -40, 30), 22)
    cam("cam_mg_base_cima", (6, -120, 3), (0, -175, 110), 16)
    cam("cam_mg_topo_mar", P(176, SUL + 0.03, Z1 + 7), P(400, SUL - 0.1, 40), 22)
    cam("cam_mg_topo_cidade", P(181, SUL - 0.05, Z1 + 8), (0, 0, 10), 22)
    cam("cam_mg_rua", (4, -40, 4), (0, -175, 55), 20)
    cam("cam_mg_racha", P(140, SUL + 0.02, 10), P(170, SUL, 30), 24)
    cam("cam_mg_corda", P(150, math.radians(-78), 6), P(170, math.radians(-78), 55), 20)


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
