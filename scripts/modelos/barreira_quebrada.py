"""BARREIRA QUEBRADA (prop do bunker_patio): o trecho leste da barricada (x 63, y −44..−16) depois que os zumbis a derrubam.
Mesmo sistema de coordenadas do `bunker_patio` (carregue junto, no lugar dos `bp_barreira_quebra_*`).
Cada peça tem a origem no pivô da base (na linha x = 63) e só gira em torno do eixo Y: para animar a queda, gire de 0 até a rotação final
(`bq_jersey_*`, `bq_chapa_*`, `bq_estaca_*`). Sacos de areia espalhados `bq_saco_*` e entulho `bq_entulho_*` ficam no chão.
O vão aberto (y −38..−22) é por onde a horda entra. Uso: blender -b --factory-startup --python scripts/modelos/barreira_quebrada.py"""
NOME, NOME_COLECAO = "barreira_quebrada", "PROP_BARREIRA_QUEBRADA"
import os, random
from mathutils import Matrix
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
rnd = random.Random(31)
M_JERSEY = mat_foto("bq_jersey", "concrete", rough=0.8, tint=(0.82, 0.8, 0.76), normal=0.8)
CHAPAS = [mat_flat(f"bq_chapa_{k}", c, rough=0.5, metal=0.55, noise=0.18, noise_scale=0.4) for k, c in
          enumerate(((0.46, 0.47, 0.48), (0.50, 0.36, 0.24), (0.32, 0.40, 0.36), (0.55, 0.52, 0.45)))]
M_SACO = mat_flat("bq_saco", (0.62, 0.55, 0.40), rough=0.9, noise=0.1, noise_scale=1.0)
M_MAD = mat_foto("bq_madeira", "dark_wooden_planks", rough=0.85, tint=(0.85, 0.75, 0.65), normal=0.8)
M_CONC = mat_foto("bq_entulho", "concrete", rough=0.9, tint=(0.7, 0.68, 0.64), normal=0.9)
X0 = 63.0

def assar(o):
    """grava a matrix_world nos vértices e zera a transformação (origem em 0,0,0)"""
    bpy.context.view_layer.update()
    mw = o.matrix_world.copy()
    for v in o.data.vertices: v.co = mw @ v.co
    o.matrix_world = Matrix.Identity(4)

def peca(nome, objs, cy, ang):
    """partes construídas com o pivô em (0,0,0): assa cada uma, junta, põe a origem em (X0, cy, 0.08) e gira em Y"""
    for p in objs: assar(p)
    o = join(objs, nome) if len(objs) > 1 else objs[0]
    assar(o); o.name = nome; o.location = (X0, cy, 0.08); o.rotation_euler = (0, ang, 0); return o

L = 7.0
for i, cy in enumerate((-40.5, -33.5, -26.5, -19.5)):
    meio = i in (1, 2)
    # bloco jersey (perfil em X, comprido em Y)
    j = poly_prism(f"bq_jersey_{i}_g", [(-1.2, 0), (1.2, 0), (0.5, 1.2), (0.4, 2.8), (-0.4, 2.8), (-0.5, 1.2)], -L / 2 + 0.05, L / 2 - 0.05, M_JERSEY, C, axis="X")
    uv_caixa(j, 4); j.rotation_euler = (0, 0, math.pi / 2)   # comprimento em Y
    peca(f"bq_jersey_{i}", [j], cy, (-1.45 if meio else -0.12 * (1 if i == 0 else -1)) + rnd.uniform(-0.05, 0.05))
    # chapa ondulada (amassada nas do meio: duas partes com dobra)
    m = CHAPAS[(i + 1) % 4]; parts = []
    h1 = 3.4 if meio else 6.2
    parts.append(box(f"bq_chapa_{i}_a", (-0.12, -L / 2 - 0.3, 2.6), (0.12, L / 2 + 0.3, 2.6 + h1), m, C, bev=0.03))
    for k in range(6):
        fy = -L / 2 + (k + 0.5) * L / 6
        parts.append(box(f"bq_chapa_{i}_f{k}", (-0.2, fy - 0.12, 2.8), (0.2, fy + 0.12, 2.6 + h1 - 0.2), m, C))
    if meio:   # parte de cima dobrada para dentro
        b = box(f"bq_chapa_{i}_b", (-0.12, -L / 2 - 0.3, 0), (0.12, L / 2 + 0.3, 2.8), m, C, bev=0.03)
        b.rotation_euler = (0, -0.9, 0); b.location = (0, 0, 2.6 + h1); parts.append(b)
    peca(f"bq_chapa_{i}", parts, cy + (0.4 if meio else 0), (-1.35 if meio else -0.35 * (1 if i == 0 else -1)) + rnd.uniform(-0.06, 0.06))
    # estacas: as do meio quebradas no chão, as das pontas tortas
    for k in range(3):
        sy = cy + (k - 1) * L / 3
        if meio:
            e = box(f"bq_estaca_{i}_{k}", (-0.15, -0.15, 0), (0.15, 0.15, 1.6 + rnd.random()), M_MAD, C, bev=0.04)
            e.location = (X0 - 3 - rnd.random() * 5, sy + rnd.uniform(-1, 1), 0.25); e.rotation_euler = (math.pi / 2 + rnd.uniform(-0.3, 0.3), 0, rnd.uniform(0, 3))
        else:
            e = box(f"bq_estaca_{i}_{k}_g", (-0.15, -0.15, 0), (0.15, 0.15, 3.0), M_MAD, C, bev=0.04)
            e.location = (0, 0, 8.0); e.rotation_euler = (0, 0.5, 0); peca(f"bq_estaca_{i}_{k}", [e], sy, -0.3 * (1 if i == 0 else -1))
# sacos de areia espalhados para dentro do pátio
for k in range(26):
    y = rnd.uniform(-42, -18); x = X0 - 1.5 - rnd.random() * (7 if -38 < y < -22 else 2.5)
    o = bola(f"bq_saco_{k}", (x, y, 0.5), 1.0, M_SACO, C, escala=(1.1, 0.6, 0.45), sub=2, amp=0.15, seed=k)
    o.rotation_euler = (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), rnd.uniform(0, 3.14))
# entulho de concreto
for k in range(18):
    y = rnd.uniform(-38, -22); x = X0 - rnd.random() * 9
    bola(f"bq_entulho_{k}", (x, y, 0.3), 0.35 + rnd.random() * 0.5, M_CONC, C, sub=1, amp=0.35, seed=k + 50)
fim("Props/Cenario", "Trecho leste da barricada do bunker derrubado (x 63, y −44..−16): jerseys tombados, chapas amassadas, estacas quebradas, sacos e entulho; peças com pivô na base para animar a queda.", ("barreira", "quebrada", "bunker", "zumbi"))
