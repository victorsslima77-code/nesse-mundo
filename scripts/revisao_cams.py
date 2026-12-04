"""Revisão de cenário pelas câmeras prontas: renderiza cada câmera da coleção indicada (luz de dia do setup) em 9:16
e salva revisao_<camera>.png na pasta do .blend.
Uso: blender -b <arquivo.blend> --python scripts/revisao_cams.py -- --colecao CAM_X [--res 800]"""
import bpy, os, sys, argparse
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--colecao", required=True); ap.add_argument("--res", type=int, default=800)
a = ap.parse_args(argv)
sc = bpy.context.scene
OUT = os.path.dirname(bpy.data.filepath)
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 16
sc.render.resolution_x, sc.render.resolution_y = int(a.res * 9 / 16), a.res
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "PNG"
cams = [o for o in bpy.data.collections[a.colecao].objects if o.type == "CAMERA"]
for cam in cams:
    sc.camera = cam
    sc.render.filepath = os.path.join(OUT, f"revisao_{cam.name}.png")
    bpy.ops.render.render(write_still=True)
print("[revisao_cams] ok", [c.name for c in cams])
