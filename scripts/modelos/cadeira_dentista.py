"""CONSULTÓRIO MÍNIMO (flashback de "O botão de avançar"): canto de consultório com cadeira de dentista azul-clara
reclinada, base cromada, braço com refletor redondo, bandeja com instrumentos, cuspideira, armário branco com pia,
parede de azulejo branco até meia altura + parede verde-água, piso vinílico claro, quadro de dente sorridente.
Origem no centro do chão, a cadeira olha para -Y (paciente de frente para a câmera); paredes em +Y e +X."""
import os
NOME, NOME_COLECAO = "cadeira_dentista", "CENARIO_CONSULTORIO_DENTISTA"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "consultorio")
M_ESTOFADO = mat_tex("den_estofado", os.path.join(TX, "estofado.png"), rough=0.45)
M_CROMO = mat_flat("den_cromo", (0.78, 0.8, 0.82), rough=0.22, metal=1.0)
M_BRANCO = mat_flat("den_branco", (0.86, 0.86, 0.84), rough=0.4)
M_CINZA = mat_flat("den_cinza", (0.45, 0.47, 0.5), rough=0.45)
M_LUZ = mat_flat("den_refletor", (1, 0.98, 0.9), rough=0.2, emit=(1, 0.97, 0.88), emit_str=2.0)
M_AZUL = mat_tex("den_azulejo", os.path.join(TX, "azulejo.png"), rough=0.25)
M_PAREDE = mat_tex("den_parede", os.path.join(ROOT, "biblioteca", "texturas", "reboco", "aqua.png"), rough=0.8)
M_PISO = mat_tex("den_piso", os.path.join(TX, "piso.png"), rough=0.5)
M_QUADRO = mat_tex("den_quadro", os.path.join(TX, "quadro.png"), rough=0.6)
M_MADEIRA = mat_pbr("den_madeira", "wood_planks", tile=6, tint=(0.95, 0.85, 0.7))
piso = plane("den_piso", (-16, -14), (16, 14), 0, M_PISO, C); uv_mundo(piso, 6.0)
for nm, mn, mx in (("den_parede_fundo", (-16, 14, 0), (16, 14.4, 14)), ("den_parede_lado", (16, -14, 0), (16.4, 14.4, 14))):
    p = bloco(nm, mn, mx, M_PAREDE, 0); uv_mundo(p, 10.0, "auto")
    a = bloco(nm + "_azulejo", (mn[0] - (0.05 if "fundo" in nm else 0.06), mn[1] - (0.06 if "fundo" in nm else 0), 0), (mx[0], mx[1], 13.9), M_AZUL, 0)
    uv_mundo(a, 4.0, "auto")
    bloco(nm + "_friso", (a.bound_box[0][0] - 0.05, mn[1] - 0.1 if "fundo" in nm else -14, 5.95), (mx[0], mx[1], 6.25), M_BRANCO, 0.02) if False else None
