"""seletor_cinto: cinto com seletor de velocidade redondo e digital (episódio do seletor de velocidade).
Uso: blender -b --factory-startup --python scripts/rascunho/seletor_cinto.py -- [--saida ...] [--ref]
No espaço do avatar R6 (de pé na origem, frente −Y): cinto na cintura (z 1,98–2,24), seletor na frente (centro z 2,11).
- `sel_roda`: aro laranja giratório com serrilha e marca de latão; origem no centro, eixo Y (gire em Y no Blender).
- `sel_tela`: disco com UV 0..1 virado para −Y; o número vai como textura (canvas) no three.js.
- `sel_led_1..12`: um material por LED (emissivo 0 apagado / ~5 aceso); arco de 300° no sentido horário a partir de
  baixo-esquerda; 11 e 12 vermelhos. Acenda de 1 até o nível atual.
- `sel_trava_a/b` (+ `sel_cadeado`, filho da a): trava de latão do Léo, origem no ponto de quebra; esconda na multidão.
--ref acrescenta, fora da coleção, um avatar de blocos e o número "1" na tela, só para a revisão."""
import bpy, os, sys, argparse, math
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "seletor_cinto"
NOME_COLECAO = "PROP_SELETOR_CINTO"
CATALOGO = "Props/Personagem"
DESCRICAO = "Cinto com seletor redondo digital: aro laranja giratório serrilhado, tela redonda para o número, 12 LEDs (11-12 vermelhos) e trava de latão quebrável"
TAGS = ("seletor", "cinto", "velocidade")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida"); ap.add_argument("--ref", action="store_true")
A = ap.parse_args(argv)
SAIDA = A.saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

ZC = 2.11          # centro do seletor (altura da cintura)
YF = -0.53         # frente do cinto
RR = 0.44          # raio externo do aro


def to_mesh(ob):
    """Converte texto em malha (o GLB leva só malha)."""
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


def disco_uv(name, r, y, z, mat, c, seg=48):
    """Disco no plano XZ virado para −Y, com UV 0..1 (para a tela do número no three.js)."""
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    vs = [bm.verts.new((r * math.cos(a), y, z + r * math.sin(a))) for a in [k * math.tau / seg for k in range(seg)]]
    f = bm.faces.new(list(reversed(vs)))
    for lp in f.loops:
        co = lp.vert.co
        lp[uv].uv = (0.5 + co.x / (2 * r), 0.5 + (co.z - z) / (2 * r))
    return mesh_obj(name, bm, mat, c)


def anel(name, r0, r1, d, mat, c, seg=64):
    """Anel (cilindro com furo) com eixo em Z local, centrado na origem."""
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=False, segments=seg, radius=r1)
    bmesh.ops.create_circle(bm, cap_ends=False, segments=seg, radius=r0)
    vs = list(bm.verts)
    ext = bmesh.ops.bridge_loops(bm, edges=bm.edges)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, -d / 2))
    r = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])
    bmesh.ops.translate(bm, verts=[v for v in r["geom"] if isinstance(v, bmesh.types.BMVert)], vec=(0, 0, d))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat, c)


