"""PLACA DE CONTAGEM DE DIAS (prop): quadro de madeira pregado na parede do bunker, com faixa de título e um quadro-negro
para o número. Faces com UV 0..1 para o texto no three.js: `pc_titulo_face` ("DIAS DESDE QUE ALGUÉM TENTOU ESCALAR")
e `pc_numero_face` (o número, em giz). Giz e apagador na canaleta. Origem no centro da base, encostar a face de trás (+Y) na parede;
frente para -Y. Uso: blender -b --factory-startup --python scripts/modelos/placa_contagem.py"""
NOME, NOME_COLECAO = "placa_contagem", "PROP_PLACA_CONTAGEM"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
M_MAD = mat_foto("pc_madeira", "dark_wooden_planks", rough=0.8, tint=(0.95, 0.82, 0.66), normal=0.8)
M_TIT = mat_flat("pc_titulo_mat", (0.86, 0.78, 0.58), rough=0.8)
M_QN = mat_flat("pc_quadro_negro", (0.10, 0.16, 0.13), rough=0.9)
M_PREGO = mat_flat("pc_prego", (0.45, 0.45, 0.46), rough=0.4, metal=0.8)
M_GIZ = mat_flat("pc_giz", (0.95, 0.95, 0.92), rough=0.9)
M_APAG = mat_flat("pc_apagador", (0.35, 0.22, 0.12), rough=0.7)
W, H = 7.0, 6.0
tab = [bloco(f"pc_tabua_{i}", (-W / 2, -0.25, 0.0 + i * H / 4 + 0.03), (W / 2, 0.0, (i + 1) * H / 4 - 0.03), M_MAD, 0.04) for i in range(4)]
for o in tab: uv_caixa(o, 4)
join(tab, "pc_tabuas")
mold = [bloco("pc_mold_e", (-W / 2 - 0.3, -0.42, -0.2), (-W / 2, 0.0, H + 0.2), M_MAD, 0.05),
        bloco("pc_mold_d", (W / 2, -0.42, -0.2), (W / 2 + 0.3, 0.0, H + 0.2), M_MAD, 0.05),
        bloco("pc_mold_t", (-W / 2 - 0.3, -0.42, H), (W / 2 + 0.3, 0.0, H + 0.3), M_MAD, 0.05)]
for o in mold: uv_caixa(o, 4)
join(mold, "pc_moldura")
f = bloco("pc_titulo_face", (-W / 2 + 0.3, -0.29, H - 2.0), (W / 2 - 0.3, -0.25, H - 0.25), M_TIT, 0)
uv_caixa01(f, "xz")
n = bloco("pc_numero_face", (-W / 2 + 0.8, -0.29, 0.8), (W / 2 - 0.8, -0.25, H - 2.35), M_QN, 0)
uv_caixa01(n, "xz")
bloco("pc_canaleta", (-W / 2 + 0.6, -0.75, 0.45), (W / 2 - 0.6, -0.25, 0.65), M_MAD, 0.03)
rodar(cyl("pc_giz_0", 0, 0, -0.3, 0.3, 0.07, mat=M_GIZ, c=C, seg=8), ry=math.pi / 2, rz=0.2, loc=(-1.2, -0.5, 0.73))
bloco("pc_apagador", (1.0, -0.68, 0.65), (2.0, -0.32, 0.95), M_APAG, 0.04)
for i, (x, z) in enumerate(((-3.2, 0.4), (3.2, 0.4), (-3.2, 5.6), (3.2, 5.6))):
    rodar(cyl(f"pc_prego_{i}", 0, 0, -0.06, 0.06, 0.08, mat=M_PREGO, c=C, seg=8), rx=math.pi / 2, loc=(x, -0.27, z))
fim("Props/Cenario", "Placa de contagem de dias do bunker: tábuas, faixa de título (pc_titulo_face) e quadro-negro do número (pc_numero_face), UV 0..1.", ("placa", "bunker", "contagem"))
