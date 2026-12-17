"""CACHORRO ("O dia que se repete"): vira-lata caramelo de blocos, liso e fosco. Frente -Y, patas em z 0.
Pivôs (vazios): `cachorro` (raiz), `cachorro_cabeca` (pescoço), `cachorro_mandibula` (gire +x para abrir a boca), `cachorro_orelha_e/d`,
`cachorro_perna_de/dd/te/td` (topo das pernas; x < 0 = para a frente no three.js), `cachorro_rabo` (base). Olhos: `cachorro_olhos`."""
import os
NOME, NOME_COLECAO = "cachorro", "PERSONAGEM_CACHORRO"
_D = os.path.dirname(os.path.abspath(__file__))
_M = _D if os.path.exists(os.path.join(_D, "_cab.py")) else os.path.join(os.path.dirname(_D), "modelos")
exec(open(os.path.join(_M, "_cab.py"), encoding="utf-8").read())
if "--saida" not in sys.argv and os.path.basename(_D) == "rascunho":
    SAIDA = os.path.join(ROOT, "biblioteca", NOME + ".blend")

from mathutils import noise, Matrix


def vazio(nome, loc=(0, 0, 0), pai=None):
    e = bpy.data.objects.new(nome, None); e.empty_display_size = 0.2; C.objects.link(e); e.parent = pai
    e.location = Vector(loc) - (pai.matrix_world.translation if pai else Vector()); bpy.context.view_layer.update(); return e


def malha(objs, nome, pai):
    """Aplica modificadores/curvas, junta tudo numa malha e prende ao vazio mantendo a posição no mundo."""
    dg = bpy.context.evaluated_depsgraph_get(); novos = []
    for o in objs:
        bpy.context.view_layer.update()
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
        me.transform(o.matrix_world); n = bpy.data.objects.new("t", me); C.objects.link(n); novos.append(n)
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)
    o = join(novos, nome) if len(novos) > 1 else novos[0]
    o.name = nome
    if pai:
        p = pai.matrix_world.translation.copy(); o.data.transform(__import__("mathutils").Matrix.Translation(-p)); o.parent = pai
    return o


M_CAR = mat_flat("cao_caramelo", (0.56, 0.25, 0.06), rough=0.6)
M_CLA = mat_flat("cao_claro", (0.76, 0.5, 0.24), rough=0.6)
M_ESC = mat_flat("cao_escuro", (0.2, 0.075, 0.02), rough=0.6)
M_PRE = mat_flat("cao_preto", (0.012, 0.011, 0.012), rough=0.35)
M_BRA = mat_flat("cao_branco", (0.8, 0.78, 0.74), rough=0.5)
M_LIN = mat_flat("cao_lingua", (0.72, 0.16, 0.17), rough=0.5)
M_COL = mat_flat("cao_coleira", (0.06, 0.2, 0.6), rough=0.5)
M_OURO = mat_flat("cao_medalha", (0.8, 0.52, 0.12), rough=0.3, metal=0.8)
R = vazio("cachorro")
co = [bloco("a", (-0.62, -1.2, 1.12), (0.62, 1.25, 2.2), M_CAR, 0.2), bloco("b", (-0.5, -1.27, 1.04), (0.5, 0.75, 1.5), M_CLA, 0.16),
      bloco("m", (-0.64, 0.15, 1.75), (0.64, 0.95, 2.23), M_ESC, 0.16)]
malha(co, "cachorro_corpo", R)
for n, x, y in (("de", 0.38, -0.88), ("dd", -0.38, -0.88), ("te", 0.38, 0.92), ("td", -0.38, 0.92)):
    e = vazio("cachorro_perna_" + n, (x, y, 1.35), R)
    q = [bloco("p", (x - 0.22, y - 0.24, 0.3), (x + 0.22, y + 0.24, 1.5), M_CAR, 0.11), bloco("s", (x - 0.25, y - 0.38, 0), (x + 0.25, y + 0.27, 0.38), M_CLA, 0.12)]
    for k in (-0.08, 0.08): q.append(bloco("d", (x + k - 0.012, y - 0.39, 0.05), (x + k + 0.012, y - 0.33, 0.24), M_ESC, 0))
    malha(q, "cachorro_pata_" + n, e)
