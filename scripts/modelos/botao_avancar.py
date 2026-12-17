"""BOTÃO DE AVANÇAR ("O botão de avançar"): dispositivo redondo que todos têm no antebraço, preso direto na pele e
por cima de qualquer manga. Aro grosso grafite com ranhuras de pegada, anel interno prateado, mostrador escuro com o
ícone ⏩ grande em ciano luminoso e um anel fino de luz. Peças: botao_aro, botao_anel, botao_luz (material botao_luz,
emissivo: apague/acenda no three.js), botao_tampa (mostrador que afunda ao apertar, eixo -Y = para fora),
botao_icone (prenda à tampa). Origem no centro de trás, frente para -Y. Diâmetro 0,96 (face do antebraço = 0,98)."""
import os
NOME, NOME_COLECAO = "botao_avancar", "PROP_BOTAO_AVANCAR"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
M_ARO = mat_flat("botao_aro", (0.035, 0.037, 0.045), rough=0.45)
M_ANEL = mat_flat("botao_anel", (0.62, 0.64, 0.68), rough=0.3, metal=0.8)
M_LUZ = mat_flat("botao_luz", (0.15, 0.85, 1.0), rough=0.3, emit=(0.2, 0.85, 1.0), emit_str=2.5)
M_TAMPA = mat_flat("botao_tampa", (0.05, 0.07, 0.1), rough=0.25, coat=0.8)
M_ICONE = mat_flat("botao_icone", (0.3, 0.95, 1.0), rough=0.3, emit=(0.3, 0.92, 1.0), emit_str=2.2)
def disco(name, r, y0, y1, mat, n=48, r1=None):
    o = cyl(name, 0, 0, y0, y1, r, r1, mat, C, seg=n); o.rotation_euler = (math.pi / 2, 0, 0); return o
def anel(name, ro, ri, y0, y1, mat, n=64):
    o = oval(name, ro, ro, y0, y1, mat, r_in=(ri, ri), n=n, bev=0.0); o.rotation_euler = (math.pi / 2, 0, 0); return o
aro = disco("botao_aro", 0.48, 0.0, 0.2, M_ARO, r1=0.46)
ran = [rodar(bloco(f"botao_ranhura_{k}", (-0.022, -0.07, -0.045), (0.022, 0.07, 0.045), M_ARO, 0.01), loc=(0.475 * math.cos(k * math.pi / 8), -0.1, 0.475 * math.sin(k * math.pi / 8)), ry=-k * math.pi / 8) for k in range(16)]
an = anel("botao_anel", 0.4, 0.34, 0.19, 0.25, M_ANEL)
luz = anel("botao_luz", 0.34, 0.31, 0.2, 0.26, M_LUZ)
tampa = disco("botao_tampa", 0.31, 0.0, 0.08, M_TAMPA, r1=0.29); tampa.location = (0, -0.2, 0)
bm = bmesh.new()
for dx in (-0.13, 0.07):
    vs = [bm.verts.new((dx - 0.06, 0, -0.15)), bm.verts.new((dx - 0.06, 0, 0.15)), bm.verts.new((dx + 0.15, 0, 0.0))]
    vt = [bm.verts.new((v.co.x, -0.035, v.co.z)) for v in vs]
    bm.faces.new(vs); bm.faces.new(vt[::-1])
    for i in range(3): j = (i + 1) % 3; bm.faces.new((vs[i], vt[i], vt[j], vs[j]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
icone = mesh_obj("botao_icone", bm, M_ICONE, C); icone.location = (0, -0.28, 0)
fim("Props/Personagem", "Botão de avançar do antebraço (original): aro grafite com ranhuras, anel prateado, mostrador escuro com ⏩ ciano luminoso. Diâmetro 0,96.", ("botao", "avancar", "prop"))
