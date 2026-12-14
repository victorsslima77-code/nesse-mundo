"""CAPITÃO DO SUBMARINO (antagonista, reutilizável como comandante/almirante): avatar R6 de blocos com farda branca
(gola alta azul-marinho, abotoamento duplo com botões dourados, barretas de condecoração e traços pintados na peça),
dragonas douradas 3D nos ombros (`dragona_e/d`), galões dourados nos punhos, calça azul-marinho com faixa dourada,
sapatos pretos, cinto com fivela e quepe branco com pala preta e distintivo dourado (`quepe`, osso cabeca).
SEM cabelo fixo: use `cabelos_destaque` (sugestão `franja_lateral` grisalho); o quepe cobre o alto da cabeça.
Mesmos ossos e faixa de rosto do protagonista. Use em escala 1,08.
Uso: python scripts/modelos/submarino_texturas.py && blender -b --factory-startup --python scripts/modelos/capitao.py"""
NOME, NOME_COLECAO = "capitao", "PERSONAGEM_CAPITAO"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "submarino")
M_PELE = mat_flat("cp_pele", (0.72, 0.52, 0.38), rough=0.62)
M_ROSTO = mat_flat("cp_rosto", (1, 1, 1), rough=0.62)
M_SAPATO = mat_flat("cp_sapato", (0.04, 0.04, 0.05), rough=0.35, coat=0.3)
M_SOLA = mat_flat("cp_sola", (0.02, 0.02, 0.02), rough=0.8)
M_OURO = mat_flat("cp_ouro", (0.85, 0.66, 0.24), rough=0.3, metal=0.9)
M_MARINHO = mat_flat("cp_marinho", (0.11, 0.14, 0.25), rough=0.6)
M_BRANCO = mat_flat("cp_branco", (0.92, 0.91, 0.87), rough=0.55)
M_PALA = mat_flat("cp_pala", (0.03, 0.03, 0.04), rough=0.25, coat=0.5)
def T(n): return mat_tex(f"cp_{n}", os.path.join(TX, f"capitao_{n}.png"), rough=0.6)
M_FRENTE, M_COSTAS, M_LADO, M_MANGA, M_CALCA, M_CALCA_L = T("frente"), T("costas"), T("lado"), T("manga"), T("calca"), T("calca_lado")
def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO), {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_LADO, "topo": M_BRANCO})
    o["cinto"] = join([bloco("cinto_base", (-1.03, -0.53, 1.96), (1.03, 0.53, 2.22), M_MARINHO, 0.04),
                       bloco("cinto_fivela", (-0.22, -0.6, 1.98), (0.22, -0.5, 2.2), M_OURO, 0.02)], "cinto")
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.49, 0.55), (x1, 0.49, Z_QUADRIL), {"frente": M_CALCA, "costas": M_CALCA, "lado": M_CALCA_L, "topo": M_MARINHO}, 0.1)
        o[f"sapato_{lado}"] = join([bloco(f"sapato_{lado}", (min(0, s) * 1.0, -0.7, 0.1), (max(0, s) * 1.0, 0.5, 0.6), M_SAPATO, 0.15),
                                    bloco(f"sola_{lado}", (min(0, s) * 1.02, -0.74, 0.0), (max(0, s) * 1.02, 0.53, 0.12), M_SOLA, 0.04)], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco_faces(f"manga_{lado}", (ax0, -0.5, 2.42), (ax1, 0.5, Z_OMBRO), {"frente": M_MANGA, "costas": M_MANGA, "lado": M_MANGA, "topo": M_BRANCO}, 0.1)
        mao = bloco(f"mao_{lado}", (ax0 + s * 0.04, -0.46, 1.95), (ax1 - s * 0.04, 0.46, 2.45), M_PELE, 0.12)
        o[f"braco_{lado}"] = join([manga, mao], f"braco_{lado}")
        dr = [bloco(f"dragona_{lado}_placa", (ax0 - 0.02, -0.42, Z_OMBRO - 0.02), (ax1 + 0.02, 0.42, Z_OMBRO + 0.14), M_OURO, 0.05)]
        for k in range(6):
            dr.append(cyl(f"dragona_{lado}_franja_{k}", s * 1.97, -0.35 + k * 0.14, Z_OMBRO - 0.3, Z_OMBRO, 0.045, mat=M_OURO, c=C, seg=6))
        o[f"dragona_{lado}"] = join(dr, f"dragona_{lado}")
    cabeca_padrao(o, M_PELE, M_ROSTO)
    z = CAB_Z0
    copa = [(0.0, z + 1.62), (0.55, z + 1.62), (0.98, z + 1.56), (1.04, z + 1.5), (0.9, z + 1.36), (0.86, z + 1.3), (0.0, z + 1.3)]
    faixa = [(0.86, z + 1.10), (0.88, z + 1.10), (0.9, z + 1.38), (0.86, z + 1.38)]
    q = [torno("quepe_copa", copa, M_BRANCO), torno("quepe_faixa", [(0.0, z + 1.1), (0.88, z + 1.1), (0.88, z + 1.36), (0.0, z + 1.36)], M_MARINHO),
         bloco("quepe_cordao", (-0.7, -0.92, z + 1.12), (0.7, -0.86, z + 1.2), M_OURO, 0.02)]
    pala = poly_prism("quepe_pala", [(-0.86, z + 1.12), (-1.5, z + 1.08), (-1.5, z + 1.14), (-0.86, z + 1.18)], -0.7, 0.7, M_PALA, C, axis="X")
    q.append(pala)
    q.append(bloco("quepe_distintivo", (-0.22, -0.95, z + 1.28), (0.22, -0.88, z + 1.55), M_OURO, 0.04))
    o["quepe"] = join(q, "quepe")
    return o
objs = construir()
esqueleto(objs, "capitao", {"cinto": "tronco", "quepe": "cabeca", "dragona_e": "braco_e", "dragona_d": "braco_d"})
fim("Personagens", "Capitão do submarino de blocos: farda branca com botões e condecorações pintados, dragonas douradas, calça azul-marinho com faixa, quepe branco com pala. Sem cabelo fixo (use cabelos_destaque).",
    ("personagem", "capitao", "antagonista", "avatar", "marinha"))
