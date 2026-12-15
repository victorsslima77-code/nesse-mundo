"""potes_casa: potes de vidro com tampa separada + bandeja (episódio do seletor de velocidade: a mãe pede para o Léo abrir).
Uso: blender -b --factory-startup --python scripts/rascunho/potes_casa.py -- [--saida ...] [--ref]
Cada pote = `pote_<tipo>` (vidro + conteúdo + rótulo, origem no centro da base, z 0) e `tampa_<tipo>` (origem no centro
da tampa; gire em Z para desenroscar e suba em Z para tirar). Tipos: picles, geleia, prego, mel, azeitona, pimenta,
biscoito. Enfileirados em X a cada 1,3 (reposicione). `bandeja` (madeira, alças) em x −5. Tamanho exagerado para ler no
celular: pote médio ~0,62 de diâmetro × 0,9 de altura (a mão do avatar tem 0,5)."""
import bpy, os, sys, argparse, math
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "potes_casa"
NOME_COLECAO = "PROP_POTES_CASA"
CATALOGO = "Props/Personagem"
DESCRICAO = "7 potes de vidro com tampa separada (picles, geleia, prego, mel, azeitona, pimenta, biscoito) e bandeja de madeira"
TAGS = ("potes", "cozinha", "vidro", "bandeja")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida"); ap.add_argument("--ref", action="store_true")
A = ap.parse_args(argv)
SAIDA = A.saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
random.seed(7)


