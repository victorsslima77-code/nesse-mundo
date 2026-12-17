"""GIGANTE DE NEVE: gigante de pedra e neve (~118 de altura em pé, 22x o avatar), feito de blocos orgânicos
deformados por ruído: rocha fotográfica (rock_face_03) nas faces íngremes e neve (snow_02) nas voltadas para cima.
Rosto: sobrancelha de rocha com pingentes, olhos de gelo brilhante (gig_olho), pálpebras móveis (palpebra_e/d,
giram no eixo X para abrir), nariz de rocha, boca em fenda (gig_boca). Mãos com 4 dedos grossos.
Esqueleto 'rig_gigante' com os mesmos nomes do avatar + antebraco_e/d e mao_e/d:
raiz, quadril (z 50), tronco, cabeca (pescoço z 96), braco_e/d (ombro z 90), antebraco_e/d (cotovelo z 62),
mao_e/d (pulso z 36), perna_e/d. Frente -Y no Blender (= +Z no three.js).
Uso: python3.11 scripts/modelos/gigante_neve.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "gigante_neve"
NOME_COLECAO = "PERSONAGEM_GIGANTE_NEVE"
CATALOGO = "Personagens"
DESCRICAO = "Gigante de pedra e neve (~118 de altura), rosto com olhos de gelo e pálpebras móveis, esqueleto com cotovelos e mãos."
TAGS = ("personagem", "gigante", "neve", "montanha", "natal", "criatura")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=True)
C = coll(NOME_COLECAO)

M_NEVE = mat_foto("gig_neve", "snow_02", rough=0.7, tint=(0.95, 0.97, 1.0), normal=0.9)
M_ROCHA = mat_foto("gig_rocha", "rocha_cinza", rough=0.85, tint=(0.85, 0.87, 0.92), normal=1.2)
M_OLHO = mat_flat("gig_olho", (0.55, 0.85, 1.0), rough=0.2, emit=(0.45, 0.8, 1.0), emit_str=1.4)
M_PUPILA = mat_flat("gig_pupila", (0.02, 0.06, 0.12), rough=0.3)
M_BOCA = mat_flat("gig_boca", (0.04, 0.05, 0.08), rough=0.9)
M_GELO = mat_flat("gig_gelo", (0.7, 0.88, 1.0), rough=0.05, alpha=0.7)
MATS = [M_NEVE, M_ROCHA]

Z_QUADRIL, Z_OMBRO, Z_PESCOCO, Z_COTOVELO, Z_PULSO = 50.0, 90.0, 96.0, 62.0, 36.0


def pedra(name, loc, raio, escala, seed, amp=0.13, sub=5, limiar=0.42):
    """Bloco orgânico: superelipsoide (estilo de blocos, cantos arredondados) + ruído de rocha.
    Neve onde a direção ORIGINAL da superfície aponta para cima (+ ruído de baixa frequência): manchas contínuas,
    sem triângulos soltos. limiar menor = mais neve."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    base = {}
    for v in bm.verts:
        d = v.co.normalized()
        e = 0.6
        sx = math.copysign(abs(d.x) ** e, d.x); sy = math.copysign(abs(d.y) ** e, d.y); sz = math.copysign(abs(d.z) ** e, d.z)
        p = Vector((sx, sy, sz))
        n1 = ruido(d * 2.5, 1.0, 5, seed)
        n2 = abs(ruido(d * 7.0, 1.0, 2, seed + 3))
        k = 1 + amp * (0.8 * n1 - 0.5 * n2)
        v.co = Vector((p.x * escala[0], p.y * escala[1], p.z * escala[2])) * raio * k + Vector(loc)
        base[v.index] = d.z + 0.35 * ruido(d * 1.6, 1.0, 2, seed + 9)
    bm.verts.index_update()
    neve = set()
    for f in bm.faces:
        if sum(base[v.index] for v in f.verts) / len(f.verts) > limiar:
            neve.add(f.index)
    ob = mesh_obj(name, bm, MATS, C, smooth=True)
    for p in ob.data.polygons:
        p.material_index = 0 if p.index in neve else 1
    uv_caixa(ob, 26)
    return ob


