# Biblioteca de construção de cenários - Neste Mundo (Blender 5.x)
# Unidades = unidades da skill (avatar ~5,3 de altura). 1 unidade ~ 0,33 m.
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler

# raiz do repositório = pasta acima de scripts/ (funciona no Windows, no Linux e em qualquer lugar)
try:
    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(LIB)))
except NameError:
    ROOT = os.path.join(os.path.expanduser("~"), "Documents", "neste_mundo")
TEX = os.path.join(ROOT, "tex")


# ---------- coleções ----------
def coll(name, parent=None):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(c)
    return c


def clear_coll(name):
    c = bpy.data.collections.get(name)
    if not c:
        return
    for ob in list(c.all_objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    for ch in list(c.children):
        clear_coll(ch.name)
        bpy.data.collections.remove(ch)


def hidden_coll(name):
    """Coleção-fonte de instâncias (excluída da view layer)."""
    c = coll(name)
    lc = bpy.context.view_layer.layer_collection.children.get(name)
    if lc:
        lc.exclude = True
    return c


# ---------- materiais ----------
def principled(m):
    nt = m.node_tree
    for n in nt.nodes:
        if n.type == "BSDF_PRINCIPLED":
            return n
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial"); o.location = (400, 0)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(b.outputs[0], o.inputs[0])
    return b


def _img(path, noncolor=False):
    img = bpy.data.images.load(path, check_existing=True)
    if noncolor:
        img.colorspace_settings.name = "Non-Color"
    return img


def _sock(node, name, typ=None, out=False):
    socks = node.outputs if out else node.inputs
    for s in socks:
        if s.name == name and (typ is None or s.type == typ):
            return s
    raise KeyError(name)


def mat_pbr(name, tex, tile=10.0, tint=None, tint_fac=1.0, hue=0.5, sat=1.0, val=1.0,
            rough_add=0.0, bump=0.6, rot=0.0, box_blend=0.25, spec=0.5):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes, nt.links
    out = N.new("ShaderNodeOutputMaterial"); out.location = (900, 0)
    b = N.new("ShaderNodeBsdfPrincipled"); b.location = (600, 0)
    L.new(b.outputs[0], out.inputs[0])
    tc = N.new("ShaderNodeTexCoord"); tc.location = (-900, 0)
    mp = N.new("ShaderNodeMapping"); mp.location = (-700, 0)
    mp.inputs["Scale"].default_value = (1 / tile, 1 / tile, 1 / tile)
    mp.inputs["Rotation"].default_value = (0, 0, rot)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])

    def T(key, nc, y):
        p = os.path.join(TEX, f"{tex}_{key}.jpg")
        if not os.path.exists(p):
            return None
        n = N.new("ShaderNodeTexImage"); n.location = (-450, y)
        n.image = _img(p, nc)
        n.projection = "BOX"; n.projection_blend = box_blend
        L.new(mp.outputs[0], n.inputs[0])
        return n

    d = T("diff", False, 300)
    hs = N.new("ShaderNodeHueSaturation"); hs.location = (-150, 300)
    hs.inputs["Hue"].default_value = hue
    hs.inputs["Saturation"].default_value = sat
    hs.inputs["Value"].default_value = val
    L.new(d.outputs[0], hs.inputs["Color"])
    col = hs.outputs[0]
    if tint is not None:
        mx = N.new("ShaderNodeMix"); mx.location = (100, 300)
        mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"
        mx.inputs["Factor"].default_value = tint_fac
        L.new(col, _sock(mx, "A", "RGBA"))
        _sock(mx, "B", "RGBA").default_value = (*tint, 1)
        col = _sock(mx, "Result", "RGBA", out=True)
    L.new(col, b.inputs["Base Color"])
    r = T("rough", True, 0)
    if r:
        ma = N.new("ShaderNodeMath"); ma.operation = "ADD"; ma.use_clamp = True
        ma.location = (-150, 0)
        L.new(r.outputs[0], ma.inputs[0]); ma.inputs[1].default_value = rough_add
        L.new(ma.outputs[0], b.inputs["Roughness"])
    else:
        b.inputs["Roughness"].default_value = 0.7
    ds = T("disp", True, -300)
    if ds and bump > 0:
        bp = N.new("ShaderNodeBump"); bp.location = (300, -300)
        bp.inputs["Strength"].default_value = bump
        bp.inputs["Distance"].default_value = tile * 0.02
        L.new(ds.outputs[0], bp.inputs["Height"])
        L.new(bp.outputs[0], b.inputs["Normal"])
    b.inputs["Specular IOR Level"].default_value = spec
    return m


