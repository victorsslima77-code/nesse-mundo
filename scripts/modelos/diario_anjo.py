"""DIARIO DO ANJO (episódio 'O Pior Anjo da Guarda'): diário minúsculo da Mila com versão fechada (da_fechado)
e versão aberta com páginas legíveis escritas à mão + manchas de lágrima (da_aberto) + lápis dourado (da_lapis).
Origem no centro da base (z = 0). No three.js mostre da_fechado OU da_aberto conforme o plano."""
import os
NOME, NOME_COLECAO = "diario_anjo", "PROP_DIARIO_ANJO"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

TX = os.path.join(ROOT, "biblioteca", "texturas", "anjo_episodio")

M_CAPA = mat_flat("da_capa_cor", (0.90, 0.82, 0.62), rough=0.58)
M_OURO = mat_flat("da_ouro", (0.94, 0.76, 0.22), rough=0.35, metal=0.65, emit=(0.95, 0.78, 0.26), emit_str=0.35)
M_PAPEL = mat_flat("da_papel", (0.95, 0.92, 0.82), rough=0.80)
M_FITA = mat_flat("da_fita", (0.86, 0.26, 0.30), rough=0.75)
M_MAD = mat_flat("da_lapis_mad", (0.88, 0.72, 0.50), rough=0.65)
M_GRAF = mat_flat("da_grafite", (0.14, 0.14, 0.16), rough=0.45)

# 1. Versao FECHADA (centrada em x = 0, z = 0..0.38; frente -Y)
f_parts = []
f_parts.append(bloco("da_f_base", (-0.82, -1.04, 0.0), (0.82, 1.04, 0.08), M_CAPA, 0.02))
f_parts.append(bloco("da_f_lomb", (-0.86, -1.05, 0.0), (-0.72, 1.05, 0.38), M_OURO, 0.03))
f_parts.append(bloco("da_f_folhas", (-0.74, -0.98, 0.07), (0.76, 0.98, 0.31), M_PAPEL, 0.015))
f_parts.append(bloco("da_f_tampa", (-0.82, -1.04, 0.30), (0.82, 1.04, 0.38), M_CAPA, 0.02))
f_parts.append(img("da_f_arte", (-0.76, -0.98, 0.365), (0.76, 0.98, 0.392), os.path.join(TX, "diario_capa.png"), "xy", rough=0.55))
f_parts.append(bloco("da_f_fecho", (0.74, -0.22, 0.10), (0.90, 0.22, 0.34), M_OURO, 0.03))
f_parts.append(bloco("da_f_fita", (-0.12, -1.32, 0.02), (0.08, -0.96, 0.06), M_FITA, 0.01))
join(f_parts, "da_fechado")

# 2. Versao ABERTA (tambem centrada na origem para troca limpa no three.js, paginas voltadas para +Z)
a_parts = []
a_parts.append(bloco("da_a_capa_e", (-1.68, -1.05, 0.0), (-0.02, 1.05, 0.08), M_CAPA, 0.02))
a_parts.append(bloco("da_a_capa_d", (0.02, -1.05, 0.0), (1.68, 1.05, 0.08), M_CAPA, 0.02))
a_parts.append(bloco("da_a_lomb", (-0.10, -1.06, -0.02), (0.10, 1.06, 0.10), M_OURO, 0.02))
a_parts.append(bloco("da_a_pag_e", (-1.60, -0.98, 0.08), (-0.02, 0.98, 0.26), M_PAPEL, 0.02))
a_parts.append(bloco("da_a_pag_d", (0.02, -0.98, 0.08), (1.60, 0.98, 0.26), M_PAPEL, 0.02))
# Folha superior com as duas paginas legiveis (diario_paginas.png voltado para +Z)
a_parts.append(img("da_a_texto", (-1.58, -0.96, 0.245), (1.58, 0.96, 0.275), os.path.join(TX, "diario_paginas.png"), "xy", rough=0.78))
a_parts.append(bloco("da_a_fita", (-0.06, -1.30, 0.06), (0.06, 0.98, 0.285), M_FITA, 0.01))
join(a_parts, "da_aberto")

# 3. Lapis dourado minusculo
lp_parts = [
    cyl("da_lp_c", 0, 0, 0.15, 1.35, 0.075, 0.075, M_OURO, C, seg=6),
    cyl("da_lp_p", 0, 0, 1.35, 1.58, 0.075, 0.020, M_MAD, C, seg=6),
    cyl("da_lp_g", 0, 0, 1.56, 1.66, 0.022, 0.004, M_GRAF, C, seg=6),
]
lp = join(lp_parts, "da_lapis")
lp.location = (2.05, 0.0, 0.08)
lp.rotation_euler = (math.pi / 2, 0.0, 0.18)

fim(
    "Props/Personagem",
    "Diario minusculo da anjinha Mila em duas pecas (da_fechado e da_aberto com paginas escritas e manchas de lagrima) + lapis dourado (da_lapis). Origem no centro da base.",
    ("diario", "caderno", "anjo", "prop"),
)
