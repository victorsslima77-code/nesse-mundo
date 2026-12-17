"""CENÁRIO ESPORTES (educação física): pista de atletismo oval de 6 raias com gramado no meio, arquibancada,
refletores, e piscina semiolímpica coberta de azulejo com raias, blocos de saída, escada e banco.
Sistema do Blender: pista centrada na origem com as retas ao longo de X (x -50 a 50), raio interno 36, 6 raias de 3,6.
Piscina: x 95 a 145, y -12,5 a 12,5, água em z = -0,6 (plano 'agua', trocado no three.js), fundo em z = -6.
Uso: blender -b --factory-startup --python scripts/rascunho/esportes.py"""
import bpy, bmesh, os, sys, math, random
from mathutils import Vector, noise
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
NOME, NOME_COLECAO, CATALOGO = "esportes", "CENARIO_ESPORTES", "Cenarios"
DESCRICAO = ("Complexo esportivo da escola: pista de atletismo de 6 raias (retas em x -50 a 50, raio 36), gramado, arquibancada, "
             "refletores, piscina 50x25 (x 95 a 145) com raias, blocos, escada e banco do lado de fora.")
TAGS = ("pista", "atletismo", "educação física", "piscina", "escola")
SAIDA = os.path.join(ROOT, "biblioteca", NOME + ".blend")
TX = os.path.join(ROOT, "biblioteca", "texturas"); GT = os.path.join(ROOT, "biblioteca", "gltf", "tex")
random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
M_PISTA = mat_tex("esp_pista", os.path.join(TX, "esportes", "pista_cor.jpg"), rough=0.85)
M_LINHA = mat_flat("esp_linha", (0.92, 0.92, 0.9), rough=0.7)
M_GRAMA = mat_tex("esp_grama", os.path.join(GT, "grama_cor.jpg"), rough=0.9)
M_AZULEJO = mat_tex("esp_azulejo", os.path.join(TX, "esportes", "azulejo_cor.jpg"), rough=0.3, spec=0.6)
M_CONCRETO = mat_tex("esp_concreto", os.path.join(TX, "esportes", "concreto_cor.jpg"), rough=0.8)
M_AGUA = mat_flat("agua", (0.1, 0.5, 0.7), rough=0.05, alpha=0.7)
M_AZUL = mat_flat("esp_azul", (0.05, 0.25, 0.75), rough=0.5)
M_VERMELHO = mat_flat("esp_vermelho", (0.8, 0.1, 0.07), rough=0.5)
M_AMARELO = mat_flat("esp_amarelo", (0.95, 0.72, 0.05), rough=0.5)
M_BRANCO = mat_flat("esp_branco", (0.86, 0.86, 0.84), rough=0.5)
M_METAL = mat_flat("esp_metal", (0.7, 0.7, 0.72), rough=0.3, metal=0.9)
M_ESCURO = mat_flat("esp_escuro", (0.15, 0.18, 0.2), rough=0.5)
M_LUZ = mat_flat("esp_lampada", (1, 1, 0.95), rough=0.3, emit=(1, 0.97, 0.9), emit_str=2.0)
M_ARBUSTO = mat_flat("esp_arbusto", (0.12, 0.35, 0.08), rough=0.8)
M_TRONCO = mat_flat("esp_tronco", (0.30, 0.20, 0.12), rough=0.8)
R0, L, NR, LW = 36.0, 50.0, 6, 3.6


def oval_pt(s, r):
    """ponto no oval de raio r, s em [0,1) ao longo do perímetro paramétrico (reta-curva-reta-curva)."""
    per = 4 * L + 2 * math.pi * r
    d = s * per
    if d < 2 * L:
        return Vector((-L + d, -r, 0))
    d -= 2 * L
    if d < math.pi * r:
        a = -math.pi / 2 + d / r
        return Vector((L + r * math.cos(a), r * math.sin(a), 0))
    d -= math.pi * r
    if d < 2 * L:
        return Vector((L - d, r, 0))
    d -= 2 * L
    a = math.pi / 2 + d / r
    return Vector((-L + r * math.cos(a), r * math.sin(a), 0))


def faixa_oval(nome, r0, r1, z, mat, n=360, uvm=True):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    rings = []
    for i in range(n):
        a, b = oval_pt(i / n, r0), oval_pt(i / n, r1)
        rings.append((bm.verts.new((a.x, a.y, z)), bm.verts.new((b.x, b.y, z))))
    for i in range(n):
        A, B = rings[i], rings[(i + 1) % n]
        f = bm.faces.new((A[0], B[0], B[1], A[1]))
        for l in f.loops:
            l[uv].uv = (l.vert.co.x / 14, l.vert.co.y / 14)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        if f.normal.z < 0:
            f.normal_flip()
    return mesh_obj(nome, bm, mat, C)