def to_mesh(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    nob = bpy.data.objects.new(ob.name, me)
    nob.matrix_basis = ob.matrix_basis.copy()
    for c in ob.users_collection:
        c.objects.link(nob)
    nm = ob.name
    bpy.data.objects.remove(ob)
    nob.name = nm
    return nob


def bake(objs):
    for o in objs:
        o.data.transform(o.matrix_basis); o.matrix_basis.identity()


def jarro(name, r, h, mat, c, seg=40):
    """Vidro: corpo com ombro e gargalo com rosca, aberto em cima, com espessura."""
    prof = [(0.0, 0.0), (r - 0.04, 0.0), (r, 0.04), (r, h - 0.16), (r - 0.05, h - 0.09), (r - 0.07, h - 0.08),
            (r - 0.07, h), (r - 0.10, h), (r - 0.10, h - 0.08), (r - 0.05, h - 0.17), (r - 0.03, h - 0.2),
            (r - 0.03, 0.05), (0.0, 0.03)]
    bm = bmesh.new()
    vs = [bm.verts.new((x, 0, z)) for x, z in prof]
    for a, b in zip(vs, vs[1:]):
        bm.edges.new((a, b))
    bmesh.ops.spin(bm, geom=bm.verts[:] + bm.edges[:], cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=seg,
                   use_duplicate=False)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    return mesh_obj(name, bm, mat, c, smooth=True)


def construir(C):
    vidro = mat_flat("pote_vidro", (0.70, 0.82, 0.85), rough=0.05, alpha=0.12, coat=1.0)
    papel = mat_flat("pote_rotulo", (0.95, 0.91, 0.80), rough=0.8)
    tinta = mat_flat("pote_tinta", (0.12, 0.08, 0.06), rough=0.7)
    cores = {
        "picles": dict(liq=(0.55, 0.62, 0.20), tampa=(0.20, 0.42, 0.18), r=0.31, h=0.95, rot="PICLES"),
        "geleia": dict(liq=(0.55, 0.04, 0.10), tampa=(0.80, 0.10, 0.10), r=0.30, h=0.72, rot="GELEIA"),
        "prego": dict(liq=None, tampa=(0.60, 0.60, 0.62), r=0.29, h=0.82, rot="PREGOS"),
        "mel": dict(liq=(0.90, 0.55, 0.08), tampa=(0.95, 0.72, 0.15), r=0.30, h=0.80, rot="MEL"),
        "azeitona": dict(liq=(0.45, 0.48, 0.20), tampa=(0.12, 0.12, 0.13), r=0.27, h=0.88, rot="AZEITONA"),
        "pimenta": dict(liq=(0.85, 0.30, 0.08), tampa=(0.95, 0.85, 0.20), r=0.25, h=0.92, rot="PIMENTA"),
        "biscoito": dict(liq=None, tampa=(0.35, 0.55, 0.85), r=0.36, h=0.78, rot="BISCOITO"),
    }
    fonte = serif_font()
    for i, (tipo, P) in enumerate(cores.items()):
        x = i * 1.3
        r, h = P["r"], P["h"]
        partes = []
        j = jarro(f"pote_{tipo}", r, h, vidro, C)
        # conteúdo (fica dentro do vidro)
        if P["liq"]:
            lm = mat_flat(f"pote_conteudo_{tipo}", P["liq"], rough=0.25, coat=0.6,
                          alpha=0.4 if tipo in ("picles", "azeitona", "pimenta") else 1.0)
            partes.append(cyl("_liq", 0, 0, 0.05, h - 0.24, r - 0.045, None, lm, C, seg=32))
        if tipo == "picles":
            pm = mat_flat("pote_picles_pepino", (0.22, 0.38, 0.10), rough=0.5, noise=0.3)
            for k in range(7):
                a = k * math.tau / 7
                o = cyl("_pep", 0, 0, -0.22, 0.22, 0.075, 0.065, pm, C, seg=12)
                o.location = (0.17 * math.cos(a), 0.17 * math.sin(a), 0.36); o.rotation_euler = (0.15 * math.sin(a), 0.15 * math.cos(a), 0)
                partes.append(o)
        if tipo == "azeitona":
            om = mat_flat("pote_azeitona_fruto", (0.25, 0.32, 0.10), rough=0.35)
            for k in range(16):
                a = random.uniform(0, math.tau); rr = random.uniform(0.0, 0.17)
                partes.append(sphere("_az", (rr * math.cos(a), rr * math.sin(a), random.uniform(0.12, h - 0.35)), 0.065, om, C, sub=2, scale=(1, 1, 1.3)))
        if tipo == "pimenta":
            qm = mat_flat("pote_pimenta_fruto", (0.80, 0.08, 0.04), rough=0.35)
            for k in range(12):
                a = random.uniform(0, math.tau); rr = random.uniform(0.05, 0.14)
                o = cyl("_pi", 0, 0, -0.1, 0.1, 0.04, 0.012, qm, C, seg=10)
                o.location = (rr * math.cos(a), rr * math.sin(a), random.uniform(0.15, h - 0.35)); o.rotation_euler = (random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), 0)
                partes.append(o)
        if tipo == "prego":
            fm = mat_flat("pote_prego_ferro", (0.42, 0.42, 0.44), rough=0.35, metal=1.0)
            for k in range(40):
                a = random.uniform(0, math.tau); rr = random.uniform(0.0, 0.2)
                o = cyl("_pr", 0, 0, -0.12, 0.12, 0.012, None, fm, C, seg=6)
                cab = cyl("_prc", 0, 0, 0.12, 0.135, 0.03, None, fm, C, seg=8)
                for q in (o, cab):
                    q.location = (rr * math.cos(a), rr * math.sin(a), random.uniform(0.12, 0.42) if k < 32 else random.uniform(0.42, 0.5))
                    q.rotation_euler = (random.uniform(0.6, 2.4), 0, a)
                partes += [o, cab]
        if tipo == "biscoito":
            bmt = mat_flat("pote_biscoito_massa", (0.78, 0.55, 0.28), rough=0.7, noise=0.3)
            gm = mat_flat("pote_biscoito_gota", (0.22, 0.12, 0.06), rough=0.6)
            for k in range(8):
                o = cyl("_bi", 0, 0, -0.03, 0.03, 0.15, None, bmt, C, seg=16)
                o.location = (random.uniform(-0.1, 0.1), random.uniform(-0.1, 0.1), 0.08 + k * 0.065); o.rotation_euler = (random.uniform(-0.4, 0.4), random.uniform(-0.4, 0.4), 0)
                partes.append(o)
                for q in range(3):
                    a = random.uniform(0, math.tau)
                    s = sphere("_go", (0, 0, 0), 0.022, gm, C, sub=1)
                    s.location = (o.location.x + 0.09 * math.cos(a), o.location.y + 0.09 * math.sin(a), o.location.z + 0.03)
                    partes.append(s)
        if tipo == "geleia":   # pedaços de fruta no meio
            fm = mat_flat("pote_geleia_fruta", (0.40, 0.02, 0.06), rough=0.3)
            for k in range(6):
                a = random.uniform(0, math.tau)
                partes.append(sphere("_fr", (0.17 * math.cos(a), 0.17 * math.sin(a), random.uniform(0.12, 0.4)), 0.05, fm, C, sub=1))
        # rótulo: faixa de papel na frente (arco de 140°) + nome
        bm = bmesh.new()
        seg, a0, a1, z0, z1 = 16, math.radians(-160), math.radians(-20), h * 0.28, h * 0.58
        rr = r + 0.006
        top, bot = [], []
        for k in range(seg + 1):
            a = a0 + (a1 - a0) * k / seg
            bot.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), z0)))
            top.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), z1)))
        for k in range(seg):
            bm.faces.new((bot[k], bot[k + 1], top[k + 1], top[k]))
        partes.append(mesh_obj("_rot", bm, papel, C, smooth=True))
        t = text_obj("_txt", P["rot"], min(0.12, 1.05 * r / max(4, len(P["rot"])) * 1.7), (0, -(r + 0.012), (z0 + z1) / 2),
                     (math.pi / 2, 0, 0), tinta, C, font=fonte, extrude=0.0)
        partes.append(to_mesh(t))
        bake(partes)
        for o in partes:
            o.data.transform(Matrix.Translation((0, 0, 0)))
        jj = join([j] + partes, f"pote_{tipo}")
        jj.location = (x, 0, 0)
        # tampa (origem no centro) com frisos
        tm = mat_flat(f"tampa_{tipo}", P["tampa"], rough=0.35, metal=0.6 if tipo in ("prego", "mel", "pimenta") else 0.2)
        tp = cyl(f"tampa_{tipo}", 0, 0, -0.06, 0.06, r - 0.055, None, tm, C, seg=40)
        bevel(tp, 0.02, 2)
        fr = []
        for k in range(24):
            o = box("_fz", (-0.01, r - 0.065, -0.05), (0.01, r - 0.045, 0.05), tm, C)
            o.rotation_euler = (0, 0, k * math.tau / 24); fr.append(o)
        bake(fr)
        tp = join([tp] + fr, f"tampa_{tipo}")
        tp.location = (x, 0, h + 0.02)
    # bandeja de madeira com alças
    mad = mat_flat("bandeja_madeira", (0.55, 0.33, 0.16), rough=0.55, noise=0.35)
    bx, by = 2.4, 1.6
    pec = [((-bx / 2, -by / 2, 0), (bx / 2, by / 2, 0.06)),
           ((-bx / 2, -by / 2, 0), (bx / 2, -by / 2 + 0.06, 0.22)), ((-bx / 2, by / 2 - 0.06, 0), (bx / 2, by / 2, 0.22)),
           ((-bx / 2, -by / 2, 0), (-bx / 2 + 0.06, by / 2, 0.3)), ((bx / 2 - 0.06, -by / 2, 0), (bx / 2, by / 2, 0.3))]
    bd = boxes("bandeja", pec, mad, C, bev=0.015)
    for sx in (-1, 1):
        al = tube("_al", [(sx * (bx / 2 + 0.01), -0.3, 0.3), (sx * (bx / 2 + 0.12), -0.22, 0.38),
                          (sx * (bx / 2 + 0.12), 0.22, 0.38), (sx * (bx / 2 + 0.01), 0.3, 0.3)], 0.03, mad, C)
        al = to_mesh(al)
        bd = join([bd, al], "bandeja")
    bd.location = (-5, 0, 0)


construir(C)
if A.ref:   # bloco de avatar (5,3) ao lado, fora da coleção, só para a revisão
    gm = mat_flat("_ref_cinza", (0.55, 0.55, 0.58), rough=0.7)
    box("_ref_avatar", (-8.0, -0.5, 0), (-6.0, 0.5, 5.3), gm, bpy.context.scene.collection, bev=0.1)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
