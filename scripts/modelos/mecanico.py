"""SEU BENTO, o MECÂNICO (coadjuvante reutilizável): avatar R6 de blocos com macacão azul (zíper, bolsos, crachá "BENTO" e
manchas de graxa pintados na peça), mangas arregaçadas, luvas de couro, botas marrons e cinto de ferramentas com o rádio
de cinto (`mec_radio`, luz `mec_radio_luz`: emissivo apagado 0,2 / chiando ~4). Sem cabelo fixo: use `cabelo_repicado`
de cabelos_destaque com material grisalho. Mesmos ossos e faixa de rosto do protagonista. Use em escala 1,06.
Uso: blender -b --factory-startup --python scripts/modelos/mecanico.py"""
NOME, NOME_COLECAO = "mecanico", "PERSONAGEM_MECANICO"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "mecanico")
M_PELE = mat_flat("mec_pele", (0.70, 0.48, 0.34), rough=0.62)
M_ROSTO = mat_flat("mec_rosto", (1, 1, 1), rough=0.62)
M_LUVA = mat_flat("mec_luva", (0.42, 0.26, 0.13), rough=0.6)
M_BOTA = mat_flat("mec_bota", (0.30, 0.18, 0.09), rough=0.55)
M_SOLA = mat_flat("mec_sola", (0.08, 0.06, 0.05), rough=0.8)
M_CINTO = mat_flat("mec_cinto", (0.22, 0.13, 0.07), rough=0.55)
M_FIVELA = mat_flat("mec_fivela", (0.62, 0.62, 0.60), rough=0.35, metal=0.8)
M_RADIO = mat_flat("mec_radio_corpo", (0.10, 0.11, 0.12), rough=0.5)
M_RADIO_LUZ = mat_flat("mec_radio_luz_mat", (0.95, 0.30, 0.10), rough=0.3, emit=(1.0, 0.35, 0.1), emit_str=0.2)
M_FERRO = mat_flat("mec_ferramenta", (0.55, 0.57, 0.6), rough=0.3, metal=0.9)
M_PANO = mat_flat("mec_pano", (0.75, 0.15, 0.12), rough=0.8)
M_FRENTE = mat_tex("mec_macacao_frente", os.path.join(TX, "frente.png"), rough=0.72)
M_COSTAS = mat_tex("mec_macacao_costas", os.path.join(TX, "costas.png"), rough=0.72)
M_LADO = mat_tex("mec_macacao_lado", os.path.join(TX, "lado.png"), rough=0.72)
M_MANGA = mat_tex("mec_macacao_manga", os.path.join(TX, "manga.png"), rough=0.72)
M_CALCA = mat_tex("mec_macacao_perna", os.path.join(TX, "calca.png"), rough=0.72)
M_AZUL = mat_flat("mec_macacao_liso", (0.17, 0.29, 0.47), rough=0.72)


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO),
                              {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_LADO, "topo": M_AZUL})
    # cinto de ferramentas: cinto, fivela, chave pendurada (direita), pano vermelho (trás) e o rádio no lado esquerdo
    pc = [bloco("cinto_base", (-1.03, -0.53, 1.96), (1.03, 0.53, 2.18), M_CINTO, 0.04),
          bloco("cinto_fivela", (-0.18, -0.58, 1.98), (0.18, -0.5, 2.16), M_FIVELA, 0.02),
          bloco("cinto_bolsa", (-0.95, -0.66, 1.55), (-0.45, -0.45, 2.1), M_CINTO, 0.05),
          bloco("cinto_chave", (-0.78, -0.72, 1.25), (-0.66, -0.66, 2.0), M_FERRO, 0.02),
          bloco("cinto_pano", (0.1, 0.52, 1.5), (0.55, 0.6, 2.1), M_PANO, 0.03)]
    o["cinto"] = join(pc, "cinto")
    # rádio de cinto (walkie-talkie) — lado esquerdo do personagem (+X), antena para cima
    rad = [bloco("radio_c", (1.02, -0.22, 1.45), (1.22, 0.22, 2.25), M_RADIO, 0.05),
           cyl("radio_ant", 1.12, 0.12, 2.2, 2.75, 0.04, mat=M_RADIO, c=C, seg=8),
           bloco("radio_grade", (1.21, -0.16, 1.55), (1.235, 0.16, 1.9), M_FERRO, 0.0)]
    o["mec_radio"] = join(rad, "mec_radio")
    o["mec_radio_luz"] = bloco("mec_radio_luz", (1.205, -0.08, 2.08), (1.24, 0.08, 2.18), M_RADIO_LUZ, 0.0)
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.49, 0.5), (x1, 0.49, Z_QUADRIL),
                                         {"frente": M_CALCA, "costas": M_CALCA, "lado": M_CALCA, "topo": M_AZUL}, 0.1)
        bota = bloco(f"bota_{lado}", (min(0, s) * 1.02, -0.7, 0.10), (max(0, s) * 1.02, 0.52, 0.72), M_BOTA, 0.13)
        sola = bloco(f"sola_{lado}", (min(0, s) * 1.04, -0.74, 0.0), (max(0, s) * 1.04, 0.55, 0.14), M_SOLA, 0.04)
        o[f"sapato_{lado}"] = join([bota, sola], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco_faces(f"manga_{lado}", (ax0 - s * 0.03, -0.53, 2.75), (ax1 + s * 0.03, 0.53, Z_OMBRO),
                            {"frente": M_MANGA, "costas": M_MANGA, "lado": M_MANGA, "topo": M_AZUL}, 0.1)
        ante = bloco(f"antebraco_{lado}", (ax0 + s * 0.03, -0.46, 2.4), (ax1 - s * 0.03, 0.46, 2.8), M_PELE, 0.1)
        luva = bloco(f"luva_{lado}", (ax0 + s * 0.0, -0.49, 1.94), (ax1 - s * 0.0, 0.49, 2.46), M_LUVA, 0.12)
        o[f"braco_{lado}"] = join([manga, ante, luva], f"braco_{lado}")
    cabeca_padrao(o, M_PELE, M_ROSTO)
    return o


objs = construir()
esqueleto(objs, "mecanico", {"cinto": "tronco", "mec_radio": "tronco", "mec_radio_luz": "tronco"})
fim("Personagens", "Seu Bento, mecânico de blocos: macacão azul com zíper, crachá BENTO e graxa pintados na peça, luvas de couro, botas, cinto de ferramentas e rádio de cinto (mec_radio, luz mec_radio_luz). Sem cabelo fixo (usar cabelo_repicado grisalho).", ("personagem", "mecanico", "coadjuvante", "avatar"))
