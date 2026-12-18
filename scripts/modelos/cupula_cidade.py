"""Cúpula de vidro escuro sobre a cidade (episódio "Não acredite nas estátuas").
Centro = centro da praca_festival (mesma origem). Porta para -Y (sul)."""
import bpy, os, sys, argparse, math, bmesh
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "cupula_cidade"
NOME_COLECAO = "CENARIO_CUPULA_CIDADE"
CATALOGO = "Cenarios"
DESCRICAO = "Cúpula de vidro escuro (semiesfera de raio 170) sobre a cidade, inteiriça (sem nervuras), base de concreto, postes de luz e portão ao sul. Mesma origem da praca_festival."
TAGS = ("cupula", "vidro", "cidade", "portao")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

R, H = 170.0, 170.0         # semiesfera: raio = altura
GATE_AZ = -math.pi / 2      # portão ao sul (-Y)
SUN = Vector((-0.30, 0.35, -0.89)).normalized()   # direção sol -> chão (frestas)


def surf(az, phi, off=0.0):
    p = Vector((R * math.cos(phi) * math.cos(az), R * math.cos(phi) * math.sin(az), H * math.sin(phi)))
    if off:
        n = Vector((p.x / R ** 2, p.y / R ** 2, p.z / H ** 2)).normalized()
        p = p - n * off       # off>0 = para dentro
    return p


def seg_cyl(bm, a, b, r, n=8):
    d = b - a; L = d.length
    if L < 1e-4:
        return
    z = d.normalized(); x = z.orthogonal().normalized(); y = z.cross(x)
    ring = []
    for p0 in (a, b):
        ring.append([bm.verts.new(p0 + (x * math.cos(2 * math.pi * i / n) + y * math.sin(2 * math.pi * i / n)) * r) for i in range(n)])
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((ring[0][i], ring[0][j], ring[1][j], ring[1][i]))


def obox(bm, c, sx, sy, sz, rz):
    t = bmesh.ops.create_cube(bm, size=1.0)
    M = Matrix.Translation(Vector(c)) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Diagonal((sx, sy, sz, 1))
    for v in t["verts"]:
        v.co = M @ v.co


def angdiff(a, b):
    return abs((a - b + math.pi) % (2 * math.pi) - math.pi)