o = []
# chão de grama grande
# gramado em 4 partes, com um vão para a piscina e o deck (x 85 a 155, y -22,5 a 22,5)
for nome, mn, mx in (("gramado_o", (-260, -200, 0), (85, 240, 0)), ("gramado_l", (155, -200, 0), (300, 240, 0)),
                     ("gramado_s", (85, -200, 0), (155, -22.5, 0)), ("gramado_n", (85, 22.5, 0), (155, 240, 0))):
    chao = plane(nome, mn, mx, 0.0, M_GRAMA, C); uv_mundo(chao, 18)
meio = faixa_oval("gramado_meio_base", 0.0, R0, 0.05, M_GRAMA, uvm=True)
bpy.data.objects.remove(meio)
# gramado interno: polígono do oval interno
bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
vs = [bm.verts.new((p.x, p.y, 0.06)) for p in (oval_pt(i / 240, R0) for i in range(240))]
f = bm.faces.new(vs)
for l in f.loops: l[uv].uv = (l.vert.co.x / 18, l.vert.co.y / 18)
if f.normal.z < 0: f.normal_flip()
o.append(mesh_obj("gramado_meio", bm, M_GRAMA, C))
o.append(faixa_oval("pista", R0, R0 + NR * LW + 1.0, 0.12, M_PISTA))
for k in range(NR + 1):
    r = R0 + k * LW
    o.append(faixa_oval(f"linha_raia{k}", r - 0.12, r + 0.12, 0.14, M_LINHA, n=360))
# linha de chegada e números das raias
o.append(box("linha_chegada", (19.8, -(R0 + NR * LW), 0.12), (20.6, -R0, 0.145), M_LINHA, C))
for k in range(NR):
    t = text_obj(f"numero_raia{k+1}", str(k + 1), 1.8, (24, -(R0 + k * LW + LW / 2), 0.15), (0, 0, math.radians(90)), M_LINHA, C, font=sans_font(), extrude=0.0)
# meio-fio interno
o.append(faixa_oval("meio_fio", R0 - 0.6, R0, 0.35, M_BRANCO))
# arquibancada (lado +Y)
y0 = R0 + NR * LW + 8
for k in range(9):
    o.append(box(f"arquibancada_degrau{k}", (-60, y0 + k * 2.6, 0), (60, y0 + (k + 1) * 2.6 + 0.2, 1.2 + k * 1.3), M_CONCRETO, C))
    for s in range(-28, 29):
        if random.random() < 0.75:
            m = (M_AZUL, M_AMARELO, M_VERMELHO)[(k + s) % 3]
            o.append(box(f"cadeira{k}_{s}", (s * 2.05 - 0.8, y0 + k * 2.6 + 0.4, 1.2 + k * 1.3), (s * 2.05 + 0.8, y0 + k * 2.6 + 1.6, 1.2 + k * 1.3 + 0.9), m, C, bev=0.08))
o.append(box("arquibancada_fundo", (-60, y0 + 9 * 2.6, 0), (60, y0 + 9 * 2.6 + 1.5, 16), M_CONCRETO, C))
for ob in o[-1:]:
    uv_mundo(ob, 10, "auto")
# refletores
for k, (x, y) in enumerate(((-75, -70), (75, -70), (-75, 75), (75, 75))):
    o.append(cyl(f"refletor_poste{k}", x, y, 0, 42, 0.6, 0.4, mat=M_METAL, c=C, seg=10))
    o.append(box(f"refletor_painel{k}", (x - 4, y - 0.6, 42), (x + 4, y + 0.6, 46), M_ESCURO, C))
    for i in range(3):
        for j in range(2):
            o.append(box(f"refletor_luz{k}_{i}_{j}", (x - 3.4 + i * 2.4, y - 0.75 if y < 0 else y + 0.6, 42.4 + j * 1.8), (x - 1.6 + i * 2.4, y - 0.6 if y < 0 else y + 0.75, 43.8 + j * 1.8), M_LUZ, C))
# piscina
PX0, PX1, PY0, PY1, PZ = 95, 145, -12.5, 12.5, -6
o.append(box("piscina_fundo", (PX0, PY0, PZ - 0.5), (PX1, PY1, PZ), M_AZULEJO, C)); uv_mundo(o[-1], 4, "auto")
for nome, mn, mx in (("piscina_parede_s", (PX0, PY0 - 0.5, PZ), (PX1, PY0, 0)), ("piscina_parede_n", (PX0, PY1, PZ), (PX1, PY1 + 0.5, 0)),
                     ("piscina_parede_o", (PX0 - 0.5, PY0, PZ), (PX0, PY1, 0)), ("piscina_parede_l", (PX1, PY0, PZ), (PX1 + 0.5, PY1, 0))):
    o.append(box(nome, mn, mx, M_AZULEJO, C)); uv_mundo(o[-1], 4, "auto")
for k in range(1, 8):
    y = PY0 + k * 25 / 8
    o.append(box(f"piscina_faixa_fundo{k}", (PX0 + 2, y - 0.25, PZ + 0.01), (PX1 - 2, y + 0.25, PZ + 0.02), M_ESCURO, C))
