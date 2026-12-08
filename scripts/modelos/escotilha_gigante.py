"""ESCOTILHA GIGANTE (prop do episódio do poço): tampa redonda de aço rebitado (raio 12,6) que fecha o gargalo do
`poco_planeta`. Origem no centro, z = 0 = chão de fora (topo do aro). Dobradiça em x = +13,4 (eixo Y).
- `esc_aro`: aro fixo de aço + colar de pedra (r 13..19) para assentar no chão de fora (campo_planeta).
- `esc_tampa`: a tampa (origem NA DOBRADIÇA: gire em Y de 0 (fechada) até +1,9 (aberta, erguida para fora, para o céu)).
  Face de cima (fora): chapa gasta com nervuras, rebites e alça. Face de baixo (dentro, z −1,4): anéis, nervuras radiais,
  rebites e, no centro, a fechadura minúscula `esc_fechadura` (latão, buraco de chave) — filha da tampa.
- `esc_dobradica`: blocos da dobradiça (fixos).
No `poco_planeta`, encaixe com o centro em (0, 0, 660) do Blender: a face de dentro fica em z ≈ 658,6.
Uso: blender -b --factory-startup --python scripts/rascunho/escotilha_gigante.py -- --saida biblioteca/rascunho/escotilha_gigante/escotilha_gigante.blend"""
NOME, NOME_COLECAO = "escotilha_gigante", "PROP_ESCOTILHA_GIGANTE"
import os
from mathutils import Matrix
_D = os.path.dirname(os.path.abspath(__file__))
_S = _D if os.path.basename(_D) == "scripts" else os.path.dirname(_D)
exec(open(os.path.join(_S, "modelos", "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
TAU = math.tau
RT = 12.6
M_CHAPA = mat_foto("esc_chapa", "metal_plate", rough=0.55, tint=(0.62, 0.64, 0.66), normal=1.0)
M_CHAPA_FORA = mat_foto("esc_chapa_fora", "rusty_metal_02", rough=0.7, tint=(0.8, 0.78, 0.76), normal=1.0)
M_ACO = mat_flat("esc_aco", (0.32, 0.34, 0.37), rough=0.4, metal=0.85)
M_ACO_ESC = mat_flat("esc_aco_escuro", (0.14, 0.15, 0.17), rough=0.45, metal=0.8)
M_LATAO = mat_flat("esc_latao", (0.78, 0.6, 0.25), rough=0.3, metal=0.9)
M_FURO = mat_flat("esc_furo", (0.01, 0.01, 0.01), rough=0.9)
M_PEDRA = mat_foto("esc_pedra", "stone_wall", rough=0.85, tint=(0.85, 0.82, 0.78), normal=1.0)
M_AMARELO = mat_flat("esc_faixa", (0.9, 0.68, 0.08), rough=0.6)


def anel(name, ro, ri, z0, z1, mat, n=64):
    return oval(name, ro, ro, z0, z1, mat, r_in=(ri, ri), n=n, bev=0)


# ---- fixos: aro, colar de pedra, dobradiças ----
a = anel("esc_aro_aco", 13.6, 12.5, -3.0, 0.0, M_ACO, 96)
pedras = anel("esc_colar_pedra", 19.0, 13.6, -1.5, 0.25, M_PEDRA, 96); uv_caixa(pedras, 6)
fx = anel("esc_faixa_aviso", 15.2, 13.6, 0.25, 0.32, M_AMARELO, 96)
rb = [sphere(f"r{i}", (13.05 * math.cos(TAU * i / 40), 13.05 * math.sin(TAU * i / 40), 0.02), 0.22, M_ACO, C, sub=1) for i in range(40)]
join([a, fx] + rb, "esc_aro")
dob = [bloco("dob_a", (12.9, -4.2, -0.2), (14.6, -2.2, 1.6), M_ACO_ESC, 0.15), bloco("dob_b", (12.9, 2.2, -0.2), (14.6, 4.2, 1.6), M_ACO_ESC, 0.15)]
eixo = cyl("dob_eixo2", 0, 0, -4.6, 4.6, 0.45, mat=M_ACO, c=C, seg=16)
eixo.rotation_euler = (math.pi / 2, 0, 0); eixo.location = (13.4, 0, 0.9)
eixo.data.transform(eixo.matrix_basis); eixo.matrix_basis = Matrix.Identity(4)
join([dob[0], dob[1], eixo], "esc_dobradica")

# ---- tampa (construída no lugar, depois a origem vai para a dobradiça) ----
tp = []
d = cyl("t_disco", 0, 0, -1.4, 0.55, RT, mat=M_CHAPA, c=C, seg=96)
uv_caixa(d, 8)
# a face de cima recebe a chapa enferrujada (material 1)
d.data.materials.append(M_CHAPA_FORA)
for p in d.data.polygons:
    if p.normal.z > 0.5: p.material_index = 1
tp.append(d)
tp.append(anel("t_borda_cima", RT + 0.2, RT - 1.0, 0.55, 0.95, M_ACO, 96))
# nervuras de cima e alça
for i in range(8):
    o = bloco("t_nerv_c", (2.2, -0.35, 0.5), (RT - 1.2, 0.35, 0.95), M_ACO, 0.08)
    o.matrix_world = Matrix.Rotation(TAU * i / 8 + TAU / 16, 4, "Z") @ o.matrix_world; tp.append(o)
tp.append(cyl("t_cubo_cima", 0, 0, 0.5, 1.1, 2.4, mat=M_ACO, c=C, seg=32))
alca = tube("t_alca", [(-9.0, -2.2, 0.55), (-10.2, -2.2, 2.0), (-10.2, 2.2, 2.0), (-9.0, 2.2, 0.55)], 0.32, M_ACO_ESC, C)
_dg = bpy.context.evaluated_depsgraph_get()
_me = bpy.data.meshes.new_from_object(alca.evaluated_get(_dg)); bpy.data.objects.remove(alca)
alca = bpy.data.objects.new("t_alca", _me); C.objects.link(alca)  # curva -> malha, senão o join ignora
tp.append(alca)
# face de dentro: anéis concêntricos, nervuras radiais, rebites
for rr in (11.6, 8.0, 4.2):
    tp.append(anel(f"t_anel_d_{rr}", rr + 0.45, rr - 0.45, -2.1, -1.4, M_ACO, 96))
for i in range(12):
    o = bloco("t_nerv_d", (2.2, -0.32, -2.0), (RT - 0.6, 0.32, -1.4), M_ACO, 0.06)
    o.matrix_world = Matrix.Rotation(TAU * i / 12, 4, "Z") @ o.matrix_world; tp.append(o)
for rr, n in ((12.1, 48), (9.8, 36), (6.1, 24)):
    for i in range(n):
        tp.append(sphere("t_reb", (rr * math.cos(TAU * i / n), rr * math.sin(TAU * i / n), -1.45), 0.2, M_ACO, C, sub=1))
tp.append(cyl("t_cubo_dentro", 0, 0, -2.3, -1.4, 2.0, mat=M_ACO_ESC, c=C, seg=32))
# braço da dobradiça (liga a tampa ao eixo)
tp.append(bloco("t_braco_dob", (9.0, -1.8, 0.4), (13.6, 1.8, 1.4), M_ACO_ESC, 0.12))
tampa = join(tp, "esc_tampa")
# fechadura minúscula no centro da face de dentro (latão, buraco de chave)
fe = [cyl("f_placa", 0, 0, -2.75, -2.3, 0.75, mat=M_LATAO, c=C, seg=32),
      bloco("f_furo_a", (-0.07, -0.06, -2.79), (0.07, 0.3, -2.7), M_FURO, 0.0),
      cyl("f_furo_b", 0, 0.32, -2.79, -2.7, 0.13, mat=M_FURO, c=C, seg=12)]
fech = join(fe, "esc_fechadura")
# origem da tampa na dobradiça
piv = Vector((13.4, 0, 0.9))
for ob in (tampa, fech):
    ob.data.transform(Matrix.Translation(-piv)); ob.location = piv
bpy.context.view_layer.update()
mw = fech.matrix_world.copy(); fech.parent = tampa; fech.matrix_world = mw

fim("Props/Cenario", "Escotilha gigante de aço rebitado (raio 12,6) com aro, colar de pedra e faixa de aviso; tampa esc_tampa com origem na dobradiça (gire em Y: 0 fechada, +1,9 aberta para cima), fechadura minúscula de latão esc_fechadura no centro da face de dentro. Encaixa no gargalo do poco_planeta (centro (0,0,660)).",
    ("prop", "escotilha", "poco", "tampa", "fechadura"))
