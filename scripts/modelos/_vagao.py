# Casca comum dos vagões por dentro (episódio do trem): mesmas medidas do `trem_espacial` e do `vagao_residencial`.
# exec() depois do _cab.py. Origem no centro do piso (z = 0), pontas em y = ±28, paredes com face interna em x = ±5,6,
# 7 janelas por lado (y = 0, ±5,15, ±10,3, ±15,5; vão y ±1,65, z 4,6 a 8,3) com o céu falso atrás, portas laterais em
# y = ±23 (vão 4,4 × 9,4), portas de intercomunicação nas pontas (vão 3,8 × 10) e teto abobadado (z 11 a 14).
L2, XI, XO = 28.0, 5.6, 6.0
ZW0, ZW1, ZTOPO, ZAPICE = 4.6, 8.3, 11.0, 14.0
YJ = [-15.5, -10.3, -5.15, 0.0, 5.15, 10.3, 15.5]
YP = (-23.0, 23.0); PW, PH = 4.4, 9.4
TXR = os.path.join(ROOT, "biblioteca", "texturas")
_bloco0 = bloco
def bloco(name, mn, mx, mat, bev=0.08, c=None):
    return _bloco0(name, [min(a, b) for a, b in zip(mn, mx)], [max(a, b) for a, b in zip(mn, mx)], mat, bev, c)


def menos(intervalos, a, b):
    out = [(a, b)]
    for c, d in sorted(intervalos):
        nov = []
        for x, y in out:
            if d <= x or c >= y: nov.append((x, y)); continue
            if c > x: nov.append((x, c))
            if d < y: nov.append((d, y))
        out = nov
    return [(x, y) for x, y in out if y - x > 0.02]


def quad_uv(name, pts, uvs, mat):
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in pts]; f = bm.faces.new(vs)
    lay = bm.loops.layers.uv.new("UVMap")
    for l, uv in zip(f.loops, uvs): l[lay].uv = uv
    return mesh_obj(name, bm, mat, C)


def mat_ceu():
    m = bpy.data.materials.get("vg_ceu_falso")
    if m: return m
    img = bpy.data.images.load(os.path.join(TXR, "espaco", "ceu_espacial.jpg"), check_existing=True)
    m = bpy.data.materials.new("vg_ceu_falso"); m.use_nodes = True
    b = principled(m); t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = img
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"]); m.node_tree.links.new(t.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 2.0; b.inputs["Roughness"].default_value = 1.0
    return m