def construir(C):
    vidro = mat_flat("cup_vidro", (0.018, 0.022, 0.026), rough=0.05, metal=0.3, alpha=0.62, spec=0.9, coat=1.0)
    aco = mat_pbr("cup_aco", "metal_plate", tile=4, tint=(0.16, 0.18, 0.2), tint_fac=0.75)
    conc = mat_pbr("cup_concreto", "concrete", tile=6, val=0.9)
    porta_m = mat_pbr("cup_porta_chapa", "metal_plate", tile=4, tint=(0.2, 0.22, 0.24), tint_fac=0.6)
    amarelo = mat_flat("cup_faixa_amarela", (0.95, 0.72, 0.05), rough=0.5)
    preto = mat_flat("cup_faixa_preta", (0.03, 0.03, 0.03), rough=0.6)
    lampada = mat_flat("cup_lampada", (1.0, 0.95, 0.85), emit=(1.0, 0.92, 0.8), emit_str=8.0)
    placa = mat_flat("cup_placa_face", (0.92, 0.9, 0.84), rough=0.7)

    # --- vidro (meia esfera achatada, com o vão do portão) ---
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=64, radius=1.0)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context="VERTS")
    for v in bm.verts:
        v.co = Vector((v.co.x * R, v.co.y * R, v.co.z * H))
    cut = [f for f in bm.faces if (lambda c: angdiff(math.atan2(c.y, c.x), GATE_AZ) < math.radians(5.2) and c.z < 34)(f.calc_center_median())]
    bmesh.ops.delete(bm, geom=cut, context="FACES")
    mesh_obj("cup_vidro", bm, vidro, C, smooth=True)

    # --- base de concreto: anel + contrafortes ---
    bm = bmesh.new()
    N = 144
    for i in range(N):
        a0, a1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
        if angdiff((a0 + a1) / 2, GATE_AZ) < math.radians(5.2):
            continue
        q = []
        for r_, z_ in ((R - 2.5, 0), (R + 3.0, 0), (R + 3.0, 7), (R - 2.5, 7)):
            q.append((r_, z_))
        vs0 = [bm.verts.new((r_ * math.cos(a0), r_ * math.sin(a0), z_)) for r_, z_ in q]
        vs1 = [bm.verts.new((r_ * math.cos(a1), r_ * math.sin(a1), z_)) for r_, z_ in q]
        for j in range(4):
            jj = (j + 1) % 4
            bm.faces.new((vs0[j], vs0[jj], vs1[jj], vs1[j]))
    for k in range(48):
        az = 2 * math.pi * (k + 0.5) / 48
        if angdiff(az, GATE_AZ) < math.radians(9):
            continue
        obox(bm, (math.cos(az) * (R + 5), math.sin(az) * (R + 5), 5.5), 6, 2.4, 11, az)
    mesh_obj("cup_base", bm, conc, C)

    # --- portão (vestíbulo de concreto + 2 folhas de aço) ---
    y0, y1 = -(R - 9), -(R + 10)
    boxes("cup_portico", [
        ((-17, y1, 0), (-11, y0, 36)), ((11, y1, 0), (17, y0, 36)),      # pilares/paredes laterais
        ((-17, y1, 29), (17, y0, 36)),                                   # verga
        ((-19, y1 - 1.5, 34), (19, y1 + 2, 38)),                         # cornija externa
        ((-18, y1 - 2, 0), (-15, y1 + 2, 34)), ((15, y1 - 2, 0), (18, y1 + 2, 34)),
    ], conc, C, bev=0.25)
    bm = bmesh.new()
    for i in range(12):            # faixas zebradas na verga (externa)
        x0 = -11 + i * (22 / 12)
        obox(bm, (x0 + 0.9, y1 - 0.15, 27.2), 1.8, 0.3, 3.2, 0)
    ob = mesh_obj("cup_faixa_preta", bm, preto, C)
    box("cup_faixa_fundo", (-11, y1 - 0.12, 25.6), (11, y1 + 0.1, 28.8), amarelo, C)
    for lado, sx in (("e", -1), ("d", 1)):
        hinge = Vector((sx * 11.0, y1 + 1.5, 0))
        bm = bmesh.new()
        obox(bm, (-sx * 5.5, 0, 12.75), 11.0, 1.2, 25.5, 0)          # chapa
        for z in (4, 10, 16, 22):
            obox(bm, (-sx * 5.5, -0.75, z), 10.4, 0.35, 0.8, 0)     # reforços
        obox(bm, (-sx * 5.5, -0.75, 12.75), 0.8, 0.35, 24.5, 0)
        mesh_obj("cup_porta_folha_" + lado, bm, porta_m, C, loc=hinge)
    # placa da regra (lado de dentro, frente +Y): UV 0..1
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    vs = [bm.verts.new(p) for p in ((-9, y0 + 0.2, 30), (9, y0 + 0.2, 30), (9, y0 + 0.2, 35), (-9, y0 + 0.2, 35))]
    f = bm.faces.new((vs[1], vs[0], vs[3], vs[2]))
    for l, u in zip(f.loops, ((1, 0), (0, 0), (0, 1), (1, 1))):
        l[uv].uv = u
    mesh_obj("cup_placa_porta_face", bm, placa, C)
    box("cup_placa_moldura", (-9.6, y0 - 0.2, 29.4), (9.6, y0 + 0.1, 35.6), aco, C, bev=0.1)

    # --- postes de luz na base (por dentro) ---
    for k in range(16):
        az = 2 * math.pi * (k + 0.25) / 16
        if angdiff(az, GATE_AZ) < 0.2:
            continue
        x, y = math.cos(az) * (R - 6), math.sin(az) * (R - 6)
        cyl(f"cup_poste_{k}", x, y, 0, 12, 0.35, 0.3, aco, C, seg=10)
        sphere(f"cup_luz_{k}", (x, y, 12.6), 0.9, lampada, C, sub=2)

    # --- câmeras ---
    CC = coll("CAM_CUPULA_CIDADE")
    def cam(nome, pos, alvo, lens=24):
        cd = bpy.data.cameras.new(nome); cd.lens = lens; cd.clip_end = 3000
        o = bpy.data.objects.new(nome, cd); o.location = pos
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        CC.objects.link(o)
    cam("cam_cup_aerea_fora", (-260, -330, 170), (0, 0, 35))
    cam("cam_cup_praca_olhando_cima", (-6, -40, 3), (0, 40, 120), 18)
    cam("cam_cup_porta_dentro", (0, -120, 5), (0, -170, 18), 28)
    cam("cam_cup_porta_fora", (12, -235, 6), (0, -175, 16), 28)
    cam("cam_cup_coroa", (-30, -20, 6), (0, 0, 170), 20)


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
