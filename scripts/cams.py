exec(open(LIB, encoding="utf-8").read())
CC = coll("Cameras")


def cam(name, loc, tgt, fov=60, roll=0.0):
    ob = bpy.data.objects.get(name)
    if not ob:
        ob = bpy.data.objects.new(name, bpy.data.cameras.new(name))
        CC.objects.link(ob)
    ob.location = loc
    d = Vector(tgt) - Vector(loc)
    q = d.to_track_quat("-Z", "Y")
    ob.rotation_mode = "XYZ"
    ob.rotation_euler = q.to_euler()
    ob.rotation_euler.rotate_axis("Z", math.radians(roll))
    ob.data.sensor_fit = "AUTO"
    ob.data.angle = math.radians(fov)
    ob.data.clip_start = 0.1
    ob.data.clip_end = 3000
    return ob


cam("cam_rua", (0, -8, 6.5), (0, 100, 19), 58)
cam("cam_portao", (6.5, 6, 5.8), (-1, 40, 10.5), 62, roll=-4)
cam("cam_aereo", (10, -70, 75), (0, 95, 0), 50)
cam("cam_patio", (-14, 50, 4.5), (2, 98, 16), 64, roll=6)
cam("cam_cerca", (-24, 36, 3.2), (-6, 22, 7), 70)
result = {"ok": 1}