rb = vazio("cachorro_rabo", (0, 1.15, 2.0), R)
tb = [(0, 1.1 + 0.52 * math.sin(a * 0.4), 1.95 + 1.2 * a / 6) if a < 4 else (0, 1.62 - 0.07 * (a - 4) ** 2, 1.95 + 1.2 * a / 6) for a in range(7)]
q = []
for i in range(65):   # rabo em pelo curto: esferas ao longo de uma curva
    u = i / 64 * (len(tb) - 1); k = min(int(u), len(tb) - 2); p = Vector(tb[k]).lerp(Vector(tb[k + 1]), u - k)
    q.append(sphere("t", p, 0.17 - 0.0008 * i, M_CLA if i > 48 else M_CAR, C, 3))
malha(q, "cachorro_rabo_m", rb)
P = vazio("cachorro_cabeca", (0, -1.0, 2.1), R)
h = [bloco("c", (-0.66, -1.95, 2.15), (0.66, -0.85, 3.3), M_CAR, 0.22), bloco("n", (-0.4, -1.2, 1.75), (0.4, -0.75, 2.4), M_CAR, 0.14),
     bloco("f", (-0.38, -2.56, 2.42), (0.38, -1.85, 2.82), M_CLA, 0.14), bloco("nz", (-0.19, -2.66, 2.66), (0.19, -2.46, 2.9), M_PRE, 0.08),
     bloco("cl", (-0.47, -1.27, 1.86), (0.47, -0.68, 2.08), M_COL, 0.06), bloco("tp", (-0.2, -1.97, 2.85), (0.2, -1.4, 3.315), M_CLA, 0.08)]
md = cyl("md", 0, 0, -0.03, 0.03, 0.15, mat=M_OURO, c=C, seg=28); md.rotation_euler = (math.pi / 2, 0, 0); md.location = (0, -1.31, 1.78); h.append(md)
for s in (1, -1):
    h.append(bloco("dt", (s * 0.27 - 0.045, -2.5, 2.33), (s * 0.27 + 0.045, -2.41, 2.47), M_BRA, 0.02))
malha(h, "cachorro_cabeca_m", P)
ol = []
for s in (1, -1):
    ol += [sphere("o", (s * 0.36, -1.93, 2.97), 0.2, M_BRA, C, 4, (1, 0.35, 1.15)), sphere("i", (s * 0.33, -1.985, 2.95), 0.12, M_PRE, C, 3, (1, 0.35, 1.2)),
           sphere("b", (s * 0.33 + 0.04, -2.025, 3.02), 0.035, M_BRA, C, 2)]
    b = bloco("s", (-0.2, -0.05, -0.045), (0.2, 0.05, 0.045), M_ESC, 0.03); b.location = (s * 0.37, -1.99, 3.23); b.rotation_euler = (0, -s * 0.28, 0); ol.append(b)
malha(ol, "cachorro_olhos", P)
J = vazio("cachorro_mandibula", (0, -1.8, 2.42), P)
j = [bloco("j", (-0.33, -2.42, 2.17), (0.33, -1.75, 2.36), M_CLA, 0.08), bloco("l", (-0.17, -2.46, 2.335), (0.17, -1.85, 2.4), M_LIN, 0.03)]
j += [bloco("e", (s * 0.24 - 0.04, -2.4, 2.33), (s * 0.24 + 0.04, -2.32, 2.45), M_BRA, 0.02) for s in (1, -1)]
malha(j, "cachorro_mandibula_m", J)
for s, n in ((1, "e"), (-1, "d")):
    e = vazio("cachorro_orelha_" + n, (s * 0.6, -1.3, 3.22), P)
    o = bloco("o", (-0.11, -0.27, -0.78), (0.11, 0.27, 0.12), M_ESC, 0.1); o.location = (s * 0.72, -1.3, 3.2); o.rotation_euler = (0, -s * 0.16, 0)
    malha([o], "cachorro_orelha_m_" + n, e)
fim("Personagens", "Cachorro vira-lata caramelo de blocos, com cabeça, mandíbula, orelhas, pernas e rabo articulados.", ("cachorro", "animal", "caramelo"))
