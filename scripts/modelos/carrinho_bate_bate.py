"""CARRINHO DE BATE-BATE (referência do Victor): base oval de borracha preta grossa, carroceria vermelha brilhante de bico
arredondado com faixas amarelas e friso preto no capô, farol e grade na frente, frisos laterais pretos, cockpit preto com
banco largo (cabe um avatar com os braços), volante sobre coluna, encosto com dois "chifres" pretos e antena de contato
atrás (vai até a grade do teto). Origem no centro do chão, frente para -Y. Variações de cor no three.js pelo material
bb_lataria (vermelho; troque por azul/verde/amarelo) e bb_faixa."""
import os
NOME, NOME_COLECAO = "carrinho_bate_bate", "PROP_CARRINHO_BATE_BATE"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
M_BORR = mat_flat("bb_borracha", (0.05, 0.05, 0.055), rough=0.75)
M_LAT = mat_flat("bb_lataria", (0.85, 0.015, 0.01), rough=0.22, coat=0.8)
M_FAIXA = mat_flat("bb_faixa", (0.95, 0.72, 0.02), rough=0.25, coat=0.6)
M_PRETO = mat_flat("bb_plastico_preto", (0.07, 0.07, 0.075), rough=0.5)
M_BANCO = mat_flat("bb_banco", (0.11, 0.11, 0.12), rough=0.65)
M_CROMO = mat_flat("bb_cromo", (0.8, 0.8, 0.82), rough=0.2, metal=1.0)
M_FAROL = mat_flat("bb_farol", (0.95, 0.95, 0.9), rough=0.15, emit=(1, 0.97, 0.85), emit_str=0.8)
L, Wd = 4.4, 3.1   # semi-eixos da base (comprimento em Y, largura em X)
parts = []
base = oval("bb_base", Wd, L, 0.0, 0.95, M_BORR, bev=0.25)
# carroceria: casco oval um pouco menor, mais alto atrás (lado +Y) e com bico na frente
bm = bmesh.new(); n = 64; rings = []
for k, (z, sx, sy) in enumerate([(1.0, 0.94, 0.95), (1.9, 0.9, 0.92), (2.35, 0.82, 0.86)]):
    rings.append([bm.verts.new((Wd * sx * math.cos(2 * math.pi * i / n), L * sy * math.sin(2 * math.pi * i / n), z + (0.35 if math.sin(2 * math.pi * i / n) > 0 else 0.0) * max(0, math.sin(2 * math.pi * i / n)) * (k / 2))) for i in range(n)])
bm.faces.new(rings[0][::-1])
for a, b in zip(rings, rings[1:]):
    for i in range(n): j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
casco = mesh_obj("bb_casco", bm, M_LAT, C, smooth=True); bevel(casco, 0.08, 3, harden=False)
piso_cock = bloco("bb_piso_cockpit", (-2.2, -1.0, 2.3), (2.2, 3.0, 2.45), M_BANCO, 0.1)
assento = bloco("bb_assento", (-2.1, 0.5, 2.4), (2.1, 2.7, 3.1), M_BANCO, 0.2)
lat_cock = [bloco(f"bb_lateral_cockpit_{s}", (s * 2.3 - 0.35, -1.4, 2.2), (s * 2.3 + 0.35, 3.1, 3.4), M_LAT, 0.3) for s in (-1, 1)]
painel = rodar(bloco("bb_painel", (-2.25, -0.25, -0.4), (2.25, 0.25, 0.5), M_PRETO, 0.18), rx=0.5, loc=(0, -1.3, 2.9))
encosto = bloco("bb_encosto", (-2.2, 2.6, 2.3), (2.2, 3.3, 4.6), M_PRETO, 0.2)
chifres = [rodar(bloco(f"bb_chifre_{s}", (-0.45, -0.3, 0), (0.45, 0.3, 1.3), M_PRETO, 0.12), loc=(s * 1.45, 2.95, 4.4), ry=s * -0.12) for s in (-1, 1)]
coluna = rodar(cyl("bb_coluna", 0, 0, 0, 1.4, 0.12, 0.12, M_PRETO, C, seg=12), rx=-0.55, loc=(0, -1.2, 2.5))
volante = oval("bb_volante", 0.72, 0.72, -0.07, 0.07, M_PRETO, r_in=(0.58, 0.58), bev=0.03); rodar(volante, rx=-0.55 + math.pi / 2 - 0.9, loc=(0, -0.55, 3.55))
raios = rodar(bloco("bb_volante_raio", (-0.62, -0.05, -0.05), (0.62, 0.05, 0.05), M_PRETO, 0.02), rx=-0.25, loc=(0, -0.55, 3.55))
bola = sphere("bb_bola_coluna", (0, -1.35, 2.85), 0.32, M_PRETO, C, sub=2)
faixas = [rodar(bloco(f"bb_faixa_{s}", (-0.38, -1.6, -0.05), (0.38, 1.6, 0.05), M_FAIXA, 0.03), rx=0.32, loc=(s * 0.62, -2.75, 2.12)) for s in (-1, 1)]
friso = rodar(bloco("bb_friso_capo", (-0.12, -1.7, -0.06), (0.12, 1.7, 0.07), M_PRETO, 0.03), rx=0.32, loc=(0, -2.75, 2.14))
farois = [rodar(bloco(f"bb_farol_{s}", (-0.38, -0.08, -0.2), (0.38, 0.08, 0.2), M_FAROL, 0.05), rz=s * 0.35, loc=(s * 1.15, -3.95, 1.75)) for s in (-1, 1)]
grade = rodar(bloco("bb_grade", (-0.35, -0.08, -0.22), (0.35, 0.08, 0.22), M_CROMO, 0.04), loc=(0, -4.12, 1.72))
frisos = []
for s in (-1, 1):
    frisos.append(rodar(bloco(f"bb_friso_lat_{s}", (-0.09, -1.9, -0.13), (0.09, 1.9, 0.13), M_PRETO, 0.05), loc=(s * 2.82, 0.2, 1.5)))
    for k in range(3): frisos.append(rodar(bloco(f"bb_aleta_{s}{k}", (-0.08, -0.5, -0.05), (0.08, 0.5, 0.05), M_PRETO, 0.02), loc=(s * 2.78, 1.9, 1.95 + k * 0.22)))
antena = cyl("bb_antena", 0, 3.6, 2.4, 10.5, 0.09, 0.05, M_CROMO, C, seg=10)
antena_base = cyl("bb_antena_base", 0, 3.6, 2.2, 3.4, 0.25, 0.18, M_PRETO, C, seg=16)
mola = cyl("bb_antena_ponta", 0, 3.6, 10.4, 10.9, 0.18, 0.18, M_CROMO, C, seg=12)
fim("Props/Veiculos", "Carrinho de bate-bate (base oval de borracha, lataria vermelha com faixas amarelas, cockpit preto, volante, antena de contato). 6,2 x 8,8 x 10,9 (com antena).", ("bate-bate", "parque", "carrinho", "prop"))
