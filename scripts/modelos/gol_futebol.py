"""GOL DE FUTEBOL ("O dia que se repete"): trave, rede e bola. A boca do gol fica no plano y = 0, aberta para -Y (de onde vem o
chute); rede para +Y. Vão x ±9, altura 7,2, fundo 4,6 no chão e 1,8 no alto. Peças: `gol_trave`, `gol_rede` (origem no centro do gol;
para o balanço do gol, desloque em +Y os vértices perto da bola), `bola` (origem no centro, raio 0,5; em repouso no chão em (0, -6)).
Sólidos: postes em x ±9 e travessão em z 7,2."""
import os
NOME, NOME_COLECAO = "gol_futebol", "PROP_GOL_FUTEBOL"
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


M_TRAVE = mat_flat("gf_trave", (0.8, 0.8, 0.78), rough=0.4)
M_FERRO = mat_flat("gf_ferro", (0.35, 0.37, 0.4), rough=0.45, metal=0.5)
M_REDE = mat_flat("gf_rede", (0.78, 0.78, 0.76), rough=0.8)
M_BOLA = mat_flat("gf_bola_branca", (0.8, 0.8, 0.78), rough=0.42)
M_PENTA = mat_flat("gf_bola_preta", (0.015, 0.015, 0.018), rough=0.42)
M_COST = mat_flat("gf_bola_costura", (0.2, 0.2, 0.2), rough=0.7)
W, A, F0, F1, r = 9.0, 7.2, 4.6, 1.8, 0.2
R = vazio("gol")
t = [cyl("p", s * W, 0, 0, A, r, mat=M_TRAVE, c=C, seg=32) for s in (1, -1)]
v = cyl("v", 0, 0, -W, W, r, mat=M_TRAVE, c=C, seg=32); v.rotation_euler = (0, math.pi / 2, 0); v.location = (0, 0, A); t.append(v)
for s in (1, -1):
    t.append(sphere("q", (s * W, 0, A), r, M_TRAVE, C, 4))
    t.append(tube("f", [(s * W, 0, A), (s * W, F1, A), (s * W, F0, 0.08), (s * W, 0, 0.08)], 0.08, M_FERRO, C))
t += [tube("g", [(-W, F0, 0.08), (W, F0, 0.08)], 0.08, M_FERRO, C), tube("h", [(-W, F1, A), (W, F1, A)], 0.05, M_FERRO, C)]
malha(t, "gol_trave", R)
bm = bmesh.new(); e = 0.028


def fio(pts):
    an = []
    for i, p in enumerate(pts):
        d = (Vector(pts[min(i + 1, len(pts) - 1)]) - Vector(pts[max(i - 1, 0)])).normalized(); a = d.orthogonal().normalized(); b = d.cross(a)
        an.append([bm.verts.new(Vector(p) + (a * math.cos(q) + b * math.sin(q)) * e) for q in (0, 2.0944, 4.1888)])
    for A_, B_ in zip(an, an[1:]):
        for k in range(3): bm.faces.new((A_[k], A_[(k + 1) % 3], B_[(k + 1) % 3], B_[k]))


def perfil(u):   # u 0..1: do travessão, pelo teto, até o chão atrás
    c1, c2 = F1, math.hypot(F0 - F1, A); d = u * (c1 + c2)
    return (d, A) if d <= c1 else (F1 + (F0 - F1) * (d - c1) / c2, A * (1 - (d - c1) / c2))


def no(x, u):    # barriga leve da rede
    y, z = perfil(u); b = math.sin(math.pi * u) * math.cos(math.pi * x / (2 * W)) ; return (x, y + 0.22 * b, max(0.05, z - 0.28 * b * (1 - u)))


NX, NU = 30, 16
for i in range(NX + 1): fio([no(-W + 2 * W * i / NX, k / NU) for k in range(NU + 1)])
for k in range(NU + 1): fio([no(-W + 2 * W * i / NX, k / NU) for i in range(NX + 1)])
for s in (1, -1):   # laterais
    for k in range(13):
        z = 0.05 + (A - 0.05) * k / 12; yf = F0 + (F1 - F0) * z / A; fio([(s * W, yf * q / 6, z) for q in range(7)])
    for k in range(1, 8):
        y = F0 * k / 8; zt = A if y <= F1 else A * (F0 - y) / (F0 - F1); fio([(s * W, y, 0.05 + (zt - 0.05) * q / 8) for q in range(9)])
mesh_obj("gol_rede", bm, M_REDE, C).parent = R
# bola: icosaedro truncado (12 pentágonos pretos, 20 hexágonos brancos)
bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
V = [x.co.copy() for x in bm.verts]; E_ = [(a.verts[0].index, a.verts[1].index) for a in bm.edges]; T = [[x.index for x in f.verts] for f in bm.faces]; bm.free()
bm = bmesh.new(); P = {}
for a, b in E_:
    for i, j in ((a, b), (b, a)): P[(i, j)] = bm.verts.new(V[i].lerp(V[j], 1 / 3))
for i, c in enumerate(V):
    viz = [k for k in P if k[0] == i]; ax = c.normalized(); u = ax.orthogonal().normalized(); w = ax.cross(u)
    viz.sort(key=lambda k: math.atan2(P[k].co.dot(w), P[k].co.dot(u))); f = bm.faces.new([P[k] for k in viz]); f.material_index = 1
for a, b, c in T: bm.faces.new([P[(a, b)], P[(b, a)], P[(b, c)], P[(c, b)], P[(c, a)], P[(a, c)]])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
an = bmesh.ops.inset_individual(bm, faces=list(bm.faces), thickness=0.016)["faces"]
for f in an: f.material_index = 2
grandes = [f for f in bm.faces if len(f.verts) > 4]; bmesh.ops.poke(bm, faces=grandes)
bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=4, use_grid_fill=True)
costura = {x for f in bm.faces if f.material_index == 2 for x in f.verts}
for x in bm.verts: x.co = x.co.normalized() * (0.492 if x in costura else 0.5)
o = mesh_obj("bola", bm, [M_BOLA, M_PENTA, M_COST], C, loc=(0, -6, 0.5), smooth=True)
fim("Props/Jogo", "Gol de futebol com rede (18 × 7,2) e bola de gomos.", ("gol", "futebol", "bola", "trave"))