def construir(C):
    couro = mat_flat("sel_couro", (0.13, 0.075, 0.045), rough=0.62, noise=0.15)
    costura = mat_flat("sel_costura", (0.72, 0.55, 0.32), rough=0.7)
    base = mat_flat("sel_base", (0.09, 0.10, 0.12), rough=0.35, metal=0.5)
    aro = mat_flat("sel_aro", (0.92, 0.40, 0.08), rough=0.35, coat=0.3)
    serr = mat_flat("sel_serrilha", (0.16, 0.17, 0.19), rough=0.4, metal=0.6)
    latao = mat_flat("sel_latao", (0.78, 0.55, 0.20), rough=0.32, metal=1.0)
    tela = mat_flat("sel_tela", (0.02, 0.025, 0.03), rough=0.15, coat=1.0, emit=(1.0, 0.45, 0.08), emit_str=0.05)
    moldura = mat_flat("sel_moldura", (0.55, 0.57, 0.60), rough=0.3, metal=0.9)

    # --- correia: laço em volta da cintura
    X, Y, z0, z1, t = 1.03, 0.53, 1.98, 2.24, 0.05
    tiras = [((-X, -Y, z0), (X, -Y + t, z1)), ((-X, Y - t, z0), (X, Y, z1)),
             ((-X, -Y, z0), (-X + t, Y, z1)), ((X - t, -Y, z0), (X, Y, z1))]
    boxes("sel_cinto", tiras, couro, C, bev=0.015)
    cost = []
    for zz in (z0 + 0.035, z1 - 0.035):
        cost += [((-X + 0.02, -Y - 0.004, zz - 0.006), (X - 0.02, -Y + 0.002, zz + 0.006)),
                 ((-X + 0.02, Y - 0.002, zz - 0.006), (X - 0.02, Y + 0.004, zz + 0.006))]
    boxes("sel_costura", cost, costura, C)
    pas = [((sx * 0.78 - 0.06, -Y - 0.03, z0 - 0.04), (sx * 0.78 + 0.06, -Y + 0.01, z1 + 0.04)) for sx in (-1, 1)]
    pas += [((sx * 0.5 - 0.06, Y - 0.01, z0 - 0.04), (sx * 0.5 + 0.06, Y + 0.03, z1 + 0.04)) for sx in (-1, 1)]
    boxes("sel_passadores", pas, couro, C, bev=0.012)

    # --- base redonda presa no cinto
    yb = YF - 0.01
    b = cyl("sel_base", 0, 0, 0, 0.10, RR + 0.06, RR + 0.04, base, C, seg=64)
    b.rotation_euler = (math.pi / 2, 0, 0); b.location = (0, yb, ZC)
    bevel(b, 0.02, 2)
    yf = yb - 0.10            # frente da base

    # --- aro giratório (origem no centro, eixo Y): anel laranja + serrilha + marca de pegada
    roda = anel("sel_roda", RR - 0.09, RR, 0.12, aro, C)
    roda.rotation_euler = (math.pi / 2, 0, 0); roda.location = (0, yf - 0.06, ZC)
    bevel(roda, 0.02, 2)
    ser = []
    for k in range(40):
        ob = box(f"_s{k}", (-0.016, RR - 0.012, -0.05), (0.016, RR + 0.022, 0.05), serr, C)
        ob.rotation_euler = (0, 0, k * math.tau / 40); ser.append(ob)
    for o in ser:
        o.data.transform(o.matrix_basis); o.matrix_basis.identity()
    s = join(ser, "sel_roda_serrilha"); s.parent = roda
    mk = box("sel_roda_marca", (-0.025, RR - 0.085, 0.055), (0.025, RR - 0.01, 0.075), latao, C, bev=0.008)
    mk.parent = roda

    # --- moldura fixa, anel de 12 LEDs e tela redonda
    mo = anel("sel_moldura", RR - 0.17, RR - 0.09, 0.05, moldura, C)
    mo.rotation_euler = (math.pi / 2, 0, 0); mo.location = (0, yf - 0.03, ZC)
    rl = RR - 0.13
    for k in range(1, 13):
        phi = math.radians(-150 + (k - 1) * 300 / 11)      # arco de 300° com a abertura embaixo
        col = (1.0, 0.12, 0.05) if k > 10 else (1.0, 0.55, 0.10)
        ml = mat_flat(f"sel_led_{k}", (0.15, 0.1, 0.08), rough=0.3, emit=col, emit_str=0.0)
        sphere(f"sel_led_{k}", (rl * math.sin(phi), yf - 0.06, ZC + rl * math.cos(phi)), 0.022, ml, C, sub=2,
               scale=(1, 0.5, 1))
    tl = disco_uv("sel_tela", RR - 0.17, yf - 0.035, ZC, tela, C)
    # trava de latão (Léo): grampo por cima do aro, no alto à esquerda, com cadeado; 2 peças
    ang = math.radians(-35)
    cx, cz = (RR - 0.02) * math.sin(ang), ZC + (RR - 0.02) * math.cos(ang)
    ty0, ty1 = yf - 0.15, yf
    ta = box("sel_trava_a", (cx - 0.08, ty0, cz - 0.04), (cx, ty1, cz + 0.12), latao, C, bev=0.012)
    tb = box("sel_trava_b", (cx, ty0, cz - 0.04), (cx + 0.08, ty1, cz + 0.12), latao, C, bev=0.012)
    cad = box("sel_cadeado", (cx - 0.055, ty0 - 0.04, cz + 0.13), (cx + 0.055, ty0 + 0.02, cz + 0.25), latao, C, bev=0.02)
    arco = tube("sel_cadeado_arco", [(cx - 0.03, ty0 - 0.01, cz + 0.24), (cx - 0.03, ty0 - 0.01, cz + 0.31),
                                    (cx + 0.03, ty0 - 0.01, cz + 0.31), (cx + 0.03, ty0 - 0.01, cz + 0.24)],
                0.012, serr, C)
    p = (cx, (ty0 + ty1) / 2, cz + 0.04)
    for o in (ta, tb):
        o.data.transform(Matrix.Translation((-p[0], -p[1], -p[2])))
        o.location = p
    for o in (cad, arco):
        o.parent = ta
        o.matrix_parent_inverse = Matrix.Translation((-p[0], -p[1], -p[2]))
    return yf


YFR = construir(C)
if A.ref:   # só para a revisão: avatar de referência em blocos (fora da coleção do asset)
    sc = bpy.context.scene.collection
    gm = mat_flat("_ref_cinza", (0.55, 0.55, 0.58), rough=0.7)
    for n, mn, mx in [("_ref_tronco", (-1, -0.5, 2.0), (1, 0.5, 4.0)), ("_ref_perna_e", (0.01, -0.49, 0.45), (0.99, 0.49, 2.0)),
                      ("_ref_perna_d", (-0.99, -0.49, 0.45), (-0.01, 0.49, 2.0))]:
        box(n, mn, mx, gm, sc, bev=0.1)
    ln = mat_flat("_ref_numero", (1.0, 0.55, 0.12), emit=(1.0, 0.5, 0.1), emit_str=6.0)
    t = text_obj("_ref_numero", "1", 0.3, (0, YFR - 0.04, ZC), (math.pi / 2, 0, 0), ln, sc, font=sans_font(), extrude=0.002)
    for k in (1,):
        for nd in bpy.data.materials["sel_led_%d" % k].node_tree.nodes:
            if nd.type == "BSDF_PRINCIPLED":
                nd.inputs["Emission Strength"].default_value = 5.0
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