def casca(pre, M_PISO, M_BAIXO, M_PAREDE, M_TETO, M_NERV, M_MOLD, M_PORTA, M_METAL, z_baixo=4.0, semente=3, piso=True, nervuras=True):
    """Constrói piso, paredes com vãos, pontas, teto, janelas com céu falso e portas. Devolve nada (tudo em C)."""
    M_VIDRO = mat_flat(f"{pre}_vidro", (0.75, 0.85, 0.92), rough=0.02, alpha=0.05, spec=0.3)
    M_CEU = mat_ceu()
    if piso: uv_mundo(plane(f"{pre}_piso", (-XI, -L2), (XI, L2), 0, M_PISO, C), 16.0)
    for lado in (1, -1):
        l = "d" if lado > 0 else "e"
        xa, xb = (XI, XO) if lado > 0 else (-XO, -XI)
        portas = [(y - PW / 2, y + PW / 2) for y in YP]
        jan = [(y - 1.65, y + 1.65) for y in YJ]
        for k, (z0, z1, bur, mt) in enumerate([(0, z_baixo, portas, M_BAIXO), (z_baixo, ZW0, portas, M_PAREDE), (ZW0, ZW1, portas + jan, M_PAREDE), (ZW1, PH, portas, M_PAREDE), (PH, ZTOPO, [], M_PAREDE)]):
            if z1 <= z0: continue
            for j, (y0, y1) in enumerate(menos(bur, -L2, L2)):
                uv_mundo(bloco(f"{pre}_parede_{l}_{k}_{j}", (xa, y0, z0), (xb, y1, z1), mt, 0), 4.0, "auto")
        xr = (XI - 0.12, XI) if lado > 0 else (-XI, -XI + 0.12)
        for y0, y1 in menos(portas, -L2, L2):
            bloco(f"{pre}_rodape", (xr[0], y0, 0), (xr[1], y1, 0.55), M_MOLD, 0.03)
        # janelas
        reg = random.Random(semente + lado)
        for i, y in enumerate(YJ, start=1):
            xi = lado * XI
            fr = [((xi - 0.25, y - 1.9, ZW0 - 0.25), (xi + 0.05, y - 1.65, ZW1 + 0.25)), ((xi - 0.25, y + 1.65, ZW0 - 0.25), (xi + 0.05, y + 1.9, ZW1 + 0.25)),
                  ((xi - 0.25, y - 1.9, ZW1), (xi + 0.05, y + 1.9, ZW1 + 0.25))]
            if lado < 0: fr = [((-b[0], a[1], a[2]), (-a[0], b[1], b[2])) for a, b in fr]
            boxes(f"{pre}_janela_{l}_{i}_moldura", fr, M_MOLD, C, bev=0.05)
            bloco(f"{pre}_janela_{l}_{i}_peitoril", (xi - lado * 0.7, y - 1.95, ZW0 - 0.3), (xi + lado * 0.05, y + 1.95, ZW0), M_MOLD, 0.05)
            bloco(f"{pre}_janela_{l}_{i}_vidro", (lado * 5.78, y - 1.65, ZW0), (lado * 5.82, y + 1.65, ZW1), M_VIDRO, 0)
            du = 0.045; dv = du * 2 * 4.6 / 4.4
            u0 = (0.02 + (i - 1) * 0.06 + (0 if lado > 0 else 0.5) + semente * 0.013) % 0.95; v0 = reg.uniform(0.4, 0.5)
            xc = lado * 6.35
            quad_uv(f"{pre}_ceu_{l}_{i}", [(xc, y + 2.2 * lado, ZW0 - 0.45), (xc, y - 2.2 * lado, ZW0 - 0.45), (xc, y - 2.2 * lado, ZW1 + 0.45), (xc, y + 2.2 * lado, ZW1 + 0.45)],
                    [(u0, v0), (u0 + du, v0), (u0 + du, v0 + dv), (u0, v0 + dv)], M_CEU)
        # portas laterais
        for k, y in enumerate(YP, start=1):
            x0, x1 = (XI + 0.05, XI + 0.2) if lado > 0 else (-XI - 0.2, -XI - 0.05)
            po = bloco(f"{pre}_porta_{l}_{k}", (x0, y - PW / 2, 0), (x1, y + PW / 2, PH), M_PORTA, 0.06)
            vj = bloco(f"{pre}_porta_{l}_{k}_janela", (x0 - 0.03, y - 1.1, 5.3), (x1 + 0.03, y + 1.1, 8.3), M_VIDRO, 0.04)
            pux = bloco(f"{pre}_porta_{l}_{k}_puxador", (x0 - lado * 0.25, y + 1.5, 3.8), (x1, y + 1.8, 5.2), M_METAL, 0.04)
            join([po, vj, pux], f"{pre}_porta_{l}_{k}")
            xc = lado * 6.35
            quad_uv(f"{pre}_ceu_porta_{l}_{k}", [(xc, y + 1.4 * lado, 5.0), (xc, y - 1.4 * lado, 5.0), (xc, y - 1.4 * lado, 8.6), (xc, y + 1.4 * lado, 8.6)],
                    [(0.6 + 0.1 * k, 0.45), (0.65 + 0.1 * k, 0.45), (0.65 + 0.1 * k, 0.53), (0.6 + 0.1 * k, 0.53)], M_CEU)
            xm = (lado * XI, lado * (XI - 0.25))
            boxes(f"{pre}_porta_{l}_{k}_batente", [((xm[0], y - PW / 2 - 0.3, 0), (xm[1], y - PW / 2, PH + 0.3)), ((xm[0], y + PW / 2, 0), (xm[1], y + PW / 2 + 0.3, PH + 0.3)),
                                                   ((xm[0], y - PW / 2 - 0.3, PH), (xm[1], y + PW / 2 + 0.3, PH + 0.3))], M_MOLD, C, bev=0.04)
    # pontas
    for sg, nm in ((-1, "frente"), (1, "tras")):
        y0, y1 = (sg * L2, sg * L2 + sg * 0.4)
        for (xa, xb, za, zb) in ((-XO, -1.9, 0, ZAPICE + 0.6), (1.9, XO, 0, ZAPICE + 0.6), (-1.9, 1.9, 10.0, ZAPICE + 0.6)):
            uv_mundo(bloco(f"{pre}_parede_{nm}", (xa, y0, za), (xb, y1, zb), M_PAREDE, 0), 4.0, "auto")
        yc = sg * L2 - sg * 0.2
        po = bloco(f"{pre}_porta_inter_{nm}", (-1.9, yc - 0.12, 0), (1.9, yc + 0.12, 10.0), M_PORTA, 0.06)
        vj = bloco(f"{pre}_porta_inter_{nm}_janela", (-1.0, yc - 0.15, 5.5), (1.0, yc + 0.15, 8.6), M_VIDRO, 0.04)
        pux = bloco(f"{pre}_porta_inter_{nm}_puxador", (1.2, yc - sg * 0.25, 4.6), (1.5, yc - sg * 0.12, 5.6), M_METAL, 0.04)
        join([po, vj, pux], f"{pre}_porta_inter_{nm}")
        ya = yc - sg * 0.3
        boxes(f"{pre}_batente_{nm}", [((-2.2, ya - 0.1, 0), (-1.9, ya + 0.1, 10.3)), ((1.9, ya - 0.1, 0), (2.2, ya + 0.1, 10.3)), ((-2.2, ya - 0.1, 10.0), (2.2, ya + 0.1, 10.4))], M_MOLD, C, bev=0.04)
    # teto
    arco_i = [(XI * math.cos(math.radians(a)), ZTOPO + (ZAPICE - ZTOPO) * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    arco_o = [(XO * math.cos(math.radians(a)), ZTOPO + (ZAPICE + 0.6 - ZTOPO) * math.sin(math.radians(a))) for a in range(180, -1, -6)]
    uv_mundo(poly_prism(f"{pre}_teto", arco_i + arco_o, -L2, L2, M_TETO, C, axis="Y"), 6.0, "auto")
    if nervuras:
        for k in list(range(-5, 0)) + list(range(1, 6)):
            y = k * 5.15 - 2.575 if k > 0 else k * 5.15 + 2.575
            pts = [((XI - 0.15) * math.cos(math.radians(a)), y, ZTOPO + (ZAPICE - 0.15 - ZTOPO) * math.sin(math.radians(a))) for a in range(0, 181, 10)]
            tube(f"{pre}_nervura", pts, 0.18, M_NERV, C, res=2)


def cameras(nome_col, lista):
    CC = coll(nome_col)
    for nome, p, t, lente in lista:
        cd = bpy.data.cameras.new(nome); cd.lens = lente; ob = bpy.data.objects.new(nome, cd); CC.objects.link(ob)
        ob.location = p; ob.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()


def luzes_revisao(pontos, energia=900, cor=(1, 0.88, 0.7)):
    LZ = coll("LUZES_REVISAO")
    for k, p in enumerate(pontos):
        ld = bpy.data.lights.new(f"luz_rev_{k}", "POINT"); ld.energy = energia; ld.color = cor; ld.shadow_soft_size = 1.2
        lo = bpy.data.objects.new(f"luz_rev_{k}", ld); lo.location = p; LZ.objects.link(lo)
