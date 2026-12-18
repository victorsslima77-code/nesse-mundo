"""Sala do telão (sala de transmissão no alto da torre da prefeitura): púlpito com fundo "PREFEITURA" onde o prefeito
grava, câmera no tripé apontada para ele, mesa de controle com monitores e a ALAVANCA DO PORTÃO da cúpula, janela para a
praça, letreiro AO VIVO e a boca do duto de ar por onde o Léo entra. Origem no centro do piso; janela em -Y."""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "sala_telao"
NOME_COLECAO = "CENARIO_SALA_TELAO"
CATALOGO = "Cenarios"
DESCRICAO = "Sala de transmissão da prefeitura (16 × 12 × 6,5): púlpito com fundo, câmera no tripé, mesa com monitores e alavanca do portão, janela para a praça, AO VIVO e duto."
TAGS = ("sala", "telao", "transmissao", "camera", "prefeitura", "alavanca")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
X, Y, HT = 8.0, 6.0, 6.5


def tela_uv(nome, x0, x1, y, z0, z1, mat, frente=-1):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    vs = [bm.verts.new(p) for p in ((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1))]
    f = bm.faces.new(vs if frente < 0 else vs[::-1])
    for l, u in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1)) if frente < 0 else ((0, 1), (1, 1), (1, 0), (0, 0))):
        l[uv].uv = u
    return mesh_obj(nome, bm, mat, C)


