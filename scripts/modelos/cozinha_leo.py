"""Cozinha da casa do Léo (porta `cz_porta`: origem na dobradiça em x 12, aberta encostada na parede; feche girando −π em Z)
 (episódio "A muralha"). Origem no centro do piso, paredes em x ±18 e y ±14, pé-direito 16.
Porta para a rua na parede -Y (x 6..12), janela na parede +X, armário alto na parede -X (Tobias sobe nele),
mesa solta (`cz_mesa`, vira de cabeça para baixo e boia), vassoura solta (`cz_vassoura`)."""
import bpy, os, sys, argparse, math, bmesh, random
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "cozinha_leo"
NOME_COLECAO = "CENARIO_COZINHA_LEO"
CATALOGO = "Cenarios"
DESCRICAO = ("Cozinha de casa (36 x 28 x 16): piso de lajota, paredes creme com faixa de azulejo, bancada com pia e fogão, "
             "geladeira, guarda-louça alto (topo z 8,5), mesa de madeira e 4 cadeiras soltas, vassoura solta, porta para a "
             "rua (-Y) com calçada e casas em frente, janela (+X), luminária pendente, prateleiras, panelas e teto removível.")
TAGS = ("cozinha", "casa", "interior", "mesa", "enchente")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
rnd = random.Random(5)
LX, LY, H = 18.0, 14.0, 16.0


def solto(nome, partes, mat_por_parte, origem):
    """Junta caixas (mn, mx, idx_mat, bev) num objeto com origem em 'origem' (para animar)."""
    objs = []
    for k, (mn, mx, mi, bv) in enumerate(partes):
        objs.append(box(f"{nome}_p{k}", mn, mx, mat_por_parte[mi], C, bev=bv))
    for o in objs:
        for m in o.modifiers:
            bpy.context.view_layer.objects.active = o
    ob = join(objs, nome)
    org = Vector(origem)
    me = ob.data
    for v in me.vertices:
        v.co += ob.location - org if False else Vector()
    # mover origem
    mw = ob.matrix_world.copy()
    me.transform(Matrix.Translation(-org) @ mw)
    ob.matrix_world = Matrix.Translation(org)
    return ob


