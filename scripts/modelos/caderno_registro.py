"""CADERNO DE REGISTRO ("O roteirista que não morreu"): livro-registro grosso de capa de couro, em dois estados.
ABERTO (origem no centro da lombada, deitado, alto das páginas em +Y, leitor em -Y): capas de couro 2,55 x 3,35, blocos de
páginas com borda de papel, páginas de cima curvas `caderno_pagina_e` e `caderno_pagina_d` (UV 0..1: u da esquerda para a
direita, v de baixo para cima; escreva as frases no three.js com um canvas), fita marcadora vermelha e cantos de latão.
FECHADO (`caderno_fechado_*`, centro em x 8): 2,6 x 3,4 x 0,8, deitado. Tamanho pensado para a mão e a mesa do avatar R6."""
import os, bmesh
NOME, NOME_COLECAO = "caderno_registro", "PROP_CADERNO_REGISTRO"
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "_cab.py") if os.path.exists(os.path.join(_d, "_cab.py")) else os.path.join(os.path.dirname(_d), "modelos", "_cab.py"), encoding="utf-8").read())
M_COURO = mat_pbr("cad_couro", "brown_leather", tile=2.5, tint=(0.75, 0.42, 0.25))
M_PAPEL = mat_flat("cad_papel", (0.93, 0.88, 0.76), rough=0.85)
M_BORDA = mat_flat("cad_borda_papel", (0.86, 0.8, 0.66), rough=0.9, noise=0.15)
M_PAGINA = mat_flat("cad_pagina", (0.95, 0.91, 0.8), rough=0.85)
M_LATAO = mat_flat("cad_latao", (0.78, 0.6, 0.28), rough=0.35, metal=0.8)
M_FITA = mat_flat("cad_fita", (0.6, 0.06, 0.08), rough=0.6)
W, HH = 2.45, 1.6   # largura de uma página, meia altura
# capas abertas
bloco("caderno_capa_e", (-W - 0.1, -HH - 0.08, 0), (-0.05, HH + 0.08, 0.08), M_COURO, 0.03)
bloco("caderno_capa_d", (0.05, -HH - 0.08, 0), (W + 0.1, HH + 0.08, 0.08), M_COURO, 0.03)
bloco("caderno_lombada", (-0.12, -HH - 0.08, -0.04), (0.12, HH + 0.08, 0.1), M_COURO, 0.04)
for s, x0, x1 in (("e", -W - 0.1, -0.05), ("d", 0.05, W + 0.1)):
    xc = x0 if s == "e" else x1
    for yc in (-HH - 0.08, HH + 0.08):
        bloco(f"caderno_canto_{s}_{'b' if yc < 0 else 'c'}", (xc - 0.22, yc - 0.22, -0.01), (xc + 0.22, yc + 0.22, 0.1), M_LATAO, 0.03)
# blocos de páginas (bordas visíveis)
bloco("caderno_bloco_e", (-W, -HH, 0.08), (-0.08, HH, 0.36), M_BORDA, 0.03)
bloco("caderno_bloco_d", (0.08, -HH, 0.08), (W, HH, 0.36), M_BORDA, 0.03)


def pagina(nome, x0, x1, sobe_no_meio):
    """página curva (sobe perto da lombada) com UV 0..1"""
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
    nu, nv = 18, 6
    V = [[None] * (nv + 1) for _ in range(nu + 1)]
    for i in range(nu + 1):
        u = i / nu; x = x0 + (x1 - x0) * u
        d = abs(x) / W  # 0 na lombada, 1 na borda
        z = 0.37 + 0.22 * (1 - d) ** 2.2
        for j in range(nv + 1):
            y = -HH + 2 * HH * j / nv
            V[i][j] = bm.verts.new((x, y, z))
    for i in range(nu):
        for j in range(nv):
            f = bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]))
            for lp, (a, b) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                lp[uvl].uv = (a / nu, b / nv)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        if f.normal.z < 0:
            f.normal_flip()
    return mesh_obj(nome, bm, M_PAGINA, C, smooth=True)


pagina("caderno_pagina_e", -W + 0.04, -0.06, True)
pagina("caderno_pagina_d", 0.06, W - 0.04, True)
# fita marcadora saindo pela borda de baixo
tube("caderno_fita", [(0.0, 0.8, 0.4), (0.05, -0.6, 0.45), (0.1, -HH - 0.1, 0.3), (0.15, -HH - 0.5, 0.05), (0.2, -HH - 0.9, 0.0)], 0.06, M_FITA, C)
# fechado (x 8)
X = 8.0
bloco("caderno_fechado_capa_baixo", (X - 1.3, -1.7, 0), (X + 1.3, 1.7, 0.08), M_COURO, 0.03)
bloco("caderno_fechado_capa_cima", (X - 1.3, -1.7, 0.72), (X + 1.3, 1.7, 0.8), M_COURO, 0.03)
bloco("caderno_fechado_lombada", (X - 1.38, -1.7, 0), (X - 1.15, 1.7, 0.8), M_COURO, 0.08)
bloco("caderno_fechado_paginas", (X - 1.18, -1.62, 0.08), (X + 1.25, 1.62, 0.72), M_BORDA, 0.03)
for yc in (-1.7, 1.7):
    bloco(f"caderno_fechado_canto_{'b' if yc < 0 else 'c'}", (X + 1.1, yc - 0.22, -0.01), (X + 1.36, yc + 0.22, 0.82), M_LATAO, 0.03)
bloco("caderno_fechado_etiqueta", (X - 0.6, -0.4, 0.8), (X + 0.6, 0.4, 0.82), M_PAPEL, 0.01)
fim("Props/Personagem", "Caderno de registro de couro, aberto (páginas curvas caderno_pagina_e/d com UV 0..1 para escrever no three.js, fita marcadora, cantos de latão; 5,1 x 3,5) e fechado (caderno_fechado_*, em x 8; 2,6 x 3,4 x 0,8).", ("caderno", "livro", "registro", "prop"))
