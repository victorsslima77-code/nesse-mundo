"""Revisão do cenário DOIS REINOS: renderiza as câmeras de CAM_DOIS_REINOS com luz de dia, luz de noite e uma máscara
do lado (x < 0) e junta tudo numa imagem dividida pela linha, como vai ficar no vídeo. Gera revisao_folha.jpg.
Uso: blender -b <dois_reinos.blend> --python scripts/rascunho/revisao_reinos.py -- [--res 640] [--cams a,b]"""
import bpy, os, sys, math, argparse
import numpy as np
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--res", type=int, default=640); ap.add_argument("--cams", default="")
a = ap.parse_args(argv)
sc = bpy.context.scene
OUT = os.path.dirname(bpy.data.filepath)
sc.render.engine = "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 12
sc.render.resolution_x, sc.render.resolution_y = int(a.res * 9 / 16), a.res
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "PNG"
sun = bpy.data.objects["Sol"]
w = sc.world; bg = [n for n in w.node_tree.nodes if n.type == "BACKGROUND"][0]
env = [n for n in w.node_tree.nodes if n.type == "TEX_ENVIRONMENT"][0]
vidro = bpy.data.materials.get("vidro_janela")


def emissao(v):
    if not vidro:
        return
    b = [n for n in vidro.node_tree.nodes if n.type == "BSDF_PRINCIPLED"][0]
    b.inputs["Emission Strength"].default_value = v


def luz(modo):
    if modo == "dia":
        bg.inputs["Strength"].default_value = 0.9
        w.node_tree.links.new(env.outputs[0], bg.inputs[0])
        sun.data.energy = 4.0; sun.data.color = (1.0, 0.95, 0.88)
        sun.rotation_euler = (math.radians(48), 0, math.radians(-125))
        emissao(0.3)
    else:
        for l in list(bg.inputs[0].links):
            w.node_tree.links.remove(l)
        bg.inputs[0].default_value = (0.1, 0.18, 0.42, 1); bg.inputs["Strength"].default_value = 1.4
        sun.data.energy = 2.2; sun.data.color = (0.62, 0.74, 1.0)
        sun.rotation_euler = (math.radians(55), 0, math.radians(140))
        emissao(3.0)


def mascara(on):
    vl = sc.view_layers[0]
    if not on:
        vl.material_override = None
        return
    m = bpy.data.materials.get("_mask") or bpy.data.materials.new("_mask")
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0.0
    em = nt.nodes.new("ShaderNodeEmission"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(geo.outputs["Position"], sep.inputs[0]); nt.links.new(sep.outputs["X"], lt.inputs[0])
    nt.links.new(lt.outputs[0], em.inputs["Color"]); nt.links.new(em.outputs[0], out.inputs[0])
    vl.material_override = m


def render(cam, tag):
    sc.camera = cam
    p = os.path.join(OUT, f"_r_{cam.name}_{tag}.png")
    sc.render.filepath = p
    bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(p); arr = np.array(im.pixels[:]).reshape(im.size[1], im.size[0], 4)[::-1]
    bpy.data.images.remove(im); os.remove(p)
    return arr


cams = [o for o in bpy.data.collections["CAM_DOIS_REINOS"].objects if o.type == "CAMERA"]
if a.cams:
    cams = [c for c in cams if c.name in a.cams.split(",")]
quadros = []
for cam in cams:
    luz("dia"); dia = render(cam, "dia")[:, :, :3]
    luz("noite"); noite = render(cam, "noite")[:, :, :3]
    mascara(True); sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
    sc.render.film_transparent = True; sc.render.image_settings.color_mode = "RGBA"
    mr = render(cam, "mask")
    sc.render.film_transparent = False; sc.render.image_settings.color_mode = "RGB"
    Hh, Ww = mr.shape[:2]
    ceu = np.zeros((Hh, Ww)); ceu[:, : Ww // 2] = 1.0     # céu: metade da tela do lado da noite
    al = mr[:, :, 3]
    msk = (mr[:, :, 0] * al + ceu * (1 - al))[:, :, None]
    mascara(False); sc.view_settings.view_transform = "AgX"
    try:
        sc.view_settings.look = "AgX - Punchy"
    except Exception:
        pass
    # céu: metade esquerda da tela (lado da noite) fica noite
    msk = np.clip(msk, 0, 1)
    comp = noite * msk + dia * (1 - msk)
    quadros.append((cam.name, comp))
for n, q in quadros:
    img = bpy.data.images.new(n, q.shape[1], q.shape[0])
    rgba = np.concatenate([np.clip(q[::-1], 0, 1), np.ones(q.shape[:2] + (1,))], 2)
    img.pixels = rgba.ravel(); img.filepath_raw = os.path.join(OUT, f"revisao_{n}.png"); img.file_format = "PNG"; img.save()
print("[revisao] ok", [n for n, _ in quadros])
