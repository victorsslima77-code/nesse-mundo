"""ESTÁTUAS-RETRATO (episódio "Não acredite nas estátuas"): mesmo gerador das estatuas_pedra (scripts/modelos/estatuas_pedra.py),
com dois cabelos novos esculpidos: `estatua_pai` (cabelo repicado, rosto triste) e `estatua_leo_inacabada` (cabelo espetado
do protagonista + curativo na bochecha, pernas e quadril ainda presos num bloco bruto, com lascas no pedestal).
Frente para -Y, origem no centro do pedestal; pai em x 0, Léo em x 9."""
import os
_D = os.path.dirname(os.path.abspath(__file__))
_SCRIPTS = _D if os.path.basename(_D) == "scripts" else os.path.dirname(_D)
_src = open(os.path.join(_SCRIPTS, "modelos", "estatuas_pedra.py"), encoding="utf-8").read()
_src = _src[:_src.index("\nxs = 0.0")]
_src = _src.replace('NOME = "estatuas_pedra"', 'NOME = "estatuas_retrato"').replace('NOME_COLECAO = "PROP_ESTATUAS_PEDRA"', 'NOME_COLECAO = "PROP_ESTATUAS_RETRATO"')
_src = _src.replace('os.path.join(ROOT, "biblioteca", NOME + ".blend")', 'os.path.join(ROOT, "biblioteca", NOME + ".blend")')
__file__ = os.path.join(_SCRIPTS, "modelos", "estatuas_pedra.py")
exec(_src)

DESCRICAO = "Estátuas-retrato de pedra: o pai (cabelo repicado) e o Léo inacabado (cabelo espetado, curativo, base em bloco bruto)."
TAGS = ("estatua", "pedra", "retrato", "pai", "leo", "inacabada")
_cabelo_base = cabelo


def _cone(P, Mcab, loc, r, h, tilt, nome):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=r, radius2=0.02, depth=h)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    gasto(bm, 0.02, 5.0, hash(nome) % 50)
    M = Mcab @ Matrix.Translation(loc) @ Euler(tilt).to_matrix().to_4x4()
    P.append(para_obj(nome, bm, M_PEDRA, M))


def cabelo(P, Mcab, tipo):
    if tipo == "espetado_leo":
        # malha real do cabelo do protagonista (biblioteca/protagonista.blend), convertida em pedra
        with bpy.data.libraries.load(os.path.join(ROOT, "biblioteca", "protagonista.blend"), link=False) as (src_, dst_):
            dst_.objects = ["cabelo", "cabeca"]
        cab_o, cabeca_o = dst_.objects
        dg = bpy.context.evaluated_depsgraph_get()
        z0 = min((cabeca_o.matrix_world @ v.co).z for v in cabeca_o.data.vertices)
        cx = sum((cabeca_o.matrix_world @ v.co).x for v in cabeca_o.data.vertices) / len(cabeca_o.data.vertices)
        cy = sum((cabeca_o.matrix_world @ v.co).y for v in cabeca_o.data.vertices) / len(cabeca_o.data.vertices)
        bm = bmesh.new(); bm.from_mesh(cab_o.data)
        bm.transform(Matrix.Translation((-cx, -cy, -z0)) @ cab_o.matrix_world)
        gasto(bm, 0.015, 5.0, 4)
        P.append(para_obj("cabelo_leo", bm, M_PEDRA, Mcab))
        for o in (cab_o, cabeca_o):
            bpy.data.objects.remove(o)
        return
    if tipo == "repicado_pai":
        _cabelo_base(P, Mcab, "curto")
        for k in range(9):                    # mechas em cunha descendo pelas laterais e pela nuca (fora da faixa do rosto)
            a = math.radians(-60 + 300 * k / 8 + 90)
            if abs(math.degrees(math.atan2(math.sin(a), math.cos(a))) + 90) < 40:
                continue
            x, y = 0.78 * math.cos(a), 0.78 * math.sin(a)
            _cone(P, Mcab, (x, y, 1.3), 0.26, 0.6, (math.pi + math.radians(15) * math.sin(a), -math.radians(15) * math.cos(a), 0), f"cabelo_mecha{k}")
        for k, x in enumerate((-0.32, -0.08, 0.16, 0.38)):    # franja curta, acima das sobrancelhas
            _cone(P, Mcab, (x, -0.66, 1.34), 0.16, 0.3, (math.radians(200), math.radians(12 * (x * 3)), 0), f"cabelo_franja{k}")
        return
    _cabelo_base(P, Mcab, tipo)


def curativo(P, Mcab):
    bm = bloco(0.3, 0.06, 0.16, bev=0.03, sub=1)
    P.append(para_obj("feicao_curativo", bm, M_PEDRA, Mcab @ Matrix.Translation((0.36, -0.75, 0.42)) @ Euler((0, 0.35, 0)).to_matrix().to_4x4()))


# --- pai ---
pose_pai = dict(braco_d=(-8, 0, 6), braco_e=(-8, 0, -6), cabeca=(6, 0, 0))
montar("pai", pose_pai, "repicado_pai", "triste", None, "tunica", 0.0)

# --- Léo inacabado ---
P = []
alt = pedestal(P, 42)
pose = dict(braco_d=(-12, 0, 4), braco_e=(-12, 0, -4), cabeca=(-4, 0, 0), raiz_z=alt, quadril_z=2.0)
partes = corpo("leo", pose, "espetado_leo", "medo", None, "tunica")
P += partes
cab = [o for o in partes if o.name.startswith("cabeca")]
if cab:
    vs = [cab[0].matrix_world @ v.co for v in cab[0].data.vertices]
    cx = (min(v.x for v in vs) + max(v.x for v in vs)) / 2; cy = (min(v.y for v in vs) + max(v.y for v in vs)) / 2
    curativo(P, Matrix.Translation((cx, cy, min(v.z for v in vs))))
blk = bloco(2.6, 1.7, 2.3, bev=0.25, sub=3)
gasto(blk, 0.16, 1.4, 21)
P.append(para_obj("bloco_bruto", blk, M_PEDRA_ESC, Matrix.Translation((0, 0, alt + 1.1))))
for k in range(14):
    a = rnd.uniform(0, 6.28); r_ = rnd.uniform(1.6, 2.3)
    lb = bloco(rnd.uniform(.15, .35), rnd.uniform(.15, .3), rnd.uniform(.08, .2), bev=.04, sub=1); gasto(lb, .05, 4, k)
    P.append(para_obj("lasca", lb, M_FRATURA, Matrix.Translation((r_ * math.cos(a), r_ * math.sin(a), alt + .08))))
ob = join(P, "estatua_leo_inacabada")
ob.location.x = 9.0

mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
