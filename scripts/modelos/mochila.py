"""MOCHILA ESCOLAR (episódio 'O Pior Anjo da Guarda'): mochila de blocos arredondados azul-royal com bolso frontal
laranja, zíperes metálicos, alça de mão no topo, duas alças acolchoadas nas costas (+Y) e bolso lateral.
Origem no centro da base (z = 0), frente para -Y. Tamanho ~2,1 x 1,35 x 2,6."""
import os
NOME, NOME_COLECAO = "mochila", "PROP_MOCHILA"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

M_AZUL = mat_flat("mc_azul", (0.14, 0.34, 0.72), rough=0.68)
M_AZUL_ESC = mat_flat("mc_azul_esc", (0.09, 0.22, 0.50), rough=0.72)
M_LARANJA = mat_flat("mc_laranja", (0.94, 0.44, 0.12), rough=0.64)
M_CINZA = mat_flat("mc_cinza", (0.18, 0.20, 0.24), rough=0.72)
M_METAL = mat_flat("mc_ziper", (0.76, 0.78, 0.82), rough=0.35, metal=0.80)

# Corpo principal arredondado + base reforcada + tampa arredondada
bloco("mc_base", (-0.98, -0.52, 0.0), (0.98, 0.52, 0.38), M_CINZA, 0.14)
bloco("mc_corpo", (-0.96, -0.50, 0.22), (0.96, 0.50, 2.38), M_AZUL, 0.26)
# Bolso frontal laranja (-Y)
bloco("mc_bolso_frente", (-0.76, -0.82, 0.24), (0.76, -0.44, 1.38), M_LARANJA, 0.16)
# Faixa/aba superior laranja e ziperes
bloco("mc_ziper_top", (-0.72, -0.54, 2.08), (0.72, -0.46, 2.18), M_METAL, 0.02)
bloco("mc_pux_top", (0.28, -0.60, 1.98), (0.40, -0.50, 2.18), M_METAL, 0.02)
bloco("mc_ziper_bolso", (-0.64, -0.85, 1.12), (0.64, -0.78, 1.20), M_METAL, 0.02)
bloco("mc_pux_bolso", (-0.22, -0.90, 1.00), (-0.10, -0.80, 1.18), M_METAL, 0.02)
# Bolsos laterais
for s, tag in ((-1, "e"), (1, "d")):
    x0, x1 = sorted((s * 0.92, s * 1.14))
    bloco(f"mc_bolso_lat_{tag}", (x0, -0.34, 0.26), (x1, 0.34, 1.10), M_AZUL_ESC, 0.08)
# Alca de mao no topo
pts_top = [(-0.34, 0.08, 2.32), (-0.30, 0.08, 2.66), (0.0, 0.08, 2.74), (0.30, 0.08, 2.66), (0.34, 0.08, 2.32)]
tube("mc_alca_topo", pts_top, 0.065, M_CINZA, C, res=3)
# Duas alcas de ombro nas costas (+Y)
for s, tag in ((-1, "e"), (1, "d")):
    pts_a = [(s * 0.52, 0.48, 2.18), (s * 0.58, 0.86, 1.85), (s * 0.62, 0.90, 1.10), (s * 0.56, 0.72, 0.50), (s * 0.52, 0.48, 0.28)]
    tube(f"mc_alca_{tag}", pts_a, 0.095, M_LARANJA, C, res=3)

fim(
    "Props/Personagem",
    "Mochila escolar de blocos arredondados azul-royal com bolso frontal laranja, ziperes metalicos, alca de topo e alcas acolchoadas nas costas. Origem no centro da base, frente -Y. 2,3 x 1,7 x 2,7.",
    ("mochila", "escola", "excursao", "prop"),
)
