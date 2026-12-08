"""GALÕES DE ÁGUA NA VARA (prop do vendedor de água): vara de madeira apoiada no ombro direito com um pano dobrado,
dois galões de plástico azul (com água, tampa e alça) pendurados por cordas, um na frente e um atrás.
Feito nas coordenadas do avatar R6 (origem nos pés, frente −Y): na origem do protagonista, a vara cai no ombro
direito (x −1,2, z 4,1) ao longo de Y, e os galões ficam à frente e atrás, livres de braços e pernas.
- `galoes_vara`: vara + pano (prenda ao osso `tronco` ou `braco_d`).
- `galao_frente`, `galao_tras`: galão + cordas, com a origem no ponto de amarração na vara (balance girando em X).
Uso: blender -b --factory-startup --python scripts/modelos/galoes_agua.py"""
NOME, NOME_COLECAO = "galoes_agua", "PROP_GALOES_AGUA"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
from mathutils import Matrix

M_MADEIRA = mat_flat("galoes_madeira", (0.42, 0.27, 0.14), rough=0.7)
M_MADEIRA_P = mat_flat("galoes_madeira_ponta", (0.30, 0.19, 0.10), rough=0.7)
M_PANO = mat_flat("galoes_pano", (0.62, 0.20, 0.14), rough=0.85)
M_CORDA = mat_flat("galoes_corda", (0.72, 0.62, 0.42), rough=0.85)
M_PLAST = mat_flat("galoes_plastico", (0.30, 0.62, 0.92), rough=0.22, alpha=0.82)
M_AGUA = mat_flat("galoes_agua_dentro", (0.10, 0.38, 0.75), rough=0.1)
M_TAMPA = mat_flat("galoes_tampa", (0.08, 0.25, 0.62), rough=0.4)
M_ROTULO = mat_flat("galoes_rotulo", (0.93, 0.93, 0.90), rough=0.6)

X, ZV, YP = -1.2, 4.12, 1.95          # vara: x, altura do eixo, meia-comprimento


def malha(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); nm = ob.name; bpy.data.objects.remove(ob)
    n = bpy.data.objects.new(nm, me); C.objects.link(n); return n


def deitado_y(o):
    """cilindro feito em pé centrado em (X, 0, ZV) → deitado ao longo de Y"""
    o.data.transform(Matrix.Translation((X, 0, ZV)) @ Matrix.Rotation(math.pi / 2, 4, "X") @ Matrix.Translation((-X, 0, -ZV)))
    return o


# vara com pontas mais escuras e pano dobrado no ombro
pv = [deitado_y(cyl("v_vara", X, 0, ZV - YP, ZV + YP, 0.09, mat=M_MADEIRA, c=C, seg=16))]
for s in (-1, 1):
    a, b = sorted((ZV + s * YP, ZV + s * (YP - 0.18)))
    pv.append(deitado_y(cyl(f"v_ponta_{s}", X, 0, a, b, 0.1, mat=M_MADEIRA_P, c=C, seg=16)))
pv.append(bloco("v_pano", (X - 0.42, -0.42, ZV - 0.16), (X + 0.42, 0.42, ZV - 0.07), M_PANO, 0.04))
pv.append(bloco("v_pano_dobra", (X - 0.44, -0.36, ZV - 0.07), (X + 0.44, 0.36, ZV + 0.12), M_PANO, 0.06))
vara = join(pv, "galoes_vara")


def galao(nome, s):
    yc = s * (YP - 0.3)                       # centro do galão em Y
    zb, zt = 1.25, 2.3                        # corpo
    p = [bloco(f"{nome}_corpo", (X - 0.4, yc - 0.4, zb), (X + 0.4, yc + 0.4, zt), M_PLAST, 0.2),
         bloco(f"{nome}_agua", (X - 0.34, yc - 0.34, zb + 0.05), (X + 0.34, yc + 0.34, zt - 0.22), M_AGUA, 0.15),
         bloco(f"{nome}_rotulo", (X - 0.41, yc - 0.3, 1.6), (X + 0.41, yc + 0.3, 1.9), M_ROTULO, 0.03),
         cyl(f"{nome}_gargalo", X, yc, zt - 0.05, zt + 0.12, 0.17, mat=M_PLAST, c=C, seg=20),
         cyl(f"{nome}_tampa", X, yc, zt + 0.12, zt + 0.24, 0.2, mat=M_TAMPA, c=C, seg=20)]
    # alça sobre o galão (ao longo de X) e cordas em V até a vara
    p.append(malha(tube(f"{nome}_alca", [(X - 0.3, yc, zt - 0.05), (X - 0.3, yc, zt + 0.32), (X + 0.3, yc, zt + 0.32),
                                          (X + 0.3, yc, zt - 0.05)], 0.06, M_PLAST, C, res=3)))
    ya = s * (YP - 0.3)
    for dx in (-0.22, 0.22):
        p.append(malha(tube(f"{nome}_corda{dx}", [(X + dx, yc, zt + 0.32), (X + dx * 0.25, ya, ZV - 0.08)], 0.025, M_CORDA, C, res=2)))
    p.append(malha(tube(f"{nome}_no", [(X + 0.13 * math.cos(math.tau * i / 12), ya, ZV + 0.13 * math.sin(math.tau * i / 12))
                                       for i in range(13)], 0.035, M_CORDA, C, res=2)))
    g = join(p, nome)
    piv = Vector((X, ya, ZV))
    g.data.transform(Matrix.Translation(-piv)); g.location = piv
    g.parent = vara
    return g


galao("galao_frente", -1)
galao("galao_tras", 1)

fim("Props", "Galões de água na vara: vara de madeira com pano no ombro direito (galoes_vara) e dois galões azuis de plástico com água, tampa, alça e cordas (galao_frente, galao_tras; origem na amarração, balançam girando em X). Feito nas coordenadas do avatar R6.",
    ("prop", "agua", "galao", "vendedor"))
