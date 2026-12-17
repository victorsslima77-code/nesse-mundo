"""Prévia com avatar de escala: blender -b x.blend --python previa.py -- arquivo.json  {avatar:[x,y,rz]|null, poses:{obj:[rx,ry,rz]}, move:{obj:[x,y,z]}, vistas:[[pos,alvo,fov]]}"""
import bpy, os, sys, math, json
from mathutils import Vector
J=json.loads(sys.argv[sys.argv.index("--")+1].replace("'",'"')); D=os.path.dirname(bpy.data.filepath); R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sc=bpy.context.scene
def bs(m): return next(k for k in m.node_tree.nodes if k.type=="BSDF_PRINCIPLED")
for n,r in J.get("poses",{}).items(): bpy.data.objects[n].rotation_euler=r
for n,r in J.get("move",{}).items(): bpy.data.objects[n].location=r
if J.get("avatar"):
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(R,"biblioteca","gltf","props","PERSONAGEM_FIGURANTE_curto.glb"))
    e=bpy.data.objects.new("av",None); sc.collection.objects.link(e)
    for o in set(bpy.data.objects)-a-{e}:
        if o.parent is None: o.parent=e
    e.location=(*J["avatar"][:2],0); e.rotation_euler=(0,0,J["avatar"][2])
bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-0.01)); p=bpy.context.object
m=bpy.data.materials.new("p"); m.use_nodes=True; bs(m).inputs["Base Color"].default_value=(.16,.3,.1,1); p.data.materials.append(m)
cam=bpy.data.objects.new("c",bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera=cam
sc.render.engine="BLENDER_EEVEE"; sc.eevee.taa_render_samples=24; sc.render.resolution_x=sc.render.resolution_y=800; sc.render.resolution_percentage=100; sc.render.image_settings.file_format="JPEG"
for i,(l,t,f) in enumerate(J["vistas"]):
    cam.data.angle=math.radians(f); cam.location=l; cam.rotation_euler=(Vector(t)-cam.location).to_track_quat("-Z","Y").to_euler()
    sc.render.filepath=os.path.join(D,f"previa_{i}.jpg"); bpy.ops.render.render(write_still=True)
