"""PÃO QUEIMADO ("O dia que se repete"): assadeira do padeiro com 6 pães franceses carbonizados. Origem no centro da base,
frente -Y; alças em x ±1,62 (mãos do avatar). Peças: `assadeira`, `pao_0`..`pao_5` (origem própria, soltos da assadeira).
Pão normal: clareie `pq_casca` (0.62, 0.33, 0.1) e `pq_pestana` (0.85, 0.6, 0.28). Brasa nas rachaduras: material `pq_brasa`
(emissivo 0,7; apague com 0). Fumaça: partículas no three.js."""
import os
NOME, NOME_COLECAO = "pao_queimado", "PROP_PAO_QUEIMADO"
_D = os.path.dirname(os.path.abspath(__file__))
_M = _D if os.path.exists(os.path.join(_D, "_cab.py")) else os.path.join(os.path.dirname(_D), "modelos")
exec(open(os.path.join(_M, "_cab.py"), encoding="utf-8").read())
if "--saida" not in sys.argv and os.path.basename(_D) == "rascunho":
    SAIDA = os.path.join(ROOT, "biblioteca", NOME + ".blend")

from mathutils import noise, Matrix


def vazio(nome, loc=(0, 0, 0), pai=None):
    e = bpy.data.objects.new(nome, None); e.empty_display_size = 0.2; C.objects.link(e); e.parent = pai
    e.location = Vector(loc) - (pai.matrix_world.translation if pai else Vector()); bpy.context.view_layer.update(); return e


def malha(objs, nome, pai):
    """Aplica modificadores/curvas, junta tudo numa malha e prende ao vazio mantendo a posição no mundo."""
    dg = bpy.context.evaluated_depsgraph_get(); novos = []
    for o in objs:
        bpy.context.view_layer.update()
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
        me.transform(o.matrix_world); n = bpy.data.objects.new("t", me); C.objects.link(n); novos.append(n)
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)
    o = join(novos, nome) if len(novos) > 1 else novos[0]
    o.name = nome
    if pai:
        p = pai.matrix_world.translation.copy(); o.data.transform(__import__("mathutils").Matrix.Translation(-p)); o.parent = pai
    return o


M_FERRO = mat_flat("pq_assadeira", (0.16, 0.165, 0.175), rough=0.45, metal=0.6)
M_CASCA = mat_flat("pq_casca", (0.022, 0.016, 0.013), rough=0.85)
M_PEST = mat_flat("pq_pestana", (0.085, 0.04, 0.018), rough=0.85)
M_BRASA = mat_flat("pq_brasa", (0.5, 0.09, 0.01), rough=0.7, emit=(1.0, 0.12, 0.01), emit_str=0.7)
R = vazio("pao_queimado")
W, L, H = 1.45, 0.98, 0.26
t = [bloco("f", (-W, -L, 0), (W, L, 0.07), M_FERRO, 0.03)]
for s in (1, -1):
    t.append(bloco("l", (min(s * W, s * (W - 0.08)), -L, 0), (max(s * W, s * (W - 0.08)), L, H), M_FERRO, 0.03))
    t.append(bloco("c", (-W, min(s * L, s * (L - 0.08)), 0), (W, max(s * L, s * (L - 0.08)), H), M_FERRO, 0.03))
    t.append(tube("a", [(s * (W - 0.02), -0.42, H - 0.05), (s * (W + 0.2), -0.36, H), (s * (W + 0.2), 0.36, H), (s * (W - 0.02), 0.42, H - 0.05)], 0.055, M_FERRO, C))
malha(t, "assadeira", R)


def pao(i, x, y, rz):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1.0)
    for v in bm.verts:
        c = v.co.copy(); n = noise.noise(c * 2.2 + Vector((i * 7.1, 0, 0))); f = noise.noise(c * 7 + Vector((0, i * 3.3, 0)))
        r = 1 + 0.07 * n + 0.035 * f
        x1, y1, z1 = c.x * 0.37 * r, c.y * 0.64 * r, c.z * 0.31 * r
        if c.z > 0:   # talho no alto
            k = math.exp(-((c.x - 0.25 * c.y) / 0.2) ** 2) * max(0, 1 - (c.y / 0.82) ** 4); z1 -= 0.10 * k
        v.co = (x1, y1, max(z1, -0.2))
    o = mesh_obj("c", bm, M_CASCA, C, smooth=True)
    b2 = bmesh.new(); bmesh.ops.create_icosphere(b2, subdivisions=4, radius=1.0)
    for v in b2.verts:
        c = v.co; n = 1 + 0.12 * noise.noise(c * 5 + Vector((i, i, 0)))
        v.co = ((c.x * 0.1 * n + 0.25 * 0.37 * c.y * 0.75), c.y * 0.47 * n, 0.2 + c.z * 0.075 * n)
    p = mesh_obj("p", b2, M_PEST, C, smooth=True); ps = [o, p]
    for k in range(3):   # rachaduras em brasa
        a = -0.35 + 0.33 * k + 0.05 * i % 0.1; s = 1 if (i + k) % 2 else -1
        pts = []
        for q in range(6):
            u = 0.55 + q * 0.13; xx = s * 0.375 * math.sin(u) * math.sqrt(max(0, 1 - (a / 0.64) ** 2)); zz = 0.315 * math.cos(u) * math.sqrt(max(0, 1 - (a / 0.64) ** 2))
            pts.append((xx, a + 0.03 * math.sin(q * 1.3 + i), zz))
        ps.append(tube("r", pts, 0.009, M_BRASA, C))
    for q in ps: q.rotation_euler = (0, 0, rz); q.location = (x, y, 0.27)
    e = vazio("tmp", (x, y, 0.27), R); ob = malha(ps, f"pao_{i}", e)
    ob.parent = R; ob.location = e.location; bpy.data.objects.remove(e)


for i in range(6):
    pao(i, -0.92 + 0.92 * (i % 3), -0.46 + 0.9 * (i // 3) if False else (-0.44 if i < 3 else 0.46), (0.5 if i % 2 else -0.35) + 1.2)
fim("Props/Personagem", "Assadeira com 6 pães franceses carbonizados, rachaduras em brasa.", ("pao", "padaria", "queimado"))
