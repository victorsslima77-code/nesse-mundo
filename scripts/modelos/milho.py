"""MILHO (prop): `milho_cru` (espiga amarela com palha verde aberta), `milho_assado` (grãos dourados com pontos tostados, no espeto)
e `milho_espeto_cru` (no espeto, antes de assar). Origem no ponto de pegada, espiga para +Z.
Uso: blender -b --factory-startup --python scripts/modelos/milho.py"""
NOME, NOME_COLECAO = "milho", "PROP_MILHO"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
import random
M_G = mat_flat("mil_grao", (0.90, 0.56, 0.07), rough=0.35, coat=0.2); M_G2 = mat_flat("mil_grao_dourado", (0.80, 0.36, 0.03), rough=0.35, coat=0.25); M_T = mat_flat("mil_tostado", (0.13, 0.045, 0.012), rough=0.6)
M_V = mat_flat("mil_palha", (0.28, 0.42, 0.10), rough=0.7); M_V2 = mat_flat("mil_palha_clara", (0.50, 0.56, 0.22), rough=0.7); M_E = mat_flat("mil_espeto", (0.26, 0.14, 0.06), rough=0.8); M_F = mat_flat("mil_fios", (0.42, 0.20, 0.06), rough=0.8)


def espiga(nome, assado, seed):
    rnd = random.Random(seed); bm = bmesh.new(); n, fil = 24, 14
    for i in range(n):
        t = i / (n - 1); z = 0.30 + 1.55 * t; r = 0.265 * (1 - 0.10 * (1 - t)) * (1 - max(0, (t - 0.62) / 0.38) ** 2 * 0.72)
        for k in range(fil):
            a = math.tau * k / fil + 0.02 * math.sin(i); q = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0); tw = max(0.45, r / 0.265)
            tost = assado and (math.sin(a * 2 + i * 0.35) + math.sin(i * 0.8 + a) > 0.85 or rnd.random() < 0.10)
            for v in q["verts"]:
                x, y, w = v.co.x * 0.068 * tw, v.co.y * 0.060, v.co.z * 0.040; v.co = Vector(((r + y) * math.sin(a) + x * math.cos(a), -(r + y) * math.cos(a) + x * math.sin(a), z + w))
            for f in {f for v in q["verts"] for f in v.link_faces}: f.material_index = 1 if tost else 0; f.smooth = True
    nu = bmesh.ops.create_cone(bm, cap_ends=True, segments=14, radius1=0.22, radius2=0.10, depth=1.6)
    for v in nu["verts"]: v.co.z += 1.06
    return mesh_obj(nome, bm, [M_G2 if assado else M_G, M_T], C)


def folhas(nome, q, comp, abre):
    bm = bmesh.new()
    for k in range(q):
        a = math.tau * k / q + 0.2 * (k % 2); L = comp * (1 - 0.12 * (k % 3)); ant = None; ab = abre * (1 + 0.25 * (k % 2))
        for i in range(9):
            t = i / 8; w = 0.30 * math.sin(math.pi * min(1, 0.22 + 0.78 * t)) ** 0.8 * (1 if i < 8 else 0.05); rr = 0.12 + 0.20 * math.sin(min(1.57, t * 4)) + ab * t ** 2.2; z = 0.16 + L * t - 0.55 * ab * t ** 3; e = Vector((math.sin(a), -math.cos(a), 0)); g_ = Vector((math.cos(a), math.sin(a), 0))
            at = [bm.verts.new(e * (rr - abs(j) * 0.03) + g_ * (w * 0.5 * j) + Vector((0, 0, z))) for j in (-1, 0, 1)]
            if ant:
                for j in range(2): f = bm.faces.new((ant[j], ant[j + 1], at[j + 1], at[j])); f.smooth = True; f.material_index = k % 2
            ant = at
    ob = mesh_obj(nome, bm, [M_V, M_V2], C); md = ob.modifiers.new("s", "SOLIDIFY"); md.thickness = 0.018; return ob


def construir():
    cr = [espiga("a", False, 1), folhas("f", 7, 1.35, 0.55), cyl("t", 0, 0, -0.35, 0.30, 0.09, 0.15, mat=M_V2, c=C, seg=12)]
    for k in range(9): cr.append(tube(f"fi{k}", [(0.02 * math.cos(k), 0.02 * math.sin(k), 1.78), (0.07 * math.cos(k * 0.7), 0.07 * math.sin(k * 0.7), 2.0), (0.17 * math.cos(k * 0.7), 0.17 * math.sin(k * 0.7), 2.12 - 0.02 * k)], 0.009, M_F, C))
    for o_ in cr:
        if o_.type == "CURVE":
            bpy.ops.object.select_all(action="DESELECT"); bpy.context.view_layer.objects.active = o_; o_.select_set(True); bpy.ops.object.convert(target="MESH")
    cr = [bpy.data.objects[n] for n in ["a", "f", "t"] + [f"fi{k}" for k in range(9)]]; join(cr, "milho_cru")
    for nm, ass, x in (("milho_espeto_cru", False, 1.6), ("milho_assado", True, 3.2)):
        o_ = join([espiga("b", ass, 2), cyl("e", 0, 0, -0.95, 0.42, 0.05, 0.06, mat=M_E, c=C, seg=10)], nm); o_.location.x = x


construir()
fim("Props/Personagem", "Milho: espiga crua com palha, no espeto cru e assado com pontos tostados.", ("milho", "comida", "fazenda"))
