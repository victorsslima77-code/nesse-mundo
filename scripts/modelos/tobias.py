"""TOBIAS, o bibliotecário ("O roteirista que não morreu"): avatar R6 de blocos, senhor de pele clara rosada com cardigã
mostarda aberto em V (camisa creme, botões, bolsos, barra canelada), mangas com cotoveleiras de camurça, gravata-borboleta
vinho, calça social cinza com vinco, sapatos de couro marrom e óculos redondos de aro dourado (`oculos`, osso cabeca).
SEM cabelo: use o cabelo de destaque `franja_lateral` grisalho de `cabelos_destaque`. Mesmos ossos e faixa de rosto do
protagonista. Texturas: python scripts/modelos/tobias_texturas.py (gera biblioteca/texturas/tobias/)."""
NOME, NOME_COLECAO = "tobias", "PERSONAGEM_TOBIAS"
import os
_D = os.path.dirname(os.path.abspath(__file__))
_M = _D if os.path.exists(os.path.join(_D, "_cab.py")) else os.path.join(os.path.dirname(_D), "modelos")
exec(open(os.path.join(_M, "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(_M, "_avatar_r6.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "tobias")
M_PELE = mat_flat("tob_pele", (0.86, 0.64, 0.53), rough=0.62)
M_ROSTO = mat_flat("tob_rosto", (1, 1, 1), rough=0.62)
M_SAPATO = mat_flat("tob_sapato", (0.25, 0.13, 0.06), rough=0.4, coat=0.3)
M_SOLA = mat_flat("tob_sola", (0.05, 0.04, 0.03), rough=0.8)
M_GRAVATA = mat_flat("tob_gravata", (0.45, 0.06, 0.1), rough=0.5)
M_ARO = mat_flat("tob_oculos_aro", (0.7, 0.52, 0.2), rough=0.3, metal=0.9)
M_FRENTE = mat_tex("tob_cardiga_frente", os.path.join(TX, "frente.png"), rough=0.8)
M_COSTAS = mat_tex("tob_cardiga_costas", os.path.join(TX, "costas.png"), rough=0.8)
M_LADO = mat_tex("tob_cardiga_lado", os.path.join(TX, "lado.png"), rough=0.8)
M_MANGA = mat_tex("tob_cardiga_manga", os.path.join(TX, "manga.png"), rough=0.8)
M_MANGA_F = mat_tex("tob_cardiga_manga_frente", os.path.join(TX, "manga_frente.png"), rough=0.8)
M_CALCA = mat_tex("tob_calca", os.path.join(TX, "calca.png"), rough=0.75)
M_CALCA_L = mat_tex("tob_calca_lado", os.path.join(TX, "calca_lado.png"), rough=0.75)
M_CARDIGA = mat_flat("tob_cardiga_liso", (0.36, 0.2, 0.05), rough=0.8)
M_CALCA_LISO = mat_flat("tob_calca_liso", (0.12, 0.12, 0.135), rough=0.75)


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO),
                              {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_LADO, "topo": M_CARDIGA})
    # gravata-borboleta: dois triângulos e o nó
    from mathutils import Matrix
    gv = []
    for s in (1, -1):
        bm = bmesh.new()
        a = bm.verts.new((0, -0.56, 3.78)); b = bm.verts.new((s * 0.3, -0.56, 3.92)); c = bm.verts.new((s * 0.3, -0.56, 3.62))
        a2 = bm.verts.new((0, -0.64, 3.78)); b2 = bm.verts.new((s * 0.3, -0.62, 3.92)); c2 = bm.verts.new((s * 0.3, -0.62, 3.62))
        for f in ((a, b, c), (a2, c2, b2), (a, a2, b2, b), (b, b2, c2, c), (c, c2, a2, a)):
            bm.faces.new(f)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        gv.append(mesh_obj(f"gv_{s}", bm, M_GRAVATA, C))
    gv.append(bloco("gv_no", (-0.08, -0.66, 3.7), (0.08, -0.55, 3.86), M_GRAVATA, 0.03))
    o["gravata"] = join(gv, "gravata")
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.49, 0.45), (x1, 0.49, Z_QUADRIL),
                                         {"frente": M_CALCA, "costas": M_CALCA, "lado": M_CALCA_L, "topo": M_CALCA_LISO}, 0.1)
        sap = bloco(f"sapato_c_{lado}", (min(0, s) * 1.0, -0.66, 0.1), (max(0, s) * 1.0, 0.5, 0.55), M_SAPATO, 0.14)
        sola = bloco(f"sola_{lado}", (min(0, s) * 1.02, -0.7, 0.0), (max(0, s) * 1.02, 0.52, 0.12), M_SOLA, 0.04)
        o[f"sapato_{lado}"] = join([sap, sola], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        manga = bloco_faces(f"manga_{lado}", (ax0, -0.5, 2.42), (ax1, 0.5, Z_OMBRO),
                            {"frente": M_MANGA_F, "costas": M_MANGA, "lado": M_MANGA, "topo": M_CARDIGA}, 0.1)
        mao = bloco(f"mao_{lado}", (ax0 + s * 0.04, -0.46, 1.95), (ax1 - s * 0.04, 0.46, 2.45), M_PELE, 0.12)
        o[f"braco_{lado}"] = join([manga, mao], f"braco_{lado}")
    cabeca_padrao(o, M_PELE, M_ROSTO)
    # óculos redondos: aros em volta dos olhos (centro z 4,88, ±17°), ponte e hastes até as orelhas
    R0, ZC, RA = CAB_R + 0.06, 4.88, 0.2
    pec = []
    for s in (1, -1):
        ang = math.radians(17) * s
        cx, cy = R0 * math.sin(ang), -R0 * math.cos(ang)
        tx, ty = math.cos(ang), math.sin(ang)  # tangente horizontal
        pts = [(cx + tx * RA * math.cos(a), cy + ty * RA * math.cos(a), ZC + RA * math.sin(a)) for a in [i * math.tau / 32 for i in range(33)]]
        pec.append(tube(f"aro_{s}", pts, 0.028, M_ARO, C, res=6))
        ea = math.radians(17 + 16) * s
        p0 = (R0 * math.sin(ea), -R0 * math.cos(ea), ZC + 0.04)
        hast = [(p0[0], p0[1], p0[2])]
        for k in range(1, 7):
            a = ea + s * math.radians(9 * k)
            hast.append(((CAB_R + 0.035) * math.sin(a), -(CAB_R + 0.035) * math.cos(a), ZC + 0.04))
        pec.append(tube(f"haste_{s}", hast, 0.024, M_ARO, C, res=6))
    a1 = math.radians(17 - 12)
    pec.append(tube("ponte", [(R0 * math.sin(a1), -R0 * math.cos(a1), ZC + 0.06), (0, -R0 - 0.02, ZC + 0.1), (-R0 * math.sin(a1), -R0 * math.cos(a1), ZC + 0.06)], 0.025, M_ARO, C, res=6))
    dg = bpy.context.evaluated_depsgraph_get(); novos = []
    for p in pec:
        me = bpy.data.meshes.new_from_object(p.evaluated_get(dg), depsgraph=dg); n = bpy.data.objects.new("t", me); C.objects.link(n); novos.append(n)
    for p in pec:
        bpy.data.objects.remove(p, do_unlink=True)
    o["oculos"] = join(novos, "oculos")
    return o


objs = construir()
esqueleto(objs, "tobias", {"gravata": "tronco", "oculos": "cabeca"})
fim("Personagens", "Tobias, o bibliotecário: cardigã mostarda aberto com cotoveleiras, camisa creme, gravata-borboleta vinho, calça social cinza, sapatos marrons e óculos redondos dourados (oculos, osso cabeca). Sem cabelo: use franja_lateral grisalho de cabelos_destaque.", ("personagem", "bibliotecario", "antagonista", "avatar"))