def mat_flat(name, color, rough=0.5, metal=0.0, emit=None, emit_str=0.0, coat=0.0,
             alpha=1.0, spec=0.5, noise=0.0, noise_scale=3.0):
    """Cor chapada. noise>0 = variação de tom em manchas grandes (não granulado)."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = principled(m)
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Specular IOR Level"].default_value = spec
    b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = emit_str
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
    if noise > 0:
        N, L = nt.nodes, nt.links
        tc = N.new("ShaderNodeTexCoord")
        nz = N.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = noise_scale
        nz.inputs["Detail"].default_value = 2.0
        L.new(tc.outputs["Object"], nz.inputs["Vector"])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MIX"
        L.new(nz.outputs["Fac"], mx.inputs["Factor"])
        c1 = tuple(max(0, x * (1 - noise)) for x in color)
        c2 = tuple(min(1, x * (1 + noise)) for x in color)
        _sock(mx, "A", "RGBA").default_value = (*c1, 1)
        _sock(mx, "B", "RGBA").default_value = (*c2, 1)
        L.new(_sock(mx, "Result", "RGBA", out=True), b.inputs["Base Color"])
    return m


# ---------- geometria ----------
def mesh_obj(name, bm, mats, c, loc=(0, 0, 0), rot=(0, 0, 0), smooth=False):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.shade_smooth()
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    ob.rotation_euler = rot
    if mats is not None:
        for mt in (mats if isinstance(mats, (list, tuple)) else [mats]):
            me.materials.append(mt)
    c.objects.link(ob)
    return ob


def bevel(ob, w, seg=2, harden=True):
    md = ob.modifiers.new("bev", "BEVEL")
    md.width = w
    md.segments = seg
    md.limit_method = "ANGLE"
    md.harden_normals = harden
    if harden:
        ob.data.shade_smooth()
    return md


def box(name, mn, mx, mat, c, bev=0.0, seg=2):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector([(mn[i] + mx[i]) / 2 + v.co[i] * (mx[i] - mn[i]) for i in range(3)])
    ob = mesh_obj(name, bm, mat, c)
    if bev:
        bevel(ob, bev, seg)
    return ob


def cyl(name, x, y, z0, z1, r0, r1=None, mat=None, c=None, seg=24, smooth=True, caps=True):
    bm = bmesh.new()
    r1 = r0 if r1 is None else r1
    bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r0, radius2=r1, depth=z1 - z0)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(x, y, (z0 + z1) / 2))
    return mesh_obj(name, bm, mat, c, smooth=smooth)


def sphere(name, loc, r, mat, c, sub=3, scale=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    for v in bm.verts:
        v.co = Vector((v.co.x * scale[0] + loc[0], v.co.y * scale[1] + loc[1], v.co.z * scale[2] + loc[2]))
    return mesh_obj(name, bm, mat, c, smooth=True)


def poly_prism(name, pts2d, z0, z1, mat, c, axis="Z"):
    """Extruda um polígono 2D. axis X: pts=(y,z) extrudado em x de z0..z1; Y: pts=(x,z) em y."""
    bm = bmesh.new()
    def P(a, b, h):
        if axis == "Z": return (a, b, h)
        if axis == "X": return (h, a, b)
        return (a, h, b)
    v0 = [bm.verts.new(P(a, b, z0)) for a, b in pts2d]
    v1 = [bm.verts.new(P(a, b, z1)) for a, b in pts2d]
    bm.faces.new(v0[::-1]); bm.faces.new(v1)
    n = len(pts2d)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((v0[i], v0[j], v1[j], v1[i]))
    bm.normal_update()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat, c)


def plane(name, mn, mx, z, mat, c, sub=0):
    bm = bmesh.new()
    vs = [bm.verts.new((mn[0], mn[1], z)), bm.verts.new((mx[0], mn[1], z)),
          bm.verts.new((mx[0], mx[1], z)), bm.verts.new((mn[0], mx[1], z))]
    bm.faces.new(vs)
    if sub:
        bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=sub, use_grid_fill=True)
    return mesh_obj(name, bm, mat, c)


def instance(name, src_coll, loc, rot_z=0.0, scale=1.0, c=None):
    e = bpy.data.objects.new(name, None)
    e.instance_type = "COLLECTION"
    e.instance_collection = src_coll
    e.location = loc
    e.rotation_euler = (0, 0, rot_z)
    e.scale = (scale, scale, scale)
    (c or bpy.context.scene.collection).objects.link(e)
    return e


def join(objs, name):
    ctx = bpy.context
    with ctx.temp_override(active_object=objs[0], selected_editable_objects=objs, object=objs[0]):
        bpy.ops.object.join()
    objs[0].name = name
    return objs[0]


def text_obj(name, s, size, loc, rot, mat, c, font=None, extrude=0.05, align="CENTER"):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = s
    cu.size = size
    cu.extrude = extrude
    cu.align_x = align
    cu.align_y = "CENTER"
    if font:
        cu.font = font
    ob = bpy.data.objects.new(name, cu)
    ob.location = loc
    ob.rotation_euler = rot
    cu.materials.append(mat)
    c.objects.link(ob)
    return ob


def serif_font():
    for p in [r"C:\Windows\Fonts\georgiab.ttf", r"C:\Windows\Fonts\timesbd.ttf", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]:
        if os.path.exists(p):
            return bpy.data.fonts.load(p, check_existing=True)
    return None


def sans_font():
    for p in [r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\segoeuib.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p):
            return bpy.data.fonts.load(p, check_existing=True)
    return None


def boxes(name, specs, mat, c, bev=0.0):
    """Muitas caixas numa malha só. specs = [(mn, mx), ...]"""
    bm = bmesh.new()
    for mn, mx in specs:
        t = bmesh.ops.create_cube(bm, size=1.0)
        for v in t["verts"]:
            v.co = Vector([(mn[i] + mx[i]) / 2 + v.co[i] * (mx[i] - mn[i]) for i in range(3)])
    ob = mesh_obj(name, bm, mat, c)
    if bev:
        bevel(ob, bev, 2)
    return ob


def tube(name, pts, r, mat, c, res=6):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r
    cu.bevel_resolution = 2
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (*p, 1)
    ob = bpy.data.objects.new(name, cu)
    cu.materials.append(mat)
    c.objects.link(ob)
    return ob


# ---------- biblioteca: assets, catálogos e salvamento ----------
LIBDIR = os.path.join(ROOT, "biblioteca")
CATS_FILE = os.path.join(LIBDIR, "blender_assets.cats.txt")


def _catalog_id(path):
    """Devolve o UUID do catálogo (cria a linha no blender_assets.cats.txt se não existir)."""
    import uuid
    os.makedirs(LIBDIR, exist_ok=True)
    lines = open(CATS_FILE, encoding="utf-8").read().splitlines() if os.path.exists(CATS_FILE) else \
        ["# Catálogos da biblioteca Neste Mundo", "VERSION 1", ""]
    for l in lines:
        parts = l.split(":")
        if len(parts) >= 2 and parts[1] == path:
            return parts[0]
    cid = str(uuid.uuid5(uuid.NAMESPACE_URL, "neste-mundo/" + path))
    lines.append(f"{cid}:{path}:{path.replace('/', '-')}")
    open(CATS_FILE, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    return cid


def mark_asset(idb, catalog, desc="", tags=()):
    """Marca coleção/objeto/mundo como asset no catálogo (ex.: 'Props/Mobiliario', 'Personagens', 'Cenarios')."""
    idb.asset_mark()
    idb.asset_data.catalog_id = _catalog_id(catalog)
    idb.asset_data.description = desc
    for t in tags:
        idb.asset_data.tags.new(t, skip_if_exists=True)


def save_library(path):
    """Salva o arquivo atual em 'path' com caminhos relativos (abre no Windows e no Linux)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.context.preferences.filepaths.save_version = 0   # sem arquivos .blend1
    bpy.data.orphans_purge(do_recursive=True)
    bpy.ops.wm.save_as_mainfile(filepath=path)
    bpy.ops.file.make_paths_relative()
    bpy.ops.wm.save_as_mainfile(filepath=path)
    return path
