"""SKATE do Léo (prop reutilizável): shape de madeira com bico e rabo levantados, lixa preta, desenho de chama laranja embaixo
(`sk_shape_baixo`), trucks prateados e rodas creme. Origem no centro, rodas em z=0, frente (bico) para -Y.
Uso: blender -b --factory-startup --python scripts/modelos/skate.py"""
NOME, NOME_COLECAO = "skate", "PROP_SKATE"
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
M_MAD = mat_flat("sk_madeira", (0.72, 0.52, 0.30), rough=0.55)
M_LIXA = mat_flat("sk_lixa", (0.05, 0.05, 0.06), rough=0.95)
M_BAIXO = mat_flat("sk_baixo", (0.95, 0.45, 0.08), rough=0.5)
M_CHAMA = mat_flat("sk_chama", (0.98, 0.82, 0.15), rough=0.5)
M_TRUCK = mat_flat("sk_truck", (0.72, 0.74, 0.78), rough=0.3, metal=0.9)
M_RODA = mat_flat("sk_roda", (0.92, 0.88, 0.74), rough=0.45)
L, W, Z = 2.7, 0.72, 0.42   # comprimento, largura, altura do shape


def shape(name, z0, esp, mat, enc=0.0):
    """perfil lateral com kick nas pontas, extrudado na largura"""
    pts = []
    for i in range(25):
        t = i / 24; y = -L / 2 + L * t
        k = max(0, abs(t - 0.5) - 0.34) / 0.16
        pts.append((y, z0 + 0.22 * k * k))
    top = [(y, z + esp) for y, z in pts[::-1]]
    return poly_prism(name, pts + top, -W / 2 + enc, W / 2 - enc, mat, C, axis="X")


s = shape("sk_shape", Z, 0.06, M_MAD); bevel(s, 0.02, 2)
shape("sk_lixa", Z + 0.06, 0.008, M_LIXA, 0.03)
shape("sk_shape_baixo", Z - 0.006, 0.006, M_BAIXO, 0.02)
for k, y in enumerate((-0.35, 0.0, 0.35)):
    rodar(oval(f"sk_chama_{k}", 0.16, 0.09, 0, 0.004, M_CHAMA, n=12, bev=0), loc=(0, y, Z - 0.012))
for sy in (-1, 1):
    y = sy * 0.82
    bloco(f"sk_base_{sy}", (-0.14, y - 0.12, Z - 0.08), (0.14, y + 0.12, Z), M_TRUCK, 0.02)
    eixo = cyl(f"sk_eixo_{sy}", 0, 0, -0.42, 0.42, 0.04, mat=M_TRUCK, c=C, seg=10)
    rodar(eixo, ry=math.pi / 2, loc=(0, y, 0.13))
    bloco(f"sk_hanger_{sy}", (-0.26, y - 0.07, 0.1), (0.26, y + 0.07, 0.3), M_TRUCK, 0.03)
    for sx in (-1, 1):
        r = cyl(f"sk_roda_{sy}_{sx}", 0, 0, -0.07, 0.07, 0.13, mat=M_RODA, c=C, seg=16)
        rodar(r, ry=math.pi / 2, loc=(sx * 0.36, y, 0.13))
fim("Props/Personagem", "Skate do Léo: shape com kick, lixa, chama laranja embaixo, trucks e rodas. Rodas em z=0, bico para -Y.", ("skate", "prop", "leo"))
