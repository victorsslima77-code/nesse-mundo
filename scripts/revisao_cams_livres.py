"""Renderiza vistas com câmeras livres (para assets compridos).
Uso: blender -b X.blend --python scripts/rascunho/revisao_cams_livres.py -- --vistas "nome:x,y,z:tx,ty,tz:lente;..." [--res 900] [--asp 1.0]
Saída: <pasta do .blend>/livre_<nome>.jpg"""
import bpy, os, sys, math, argparse
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
ap = argparse.ArgumentParser(); ap.add_argument("--vistas", required=True); ap.add_argument("--res", type=int, default=900)
ap.add_argument("--asp", type=float, default=1.0); ap.add_argument("--chao", action="store_true"); ap.add_argument("--esconder", default=""); ap.add_argument("--sufixo", default="")
a = ap.parse_args(argv)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 24
sc.render.resolution_x = int(a.res * a.asp); sc.render.resolution_y = a.res; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 90
if a.chao:
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=2000)
    me = bpy.data.meshes.new("chao_rev"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("chao_rev", me); ob.location.z = -0.02; sc.collection.objects.link(ob)
    m = bpy.data.materials.new("chao_rev"); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (0.4, 0.4, 0.38, 1); b.inputs["Roughness"].default_value = 0.85; me.materials.append(m)
cam = bpy.data.objects.new("cam_livre", bpy.data.cameras.new("cam_livre")); sc.collection.objects.link(cam); sc.camera = cam
OUT = os.path.dirname(bpy.data.filepath)
for nm in [x for x in a.esconder.split(",") if x]:
    ob = bpy.data.objects.get(nm)
    if ob: ob.hide_render = True
for v in a.vistas.split(";"):
    nome, p, t, lente = v.split(":")
    cam.location = Vector([float(x) for x in p.split(",")])
    alvo = Vector([float(x) for x in t.split(",")])
    cam.rotation_euler = (alvo - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = float(lente); cam.data.clip_end = 5000
    sc.render.filepath = os.path.join(OUT, f"livre_{nome}{a.sufixo}.jpg")
    bpy.ops.render.render(write_still=True)
    print("[livre]", nome)
