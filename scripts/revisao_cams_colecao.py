"""Renderiza as câmeras de uma coleção (ex.: CAM_VAGAO_RESIDENCIAL), cada uma com objetos escondidos opcionais.
Uso: blender -b X.blend --python scripts/revisao_cams_colecao.py -- --colecao CAM_X [--res 900]
     [--planos "cam_a;cam_b:obj1,obj2:sufixo;..."]   (sem --planos: todas as câmeras da coleção)
Saída: <pasta do .blend>/cam_<nome>[_sufixo].jpg"""
import bpy, os, sys, argparse
argv = sys.argv[sys.argv.index("--") + 1:]
ap = argparse.ArgumentParser(); ap.add_argument("--colecao", required=True); ap.add_argument("--res", type=int, default=900)
ap.add_argument("--planos", default=""); ap.add_argument("--esconder", default="")
a = ap.parse_args(argv)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 32
sc.render.resolution_x = int(a.res * 9 / 16); sc.render.resolution_y = a.res; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 90
OUT = os.path.dirname(bpy.data.filepath)
base_esc = [x for x in a.esconder.split(",") if x]
cams = [o for o in bpy.data.collections[a.colecao].objects if o.type == "CAMERA"]
planos = [p.split(":") for p in a.planos.split(";") if p] or [[c.name] for c in cams]
for pl in planos:
    nome = pl[0]; esc = base_esc + ([x for x in pl[1].split(",") if x] if len(pl) > 1 else []); suf = ("_" + pl[2]) if len(pl) > 2 else ""
    for o in bpy.data.objects: o.hide_render = o.name in esc
    sc.camera = bpy.data.objects[nome]
    sc.render.filepath = os.path.join(OUT, f"{nome}{suf}.jpg"); bpy.ops.render.render(write_still=True)
    print("[cam]", nome, suf)
