# Cabeçalho comum de "A cidade nas costas da tartaruga". exec no início de cada script, depois de NOME/NOME_COLECAO.
# Traz _ceu.py (que traz _jogo/_cab: bloco, mat_foto, empty, camera, fim, da_escola, colocar, escada_corda, tex_paleta)
# e a forma analítica do casco (dome_z), usada pela tartaruga e pela cidade (as duas têm a mesma origem).
import os, math, random
import numpy as np
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ceu.py"), encoding="utf-8").read())
from mathutils import Matrix
TEXTG = os.path.join(ROOT, "biblioteca", "texturas", "tartaruga")
os.makedirs(TEXTG, exist_ok=True)
TEXCEU = TEXTG   # png()/tex_paleta()/mat_paleta() do _ceu passam a gravar aqui

# Casco: elipse A x B (x: lados, y: frente -Y / trás +Y), topo z = ZTOP, água em z = 0.
A, B, ZTOP = 200.0, 250.0, 75.0


def zr(a):
    """Altura da borda do casco no ângulo a (a frente, sobre o pescoço, é mais alta)."""
    return 4.0 + 26.0 * max(0.0, -math.sin(a)) ** 4


def polar(x, y):
    u, v = x / A, y / B
    return math.hypot(u, v), math.atan2(v, u)


def dome_z(x, y):
    t, a = polar(x, y)
    r = zr(a)
    return r + (ZTOP - r) * max(0.0, 1 - t * t) ** 0.55 if t <= 1 else r - 280 * (t - 1)


def pt(t, a, dz=0.0):
    x, y = A * t * math.cos(a), B * t * math.sin(a)
    return (x, y, dome_z(x, y) + dz)


def para_fora(x, y):
    """Ângulo (rz) que vira a frente (-Y local) de um objeto para fora do casco, morro abaixo."""
    return math.atan2(y / B ** 2, x / A ** 2) + math.pi / 2


def tex_escamas(nome, base, borda, tam=512, n=170, seed=1, var=0.05):
    """Textura de escamas (Voronoi sem emenda) + normal map. Grava biblioteca/texturas/tartaruga/<nome>_cor/_nor.png."""
    pc, pn = os.path.join(TEXTG, nome + "_cor.png"), os.path.join(TEXTG, nome + "_nor.png")
    if os.path.exists(pc) and os.path.exists(pn):
        return pc, pn
    rng = np.random.default_rng(seed)
    P = rng.random((n, 2)).astype(np.float32)
    off = np.array([(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)], np.float32)
    Q = (P[None] + off[:, None]).reshape(-1, 2)
    ids = np.tile(np.arange(n), 9)
    g = (np.arange(tam, dtype=np.float32) + 0.5) / tam
    F1 = np.empty((tam, tam), np.float32); F2 = np.empty_like(F1); ID = np.empty((tam, tam), np.int64)
    for r0 in range(0, tam, 16):
        yy, xx = np.meshgrid(g[r0:r0 + 16], g, indexing="ij")
        px = np.stack([xx.ravel(), yy.ravel()], 1)
        d = ((px[:, None, :] - Q[None]) ** 2).sum(-1)
        i2 = np.argpartition(d, 1, axis=1)[:, :2]
        d2 = np.take_along_axis(d, i2, 1); o = np.argsort(d2, 1)
        d2 = np.take_along_axis(d2, o, 1); i2 = np.take_along_axis(i2, o, 1)
        F1[r0:r0 + 16] = np.sqrt(d2[:, 0]).reshape(-1, tam); F2[r0:r0 + 16] = np.sqrt(d2[:, 1]).reshape(-1, tam)
        ID[r0:r0 + 16] = ids[i2[:, 0]].reshape(-1, tam)
    e = F2 - F1
    edge = np.clip(e / 0.010, 0, 1)[..., None]
    col = np.array(base, np.float32) * (1 + rng.normal(0, var, n).astype(np.float32))[ID][..., None]   # só o brilho varia
    col *= (0.8 + 0.2 * np.clip(e / 0.05, 0, 1))[..., None]
    col = np.array(borda, np.float32) * (1 - edge) + col * edge
    png(nome + "_cor", (np.clip(col, 0, 1) * 255).astype(np.uint8))
    h = np.sqrt(np.clip(e / 0.04, 0, 1))
    gx = np.roll(h, -1, 1) - np.roll(h, 1, 1); gy = np.roll(h, -1, 0) - np.roll(h, 1, 0)
    nx, ny, nz = -gx * 3.0, gy * 3.0, np.ones_like(h)
    ln = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
    png(nome + "_nor", ((np.stack([nx / ln, ny / ln, nz / ln], -1) * 0.5 + 0.5) * 255).astype(np.uint8))
    return pc, pn


def mat_cor_nor(name, pc, pn, rough=0.7, normal=1.0, spec=0.35):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = mat_tex(name, pc, rough=rough, spec=spec)
    nt = m.node_tree; t = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(pn, check_existing=True); img.colorspace_settings.name = "Non-Color"; img.pack(); t.image = img
    nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = normal
    nt.links.new(t.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs["Normal"], principled(m).inputs["Normal"])
    return m


class Acc:
    """Junta muitas caixas/prismas (em qualquer transformação) numa malha por chave."""
    def __init__(s):
        s.v = {}

    def _add(s, key, vs, fs):
        V, F = s.v.setdefault(key, ([], []))
        o = len(V); V.extend(vs); F.extend(tuple(o + i for i in f) for f in fs)

    def box(s, key, mn, mx, M=None):
        vs = [Vector((x, y, z)) for x in (mn[0], mx[0]) for y in (mn[1], mx[1]) for z in (mn[2], mx[2])]
        if M is not None:
            vs = [M @ v for v in vs]
        s._add(key, vs, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])

    def prism(s, key, pyz, x0, x1, M=None):
        n = len(pyz)
        vs = [Vector((x0, y, z)) for y, z in pyz] + [Vector((x1, y, z)) for y, z in pyz]
        if M is not None:
            vs = [M @ v for v in vs]
        s._add(key, vs, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])

    def build(s, key, name, mats, tam=8.0, bev=0.0, c=None):
        if key not in s.v:
            return None
        V, F = s.v.pop(key)
        bm = bmesh.new(); bv = [bm.verts.new(v) for v in V]
        for f in F:
            bm.faces.new([bv[i] for i in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        ob = mesh_obj(name, bm, mats, c or C)
        uv_caixa(ob, tam)
        if bev:
            bevel(ob, bev, 2)
        return ob


def curvas_para_malha():
    """Converte os tubos (curvas) da coleção em malha antes de salvar (o GLB leva só malhas)."""
    cs = [o for o in C.all_objects if o.type == "CURVE"]
    if not cs:
        return
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in cs:
        o.select_set(True)
    with bpy.context.temp_override(active_object=cs[0], selected_editable_objects=cs, selected_objects=cs, object=cs[0]):
        bpy.ops.object.convert(target="MESH")


def uv_faltando(tam=6.0):
    """Dá UV de caixa (escala real) às malhas da coleção que ainda não têm UV (blocos com textura fotográfica)."""
    for o in C.all_objects:
        if o.type == "MESH" and not o.data.uv_layers:
            uv_caixa(o, tam)
