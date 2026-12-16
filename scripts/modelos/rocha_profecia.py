"""ROCHA DA PROFECIA (~17 x 9 x 23, episódio "Cheguei mil anos cedo demais"): monólito com entalhes na face da frente (−Y).
`rocha_profecia` (material `rp_entalhe`: suba o emissivo de 0 para ~3 quando o texto escondido acende), `rocha_fixos` (pedras, capim e musgo
do topo) e `musgo_00`..`musgo_NN`: tufos soltos que tapam o fim da profecia, cada um com origem no próprio centro (encolha, escureça e
solte para queimar, de baixo para cima). Texto escondido em x −6..6, z 3,6..7,2, face em y ≈ −3,6.
Uso: blender -b --factory-startup --python scripts/modelos/rocha_profecia.py"""
NOME, NOME_COLECAO = "rocha_profecia", "PROP_ROCHA_PROFECIA"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_medieval.py"), encoding="utf-8").read())
TX = os.path.join(ROOT, "biblioteca", "texturas", "rocha_profecia")
M_PEDRA = mat_foto("rp_rocha", "rock_boulder_dry", rough=0.9, normal=1.0)
M_ENT = mat_tex("rp_entalhe", os.path.join(TX, "entalhe.jpg"), rough=0.9); _N, _L = M_ENT.node_tree.nodes, M_ENT.node_tree.links
_t = _N.new("ShaderNodeTexImage"); _t.image = bpy.data.images.load(os.path.join(TX, "entalhe_nor.jpg")); _t.image.colorspace_settings.name = "Non-Color"; _t.image.pack(); _m = _N.new("ShaderNodeNormalMap"); _m.inputs["Strength"].default_value = 1.2
_L.new(_t.outputs["Color"], _m.inputs["Color"]); _L.new(_m.outputs["Normal"], principled(M_ENT).inputs["Normal"])
_e = _N.new("ShaderNodeTexImage"); _e.image = bpy.data.images.load(os.path.join(TX, "entalhe_brilho.jpg")); _e.image.pack(); _L.new(_e.outputs["Color"], principled(M_ENT).inputs["Emission Color"]); principled(M_ENT).inputs["Emission Strength"].default_value = 0.0001
M_MUSGO = mat_foto("rp_musgo", "forest_floor", rough=0.95, tint=(0.34, 0.66, 0.20), normal=1.0); M_MUSGO2 = mat_foto("rp_musgo_claro", "grass_ground", rough=0.95, tint=(0.40, 0.68, 0.26), normal=1.0)
M_CAPIM3 = mat_flat("rp_capim", (0.14, 0.30, 0.05), rough=0.85)
YF = -3.5


def monolito():
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1.0)
    for v in bm.verts:
        d = v.co.normalized(); r = (abs(d.x) ** 4 + abs(d.y) ** 4 + abs(d.z) ** 4) ** -0.25; p = d * r; z = p.z
        af = 1 - 0.15 * max(0, z) ** 3 + 0.05 * max(0, -z); q = Vector((p.x * 8.6 * af, p.y * 5.5 * (1 - 0.10 * max(0, z) ** 3), p.z * 12.6 + 10.3))
        q += d * (1.15 * noise.fractal(q * 0.13 + Vector((3, 1, 7)), 0.5, 2.0, 5)) + d * 0.35 * abs(noise.noise(q * 0.55))
        if q.z > 20.5: q.z += 1.1 * noise.noise(Vector((q.x * 0.35, q.y * 0.35, 4)))
        if d.y < -0.15 and q.z > 18.5 and abs(q.x) < 5.5: q.y -= 1.6 * min(1, (q.z - 18.5) / 1.5) * min(1, (-d.y - 0.15) * 5)      # frente cheia até o topo
        q.y = max(q.y, YF + 0.05 * noise.noise(q * 0.6)); v.co = q
    uvl = bm.loops.layers.uv.new("UVMap"); bm.normal_update()
    for f_ in bm.faces:
        f_.smooth = True; fr = all(v.co.y < YF + 0.10 for v in f_.verts) and all(abs(v.co.x) < 7.95 and 0.05 < v.co.z < 21.95 for v in f_.verts); f_.material_index = 1 if fr else 0
        ax = max(range(3), key=lambda k: abs(f_.normal[k])); a, b = [(1, 2), (0, 2), (0, 1)][ax]
        for l in f_.loops: c = l.vert.co; l[uvl].uv = ((c.x + 8) / 16, c.z / 22) if fr else ((c[a] + 8) / 11, c[b] / 11)
    return mesh_obj("rocha_profecia", bm, [M_PEDRA, M_ENT], C)


