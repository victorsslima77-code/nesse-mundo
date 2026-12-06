"""GUARDA-CHUVA ABERTO (prop reutilizavel): cabo curvo em J, haste metalica e copa octogonal
com material `gc_copa` trocavel no three.js. Origem na empunhadura (z=0), sobe ate z=3,15.
Uso: blender -b --factory-startup --python scripts/modelos/guarda_chuva.py"""
import os, math
NOME, NOME_COLECAO = "guarda_chuva", "PROP_GUARDA_CHUVA"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())

M_COPA = mat_flat("gc_copa", (0.16, 0.46, 0.84), rough=0.52)
M_BORDA = mat_flat("gc_borda", (0.10, 0.28, 0.58), rough=0.58)
M_HASTE = mat_flat("gc_haste", (0.24, 0.26, 0.29), rough=0.40, metal=0.7)
M_CABO = mat_flat("gc_cabo", (0.28, 0.16, 0.09), rough=0.58)

# Haste central (da empunhadura z=0 ate ponteira z=3.25)
cyl("gc_haste", 0, 0, -0.20, 3.25, 0.055, mat=M_HASTE, c=C, seg=14)
cyl("gc_ponteira", 0, 0, 3.05, 3.32, 0.075, mat=M_CABO, c=C, seg=14)

# Cabo curvo em J abaixo de z=-0.20
bm = bmesh.new()
steps, seg = 16, 10
rings = []
for i in range(steps + 1):
    a = math.pi * i / steps
    cx = 0.24 - 0.24 * math.cos(a)
    cz = -0.20 - 0.26 * math.sin(a)
    tx, tz = 0.24 * math.sin(a), -0.26 * math.cos(a)
    ln = math.hypot(tx, tz)
    nx, nz = -tz / ln, tx / ln
    rt = 0.085
    ring = []
    for k in range(seg):
        b = math.tau * k / seg
        ring.append(bm.verts.new((cx + rt * math.cos(b) * nx, rt * math.sin(b), cz + rt * math.cos(b) * nz)))
    rings.append(ring)
for i in range(steps):
    for k in range(seg):
        l = (k + 1) % seg
        bm.faces.new((rings[i][k], rings[i + 1][k], rings[i + 1][l], rings[i][l]))
bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
mesh_obj("gc_cabo", bm, M_CABO, C, smooth=True)

# Copa octogonal curvada (dupla face com espessura real para nao ficar invisivel por baixo)
bm = bmesh.new()
n_gomos = 8
n_anel = 5
# Perfil radial (r, z)
perfil = [(0.06, 3.06), (0.55, 2.98), (1.15, 2.82), (1.72, 2.54), (2.15, 2.16)]
esp = 0.045
top_rings, bot_rings = [], []
for r, z in perfil:
    tr, br = [], []
    for i in range(n_gomos * 2):
        a = math.tau * i / (n_gomos * 2)
        # leve ondulacao de gomo entre varetas
        scallop = 1.0 if i % 2 == 0 else 0.94
        z_dip = 0.0 if i % 2 == 0 else 0.05 * (r / 2.15)
        tr.append(bm.verts.new((r * scallop * math.cos(a), r * scallop * math.sin(a), z + z_dip)))
        br.append(bm.verts.new((r * scallop * math.cos(a), r * scallop * math.sin(a), z + z_dip - esp)))
    top_rings.append(tr); bot_rings.append(br)

m = n_gomos * 2
for p in range(n_anel - 1):
    for i in range(m):
        j = (i + 1) % m
        bm.faces.new((top_rings[p][i], top_rings[p + 1][i], top_rings[p + 1][j], top_rings[p][j]))
        bm.faces.new((bot_rings[p][j], bot_rings[p + 1][j], bot_rings[p + 1][i], bot_rings[p][i]))
# Borda externa fechada
for i in range(m):
    j = (i + 1) % m
    bm.faces.new((top_rings[-1][i], bot_rings[-1][i], bot_rings[-1][j], top_rings[-1][j]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
mesh_obj("gc_copa", bm, M_COPA, C, smooth=False)

# Varetas internas
for i in range(n_gomos):
    a = math.tau * i / n_gomos
    vx, vy = 2.12 * math.cos(a), 2.12 * math.sin(a)
    bm = bmesh.new()
    v0 = bm.verts.new((0, 0, 2.30))
    v1 = bm.verts.new((vx * 0.55, vy * 0.55, 2.75))
    v2 = bm.verts.new((vx, vy, 2.14))
    bm.free()
    # usar cilindro inclinado
    p0 = Vector((0, 0, 2.38))
    p1 = Vector((vx * 0.85, vy * 0.85, 2.42))
    d = p1 - p0
    ob = cyl(f"gc_vareta_{i}", 0, 0, 0, d.length, 0.022, mat=M_HASTE, c=C, seg=6)
    ob.location = p0
    ob.rotation_euler = d.to_track_quat("Z", "Y").to_euler()

fim("Props/Personagem", "Guarda-chuva aberto estilizado com cabo curvo e copa recolorivel (gc_copa).", ("prop", "guarda-chuva", "chuva"))
