"""VACA DE BLOCOS (episódio do trem, vagão fazenda): animal no estilo dos avatares (blocos de cantos arredondados,
plástico liso e fosco). Malhada preta e branca com as manchas PINTADAS na própria superfície (textura
`biblioteca/texturas/trem/vaca_manchas.png` com UV por face), focinho rosa, chifres creme, olhos grandes, sino de latão
na coleira, úbere rosa e rabo com tufo. Pivôs (vazios) para animar no three.js: `vaca` (raiz), `vaca_cabeca`
(pescoço), `vaca_perna_de/dd/te/td` (quadris/ombros), `vaca_rabo`, `vaca_sino`. Frente para −Y, pés em z = 0.
Tamanho: ~3,3 de largura, 7,6 de comprimento (com cabeça e rabo), 4,9 de altura (até os chifres)."""
import os
NOME, NOME_COLECAO = "vaca", "PERSONAGEM_VACA"
_D = os.path.dirname(os.path.abspath(__file__))
_CAB = os.path.join(os.path.dirname(_D), "modelos", "_cab.py") if os.path.basename(_D) == "rascunho" else os.path.join(_D, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

TXT = os.path.join(ROOT, "biblioteca", "texturas", "trem", "vaca_manchas.png")
M_PELO = mat_tex("vaca_pelo", TXT, rough=0.6)
_bp = principled(M_PELO); _bp.inputs["Coat Weight"].default_value = 0.08
M_BRANCO = mat_flat("vaca_branco", (0.92, 0.9, 0.86), rough=0.6, coat=0.08)
M_ROSA = mat_flat("vaca_rosa", (0.93, 0.6, 0.6), rough=0.55, coat=0.08)
M_ROSA_ESC = mat_flat("vaca_rosa_escuro", (0.45, 0.2, 0.22), rough=0.5)
M_CASCO = mat_flat("vaca_casco", (0.16, 0.12, 0.1), rough=0.5)
M_CHIFRE = mat_flat("vaca_chifre", (0.92, 0.85, 0.66), rough=0.45)
M_OLHO = mat_flat("vaca_olho", (0.98, 0.98, 0.97), rough=0.3)
M_PUPILA = mat_flat("vaca_pupila", (0.03, 0.03, 0.04), rough=0.15, coat=1.0)
M_COLEIRA = mat_flat("vaca_coleira", (0.55, 0.12, 0.1), rough=0.6)
M_LATAO = mat_flat("vaca_latao", (0.85, 0.62, 0.25), rough=0.28, metal=1.0)
M_TUFO = mat_flat("vaca_tufo", (0.08, 0.07, 0.07), rough=0.8)


_UVR = random.Random(4)
def uv_por_face(ob, tam=3.4):
    """UV projetado no eixo dominante de cada face, em escala de mundo (1 repetição a cada `tam`): as manchas ficam
    pintadas na própria superfície, do mesmo tamanho no corpo, na cabeça e nas pernas."""
    me = ob.data; uv = (me.uv_layers.get("UVMap") or me.uv_layers.new(name="UVMap")).data
    off = (_UVR.random(), _UVR.random())
    for p in me.polygons:
        ax = max(range(3), key=lambda i: abs(p.normal[i])); a, b = [(1, 2), (0, 2), (0, 1)][ax]
        for li in p.loop_indices:
            co = ob.matrix_basis @ me.vertices[me.loops[li].vertex_index].co
            uv[li].uv = (co[a] / tam + off[0], co[b] / tam + off[1])
    return ob


def pelo(name, mn, mx, bev=0.25):
    ob = bloco(name, mn, mx, M_PELO, bev); return uv_por_face(ob)


def vazio(name, loc, pai=None):
    e = bpy.data.objects.new(name, None); e.location = loc; e.empty_display_size = 0.6; C.objects.link(e)
    if pai: e.parent = pai; e.location = Vector(loc) - pai.matrix_world.translation if False else Vector(loc)
    return e


def parentar(vz, objs):
    bpy.context.view_layer.update()
    inv = vz.matrix_world.inverted()
    for o in objs:
        o.parent = vz; o.matrix_parent_inverse = inv


raiz = vazio("vaca", (0, 0, 0))
corpo = pelo("vaca_corpo", (-1.55, -2.6, 1.85), (1.55, 2.6, 4.25), 0.4)
ubere = bloco("vaca_ubere", (-0.6, 0.6, 1.35), (0.6, 1.8, 1.9), M_ROSA, 0.25)
tetas = [cyl("vaca_teta", sx * 0.3, 1.2 + sy * 0.3, 1.05, 1.4, 0.1, 0.12, M_ROSA, C, seg=10) for sx in (-1, 1) for sy in (-1, 1)]
parentar(raiz, [corpo, ubere] + tetas)
# pernas (pivô no topo da perna, dentro do corpo)
for nm, x, y in (("de", -1.0, -1.8), ("dd", 1.0, -1.8), ("te", -1.0, 1.8), ("td", 1.0, 1.8)):
    pv = vazio(f"vaca_perna_{nm}", (x, y, 2.3))
    perna = pelo(f"vaca_perna_{nm}_bloco", (x - 0.42, y - 0.42, 0.42), (x + 0.42, y + 0.42, 2.4), 0.14)
    casco = bloco(f"vaca_casco_{nm}", (x - 0.46, y - 0.46, 0), (x + 0.46, y + 0.46, 0.48), M_CASCO, 0.12)
    parentar(pv, [perna, casco]); pv.parent = raiz
# cabeça (pivô no pescoço)
cab = vazio("vaca_cabeca", (0, -2.4, 3.6))
cabeca = pelo("vaca_cabeca_bloco", (-0.95, -4.2, 2.85), (0.95, -2.35, 4.5), 0.3)
focinho = bloco("vaca_focinho", (-0.85, -4.75, 2.75), (0.85, -3.75, 3.6), M_ROSA, 0.3)
narinas = [bloco("vaca_narina", (sx * 0.38 - 0.13, -4.8, 3.15), (sx * 0.38 + 0.13, -4.7, 3.42), M_ROSA_ESC, 0.05) for sx in (-1, 1)]
boca = bloco("vaca_boca", (-0.45, -4.79, 2.9), (0.45, -4.72, 2.97), M_ROSA_ESC, 0.02)
olhos = []
for sx in (-1, 1):
    o = sphere("vaca_olho", (sx * 0.55, -4.12, 4.0), 0.36, M_OLHO, C, sub=3, scale=(1, 0.45, 1.1))
    pu = sphere("vaca_pupila", (sx * 0.52, -4.27, 3.98), 0.2, M_PUPILA, C, sub=3, scale=(1, 0.4, 1.15))
    br = sphere("vaca_brilho", (sx * 0.46, -4.33, 4.08), 0.06, M_OLHO, C, sub=2)
    olhos += [o, pu, br]
chifres = [tube("vaca_chifre", [(sx * 0.6, -3.1, 4.4), (sx * 0.95, -3.15, 4.75), (sx * 1.05, -3.25, 5.0)], 0.16, M_CHIFRE, C, res=3) for sx in (-1, 1)]
orelhas = []
for sx in (-1, 1):
    ore = bloco("vaca_orelha", (-0.5, -0.12, -0.22), (0.5, 0.12, 0.22), M_PELO, 0.1); uv_por_face(ore)
    ore.location = (sx * 1.25, -2.9, 4.05); ore.rotation_euler = (0, sx * -0.35, 0)
    dentro = bloco("vaca_orelha_dentro", (-0.38, -0.02, -0.14), (0.38, 0.02, 0.14), M_ROSA, 0.05)
    dentro.location = (sx * 1.27, -3.03, 4.04); dentro.rotation_euler = (0, sx * -0.35, 0)
    orelhas += [ore, dentro]
topete = bloco("vaca_topete", (-0.4, -3.4, 4.45), (0.4, -2.7, 4.7), M_PELO, 0.15); uv_por_face(topete)
parentar(cab, [cabeca, focinho, boca, topete] + narinas + olhos + chifres + orelhas); cab.parent = raiz
# coleira e sino
coleira = oval("vaca_coleira", 1.05, 0.95, -0.15, 0.15, M_COLEIRA, r_in=(0.92, 0.82), n=40, bev=0.03)
coleira.rotation_euler = (math.radians(70), 0, 0); coleira.location = (0, -2.55, 3.25)
sv = vazio("vaca_sino", (0, -3.25, 2.55))
sino = cyl("vaca_sino_corpo", 0, -3.3, 1.95, 2.55, 0.32, 0.2, M_LATAO, C, seg=20)
badalo = sphere("vaca_sino_badalo", (0, -3.3, 1.92), 0.1, M_CASCO, C, sub=2)
parentar(sv, [sino, badalo]); sv.parent = raiz
parentar(cab, [coleira])
# rabo
rv = vazio("vaca_rabo", (0, 2.6, 3.95))
rabo = tube("vaca_rabo_corda", [(0, 2.6, 3.95), (0, 2.95, 3.5), (0.05, 3.05, 2.5), (0.1, 3.0, 1.7)], 0.1, M_BRANCO, C, res=3)
tufo = sphere("vaca_rabo_tufo", (0.1, 3.0, 1.45), 0.26, M_TUFO, C, sub=2, scale=(0.9, 0.9, 1.4))
parentar(rv, [rabo, tufo]); rv.parent = raiz

fim("Personagens", "Vaca de blocos malhada (manchas pintadas na superfície), focinho rosa, chifres, sino; pivôs para cabeça, pernas, rabo e sino. ~3,3 x 7,6 x 4,9.", ("vaca", "animal", "fazenda", "trem"))
