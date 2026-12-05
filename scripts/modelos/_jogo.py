# Cabeçalho comum dos modelos de "Jogador dois" (fases de videogame). exec no início de cada script, depois de NOME/NOME_COLECAO.
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
from mathutils import noise as _nz
TEXJOGO = os.path.join(ROOT, "biblioteca", "texturas", "jogo")


def pedra(name, x, y, r, ztop, mats, seed=0.0, ry=0.85, fundo=0.75, sub=3, c=None):
    """Rocha flutuante de topo plano e caminhável (z = ztop) e fundo cônico irregular.
    mats = [topo, lado]; o topo é escolhido pela normal."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    for v in bm.verts:
        d = v.co.normalized()
        k = 1 + 0.18 * _nz.fractal(d * 2.2 + Vector((seed, seed * 0.7, -seed)), 0.5, 2.0, 4)
        px, py, pz = d.x * r * k, d.y * r * ry * k, d.z
        if pz > 0.25:
            z = ztop - 0.06 * _nz.noise(Vector((px * 0.4 + seed, py * 0.4, 0)))
            s = 1.0
        else:
            t = (0.25 - pz) / 1.25
            z = ztop - t * r * fundo * 2.1
            s = 1 - 0.55 * t
        v.co = Vector((x + px * s, y + py * s, z))
    ob = mesh_obj(name, bm, mats, c or C, smooth=False)
    mat_por_normal(ob, 0.7, 0, 1)
    uv_caixa(ob, 8.0)
    return ob


def empty(name, loc, rz=0.0, c=None):
    e = bpy.data.objects.new(name, None)
    e.location = loc; e.rotation_euler = (0, 0, rz); e.empty_display_size = 1.5
    (c or C).objects.link(e)
    return e


def camera(name, loc, alvo, fov, c):
    cd = bpy.data.cameras.new(name); cd.sensor_fit = "VERTICAL"; cd.angle_y = math.radians(fov)
    ob = bpy.data.objects.new(name, cd); ob.location = loc
    d = Vector(alvo) - Vector(loc); ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    c.objects.link(ob)
    return ob
