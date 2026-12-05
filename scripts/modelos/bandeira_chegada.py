"""BANDEIRA DE CHEGADA (fim de fase de videogame, design próprio): base de pedra em dois degraus, mastro branco com
anéis dourados e bola dourada no topo, bandeira quadriculada preto e branco ondulada (malha 'bandeira_pano', UV 0..1,
o three.js pode ondular). Origem no centro da base, bandeira para +X. Altura ~16,8."""
import os
NOME, NOME_COLECAO = "bandeira_chegada", "PROP_BANDEIRA_CHEGADA"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_jogo.py"), encoding="utf-8").read())
M_PEDRA = mat_foto("bc_pedra", "stone_wall", rough=0.85, tint=(0.8, 0.78, 0.76))
M_MASTRO = mat_flat("bc_mastro", (0.86, 0.86, 0.88), rough=0.3, metal=0.6)
M_OURO = mat_flat("bc_ouro", (0.85, 0.62, 0.16), rough=0.35, metal=0.8)
M_PANO = mat_tex("bc_pano", os.path.join(TEXJOGO, "bandeira_xadrez.png"), rough=0.75)
M_PANO.use_backface_culling = False
b1 = bloco("bc_base", (-1.8, -1.8, 0), (1.8, 1.8, 0.7), M_PEDRA, 0.1); uv_caixa(b1, 3)
b2 = bloco("bc_base_topo", (-1.2, -1.2, 0.7), (1.2, 1.2, 1.3), M_PEDRA, 0.08); uv_caixa(b2, 3)
cyl("bc_mastro", 0, 0, 1.3, 16.2, 0.17, 0.15, M_MASTRO, C, seg=20)
for z in (1.45, 8.5, 15.9):
    cyl(f"bc_anel_{int(z)}", 0, 0, z - 0.12, z + 0.12, 0.24, 0.24, M_OURO, C, seg=20)
sphere("bc_bola", (0, 0, 16.55), 0.45, M_OURO, C, sub=3)
# pano ondulado 6 x 3,75 (topo em z 15,7), preso ao mastro em x 0,15
bm = bmesh.new(); nu, nv = 24, 10; W, H, z1 = 6.0, 3.75, 15.7
vs = [[bm.verts.new((0.15 + W * i / nu, 0.28 * math.sin(i / nu * 7.0) * (i / nu) ** 0.7, z1 - H * j / nv - 0.25 * (i / nu) ** 1.5)) for j in range(nv + 1)] for i in range(nu + 1)]
uvl = bm.loops.layers.uv.new("UVMap")
for i in range(nu):
    for j in range(nv):
        f = bm.faces.new((vs[i][j + 1], vs[i + 1][j + 1], vs[i + 1][j], vs[i][j]))
        for l, (a, b) in zip(f.loops, [(i, j + 1), (i + 1, j + 1), (i + 1, j), (i, j)]):
            l[uvl].uv = (a / nu, 1 - b / nv)
mesh_obj("bandeira_pano", bm, M_PANO, C, smooth=True)
fim("Props/Jogo", "Bandeira de chegada de fase de videogame (design próprio): base de pedra, mastro branco com anéis e bola dourados, bandeira quadriculada ondulada 'bandeira_pano'. 3,6 x 3,6 x 17.", ("jogo", "videogame", "bandeira", "chegada", "prop"))
