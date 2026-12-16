"""PADRE da vila (reutilizável como monge): avatar R6 de blocos com hábito marrom (traços pintados na peça), capuz abaixado,
mangas largas, barriga discreta, corda na cintura com nó, crucifixo de madeira, sandálias, careca com cabelo branco só dos lados.
O hábito desce pelas pernas (cada metade da saia acompanha uma perna, para andar). `livro` (osso braco_e) pode ser escondido.
Mesmos ossos e faixa de rosto do protagonista. Uso: blender -b --factory-startup --python scripts/modelos/padre.py"""
NOME, NOME_COLECAO = "padre", "PERSONAGEM_PADRE"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
import random
from mathutils import Matrix
_s = open(os.path.join(SCRIPTS, "modelos", "cabelos_destaque.py"), encoding="utf-8").read().replace("esp * (0.4 + 0.6 * (1 - t))", "esp * (0.10 + 0.90 * (1 - t) ** 0.75)")
exec(_s.split("# cabeça padrão", 1)[1].split("\n", 1)[1].split("# ---------------- estilos", 1)[0])
exec(open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "padre")
def T(n): return mat_tex(f"pad_{n}", os.path.join(TX, n + ".png"), rough=0.8)
M_F, M_C, M_L, M_MG, M_S = [T(n) for n in ("frente", "costas", "lado", "manga", "saia")]
M_HAB = mat_flat("pad_habito", (0.162, 0.072, 0.032), rough=0.8); M_HAB2 = mat_flat("pad_habito_claro", (0.24, 0.112, 0.048), rough=0.8)
M_PELE = mat_flat("pad_pele", (0.76, 0.46, 0.31), rough=0.62); M_CAB = mat_flat("pad_cabelo", (0.74, 0.72, 0.68), rough=0.6)
M_CORDA = mat_flat("pad_corda", (0.66, 0.54, 0.34), rough=0.85); M_MAD = mat_flat("pad_madeira", (0.13, 0.055, 0.022), rough=0.55); M_COURO = mat_flat("pad_couro", (0.18, 0.085, 0.04), rough=0.6)
M_PAPEL = mat_flat("pad_papel", (0.80, 0.72, 0.55), rough=0.8); M_OURO = mat_flat("pad_ouro", (0.75, 0.50, 0.14), rough=0.35, metal=0.8)


