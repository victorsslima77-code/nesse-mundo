exec(open(LIB, encoding="utf-8").read())
sc = bpy.context.scene

for n in ["Cube", "Light", "Camera"]:
    ob = bpy.data.objects.get(n)
    if ob:
        bpy.data.objects.remove(ob, do_unlink=True)

try:
    sc.render.engine = "BLENDER_EEVEE"
except TypeError:   # Blender 4.2-4.x
    sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.render.resolution_x = 1080
sc.render.resolution_y = 1920
sc.render.resolution_percentage = 50
sc.render.fps = 60
ee = sc.eevee
ee.taa_render_samples = 24
for k, v in [("use_raytracing", True), ("use_shadows", True), ("shadow_ray_count", 2),
             ("shadow_step_count", 6), ("use_volumetric_shadows", False),
             ("fast_gi_method", "GLOBAL_ILLUMINATION"), ("use_fast_gi", True),
             ("ray_tracing_method", "SCREEN")]:
    try:
        setattr(ee, k, v)
    except Exception:
        pass
try:
    ee.ray_tracing_options.resolution_scale = "2"
    ee.ray_tracing_options.use_denoise = True
except Exception:
    pass

vs = sc.view_settings
try:
    vs.view_transform = "AgX"
except Exception:
    pass
for lk in ["AgX - Punchy", "Punchy", "AgX - Medium High Contrast"]:
    try:
        vs.look = lk
        break
    except Exception:
        pass
vs.exposure = 0.0

# Céu HDRI com nuvens
w = sc.world or bpy.data.worlds.new("World")
sc.world = w
w.use_nodes = True
nt = w.node_tree
nt.nodes.clear()
tc = nt.nodes.new("ShaderNodeTexCoord")
mp = nt.nodes.new("ShaderNodeMapping")
mp.inputs["Rotation"].default_value = (0, 0, math.radians(SKY_ROT))
env = nt.nodes.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(os.path.join(TEX, "sky_4k.hdr"), check_existing=True)
bg = nt.nodes.new("ShaderNodeBackground")
bg.inputs["Strength"].default_value = 0.9
o = nt.nodes.new("ShaderNodeOutputWorld")
nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
nt.links.new(mp.outputs[0], env.inputs[0])
nt.links.new(env.outputs[0], bg.inputs[0])
nt.links.new(bg.outputs[0], o.inputs[0])

# Sol
L = coll("Luz")
sun = bpy.data.objects.get("Sol")
if not sun:
    ld = bpy.data.lights.new("Sol", "SUN")
    sun = bpy.data.objects.new("Sol", ld)
    L.objects.link(sun)
sun.data.energy = 4.0
sun.data.angle = math.radians(2.0)
sun.data.color = (1.0, 0.95, 0.88)
sun.rotation_euler = (math.radians(42), 0, math.radians(-32))
result = {"ok": True}
