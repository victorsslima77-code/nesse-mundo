"""Revisão de cenário interior: renderiza as câmeras CAM_<X> + vista de cima em corte, com luzes temporárias.
Uso: blender -b arquivo.blend --python revisao_interior.py -- --cams CAM_X --esconder prefixo1,prefixo2 --luzes x,y,z;... --escala x,y"""
import bpy, os, sys, argparse, math
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
ap = argparse.ArgumentParser(); ap.add_argument("--cams"); ap.add_argument("--esconder", default=""); ap.add_argument("--luzes", default="")
ap.add_argument("--escala", default=""); ap.add_argument("--cima", default=""); a = ap.parse_args(argv)
sc = bpy.context.scene; OUT = os.path.dirname(bpy.data.filepath)
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 24
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 88
for ob in bpy.data.objects:
    if any(ob.name.startswith(p) for p in a.esconder.split(",") if p):
        ob.hide_render = True
for i, t in enumerate([t for t in a.luzes.split(";") if t]):
    x, y, z = map(float, t.split(","))
    ld = bpy.data.lights.new(f"tmp_luz{i}", "POINT"); ld.energy = 2500; ld.color = (1, 0.85, 0.65); ld.shadow_soft_size = 1.0
    o = bpy.data.objects.new(f"tmp_luz{i}", ld); sc.collection.objects.link(o); o.location = (x, y, z)
if a.escala:
    import bmesh
    x, y = map(float, a.escala.split(","))
    me = bpy.data.meshes.new("escala"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((x + v.co.x * 1.6, y + v.co.y * 1.0, 2.65 + v.co.z * 5.3))
    bm.to_mesh(me); o = bpy.data.objects.new("escala", me); sc.collection.objects.link(o)
    m = bpy.data.materials.new("escala"); m.use_nodes = True; [n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"][0].inputs["Base Color"].default_value = (0.9, 0.2, 0.6, 1); me.materials.append(m)
fotos = []
cams = [o for o in bpy.data.collections[a.cams].objects if o.type == "CAMERA"]
if a.cima:
    x, y, z = map(float, a.cima.split(","))
    cd = bpy.data.cameras.new("cima"); cd.type = "ORTHO"; cd.ortho_scale = z
    o = bpy.data.objects.new("cima", cd); sc.collection.objects.link(o); o.location = (x, y, 60); cams.append(o)
for c in cams:
    sc.camera = c
    if c.name == "cima":
        sc.render.resolution_x, sc.render.resolution_y = 960, 960
    p = os.path.join(OUT, f"rev_{c.name}.jpg"); sc.render.filepath = p; bpy.ops.render.render(write_still=True); fotos.append(p)
    sc.render.resolution_x, sc.render.resolution_y = 540, 960
print("[revisao]", fotos)
