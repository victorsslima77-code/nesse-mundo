# Base comum de avatar R6 (mesmas medidas, ossos e faixa de rosto do protagonista). exec depois do lib.py/mat_textura.py,
# com C (coleção) já criada. Usado por zumbi.py e mecanico.py.
Z_QUADRIL, Z_OMBRO = 2.0, 4.0
CAB_Z0, CAB_R, CAB_H, CAB_ARR = 4.06, 0.74, 1.24, 0.2
CAB_MEIO = CAB_Z0 + CAB_H / 2


def bloco(name, mn, mx, mat, bev=0.12):
    return box(name, mn, mx, mat, C, bev=bev, seg=3)


def bloco_faces(name, mn, mx, mats, bev=0.12):
    """bloco com material por face (frente/costas/lado/topo) e UV 0..1 em cada face: traços pintados na própria peça"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector([(mn[i] + mx[i]) / 2 + v.co[i] * (mx[i] - mn[i]) for i in range(3)])
    uv = bm.loops.layers.uv.new("UVMap"); bm.normal_update()
    ordem = ["frente", "costas", "lado", "topo"]
    for f in bm.faces:
        n = f.normal
        if n.y < -0.5: k, a, b, inv = "frente", 0, 2, False
        elif n.y > 0.5: k, a, b, inv = "costas", 0, 2, True
        elif abs(n.x) > 0.5: k, a, b, inv = "lado", 1, 2, n.x < 0
        else: k, a, b, inv = "topo", 0, 1, False
        f.material_index = ordem.index(k)
        for l in f.loops:
            u = (l.vert.co[a] - mn[a]) / (mx[a] - mn[a]); w = (l.vert.co[b] - mn[b]) / (mx[b] - mn[b])
            l[uv].uv = (1 - u if inv else u, w)
    ob = mesh_obj(name, bm, [mats.get(k) for k in ordem], C)
    if bev: bevel(ob, bev, 3)
    return ob


def torno(name, prof, mat, steps=64, z=0.0):
    bm = bmesh.new()
    vs = [bm.verts.new((r, 0, zz)) for r, zz in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, z))
    return mesh_obj(name, bm, mat, C, smooth=True)


def cabeca_padrao(o, m_pele, m_rosto):
    o["pescoco"] = cyl("pescoco", 0, 0, Z_OMBRO - 0.04, CAB_Z0 + 0.06, 0.44, mat=m_pele, c=C, seg=32)
    prof = [(0.0, 0.0), (CAB_R - CAB_ARR, 0.0)]
    for i in range(1, 9):
        a = math.radians(-90 + 90 * i / 8)
        prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_ARR + CAB_ARR * math.sin(a)))
    for i in range(0, 9):
        a = math.radians(90 * i / 8)
        prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_H - CAB_ARR + CAB_ARR * math.sin(a)))
    prof.append((0.0, CAB_H))
    o["cabeca"] = torno("cabeca", prof, m_pele, z=CAB_Z0)
    exec(open(os.path.join(SCRIPTS, "rosto.py"), encoding="utf-8").read(), globals())
    o["rosto"] = faixa_rosto("rosto", C, CAB_MEIO, raio=CAB_R, altura=CAB_H - 2 * CAB_ARR + 0.12, mat=m_rosto)


def esqueleto(objs, sufixo, liga_extra=None):
    arm = bpy.data.armatures.new("esqueleto_" + sufixo)
    rig = bpy.data.objects.new("rig_" + sufixo, arm); C.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT"); eb = arm.edit_bones
    def osso(nome, cab, cauda, pai=None):
        b = eb.new(nome); b.head, b.tail = Vector(cab), Vector(cauda)
        if pai: b.parent = eb[pai]
    osso("raiz", (0, 0, 0), (0, 0.8, 0))
    osso("quadril", (0, 0, Z_QUADRIL), (0, 0, Z_QUADRIL + 0.5), "raiz")
    osso("tronco", (0, 0, Z_QUADRIL), (0, 0, Z_OMBRO), "quadril")
    osso("cabeca", (0, 0, Z_OMBRO), (0, 0, CAB_Z0 + CAB_H), "tronco")
    for lado, s in (("e", 1), ("d", -1)):
        osso(f"braco_{lado}", (s * 1.5, 0, Z_OMBRO - 0.22), (s * 1.5, 0, 2.0), "tronco")
        osso(f"perna_{lado}", (s * 0.5, 0, Z_QUADRIL), (s * 0.5, 0, 0.0), "quadril")
    bpy.ops.object.mode_set(mode="OBJECT")
    liga = {"tronco": "tronco", "pescoco": "cabeca", "cabeca": "cabeca", "rosto": "cabeca"}
    for lado in ("e", "d"):
        liga.update({f"braco_{lado}": f"braco_{lado}", f"perna_{lado}": f"perna_{lado}", f"sapato_{lado}": f"perna_{lado}"})
    liga.update(liga_extra or {})
    bpy.context.view_layer.update()
    for nome, on in liga.items():
        if nome not in objs: continue
        ob = objs[nome]; mw = ob.matrix_world.copy()
        ob.parent = rig; ob.parent_type = "BONE"; ob.parent_bone = on
        bpy.context.view_layer.update(); ob.matrix_world = mw
    return rig