# deck de concreto em volta (moldura com buraco)
deck = []
for nome, mn, mx in (("deck_s", (PX0 - 10, PY0 - 10, -0.3), (PX1 + 10, PY0 - 0.5, 0.25)), ("deck_n", (PX0 - 10, PY1 + 0.5, -0.3), (PX1 + 10, PY1 + 10, 0.25)),
                     ("deck_o", (PX0 - 10, PY0 - 0.5, -0.3), (PX0 - 0.5, PY1 + 0.5, 0.25)), ("deck_l", (PX1 + 0.5, PY0 - 0.5, -0.3), (PX1 + 10, PY1 + 0.5, 0.25))):
    deck.append(box(nome, mn, mx, M_CONCRETO, C))
for ob in deck:
    uv_mundo(ob, 10, "auto")
o += deck
o.append(box("piscina_borda", (PX0 - 1.2, PY0 - 1.2, 0.25), (PX1 + 1.2, PY0 - 0.5, 0.5), M_BRANCO, C))
o.append(box("piscina_borda_n", (PX0 - 1.2, PY1 + 0.5, 0.25), (PX1 + 1.2, PY1 + 1.2, 0.5), M_BRANCO, C))
agua = plane("agua", (PX0, PY0, 0), (PX1, PY1, 0), -0.6, M_AGUA, C)
# raias flutuantes (boias alternadas) e blocos de saída
for k in range(1, 8):
    y = PY0 + k * 25 / 8
    for s in range(0, 50):
        m = M_VERMELHO if (s // 3) % 2 == 0 else (M_BRANCO if k % 2 else M_AZUL)
        o.append(cyl(f"raia{k}_{s}", PX0 + 0.5 + s, y, -0.85, -0.35, 0.22, mat=m, c=C, seg=8)) if False else None
    bm = bmesh.new()
    for s in range(50):
        r = bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.28)
        for v in r["verts"]:
            v.co += Vector((PX0 + 0.5 + s, y, -0.6))
    rb = mesh_obj(f"raia_boias{k}", bm, M_VERMELHO if k % 2 else M_AMARELO, C, smooth=True)
    o.append(rb)
for k in range(8):
    y = PY0 + (k + 0.5) * 25 / 8
    o.append(box(f"bloco_saida{k}", (PX0 - 3.2, y - 0.9, 0.25), (PX0 - 0.6, y + 0.9, 2.2), M_BRANCO, C, bev=0.1))
    o.append(box(f"bloco_saida_topo{k}", (PX0 - 3.4, y - 1.0, 2.2), (PX0 - 0.4, y + 1.0, 2.5), M_AZUL, C, bev=0.05))
for k, y in enumerate((PY1 - 2.0, PY1 - 3.8)):
    o.append(tube(f"escada_cano{k}", [(PX1 - 4, y, -3.0), (PX1 - 4, y, 1.6), (PX1 - 2.2, y, 3.0), (PX1 - 1.0, y, 1.0)], 0.12, M_METAL, C))
# banco de fora (de costas para a pista, de frente para a piscina) em y = -19
o.append(box("banco_piscina_assento", (110, -21, 1.8), (126, -18.8, 2.2), M_AZUL, C, bev=0.06))
o.append(box("banco_piscina_encosto", (110, -21.4, 2.2), (126, -21.0, 4.0), M_AZUL, C, bev=0.06))
for x in (111, 125):
    o.append(box(f"banco_piscina_pe{x}", (x - 0.25, -21.0, 0.25), (x + 0.25, -19.0, 1.8), M_METAL, C))
# placa da piscina
o.append(box("placa_piscina_poste", (100, -23.2, 0.2), (100.5, -22.7, 8), M_METAL, C))
o.append(box("placa_piscina", (96.5, -23.3, 6), (104, -23.0, 9), M_BRANCO, C))
text_obj("placa_piscina_texto", "PISCINA", 1.2, (100.25, -23.35, 7.5), (math.radians(90), 0, 0), M_AZUL, C, font=sans_font(), extrude=0.02)
# árvores e arbustos em volta
for k in range(46):
    a = random.random() * math.tau; r = random.uniform(95, 170)
    x, y = 30 + math.cos(a) * r * 1.3, math.sin(a) * r
    if 85 < x < 160 and -30 < y < 30:
        continue
    o.append(cyl(f"arvore_tronco{k}", x, y, 0, 6, 0.8, 0.6, mat=M_TRONCO, c=C, seg=8))
    o.append(sphere(f"arvore_copa{k}", (x, y, 11), random.uniform(5, 8), M_ARBUSTO, C, sub=2, scale=(1, 1, 1.15)))
# muro de tijolo da escola ao fundo (lado -Y)
o.append(box("muro_fundo", (-200, -110, 0), (240, -108.5, 7), M_CONCRETO, C)); uv_mundo(o[-1], 10, "auto")
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA, len(C.all_objects))
