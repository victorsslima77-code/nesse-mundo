"""CANETA DOURADA do roteirista do universo ("O roteirista que não morreu"): caneta-tinteiro levemente maior que a real
(1,8 de comprimento, para ler na mão do avatar R6). Corpo dourado polido com anéis, empunhadura escura, clipe, tampa
traseira com estrela e pena metálica com fenda. Ponta luminosa `caneta_ponta_luz` (emissivo: guardada 0,5; escrevendo 6).
Origem na PONTA da pena, corpo ao longo de +Z (deitada na mão: gire). `caneta_pega` marca onde os dedos seguram."""
import os, bmesh
NOME, NOME_COLECAO = "caneta_dourada", "PROP_CANETA_DOURADA"
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "_cab.py") if os.path.exists(os.path.join(_d, "_cab.py")) else os.path.join(os.path.dirname(_d), "modelos", "_cab.py"), encoding="utf-8").read())
M_OURO = mat_flat("can_ouro", (0.95, 0.68, 0.22), rough=0.28, metal=1.0)
M_OURO_ESC = mat_flat("can_ouro_escuro", (0.7, 0.45, 0.12), rough=0.35, metal=1.0)
M_PRETO = mat_flat("can_empunhadura", (0.06, 0.05, 0.05), rough=0.35, coat=0.5)
M_LUZ = mat_flat("can_ponta_luz", (1.0, 0.85, 0.45), rough=0.3, emit=(1.0, 0.8, 0.35), emit_str=0.5)
# pena (triangular, em duas faces levemente curvadas) da ponta (z 0) até z 0,32
bm = bmesh.new()
pts = [(0, 0), (0.085, 0.16), (0.07, 0.32), (-0.07, 0.32), (-0.085, 0.16)]
top = [bm.verts.new((x, 0.012 + 0.04 * (z / 0.32), z)) for x, z in pts]
bot = [bm.verts.new((x, -0.012 - 0.02 * (z / 0.32), z)) for x, z in pts]
bm.faces.new(top); bm.faces.new(bot[::-1])
for i in range(len(pts)):
    j = (i + 1) % len(pts); bm.faces.new((top[i], top[j], bot[j], bot[i]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
pena = mesh_obj("caneta_pena", bm, M_OURO, C)
bloco("caneta_pena_fenda", (-0.006, 0.02, 0.03), (0.006, 0.06, 0.2), M_PRETO, 0)
sphere("caneta_ponta_luz", (0, 0, 0.015), 0.035, M_LUZ, C, sub=2)
# empunhadura, anéis, corpo, tampa traseira
cyl("caneta_empunhadura", 0, 0, 0.3, 0.62, 0.075, 0.1, M_PRETO, C, seg=24)
cyl("caneta_anel_1", 0, 0, 0.6, 0.66, 0.112, 0.112, M_OURO_ESC, C, seg=24)
cyl("caneta_corpo", 0, 0, 0.66, 1.52, 0.11, 0.105, M_OURO, C, seg=28)
for k, z in enumerate((0.95, 1.25)):
    cyl(f"caneta_anel_{k + 2}", 0, 0, z, z + 0.03, 0.114, 0.114, M_OURO_ESC, C, seg=24)
cyl("caneta_anel_4", 0, 0, 1.52, 1.58, 0.115, 0.115, M_OURO_ESC, C, seg=24)
cyl("caneta_tampa", 0, 0, 1.58, 1.76, 0.105, 0.07, M_OURO, C, seg=24)
sphere("caneta_estrela", (0, 0, 1.78), 0.055, M_LUZ, C, sub=2)
# clipe
bloco("caneta_clipe", (-0.025, 0.1, 1.0), (0.025, 0.14, 1.56), M_OURO_ESC, 0.01)
sphere("caneta_clipe_bola", (0, 0.13, 1.02), 0.03, M_OURO_ESC, C, sub=2)
e = bpy.data.objects.new("caneta_pega", None); e.location = (0, 0, 0.46); C.objects.link(e)
fim("Props/Personagem", "Caneta dourada do roteirista do universo: caneta-tinteiro dourada (1,8 de comprimento), pena com ponta luminosa caneta_ponta_luz (emissivo 0,5 guardada, 6 escrevendo), estrela emissiva na tampa. Origem na ponta, corpo em +Z; vazio caneta_pega na empunhadura.", ("caneta", "dourada", "roteirista", "prop"))
