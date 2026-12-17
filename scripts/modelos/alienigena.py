"""ALIENÍGENA (episódio "O dia que se repete há 100 anos"): criança alienígena de design próprio, avatar R6 com os
mesmos ossos do protagonista. Pele lilás lisa, cabeça maior (1,25x da padrão), olhos enormes 3D pretos e brilhantes
(`olho_e/d` + `brilho_olho_e/d`), duas antenas com bolinha luminosa (`antena_e/d`), mãos de 4 dedos (`mao_e/d`),
pijama azul-claro de estrelas e planetas com traços pintados na peça e pantufas rosa.
Rosto: faixa `rosto` (UV do kit, escalada com a cabeça) só com a camada `boca` do kit (e visemas); os olhos são 3D,
então NÃO aplique camadas de olhos nem sobrancelhas. Piscar = escalar `olho_e/d` em Z no three.js.
Uso: blender -b --factory-startup --python scripts/modelos/alienigena.py"""
NOME, NOME_COLECAO = "alienigena", "PERSONAGEM_ALIENIGENA"
import os
_D = os.path.dirname(os.path.abspath(__file__))
_CAB = os.path.join(_D, "_cab.py") if os.path.exists(os.path.join(_D, "_cab.py")) else os.path.join(os.path.dirname(_D), "modelos", "_cab.py")
exec(open(_CAB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read())
from mathutils import Matrix
TX = os.path.join(ROOT, "biblioteca", "texturas", "alienigena")
ESC = 1.25   # cabeça 25% maior

M_PELE = mat_flat("ali_pele", (0.58, 0.36, 0.92), rough=0.6, coat=0.08)
M_OLHO = mat_flat("ali_olho", (0.012, 0.010, 0.025), rough=0.06, coat=1.0, spec=0.9)
M_BRILHO = mat_flat("ali_brilho_olho", (1, 1, 1), rough=0.2, emit=(1, 1, 1), emit_str=3.0)
M_ANT = mat_flat("ali_antena_luz", (0.75, 1.0, 0.35), rough=0.3, emit=(0.7, 1.0, 0.3), emit_str=2.5)
M_PANT = mat_flat("ali_pantufa", (0.98, 0.62, 0.74), rough=0.75)
M_SOLA = mat_flat("ali_sola", (0.85, 0.85, 0.88), rough=0.8)
M_FRENTE = mat_tex("ali_pijama_frente", os.path.join(TX, "frente.png"), rough=0.72)
M_COSTAS = mat_tex("ali_pijama_costas", os.path.join(TX, "costas.png"), rough=0.72)
M_LADO = mat_tex("ali_pijama_lado", os.path.join(TX, "lado.png"), rough=0.72)
M_MANGA = mat_tex("ali_pijama_manga", os.path.join(TX, "manga.png"), rough=0.72)
M_CALCA = mat_tex("ali_pijama_calca", os.path.join(TX, "calca.png"), rough=0.72)
M_LISO = mat_flat("ali_pijama_liso", (0.59, 0.77, 0.94), rough=0.72)


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO),
                              {"frente": M_FRENTE, "costas": M_COSTAS, "lado": M_LADO, "topo": M_LISO})
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.49, 0.5), (x1, 0.49, Z_QUADRIL),
                                         {"frente": M_CALCA, "costas": M_CALCA, "lado": M_CALCA, "topo": M_LISO}, 0.1)
        pan = bloco(f"pantufa_{lado}", (min(0, s) + s * 0.02 * 0, -0.78, 0.1), (max(0, s), 0.52, 0.62), M_PANT, 0.22)
        sola = bloco(f"sola_{lado}", (min(0, s) * 1.02, -0.8, 0.0), (max(0, s) * 1.02, 0.54, 0.12), M_SOLA, 0.05)
        pom = sphere(f"pompom_{lado}", (s * 0.5, -0.78, 0.6), 0.2, M_PANT, C, sub=2)
        o[f"sapato_{lado}"] = join([pan, sola, pom], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        o[f"braco_{lado}"] = bloco_faces(f"braco_{lado}", (ax0, -0.49, 2.42), (ax1, 0.49, Z_OMBRO),
                                         {"frente": M_MANGA, "costas": M_MANGA, "lado": M_MANGA, "topo": M_LISO}, 0.1)
        # mão de 4 dedos: palma + 3 dedos para baixo + polegar para a frente
        cx = s * 1.5
        partes = [bloco(f"palma_{lado}", (cx - 0.44, -0.4, 2.02), (cx + 0.44, 0.4, 2.46), M_PELE, 0.12)]
        for k, dx in enumerate((-0.28, 0.0, 0.28)):
            partes.append(bloco(f"dedo_{lado}{k}", (cx + dx - 0.12, -0.13, 1.56 + 0.06 * abs(k - 1)), (cx + dx + 0.12, 0.13, 2.1), M_PELE, 0.1))
        partes.append(bloco(f"polegar_{lado}", (cx - 0.12, -0.72, 2.06), (cx + 0.12, -0.3, 2.32), M_PELE, 0.1))
        o[f"mao_{lado}"] = join(partes, f"mao_{lado}")
    cabeca_padrao(o, M_PELE, None)
    m_rosto = material_rosto("ali_rosto")
    aplicar_expressao(m_rosto, {"boca": "camadas/boca/0061.png"})
    o["rosto"].data.materials.clear(); o["rosto"].data.materials.append(m_rosto)
    T = Matrix.Translation((0, 0, CAB_Z0)) @ Matrix.Scale(ESC, 4) @ Matrix.Translation((0, 0, -CAB_Z0))
    for k in ("cabeca", "rosto"):
        o[k].data.transform(T)
    R_CAB = CAB_R * ESC
    # olhos enormes: elipsoides pretos brilhantes inclinados, fora das zonas da boca (z < 4,74)
    for lado, s in (("e", 1), ("d", -1)):
        ang = math.radians(27) * s
        r0 = R_CAB - 0.13
        cxy = (math.sin(ang) * r0, -math.cos(ang) * r0)
        ol = sphere(f"olho_{lado}", (0, 0, 0), 1.0, M_OLHO, C, sub=4, scale=(0.29, 0.2, 0.37))
        ol.location = (cxy[0], cxy[1], 5.08); ol.rotation_euler = (0, s * -0.32, ang)
        o[f"olho_{lado}"] = ol
        bri = []
        for (du, dz, rr) in ((0.09, 0.14, 0.075), (-0.08, -0.12, 0.035)):
            px = cxy[0] + math.cos(ang) * du * s + math.sin(ang) * 0.19
            py = cxy[1] + math.sin(ang) * du * s - math.cos(ang) * 0.19
            bri.append(sphere(f"bri_{lado}{du}", (px, py, 5.08 + dz), rr, M_BRILHO, C, sub=2, scale=(1, 0.5, 1)))
        o[f"brilho_olho_{lado}"] = join(bri, f"brilho_olho_{lado}")
        # antena
        h = cyl(f"haste_{lado}", 0, 0, 0, 0.95, 0.055, 0.04, M_PELE, C, seg=12)
        h.location = (s * 0.32, 0.05, CAB_Z0 + CAB_H * ESC - 0.12); h.rotation_euler = (0.18, s * 0.42, 0)
        bpy.context.view_layer.update()
        tip = h.matrix_world @ Vector((0, 0, 0.95))
        b = sphere(f"bola_{lado}", tuple(tip), 0.16, M_ANT, C, sub=3)
        bpy.context.view_layer.update()
        for ob in (h,):
            ob.data.transform(ob.matrix_basis); ob.matrix_basis = Matrix.Identity(4)
        o[f"antena_{lado}"] = join([h, b], f"antena_{lado}")
    for k in ("olho_e", "olho_d"):
        ob = o[k]; ob.data.transform(ob.matrix_basis); ob.matrix_basis = Matrix.Identity(4)
        ob.data.shade_smooth()
    return o


objs = construir()
extra = {k: "cabeca" for k in ("olho_e", "olho_d", "brilho_olho_e", "brilho_olho_d", "antena_e", "antena_d")}
extra.update({"mao_e": "braco_e", "mao_d": "braco_d"})
esqueleto(objs, "alienigena", extra)
fim("Personagens", "Criança alienígena de design próprio: pele lilás, cabeça maior, olhos enormes 3D, antenas luminosas, mãos de 4 dedos, pijama de estrelas e pantufas. Ossos do protagonista; rosto do kit só com a boca.",
    ("personagem", "alienigena", "crianca", "avatar", "pijama"))
