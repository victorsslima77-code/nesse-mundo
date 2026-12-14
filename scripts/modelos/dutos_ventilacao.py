"""DUTOS DE VENTILAÇÃO (por dentro): túnel de chapa onde só uma criança cabe engatinhando. Vão interno 3,6 de largura
(x ±1,8) × 3,0 de altura (z 0..3), reto de y −20 a 20 e uma curva de 90° para +X no fim (y 20..24, até x 20).
- Chapa com emendas e rebites `duto_*`; grades no piso `duto_grade_<i>` (y −12, 0, 12) com a luz do cômodo embaixo
  (`duto_luz_baixo_<i>`, emissivo quente/frio: troque a cor por plano). Poeira/teias no three.js.
- Grade da ponta `duto_grade_fim` (x 20, origem na dobradiça de baixo; gire em Y para "chutar" e abrir).
Origem no piso do duto, centro do trecho reto. Use também como passagem entre o `submarino_interior`, a `fabrica_racao`
e a `cabine_capitao` (planos fechados, ninguém vê a geografia).
Uso: blender -b --factory-startup --python scripts/modelos/dutos_ventilacao.py"""
NOME, NOME_COLECAO = "dutos_ventilacao", "CENARIO_DUTOS_VENTILACAO"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_sub.py"), encoding="utf-8").read())
sem_mundo()
M_LUZQ = mat_flat("dv_luz_quente_mat", (1, 0.8, 0.5), rough=0.5, emit=(1, 0.75, 0.4), emit_str=2.5)
M_LUZF = mat_flat("dv_luz_fria_mat", (0.7, 0.85, 1.0), rough=0.5, emit=(0.6, 0.8, 1.0), emit_str=2.0)
W, HH, E = 1.8, 3.0, 0.25
grades = (-12, 0, 12)
def trecho(n, y0, y1):
    segs = []; ys = [y0]
    for g in grades:
        if y0 < g - 1.2 < y1: ys += [g - 1.2, g + 1.2]
    ys.append(y1)
    for i in range(0, len(ys) - 1, 2):
        segs.append((ys[i], ys[i + 1]))
    for k, (a, b) in enumerate(segs):
        uv_caixa(bloco(f"duto_piso_{n}_{k}", (-W - E, a, -E), (W + E, b, 0), M_CHAPA, 0), 3)
    for g in grades:
        if y0 < g < y1:
            bloco(f"duto_piso_lado2_{n}_{g}", (-W - E, g - 1.2, -E), (-1.3, g + 1.2, 0), M_CHAPA, 0); bloco(f"duto_piso_lado3_{n}_{g}", (1.3, g - 1.2, -E), (W + E, g + 1.2, 0), M_CHAPA, 0)
    for s in (-1, 1): uv_caixa(bloco(f"duto_parede_{n}_{s}", (s * W, y0, 0) if s > 0 else (-W - E, y0, 0), (W + E, y1, HH) if s > 0 else (-W, y1, HH), M_CHAPA, 0), 3)
    uv_caixa(bloco(f"duto_teto_{n}", (-W - E, y0, HH), (W + E, y1, HH + E), M_CHAPA, 0), 3)
    for y in range(int(y0) + 2, int(y1), 4):
        bloco(f"duto_emenda_{n}_{y}", (-W, y - 0.08, HH - 0.12), (W, y + 0.08, HH), M_ACO, 0.02)
        for s in (-1, 1):
            bloco(f"duto_emenda_lado_{n}_{y}_{s}", (s * W - (0.12 if s > 0 else 0), y - 0.08, 0), (s * W + (0 if s > 0 else 0.12), y + 0.08, HH), M_ACO, 0.02)
            for z in (0.5, 1.5, 2.5): sphere(f"duto_rebite_{n}_{y}_{s}_{z}", (s * (W - 0.05), y + 0.2, z), 0.07, M_ACO, C, 1)
trecho("reto", -20, 20)
for k, g in enumerate(grades):
    gr = [bloco(f"duto_grade_{k}_mold", (-1.3, g - 1.2, -0.06), (1.3, g + 1.2, 0.0), M_ACO_ESC, 0.02)]
    for j in range(7): gr.append(bloco(f"duto_grade_{k}_{j}", (-1.2, g - 1.05 + j * 0.33, -0.1), (1.2, g - 0.9 + j * 0.33, 0.0), M_ACO_ESC, 0))
    join(gr, f"duto_grade_{k}")
    plane(f"duto_luz_baixo_{k}", (-1.3, g - 1.2), (1.3, g + 1.2), -3.0, M_LUZQ if k != 1 else M_LUZF, C)
# curva e trecho para +X
uv_caixa(bloco("duto_fundo", (-W - E, 24, -E), (W + E, 24 + E, HH + E), M_CHAPA, 0), 3)
uv_caixa(bloco("duto_curva_piso", (-W - E, 20, -E), (20, 24, 0), M_CHAPA, 0), 3)
uv_caixa(bloco("duto_curva_teto", (-W - E, 20, HH), (20, 24, HH + E), M_CHAPA, 0), 3)
uv_caixa(bloco("duto_curva_parede", (W, 20 - E, 0), (20, 20, HH), M_CHAPA, 0), 3)
uv_caixa(bloco("duto_curva_parede2", (-W, 24, 0), (20, 24 + E, HH), M_CHAPA, 0), 3)
gr = [bloco("dgf_mold", (-0.06, -1.8, 0), (0.06, 1.8, 3.0), M_ACO_ESC, 0.02)]
for j in range(7): gr.append(bloco(f"dgf_{j}", (-0.08, -1.7, 0.2 + j * 0.38), (0.06, 1.7, 0.34 + j * 0.38), M_ACO_ESC, 0))
g = join(gr, "duto_grade_fim"); g.location = (20, 22, 0)
plane("duto_luz_fim", (20.5, 20), (21, 24), 0, M_LUZQ, C)
cameras("CAM_DUTOS", [("cam_dv_frente", (0, 16, 1.8), (0, -10, 1.2), 14), ("cam_dv_grade", (0.8, 3, 2.6), (0, 0, -2), 18), ("cam_dv_curva", (0, 5, 2.0), (16, 22, 1.5), 16)])
luzes_revisao([(0, y, 2.5) for y in (-15, -5, 5, 15)], 150, (0.9, 0.85, 0.7))
fim("Cenarios", "Duto de ventilação por dentro (para engatinhar): chapa com emendas e rebites, grades no piso com a luz do cômodo embaixo, curva e grade da ponta.",
    ("cenario", "submarino", "duto", "ventilacao", "tunel"))