def construir(C):
    parede = mat_pbr("st_parede", "white_plaster_rough_01", tile=4, tint=(0.86, 0.82, 0.74), tint_fac=0.4)
    piso = mat_pbr("st_piso", "plank_flooring", tile=4)
    madeira = mat_pbr("st_madeira", "dark_wooden_planks", tile=2)
    metal = mat_flat("st_metal", (0.18, 0.19, 0.2), rough=0.4, metal=0.8)
    preto = mat_flat("st_preto", (0.03, 0.03, 0.035), rough=0.5)
    tela = mat_flat("st_monitor", (0.04, 0.07, 0.1), rough=0.2, emit=(0.25, 0.5, 0.85), emit_str=1.5)
    vidro = mat_flat("st_vidro", (0.6, 0.75, 0.85), rough=0.05, alpha=0.18, spec=0.9)
    vermelho = mat_flat("st_vermelho", (0.85, 0.08, 0.06), rough=0.4)
    aovivo = mat_flat("st_ao_vivo", (1.0, 0.12, 0.08), emit=(1.0, 0.1, 0.06), emit_str=6.0)
    fundo = mat_flat("st_fundo_azul", (0.06, 0.16, 0.38), rough=0.6)
    dourado = mat_flat("st_dourado", (0.85, 0.66, 0.2), rough=0.35, metal=0.8)
    verde = mat_flat("st_verde", (0.1, 0.55, 0.25), rough=0.5)
    duto = mat_flat("st_duto_grade", (0.35, 0.36, 0.37), rough=0.4, metal=0.7)
    escuro = mat_flat("st_duto_escuro", (0.01, 0.01, 0.01), rough=1.0)
    # caixa da sala (parede da janela em -Y com vão)
    box("st_piso", (-X - .3, -Y - .3, -.3), (X + .3, Y + .3, 0), piso, C)
    box("st_teto", (-X - .3, -Y - .3, HT), (X + .3, Y + .3, HT + .3), parede, C)
    boxes("st_paredes", [((-X - .3, -Y, 0), (-X, Y, HT)), ((X, -Y, 0), (X + .3, Y, HT)), ((-X, Y, 0), (X, Y + .3, HT)),
                         ((-X, -Y - .3, 0), (X, -Y, 1.6)), ((-X, -Y - .3, 5.6), (X, -Y, HT)),
                         ((-X, -Y - .3, 1.6), (-5.5, -Y, 5.6)), ((5.5, -Y - .3, 1.6), (X, -Y, 5.6))], parede, C)
    box("st_janela_vidro", (-5.5, -Y - .18, 1.6), (5.5, -Y - .12, 5.6), vidro, C)
    boxes("st_janela_caixilho", [((-5.6, -Y - .35, 1.5), (5.6, -Y + .05, 1.7)), ((-5.6, -Y - .35, 5.5), (5.6, -Y + .05, 5.7)), ((-.1, -Y - .35, 1.6), (.1, -Y + .05, 5.6))], madeira, C)
    # púlpito + fundo PREFEITURA (parede +Y)
    box("st_fundo", (-3.6, Y - .25, 0.8), (3.6, Y - .05, 5.4), fundo, C)
    box("st_fundo_faixa", (-3.6, Y - .27, 1.0), (3.6, Y - .24, 1.5), verde, C)
    text_obj("st_fundo_texto", "PREFEITURA", 0.62, (0, Y - .3, 4.3), (math.pi / 2, 0, 0), dourado, C, font=serif_font(), extrude=.03)
    box("st_pulpito", (-1.2, Y - 3.4, 0), (1.2, Y - 2.4, 2.6), madeira, C, bev=.06)
    box("st_pulpito_tampo", (-1.4, Y - 3.6, 2.6), (1.4, Y - 2.2, 2.75), madeira, C, bev=.04)
    cyl("st_microfone_haste", 0, Y - 3.3, 2.75, 3.5, .03, .03, metal, C, seg=6)
    sphere("st_microfone", (0, Y - 3.4, 3.55), .12, preto, C, sub=2)
    # câmera no tripé apontada para o púlpito
    cx, cy = 0.0, -0.5
    for k in range(3):
        a = 2 * math.pi * k / 3 + .5
        bm = bmesh.new()
        p0 = Vector((cx + 1.1 * math.cos(a), cy + 1.1 * math.sin(a), 0)); p1 = Vector((cx, cy, 3.0))
        d = p1 - p0; z = d.normalized(); xx = z.orthogonal().normalized(); yy = z.cross(xx)
        ring = [[bm.verts.new(p + (xx * math.cos(2 * math.pi * i / 6) + yy * math.sin(2 * math.pi * i / 6)) * .05) for i in range(6)] for p in (p0, p1)]
        for i in range(6):
            j = (i + 1) % 6; bm.faces.new((ring[0][i], ring[0][j], ring[1][j], ring[1][i]))
        mesh_obj(f"st_tripe_perna_{k}", bm, metal, C)
    box("st_camera_corpo", (cx - .45, cy - .9, 3.0), (cx + .45, cy + .5, 3.75), preto, C, bev=.06)
    cyl("st_camera_lente", cx, cy + .5, 3.0, 3.0, .3, .3, preto, C, seg=16)
    C.objects["st_camera_lente"].rotation_euler = (-math.pi / 2, 0, 0); C.objects["st_camera_lente"].location = (0, .55, 3.37)
    sphere("st_camera_luz", (cx + .3, cy + .52, 3.65), .06, aovivo, C, sub=1)
    tela_uv("st_camera_visor", cx - .35, cx + .35, cy - .92, 3.08, 3.6, tela, -1)
    # mesa de controle encostada na parede oeste, com monitores e a alavanca do portão
    box("st_mesa", (-X + .2, -3.5, 0), (-X + 2.6, 4.0, 2.4), madeira, C, bev=.05)
    box("st_mesa_painel", (-X + .5, -3.3, 2.4), (-X + 2.4, 3.8, 2.6), metal, C, bev=.03)
    for k in range(3):
        y0 = -3.0 + k * 2.3
        box(f"st_monitor_{k}_caixa", (-X + .25, y0, 3.0), (-X + .55, y0 + 2.0, 4.3), preto, C, bev=.04)
        bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); xm = -X + .57
        vs = [bm.verts.new(p) for p in ((xm, y0 + .1, 3.1), (xm, y0 + 1.9, 3.1), (xm, y0 + 1.9, 4.2), (xm, y0 + .1, 4.2))]
        f = bm.faces.new(vs)
        for l, u in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
            l[uv].uv = u
        mesh_obj(f"st_monitor_{k}", bm, tela, C)
    boxes("st_botoes", [((-X + .8 + (k % 4) * .35, -3.0 + (k // 4) * .4, 2.6), (-X + 1.0 + (k % 4) * .35, -2.8 + (k // 4) * .4, 2.7)) for k in range(16)], vermelho, C)
    box("st_alavanca_base", (-X + 1.0, 2.2, 2.6), (-X + 2.0, 3.4, 2.9), metal, C, bev=.04)
    bm = bmesh.new()
    t = bmesh.ops.create_cube(bm, size=1.0)
    for v in t["verts"]:
        v.co = Vector((v.co.x * .14, v.co.y * .14, (v.co.z + .5) * 1.3))
    t = bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=.2)
    for v in t["verts"]:
        v.co.z += 1.35
    o = mesh_obj("st_alavanca_portao", bm, vermelho, C, loc=(-X + 1.5, 2.8, 2.9)); o.rotation_euler = (0, math.radians(-35), 0)
    text_obj("st_alavanca_texto", "PORTÃO", .22, (-X + 2.05, 2.8, 2.75), (math.pi / 2, 0, math.pi / 2), dourado, C, font=sans_font(), extrude=.01)
    # letreiro AO VIVO sobre a porta (parede leste) e porta
    box("st_porta", (X - .1, 1.0, 0), (X, 3.6, 5.0), madeira, C, bev=.03)
    box("st_ao_vivo_caixa", (X - .35, 1.6, 5.3), (X - .05, 3.0, 5.95), preto, C)
    text_obj("st_ao_vivo_texto", "AO VIVO", .32, (X - .38, 2.3, 5.5), (math.pi / 2, 0, -math.pi / 2), aovivo, C, font=sans_font(), extrude=.01)
    # duto de ar (parede norte, alto)
    box("st_duto_boca", (-6.5, Y - .3, 5.0), (-4.5, Y + .1, 6.2), duto, C, bev=.03)
    box("st_duto_fundo", (-6.3, Y - .02, 5.1), (-4.7, Y + .8, 6.1), escuro, C)
    # luzes de estúdio
    for k, (x, y) in enumerate(((-3, -2), (3, -2))):
        cyl(f"st_refletor_{k}_haste", x, y, 0, 4.6, .05, .05, metal, C, seg=6)
        box(f"st_refletor_{k}", (x - .5, y - .3, 4.6), (x + .5, y + .3, 5.4), preto, C, bev=.05)
        L = bpy.data.lights.new(f"st_luz_{k}", "SPOT"); L.energy = 900; L.spot_size = 1.0
        ob = bpy.data.objects.new(f"st_luz_{k}", L); ob.location = (x, y + .4, 5.0)
        ob.rotation_euler = (Vector((0, Y - 1, 2.5)) - Vector((x, y, 5))).to_track_quat("-Z", "Y").to_euler(); C.objects.link(ob)
    Lp = bpy.data.lights.new("st_luz_teto", "AREA"); Lp.energy = 500; Lp.size = 6
    ob = bpy.data.objects.new("st_luz_teto", Lp); ob.location = (0, 0, HT - .2); C.objects.link(ob)
    # câmeras
    CC = coll("CAM_SALA_TELAO")
    def cam(nome, pos, alvo, lens=22):
        cd = bpy.data.cameras.new(nome); cd.lens = lens
        o = bpy.data.objects.new(nome, cd); o.location = pos
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler(); CC.objects.link(o)
    cam("cam_st_geral", (6.5, -5, 4.5), (-3, 3, 2))
    cam("cam_st_duto", (-5.5, 5.2, 5.6), (2, -3, 1.5), 16)
    cam("cam_st_alavanca", (-4.5, 1.2, 3.6), (-7, 2.8, 3.2), 26)
    cam("cam_st_camera", (1.5, -3.5, 3.6), (0, 5, 3), 24)


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