def juntar(objs, nome):
    return join([o for o in objs if o], nome)


def construir():
    o = {}
    # pernas (quase escondidas na neve quando preso)
    for lado, s in (("e", 1), ("d", -1)):
        o[f"perna_{lado}"] = juntar([
            pedra(f"coxa_{lado}", (s * 14, 0, 38), 1, (11, 11, 14), 10 + s),
            pedra(f"canela_{lado}", (s * 14.5, -1, 15), 1, (10, 10.5, 13), 20 + s),
            pedra(f"pe_{lado}", (s * 15, -6, 3.5), 1, (11, 15, 5), 30 + s, limiar=0.3)], f"perna_{lado}")
    # tronco: peito largo + barriga + ombros
    o["tronco"] = juntar([
        pedra("peito", (0, 0, 76), 1, (30, 17, 17), 1),
        pedra("barriga", (0, -1, 56), 1, (25, 15, 11), 2),
        pedra("ombro_e", (25, 0, 86), 1, (11, 12, 9), 3),
        pedra("ombro_d", (-25, 0, 86), 1, (11, 12, 9), 4),
        pedra("costas_pedra", (8, 13, 82), 1, (12, 6, 10), 5),
        pedra("peito_pedra", (-9, -15, 74), 1, (8, 4, 7), 6, amp=0.25)], "tronco")
    # braços
    for lado, s in (("e", 1), ("d", -1)):
        o[f"braco_{lado}"] = pedra(f"braco_{lado}", (s * 36, 0, 77), 1, (8.5, 9, 15), 40 + s)
        o[f"antebraco_{lado}"] = pedra(f"antebraco_{lado}", (s * 37, -1, 49), 1, (8, 8.5, 14), 50 + s)
        dedos = [pedra(f"palma_{lado}", (s * 37.5, -2, 30), 1, (9.5, 7.5, 8), 60 + s, limiar=0.3)]
        for k in range(4):
            dx = s * 37.5 + (k - 1.5) * 4.4 * s
            dedos.append(pedra(f"dedo_{lado}{k}", (dx, -4.5, 19.5), 1, (2.3, 2.6, 5.2), 70 + k + s * 9, amp=0.12, sub=4, limiar=0.3))
        dedos.append(pedra(f"polegar_{lado}", (s * 31.5, -7.5, 27), 1, (2.4, 2.5, 4.6), 80 + s, amp=0.12, sub=4, limiar=0.3))
        o[f"mao_{lado}"] = juntar(dedos, f"mao_{lado}")
    # cabeça
    cz = 108
    cab = [pedra("cranio", (0, 0, cz), 1, (14, 12.5, 12.5), 100, amp=0.12),
           pedra("queixo", (0, -4, cz - 10), 1, (11, 8, 5), 101, amp=0.14),
           pedra("bochecha_e", (8.5, -8.5, cz - 4), 1, (4.5, 3.5, 4), 102, amp=0.15, sub=4),
           pedra("bochecha_d", (-8.5, -8.5, cz - 4), 1, (4.5, 3.5, 4), 103, amp=0.15, sub=4),
           pedra("nariz", (0, -13.2, cz - 1.5), 1, (2.8, 3.2, 4.2), 104, amp=0.2, sub=4, limiar=0.55),
           pedra("sobrancelha", (0, -11.2, cz + 5.2), 1, (13.5, 3.4, 2.4), 105, amp=0.22, sub=4, limiar=0.25),
           pedra("neve_topo", (0, 1, cz + 11), 1, (12, 11, 3.2), 106, amp=0.1, sub=4, limiar=-1)]
    o["cabeca"] = juntar(cab, "cabeca")
    # pingentes na sobrancelha e no queixo
    o["pingentes"] = juntar([pingentes("ping_sobr", -12, 12, -13.4, cz + 3.6, M_GELO, C, n=16, comp=(0.8, 2.8), raio=0.45, seed=3),
                             pingentes("ping_queixo", -8, 8, -11.3, cz - 12.5, M_GELO, C, n=11, comp=(1.2, 4.0), raio=0.55, seed=4)], "pingentes")
    # olhos (afundados) + pupilas
    olhos = []
    for lado, s in (("e", 1), ("d", -1)):
        olhos.append(sphere(f"olho_{lado}", (s * 5.4, -10.6, cz + 1.6), 2.6, M_OLHO, C, sub=3, scale=(1.15, 0.6, 0.85)))
        olhos.append(sphere(f"pupila_{lado}", (s * 5.2, -12.0, cz + 1.4), 1.0, M_PUPILA, C, sub=3, scale=(1, 0.4, 1.15)))
    o["olhos"] = juntar(olhos, "olhos")
    # pálpebras: meia-casca de pedra/neve (fechadas cobrindo o olho; giram em X em volta do canto de cima)
    for lado, s in (("e", 1), ("d", -1)):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=1.0)
        for v in bm.verts:
            v.co = Vector((v.co.x * 3.3, v.co.y * 1.9, v.co.z * 2.6))
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0.25], context="VERTS")
        for v in bm.verts:
            v.co += Vector((s * 5.4, -10.5, cz + 1.6))
        pb = mesh_obj(f"palpebra_{lado}", bm, MATS, C, smooth=True)
        mat_por_normal(pb, 0.3); uv_caixa(pb, 26)
        o[f"palpebra_{lado}"] = pb
    # boca: fenda escura
    o["boca"] = sphere("boca", (0, -10.6, cz - 6.6), 1.0, M_BOCA, C, sub=3, scale=(6.0, 1.4, 1.1))
    return o