def construir(C):
    piso = mat_pbr("cz_lajota", "red_brick_pavers", tile=5, tint=(0.95, 0.7, 0.55), tint_fac=0.45)
    parede = mat_flat("cz_parede", (0.95, 0.86, 0.64), rough=0.85, noise=0.05, noise_scale=1.5)
    teto_m = mat_pbr("cz_teto", "white_plaster_rough_01", tile=6, val=1.05)
    azulejo = mat_flat("cz_azulejo", (0.78, 0.9, 0.9), rough=0.3, spec=0.6, noise=0.06)
    rejunte = mat_flat("cz_rejunte", (0.88, 0.88, 0.85), rough=0.8)
    madeira = mat_flat("cz_madeira", (0.62, 0.38, 0.2), rough=0.55, noise=0.08, noise_scale=2.0)
    madeira_esc = mat_flat("cz_madeira_escura", (0.36, 0.2, 0.11), rough=0.55, noise=0.08, noise_scale=2.0)
    armario = mat_flat("cz_armario", (0.35, 0.6, 0.62), rough=0.5, noise=0.05)
    tampo = mat_flat("cz_granito", (0.16, 0.15, 0.15), rough=0.25, spec=0.7, noise=0.15, noise_scale=3)
    branco = mat_flat("cz_branco", (0.9, 0.89, 0.86), rough=0.4)
    creme = mat_flat("cz_geladeira", (0.93, 0.86, 0.66), rough=0.35, coat=0.3)
    inox = mat_flat("cz_inox", (0.7, 0.71, 0.72), rough=0.25, metal=0.9)
    preto = mat_flat("cz_preto", (0.04, 0.04, 0.04), rough=0.5)
    vidro = mat_flat("cz_vidro", (0.7, 0.82, 0.9), rough=0.05, alpha=0.15)
    panela = mat_flat("cz_cobre", (0.72, 0.38, 0.2), rough=0.3, metal=0.8)
    pano = mat_flat("cz_pano", (0.85, 0.2, 0.2), rough=0.9)
    lamp = mat_flat("cz_lampada", (1, 0.95, 0.8), emit=(1, 0.88, 0.65), emit_str=4.0)
    cupula = mat_flat("cz_cupula", (0.92, 0.42, 0.18), rough=0.5)
    verde = mat_flat("cz_verde", (0.2, 0.5, 0.18), rough=0.8)
    frutas = [mat_flat(n, c, rough=0.5) for n, c in (("cz_laranja", (0.95, 0.5, 0.08)), ("cz_maca", (0.75, 0.1, 0.08)), ("cz_banana", (0.95, 0.82, 0.2)))]
    ceu = mat_flat("cz_ceu", (0.45, 0.7, 0.95), rough=1.0, emit=(0.55, 0.78, 1.0), emit_str=0.8)
    asfalto = mat_pbr("cz_asfalto", "asphalt_02", tile=10)
    calcada = mat_pbr("cz_calcada", "concrete_pavement", tile=5)
    fach = mat_pbr("cz_fachada_rua", "white_plaster_rough_01", tile=6, tint=(0.75, 0.85, 0.7), tint_fac=0.7)

    # ---- piso, teto, paredes ----
    box("cz_piso", (-LX, -LY, -0.3), (LX, LY, 0), piso, C)
    box("cz_teto", (-LX - 0.6, -LY - 0.6, H), (LX + 0.6, LY + 0.6, H + 0.4), teto_m, C)
    PX0, PX1, PZ = 6.0, 12.0, 10.5             # porta -Y
    JY0, JY1, JZ0, JZ1 = -5.0, 5.0, 5.0, 11.5  # janela +X
    paredes = [((-LX - 0.6, LY, 0), (LX + 0.6, LY + 0.6, H)),
               ((-LX - 0.6, -LY - 0.6, 0), (PX0, -LY, H)), ((PX1, -LY - 0.6, 0), (LX + 0.6, -LY, H)), ((PX0, -LY - 0.6, PZ), (PX1, -LY, H)),
               ((-LX - 0.6, -LY, 0), (-LX, LY, H)),
               ((LX, -LY, 0), (LX + 0.6, JY0, H)), ((LX, JY1, 0), (LX + 0.6, LY, H)), ((LX, JY0, 0), (LX + 0.6, JY1, JZ0)), ((LX, JY0, JZ1), (LX + 0.6, JY1, H))]
    for k, (mn, mx) in enumerate(paredes):
        box(f"cz_parede_{k}", mn, mx, parede, C)
    boxes("cz_rodape", [((-LX, LY - 0.2, 0), (LX, LY, 0.6)), ((-LX, -LY, 0), (PX0, -LY + 0.2, 0.6)), ((PX1, -LY, 0), (LX, -LY + 0.2, 0.6)),
                        ((-LX, -LY, 0), (-LX + 0.2, LY, 0.6)), ((LX - 0.2, -LY, 0), (LX, LY, 0.6))], madeira_esc, C)
    # faixa de azulejos atrás da bancada (+Y), z 4..9
    specs = []
    for i in range(int(28 / 1.0)):
        for j in range(5):
            x = -14 + i * 1.0; z = 4.0 + j * 1.0
            specs.append(((x + 0.05, LY - 0.12, z + 0.05), (x + 0.95, LY - 0.02, z + 0.95)))
    boxes("cz_azulejos", specs, azulejo, C, bev=0.03)
    box("cz_rejunte", (-14, LY - 0.05, 4.0), (14, LY, 9.0), rejunte, C)

    # ---- bancada (+Y): armários, tampo, pia, fogão ----
    BY0, BY1 = LY - 3.2, LY
    box("cz_bancada_base", (-14, BY0 + 0.3, 0), (8, BY1, 3.4), armario, C, bev=0.06)
    box("cz_bancada_rodape", (-14, BY0 + 0.4, 0), (8, BY0 + 0.6, 0.4), preto, C)
    portas = []
    for k in range(7):
        x0 = -13.7 + k * 3.1
        portas.append(((x0, BY0 + 0.15, 0.6), (x0 + 2.9, BY0 + 0.32, 3.0)))
    boxes("cz_bancada_portas", portas, armario, C, bev=0.05)
    boxes("cz_puxadores", [((x0 + 2.3, BY0, 1.9), (x0 + 2.5, BY0 + 0.15, 2.7)) for (x0, _, _), _ in [((p[0][0], 0, 0), 0) for p in portas]], inox, C)
    box("cz_tampo", (-14.2, BY0, 3.4), (8.2, BY1, 3.75), tampo, C, bev=0.04)
    box("cz_cuba", (-6.5, BY0 + 0.6, 2.7), (-2.5, BY1 - 0.6, 3.76), inox, C, bev=0.05)
    tube("cz_torneira", [Vector((-4.5, LY - 0.5, 3.75)), Vector((-4.5, LY - 0.5, 5.6)), Vector((-4.5, LY - 1.6, 5.8)), Vector((-4.5, LY - 1.9, 5.2))], 0.12, inox, C)
    # fogão de 4 bocas entre bancada e geladeira
    box("cz_fogao", (8.4, BY0 + 0.2, 0), (12.4, BY1, 3.6), branco, C, bev=0.08)
    box("cz_fogao_porta", (8.7, BY0 + 0.05, 0.6), (12.1, BY0 + 0.25, 2.8), preto, C, bev=0.05)
    box("cz_fogao_puxador", (9.0, BY0 - 0.15, 2.5), (11.8, BY0 + 0.05, 2.65), inox, C)
    for x in (9.4, 11.4):
        for y in (BY0 + 0.9, BY0 + 2.3):
            cyl(f"cz_boca_{x}_{y:.0f}", x, y, 3.6, 3.75, 0.55, 0.55, preto, C, seg=16)
    cyl("cz_panela_fogao", 9.4, BY0 + 0.9, 3.75, 4.9, 0.8, 0.8, panela, C, seg=20)
    # geladeira retrô no canto +X +Y
    box("cz_geladeira", (12.8, LY - 3.6, 0), (17.6, LY - 0.2, 11.5), creme, C, bev=0.5)
    box("cz_geladeira_vinco", (12.85, LY - 3.65, 7.8), (17.55, LY - 3.5, 7.95), preto, C)
    box("cz_geladeira_puxador", (13.2, LY - 3.95, 5.2), (13.5, LY - 3.6, 7.4), inox, C, bev=0.05)
    # prateleira com potes e panelas penduradas acima da bancada
    box("cz_prateleira", (-13, LY - 1.4, 10.2), (-1, LY, 10.5), madeira, C, bev=0.04)
    for k in range(7):
        x = -12 + k * 1.6; hh = rnd.uniform(0.9, 1.5)
        cyl(f"cz_pote_{k}", x, LY - 0.7, 10.5, 10.5 + hh, 0.5, 0.5, vidro if k % 2 else frutas[k % 3], C, seg=14)
    tube("cz_barra_panelas", [Vector((1, LY - 0.6, 9.8)), Vector((7, LY - 0.6, 9.8))], 0.08, inox, C)
    for k, x in enumerate((1.8, 3.6, 5.6)):
        cyl(f"cz_panela_pend_{k}", x, LY - 0.8, 7.2 - k * 0.3, 8.0 - k * 0.3, 0.7 + k * 0.1, 0.7 + k * 0.1, panela, C, seg=18)
        tube(f"cz_gancho_{k}", [Vector((x, LY - 0.6, 9.8)), Vector((x, LY - 0.7, 8.0 - k * 0.3))], 0.05, inox, C)
    box("cz_pano_prato", (-8.5, BY0 - 0.06, 1.6), (-7.4, BY0 + 0.02, 3.3), pano, C, bev=0.04)

    # ---- guarda-louça alto na parede -X (Tobias sobe aqui; topo z 8,5) ----
    GX0, GX1, GY0, GY1 = -LX + 0.2, -LX + 3.6, -5.0, 5.0
    box("cz_armario_alto", (GX0, GY0, 0), (GX1, GY1, 8.5), madeira, C, bev=0.08)
    box("cz_armario_alto_topo", (GX0 - 0.1, GY0 - 0.3, 8.5), (GX1 + 0.35, GY1 + 0.3, 8.85), madeira_esc, C, bev=0.06)
    for k, (z0, z1) in enumerate(((0.5, 3.8), (4.3, 8.0))):
        for s in (-1, 1):
            y0, y1 = (GY0 + 0.3, -0.1) if s < 0 else (0.1, GY1 - 0.3)
            box(f"cz_armario_porta_{k}_{s}", (GX1, y0, z0), (GX1 + 0.18, y1, z1), madeira_esc if k == 0 else mat_flat("cz_vidro_armario", (0.55, 0.7, 0.78), rough=0.08, spec=0.8), C, bev=0.05)
            box(f"cz_armario_puxador_{k}_{s}", (GX1 + 0.18, -0.5 * s - 0.1, (z0 + z1) / 2 - 0.4), (GX1 + 0.35, -0.5 * s + 0.1, (z0 + z1) / 2 + 0.4), inox, C)
    for k in range(5):                                                        # pratos atrás do vidro
        cyl(f"cz_prato_{k}", 0, 0, 0, 0.12, 0.9, 0.9, branco, C, seg=20)
        o = C.objects[f"cz_prato_{k}"]; o.rotation_euler = (0, math.pi / 2, 0); o.location = (GX0 + 1.6, -3.6 + k * 1.8, 5.5)
    box("cz_armario_prateleira", (GX0 + 0.3, GY0 + 0.3, 4.6), (GX1 - 0.1, GY1 - 0.3, 4.75), madeira_esc, C)

    # ---- mesa e cadeiras soltas (centro) ----
    MX, MY = -2.0, -1.0
    mesa = [((-4.5, -2.8, 3.2), (4.5, 2.8, 3.6), 0, 0.08)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            mesa.append(((sx * 3.9 - 0.25, sy * 2.2 - 0.25, 0), (sx * 3.9 + 0.25, sy * 2.2 + 0.25, 3.2), 0, 0.05))
    mesa.append(((-3.9, -2.4, 2.7), (3.9, -2.2, 3.2), 0, 0.03)); mesa.append(((-3.9, 2.2, 2.7), (3.9, 2.4, 3.2), 0, 0.03))
    ob = solto("cz_mesa", [((a[0] + MX, a[1] + MY, a[2]), (b[0] + MX, b[1] + MY, b[2]), m, bv) for a, b, m, bv in mesa], [madeira], (MX, MY, 0))
    for k, (cx, cy, rz) in enumerate(((MX - 2, MY - 4.2, 0), (MX + 2, MY - 4.2, 0), (MX - 2, MY + 4.2, math.pi), (MX + 2, MY + 4.2, math.pi))):
        partes = [((-1.0, -1.0, 2.0), (1.0, 1.0, 2.3), 0, 0.05)]
        for sx in (-1, 1):
            for sy in (-1, 1):
                partes.append(((sx * 0.8 - 0.12, sy * 0.8 - 0.12, 0), (sx * 0.8 + 0.12, sy * 0.8 + 0.12, 2.0), 0, 0.03))
        partes.append(((-1.0, -1.05, 2.3), (1.0, -0.8, 5.0), 0, 0.05))   # encosto do lado -Y local
        objs = []
        for j, (a, b, m, bv) in enumerate(partes):
            objs.append(box(f"cz_cad_{k}_{j}", a, b, madeira_esc, C, bev=bv))
        o = join(objs, f"cz_cadeira_{k}")
        o.location = (cx, cy, 0); o.rotation_euler = (0, 0, rz)
    # toalha, fruteira e copos na mesa
    box("cz_toalha", (MX - 3.0, MY - 1.6, 3.6), (MX + 3.0, MY + 1.6, 3.65), mat_flat("cz_toalha", (0.95, 0.92, 0.85), rough=0.9), C)
    cyl("cz_fruteira", MX, MY, 3.65, 4.2, 1.1, 1.5, madeira_esc, C, seg=20)
    for k in range(6):
        a = k * 1.05
        sphere(f"cz_fruta_{k}", (MX + 0.7 * math.cos(a), MY + 0.7 * math.sin(a), 4.45), 0.42, frutas[k % 3], C, sub=2)
    # tapete perto da porta
    box("cz_tapete", (PX0 - 0.5, -LY + 0.3, 0), (PX1 + 0.5, -LY + 3.3, 0.06), mat_flat("cz_tapete", (0.55, 0.3, 0.2), rough=0.95, noise=0.2), C)

    # ---- vassoura solta encostada na parede -Y (origem na ponta do cabo, no chão) ----
    vb = bmesh.new()
    t = bmesh.ops.create_cone(vb, cap_ends=True, segments=8, radius1=0.12, radius2=0.12, depth=7.0)
    for v in t["verts"]:
        v.co.z += 3.5 + 1.2
    me = bpy.data.meshes.new("cz_vassoura_cabo"); vb.to_mesh(me); vb.free()
    cabo = bpy.data.objects.new("cz_vassoura_cabo", me); C.objects.link(cabo); me.materials.append(madeira)
    cerdas = box("cz_vassoura_cerdas", (-1.0, -0.25, 0), (1.0, 0.25, 1.3), mat_flat("cz_cerdas", (0.85, 0.7, 0.3), rough=0.95), C, bev=0.08)
    base = box("cz_vassoura_base", (-1.1, -0.3, 1.1), (1.1, 0.3, 1.5), mat_flat("cz_vassoura_base", (0.2, 0.45, 0.8), rough=0.5), C, bev=0.06)
    vs = join([cabo, cerdas, base], "cz_vassoura")
    vs.location = (2.0, -LY + 1.6, 0); vs.rotation_euler = (0.12, 0, 0)

    # ---- luminária pendente sobre a mesa ----
    cyl("cz_pendente_fio", MX, MY, H - 4, H, 0.05, 0.05, preto, C, seg=6)
    cyl("cz_pendente_cupula", MX, MY, H - 5.2, H - 4, 2.0, 0.6, cupula, C, seg=28)
    sphere("cz_pendente_lampada", (MX, MY, H - 5.1), 0.45, lamp, C, sub=2)

    # ---- janela (+X) ----
    boxes("cz_janela_caixilho", [((LX - 0.2, JY0, JZ0), (LX + 0.7, JY1, JZ0 + 0.3)), ((LX - 0.2, JY0, JZ1 - 0.3), (LX + 0.7, JY1, JZ1)),
                                 ((LX - 0.2, JY0, JZ0), (LX + 0.7, JY0 + 0.3, JZ1)), ((LX - 0.2, JY1 - 0.3, JZ0), (LX + 0.7, JY1, JZ1)),
                                 ((LX - 0.1, -0.15, JZ0), (LX + 0.5, 0.15, JZ1))], branco, C, bev=0.04)
    box("cz_janela_vidro", (LX + 0.25, JY0, JZ0), (LX + 0.3, JY1, JZ1), vidro, C)
    box("cz_peitoril", (LX - 0.8, JY0 - 0.5, JZ0 - 0.3), (LX + 0.2, JY1 + 0.5, JZ0), branco, C, bev=0.05)
    cyl("cz_vaso_janela", LX - 0.5, 2.5, JZ0, JZ0 + 1.0, 0.45, 0.35, frutas[0], C, seg=14)
    for k in range(6):
        sphere(f"cz_folha_janela_{k}", (LX - 0.5 + 0.3 * math.cos(k), 2.5 + 0.3 * math.sin(k), JZ0 + 1.4), 0.4, verde, C, sub=1)
    # calendário e relógio
    box("cz_calendario", (-LX + 0.02, 8.0, 7.0), (-LX + 0.12, 10.2, 10.0), mat_flat("cz_calendario", (0.95, 0.95, 0.92), rough=0.8), C)
    box("cz_calendario_topo", (-LX + 0.02, 8.0, 9.2), (-LX + 0.14, 10.2, 10.0), pano, C)
    cyl("cz_relogio", 0, 0, -0.1, 0.1, 1.0, 1.0, branco, C, seg=28)
    o = C.objects["cz_relogio"]; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (-2, -LY + 0.15, 12.5)

    # ---- lá fora: calçada, rua e casas em frente (vistas pela porta e pela janela) ----
    box("cz_calcada_fora", (-60, -LY - 14, -0.3), (60, -LY - 0.6, 0.3), calcada, C)
    box("cz_rua_fora", (-60, -LY - 38, -0.4), (60, -LY - 14, -0.1), asfalto, C)
    box("cz_calcada_frente", (-60, -LY - 48, -0.3), (60, -LY - 38, 0.3), calcada, C)
    for k in range(5):
        x0 = -55 + k * 23
        box(f"cz_casa_frente_{k}", (x0, -LY - 70, 0), (x0 + 20, -LY - 49, 14 + (k % 2) * 4), fach, C)
        for j in range(3):
            box(f"cz_casa_frente_{k}_jan_{j}", (x0 + 2 + j * 6, -LY - 48.9, 6), (x0 + 5.5 + j * 6, -LY - 48.8, 10), mat_flat("cz_janela_fora", (0.15, 0.2, 0.25), rough=0.2), C)
    box("cz_quintal", (LX + 0.6, -40, -0.3), (80, 40, 0), mat_pbr("cz_grama", "leafy_grass", tile=8), C)
    box("cz_muro_quintal", (LX + 22, -30, 0), (LX + 23, 30, 6), parede, C)
    box("cz_ceu_frente", (-140, -LY - 120, -5), (140, -LY - 119, 90), ceu, C)
    box("cz_ceu_lado", (LX + 90, -100, -5), (LX + 91, 100, 90), ceu, C)
    # porta: folha aberta para dentro (origem na dobradiça, x 6)
    pf = box("cz_porta", (0, -0.1, 0), (5.8, 0.1, 10.3), madeira, C, bev=0.05)
    pf.location = (PX1, -LY + 0.35, 0); pf.rotation_euler = (0, 0, 0)
    boxes("cz_batente", [((PX0 - 0.3, -LY - 0.7, 0), (PX0, -LY + 0.1, PZ)), ((PX1, -LY - 0.7, 0), (PX1 + 0.3, -LY + 0.1, PZ)),
                         ((PX0 - 0.3, -LY - 0.7, PZ), (PX1 + 0.3, -LY + 0.1, PZ + 0.3))], branco, C, bev=0.03)

    CC = coll("CAM_COZINHA_LEO")
    def cam(nome, pos, alvo, lens=24):
        cd = bpy.data.cameras.new(nome); cd.lens = lens; cd.clip_end = 1000
        o = bpy.data.objects.new(nome, cd); o.location = pos
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        CC.objects.link(o)
    cam("cam_cz_porta", (9, -LY + 1.5, 6), (-8, 6, 5), 18)
    cam("cam_cz_armario", (2, 4, 5), (-LX + 2, 0, 9), 20)
    cam("cam_cz_mesa", (10, -9, 9), (MX, MY, 3), 22)
    cam("cam_cz_bancada", (-4, -6, 6), (0, LY, 5), 20)
    cam("cam_cz_fora", (9, -LY - 25, 6), (9, -LY, 6), 22)


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
