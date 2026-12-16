"""Revisão do monstro: repouso (frente, costas), rosto e poses (agachado como na referência, voo, mergulho)."""
import bpy, math, os, sys
from mathutils import Vector, Quaternion
sc = bpy.context.scene; OUT = os.path.dirname(bpy.data.filepath); rig = bpy.data.objects["rig_monstro_voador"]
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; quais = argv or ["frente", "costas", "rosto", "agachado", "voo", "mergulho"]
sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 24; sc.eevee.use_raytracing = False
sc.render.resolution_x, sc.render.resolution_y = 720, 900; sc.render.resolution_percentage = 100; sc.render.image_settings.file_format = "JPEG"
bpy.ops.mesh.primitive_plane_add(size=600); p = bpy.context.object; m = bpy.data.materials.new("piso"); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (.20, .20, .19, 1); b.inputs["Roughness"].default_value = .9; p.data.materials.append(m)
bpy.ops.mesh.primitive_cube_add(size=1, location=(-9.5, -1, 2.65), scale=(2, 1, 5.3)); cubo = bpy.context.object
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
def gira(n, ax, g):
    """gira o osso em torno de um eixo do MUNDO (graus), mantendo o pai"""
    pb = rig.pose.bones[n]; bpy.context.view_layer.update(); M = pb.matrix.copy(); h = M.translation.copy()
    from mathutils import Matrix
    R = Matrix.Translation(h) @ Matrix.Rotation(math.radians(g), 4, Vector(ax)) @ Matrix.Translation(-h); pb.matrix = R @ M; bpy.context.view_layer.update()
def zera():
    for pb in rig.pose.bones: pb.matrix_basis.identity()
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
def par(n, ax, g):  # simétrico
    gira(n + "_e", ax, g); gira(n + "_d", ax, g if ax == X else -g)
def agachado():
    rig.pose.bones["raiz"].location = (0, 0, 0)
    gira("quadril", X, 22); gira("tronco", X, 12); gira("pescoco", X, -14); gira("cabeca", X, -16); gira("mandibula", X, -0)
    par("perna", X, -118); par("perna", Z, 24); par("canela", X, 128); par("pe", X, -14)
    par("braco", X, -38); par("braco", Y, 6); par("antebraco", X, -22)
    bpy.context.view_layer.update(); z = min((rig.matrix_world @ rig.pose.bones["pe_e"].tail).z, (rig.matrix_world @ rig.pose.bones["pe_e"].head).z - .6); rig.location.z = -z + .25
    par("asa", Y, -22); par("asa_ante", Y, -8); par("asa_d1", Y, 8); par("asa_d2", Y, 22); par("asa_d3", Y, 26); par("asa_d4", Y, 16)
def voo():
    rig.location.z = 6; gira("tronco", X, 14); gira("cabeca", X, -10); gira("mandibula", X, 26); par("perna", X, 18); par("canela", X, 40); par("pe", X, 35); par("braco", X, -60); par("braco", Y, -20); par("antebraco", X, -45); par("dedos", X, 25)
    par("asa", Y, 12); par("asa_ante", Y, 22)
def mergulho():
    rig.location.z = 6; gira("raiz", X, 62); gira("cabeca", X, -50); gira("mandibula", X, 28); par("braco", X, -120); par("antebraco", X, -18); par("perna", X, 8); par("canela", X, 22); par("pe", X, 45)
    par("asa", Y, 25); par("asa", X, -35); par("asa_ante", Y, -60); par("asa_d1", Y, 62); par("asa_d2", Y, 46); par("asa_d3", Y, 26); par("asa_d4", Y, 8)
V = {"frente": (None, (0, -58, 13), (0, 0, 13.0), 46), "costas": (None, (22, 50, 17), (0, 0, 13), 50), "rosto": (None, (3.0, -8.4, 15.9), (0, -.4, 15.6), 34),
     "agachado": (agachado, (3.5, -38, 8.5), (0, 0, 10.5), 46), "voo": (voo, (14, -48, 8), (0, 0, 18), 54), "mergulho": (mergulho, (18, -36, 6), (0, -4, 16), 52)}
for q in quais:
    f, pos, alvo, fov = V[q]; zera(); rig.location.z = 0
    if f: f()
    cubo.hide_render = q == "rosto"
    cam.location = pos; cam.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler(); cam.data.angle = math.radians(fov)
    sc.render.filepath = os.path.join(OUT, f"rev_{q}.jpg"); bpy.ops.render.render(write_still=True); print("[rev]", q, flush=True)
