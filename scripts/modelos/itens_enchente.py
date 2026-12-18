"""Objetos que boiam na enchente (episódio "A muralha"). Cada item é um objeto solto, com origem no centro da base
(z 0), em grade 4 x 3 (x = 0/10/20/30, y = 0/-12/-24): zere a posição ao usar. Frente -Y."""
import bpy, os, sys, argparse, math, bmesh
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "itens_enchente"
NOME_COLECAO = "PROP_ITENS_ENCHENTE"
CATALOGO = "Props/Cenario"
DESCRICAO = ("Objetos que boiam na enchente: 2 portas soltas, 2 bacias, mesa redonda de plástico, mesinha de madeira, "
             "escorregador de parquinho, pneu, caixote de feira, isopor e boia de câmara de ar. Um objeto por item, origem na base.")
TAGS = ("enchente", "boiar", "porta", "bacia", "escorregador", "mesa")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)


def juntar(nome, objs, x):
    ob = join(objs, nome)
    me = ob.data
    me.transform(ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    me.transform(Matrix.Translation((-x, 0, 0)))
    ob.location = (x, 0, 0)
    return ob


def construir(C):
    mad = mat_flat("ie_madeira", (0.6, 0.38, 0.2), rough=0.55, noise=0.08, noise_scale=2.0)
    mad_esc = mat_flat("ie_madeira_escura", (0.38, 0.22, 0.12), rough=0.55, noise=0.08, noise_scale=2.0)
    azul = mat_flat("ie_porta_azul", (0.18, 0.42, 0.72), rough=0.45)
    branco = mat_flat("ie_branco", (0.92, 0.91, 0.88), rough=0.45)
    metal = mat_flat("ie_metal", (0.75, 0.72, 0.55), rough=0.3, metal=0.9)
    bacia_a = mat_flat("ie_bacia_azul", (0.15, 0.55, 0.9), rough=0.3, coat=0.3)
    bacia_v = mat_flat("ie_bacia_vermelha", (0.88, 0.2, 0.15), rough=0.3, coat=0.3)
    plast = mat_flat("ie_plastico_branco", (0.93, 0.93, 0.9), rough=0.35)
    amarelo = mat_flat("ie_amarelo", (0.98, 0.78, 0.12), rough=0.35, coat=0.3)
    vermelho = mat_flat("ie_vermelho", (0.88, 0.18, 0.15), rough=0.4)
    azul_p = mat_flat("ie_azul_parque", (0.15, 0.45, 0.85), rough=0.4)
    verde = mat_flat("ie_verde_parque", (0.2, 0.65, 0.3), rough=0.4)
    borracha = mat_flat("ie_borracha", (0.06, 0.06, 0.06), rough=0.7)
    isopor = mat_flat("ie_isopor", (0.96, 0.96, 0.94), rough=0.9, noise=0.05)
    x = 0.0

    # 1) porta de madeira almofadada (deitada pronta para boiar? não: em pé, origem na base, frente -Y)
    o = [box("a", (-2.6, -0.2, 0), (2.6, 0.2, 10.3), mad, C, bev=0.05)]
    for z0, z1 in ((1.0, 4.6), (5.4, 9.4)):
        for sx in (-1, 1):
            o.append(box("b", (sx * 1.25 - 1.0, -0.32, z0), (sx * 1.25 + 1.0, -0.18, z1), mad_esc, C, bev=0.06))
    o.append(box("c", (1.7, -0.55, 4.8), (2.2, -0.2, 5.2), metal, C, bev=0.04))
    for ob in o: ob.location.x += x
    juntar("ie_porta_madeira", o, x); x += 9

    # 2) porta azul de frisos
    o = [box("a", (-2.6, -0.2, 0), (2.6, 0.2, 10.3), azul, C, bev=0.05)]
    for k in range(6):
        xx = -2.1 + k * 0.84
        o.append(box("f", (xx - 0.05, -0.24, 0.6), (xx + 0.05, -0.18, 9.7), mat_flat("ie_friso", (0.12, 0.3, 0.55), rough=0.5), C))
    o.append(box("c", (1.7, -0.55, 4.8), (2.2, -0.2, 5.2), metal, C, bev=0.04))
    for ob in o: ob.location.x += x
    juntar("ie_porta_azul", o, x); x += 9

    # 3) e 4) bacias (perfil girado)
    for nome, m in (("ie_bacia_azul", bacia_a), ("ie_bacia_vermelha", bacia_v)):
        bm = bmesh.new()
        perfil = [(0.0, 0.0), (1.5, 0.0), (1.7, 0.15), (2.4, 1.5), (2.65, 1.6), (2.7, 1.75), (2.5, 1.8), (2.3, 1.62), (1.6, 0.3), (0.0, 0.3)]
        ring = []
        N = 32
        for i in range(N):
            a = 2 * math.pi * i / N
            ring.append([bm.verts.new((r * math.cos(a) + x, r * math.sin(a), z)) for r, z in perfil])
        for i in range(N):
            j = (i + 1) % N
            for k in range(len(perfil) - 1):
                bm.faces.new((ring[i][k], ring[j][k], ring[j][k + 1], ring[i][k + 1]))
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.001)
        ob = mesh_obj(nome, bm, m, C, smooth=True)
        me = ob.data; me.transform(Matrix.Translation((-x, 0, 0))); ob.location = (x, 0, 0)
        x += 8

    # 5) mesa redonda de plástico branco
    o = [cyl("t", 0, 0, 3.0, 3.3, 3.0, 3.0, plast, C, seg=40)]
    o.append(cyl("b", 0, 0, 2.85, 3.0, 2.8, 3.0, plast, C, seg=40))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        p0 = Vector((math.cos(a) * 2.2, math.sin(a) * 2.2, 3.0)); p1 = Vector((math.cos(a) * 2.9, math.sin(a) * 2.9, 0.0))
        bmp = bmesh.new(); d = p1 - p0
        t = bmesh.ops.create_cone(bmp, cap_ends=True, segments=10, radius1=0.28, radius2=0.28, depth=d.length)
        rot = d.normalized().to_track_quat("Z", "Y").to_matrix().to_4x4()
        for v in t["verts"]:
            v.co = Matrix.Translation((p0 + p1) / 2) @ rot @ v.co
        o.append(mesh_obj("p", bmp, plast, C, smooth=True))
    cyl("buraco", 0, 0, 3.29, 3.31, 0.25, 0.25, borracha, C, seg=12)
    o.append(C.objects["buraco"])
    for ob in o:
        ob.location.x += x
    juntar("ie_mesa_plastico", o, x); x += 9

    # 6) mesinha de madeira
    o = [box("t", (x - 2.5, -1.8, 2.8), (x + 2.5, 1.8, 3.1), mad, C, bev=0.06)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            o.append(box("p", (x + sx * 2.1 - 0.2, sy * 1.4 - 0.2, 0), (x + sx * 2.1 + 0.2, sy * 1.4 + 0.2, 2.8), mad_esc, C, bev=0.04))
    o.append(box("g", (x - 2.1, -1.5, 2.3), (x + 2.1, -1.3, 2.8), mad_esc, C))
    juntar("ie_mesinha_madeira", o, x); x += 9

    # 7) escorregador de parquinho: escada (+Y), plataforma, rampa (-Y)
    o = []
    for sx in (-1, 1):
        o.append(box("e", (x + sx * 1.2 - 0.15, 4.0, 0), (x + sx * 1.2 + 0.15, 4.3, 6.5), azul_p, C, bev=0.05))
        o.append(box("e2", (x + sx * 1.2 - 0.15, 2.6, 0), (x + sx * 1.2 + 0.15, 2.9, 6.5), azul_p, C, bev=0.05))
    for k in range(6):
        z = 0.9 + k * 1.0
        o.append(box("d", (x - 1.1, 4.0, z), (x + 1.1, 4.3, z + 0.15), amarelo, C))
    o.append(box("pl", (x - 1.4, 1.6, 5.4), (x + 1.4, 4.4, 5.7), verde, C, bev=0.06))
    for sx in (-1, 1):
        o.append(box("gc", (x + sx * 1.35 - 0.1, 1.6, 5.7), (x + sx * 1.35 + 0.1, 3.0, 7.6), vermelho, C, bev=0.05))
    # rampa curva: perfil em U com seções
    bm = bmesh.new(); secs = []
    for i in range(13):
        u = i / 12
        y = 1.6 - u * 8.0
        z = 5.6 - 5.0 * (u - 0.08 * math.sin(math.pi * u)) if u < 0.92 else 0.6 - (u - 0.92) * 2
        ring = []
        for k in range(9):
            t = math.pi * k / 8
            ring.append(bm.verts.new((x - 1.2 * math.cos(t), y, z + 0.55 - 0.55 * math.sin(t) + (0.4 if k in (0, 8) else 0))))
        secs.append(ring)
    for a, b in zip(secs[:-1], secs[1:]):
        for k in range(8):
            bm.faces.new((a[k], b[k], b[k + 1], a[k + 1]))
    rp = mesh_obj("rampa", bm, amarelo, C, smooth=True)
    sol = rp.modifiers.new("s", "SOLIDIFY"); sol.thickness = 0.18
    with bpy.context.temp_override(object=rp, active_object=rp):
        bpy.ops.object.modifier_apply(modifier="s")
    o.append(rp)
    for y, z in ((0.5, 4.9), (-6.2, 0.6)):
        o.append(box("pr", (x - 0.15, y - 0.15, 0), (x + 0.15, y + 0.15, z), azul_p, C))
    juntar("ie_escorregador", o, x); x += 10

    # 8) pneu
    bm = bmesh.new()
    t = bmesh.ops.create_circle(bm, segments=32, radius=1.6)
    me = bpy.data.meshes.new("pneu"); bm.to_mesh(me); bm.free()
    pn = bpy.data.objects.new("pneu", me); C.objects.link(pn)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.55, minor_radius=0.6, major_segments=32, minor_segments=12, location=(x, 0, 0))
    tor = bpy.context.object
    tor.data.transform(Matrix.Translation((0, 0, 0.6)))
    for c in tor.users_collection: c.objects.unlink(tor)
    C.objects.link(tor); tor.data.materials.append(borracha); tor.name = "ie_pneu"
    bpy.data.objects.remove(pn)
    x += 7

    # 9) caixote de feira (ripas)
    o = []
    for z in (0.15, 0.95, 1.75):
        for sy in (-1, 1):
            o.append(box("r", (x - 2.0, sy * 1.35 - 0.08, z), (x + 2.0, sy * 1.35 + 0.08, z + 0.55), mad, C, bev=0.03))
        for sx in (-1, 1):
            o.append(box("r", (x + sx * 1.95 - 0.08, -1.35, z), (x + sx * 1.95 + 0.08, 1.35, z + 0.55), mad, C, bev=0.03))
    for k in range(5):
        o.append(box("f", (x - 2.0 + k * 0.85, -1.35, 0), (x - 1.4 + k * 0.85, 1.35, 0.15), mad, C))
    for sx in (-1, 1):
        for sy in (-1, 1):
            o.append(box("q", (x + sx * 1.85 - 0.18, sy * 1.25 - 0.18, 0), (x + sx * 1.85 + 0.18, sy * 1.25 + 0.18, 2.4), mad_esc, C))
    juntar("ie_caixote", o, x); x += 8

    # 10) placa de isopor
    juntar("ie_isopor", [box("i", (x - 2.4, -1.6, 0), (x + 2.4, 1.6, 0.6), isopor, C, bev=0.08)], x); x += 8

    # 11) boia de câmara de ar (preta, remendo vermelho)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.9, minor_radius=0.75, major_segments=36, minor_segments=14, location=(x, 0, 0.75))
    bo = bpy.context.object
    for c in bo.users_collection: c.objects.unlink(bo)
    C.objects.link(bo); bo.data.materials.append(borracha); bo.name = "ie_boia"
    rem = box("rem", (x + 1.6, -0.5, 1.2), (x + 2.3, 0.5, 1.55), vermelho, C, bev=0.1)
    juntar("ie_boia", [bo, rem], x)


construir(C)
# grade 4 x 3 para a revisão e para achar os itens (origem de cada um no ponto da grade)
for k, ob in enumerate(sorted(C.objects, key=lambda o: o.location.x)):
    ob.location = ((k % 4) * 10.0, -(k // 4) * 12.0, 0)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
