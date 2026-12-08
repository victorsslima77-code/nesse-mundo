"""GUARDA DO POÇO (coadjuvante/figurante de autoridade, reutilizável): avatar R6 de blocos com farda cinza-azulada
(abotoamento, bolsos, distintivo de latão, tarja "GUARDA" no peito e nas costas, platinas e emblema do núcleo pintados
na peça), calça escura com faixa lateral, botas pretas, cinto com bolsa, rádio de ombro, capacete com aba e distintivo, e
lanterna na mão direita (`lanterna`, lente `gp_lanterna_luz`: emissivo 0,3 apagada / ~6 acesa; no three.js ponha um
SpotLight na ponta, apontando para −Y local da mão). SEM arma. Mesmos ossos e faixa de rosto do protagonista.
O capacete (`capacete`, preso ao osso cabeca) dispensa cabelo. Use em escala 1,06.
Uso: python scripts/modelos/guarda_poco_texturas.py && blender -b --factory-startup --python scripts/modelos/guarda_poco.py"""
NOME, NOME_COLECAO = "guarda_poco", "PERSONAGEM_GUARDA_POCO"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read())
from mathutils import Matrix
TX = os.path.join(ROOT, "biblioteca", "texturas", "guarda_poco")
M_PELE = mat_flat("gp_pele", (0.56, 0.38, 0.26), rough=0.62)
M_ROSTO = mat_flat("gp_rosto", (1, 1, 1), rough=0.62)
M_BOTA = mat_flat("gp_bota", (0.05, 0.05, 0.06), rough=0.45)
M_SOLA = mat_flat("gp_sola", (0.02, 0.02, 0.02), rough=0.8)
M_CINTO = mat_flat("gp_cinto", (0.06, 0.06, 0.07), rough=0.5)
M_FIVELA = mat_flat("gp_fivela", (0.78, 0.6, 0.25), rough=0.3, metal=0.9)
M_CAPACETE = mat_flat("gp_capacete", (0.20, 0.25, 0.32), rough=0.35, coat=0.4)
M_ABA = mat_flat("gp_capacete_aba", (0.08, 0.09, 0.11), rough=0.4)
M_LATAO = mat_flat("gp_latao", (0.80, 0.60, 0.22), rough=0.3, metal=0.9)
M_PRETO = mat_flat("gp_preto", (0.08, 0.08, 0.09), rough=0.5)
M_LANT = mat_flat("gp_lanterna_corpo", (0.12, 0.13, 0.15), rough=0.4, metal=0.5)
M_LUZ = mat_flat("gp_lanterna_luz_mat", (1.0, 0.95, 0.8), rough=0.2, emit=(1.0, 0.93, 0.75), emit_str=0.3)
M_RADIO_LUZ = mat_flat("gp_radio_luz_mat", (0.2, 0.9, 0.3), rough=0.3, emit=(0.2, 1.0, 0.3), emit_str=1.5)
M_FRENTE = mat_tex("gp_farda_frente", os.path.join(TX, "frente.png"), rough=0.72)
M_COSTAS = mat_tex("gp_farda_costas", os.path.join(TX, "costas.png"), rough=0.72)
M_LADO = mat_tex("gp_farda_lado", os.path.join(TX, "lado.png"), rough=0.72)
M_MANGA = mat_tex("gp_farda_manga", os.path.join(TX, "manga.png"), rough=0.72)
M_CALCA = mat_tex("gp_calca", os.path.join(TX, "calca.png"), rough=0.75)
M_CALCA_L = mat_tex("gp_calca_lado", os.path.join(TX, "calca_lado.png"), rough=0.75)
M_FARDA = mat_flat("gp_farda_liso", (0.41, 0.49, 0.58), rough=0.72)
M_CALCA_LISO = mat_flat("gp_calca_liso", (0.26, 0.31, 0.39), rough=0.75)


