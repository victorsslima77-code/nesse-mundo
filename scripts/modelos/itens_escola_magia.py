"""ITENS DA ESCOLA DE MAGIA: props pequenos do vídeo da escola de magia (design próprio).
- `pulseira_couro` (marrom, conta azul `pulseira_conta` emissiva para o brilho) e `pulseira_preta` (a outra metade, preta,
  conta `pulseira_conta_preta`): tranças de dois fios em anel horizontal (raio 0,58), origem no centro do anel.
  No avatar: no antebraço, z ≈ 2,75, em volta do braço (centro do braço em x ±1,5).
- `livro_0`..`livro_3`: livro gigante aberto para voar em cima (4,6 × 3,4 × 0,55), capas vermelha, azul, verde e roxa
  (`livro_capa_<cor>`), páginas creme; origem no centro da base, lombada ao longo de Y.
- `lapis` (inteiro, 1,5 de comprimento ao longo de X) e `lapis_quebrado_a/_b` (as duas metades com ponta lascada).
- `bandeirolas`: cordão de 40 com 26 bandeirinhas triangulares coloridas, de (-20, 0, 0) a (20, 0, 0), barriga de 3.
- `barraca_festival`: barraca de festa 8 × 6 com lona listrada (`barraca_lona_a`/`_b`, troque as cores), balcão de madeira e
  quatro postes; frente para -Y, origem no centro da base.
Uso: python3.11 scripts/rascunho/itens_escola_magia.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "itens_escola_magia"
NOME_COLECAO = "PROP_ITENS_ESCOLA_MAGIA"
CATALOGO = "Props/Personagem"
DESCRICAO = "Pulseira trançada (2 metades), livros voadores gigantes, lápis inteiro/quebrado, bandeirolas e barraca de festival."
TAGS = ("pulseira", "livro", "lapis", "bandeirolas", "barraca", "festival", "magia")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
rnd = random.Random(11)


def trança(name, r, mat, n_voltas=9, r_fio=0.085, loc=(0, 0, 0)):
    objs = []
    for k in range(2):
        pts = []
        for i in range(181):
            a = math.tau * i / 180
            fase = a * n_voltas + k * math.pi
            rr = r + 0.08 * math.cos(fase); z = 0.08 * math.sin(fase)
            pts.append((loc[0] + rr * math.cos(a), loc[1] + rr * math.sin(a), loc[2] + z))
        t = tube(f"{name}_fio{k}", pts, r_fio, mat, C)
        t.data.splines[0].use_cyclic_u = True
        objs.append(t)
    return objs


# pulseiras
M_COURO = mat_flat("pulseira_couro_mat", (0.36, 0.2, 0.1), rough=0.6)
M_PRETO = mat_flat("pulseira_preta_mat", (0.025, 0.022, 0.03), rough=0.5)
M_CONTA = mat_flat("pulseira_conta_mat", (0.15, 0.55, 1.0), rough=0.2, emit=(0.25, 0.65, 1.0), emit_str=0.6)
M_CONTA_P = mat_flat("pulseira_conta_preta_mat", (0.2, 0.05, 0.3), rough=0.2, emit=(0.5, 0.1, 0.8), emit_str=0.3)
a = trança("pulseira_couro", 0.58, M_COURO)
sphere("pulseira_conta", (0, -0.66, 0), 0.17, M_CONTA, C, sub=2)
b = trança("pulseira_preta", 0.58, M_PRETO, loc=(2.0, 0, 0))
sphere("pulseira_conta_preta", (2.0, -0.66, 0), 0.17, M_CONTA_P, C, sub=2)

# livros voadores
M_PAG = mat_flat("livro_paginas", (0.93, 0.88, 0.74), rough=0.8)
M_LINHAS = mat_flat("livro_linhas", (0.35, 0.3, 0.25), rough=0.8)
for i, (cor, rgb) in enumerate([("vermelha", (0.55, 0.06, 0.05)), ("azul", (0.05, 0.16, 0.5)), ("verde", (0.05, 0.36, 0.14)), ("roxa", (0.3, 0.07, 0.42))]):
    x0 = 6 + i * 6.0
    M_CAPA = mat_flat(f"livro_capa_{cor}", rgb, rough=0.55, coat=0.1)
    M_DOUR = mat_flat("livro_dourado", (0.8, 0.58, 0.18), rough=0.35, metal=0.8)
    for s in (-1, 1):   # duas metades abertas, levemente inclinadas (forma de V raso)
        lado = 'e' if s < 0 else 'd'
        def X(u0, u1): return (min(s * u0, s * u1), max(s * u0, s * u1))
        xa, xb = X(0, 2.35); capa = box(f"livro_{i}_capa_{lado}", (xa, -1.7, 0), (xb, 1.7, 0.14), M_CAPA, C)
        xa, xb = X(0.08, 2.2); pag = box(f"livro_{i}_paginas_{lado}", (xa, -1.55, 0.12), (xb, 1.55, 0.5), M_PAG, C)
        obs = [capa, pag]
        for k in range(5):
            xa, xb = X(0.35, 1.9)
            obs.append(box(f"livro_{i}_linha_{lado}_{k}", (xa, -1.25 + k * 0.55, 0.5), (xb, -1.17 + k * 0.55, 0.52), M_LINHAS, C))
        for sy in (-1, 1):
            xa, xb = X(2.08, 2.4)
            obs.append(box(f"livro_{i}_canto_{lado}_{sy}", (xa, sy * 1.55 - 0.16, -0.02), (xb, sy * 1.55 + 0.16, 0.17), M_DOUR, C))
        for ob in obs:
            ob.rotation_euler = (0, -s * math.radians(6), 0)
            ob.location = (x0, 0, 0.05)
    lomb = cyl(f"livro_{i}_lombada", 0, 0, -1.72, 1.72, 0.2, 0.2, M_CAPA, C, seg=12)
    lomb.rotation_euler = (math.pi / 2, 0, 0); lomb.location = (x0, 0, 0.12)
    partes = [o for o in C.objects if o.name.startswith(f"livro_{i}_")]
    join(partes, f"livro_{i}")

# lápis
M_AMARELO = mat_flat("lapis_corpo", (0.95, 0.68, 0.08), rough=0.45)
M_MADEIRA = mat_flat("lapis_madeira", (0.86, 0.66, 0.44), rough=0.7)
M_GRAF = mat_flat("lapis_grafite", (0.12, 0.12, 0.13), rough=0.4)
M_BORR = mat_flat("lapis_borracha", (0.95, 0.45, 0.5), rough=0.6)
M_MET = mat_flat("lapis_metal", (0.7, 0.7, 0.72), rough=0.3, metal=0.9)


def lapis(name, x0, x1, y, ponta=True, borracha=True, quebra_ini=False, quebra_fim=False):
    partes = []
    o = cyl(name + "_corpo", 0, 0, x0, x1, 0.11, 0.11, M_AMARELO, C, seg=6, smooth=False); partes.append(o)
    if ponta:
        partes.append(cyl(name + "_madeira", 0, 0, x1, x1 + 0.28, 0.11, 0.035, M_MADEIRA, C, seg=6, smooth=False))
        partes.append(cyl(name + "_grafite", 0, 0, x1 + 0.28, x1 + 0.36, 0.035, 0.0, M_GRAF, C, seg=6, smooth=False))
    if borracha:
        partes.append(cyl(name + "_metal", 0, 0, x0 - 0.14, x0, 0.115, 0.115, M_MET, C, seg=12))
        partes.append(cyl(name + "_borracha", 0, 0, x0 - 0.3, x0 - 0.14, 0.105, 0.105, M_BORR, C, seg=12))
    for zq, s in ((x0, -1), (x1, 1)):
        if (quebra_ini and s < 0) or (quebra_fim and s > 0):   # lascas de madeira na quebra
            for k in range(6):
                a = k * math.tau / 6 + 0.3
                L = 0.08 + 0.1 * rnd.random()
                partes.append(cyl(f"{name}_lasca{s}_{k}", 0.075 * math.cos(a), 0.075 * math.sin(a), zq, zq + s * L, 0.04, 0.005, M_MADEIRA, C, seg=4, smooth=False))
    ob = join(partes, name)
    ob.rotation_euler = (0, math.pi / 2, 0); ob.location = (0, y, 0.12)
    return ob

lapis("lapis", -0.6, 0.6, -6)
lapis("lapis_quebrado_a", -0.6, -0.02, -7.5, ponta=False, quebra_fim=True)
lapis("lapis_quebrado_b", 0.06, 0.6, -7.5, borracha=False, quebra_ini=True)
bpy.data.objects["lapis_quebrado_b"].location = (0.25, -7.6, 0.12); bpy.data.objects["lapis_quebrado_b"].rotation_euler = (0, math.pi / 2, 0.35)

# bandeirolas
M_CORDA = mat_flat("bandeirola_corda", (0.85, 0.8, 0.7), rough=0.8)
cores = [(0.85, 0.12, 0.1), (0.95, 0.72, 0.1), (0.1, 0.45, 0.8), (0.15, 0.6, 0.25), (0.55, 0.15, 0.65), (0.95, 0.45, 0.1)]
MB = [mat_flat(f"bandeirola_{k}", c, rough=0.7) for k, c in enumerate(cores)]
Y0 = 12
def zc(x): return 3.0 * ((x / 20) ** 2 - 1)
tube("bandeirolas_corda", [(x, Y0, zc(x)) for x in [-20 + 40 * k / 40 for k in range(41)]], 0.04, M_CORDA, C)
bm = bmesh.new()
for k in range(26):
    x = -19 + 38 * k / 25
    z = zc(x)
    v = [bm.verts.new((x - 0.55, Y0, z)), bm.verts.new((x + 0.55, Y0, z)), bm.verts.new((x, Y0, z - 1.3))]
    f = bm.faces.new(v); f.material_index = k % len(MB)
o = mesh_obj("bandeirolas", bm, MB, C)
md = o.modifiers.new("esp", "SOLIDIFY"); md.thickness = 0.03
bpy.data.objects["bandeirolas_corda"].parent = o

# barraca de festival
M_LA = mat_flat("barraca_lona_a", (0.75, 0.1, 0.12), rough=0.75)
M_LB = mat_flat("barraca_lona_b", (0.95, 0.9, 0.82), rough=0.75)
M_POSTE = mat_flat("barraca_poste", (0.42, 0.27, 0.16), rough=0.7)
M_BALC = mat_foto("barraca_balcao", "medieval_wood", rough=0.75, tint=(0.8, 0.6, 0.45))
BX, BY = -16.0, -10.0
partes = []
for sx in (-1, 1):
    for sy in (-1, 1):
        partes.append(box(f"barraca_poste_{sx}_{sy}", (BX + sx * 3.8 - 0.18, BY + sy * 2.8 - 0.18, 0), (BX + sx * 3.8 + 0.18, BY + sy * 2.8 + 0.18, 8.2), M_POSTE, C, bev=0.04))
bal = box("barraca_balcao", (BX - 3.6, BY - 2.8, 0), (BX + 3.6, BY - 1.6, 3.3), M_BALC, C, bev=0.06); uv_caixa(bal, 4)
box("barraca_tampo", (BX - 3.9, BY - 3.1, 3.3), (BX + 3.9, BY - 1.4, 3.55), M_BALC, C, bev=0.05)
# lona em duas águas com listras (faces alternadas)
bm = bmesh.new(); n = 10
for s in (-1, 1):
    for k in range(n):
        xa = BX - 4.3 + 8.6 * k / n; xb = BX - 4.3 + 8.6 * (k + 1) / n
        vs = [bm.verts.new((xa, BY + s * 3.4, 8.0)), bm.verts.new((xb, BY + s * 3.4, 8.0)), bm.verts.new((xb, BY, 10.3)), bm.verts.new((xa, BY, 10.3))]
        f = bm.faces.new(vs if s > 0 else vs[::-1]); f.material_index = k % 2
    for k in range(n):   # franja recortada na frente/trás
        xa = BX - 4.3 + 8.6 * k / n; xb = BX - 4.3 + 8.6 * (k + 1) / n
        vs = [bm.verts.new((xa, BY + s * 3.4, 8.0)), bm.verts.new((xb, BY + s * 3.4, 8.0)), bm.verts.new(((xa + xb) / 2, BY + s * 3.4, 7.2))]
        f = bm.faces.new(vs); f.material_index = k % 2
o = mesh_obj("barraca_lona", bm, [M_LA, M_LB], C)
md = o.modifiers.new("esp", "SOLIDIFY"); md.thickness = 0.06
# potes e frascos coloridos no balcão
for k in range(7):
    cor = cores[k % len(cores)]
    m = mat_flat(f"barraca_frasco_{k}", cor, rough=0.25, emit=cor, emit_str=0.25)
    cyl(f"barraca_frasco_{k}", BX - 3.0 + k * 1.0, BY - 2.25, 3.55, 4.3 + 0.3 * (k % 3), 0.28, 0.2, m, C, seg=10)

dg = bpy.context.evaluated_depsgraph_get()
for ob in [o for o in C.objects if o.type == "CURVE" and o.name.startswith("pulseira")]:
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); nome_ = ob.name
    bpy.data.objects.remove(ob, do_unlink=True)
    novo = bpy.data.objects.new(nome_, me); C.objects.link(novo)
join([bpy.data.objects[n] for n in ("pulseira_conta", "pulseira_couro_fio0", "pulseira_couro_fio1")], "pulseira_couro")
join([bpy.data.objects[n] for n in ("pulseira_conta_preta", "pulseira_preta_fio0", "pulseira_preta_fio1")], "pulseira_preta")
for o in [o for o in C.objects if o.name.startswith("barraca_")]:
    for md in list(o.modifiers):
        with bpy.context.temp_override(object=o, active_object=o):
            bpy.ops.object.modifier_apply(modifier=md.name)
lona = bpy.data.objects["barraca_lona"]
join([lona] + [o for o in C.objects if o.name.startswith("barraca_") and o.name != "barraca_lona"], "barraca_festival")
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
