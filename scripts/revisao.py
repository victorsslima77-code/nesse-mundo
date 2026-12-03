"""Capturas de revisão de um asset: 4 vistas + folha única.
Uso: blender -b <arquivo.blend> --python scripts/revisao.py -- --colecao PROP_X [--tipo prop|avatar|cenario] [--res 768]
Saída: pasta do .blend: revisao_frente.jpg, revisao_34.jpg, revisao_lado.jpg, revisao_cima.jpg e revisao_folha.jpg"""
import bpy, os, sys, math, argparse
import numpy as np
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--colecao", required=True); ap.add_argument("--tipo", default="prop")
ap.add_argument("--res", type=int, default=768)
a = ap.parse_args(argv)
sc = bpy.context.scene
C = bpy.data.collections[a.colecao]
OUT = os.path.dirname(bpy.data.filepath)
# caixa envolvente (inclui instâncias)
dg = bpy.context.evaluated_depsgraph_get()
pts = []
for inst in dg.object_instances:
    ob = inst.object
    src = inst.instance_object if inst.is_instance else ob.original
    if src is None or ob.type not in ("MESH", "CURVE", "FONT"):
        continue
    owners = src.users_collection if not inst.is_instance else inst.parent.original.users_collection
    if not any(c == C or C.user_of_id(c) or c.name in [x.name for x in C.children_recursive] for c in owners):
        continue
    for co in ob.bound_box:
        pts.append(inst.matrix_world @ Vector(co))
P = np.array([list(p) for p in pts]) if pts else np.array([[-1, -1, 0], [1, 1, 2]])
mn, mx = P.min(0), P.max(0)
ctr = Vector(((mn + mx) / 2).tolist()); size = float(np.linalg.norm(mx - mn))
sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 16
if a.tipo == "cenario":
    sc.render.resolution_x, sc.render.resolution_y = int(a.res * 9 / 16), a.res
else:
    sc.render.resolution_x = sc.render.resolution_y = a.res
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 90
# piso neutro só para a revisão (não é salvo)
if a.tipo != "cenario":
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=64, radius=size * 3)
    me = bpy.data.meshes.new("piso_revisao"); bm.to_mesh(me); bm.free()
    piso = bpy.data.objects.new("piso_revisao", me); sc.collection.objects.link(piso)
    pm = bpy.data.materials.new("piso_revisao"); pm.use_nodes = True
    bsdf = next(n for n in pm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (0.42, 0.42, 0.40, 1); bsdf.inputs["Roughness"].default_value = 0.8
    me.materials.append(pm)
cam = bpy.data.objects.new("cam_revisao", bpy.data.cameras.new("cam_revisao")); sc.collection.objects.link(cam)
cam.data.angle = math.radians(40 if a.tipo != "cenario" else 60)
sc.camera = cam
dist = size * (1.9 if a.tipo != "cenario" else 0.75)
alvo = ctr + Vector((0, 0, (mx[2] - mn[2]) * (0.05 if a.tipo != "avatar" else 0.1)))
vistas = {"frente": (0, -1, 0.18), "34": (0.75, -0.75, 0.35), "lado": (1, 0, 0.18), "cima": (0.35, -0.55, 1.1)}
if a.tipo == "cenario":
    vistas = {"aerea": (0.2, -1, 0.75), "rua": (0.0, -1, 0.06), "34": (0.8, -0.7, 0.3), "detalhe": (0.35, -0.5, 0.12)}
files = []
for nome, (x, y, z) in vistas.items():
    d = Vector((x, y, z)).normalized()
    k = 0.45 if nome == "detalhe" else 1.0
    cam.location = alvo + d * dist * k
    cam.rotation_euler = (alvo - cam.location).to_track_quat("-Z", "Y").to_euler()
    f = os.path.join(OUT, f"revisao_{nome}.jpg")
    sc.render.filepath = f
    bpy.ops.render.render(write_still=True)
    files.append(f)
# folha 2x2
ims = [bpy.data.images.load(f) for f in files]
w, h = ims[0].size
sheet = np.ones((h * 2, w * 2, 4), np.float32)
for i, im in enumerate(ims):
    px = np.array(im.pixels[:], np.float32).reshape(h, w, 4)
    r, c = divmod(i, 2)
    sheet[(1 - r) * h:(2 - r) * h, c * w:(c + 1) * w] = px
img = bpy.data.images.new("folha", w * 2, h * 2)
img.pixels.foreach_set(sheet.ravel())
img.filepath_raw = os.path.join(OUT, "revisao_folha.jpg"); img.file_format = "JPEG"; img.save()
print("[revisao] ok", OUT, "tamanho do asset:", [round(v, 2) for v in (mx - mn).tolist()])
