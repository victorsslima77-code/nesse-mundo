"""CARRO VOADOR (variação dos carro0-carro4 da escola): rodas recolhidas e 4 turbinas de flutuação no lugar delas, com
anel cromado, brilho azul (`cv_jato_luz`) e chama em cone (`cv_chama_*`, escale em Z no three.js para o empuxo).
Variações lado a lado (cada uma sob um empty com o nome dela; ponha a origem do empty em 0 ao usar):
  carro_voador_0..3 (vermelho, azul, branco, cinza) em x = 0, 20, 40, 60
  lata_velha (carro do pai, x = 90): verde desbotado com ferrugem e amassados, porta de outra cor (primer), turbina
  traseira esquerda remendada, marcador de combustível no painel (`lv_marcador`, `lv_ponteiro` com origem no eixo:
  gire em Y de +0,9 = cheio a -0,9 = vazio) e luz de alerta vermelha (`lv_alerta`, material `lv_alerta_luz`).
Frente do carro para +X; base das turbinas em z 0,3 (o carro flutua: ponha o empty em z >= 0,3 acima do chão).
Uso: blender -b --factory-startup --python scripts/modelos/carro_voador.py"""
import os
NOME, NOME_COLECAO = "carro_voador", "PROP_CARRO_VOADOR"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ceu.py"), encoding="utf-8").read())
from mathutils import noise as _n2
E = da_escola(["carro0", "carro1", "carro2", "carro3", "carro4"])
M_JATO = mat_flat("cv_jato_luz", (0.4, 0.8, 1.0), rough=0.3, emit=(0.35, 0.75, 1.0), emit_str=4.0)
M_CHAMA = mat_flat("cv_chama", (0.6, 0.9, 1.0), rough=0.3, emit=(0.5, 0.85, 1.0), emit_str=3.0)
M_NACELE = mat_flat("cv_nacele", (0.12, 0.12, 0.14), rough=0.4, metal=0.6)
M_CROMO = mat_flat("cv_cromo", (0.78, 0.78, 0.8), rough=0.22, metal=1.0)
M_FERRUGEM = mat_foto("lv_ferrugem", "rusty_metal_02", rough=0.85, tint=(0.95, 0.8, 0.7), normal=1.2)
M_VERDE_VELHO = mat_foto("lv_pintura", "green_metal_rust", rough=0.75, tint=(0.85, 0.95, 0.8), normal=1.0)
M_PRIMER = mat_flat("lv_porta_primer", (0.3, 0.13, 0.1), rough=0.9)
M_ALERTA = mat_flat("lv_alerta_luz", (1.0, 0.1, 0.05), rough=0.4, emit=(1.0, 0.08, 0.03), emit_str=0.0)
M_PAINEL = mat_flat("lv_painel", (0.06, 0.06, 0.07), rough=0.6)
M_PONTEIRO = mat_flat("lv_ponteiro_mat", (0.95, 0.3, 0.05), rough=0.4, emit=(1.0, 0.3, 0.05), emit_str=0.5)

# mostrador E ... F
import numpy as np
W = 256
yy, xx = np.mgrid[0:W, 0:W]; cx, cy = W / 2, W * 0.78
d = np.hypot(xx - cx, yy - cy); ang = np.arctan2(cy - yy, xx - cx)
img = np.zeros((W, W, 3), np.uint8); img[:] = (235, 230, 215)
arc = (d > 92) & (d < 104) & (ang > 0.45) & (ang < 2.7)
img[arc] = (40, 40, 40)
img[(d > 92) & (d < 104) & (ang > 2.25) & (ang < 2.7)] = (210, 30, 20)
for t in np.linspace(0.5, 2.65, 9):
    tick = (abs(ang - t) < 0.025) & (d > 78) & (d < 104); img[tick] = (40, 40, 40)
img[(np.abs(xx - 52) < 14) & (np.abs(yy - 150) < 3)] = (210, 30, 20)   # traço do E
P_MOSTRADOR = png("mostrador_combustivel", img)
M_MOSTRADOR = mat_tex("lv_mostrador", P_MOSTRADOR, rough=0.5)


def turbinas(nome, mat_nacele, c, remendo=None):
    for i, (x, y) in enumerate([(4.5, -2.7), (-4.5, -2.7), (4.5, 2.7), (-4.5, 2.7)]):
        m = M_FERRUGEM if remendo == i else mat_nacele
        cyl(f"{nome}_turbina_{i}", x, y, 0.3, 2.0, 1.35, 1.15, m, c, seg=20)
        cyl(f"{nome}_anel_{i}", x, y, 0.25, 0.6, 1.45, 1.45, M_CROMO, c, seg=20)
        cyl(f"{nome}_jato_{i}", x, y, 0.2, 0.26, 1.0, 1.0, M_JATO, c, seg=20)
        ch = cyl(f"{nome}_chama_{i}", 0, 0, -1.6, 0.0, 0.0, 0.85, M_CHAMA, c, seg=12)
        ch.location = (x, y, 0.2)   # origem no bocal: escale Z para o empuxo


