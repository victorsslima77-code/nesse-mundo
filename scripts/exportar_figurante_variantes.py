"""Exporta o figurante em 3 GLBs (um por cabelo) com o rosto 'sorriso' para o visualizador da biblioteca.
Uso: blender -b biblioteca/figurante.blend --python scripts/exportar_figurante_variantes.py
Saída: biblioteca/gltf/props/PERSONAGEM_FIGURANTE_{curto,longo,cacheado}.glb (o figurante.glb completo continua para os vídeos)."""
import bpy, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img = bpy.data.images.load(os.path.join(ROOT, "biblioteca", "texturas", "figurante", "rosto_sorriso.png")); img.pack()
m = bpy.data.materials["fig_rosto"]; nt = m.node_tree
b = [n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"][0]
t = nt.nodes.new("ShaderNodeTexImage"); t.image = img
nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
try: m.blend_method = "BLEND"
except Exception: pass
try: m.surface_render_method = "BLENDED"
except Exception: pass
C = bpy.data.collections["PERSONAGEM_FIGURANTE"]
cabelos = ["cabelo_curto", "cabelo_longo", "cabelo_cacheado"]
for c in cabelos:
    for ob in bpy.context.view_layer.objects: ob.select_set(False)
    for ob in C.all_objects:
        if ob.name in cabelos and ob.name != c: continue
        ob.select_set(True)
    out = os.path.join(ROOT, "biblioteca", "gltf", "props", "PERSONAGEM_FIGURANTE_" + c.split("_")[1] + ".glb")
    bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=True, export_apply=True, export_cameras=False, export_lights=False, export_yup=True)
    print("[figurante]", out)