def construir():
    o = {}
    o["tronco"] = bloco_faces("tronco", (-1, -0.54, Z_QUADRIL), (1, 0.5, Z_OMBRO), {"frente": M_F, "costas": M_C, "lado": M_L, "topo": M_HAB})
    o["corda"] = join([bloco("c0", (-1.05, -0.60, 2.16), (1.05, 0.56, 2.30), M_CORDA, 0.06), sphere("c1", (0.42, -0.64, 2.22), 0.13, M_CORDA, C, sub=2)] +
                      [cyl(f"c{k}", x, -0.66, z, 2.2, 0.05, mat=M_CORDA, c=C, seg=10) for k, (x, z) in enumerate(((0.36, 1.25), (0.50, 1.05)), 2)] + [sphere(f"cn{k}", (x, -0.66, z), 0.085, M_CORDA, C, sub=2) for k, (x, z) in enumerate(((0.36, 1.25), (0.50, 1.05)))], "corda")
    cr = [bloco("x0", (-0.055, -0.66, 2.78), (0.055, -0.57, 3.26), M_MAD, 0.02), bloco("x1", (-0.17, -0.655, 3.03), (0.17, -0.575, 3.13), M_MAD, 0.02)]
    for s in (1, -1):
        for k in range(7):
            t = k / 6; cr.append(sphere(f"ct{s}{k}", (s * (0.05 + 0.48 * t ** 0.8), -0.585 + 0.02 * t, 3.28 + 0.68 * t), 0.045, M_MAD, C, sub=1))
    o["crucifixo"] = join(cr, "crucifixo")
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.0, s * 1.02))
        o[f"perna_{lado}"] = bloco_faces(f"perna_{lado}", (x0, -0.58, 0.34), (x1, 0.56, Z_QUADRIL + 0.16), {"frente": M_S, "costas": M_S, "lado": M_S, "topo": M_HAB}, 0.08)
        o[f"sapato_{lado}"] = join([bloco(f"pe_{lado}", (x0 + 0.10, -0.66, 0.10), (x1 - 0.10, 0.40, 0.44), M_PELE, 0.12), bloco(f"sl_{lado}", (x0 + 0.05, -0.74, 0.0), (x1 - 0.05, 0.46, 0.12), M_COURO, 0.04),
                                    bloco(f"t1_{lado}", (x0 + 0.07, -0.52, 0.10), (x1 - 0.07, -0.36, 0.48), M_COURO, 0.03), bloco(f"t2_{lado}", (x0 + 0.07, -0.16, 0.10), (x1 - 0.07, 0.0, 0.48), M_COURO, 0.03)], f"sapato_{lado}")
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        mg = bloco_faces(f"mg_{lado}", (ax0 - 0.04, -0.56, 2.42), (ax1 + 0.04, 0.56, Z_OMBRO), {"frente": M_MG, "costas": M_MG, "lado": M_MG, "topo": M_HAB}, 0.1)
        bo = bloco(f"bo_{lado}", (ax0 - 0.10, -0.64, 2.34), (ax1 + 0.10, 0.64, 2.62), M_HAB2, 0.09)
        mao = bloco(f"mao_{lado}", (ax0 + 0.07, -0.42, 1.92), (ax1 - 0.07, 0.42, 2.44), M_PELE, 0.13)
        o[f"braco_{lado}"] = join([mg, bo, mao], f"braco_{lado}")
    # capuz abaixado: gola em anel grossa + bolsa atrás
    bm = bmesh.new(); n, sg, R_ = 40, 12, []
    for i in range(n):
        a = math.tau * i / n; at = max(0, -math.cos(a)) ; r = 0.80 + 0.06 * at; g_ = 0.10 + 0.15 * at
        c_ = Vector((r * math.sin(a), -r * math.cos(a) * 0.92 + 0.02, 3.99 + 0.13 * at)); e = Vector((math.sin(a), -math.cos(a), 0))
        R_.append([bm.verts.new(c_ + e * (g_ * math.cos(math.tau * k / sg)) + Vector((0, 0, g_ * 0.85 * math.sin(math.tau * k / sg)))) for k in range(sg)])
    for i in range(n):
        for k in range(sg): bm.faces.new((R_[i][k], R_[(i + 1) % n][k], R_[(i + 1) % n][(k + 1) % sg], R_[i][(k + 1) % sg]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o["capuz"] = join([mesh_obj("cz", bm, M_HAB2, C, smooth=True), sphere("cb", (0, 0.72, 3.72), 0.5, M_HAB2, C, sub=3, scale=(1.35, 0.62, 1.0))], "capuz")
    cabeca_padrao(o, M_PELE, None); mr = material_rosto("pad_rosto"); o["rosto"].data.materials.clear(); o["rosto"].data.materials.append(mr); aplicar_expressao(mr, "confuso")
    # cabelo branco só dos lados e atrás, abaixo do topo liso; duas mechas rebeldes
    rnd = random.Random(6); tf = []
    for z, a0, a1, r_, rr in ((4.60, 84, 276, 0.70, 0.27), (4.88, 80, 280, 0.71, 0.27)):      # tufos fofos e sobrepostos
        q = int((a1 - a0) / 21)
        for i in range(q + 1):
            aa = math.radians(a0 + (a1 - a0) * i / q); k = rr * rnd.uniform(0.9, 1.15)
            tf.append(sphere(f"tf{z}{i}", (r_ * math.sin(aa), -r_ * math.cos(aa), z + J(rnd, 0.02)), k, M_CAB, C, sub=3, scale=(1, 1, 0.92)))
    o["cabelo"] = join(tf, "cabelo")
    lv = [bloco("l0", (1.16, -1.06, 1.80), (1.84, -0.42, 1.88), M_COURO, 0.02), bloco("l1", (1.16, -1.06, 2.10), (1.84, -0.42, 2.18), M_COURO, 0.02), bloco("l2", (1.19, -1.03, 1.87), (1.81, -0.45, 2.11), M_PAPEL, 0.02), bloco("l3", (1.16, -0.46, 1.80), (1.84, -0.40, 2.18), M_COURO, 0.02), bloco("l4", (1.46, -0.84, 2.175), (1.54, -0.60, 2.195), M_OURO, 0.0), bloco("l5", (1.40, -0.75, 2.175), (1.60, -0.69, 2.195), M_OURO, 0.0)]
    o["livro"] = join(lv, "livro")
    return o


objs = construir()
esqueleto(objs, "padre", {"cabelo": "cabeca", "capuz": "tronco", "corda": "quadril", "crucifixo": "tronco", "livro": "braco_e"})
fim("Personagens", "Padre de vila antiga: hábito marrom com capuz abaixado, corda na cintura, crucifixo, sandálias, careca com cabelo branco dos lados e livro.", ("personagem", "padre", "coadjuvante", "avatar", "medieval"))