def variante(src, nome, ox, pintura=None):
    e = colocar(src, nome, (ox, 0, 0.3))
    for ch in list(e.children):
        base = ch.name.split("__")[-1]
        if base.startswith(("roda", "calota")):
            bpy.data.objects.remove(ch, do_unlink=True)
        elif pintura and base.startswith(("corpo", "teto")):
            ch.data = ch.data.copy(); ch.data.materials.clear(); ch.data.materials.append(pintura); uv_caixa(ch, 6)
    c2 = C
    tmp = coll(nome + "_tmp")
    turbinas(nome, M_NACELE if pintura is None else M_NACELE, tmp, remendo=(1 if pintura else None))
    for o in list(tmp.objects):
        tmp.objects.unlink(o); c2.objects.link(o)
        if o.name.startswith(nome + "_chama"):
            o.parent = e; o.matrix_parent_inverse.identity(); o.location = (o.location.x, o.location.y, -0.1)
        else:
            o.parent = e; o.matrix_parent_inverse.identity(); o.location = (0, 0, -0.3)
    bpy.data.collections.remove(tmp)
    return e


for i, n in enumerate(["carro0", "carro1", "carro2", "carro3"]):
    variante(E[n], f"carro_voador_{i}", i * 20)

# ---------- lata velha (carro do pai) ----------
LX = 90
lv = variante(E["carro4"], "lata_velha", LX, pintura=M_VERDE_VELHO)
for ch in lv.children:   # amassados: subdivide a lataria e empurra com ruído
    base = ch.name.split("__")[-1]
    if base.startswith(("corpo", "teto")) and ch.type == "MESH":
        bm = bmesh.new(); bm.from_mesh(ch.data)
        bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=3, use_grid_fill=True)
        for v in bm.verts:
            k = _n2.noise(v.co * 0.9 + Vector((3.1, 1.7, 0.4)))
            if k > 0.15:
                v.co -= v.normal * (k - 0.15) * 0.9
        bm.normal_update(); bm.to_mesh(ch.data); bm.free(); uv_caixa(ch, 6)
# porta de outra cor (lado -Y, motorista)
porta = bloco("lata_velha_porta_primer", (-1.6, -3.2, 1.2), (1.8, -3.08, 3.3), M_PRIMER, 0.12)
porta.parent = lv; porta.matrix_parent_inverse.identity(); porta.location = (0, 0, -0.3)
# remendos de ferrugem
for i, (x, z) in enumerate([(-5.4, 2.2), (3.8, 3.2), (-2.8, 1.6)]):
    r = bloco(f"lata_velha_remendo_{i}", (x - 0.7, -3.2, z - 0.4), (x + 0.7, -3.1, z + 0.4), M_FERRUGEM, 0.05); uv_caixa(r, 2)
    r.parent = lv; r.matrix_parent_inverse.identity(); r.location = (0, 0, -0.3)
# painel com marcador de combustível e luz de alerta (atrás do para-brisa, lado do motorista)
pn = bloco("lv_painel", (1.1, -2.2, 3.3), (1.7, 0.6, 4.0), M_PAINEL, 0.05)
pn.parent = lv; pn.matrix_parent_inverse.identity(); pn.location = (0, 0, -0.3)
mk = uv_caixa01(bloco("lv_marcador", (1.06, -1.6, 3.42), (1.1, -0.6, 3.98), M_MOSTRADOR, 0), "yz")
mk.parent = lv; mk.matrix_parent_inverse.identity(); mk.location = (0, 0, -0.3)
pt = bloco("lv_ponteiro", (-0.01, -0.03, 0.0), (0.01, 0.03, 0.42), M_PONTEIRO, 0)
pt.parent = lv; pt.matrix_parent_inverse.identity(); pt.location = (1.04, -1.1, 3.47 - 0.3); pt.rotation_euler = (0.9, 0, 0)
al = sphere("lv_alerta", (1.05, -0.45, 3.8), 0.12, M_ALERTA, C, sub=2)
al.parent = lv; al.matrix_parent_inverse.identity(); al.location = (0, 0, -0.3)
fim("Props/Veiculos", "Carro voador (variação dos carros da escola) com 4 turbinas de flutuação, em 4 cores, e a lata velha do pai: verde desbotado com ferrugem, amassados, porta de primer, marcador de combustível e luz de alerta.",
    ("carro", "voador", "veiculo", "turbina", "lata velha"))
