"""Cria o arquivo de um vídeo novo que LIGA (link) o cenário da biblioteca.
Uso: blender -b --python scripts/new_video.py -- --nome 2026-12-teste-10s [--segundos 10]
Resultado: videos/<nome>/cena.blend com
  - CENARIO_ESCOLA ligado (somente leitura; melhorias na biblioteca chegam a todos os vídeos),
  - céu e sol da biblioteca,
  - câmeras de referência COPIADAS (editáveis), coleção PERSONAGENS vazia,
  - EEVEE 1080x1920 a 60 fps, configuração otimizada."""
import bpy, os, sys, argparse
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)
LIB = os.path.join(ROOT, "biblioteca", "escola.blend")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--nome", required=True); ap.add_argument("--segundos", type=float, default=10)
a = ap.parse_args(argv)
if not os.path.exists(LIB):
    sys.exit("Biblioteca não encontrada: rode antes  blender -b --python scripts/build_library.py")

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
with bpy.data.libraries.load(LIB, link=True, relative=True) as (src, dst):
    dst.collections = ["CENARIO_ESCOLA"]
    dst.worlds = ["Ceu_Dia_Nuvens"]
sc.collection.children.link(bpy.data.collections["CENARIO_ESCOLA"])
sc.world = bpy.data.worlds["Ceu_Dia_Nuvens"]
with bpy.data.libraries.load(LIB, link=False) as (src, dst):
    dst.collections = ["Cameras"]
cams = bpy.data.collections["Cameras"]
sc.collection.children.link(cams)
sc.camera = bpy.data.objects.get("cam_portao")
sc.collection.children.link(bpy.data.collections.new("PERSONAGENS"))

sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
sc.render.fps = 60
sc.frame_start, sc.frame_end = 1, int(round(a.segundos * 60))
ee = sc.eevee
ee.taa_render_samples = 8
for k, v in [("use_raytracing", False), ("use_shadows", True), ("use_fast_gi", True)]:
    try: setattr(ee, k, v)
    except Exception: pass
vs = sc.view_settings
try:
    vs.view_transform = "AgX"; vs.look = "AgX - Punchy"
except Exception:
    pass
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 95

out_dir = os.path.join(ROOT, "videos", a.nome); os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "cena.blend")
bpy.ops.wm.save_as_mainfile(filepath=out, relative_remap=True)
print(f"[video] criado {out} ({sc.frame_end} quadros a 60 fps)")
