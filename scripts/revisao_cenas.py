"""Revisão de cenário com contexto: linka cenários vizinhos, põe um avatar-bloco de 5,3 e renderiza as câmeras CAM_*.
Uso: blender -b <rascunho.blend> --python revisao_cenas.py -- --cam CAM_X --link praca_festival:CENARIO_PRACA_FESTIVAL --boneco x,y,z ..."""
import bpy, os, sys, argparse
argv = sys.argv[sys.argv.index("--") + 1:]
ap = argparse.ArgumentParser(); ap.add_argument("--cam"); ap.add_argument("--link", action="append", default=[])
ap.add_argument("--boneco", action="append", default=[]); ap.add_argument("--res", type=int, default=720)
ap.add_argument("--ocultar", action="append", default=[]); ap.add_argument("--agua", type=float)
a = ap.parse_args(argv)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(bpy.data.filepath))))
sc = bpy.context.scene
for spec in a.link:
    arq, col = spec.split(":")
    with bpy.data.libraries.load(os.path.join(ROOT, "biblioteca", arq + ".blend"), link=True) as (src, dst):
        dst.collections = [col]
    for c in dst.collections:
        inst = bpy.data.objects.new("lk_" + col, None); inst.instance_type = "COLLECTION"; inst.instance_collection = c
        sc.collection.objects.link(inst)
m = bpy.data.materials.new("boneco"); m.use_nodes = True
next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (1, 0.15, 0.1, 1)
for i, b in enumerate(a.boneco):
    x, y, z = map(float, b.split(","))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + 2.65)); o = bpy.context.object
    o.scale = (2, 1, 5.3); o.data.materials.append(m)
if a.agua is not None:
    import bmesh, math
    bm = bmesh.new(); n = 192; vi = []; vo = []
    for k in range(n):
        t = 2 * math.pi * k / n
        vi.append(bm.verts.new((186 * math.cos(t), 186 * math.sin(t), a.agua)))
        vo.append(bm.verts.new((2500 * math.cos(t), 2500 * math.sin(t), a.agua)))
    for k in range(n):
        q = (k + 1) % n
        bm.faces.new((vi[k], vo[k], vo[q], vi[q]))
    me = bpy.data.meshes.new("agua_rev"); bm.to_mesh(me); bm.free()
    w = bpy.data.objects.new("agua_rev", me); sc.collection.objects.link(w)
    wm = bpy.data.materials.new("agua_rev"); wm.use_nodes = True
    bs = next(n for n in wm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bs.inputs["Base Color"].default_value = (0.03, 0.18, 0.25, 1); bs.inputs["Roughness"].default_value = 0.08
    me.materials.append(wm)
for n in a.ocultar:
    for o in bpy.data.objects:
        if o.name.startswith(n): o.hide_render = True
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 16
sc.render.resolution_x, sc.render.resolution_y = int(a.res * 9 / 16), a.res; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 88
OUT = os.path.dirname(bpy.data.filepath)
for cam in bpy.data.collections[a.cam].objects:
    sc.camera = cam; sc.render.filepath = os.path.join(OUT, "rev_" + cam.name + ".jpg")
    bpy.ops.render.render(write_still=True); print("[rev]", cam.name)
