"""Render retomável: pula quadros que já existem (útil em VM Spot).
Uso: blender -b arquivo.blend --python render_frames.py -- --out ~/Documents/neste_mundo/frames [--start 1 --end 600 --step 1 --offset 0]
Para dividir em 2 processos: --step 2 --offset 0  e  --step 2 --offset 1"""
import bpy, os, sys, time, argparse
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frames"))
ap.add_argument("--start", type=int); ap.add_argument("--end", type=int)
ap.add_argument("--step", type=int, default=1); ap.add_argument("--offset", type=int, default=0)
a = ap.parse_args(argv)
sc = bpy.context.scene
s, e = a.start or sc.frame_start, a.end or sc.frame_end
out = os.path.expanduser(a.out); os.makedirs(out, exist_ok=True)
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 95
t0 = time.time(); n = 0
for f in range(s + a.offset, e + 1, a.step):
    p = os.path.join(out, f"f{f:05d}.jpg")
    if os.path.exists(p) and os.path.getsize(p) > 0:
        continue
    sc.frame_set(f); sc.render.filepath = p
    bpy.ops.render.render(write_still=True); n += 1
    print(f"[frames] {f} ok ({(time.time() - t0) / n:.2f}s/quadro)", flush=True)
print(f"[frames] fim: {n} quadros novos em {time.time() - t0:.0f}s")