def esqueleto(objs):
    arm = bpy.data.armatures.new("esqueleto_gigante")
    rig = bpy.data.objects.new("rig_gigante", arm)
    C.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.edit_bones
    def osso(nome, cab, cauda, pai=None):
        b = eb.new(nome); b.head, b.tail = Vector(cab), Vector(cauda)
        if pai: b.parent = eb[pai]
    osso("raiz", (0, 0, 0), (0, 10, 0))
    osso("quadril", (0, 0, Z_QUADRIL), (0, 0, Z_QUADRIL + 8), "raiz")
    osso("tronco", (0, 0, Z_QUADRIL), (0, 0, Z_OMBRO), "quadril")
    osso("cabeca", (0, 0, Z_PESCOCO), (0, 0, 122), "tronco")
    for lado, s in (("e", 1), ("d", -1)):
        osso(f"palpebra_{lado}", (s * 5.4, -9.0, 108 + 3.6), (s * 5.4, -14, 108 + 3.6), "cabeca")
        osso(f"braco_{lado}", (s * 34, 0, Z_OMBRO - 4), (s * 36, 0, Z_COTOVELO), "tronco")
        osso(f"antebraco_{lado}", (s * 36, 0, Z_COTOVELO), (s * 37, 0, Z_PULSO), f"braco_{lado}")
        osso(f"mao_{lado}", (s * 37, 0, Z_PULSO), (s * 37.5, -2, 18), f"antebraco_{lado}")
        osso(f"perna_{lado}", (s * 14, 0, Z_QUADRIL), (s * 14.5, 0, 2), "quadril")
    bpy.ops.object.mode_set(mode="OBJECT")
    liga = {"tronco": "tronco", "cabeca": "cabeca", "olhos": "cabeca", "boca": "cabeca", "pingentes": "cabeca"}
    for lado in ("e", "d"):
        liga.update({f"braco_{lado}": f"braco_{lado}", f"antebraco_{lado}": f"antebraco_{lado}", f"mao_{lado}": f"mao_{lado}",
                     f"perna_{lado}": f"perna_{lado}", f"palpebra_{lado}": f"palpebra_{lado}"})
    bpy.context.view_layer.update()
    for nome, on in liga.items():
        ob = objs[nome]; mw = ob.matrix_world.copy()
        ob.parent = rig; ob.parent_type = "BONE"; ob.parent_bone = on
        bpy.context.view_layer.update(); ob.matrix_world = mw
    return rig


objs = construir()
esqueleto(objs)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
