"""NILO (coprotagonista do episódio "Cheguei mil anos cedo demais"; reutilizável como menino franzino de vila antiga).
Avatar de blocos estreito (tronco 1,56 de largura, membros 0,70), mesmas alturas, ossos e faixa de rosto do protagonista:
use em escala 0,80 (criança). Túnica de linho remendada, cinto de corda, calça com remendo, botinas de pano.
Cabelo próprio: vinho-escuro com pontas em brasa e duas pontinhas curtas viradas para cima, como chifrinhos (malha `cabelo`,
material `nil_cabelo` com brilho `nil` nas pontas: suba o emissivo quando ele fica bravo).
OLHOS DE FOGO: troque as camadas `camadas/olhos/00NN.png` do kit por `biblioteca/texturas/nilo/olhos/00NN.png`
(mesmo número) e some a camada extra `biblioteca/texturas/nilo/labaredas.png` quando ele está com raiva.
Uso: blender -b --factory-startup --python scripts/modelos/nilo.py"""
NOME, NOME_COLECAO = "nilo", "PERSONAGEM_NILO"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
import random
from mathutils import Matrix
_s = open(os.path.join(SCRIPTS, "modelos", "cabelos_destaque.py"), encoding="utf-8").read()
_s = _s.replace("esp * (0.4 + 0.6 * (1 - t))", "esp * (0.04 + 0.96 * (1 - t) ** 0.75)")      # pontas afiadas
exec(_s.split("# cabeça padrão", 1)[1].split("\n", 1)[1].split("# ---------------- estilos", 1)[0])
exec(open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "nilo")
M_PELE = mat_flat("nil_pele", (0.74, 0.43, 0.27), rough=0.62)
M_PANO = mat_flat("nil_pano", (0.209, 0.254, 0.288), rough=0.8)
M_BOTA = mat_flat("nil_bota", (0.16, 0.095, 0.055), rough=0.8)
M_SOLA = mat_flat("nil_sola", (0.06, 0.04, 0.03), rough=0.85)
M_CORDA = mat_flat("nil_corda", (0.55, 0.42, 0.24), rough=0.85)
def T(n): return mat_tex(f"nil_{n}", os.path.join(TX, n + ".png"), rough=0.78)
M_FRENTE, M_COSTAS, M_LADO, M_MANGA, M_CALCA, M_CALCA_L = [T(n) for n in ("frente", "costas", "lado", "manga", "calca", "calca_lisa")]
LT, PT, LM = 0.78, 0.42, 0.70       # meia largura e meia profundidade do tronco; largura dos membros


def mat_cabelo():
    m = mat_tex("nil_cabelo", os.path.join(TX, "cabelo.png"), rough=0.5, spec=0.6)
    b = principled(m); t = m.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(os.path.join(TX, "cabelo_brilho.png"), check_existing=True); t.image.pack()
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 0.7
    return m


