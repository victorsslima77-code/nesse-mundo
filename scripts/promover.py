"""Aprovado: move o asset do rascunho para a biblioteca e exporta o GLB.
Uso: python3 scripts/promover.py <nome> [--blender CAMINHO_DO_BLENDER]
- biblioteca/rascunho/<nome>/<nome>.blend -> biblioteca/<nome>.blend (caminhos relativos refeitos)
- scripts/rascunho/<nome>.py -> scripts/modelos/<nome>.py
- exporta biblioteca/gltf/<nome>.glb
- apaga biblioteca/rascunho/<nome>/ (capturas de revisão)
Depois: atualizar biblioteca/INDICE.md e fazer commit."""
import os, sys, shutil, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
nome = sys.argv[1]
bl = sys.argv[sys.argv.index("--blender") + 1] if "--blender" in sys.argv else (shutil.which("blender") or "blender")
rasc = os.path.join(ROOT, "biblioteca", "rascunho", nome)
src_blend = os.path.join(rasc, nome + ".blend")
dst_blend = os.path.join(ROOT, "biblioteca", nome + ".blend")
src_py = os.path.join(ROOT, "scripts", "rascunho", nome + ".py")
dst_py = os.path.join(ROOT, "scripts", "modelos", nome + ".py")
assert os.path.exists(src_blend), f"não achei {src_blend}"
expr = ("import bpy; bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=r'%s', relative_remap=True); "
        "bpy.ops.file.make_paths_relative(); bpy.ops.wm.save_as_mainfile(filepath=r'%s')") % (dst_blend, dst_blend)
subprocess.run([bl, "-b", src_blend, "--python-expr", expr], check=True)
if os.path.exists(src_py):
    os.makedirs(os.path.dirname(dst_py), exist_ok=True)
    txt = open(src_py, encoding="utf-8").read().replace('"biblioteca", "rascunho", NOME, NOME + ".blend"', '"biblioteca", NOME + ".blend"')
    open(dst_py, "w", encoding="utf-8").write(txt); os.remove(src_py)
subprocess.run([bl, "-b", "--factory-startup", "--python", os.path.join(ROOT, "scripts", "export_gltf.py"), "--", "--blend", dst_blend], check=True)
shutil.rmtree(rasc)
print("[promover] ok:", dst_blend, "| script:", dst_py, "| glb:", os.path.join(ROOT, "biblioteca", "gltf", nome + ".glb"))