def deitado(o, x, z):
    """cilindro feito em pé na origem → deitado apontando para a frente (−Y), em (x, ·, z)"""
    o.data.transform(Matrix.Rotation(math.pi / 2, 4, "X")); o.data.transform(Matrix.Translation((x, 0, z)))
    return o


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO),
                              {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_LADO, "topo": M_FARDA})
    pc = [bloco("cinto_base", (-1.03, -0.53, 1.96), (1.03, 0.53, 2.2), M_CINTO, 0.04),
          bloco("cinto_fivela", (-0.2, -0.59, 1.98), (0.2, -0.5, 2.18), M_FIVELA, 0.02),
          bloco("cinto_bolsa", (0.45, -0.66, 1.6), (0.92, -0.45, 2.12), M_CINTO, 0.05),
          bloco("cinto_bolsa_d", (-0.92, -0.62, 1.7), (-0.6, -0.45, 2.12), M_CINTO, 0.05)]
    o["cinto"] = join(pc, "cinto")
    # rádio de ombro (lado esquerdo do personagem, +X), com luz verde
    rad = [bloco("radio_c", (0.55, -0.66, 3.35), (0.85, -0.47, 3.8), M_PRETO, 0.05),
           cyl("radio_ant", 0.78, -0.56, 3.75, 4.15, 0.035, mat=M_PRETO, c=C, seg=8),
           bloco("radio_luz", (0.6, -0.68, 3.68), (0.68, -0.65, 3.75), M_RADIO_LUZ, 0.0)]
    o["radio_ombro"] = join(rad, "radio_ombro")
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.49, 0.55), (x1, 0.49, Z_QUADRIL),
                                         {"frente": M_CALCA, "costas": M_CALCA, "lado": M_CALCA_L, "topo": M_CALCA_LISO}, 0.1)
        bota = bloco(f"bota_{lado}", (min(0, s) * 1.02, -0.68, 0.10), (max(0, s) * 1.02, 0.52, 0.85), M_BOTA, 0.13)
        sola = bloco(f"sola_{lado}", (min(0, s) * 1.04, -0.72, 0.0), (max(0, s) * 1.04, 0.55, 0.14), M_SOLA, 0.04)
        o[f"sapato_{lado}"] = join([bota, sola], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco_faces(f"manga_{lado}", (ax0, -0.5, 2.42), (ax1, 0.5, Z_OMBRO),
                            {"frente": M_MANGA, "costas": M_MANGA, "lado": M_MANGA, "topo": M_FARDA}, 0.1)
        mao = bloco(f"mao_{lado}", (ax0 + s * 0.04, -0.46, 1.95), (ax1 - s * 0.04, 0.46, 2.45), M_PELE, 0.12)
        o[f"braco_{lado}"] = join([manga, mao], f"braco_{lado}")
    # lanterna na mão direita (−X), apontando para a frente
    lt = [deitado(cyl("lant_corpo", 0, 0, 0.3, 1.35, 0.15, mat=M_LANT, c=C, seg=20), -1.5, 2.15),
          deitado(cyl("lant_cabeca", 0, 0, 1.35, 1.72, 0.17, 0.27, mat=M_LANT, c=C, seg=24), -1.5, 2.15),
          deitado(cyl("lant_anel", 0, 0, 1.68, 1.76, 0.29, mat=M_LATAO, c=C, seg=24), -1.5, 2.15),
          deitado(cyl("lant_botao", 0, 0, 0.95, 1.1, 0.06, mat=M_PRETO, c=C, seg=8), -1.5, 2.15)]
    lt[3].data.transform(Matrix.Translation((0, 0, 0.15)))
    o["lanterna"] = join(lt, "lanterna")
    o["gp_lanterna_luz"] = deitado(cyl("gp_lanterna_luz", 0, 0, 1.73, 1.765, 0.24, mat=M_LUZ, c=C, seg=24), -1.5, 2.15)
    cabeca_padrao(o, M_PELE, M_ROSTO)
    # capacete: cúpula acima da faixa do rosto + aba em volta + distintivo de latão na frente
    z = CAB_Z0
    cup = [(0.0, z + 1.42), (0.42, z + 1.40), (0.66, z + 1.30), (0.80, z + 1.12), (0.84, z + 0.98),
           (0.84, z + 0.94), (0.0, z + 0.94)]
    aba = [(0.80, z + 0.93), (1.04, z + 0.90), (1.06, z + 0.95), (0.84, z + 1.02), (0.80, z + 0.93)]
    cap = [torno("cap_cupula", cup, M_CAPACETE), torno("cap_aba", aba, M_ABA),
           bloco("cap_faixa_frente", (-0.16, -0.9, z + 1.02), (0.16, -0.78, z + 1.24), M_LATAO, 0.04)]
    o["capacete"] = join(cap, "capacete")
    return o


objs = construir()
esqueleto(objs, "guarda_poco", {"cinto": "tronco", "radio_ombro": "tronco", "capacete": "cabeca",
                                "lanterna": "braco_d", "gp_lanterna_luz": "braco_d"})
fim("Personagens", "Guarda do poço de blocos: farda cinza-azulada com distintivo de latão e tarja GUARDA pintados na peça, calça escura com faixa, botas pretas, cinto, rádio de ombro, capacete com aba e lanterna na mão direita (luz gp_lanterna_luz). Sem arma, sem cabelo (o capacete cobre).", ("personagem", "guarda", "coadjuvante", "avatar"))
