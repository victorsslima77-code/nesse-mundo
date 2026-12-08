"""ZUMBI (reutilizável, versão família, sem sangue): avatar R6 de blocos com pele verde-acinzentada, camisa e calça rasgadas
com traços pintados na peça, sapatos gastos e cabelo ralo. Mesmos ossos e faixa de rosto do protagonista
(rosto do kit: use `meme_olhos_vazios`, `bravo`, `furioso`...). Para a horda, troque no three.js as cores dos materiais
zum_pele, zum_camisa_* (as texturas são claras e neutras: a cor do material tinge), zum_calca, zum_cabelo, zum_sapato.
A postura curvada e os braços para a frente são pose (osso tronco x>0, braços x<0).
Uso: blender -b --factory-startup --python scripts/modelos/zumbi.py"""
NOME, NOME_COLECAO = "zumbi", "PERSONAGEM_ZUMBI"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "zumbi")
M_PELE = mat_flat("zum_pele", (0.42, 0.55, 0.40), rough=0.66)
M_ROSTO = mat_flat("zum_rosto", (1, 1, 1), rough=0.62)
M_SAPATO = mat_flat("zum_sapato", (0.20, 0.15, 0.11), rough=0.75)
M_SOLA = mat_flat("zum_sola", (0.07, 0.06, 0.05), rough=0.8)
M_CABELO = mat_flat("zum_cabelo", (0.12, 0.10, 0.08), rough=0.9)
M_FRENTE = mat_tex("zum_camisa_frente", os.path.join(TX, "frente.png"), rough=0.75)
M_COSTAS = mat_tex("zum_camisa_costas", os.path.join(TX, "costas.png"), rough=0.75)
M_LADO = mat_tex("zum_camisa_lado", os.path.join(TX, "lado.png"), rough=0.75)
M_MANGA = mat_tex("zum_camisa_manga", os.path.join(TX, "manga.png"), rough=0.75)
M_CALCA = mat_tex("zum_calca", os.path.join(TX, "calca.png"), rough=0.75)
M_CALCA_LISA = mat_flat("zum_calca_lisa", (0.62, 0.61, 0.60), rough=0.75)


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO),
                              {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_LADO, "topo": M_LADO})
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.49, 0.42), (x1, 0.49, Z_QUADRIL),
                                         {"frente": M_CALCA, "costas": M_CALCA, "lado": M_CALCA, "topo": M_CALCA_LISA}, 0.1)
        sap = bloco(f"sapato_c_{lado}", (min(0, s), -0.64, 0.10), (max(0, s), 0.50, 0.50), M_SAPATO, 0.13)
        sola = bloco(f"sola_{lado}", (min(0, s) * 1.02, -0.67, 0.0), (max(0, s) * 1.02, 0.53, 0.12), M_SOLA, 0.04)
        o[f"sapato_{lado}"] = join([sap, sola], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        # manga 3/4 (rasgada) + antebraço e mão de pele
        manga = bloco_faces(f"manga_{lado}", (ax0 - s * 0.02, -0.51, 2.9), (ax1 + s * 0.02, 0.51, Z_OMBRO),
                            {"frente": M_MANGA, "costas": M_MANGA, "lado": M_MANGA, "topo": M_LADO}, 0.1)
        pele = bloco(f"braco_pele_{lado}", (ax0 + s * 0.03, -0.46, 1.96), (ax1 - s * 0.03, 0.46, 2.95), M_PELE, 0.12)
        o[f"braco_{lado}"] = join([manga, pele], f"braco_{lado}")
    cabeca_padrao(o, M_PELE, M_ROSTO)
    # cabelo ralo: calota baixa com falhas (3 tufos) — fica acima de z 5,12 na frente (olhos livres)
    tufos = []
    for k, (ax, ay, sx) in enumerate(((0.0, 0.18, 1.0), (-0.38, -0.18, 0.55), (0.42, 0.05, 0.6))):
        tufos.append(sphere(f"tufo_{k}", (ax, ay, 5.2), 0.62 * sx, M_CABELO, C, sub=3, scale=(1, 1, 0.42)))
    o["cabelo"] = join(tufos, "cabelo")
    return o


objs = construir()
esqueleto(objs, "zumbi", {"cabelo": "cabeca"})
fim("Personagens", "Zumbi de blocos versão família: pele verde-acinzentada, camisa e calça rasgadas pintadas na peça, cabelo ralo; cores por material para a horda.", ("personagem", "zumbi", "horda", "avatar"))
