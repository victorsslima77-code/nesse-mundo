"""CONTROLE DE VIDEOGAME (design próprio, sem marca): corpo grafite-azulado com pegas arredondadas, direcional em cruz,
4 botões coloridos lisos, 2 analógicos, gatilhos e botões de ombro na frente (-Y), barra de luz ciano 'ctl_luz'
(emissivo: apagada ~0,3, acesa ~4 no three.js) e o ADESIVO 'JOGADOR 2' colado no meio (malha 'ctl_adesivo').
Origem no centro, botões para +Z, gatilhos para -Y (longe de quem segura), pegas para +Y. Cor do corpo em 'ctl_corpo'.
Escala do avatar: ~3,1 de largura (cabe entre as duas mãos)."""
import os
NOME, NOME_COLECAO = "controle_videogame", "PROP_CONTROLE_VIDEOGAME"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_jogo.py"), encoding="utf-8").read())
M_CORPO = mat_flat("ctl_corpo", (0.1, 0.12, 0.17), rough=0.42, coat=0.25)
M_ESC = mat_flat("ctl_detalhe", (0.035, 0.035, 0.045), rough=0.5)
M_STICK = mat_flat("ctl_borracha", (0.05, 0.05, 0.06), rough=0.8)
M_LUZ = mat_flat("ctl_luz", (0.2, 0.85, 1.0), rough=0.3, emit=(0.2, 0.85, 1.0), emit_str=0.3)
CORES = {"vermelho": (0.85, 0.08, 0.06), "verde": (0.1, 0.7, 0.2), "azul": (0.1, 0.35, 0.9), "amarelo": (0.95, 0.75, 0.05)}
M_AD = mat_tex_alpha("ctl_adesivo", os.path.join(TEXJOGO, "adesivo_jogador2.png"), rough=0.85)
def _sdf(x, y):
    """silhueta do controle: barra central + duas pegas (união suave)."""
    def caixa(px, py, hx, hy, r):
        qx, qy = abs(px) - hx + r, abs(py) - hy + r
        return math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - r
    def smin(a, b, k=0.25):
        h = max(k - abs(a - b), 0) / k
        return min(a, b) - h * h * k * 0.25
    d = caixa(x, y + 0.06, 1.05, 0.46, 0.3)
    for s in (-1, 1):
        d = smin(d, math.hypot(x - s * 1.08, y - 0.2) - 0.6)
        d = smin(d, math.hypot((x - s * 1.28) / 0.95, (y - 0.78) / 1.15) - 0.42)
    return d
pts = []
for i in range(120):
    a_ = 2 * math.pi * i / 120; dx, dy = math.cos(a_), math.sin(a_); r = 0.05
    while _sdf(dx * r, dy * r + 0.1) < 0 and r < 3: r += 0.004
    pts.append((dx * r, dy * r + 0.1))
corpo = poly_prism("ctl_corpo_centro", pts, -0.24, 0.16, M_CORPO, C)
bevel(corpo, 0.12, 4, harden=False); corpo.data.shade_smooth()
for s in (-1, 1):
    bloco(f"ctl_ombro_{s}", (s * 1.0 - 0.3, -0.52, 0.0), (s * 1.0 + 0.3, -0.36, 0.14), M_ESC, 0.05)
    rodar(bloco(f"ctl_gatilho_{s}", (-0.24, -0.12, -0.18), (0.24, 0.12, 0.1), M_ESC, 0.06), rx=0.4, loc=(s * 1.0, -0.42, -0.14))
# direcional
for a, b in [((-0.32, -0.1), (0.32, 0.1)), ((-0.1, -0.32), (0.1, 0.32))]:
    bloco("ctl_direcional", (-1.0 + a[0], -0.1 + a[1], 0.17), (-1.0 + b[0], -0.1 + b[1], 0.27), M_ESC, 0.03)
cyl("ctl_direcional_base", -1.0, -0.1, 0.13, 0.17, 0.42, 0.42, M_ESC, C, seg=28)
# botões
for (dx, dy), cor in zip([(0, -0.27), (0.27, 0), (0, 0.27), (-0.27, 0)], ["amarelo", "vermelho", "verde", "azul"]):
    cyl(f"ctl_botao_{cor}", 1.0 + dx, -0.1 + dy, 0.13, 0.25, 0.12, 0.11, mat_flat(f"ctl_botao_{cor}", CORES[cor], rough=0.3, coat=0.6), C, seg=20)
# analógicos
for s in (-1, 1):
    cyl(f"ctl_stick_base_{s}", s * 0.48, 0.3, 0.1, 0.18, 0.27, 0.27, M_ESC, C, seg=24)
    cyl(f"ctl_stick_haste_{s}", s * 0.48, 0.3, 0.18, 0.32, 0.08, 0.08, M_STICK, C, seg=12)
    cyl(f"ctl_stick_topo_{s}", s * 0.48, 0.3, 0.32, 0.4, 0.22, 0.2, M_STICK, C, seg=24)
# luz e botão central
bloco("ctl_luz_barra", (-0.55, -0.53, -0.02), (0.55, -0.49, 0.12), M_LUZ, 0.02)
cyl("ctl_luz_centro", 0, 0.22, 0.14, 0.19, 0.13, 0.13, M_LUZ, C, seg=24)
# adesivo 'JOGADOR 2' (1,05 x 0,4), levemente torto, acima do corpo
bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
w, h = 0.52, 0.2
vs = [bm.verts.new((x, y, 0.168)) for x, y in [(-w, -h), (w, -h), (w, h), (-w, h)]]
f = bm.faces.new(vs)
for l, uv in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]): l[uvl].uv = uv
ad = mesh_obj("ctl_adesivo", bm, M_AD, C); rodar(ad, rz=0.06, loc=(0, -0.24, 0))
fim("Props/Jogo", "Controle de videogame de design próprio com adesivo 'JOGADOR 2' (ctl_adesivo), barra de luz ctl_luz e corpo ctl_corpo. 3,1 x 1,7 x 0,6.", ("jogo", "videogame", "controle", "jogador 2", "prop"))