# cadeira
bloco("den_pe", (-1.6, -2.2, 0), (1.6, 2.2, 0.35), M_CROMO, 0.12)
cyl("den_coluna", 0, 0.4, 0.3, 2.4, 0.55, 0.45, M_CROMO, C, seg=24)
assento = bloco("den_assento", (-1.7, -1.6, 2.3), (1.7, 1.6, 3.0), M_ESTOFADO, 0.3)
encosto = rodar(bloco("den_encosto", (-1.7, -0.35, 0), (1.7, 0.35, 4.6), M_ESTOFADO, 0.3), rx=-0.95, loc=(0, 1.4, 2.7))
cabeceira = rodar(bloco("den_cabeceira", (-0.9, -0.3, 0), (0.9, 0.3, 1.1), M_ESTOFADO, 0.25), rx=-1.1, loc=(0, 5.2, 5.25))
pernas = rodar(bloco("den_apoio_pernas", (-1.6, -0.3, -3.6), (1.6, 0.4, 0), M_ESTOFADO, 0.28), rx=-0.85, loc=(0, -1.5, 2.8))
for s in (-1, 1): rodar(bloco(f"den_braco_{s}", (-0.3, -1.4, -0.15), (0.3, 1.4, 0.2), M_ESTOFADO, 0.12), loc=(s * 2.0, 0.2, 3.6))
for s in (-1, 1): bloco(f"den_braco_pe_{s}", (s * 2.0 - 0.12, -0.1, 2.6), (s * 2.0 + 0.12, 0.3, 3.5), M_CROMO, 0.04)
# braço do refletor
cyl("den_haste", 3.6, 3.0, 0, 12.5, 0.18, 0.18, M_CROMO, C, seg=12)
tube("den_braco_luz", [(3.6, 3.0, 12.4), (2.0, 1.0, 12.6), (0.5, -0.6, 11.4)], 0.13, M_CROMO, C)
ref = rodar(cyl("den_refletor_casca", 0, 0, -0.35, 0.35, 1.1, 0.9, M_BRANCO, C, seg=32), rx=-0.9, loc=(0.4, -0.9, 11.0))
luz = rodar(cyl("den_refletor_luz", 0, 0, -0.38, -0.3, 0.85, 0.85, M_LUZ, C, seg=32), rx=-0.9, loc=(0.4, -0.9, 11.0))
# bandeja com instrumentos e cuspideira
cyl("den_bandeja_haste", -3.8, 0.5, 0, 5.2, 0.12, 0.12, M_CROMO, C, seg=10)
bloco("den_bandeja", (-5.1, -0.8, 5.1), (-2.5, 1.2, 5.3), M_CROMO, 0.05)
for k in range(5): rodar(bloco(f"den_instr_{k}", (-0.05, -0.8, -0.03), (0.05, 0.8, 0.03), M_CROMO, 0.01), rz=0.1 * (k - 2), loc=(-4.6 + k * 0.45, 0.2, 5.36))
cyl("den_cusp_pe", 3.2, -1.2, 0, 3.6, 0.2, 0.2, M_CINZA, C, seg=12)
cyl("den_cuspideira", 3.2, -1.2, 3.5, 4.1, 0.75, 0.55, M_BRANCO, C, seg=24)
# armário com pia e quadro
bloco("den_armario", (-14, 10.8, 0), (-3, 14.0, 5.2), M_BRANCO, 0.06)
for k in range(4): bloco(f"den_porta_{k}", (-13.6 + k * 2.65, 10.7, 0.5), (-11.2 + k * 2.65, 10.8, 4.6), M_BRANCO, 0.04)
for k in range(4): bloco(f"den_puxador_{k}", (-11.8 + k * 2.65, 10.55, 3.4), (-11.5 + k * 2.65, 10.7, 4.2), M_CROMO, 0.02)
bloco("den_tampo", (-14.2, 10.6, 5.2), (-2.8, 14.0, 5.6), M_MADEIRA, 0.05)
bloco("den_pia", (-11, 11.2, 5.4), (-8, 13.4, 5.62), M_CROMO, 0.05)
tube("den_torneira", [(-9.5, 13.6, 5.6), (-9.5, 13.6, 6.8), (-9.5, 12.6, 6.8), (-9.5, 12.5, 6.3)], 0.1, M_CROMO, C)
bloco("den_armario_alto", (-14, 12.4, 8.0), (-5, 14.0, 11.5), M_BRANCO, 0.06)
for k, cor in enumerate([(0.9, 0.3, 0.3), (0.3, 0.6, 0.9), (0.95, 0.8, 0.3)]):
    cyl(f"den_frasco_{k}", -13 + k * 1.2, 12.5, 5.6, 6.6, 0.3, 0.3, mat_flat(f"den_frasco_{k}", cor, rough=0.3), C, seg=12)
q = bloco("den_quadro_dente", (2.0, 13.9, 7.4), (8.0, 14.0, 11.4), M_QUADRO, 0)
uvs = q.data.uv_layers.new(name="UVMap")
for poly in q.data.polygons:
    for li in poly.loop_indices:
        co = q.data.vertices[q.data.loops[li].vertex_index].co; uvs.data[li].uv = ((co.x - 2) / 6, (co.z - 7.4) / 4)
bloco("den_moldura", (1.8, 13.95, 7.2), (8.2, 14.05, 11.6), M_MADEIRA, 0.03)
for ob in list(C.all_objects):
    if ob.type == "MESH" and ob.data.materials and ob.data.materials[0] and ob.data.materials[0].name == "den_estofado": uv_mundo(ob, 2.0, "auto")
fim("Cenarios", "Canto de consultório de dentista: cadeira azul-clara reclinada, refletor, bandeja, cuspideira, armário com pia, azulejo e quadro de dente. 32 x 28.", ("dentista", "consultorio", "interior", "cenario"))

