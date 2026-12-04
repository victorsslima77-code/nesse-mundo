"""Revisão de um asset com várias peças lado a lado: renderiza cada objeto da coleção (raiz, sem pai) em 3/4, com
um avatar-régua de 5,3 de altura ao lado, e salva revisao_<objeto>.png na pasta do .blend.
Uso: blender -b <arquivo.blend> --python scripts/rascunho/revisao_grade.py -- --colecao PROP_X [--prefixo estatua_] [--res 520]"""
import bpy, os, sys, math, argparse
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--colecao", required=True); ap.add_argument("--prefixo", default="")
ap.add_argument("--res", type=int, default=520); ap.add_argument("--regua", type=int, default=1)
ap.add_argument("--ang", type=float, default=35.0)
a = ap.parse_args(argv)
sc = bpy.context.scene
OUT = os.path.dirname(bpy.data.filepath)
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 16
sc.render.resolution_x, sc.render.resolution_y = a.res, int(a.res * 1.25)
sc.render.image_settings.file_format = "PNG"
C = bpy.data.collections[a.colecao]
obs = [o for o in C.all_objects if o.parent is None and o.type == "MESH" and o.name.startswith(a.prefixo)]
# piso neutro
bpy.ops.mesh.primitive_plane_add(size=4000, location=(0, 0, -0.01))
piso = bpy.context.active_object
pm = bpy.data.materials.new("piso_rev"); pm.use_nodes = True
b = [n for n in pm.node_tree.nodes if n.type == "BSDF_PRINCIPLED"][0]
b.inputs["Base Color"].default_value = (0.36, 0.38, 0.34, 1); b.inputs["Roughness"].default_value = 0.9
piso.data.materials.append(pm)
cam = bpy.data.objects.new("cam_rev", bpy.data.cameras.new("cam_rev")); sc.collection.objects.link(cam)
cam.data.angle = math.radians(38); sc.camera = cam
regua = None
if a.regua:
    bpy.ops.mesh.primitive_cube_add(size=1)
    regua = bpy.context.active_object; regua.scale = (0.5, 0.5, 5.3); regua.dimensions = (1.0, 1.0, 5.3)
    rm = bpy.data.materials.new("regua"); rm.use_nodes = True
    [n for n in rm.node_tree.nodes if n.type == "BSDF_PRINCIPLED"][0].inputs["Base Color"].default_value = (0.9, 0.35, 0.1, 1)
    regua.data.materials.append(rm)
dg = bpy.context.evaluated_depsgraph_get()
for ob in obs:
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    for ch in ob.children_recursive:
        pts += [ch.matrix_world @ Vector(c) for c in ch.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    ctr = (mn + mx) / 2; size = (mx - mn).length
    if regua:
        regua.location = (mn.x - 1.2, ctr.y, 2.65)
    for o in obs:
        o.hide_render = o is not ob
        for ch in o.children_recursive:
            ch.hide_render = o is not ob
    ang = math.radians(a.ang)
    d = Vector((math.sin(ang), -math.cos(ang), 0.32)).normalized()
    cam.location = ctr + d * size * 1.45
    cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(OUT, f"revisao_{ob.name}.png")
    bpy.ops.render.render(write_still=True)
print("[revisao_grade] ok", [o.name for o in obs])
