# Cabeçalho comum dos modelos novos de "O botão de avançar" (exec no início de cada script)
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector
SCRIPTS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
def bloco(name, mn, mx, mat, bev=0.08, c=None): return box(name, mn, mx, mat, c or C, bev=bev, seg=3)
def rodar(ob, rx=0, ry=0, rz=0, loc=None):
    ob.rotation_euler = (rx, ry, rz)
    if loc: ob.location = loc
    return ob
def oval(name, rx, ry, z0, z1, mat, r_in=None, n=64, bev=0.1):
    """prisma elíptico (anel se r_in=(rx_in, ry_in))."""
    bm = bmesh.new()
    def ring(ax, ay, z): return [bm.verts.new((ax * math.cos(2 * math.pi * i / n), ay * math.sin(2 * math.pi * i / n), z)) for i in range(n)]
    if r_in is None:
        a, b = ring(rx, ry, z0), ring(rx, ry, z1); bm.faces.new(a[::-1]); bm.faces.new(b)
        for i in range(n): j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
    else:
        oa, ob_, ia, ib = ring(rx, ry, z0), ring(rx, ry, z1), ring(r_in[0], r_in[1], z0), ring(r_in[0], r_in[1], z1)
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((oa[i], oa[j], ob_[j], ob_[i])); bm.faces.new((ia[j], ia[i], ib[i], ib[j]))
            bm.faces.new((ob_[i], ob_[j], ib[j], ib[i])); bm.faces.new((oa[j], oa[i], ia[i], ia[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm, mat, C, smooth=False)
    if bev: bevel(o, bev, 3)
    return o
def fim(catalogo, desc, tags):
    mark_asset(C, catalogo, desc, tags); save_library(SAIDA); print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
def uv_caixa01(ob, plano="xz", flip=False):
    """UV 0..1 projetado no plano dado (imagem inteira numa face)."""
    me = ob.data; uv = (me.uv_layers.get("UVMap") or me.uv_layers.new(name="UVMap")).data
    a, b = {"x": 0, "y": 1, "z": 2}[plano[0]], {"x": 0, "y": 1, "z": 2}[plano[1]]
    cs = [v.co for v in me.vertices]; mn = [min(c[i] for c in cs) for i in range(3)]; mx = [max(c[i] for c in cs) for i in range(3)]
    for p in me.polygons:
        for li in p.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            u = (co[a] - mn[a]) / max(1e-6, mx[a] - mn[a]); uv[li].uv = (1 - u if flip else u, (co[b] - mn[b]) / max(1e-6, mx[b] - mn[b]))
    return ob
def img(name, mn, mx, path, plano="xz", rough=0.6, emit=0.0, flip=False):
    m = mat_tex(name, path, rough=rough)
    if emit:
        b = principled(m); t = [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"][0]
        m.node_tree.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return uv_caixa01(bloco(name, mn, mx, m, 0), plano, flip)
