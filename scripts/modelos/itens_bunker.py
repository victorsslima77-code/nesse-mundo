"""ITENS DO BUNKER (props pequenos, cor chapada):
- `radio_walkie` (corpo + antena + botão; luz `radio_walkie_luz`, emissivo apagado 0,2 / chiando ~4): rádio de mão, igual ao do Bento
  (a filha usa este). Origem na base, alto-falante para -Y. ~0,7 × 0,4 × 2,0
- `caixa_som` (caixinha de som portátil com alça, alto-falantes e luz `caixa_som_luz` ciano). ~1,8 × 0,8 × 1,1, em (4, 0)
- `panela` (panela de alumínio amassada com cabo). em (8, 0)
- `chave_inglesa` (chave grande de mecânico). em (12, 0)
Uso: blender -b --factory-startup --python scripts/modelos/itens_bunker.py"""
NOME, NOME_COLECAO = "itens_bunker", "PROP_ITENS_BUNKER"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
M_PRETO = mat_flat("ib_plastico_preto", (0.08, 0.09, 0.10), rough=0.5)
M_GRADE = mat_flat("ib_grade", (0.32, 0.33, 0.35), rough=0.4, metal=0.7)
M_LUZ_R = mat_flat("ib_luz_radio", (0.95, 0.3, 0.1), rough=0.3, emit=(1, 0.35, 0.1), emit_str=0.2)
M_AMAR = mat_flat("ib_amarelo", (0.95, 0.70, 0.08), rough=0.5)
M_CAIXA = mat_flat("ib_caixa_som", (0.85, 0.18, 0.22), rough=0.45)
M_LUZ_C = mat_flat("ib_luz_caixa", (0.2, 0.9, 1.0), rough=0.3, emit=(0.2, 0.9, 1.0), emit_str=0.5)
M_ALU = mat_flat("ib_aluminio", (0.70, 0.71, 0.72), rough=0.35, metal=0.85)
M_CABO = mat_flat("ib_cabo", (0.12, 0.10, 0.09), rough=0.6)
M_ACO = mat_flat("ib_aco", (0.58, 0.6, 0.64), rough=0.3, metal=0.9)
# rádio
r = [bloco("rw_corpo", (-0.35, -0.2, 0.0), (0.35, 0.2, 1.4), M_PRETO, 0.08),
     bloco("rw_faixa", (-0.37, -0.22, 1.05), (0.37, 0.22, 1.15), M_AMAR, 0.02),
     cyl("rw_antena", 0.2, 0.05, 1.35, 2.05, 0.05, mat=M_PRETO, c=C, seg=8),
     bloco("rw_botao", (-0.4, -0.08, 0.7), (-0.35, 0.08, 1.0), M_GRADE, 0.01)]
for i in range(5):
    r.append(bloco(f"rw_fenda_{i}", (-0.25, -0.215, 0.2 + i * 0.13), (0.25, -0.19, 0.26 + i * 0.13), M_GRADE, 0))
join(r, "radio_walkie")
bloco("radio_walkie_luz", (-0.08, -0.23, 1.22), (0.08, -0.19, 1.32), M_LUZ_R, 0)
# caixa de som
X = 4.0
cs = [bloco("cs_corpo", (X - 0.9, -0.4, 0.0), (X + 0.9, 0.4, 0.9), M_CAIXA, 0.18),
      bloco("cs_alca_e", (X - 0.7, -0.08, 0.85), (X - 0.55, 0.08, 1.15), M_PRETO, 0.03),
      bloco("cs_alca_d", (X + 0.55, -0.08, 0.85), (X + 0.7, 0.08, 1.15), M_PRETO, 0.03),
      bloco("cs_alca_t", (X - 0.7, -0.08, 1.05), (X + 0.7, 0.08, 1.18), M_PRETO, 0.04)]
for sx in (-0.45, 0.45):
    a = cyl(f"cs_falante_{sx}", 0, 0, 0, 0.06, 0.32, mat=M_PRETO, c=C, seg=24); rodar(a, rx=math.pi / 2, loc=(X + sx, -0.38, 0.45))
    b = cyl(f"cs_cone_{sx}", 0, 0, 0, 0.07, 0.14, mat=M_GRADE, c=C, seg=16); rodar(b, rx=math.pi / 2, loc=(X + sx, -0.4, 0.45))
    cs += [a, b]
join(cs, "caixa_som")
bloco("caixa_som_luz", (X - 0.12, -0.42, 0.72), (X + 0.12, -0.38, 0.8), M_LUZ_C, 0)
# panela
X = 8.0
p = [cyl("pn_corpo", X, 0, 0.0, 0.8, 0.85, mat=M_ALU, c=C, seg=28, caps=True),
     cyl("pn_borda", X, 0, 0.76, 0.84, 0.9, mat=M_ALU, c=C, seg=28),
     bloco("pn_cabo", (X + 0.85, -0.1, 0.6), (X + 2.1, 0.1, 0.75), M_CABO, 0.05)]
join(p, "panela")
# chave inglesa
X = 12.0
ch = [bloco("ci_cabo", (X - 0.12, -0.04, 0.0), (X + 0.12, 0.04, 1.6), M_ACO, 0.03),
      bloco("ci_boca_a", (X - 0.3, -0.05, 1.55), (X - 0.05, 0.05, 2.0), M_ACO, 0.03),
      bloco("ci_boca_b", (X + 0.05, -0.05, 1.55), (X + 0.3, 0.05, 1.9), M_ACO, 0.03),
      bloco("ci_base", (X - 0.3, -0.05, 1.45), (X + 0.3, 0.05, 1.6), M_ACO, 0.03)]
join(ch, "chave_inglesa")
fim("Props/Personagem", "Itens do bunker: radio_walkie (+ luz), caixa_som (+ luz), panela, chave_inglesa.", ("radio", "caixa de som", "panela", "chave", "bunker"))
