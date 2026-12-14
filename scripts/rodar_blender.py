"""Roda vários scripts do Blender em fila, em segundo plano, gravando o log em renders/fila.log.
Uso: python scripts/rodar_blender.py <blender.exe> "<args1>" "<args2>" ...   (cada item: argumentos separados por |)"""
import subprocess, sys, os, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = sys.argv[1]; log = open(os.path.join(R, "renders", "fila.log"), "a", encoding="utf-8")
for item in sys.argv[2:]:
    a = item.split("|"); t = time.time()
    log.write(f"\n=== {a} ===\n"); log.flush()
    p = subprocess.run([B, "-b"] + a, cwd=R, capture_output=True, text=True, errors="replace")
    out = p.stdout + p.stderr
    keep = [l for l in out.splitlines() if any(k in l for k in ("[modelo]", "[gltf]", "[cam]", "Error", "Traceback", "File \"", "rror:"))]
    log.write("\n".join(keep[-40:]) + f"\nrc={p.returncode} {time.time() - t:.0f}s\n"); log.flush()
log.write("=== FIM ===\n"); log.close()
