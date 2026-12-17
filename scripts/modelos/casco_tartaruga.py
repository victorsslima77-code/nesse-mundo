"""CASCO DE TARTARUGA (prop de personagem): domo com escudos hexagonais desenhados e borda mais escura.
Origem = ponto de encaixe nas costas (centro das costas do tronco); o domo cresce para +Y (para trás).
No three.js: preso ao osso 'tronco' do protagonista em (0, 3,0, 0,5) no sistema do Blender.
Uso: blender -b --factory-startup --python scripts/rascunho/casco_tartaruga.py"""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
NOME, NOME_COLECAO, CATALOGO = "casco_tartaruga", "PROP_CASCO_TARTARUGA", "Props/Personagem"
DESCRICAO = "Casco de tartaruga para as costas de um avatar (2,3 x 1,1 x 2,6): escudos hexagonais, borda escura. Origem no encaixe das costas."
TAGS = ("casco", "tartaruga", "poder animal")
SAIDA = os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
M_CASCO = mat_tex("casco_escudos", os.path.join(ROOT, "biblioteca", "texturas", "casco", "casco_cor.jpg"), rough=0.5, spec=0.5)
M_BORDA = mat_flat("casco_borda", (0.10, 0.13, 0.05), rough=0.6)
# domo: meia esfera achatada (raio x 1,2 / y 0,62 / z 1,35), UV planar pela vista de trás
bm = bmesh.new()
bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.0)
for v in list(bm.verts):
    if v.co.y < -0.02:
        v.co.y = -0.02
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.001)
for v in bm.verts:
    v.co = Vector((v.co.x * 1.18, max(v.co.y, 0) * 0.62 + 0.05, v.co.z * 1.32))
uvl = bm.loops.layers.uv.new("UVMap")
for f in bm.faces:
    for l in f.loops:
        l[uvl].uv = (0.5 + l.vert.co.x / 2.6, 0.5 + l.vert.co.z / 2.6)
dome = mesh_obj("casco_domo", bm, M_CASCO, C, smooth=True)
# borda: anel achatado na base
bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=False, segments=48, radius1=1.0, radius2=1.0, depth=0.16)
r = bmesh.ops.create_cone(bm, cap_ends=False, segments=48, radius1=0.9, radius2=0.9, depth=0.16)
bm.free()
ring = bpy.data.meshes.new("borda")
import bmesh as B
bm = B.new()
n = 48
outer = []; inner = []
for i in range(n):
    a = math.tau * i / n
    for (rr, lst) in ((1.0, outer), (0.86, inner)):
        lst.append((bm.verts.new((math.sin(a) * 1.22 * rr, 0.02, math.cos(a) * 1.36 * rr)),
                    bm.verts.new((math.sin(a) * 1.22 * rr, 0.2, math.cos(a) * 1.36 * rr))))
for i in range(n):
    j = (i + 1) % n
    for (a, b) in ((outer[i], outer[j]), (inner[j], inner[i])):
        bm.faces.new((a[0], b[0], b[1], a[1]))
    bm.faces.new((outer[i][1], outer[j][1], inner[j][1], inner[i][1]))
    bm.faces.new((inner[i][0], inner[j][0], outer[j][0], outer[i][0]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
borda = mesh_obj("casco_borda", bm, M_BORDA, C, smooth=True)
bevel(borda, 0.03, 2, harden=False)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA)