def tufo(nome, c, e, seed, mat, cresc=0.35):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0); s = Vector((seed * 3.1, seed * 1.7, seed))
    for v in bm.verts:
        d = v.co.normalized(); k = 1 + cresc * noise.noise(d * 2.2 + s) + 0.16 * noise.noise(d * 6 + s); v.co = Vector((d.x * e[0], d.y * e[1], d.z * e[2])) * k
        if v.co.z < 0: v.co.z *= 1.0 + 0.35 * abs(noise.noise(Vector((d.x * 4, 0, seed))))          # escorre para baixo
    ob = mesh_obj(nome, bm, mat, C, smooth=True); ob.location = c; bpy.context.view_layer.update(); uv_caixa(ob, 2.6); return ob


def construir():
    monolito(); R_ = random.Random(5); fx = []
    n = 0; pos = []; tent = 0
    while len(pos) < 46 and tent < 6000:      # espalhados sem fileiras, mais densos no meio, nunca acima de z 7,35
        tent += 1; x, z = R_.uniform(-6.3, 6.3), R_.uniform(3.15, 6.75); dm = 0.98 - 0.0001 * tent
        if all(math.hypot((x - a) * 0.8, z - b) > dm for a, b in pos): pos.append((x, z))
    for x, z in sorted(pos, key=lambda q: q[1]):
        g_ = R_.uniform(0.95, 1.35); tufo(f"musgo_{n:02d}", (x, YF - 0.02, z), (1.18 * g_, R_.uniform(0.20, 0.34), min(0.84 * g_, 7.5 - z + 0.15)), n + 1, M_MUSGO if R_.random() < 0.6 else M_MUSGO2, 0.6); n += 1
    print("[rocha] tufos soltos:", n)
    for k, (x, y, z, a, b, c_) in enumerate(((-3.5, 0, 22.4, 3.0, 2.4, 0.7), (2.6, 0.6, 22.2, 3.4, 2.6, 0.7), (0, -1.2, 22.6, 2.2, 1.6, 0.5), (-7.6, 0, 9, 0.7, 2.2, 3.0), (7.7, 0.6, 6, 0.7, 2.4, 3.2), (7.2, -2.2, 2.2, 1.2, 1.0, 1.6), (-7.2, -2.4, 2.0, 1.3, 1.0, 1.5))):
        fx.append(tufo(f"fx{k}", (x, y, z), (a, b, c_), 60 + k, M_MUSGO if k % 2 else M_MUSGO2))
    for k in range(17):
        a = math.tau * k / 17 + R_.uniform(-0.1, 0.1); r = R_.uniform(0.6, 1.7); x, y = 10.2 * math.cos(a), 6.2 * math.sin(a)
        if y < -4.2 and abs(x) < 6: r *= 0.45
        o = bola(f"pd{k}", (x, y, 0.2 * r), r, M_PEDRA, C, escala=(1.2, 1.0, 0.8), sub=3, amp=0.3, seed=k * 2.3); uv_caixa(o, 8); fx.append(o)
    bm = bmesh.new()
    for k in range(330):      # capim na base
        a = R_.uniform(0, math.tau); r = R_.uniform(0.98, 1.22); x, y = 9.4 * r * math.cos(a), 5.4 * r * math.sin(a); h = R_.uniform(0.5, 1.3); t = R_.uniform(0, math.tau); w = Vector((math.cos(t), math.sin(t), 0)) * 0.07; i_ = Vector((R_.uniform(-0.4, 0.4), R_.uniform(-0.4, 0.4), 0))
        p = [bm.verts.new(Vector((x, y, 0)) - w), bm.verts.new(Vector((x, y, 0)) + w), bm.verts.new(Vector((x, y, h * 0.6)) + i_ * 0.4 + w * 0.7), bm.verts.new(Vector((x, y, h)) + i_), bm.verts.new(Vector((x, y, h * 0.6)) + i_ * 0.4 - w * 0.7)]
        bm.faces.new(p)
    cp = mesh_obj("cap", bm, M_CAPIM3, C); cp.data.uv_layers.new(name="UVMap"); M_CAPIM3.use_backface_culling = False; fx.append(cp)
    for o in fx:
        bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4)
    join(fx, "rocha_fixos")


construir()
fim("Props/Cenario", "Rocha da profecia: monólito entalhado com o herói caindo e o demônio, texto em português e o fim da profecia tapado por tufos de musgo soltos.", ("rocha", "profecia", "monolito", "medieval"))
