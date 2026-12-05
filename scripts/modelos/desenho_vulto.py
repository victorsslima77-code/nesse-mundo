"""DESENHO DO VULTO (episódio do trem): caderno de desenho / folha de papel com espiral metálica na mão do Léo,
mostrando o desenho feito a lápis de cor do vulto da menina sobre as estrelas na janela do trem ("O VULTO NA JANELA").
Origem no centro da borda inferior (onde a mão segura), folha em pé no plano XZ (largura 1,7, altura 2,1), desenho
voltado para −Y (frente do avatar). Serve para segurar na mão ou para plano detalhe sobre a mesa."""
import os
NOME, NOME_COLECAO = "desenho_vulto", "PROP_DESENHO_VULTO"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

TX_TR = os.path.join(ROOT, "biblioteca", "texturas", "trem")
M_CAPA = mat_flat("dv_capa", (0.56, 0.38, 0.22), rough=0.78)
M_PAPEL = mat_flat("dv_papel", (0.93, 0.90, 0.82), rough=0.82)
M_ESPIRAL = mat_flat("dv_espiral", (0.22, 0.24, 0.28), rough=0.35, metal=0.85)
M_LAPIS_MAD = mat_flat("dv_lapis_mad", (0.86, 0.70, 0.48), rough=0.65)
M_LAPIS_COR = mat_flat("dv_lapis_corpo", (0.92, 0.68, 0.14), rough=0.45)
M_GRAFITE = mat_flat("dv_grafite", (0.14, 0.14, 0.16), rough=0.4)
M_BORR = mat_flat("dv_borracha", (0.90, 0.50, 0.54), rough=0.75)

W2, H = 0.85, 2.10
# Capa dura de papelão kraft atrás (+Y) + bloco de folhas + folha da frente com o desenho voltado para -Y
bloco("dv_capa", (-W2 - 0.04, 0.02, -0.02), (W2 + 0.04, 0.09, H + 0.04), M_CAPA, 0.015)
bloco("dv_bloco_folhas", (-W2, -0.02, 0.0), (W2, 0.025, H), M_PAPEL, 0.008)
# Folha principal com a arte do desenho voltada para -Y (flip=False olhando de -Y para +Y: -X esquerda, +X direita!)
img("dv_folha_desenho", (-W2 + 0.01, -0.042, 0.01), (W2 - 0.01, -0.020, H - 0.01), os.path.join(TX_TR, "desenho_vulto.png"), "xz", rough=0.82, flip=False)

# Espiral metálica no topo (z = H + 0.03)
for k in range(11):
    x = -W2 + 0.10 + k * (2 * (W2 - 0.10) / 10)
    pts = [(x, 0.03 + 0.10 * math.cos(a), H + 0.02 + 0.10 * math.sin(a)) for a in [j * (2 * math.pi / 14) for j in range(15)]]
    tube(f"dv_espiral_{k}", pts, 0.022, M_ESPIRAL, C, res=1)

# Lápis amarelo encaixado na lateral direita (+X) do caderno (opcional/dá silhueta de desenho à mão!)
lx = W2 + 0.11
cyl("dv_lapis_corpo", lx, 0.0, 0.35, 1.65, 0.055, 0.055, M_LAPIS_COR, C, seg=6)
cyl("dv_lapis_ponta", lx, 0.0, 1.65, 1.85, 0.055, 0.016, M_LAPIS_MAD, C, seg=6)
cyl("dv_lapis_grafite", lx, 0.0, 1.82, 1.92, 0.020, 0.004, M_GRAFITE, C, seg=6)
cyl("dv_lapis_anel", lx, 0.0, 0.26, 0.36, 0.058, 0.058, M_ESPIRAL, C, seg=12)
cyl("dv_lapis_borr", lx, 0.0, 0.16, 0.27, 0.054, 0.054, M_BORR, C, seg=12)

# ---------------- câmeras e luzes de revisão ----------------
CC = coll("CAM_DESENHO_VULTO")
for nome, p, t, lente in [
    ("cam_dv_frente", (0.0, -4.4, 1.08), (0.0, 0.0, 1.08), 38),
    ("cam_dv_34e", (-2.6, -3.5, 1.45), (0.0, 0.0, 1.05), 38),
    ("cam_dv_34d", (2.8, -3.4, 1.55), (0.1, 0.0, 1.05), 38),
    ("cam_dv_tras", (1.4, 3.8, 1.45), (0.0, 0.0, 1.05), 38),
]:
    cd = bpy.data.cameras.new(nome); cd.lens = lente; ob = bpy.data.objects.new(nome, cd); CC.objects.link(ob)
    ob.location = p; ob.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()

fim("Props/Personagem", "Caderno de desenho com espiral metálica, lápis encaixado na lateral e desenho a lápis de cor do vulto da menina na janela com estrelas ('O VULTO NA JANELA'). Origem na borda inferior central, desenho para −Y. 1,9 × 0,2 × 2,2.", ("trem", "desenho", "caderno", "prop", "vulto"))
