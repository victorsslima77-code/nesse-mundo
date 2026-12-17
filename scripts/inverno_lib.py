# Utilitários dos modelos de inverno (vila na neve, castelo, montanha, gigante). Use depois do lib.py e do mat_textura.py.
# Texturas fotográficas Poly Haven (CC0) reduzidas em tex/web/ (scripts/fetch_tex.py baixa os originais em tex/).
import bpy, bmesh, math, os, random
from mathutils import Vector, noise

TEXWEB = os.path.join(ROOT, "tex", "web")


def tex_path(nome):
    p = os.path.join(TEXWEB, nome)
    return p if os.path.exists(p) else os.path.join(ROOT, "tex", nome)


def mat_foto(name, tex, rough=0.8, tint=None, normal=1.0, spec=0.35):
    """Material fotográfico com cor + normal map (exporta para glTF). tex = prefixo Poly Haven (ex.: 'snow_02')."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = mat_tex(name, tex_path(f"{tex}_diff.jpg"), rough=rough, tint=tint, spec=spec)
    pn = tex_path(f"{tex}_nor.jpg")
    if os.path.exists(pn) and normal > 0:
        nt = m.node_tree
        t = nt.nodes.new("ShaderNodeTexImage")
        img = bpy.data.images.load(pn, check_existing=True)
        img.colorspace_settings.name = "Non-Color"
        img.pack()
        t.image = img
        nm = nt.nodes.new("ShaderNodeNormalMap")
        nm.inputs["Strength"].default_value = normal
        nt.links.new(t.outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], principled(m).inputs["Normal"])
    return m


def uv_caixa(ob, tam=10.0):
    """UV por projeção de caixa em coordenadas do mundo (textura em escala real em qualquer face)."""
    uv_mundo(ob, tam, "auto")


def mat_por_normal(ob, limiar=0.62, idx_topo=0, idx_lado=1):
    """Faces voltadas para cima recebem o material idx_topo (neve); as íngremes, idx_lado (rocha)."""
    for p in ob.data.polygons:
        n = ob.matrix_world.to_3x3() @ p.normal
        p.material_index = idx_topo if n.z > limiar else idx_lado


def ruido(v, esc=0.1, oit=4, seed=0.0):
    return noise.fractal(Vector((v.x * esc + seed, v.y * esc + seed * 0.7, v.z * esc - seed * 0.3)), 0.5, 2.0, oit)


def bola(name, loc, raio, mats, c, escala=(1, 1, 1), sub=4, amp=0.12, freq=1.6, seed=0.0, achatar_base=None):
    """Pedra/bola de neve orgânica: icosfera deformada por ruído fractal determinístico."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    for v in bm.verts:
        d = v.co.normalized()
        k = 1 + amp * ruido(d * 3.0, freq, 4, seed)
        v.co = Vector((d.x * escala[0], d.y * escala[1], d.z * escala[2])) * raio * k
        if achatar_base is not None and v.co.z < achatar_base * raio:
            v.co.z = achatar_base * raio + (v.co.z - achatar_base * raio) * 0.15
        v.co += Vector(loc)
    ob = mesh_obj(name, bm, mats, c, smooth=True)
    return ob


def tampa_neve(name, mn, mx, esp, mat, c, sobra=0.25, bev=None):
    """Camada de neve arredondada sobre uma superfície plana (borda que sobra para fora)."""
    o = box(name, (mn[0] - sobra, mn[1] - sobra, mn[2]), (mx[0] + sobra, mx[1] + sobra, mn[2] + esp), mat, c,
            bev=bev if bev is not None else min(esp * 0.45, 0.6), seg=4)
    return o


def pingentes(name, x0, x1, y, z, mat, c, n=10, comp=(0.4, 1.4), raio=0.12, seed=1, eixo="x"):
    """Fileira de pingentes de gelo (cones) pendurados de z para baixo."""
    rnd = random.Random(seed)
    bm = bmesh.new()
    for i in range(n):
        t = (i + 0.5) / n + rnd.uniform(-0.3, 0.3) / n
        L = rnd.uniform(*comp); r = raio * rnd.uniform(0.6, 1.2)
        cx = x0 + (x1 - x0) * t
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=0.0, radius2=r, depth=L)
        for v in g["verts"]:
            v.co.z += z - L / 2
            if eixo == "x":
                v.co.x += cx; v.co.y += y
            else:
                v.co.y += cx; v.co.x += y
    return mesh_obj(name, bm, mat, c, smooth=False)


def telhado_duas_aguas(name, x0, x1, y0, y1, z, alt, beiral, mat, c, esp=0.35):
    """Telhado de duas águas com cumeeira ao longo de X (inclinações para -Y e +Y)."""
    ym = (y0 + y1) / 2
    pts = [(y0 - beiral, z - beiral * alt / ((y1 - y0) / 2)), (ym, z + alt), (y1 + beiral, z - beiral * alt / ((y1 - y0) / 2)),
           (y1 + beiral, z - beiral * alt / ((y1 - y0) / 2) + esp), (ym, z + alt + esp), (y0 - beiral, z - beiral * alt / ((y1 - y0) / 2) + esp)]
    return poly_prism(name, pts, x0 - beiral, x1 + beiral, mat, c, axis="X")
