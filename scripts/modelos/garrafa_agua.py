"""GARRAFA DE AGUA E OURO (prop reutilizavel): garrafa de agua brilhante na origem +
barra e pilha de moedas de ouro ao lado (para quiosque de venda de agua / cenas de troca).
Uso: blender -b --factory-startup --python scripts/modelos/garrafa_agua.py"""
import os, math
NOME, NOME_COLECAO = "garrafa_agua", "PROP_GARRAFA_AGUA"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())

M_VIDRO = mat_flat("ga_vidro", (0.55, 0.86, 0.98), rough=0.18, alpha=0.55)
M_AGUA = mat_flat("ga_agua", (0.14, 0.66, 0.96), rough=0.15, emit=(0.12, 0.55, 0.95), emit_str=0.35)
M_TAMPA = mat_flat("ga_tampa", (0.76, 0.58, 0.16), rough=0.46, metal=0.55)
M_ROTULO = mat_flat("ga_rotulo", (0.10, 0.42, 0.78), rough=0.6)
M_OURO = mat_flat("ga_ouro", (0.78, 0.58, 0.14), rough=0.48, metal=0.55)


def torno_c(name, prof, mat, steps=32):
    bm = bmesh.new()
    vs = [bm.verts.new((r, 0, zz)) for r, zz in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat, C, smooth=True)


# Garrafa na origem (altura 1.38, raio 0.34)
prof_g = [(0.0, 0.0), (0.30, 0.0), (0.34, 0.06), (0.34, 0.82), (0.28, 0.98), (0.15, 1.12), (0.15, 1.24), (0.17, 1.26), (0.0, 1.26)]
torno_c("ga_garrafa", prof_g, M_VIDRO)
prof_a = [(0.0, 0.05), (0.28, 0.05), (0.30, 0.10), (0.30, 0.78), (0.24, 0.92), (0.0, 0.92)]
torno_c("ga_agua_liq", prof_a, M_AGUA)
cyl("ga_tampa", 0, 0, 1.22, 1.40, 0.18, mat=M_TAMPA, c=C, seg=20)
cyl("ga_rotulo", 0, 0, 0.34, 0.66, 0.348, mat=M_ROTULO, c=C, seg=28)

# Barra de ouro em x = 1.6
bm = bmesh.new()
w0, d0, w1, d1, h = 0.45, 0.26, 0.32, 0.17, 0.24
v = [
    bm.verts.new((1.6 - w0, -d0, 0)), bm.verts.new((1.6 + w0, -d0, 0)),
    bm.verts.new((1.6 + w0,  d0, 0)), bm.verts.new((1.6 - w0,  d0, 0)),
    bm.verts.new((1.6 - w1, -d1, h)), bm.verts.new((1.6 + w1, -d1, h)),
    bm.verts.new((1.6 + w1,  d1, h)), bm.verts.new((1.6 - w1,  d1, h)),
]
bm.faces.new((v[3], v[2], v[1], v[0]))
bm.faces.new((v[4], v[5], v[6], v[7]))
for a, b, c_, d_ in ((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
    bm.faces.new((v[a], v[b], v[c_], v[d_]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
o_barra = mesh_obj("ga_barra_ouro", bm, M_OURO, C, smooth=False)
bevel(o_barra, 0.025, 2)

# Pilha de moedas de ouro em x = 2.45
moedas = []
for k, (dx, dy) in enumerate(((0, 0), (0.03, -0.02), (-0.02, 0.02), (0.01, 0.01), (-0.01, -0.01))):
    moedas.append(cyl(f"ga_moeda_{k}", 2.45 + dx, dy, k * 0.065, (k + 1) * 0.065 - 0.004, 0.19, mat=M_OURO, c=C, seg=20))
join(moedas, "ga_moedas")

fim("Props/Personagem", "Garrafa de agua brilhante + barra e pilha de moedas de ouro.", ("prop", "garrafa", "agua", "ouro"))
