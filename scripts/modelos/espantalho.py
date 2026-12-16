"""ESPANTALHO de treino (prop): estaca em cruz, cabeça de saco de estopa com rosto costurado, chapéu de palha, camisa xadrez
remendada, luvas e palha saindo das pontas. `espantalho` (origem na base da estaca: gire para balançar ou tombar) e `esp_chapeu`
(filho; solte para voar). Altura ~6,2. Uso: blender -b --factory-startup --python scripts/modelos/espantalho.py"""
NOME, NOME_COLECAO = "espantalho", "PROP_ESPANTALHO"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
import random
exec(open(os.path.join(SCRIPTS, "modelos", "_avatar_r6.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "espantalho")
M_CAB = mat_tex("esp_cabeca", os.path.join(TX, "cabeca.png"), rough=0.9); M_CAM = mat_tex("esp_camisa", os.path.join(TX, "camisa.png"), rough=0.85); M_CAL = mat_tex("esp_camisa_lisa", os.path.join(TX, "camisa_lisa.png"), rough=0.85)
M_EST = mat_flat("esp_madeira", (0.20, 0.11, 0.055), rough=0.85); M_PAL = mat_flat("esp_palha", (0.72, 0.48, 0.14), rough=0.8); M_PAL2 = mat_flat("esp_palha_clara", (0.85, 0.63, 0.24), rough=0.8)
M_JEANS = mat_flat("esp_calca", (0.10, 0.14, 0.20), rough=0.85); M_LUVA = mat_flat("esp_luva", (0.42, 0.24, 0.10), rough=0.8); M_FITA = mat_flat("esp_fita", (0.32, 0.03, 0.03), rough=0.7); M_CORDA = mat_flat("esp_corda", (0.60, 0.46, 0.26), rough=0.85)
rnd = random.Random(9)


def palha(nome, c, d, q, comp, abre, mat):
    """feixe de fios de palha saindo de c na direção d"""
    bm = bmesh.new(); d = Vector(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u)
    for _ in range(q):
        a = rnd.uniform(0, math.tau); k = rnd.random() ** 0.5; b = Vector(c) + (u * math.cos(a) + v * math.sin(a)) * k * abre * 0.55
        t = (d + (u * math.cos(a) + v * math.sin(a)) * k * 0.75).normalized(); L = comp * rnd.uniform(0.6, 1.1); w = t.orthogonal().normalized(); x = t.cross(w); r = 0.032
        A = [bm.verts.new(b + (w * math.cos(j * 2.094) + x * math.sin(j * 2.094)) * r) for j in range(3)]; B = [bm.verts.new(b + t * L + Vector((0, 0, -0.10 * L)) + (w * math.cos(j * 2.094) + x * math.sin(j * 2.094)) * r * 0.5) for j in range(3)]
        for j in range(3): bm.faces.new((A[j], A[(j + 1) % 3], B[(j + 1) % 3], B[j]))
        bm.faces.new(B)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mesh_obj(nome, bm, mat, C)


def construir():
    p = [cyl("e0", 0, 0.06, 0, 5.0, 0.17, 0.14, mat=M_EST, c=C, seg=9)]
    tv = cyl("e1", 0, 0, -2.75, 2.75, 0.12, 0.10, mat=M_EST, c=C, seg=9); tv.data.transform(Euler((0, math.radians(90), 0)).to_matrix().to_4x4()); tv.data.transform(Matrix.Translation((0, 0.06, 3.62))); p.append(tv)
    tr = bloco_faces("tr", (-0.95, -0.50, 2.15), (0.95, 0.56, 4.02), {"frente": M_CAM, "costas": M_CAL, "lado": M_CAL, "topo": M_CAL}, 0.2); p.append(tr)
    p.append(bloco("cinto", (-0.98, -0.54, 2.12), (0.98, 0.60, 2.28), M_CORDA, 0.06))
    for s in (1, -1):
        a0, a1 = sorted((s * 0.85, s * 2.25)); p.append(bloco_faces(f"m{s}", (a0, -0.40, 3.24), (a1, 0.48, 3.98), {"frente": M_CAL, "costas": M_CAL, "lado": M_CAL, "topo": M_CAL}, 0.16))
        p.append(palha(f"pm{s}", (s * 2.18, 0.04, 3.60), (s, 0, -0.12), 46, 0.62, 0.62, M_PAL2)); g0, g1 = sorted((s * 2.42, s * 2.92)); p.append(bloco(f"l{s}", (g0, -0.26, 3.32), (g1, 0.34, 3.86), M_LUVA, 0.14))
        x0, x1 = sorted((s * 0.06, s * 0.90)); p.append(bloco(f"c{s}", (x0, -0.42, 1.15), (x1, 0.50, 2.2), M_JEANS, 0.14)); p.append(palha(f"pc{s}", (s * 0.48, 0.04, 1.22), (0, 0, -1), 50, 0.62, 0.66, M_PAL2))
    p.append(palha("pg", (0, 0.02, 4.02), (0, 0, 0.25), 60, 0.62, 0.9, M_PAL)); p.append(palha("pb", (0.25, -0.46, 2.75), (0.2, -1, -0.2), 12, 0.35, 0.2, M_PAL2))
    # cabeça de saco (torno com UV cilíndrico; frente em u = 0,5)
    prof = [(0.0, 3.98), (0.34, 4.0), (0.40, 4.12), (0.66, 4.26), (0.82, 4.55), (0.84, 4.9), (0.74, 5.2), (0.48, 5.42), (0.0, 5.5)]; cb = torno("cb", prof, M_CAB, 48); md = cb.modifiers.new("s", "SUBSURF"); md.levels = md.render_levels = 1
    uv = cb.data.uv_layers.new(name="UVMap")
    for f in cb.data.polygons:
        us = [(math.atan2(cb.data.vertices[cb.data.loops[l].vertex_index].co.x, -cb.data.vertices[cb.data.loops[l].vertex_index].co.y) / math.tau + 0.5) for l in f.loop_indices]
        cs = [cb.data.vertices[cb.data.loops[l].vertex_index].co for l in f.loop_indices]; med = [u for u, c in zip(us, cs) if math.hypot(c.x, c.y) > 1e-4]; mu = sum(med) / len(med)
        if max(med) - min(med) > 0.5: us = [u + 1 if u < 0.5 else u for u in us]; mu = sum(us) / len(us)
        for l, u, c in zip(f.loop_indices, us, cs): uv.data[l].uv = (u if math.hypot(c.x, c.y) > 1e-4 else mu, (c.z - 3.98) / 1.52)
    p.append(cb); p.append(torno("cg", [(0.40, 4.04), (0.50, 4.06), (0.50, 4.16), (0.40, 4.18)], M_CORDA, 32))
    for q_ in p:
        if not q_.data.uv_layers: q_.data.uv_layers.new(name="UVMap")        # sem isso a junção perde o UV das peças com textura
    corpo = join(p, "espantalho")
    # chapéu de palha torto
    ch = [torno("h0", [(0.0, 5.98), (0.36, 5.97), (0.56, 5.86), (0.64, 5.40), (0.70, 5.24), (1.10, 5.16), (1.46, 5.20), (1.50, 5.24), (1.46, 5.27), (1.10, 5.23), (0.72, 5.32), (0.0, 5.32)], M_PAL, 40), torno("h1", [(0.66, 5.30), (0.715, 5.30), (0.665, 5.48), (0.62, 5.48)], M_FITA, 40), palha("hp", (0, 0, 5.30), (0, 0, -0.3), 46, 0.42, 1.7, M_PAL2)]
    h = join(ch, "esp_chapeu"); z0 = 5.28; h.data.transform(Matrix.Translation((0, 0, -z0))); h.location = (0.04, 0.02, z0 - 0.02); h.rotation_euler = (math.radians(-7), math.radians(9), 0); bpy.context.view_layer.update(); mw = h.matrix_world.copy(); h.parent = corpo; h.matrix_world = mw


from mathutils import Matrix, Euler
construir()
fim("Props/Cenario", "Espantalho de treino: estaca em cruz, cabeça de estopa com rosto costurado, chapéu de palha solto, camisa xadrez remendada.", ("espantalho", "fazenda", "treino"))