def cabelo(m):
    rnd = random.Random(11); bm = bmesh.new(); tl = bm.verts.layers.float.new("t")
    def me(pts, larg, esp, forca=1.0, **k):
        n0 = len(bm.verts); mecha(bm, pts, larg, esp, **k); bm.verts.ensure_lookup_table(); n = len(bm.verts) - n0
        aneis = max(1, (n - 1) // 8)
        for i in range(n): bm.verts[n0 + i][tl] = forca * min(1.0, (i // 8) / aneis)
    # franja curta e bagunçada (sempre acima das sobrancelhas)
    for a in range(-56, 57, 14):
        me(perfil(a + J(rnd, 4), 5.02 + rnd.uniform(0, 0.07), off=0.09, torcao=J(rnd, 16), flick=0.10, top_extra=0.05), 0.31, 0.10, 0.95)
    # laterais e nuca viradas para fora e para cima, como labaredas
    for a in range(68, 293, 16):
        me(perfil(a + J(rnd, 5), 4.36 + rnd.uniform(0, 0.2), off=0.08, flick=0.15 + rnd.uniform(0, 0.08), lift=0.10, torcao=J(rnd, 10)), 0.44, 0.15, ponta=0.8)
    for a in range(58, 303, 22):
        me(perfil(a + J(rnd, 6), 4.68 + rnd.uniform(0, 0.16), off=0.19, flick=0.16 + rnd.uniform(0, 0.08), top_extra=0.06, lift=0.12, torcao=J(rnd, 12)), 0.40, 0.14, ponta=0.8)
    # só duas pontinhas curtas viradas para cima (remetem a chifrinhos); nada mais sobe no topo
    for s in (1, -1):
        eixo = [(0.34, -0.12, 5.12), (0.47, -0.14, 5.34), (0.53, -0.17, 5.54), (0.47, -0.21, 5.74)]
        me([Vector((s * x, y, z)) for x, y, z in eixo], 0.40, 0.36, raiz=1.0, cresc=0.0, nsec=8, ponta=0.85, dens=8)
    uvl = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        for l in f.loops: l[uvl].uv = (0.5, min(0.99, max(0.01, l.vert[tl])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj("cabelo_mechas", bm, m, C, smooth=True)
    ex = [calota("nil_calota", TOP - 0.5, m), nuca("nil_nuca", 112, 248, 4.52, TOP - 0.2, m)]
    for e in ex:
        u = e.data.uv_layers.get("UVMap") or e.data.uv_layers.new(name="UVMap")
        for d in u.data: d.uv = (0.5, 0.06)
    return join([ob] + ex, "cabelo")


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-LT, -PT, Z_QUADRIL), (LT, PT, Z_OMBRO), {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_LADO, "topo": M_PANO})
    # saia da túnica (passa um pouco do cinto) + cinto de corda com nó
    saia = [bloco("saia_f", (-LT - 0.03, -PT - 0.06, 1.72), (LT + 0.03, -PT + 0.02, 2.2), M_PANO, 0.03), bloco("saia_t", (-LT - 0.03, PT - 0.02, 1.72), (LT + 0.03, PT + 0.06, 2.2), M_PANO, 0.03)]
    o["saia"] = join(saia, "saia")
    corda = []
    for k, z in enumerate((2.2, 2.3)):
        corda.append(bloco(f"corda_{k}", (-LT - 0.06, -PT - 0.09, z - 0.05), (LT + 0.06, PT + 0.09, z + 0.05), M_CORDA, 0.045))
    corda.append(sphere("corda_no", (-0.26, -PT - 0.13, 2.24), 0.11, M_CORDA, C, sub=2))
    for dx, z in ((-0.33, 1.82), (-0.2, 1.9)): corda.append(cyl(f"corda_p{z}", dx, -PT - 0.12, z, 2.22, 0.045, 0.04, mat=M_CORDA, c=C, seg=10))
    o["cinto"] = join(corda, "cinto")
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.02, s * (0.02 + LM + 0.04)))
        fr = M_CALCA if lado == "e" else M_CALCA_L
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.38, 0.5), (x1, 0.38, Z_QUADRIL), {"frente": fr, "costas": M_CALCA_L, "lado": M_CALCA_L, "topo": M_CALCA_L}, 0.1)
        o[f"sapato_{lado}"] = join([bloco(f"bota_{lado}", (x0 - 0.02, -0.54, 0.08), (x1 + 0.02, 0.42, 0.50), M_BOTA, 0.14),
                                    bloco(f"cano_{lado}", (x0 - 0.03, -0.42, 0.44), (x1 + 0.03, 0.42, 0.74), M_BOTA, 0.08),
                                    bloco(f"tira_{lado}", (x0 - 0.05, -0.45, 0.56), (x1 + 0.05, 0.45, 0.64), M_CORDA, 0.03),
                                    bloco(f"sola_{lado}", (x0 - 0.03, -0.56, 0.0), (x1 + 0.03, 0.44, 0.1), M_SOLA, 0.03)], f"sapato_{lado}")
        ax0, ax1 = sorted((s * (LT + 0.02), s * (LT + 0.02 + LM)))
        manga = bloco_faces(f"manga_{lado}", (ax0 - 0.03, -0.39, 2.98), (ax1 + 0.03, 0.39, Z_OMBRO), {"frente": M_MANGA, "costas": M_MANGA, "lado": M_MANGA, "topo": M_PANO}, 0.1)
        pele = bloco(f"pele_{lado}", (ax0 + 0.05, -0.31, 1.96), (ax1 - 0.05, 0.31, 3.05), M_PELE, 0.12)
        faixa = bloco(f"faixa_{lado}", (ax0 + 0.02, -0.34, 2.36), (ax1 - 0.02, 0.34, 2.6), M_CORDA, 0.04) if lado == "d" else None
        o[f"braco_{lado}"] = join([x for x in (manga, pele, faixa) if x], f"braco_{lado}")
    cabeca_padrao(o, M_PELE, None)
    mr = material_rosto("nil_rosto"); o["rosto"].data.materials.clear(); o["rosto"].data.materials.append(mr)
    d = dict(expressoes_json()["presets"]["sorriso"]); d["olhos"] = os.path.join(TX, "olhos", os.path.basename(d["olhos"])); aplicar_expressao(mr, d)
    o["cabelo"] = cabelo(mat_cabelo())
    return o


objs = construir()
_src = open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read()
_e = "def esqueleto" + _src.split("def esqueleto", 1)[1]
exec(_e.replace("s * 1.5", f"s * {LT + 0.02 + LM / 2:.3f}").replace("s * 0.5", "s * 0.39"))       # pivôs no meio dos membros finos
esqueleto(objs, "nilo", {"cabelo": "cabeca", "cinto": "quadril", "saia": "quadril"})
fim("Personagens", "Nilo: menino franzino de vila antiga, túnica remendada, cabelo vinho com pontas em brasa e mechas em forma de chifrinhos, olhos de fogo.", ("personagem", "crianca", "coadjuvante", "avatar", "fogo"))
