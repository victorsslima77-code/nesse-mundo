"""Deserto do lado de fora da cúpula (episódio "Não acredite nas estátuas").
Mesma origem da cupula_cidade / praca_festival. Portão da cúpula ao sul (-Y).
Areia lisa (sem pegadas) em volta da cúpula, fileira de estátuas encostada nela,
dunas ao longe e, ao sul, o rio verde com o acampamento dos sumidos."""
import bpy, bmesh, os, sys, math, argparse, random
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "deserto_fora"
NOME_COLECAO = "CENARIO_DESERTO_FORA"
CATALOGO = "Cenarios"
DESCRICAO = "Deserto ensolarado em volta da cupula_cidade: areia lisa, fileira de 18 estátuas + 6 vagas encostada na cúpula, dunas, rio com margens verdes e acampamento dos sumidos ao sul."
TAGS = ("deserto", "areia", "dunas", "rio", "acampamento", "estatuas")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
RND = random.Random(7)

RC = 170.0                         # raio da cúpula
CAMP = Vector((35.0, -320.0, 0))   # centro do acampamento
GATE_AZ = -math.pi / 2


def sm(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def rio_y(x):
    return -405 + 22 * math.sin(x / 95.0) + 10 * math.sin(x / 37.0 + 1.3)


def altura(x, y):
    r = math.hypot(x, y)
    dun = 9 * math.sin(x * 0.012 + 2 * math.sin(y * 0.006)) + 6 * math.sin(y * 0.021 + x * 0.004) \
        + 3.5 * math.sin((x + y) * 0.033) + 9
    dun = max(0.0, dun) * sm(230, 430, r) + max(0.0, r - 650) * 0.05
    dc = math.hypot(x - CAMP.x, y - CAMP.y)
    dun *= sm(120, 230, dc)
    dr = abs(y - rio_y(x))
    dun *= sm(45, 170, dr)
    leito = -2.6 * max(0.0, 1 - (dr / 22.0) ** 2)
    return dun + leito + 0.25 * math.sin(x * 0.4) * math.sin(y * 0.37) * sm(200, 260, r)


def seg_cyl(bm, a, b, r, n=8):
    d = b - a
    if d.length < 1e-4:
        return
    z = d.normalized(); x = z.orthogonal().normalized(); y = z.cross(x)
    ring = [[bm.verts.new(p + (x * math.cos(2 * math.pi * i / n) + y * math.sin(2 * math.pi * i / n)) * r) for i in range(n)] for p in (a, b)]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((ring[0][i], ring[0][j], ring[1][j], ring[1][i]))
    bm.faces.new(ring[0][::-1]); bm.faces.new(ring[1])


def construir(C):
    areia = mat_pbr("df_areia", "dense_sand", tile=7, tint=(0.93, 0.78, 0.55), tint_fac=0.35, sat=1.1)
    grama = mat_pbr("df_grama", "leafy_grass", tile=5, tint=(0.22, 0.48, 0.12), tint_fac=0.55, sat=1.35, val=0.85)
    leito = mat_pbr("df_leito", "river_small_rocks", tile=5)
    agua = mat_flat("df_agua", (0.08, 0.32, 0.38), rough=0.05, alpha=0.78, spec=0.9, coat=1.0)
    rocha = mat_pbr("df_rocha", "rock_boulder_dry", tile=6)
    lona = [mat_flat(f"df_lona_{i}", c, rough=0.8) for i, c in enumerate(
        [(0.75, 0.33, 0.18), (0.9, 0.84, 0.66), (0.15, 0.48, 0.5), (0.86, 0.62, 0.14), (0.55, 0.22, 0.32)])]
    madeira = mat_pbr("df_madeira", "weathered_planks", tile=2)
    fogo = mat_flat("df_fogo", (1.0, 0.5, 0.1), emit=(1.0, 0.45, 0.08), emit_str=14.0)
    pedra_f = mat_flat("df_pedra_fogueira", (0.38, 0.36, 0.33), rough=0.8)
    roupa = [mat_flat(f"df_roupa_{i}", c, rough=0.7) for i, c in enumerate(
        [(0.85, 0.2, 0.2), (0.2, 0.4, 0.8), (0.95, 0.85, 0.3), (0.95, 0.95, 0.92)])]
    horta = mat_pbr("df_horta", "farm_furrows", tile=4)
    folha = mat_flat("df_folha_horta", (0.2, 0.55, 0.18), rough=0.7)

    # --- terreno (com buraco sob a cúpula) ---
    S, N = 1200.0, 240
    bm = bmesh.new()
    V = {}
    for i in range(N + 1):
        for j in range(N + 1):
            x = -S + 2 * S * i / N; y = -S + 2 * S * j / N
            V[i, j] = bm.verts.new((x, y, altura(x, y)))
    agua_faces = []
    for i in range(N):
        for j in range(N):
            cx = -S + 2 * S * (i + .5) / N; cy = -S + 2 * S * (j + .5) / N
            if math.hypot(cx, cy) < 145:
                continue
            f = bm.faces.new((V[i, j], V[i + 1, j], V[i + 1, j + 1], V[i, j + 1]))
            dr = abs(cy - rio_y(cx)); dc = math.hypot(cx - CAMP.x, cy - CAMP.y)
            f.material_index = 2 if dr < 21 else 0
    bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    ob = mesh_obj("df_terreno", bm, areia, C, smooth=True)
    for m in (grama, leito):
        ob.data.materials.append(m)   # índice 1 reservado, 2 = leito


    # --- margens verdes do rio e chão gramado do acampamento (por cima da areia, borda orgânica) ---
    bm = bmesh.new()
    for side in (-1, 1):
        prev = None
        for k in range(361):
            x = -S + 2 * S * k / 360; yc = rio_y(x)
            r_in = 21 + 1.5 * math.sin(x * .21 + side)
            r_out = 44 + 9 * math.sin(x * .05 + side * 2) + 4 * math.sin(x * .17)
            pts = [(x, yc + side * (r_in + (r_out - r_in) * t)) for t in (0, .5, 1)]
            vs = [bm.verts.new((px, py, altura(px, py) + .45)) for px, py in pts]
            if prev:
                for q in range(2):
                    f = (prev[q], vs[q], vs[q + 1], prev[q + 1]) if side > 0 else (prev[q + 1], vs[q + 1], vs[q], prev[q])
                    bm.faces.new(f)
            prev = vs
    n = 48; ctr = bm.verts.new((CAMP.x, CAMP.y, altura(CAMP.x, CAMP.y) + .3)); ring = []
    for i in range(n):
        a = 2 * math.pi * i / n; rr = 50 + 6 * math.sin(a * 3) + 3 * math.sin(a * 7 + 1)
        px, py = CAMP.x + rr * math.cos(a), CAMP.y + rr * math.sin(a)
        ring.append(bm.verts.new((px, py, altura(px, py) + .3)))
    for i in range(n):
        bm.faces.new((ctr, ring[i], ring[(i + 1) % n]))
    mesh_obj("df_grama_margens", bm, grama, C, smooth=True)

    # --- água do rio (faixa que segue a curva) ---
    bm = bmesh.new(); prev = None
    for k in range(241):
        x = -S + 2 * S * k / 240; y = rio_y(x)
        a = bm.verts.new((x, y - 24, -0.9)); b = bm.verts.new((x, y + 24, -0.9))
        if prev:
            bm.faces.new((prev[0], a, b, prev[1]))
        prev = (a, b)
    mesh_obj("df_rio_agua", bm, agua, C)

    # --- pedras soltas no deserto ---
    bm = bmesh.new()
    for k in range(60):
        r = RND.uniform(300, 1050); a = RND.uniform(0, 2 * math.pi)
        x, y = r * math.cos(a), r * math.sin(a)
        if abs(y - rio_y(x)) < 40 or math.hypot(x - CAMP.x, y - CAMP.y) < 160:
            continue
        s = RND.uniform(1.5, 7)
        t = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
        M = Matrix.Translation((x, y, altura(x, y) - s * .25)) @ Matrix.Rotation(RND.uniform(0, 6.3), 4, "Z") @ Matrix.Diagonal((s * RND.uniform(1, 1.6), s, s * RND.uniform(.5, .8), 1))
        for v in t["verts"]:
            v.co = M @ (v.co * RND.uniform(.85, 1.1))
    mesh_obj("df_pedras", bm, rocha, C)


    # --- tufos de capim seco espalhados (quebram a areia lisa, longe das estátuas) ---
    capim = mat_flat("df_capim_seco", (0.5, 0.38, 0.16), rough=0.85)
    bm = bmesh.new()
    for k in range(900):
        r = RND.uniform(235, 1000); a = RND.uniform(0, 2 * math.pi)
        x, y = r * math.cos(a), r * math.sin(a)
        if abs(y - rio_y(x)) < 26:
            continue
        z0 = altura(x, y); s_ = RND.uniform(.6, 1.4)
        for f in range(5):
            b = RND.uniform(0, 2 * math.pi); lean = RND.uniform(.2, .6)
            base = [bm.verts.new((x + .25 * s_ * math.cos(b + q * 2.1), y + .25 * s_ * math.sin(b + q * 2.1), z0 - .1)) for q in range(3)]
            tip = bm.verts.new((x + lean * s_ * math.cos(b), y + lean * s_ * math.sin(b), z0 + RND.uniform(1.0, 2.0) * s_))
            for q in range(3):
                bm.faces.new((base[q], base[(q + 1) % 3], tip))
    mesh_obj("df_capim", bm, capim, C)

    # --- fileira de estátuas encostada na cúpula (de frente para dentro) ---
    lib_est = os.path.join(ROOT, "biblioteca", "estatuas_pedra.blend")
    with bpy.data.libraries.load(lib_est, link=False) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith("estatua_") and "partida" not in n]
    poses = [o for o in dst.objects if o is not None]
    vagas = {4, 9, 13, 16, 20, 23}       # sem estátua: livres para as do vídeo (pai, novas)
    k = 0
    for i in range(30):
        az = GATE_AZ + math.radians(-48 + 96 * i / 29)
        if abs(az - GATE_AZ) < math.radians(8):
            continue
        x, y = 188 * math.cos(az), 188 * math.sin(az)
        rz = az - math.pi / 2
        e = bpy.data.objects.new(f"df_estatua_slot_{k:02d}", None)
        e.location = (x, y, 0); e.rotation_euler = (0, 0, rz); e.empty_display_size = 2; C.objects.link(e)
        if k not in vagas and poses:
            src = poses[(k * 3) % len(poses)]
            n = src.copy(); n.data = src.data; n.name = f"df_estatua_{k:02d}"
            n.location = (x, y, 0); n.rotation_euler = (0, 0, rz + RND.uniform(-.25, .25)); C.objects.link(n)
        k += 1
    for o in poses:
        if o.users == 0 or not o.users_collection:
            bpy.data.objects.remove(o)

    # --- acampamento dos sumidos ---
    cx, cy = CAMP.x, CAMP.y
    # fogueira
    bm = bmesh.new()
    for i in range(10):
        a = 2 * math.pi * i / 10
        t = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.55)
        for v in t["verts"]:
            v.co = v.co + Vector((cx + 2.2 * math.cos(a), cy + 2.2 * math.sin(a), 0.3))
    mesh_obj("df_fogueira_pedras", bm, pedra_f, C)
    bm = bmesh.new()
    for i in range(5):
        a = 2 * math.pi * i / 5
        seg_cyl(bm, Vector((cx + 1.8 * math.cos(a), cy + 1.8 * math.sin(a), 0.2)), Vector((cx + .2 * math.cos(a), cy + .2 * math.sin(a), 1.4)), 0.22)
    mesh_obj("df_fogueira_lenha", bm, madeira, C)
    cyl("df_fogo", cx, cy, 0.3, 3.2, 1.2, 0.05, fogo, C, seg=12)
    # tendas em roda (cumeeira apontando para a fogueira)
    for i in range(7):
        a = 2 * math.pi * i / 7 + 0.3
        tx, ty = cx + 16 * math.cos(a), cy + 16 * math.sin(a)
        L, W, Hh = 7.0, 6.0, 5.2
        bm = bmesh.new()
        p = [(-L / 2, -W / 2, 0), (L / 2, -W / 2, 0), (L / 2, 0, Hh), (-L / 2, 0, Hh), (-L / 2, W / 2, 0), (L / 2, W / 2, 0)]
        vs = [bm.verts.new(q) for q in p]
        bm.faces.new((vs[0], vs[1], vs[2], vs[3])); bm.faces.new((vs[4], vs[3], vs[2], vs[5]))
        bm.faces.new((vs[1], vs[5], vs[2])); bm.faces.new((vs[0], vs[3], vs[4]))
        bm.faces.new((vs[0], vs[4], vs[5], vs[1]))
        o = mesh_obj(f"df_tenda_{i}", bm, lona[i % len(lona)], C, loc=(tx, ty, 0))
        o.rotation_euler = (0, 0, a)
        for sx in (-1, 1):
            cyl(f"df_tenda_{i}_vara_{'ed'[sx > 0]}", tx + sx * (L / 2 + .1) * math.cos(a), ty + sx * (L / 2 + .1) * math.sin(a), 0, Hh + .6, .12, .12, madeira, C, seg=6)
    # bancos de tronco em volta da fogueira
    bm = bmesh.new()
    for i in range(4):
        a = 2 * math.pi * i / 4 + 0.8
        c0 = Vector((cx + 7 * math.cos(a), cy + 7 * math.sin(a), 0.5)); d = Vector((-math.sin(a), math.cos(a), 0)) * 2.2
        seg_cyl(bm, c0 - d, c0 + d, 0.5, 10)
    mesh_obj("df_bancos_tronco", bm, madeira, C)
    # varal
    vx, vy = cx + 30, cy + 8
    for s in (-1, 1):
        cyl(f"df_varal_poste_{'ed'[s > 0]}", vx + s * 7, vy, 0, 5, .14, .14, madeira, C, seg=6)
    bm = bmesh.new(); seg_cyl(bm, Vector((vx - 7, vy, 4.8)), Vector((vx + 7, vy, 4.8)), .04, 5); mesh_obj("df_varal_corda", bm, madeira, C)
    for i in range(6):
        box(f"df_roupa_{i}", (vx - 6 + i * 2.1, vy - .06, 2.9 + (i % 2) * .4), (vx - 4.6 + i * 2.1, vy + .06, 4.8), roupa[i % 4], C)
    # horta
    hx, hy = cx - 40, cy - 30
    box("df_horta_chao", (hx - 12, hy - 8, -0.2), (hx + 12, hy + 8, 0.15), horta, C)
    bm = bmesh.new()
    for r_ in range(5):
        for c_ in range(9):
            t = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.55)
            for v in t["verts"]:
                v.co = Vector((v.co.x, v.co.y, v.co.z * .7)) + Vector((hx - 10 + c_ * 2.5, hy - 6 + r_ * 3, 0.45))
    mesh_obj("df_horta_plantas", bm, folha, C, smooth=True)

    # --- árvores da biblioteca na margem do rio e no acampamento ---
    exec(open(os.path.join(SCRIPTS, "arvores_lib.py"), encoding="utf-8").read(), globals())
    TR = bpy.data.materials.get("tronco") or mat_pbr("tronco", "bark_brown_01", tile=3, val=0.9, bump=0.5)
    TMP = {}
    todas(lambda n: TMP.setdefault(n, bpy.data.collections.new("_T_" + n)), TR)

    def arvore(nome, x, y, s=1.0, tipo="a", longe=False):
        src = TMP[("arvore_" + tipo if tipo != "arbusto" else "arbusto") + ("_longe" if longe and tipo != "arbusto" else "")]
        rz = RND.random() * math.tau; z0 = altura(x, y)
        for o in src.objects:
            n = o.copy(); n.data = o.data; parte = o.name.split("_")[-1].split(".")[0]
            n.name = f"{nome}_{parte}"; C.objects.link(n)
            n.location = (x + o.location.x * s, y + o.location.y * s, z0 + o.location.z * s)
            n.rotation_euler = (0, 0, rz); n.scale = (s, s, s)
    k = 0
    for x in range(-860, 900, 48):
        for side in (-1, 1):
            if RND.random() < .35:
                continue
            y = rio_y(x) + side * RND.uniform(28, 46)
            longe = abs(x - CAMP.x) > 260
            arvore(f"df_arvore_{k}", x + RND.uniform(-10, 10), y, RND.uniform(.8, 1.15), "abcd"[k % 4], longe); k += 1
    for i, (dx, dy) in enumerate(((-28, 26), (34, -22), (-46, -6), (22, 34))):
        arvore(f"df_camp_arvore_{i}", cx + dx, cy + dy, 1.0, "ac"[i % 2])
        arvore(f"df_camp_arbusto_{i}", cx + dx + 6, cy + dy - 3, .9, "arbusto")
    for col in TMP.values():
        for o in list(col.objects):
            bpy.data.objects.remove(o)
        bpy.data.collections.remove(col)

    # --- câmeras ---
    CC = coll("CAM_DESERTO_FORA")
    def cam(nome, pos, alvo, lens=24):
        cd = bpy.data.cameras.new(nome); cd.lens = lens; cd.clip_end = 4000
        o = bpy.data.objects.new(nome, cd); o.location = pos
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        CC.objects.link(o)
    cam("cam_df_estatuas", (-8, -222, 3.2), (-96, -163, 5), 28)
    cam("cam_df_aerea", (420, -760, 260), (0, -300, 0), 22)
    cam("cam_df_saida_portao", (0, -186, 5), (30, -470, 4), 26)
    cam("cam_df_acampamento", (cx + 30, cy + 40, 6), (cx, cy, 2), 22)
    cam("cam_df_rio", (cx - 70, rio_y(cx - 70) + 30, 4), (cx + 60, rio_y(cx + 60), 2), 24)


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
