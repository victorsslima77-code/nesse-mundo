"""BALDE FURADO (prop reutilizavel): balde metalico gasto com alca articulada e furos laterais.
Origem no centro da base (z=0). Altura 1,45, raio 0,55..0,72.
Uso: blender -b --factory-startup --python scripts/modelos/balde_furado.py"""
import os, math
NOME, NOME_COLECAO = "balde_furado", "PROP_BALDE_FURADO"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())

M_METAL = mat_flat("bf_metal", (0.46, 0.50, 0.54), rough=0.52, metal=0.55)
M_FERRUGEM = mat_flat("bf_ferrugem", (0.34, 0.19, 0.12), rough=0.78, metal=0.25)
M_FURO = mat_flat("bf_furo", (0.04, 0.05, 0.06), rough=0.9)
M_ALCA = mat_flat("bf_alca", (0.28, 0.30, 0.33), rough=0.45, metal=0.65)
M_PUNHO = mat_flat("bf_punho", (0.36, 0.22, 0.12), rough=0.72)
M_AGUA = mat_flat("bf_agua", (0.16, 0.58, 0.85), rough=0.14)

# Corpo conico oco (parede fina com espessura real)
def balde_corpo():
    bm = bmesh.new()
    n = 36
    r0, r1, h, esp = 0.54, 0.72, 1.38, 0.055
    ext0, ext1, int0, int1 = [], [], [], []
    for i in range(n):
        a = math.tau * i / n
        # leve amassado deterministico num lado
        dent = 1.0 - 0.06 * math.exp(-((a - 1.2) ** 2) / 0.18)
        ca, sa = math.cos(a), math.sin(a)
        ext0.append(bm.verts.new((r0 * ca, r0 * sa, 0.0)))
        ext1.append(bm.verts.new((r1 * dent * ca, r1 * dent * sa, h)))
        int0.append(bm.verts.new(((r0 - esp) * ca, (r0 - esp) * sa, 0.06)))
        int1.append(bm.verts.new(((r1 * dent - esp) * ca, (r1 * dent - esp) * sa, h)))
    bm.faces.new(ext0[::-1])
    bm.faces.new(int0)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((ext0[i], ext0[j], ext1[j], ext1[i]))
        bm.faces.new((int1[i], int1[j], int0[j], int0[i]))
        bm.faces.new((ext1[i], ext1[j], int1[j], int1[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj("bf_corpo", bm, M_METAL, C, smooth=True)


def anel(name, r, z, raio_tubo, mat, n=36, seg=10):
    bm = bmesh.new()
    rings = []
    for i in range(n):
        a = math.tau * i / n
        ca, sa = math.cos(a), math.sin(a)
        ring = []
        for k in range(seg):
            b = math.tau * k / seg
            rr = r + raio_tubo * math.cos(b)
            zz = z + raio_tubo * math.sin(b)
            ring.append(bm.verts.new((rr * ca, rr * sa, zz)))
        rings.append(ring)
    for i in range(n):
        j = (i + 1) % n
        for k in range(seg):
            l = (k + 1) % seg
            bm.faces.new((rings[i][k], rings[j][k], rings[j][l], rings[i][l]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat, C, smooth=True)


balde_corpo()
anel("bf_borda_topo", 0.72, 1.38, 0.045, M_METAL)
anel("bf_aro_baixo", 0.59, 0.36, 0.025, M_FERRUGEM)
anel("bf_aro_meio", 0.65, 0.88, 0.025, M_FERRUGEM)

# Orelhas da alca em x = +-0.74
for s in (-1, 1):
    bloco(f"bf_orelha_{s}", (s * 0.70 - 0.06, -0.08, 1.24), (s * 0.70 + 0.06, 0.08, 1.46), M_ALCA, 0.02)

# Alca em arco semicircular para cima (de x=-0.74 a +0.74, subindo ate z=2.15)
bm = bmesh.new()
steps, seg = 24, 8
rings = []
for i in range(steps + 1):
    t = math.pi * i / steps
    cx = 0.75 * math.cos(t)
    cz = 1.36 + 0.78 * math.sin(t)
    tx, tz = -0.75 * math.sin(t), 0.78 * math.cos(t)
    ln = math.hypot(tx, tz)
    nx, nz = -tz / ln, tx / ln
    rt = 0.032
    ring = []
    for k in range(seg):
        b = math.tau * k / seg
        x = cx + rt * math.cos(b) * nx
        y = rt * math.sin(b)
        z = cz + rt * math.cos(b) * nz
        ring.append(bm.verts.new((x, y, z)))
    rings.append(ring)
for i in range(steps):
    for k in range(seg):
        l = (k + 1) % seg
        bm.faces.new((rings[i][k], rings[i + 1][k], rings[i + 1][l], rings[i][l]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
mesh_obj("bf_alca", bm, M_ALCA, C, smooth=True)
rodar(cyl("bf_punho", 0, 0, -0.22, 0.22, 0.075, mat=M_PUNHO, c=C, seg=14), ry=math.pi / 2, loc=(0, 0, 2.14))

# 3 furos bem visiveis na lateral (com aro enferrujado + disco escuro fundo)
for idx, (ang, zf, rf) in enumerate(((-0.55, 0.42, 0.095), (-1.45, 0.28, 0.08), (0.35, 0.56, 0.075))):
    r_at = 0.54 + (0.72 - 0.54) * (zf / 1.38)
    px, py = r_at * math.cos(ang), r_at * math.sin(ang)
    ar = cyl(f"bf_furo_aro_{idx}", 0, 0, -0.03, 0.04, rf * 1.45, mat=M_FERRUGEM, c=C, seg=16)
    fu = cyl(f"bf_furo_{idx}", 0, 0, -0.02, 0.055, rf, mat=M_FURO, c=C, seg=16)
    for o in (ar, fu):
        o.location = (px, py, zf)
        o.rotation_euler = (0, math.pi / 2, ang)

# Agua baixa dentro do balde
cyl("bf_agua", 0, 0, 0.08, 0.42, 0.48, mat=M_AGUA, c=C, seg=28)

fim("Props/Personagem", "Balde metalico furado e amassado com alca e agua no fundo.", ("prop", "balde", "agua", "furado"))
