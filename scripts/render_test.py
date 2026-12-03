"""Teste de GPU: renderiza 1 quadro (1080x1920) da cam_portao duas vezes e mede o tempo.
Uso: blender -b ~/Documents/neste_mundo/cenario_escola.blend --python render_test.py"""
import bpy, os, sys, time, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT, "renders"), exist_ok=True)
sc = bpy.context.scene
sc.camera = bpy.data.objects["cam_portao"]
res = {"engine": sc.render.engine}
times = []
for i in range(2):
    sc.render.filepath = os.path.join(ROOT, "renders", f"teste_gpu_{i}.jpg")
    t = time.time(); bpy.ops.render.render(write_still=True); times.append(round(time.time() - t, 2))
res["tempos_s"] = times
try:
    import gpu
    res["gpu"] = f"{gpu.platform.vendor_get()} | {gpu.platform.renderer_get()} | {gpu.platform.backend_type_get()}"
except Exception as e:
    res["gpu"] = f"(não lido: {e})"
res["gpu_nvidia"] = "nvidia" in res["gpu"].lower()
img = bpy.data.images.load(sc.render.filepath)
px = list(img.pixels[::4 * 97])
res["brilho_medio"] = round(sum(px) / len(px) * 255, 1)
res["ok"] = res["brilho_medio"] > 20 and res["gpu_nvidia"]
if not res["gpu_nvidia"]:
    res["aviso"] = "EEVEE NAO esta usando a NVIDIA (renderizou em software, lento). Ver Problemas comuns no guia."
res["estimativa_10s_60fps_min"] = round(times[-1] * 600 / 60, 1)
print("[teste] " + json.dumps(res, ensure_ascii=False))
sys.exit(0 if res["ok"] else 2)
