"""FUNDO ESPACIAL (episódio do trem): domo de céu estrelado para os planos do trem "no espaço".
Esfera invertida de raio 4000 com a textura equirretangular `biblioteca/texturas/espaco/ceu_espacial.jpg` (8192x4096,
gerada por `scripts/fundo_espacial_tex.py`: estrelas, Via Láctea inclinada, nebulosas roxa/azul/rosa, sol distante).
Material emissivo (não recebe luz nem sombra). Também prepara o mundo do Blender com a mesma imagem.
A textura tem um sol distante (brilho amarelado): gire o domo em Z (e no three.js em Y) para pôr esse brilho atrás do
trem no enquadramento e alinhe a luz direcional da cena com ele.
A mesma textura é o céu falso atrás das janelas dos vagões (painel por dentro)."""
import os
NOME, NOME_COLECAO = "fundo_espacial", "CENARIO_FUNDO_ESPACIAL"
_D = os.path.dirname(os.path.abspath(__file__))
_CAB = os.path.join(os.path.dirname(_D), "modelos", "_cab.py") if os.path.basename(_D) == "rascunho" else os.path.join(_D, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

IMG = os.path.join(ROOT, "biblioteca", "texturas", "espaco", "ceu_espacial.jpg")
im = bpy.data.images.load(IMG, check_existing=True)
m = bpy.data.materials.new("ceu_espacial"); m.use_nodes = True
nt = m.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial")
em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 1.0
tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = im; tx.interpolation = "Cubic"
nt.links.new(tx.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], out.inputs[0])

bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=4000, location=(0, 0, 0))
dom = bpy.context.active_object; dom.name = "ceu_espacial_domo"; dom.data.name = "ceu_espacial_domo"
for c_ in list(dom.users_collection): c_.objects.unlink(dom)
C.objects.link(dom)
bm = bmesh.new(); bm.from_mesh(dom.data); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(dom.data); bm.free()
# UV da esfera do Blender: u cresce no sentido anti-horário; espelha para a imagem não sair invertida vista de dentro
uv = dom.data.uv_layers.active.data
for l in uv: l.uv = (1.0 - l.uv[0], l.uv[1])
dom.data.materials.append(m)
dom.data.shade_smooth()
dom.visible_shadow = False

# mundo com a mesma imagem (para renders no Blender)
w = bpy.context.scene.world; w.use_nodes = True; wn = w.node_tree; wn.nodes.clear()
wo = wn.nodes.new("ShaderNodeOutputWorld"); bg = wn.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = 0.35
et = wn.nodes.new("ShaderNodeTexEnvironment"); et.image = im
wn.links.new(et.outputs["Color"], bg.inputs["Color"]); wn.links.new(bg.outputs[0], wo.inputs[0])
sol = bpy.data.objects.get("Sol") or next((o for o in bpy.data.objects if o.type == "LIGHT"), None)
if sol:
    d = Vector((0.49, -0.85, 0.21)).normalized()
    sol.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); sol.data.color = (1.0, 0.9, 0.78)

fim("Cenarios", "Domo de céu espacial (esfera invertida R 4000) com estrelas, Via Láctea, nebulosas e sol distante; emissivo. Textura 8192x4096 gerada por fundo_espacial_tex.py.", ("espaco", "estrelas", "ceu", "fundo"))
