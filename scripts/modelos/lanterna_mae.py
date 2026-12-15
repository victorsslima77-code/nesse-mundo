"""LANTERNA DA MÃE (episódio "A cidade nas costas da tartaruga"): lanterna antiga de latão e vidro âmbar, com chama/luz
interna emissiva (`lanterna_luz`: ~0,5 apagada, ~5 acesa) e alça em arco. Origem no centro da base (z = 0);
o topo da alça (onde a mão segura) fica em (0, 0, 1,68). Altura ~1,7.
Uso: blender -b --factory-startup --python scripts/modelos/lanterna_mae.py"""
import os
_D = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(_D) == "rascunho":
    __file__ = os.path.join(os.path.dirname(_D), "modelos", os.path.basename(__file__))
NOME, NOME_COLECAO = "lanterna_mae", "PROP_LANTERNA_MAE"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tartaruga.py"), encoding="utf-8").read())
M_LATAO = mat_flat("lm_latao", (0.72, 0.52, 0.2), rough=0.35, metal=0.9)
M_LATAO_ESC = mat_flat("lm_latao_escuro", (0.32, 0.22, 0.1), rough=0.45, metal=0.8)
M_VIDRO = mat_flat("lm_vidro", (1.0, 0.8, 0.5), rough=0.12, emit=(1.0, 0.7, 0.35), emit_str=0.6, alpha=0.55)
M_LUZ = mat_flat("lanterna_luz", (1.0, 0.85, 0.55), rough=0.3, emit=(1.0, 0.75, 0.35), emit_str=5.0)
cyl("lanterna_base", 0, 0, -1.62, -1.45, 0.42, 0.40, M_LATAO, C, seg=24)
cyl("lanterna_pe", 0, 0, -1.66, -1.62, 0.36, mat=M_LATAO_ESC, c=C, seg=24)
cyl("lanterna_vidro", 0, 0, -1.45, -0.62, 0.30, mat=M_VIDRO, c=C, seg=24)
cyl("lanterna_aro", 0, 0, -0.66, -0.55, 0.38, mat=M_LATAO, c=C, seg=24)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=0.40, radius2=0.12, depth=0.32)
bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, -0.39)); mesh_obj("lanterna_tampa", bm, M_LATAO, C, smooth=True)
cyl("lanterna_chamine", 0, 0, -0.25, -0.12, 0.1, mat=M_LATAO_ESC, c=C, seg=12)
for k in range(4):
    a = math.pi / 4 + k * math.pi / 2
    cyl(f"lanterna_grade_{k}", 0.34 * math.cos(a), 0.34 * math.sin(a), -1.47, -0.6, 0.035, mat=M_LATAO_ESC, c=C, seg=8)
sphere("lanterna_luz", (0, 0, -1.08), 0.16, M_LUZ, C, sub=3, scale=(1, 1, 1.5))
cyl("lanterna_pavio", 0, 0, -1.3, -1.2, 0.05, mat=M_LATAO_ESC, c=C, seg=8)
tube("lanterna_alca", [Vector((0.32 * math.cos(math.pi * k / 16), 0, -0.2 + 0.22 * math.sin(math.pi * k / 16))) for k in range(17)], 0.035, M_LATAO_ESC, C)
for s in (-1, 1):
    sphere(f"lanterna_rebite_{s}", (s * 0.32, 0, -0.2), 0.05, M_LATAO, C, sub=2)
for o in C.objects:
    if o.type == "MESH" and o.name not in ("lanterna_luz", "lanterna_vidro"):
        bevel(o, 0.012, 2)
curvas_para_malha()
for o in C.objects:   # apoiada em z = 0 (a mão segura no topo da alça, z 1,68)
    o.location.z += 1.66
empty("lanterna_pega", (0, 0, 1.68))
fim("Props/Personagem", "Lanterna antiga de latão e vidro âmbar da mãe (luz interna emissiva lanterna_luz, alça em arco). Origem no centro da base; topo da alça (pega) em z 1,68 (empty lanterna_pega); altura ~1,7.",
    ("lanterna", "luz", "mae", "prop"))
