"""Recria o cenário inteiro (escola, rua, bairro, veículos, grama, câmeras) e salva o .blend.
Uso: blender -b --python build_all.py"""
import bpy, os, sys, time, traceback
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok = True
for s in ["setup.py", "street.py", "assets.py", "school.py", "houses.py", "vehicles.py", "grass.py", "cams.py"]:
    g = {"LIB": os.path.join(D, "lib.py"), "SKY_ROT": 0, "__name__": "nm"}
    t = time.time()
    try:
        exec(open(os.path.join(D, s), encoding="utf-8").read(), g)
        print(f"[build] {s}: {g.get('result')} ({time.time() - t:.1f}s)")
    except Exception:
        traceback.print_exc(); ok = False; break
sc = bpy.context.scene
sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 8          # configuração otimizada medida em 03/12/2026
try:
    sc.eevee.use_raytracing = False
except Exception:
    pass
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 92
bpy.data.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, "cenario_escola.blend"))
print("[build] OK" if ok else "[build] FALHOU")
sys.exit(0 if ok else 1)
