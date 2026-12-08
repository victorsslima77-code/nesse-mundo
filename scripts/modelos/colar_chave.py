"""COLAR DA MÃE (prop): cordão de couro com uma chavinha de latão. Feito nas coordenadas do avatar R6 (origem nos pés,
frente −Y): com o asset na origem do protagonista, o cordão contorna o pescoço e a chave pende no peito.
- `colar_cordao`: o cordão (prenda ao osso `tronco`).
- `chavinha`: a chave, com a origem no anel (gire/mova solta para tirar do pescoço e encaixar na fechadura do
  escotilha_gigante; comprimento ≈ 0,5). Filha do cordão no arquivo.
Uso: blender -b --factory-startup --python scripts/modelos/colar_chave.py"""
NOME, NOME_COLECAO = "colar_chave", "PROP_COLAR_CHAVE"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
from mathutils import Matrix

M_CORDAO = mat_flat("colar_cordao_couro", (0.20, 0.11, 0.06), rough=0.7)
M_LATAO = mat_flat("colar_latao", (0.80, 0.58, 0.20), rough=0.32, metal=0.9)
M_LATAO_ESC = mat_flat("colar_latao_escuro", (0.45, 0.30, 0.10), rough=0.45, metal=0.8)


def malha(ob):
    """curva → malha (para juntar e exportar inteira)"""
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); nm = ob.name; bpy.data.objects.remove(ob)
    n = bpy.data.objects.new(nm, me); C.objects.link(n); return n


Z_PESC, Y_PEITO, Z_CHAVE = 4.03, -0.545, 3.36
# cordão: meia-volta atrás do pescoço sobre o ombro, desce em V pelo peito até o anel da chave
pts = []
for i in range(13):
    a = math.pi * i / 12                                     # de +X (0) passando por trás (+Y) até −X (π)
    pts.append((0.56 * math.cos(a), 0.05 + 0.5 * math.sin(a), Z_PESC + 0.02 * math.sin(a)))
lado_e = [(0.56, -0.25, Z_PESC), (0.5, -0.47, Z_PESC - 0.02), (0.4, Y_PEITO, Z_PESC - 0.14), (0.2, Y_PEITO, 3.7),
          (0.04, Y_PEITO - 0.005, Z_CHAVE + 0.04), (0.0, Y_PEITO - 0.01, Z_CHAVE + 0.02)]
lado_d = [(-x, y, z) for x, y, z in lado_e]
caminho = lado_e[::-1] + pts + lado_d
cordao = malha(tube("colar_cordao", caminho, 0.035, M_CORDAO, C, res=4))

# chavinha (em pé, face para −Y), anel no alto
yk = Y_PEITO - 0.03
anel = malha(tube("k_anel", [(0.075 * math.cos(math.tau * i / 20), yk, Z_CHAVE - 0.09 + 0.075 * math.sin(math.tau * i / 20))
                             for i in range(21)], 0.022, M_LATAO, C, res=3))
argola = malha(tube("k_argola", [(0.0, yk + 0.03 * math.cos(math.tau * i / 12), Z_CHAVE + 0.02 * math.sin(math.tau * i / 12))
                                 for i in range(13)], 0.012, M_LATAO, C, res=2))
haste = bloco("k_haste", (-0.022, yk - 0.018, Z_CHAVE - 0.5), (0.022, yk + 0.018, Z_CHAVE - 0.16), M_LATAO, 0.008)
colar = bloco("k_colar", (-0.04, yk - 0.024, Z_CHAVE - 0.2), (0.04, yk + 0.024, Z_CHAVE - 0.165), M_LATAO, 0.01)
dente1 = bloco("k_dente1", (0.02, yk - 0.015, Z_CHAVE - 0.5), (0.11, yk + 0.015, Z_CHAVE - 0.45), M_LATAO, 0.006)
dente2 = bloco("k_dente2", (0.02, yk - 0.015, Z_CHAVE - 0.42), (0.085, yk + 0.015, Z_CHAVE - 0.385), M_LATAO, 0.006)
miolo = cyl("k_miolo", 0.0, yk, Z_CHAVE - 0.1, Z_CHAVE - 0.08, 0.035, mat=M_LATAO_ESC, c=C, seg=12)
miolo.data.transform(Matrix.Translation((0, yk, Z_CHAVE - 0.09)) @ Matrix.Rotation(math.pi / 2, 4, "X") @
                     Matrix.Translation((0, -yk, -(Z_CHAVE - 0.09))))
chave = join([anel, argola, haste, colar, dente1, dente2, miolo], "chavinha")
piv = Vector((0, yk, Z_CHAVE))
chave.data.transform(Matrix.Translation(-piv)); chave.location = piv
chave.parent = cordao

fim("Props", "Colar da mãe: cordão de couro com chavinha de latão (chavinha com origem no anel, solta para encaixar na fechadura do escotilha_gigante). Feito nas coordenadas do avatar R6: na origem do protagonista, veste no pescoço.",
    ("prop", "colar", "chave", "escotilha"))
