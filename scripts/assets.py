exec(open(LIB, encoding="utf-8").read())
SRC = hidden_coll("SRC")

M_FOLHA = mat_flat("folhagem", (0.10, 0.40, 0.04), rough=0.7, noise=0.3, noise_scale=0.35, spec=0.35)
M_FOLHA2 = mat_flat("folhagem2", (0.13, 0.46, 0.05), rough=0.7, noise=0.3, noise_scale=0.35, spec=0.35)
M_ARBUSTO = mat_flat("arbusto", (0.11, 0.33, 0.07), rough=0.8, noise=0.2, noise_scale=0.5, spec=0.3)
M_TRONCO = mat_pbr("tronco", "bark_brown_01", tile=3, val=0.9, bump=0.5)
M_FERRO = mat_flat("ferro_preto", (0.025, 0.025, 0.028), rough=0.35, metal=0.6)
M_GLOBO = mat_flat("globo_luz", (0.95, 0.93, 0.88), rough=0.3, emit=(1, 0.9, 0.7), emit_str=0.6)
M_MAD = mat_pbr("madeira_banco", "plank_flooring", tile=4, tint=(0.75, 0.5, 0.3), tint_fac=0.6, bump=0.3)


def _folhas_bump(m):
    nt = m.node_tree
    if nt.nodes.get("vor"):
        return
    N, Lk = nt.nodes, nt.links
    b = principled(m)
    tc = N.new("ShaderNodeTexCoord")
    vo = N.new("ShaderNodeTexVoronoi"); vo.name = "vor"
    vo.inputs["Scale"].default_value = 2.2
    Lk.new(tc.outputs["Object"], vo.inputs["Vector"])
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.35
    Lk.new(vo.outputs["Distance"], bp.inputs["Height"])
    Lk.new(bp.outputs[0], b.inputs["Normal"])
    # topo mais claro (luz do céu)
for m in (M_FOLHA, M_FOLHA2, M_ARBUSTO):
    _folhas_bump(m)



from mathutils import noise as _nz


def blob_mesh(name, parts, mat, c, amp=0.9, freq=0.35, zsq=0.88, sub=3):
    """Várias esferas deformadas por ruído numa malha só (copas, arbustos)."""
    bm = bmesh.new()
    tmpme = bpy.data.meshes.new("_tmp")
    for (x, y, z, r) in parts:
        t = bmesh.new()
        bmesh.ops.create_icosphere(t, subdivisions=sub, radius=r)
        for v in t.verts:
            p = Vector((v.co.x + x, v.co.y + y, v.co.z * zsq + z))
            n = v.co.normalized()
            p += n * _nz.noise(p * freq) * amp
            v.co = p
        t.to_mesh(tmpme); t.free()
        bm.from_mesh(tmpme)
    bpy.data.meshes.remove(tmpme)
    return mesh_obj(name, bm, mat, c, smooth=True)


# árvores e arbusto detalhados (scripts/arvores_lib.py): arvore_a..d, arbusto e arvore_a..d_longe (leves, para fundos)
exec(open(os.path.join(ROOT, "scripts", "arvores_lib.py"), encoding="utf-8").read())
PLANTAS_NOVAS = todas(lambda n: coll(n, SRC), M_TRONCO)
TREES = PLANTAS_NOVAS[:4]


def make_lamp():
    c = coll("poste", SRC)
    for ob in list(c.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    cyl("poste_base", 0, 0, 0, 1.4, 0.7, 0.45, M_FERRO, c, seg=16)
    cyl("poste_haste", 0, 0, 1.4, 13.2, 0.25, 0.2, M_FERRO, c, seg=12)
    cyl("poste_anel", 0, 0, 13.0, 13.6, 0.55, 0.5, M_FERRO, c, seg=16)
    sphere("poste_globo", (0, 0, 14.6), 1.15, M_GLOBO, c, sub=3)
    cyl("poste_topo", 0, 0, 15.6, 16.0, 0.35, 0.15, M_FERRO, c, seg=12)
    return c


def make_bench():
    c = coll("banco", SRC)
    for ob in list(c.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    for k in range(3):
        box(f"assento{k}", (-3.2, -0.9 + k * 0.62, 1.9), (3.2, -0.42 + k * 0.62, 2.15), M_MAD, c, bev=0.05)
    for k in range(2):
        box(f"encosto{k}", (-3.2, 0.95, 2.6 + k * 0.7), (3.2, 1.15, 3.1 + k * 0.7), M_MAD, c, bev=0.05)
    for sx in (-2.8, 2.8):
        box(f"pe{sx}", (sx - 0.12, -0.9, 0), (sx + 0.12, -0.6, 1.9), M_FERRO, c)
        box(f"pe2{sx}", (sx - 0.12, 0.7, 0), (sx + 0.12, 1.0, 4.0), M_FERRO, c)
        box(f"br{sx}", (sx - 0.12, -1.0, 2.7), (sx + 0.12, 0.9, 2.85), M_FERRO, c)
    return c


LAMP = make_lamp()
BUSH = bpy.data.collections["arbusto"]
BENCH = make_bench()
result = {"trees": [t.name for t in TREES]}
