"""CASINHA DO HERÓI (exterior e interior mobiliado): um cômodo de 20 x 16, taipa com enxaimel e telhado de palha, porta que abre.
Origem no centro do piso, frente (porta) para −Y, piso em z 0,5. Peças para esconder/animar: `cas_teto` (telhado + forro), `cas_parede_frente`,
`cas_parede_tras`, `cas_parede_e` (+X), `cas_parede_d` (−X), `cas_porta` (origem na dobradiça: gire em Z), `cas_cama_1`, `cas_cama_2`
(a segunda cama do final: esconda até lá), `cas_riscos` (contagem dos dias na parede de trás), `cas_fogo` (lareira), `cas_moveis`, `cas_fora`
(varanda, lenha, horta). Assento das camas z 2,3. Uso: blender -b --factory-startup --python scripts/modelos/casinha_heroi.py"""
NOME, NOME_COLECAO = "casinha_heroi", "CENARIO_CASINHA_HEROI"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_medieval.py"), encoding="utf-8").read())
CAMS = coll("CAM_CASINHA_HEROI")
M_PISO = mat_foto("cas_piso", "dark_wooden_planks", rough=0.7, tint=(0.95, 0.78, 0.6)); M_REBOCO = mat_tex("cas_reboco", os.path.join(ROOT, "biblioteca", "texturas", "casinha_heroi", "reboco_creme.jpg"), rough=0.95, spec=0.3)
_n = M_REBOCO.node_tree.nodes; _i = _n.new("ShaderNodeTexImage"); _i.image = bpy.data.images.load(tex_path("clay_plaster_nor.jpg"), check_existing=True); _i.image.colorspace_settings.name = "Non-Color"; _i.image.pack(); _k = _n.new("ShaderNodeNormalMap")
M_REBOCO.node_tree.links.new(_i.outputs["Color"], _k.inputs["Color"]); M_REBOCO.node_tree.links.new(_k.outputs["Normal"], principled(M_REBOCO).inputs["Normal"])
M_COB = [mat_flat("cas_cobertor_laranja", (0.62, 0.20, 0.035), rough=0.9), mat_flat("cas_cobertor_vinho", (0.30, 0.03, 0.045), rough=0.9)]
M_LENCOL = mat_flat("cas_lencol", (0.80, 0.74, 0.62), rough=0.9); M_BARRO = mat_flat("cas_barro", (0.40, 0.16, 0.07), rough=0.75); M_RISCO = mat_flat("cas_risco", (0.035, 0.022, 0.015), rough=0.95)
M_TAP = [mat_flat("cas_tapete_a", (0.45, 0.10, 0.06), rough=0.95), mat_flat("cas_tapete_b", (0.72, 0.52, 0.26), rough=0.95), mat_flat("cas_tapete_c", (0.12, 0.20, 0.24), rough=0.95)]
M_CHAMA = mat_flat("cas_chama", (1.0, 0.36, 0.04), rough=0.6, emit=(1.0, 0.33, 0.03), emit_str=4.0); M_VELA = mat_flat("cas_vela", (0.85, 0.78, 0.60), rough=0.6); M_FLOR = mat_flat("cas_flor", (0.85, 0.55, 0.08), rough=0.7); M_FOLHAS = mat_flat("cas_folhas", (0.12, 0.28, 0.05), rough=0.85)
HX, HY, Z0, H, E = 10.0, 8.0, 0.5, 11.0, 0.6


def parede(nome, eixo, a0, a1, pos, vaos):
    """parede com vãos [(a0,a1,z0,z1)]; eixo 'x' = corre em X na posição y=pos"""
    cs = sorted({a0, a1, *[v for q in vaos for v in q[:2]]}); zs = sorted({Z0, Z0 + H, *[v for q in vaos for v in q[2:]]}); o = []
    for i in range(len(cs) - 1):
        for j in range(len(zs) - 1):
            m, n = (cs[i] + cs[i + 1]) / 2, (zs[j] + zs[j + 1]) / 2
            if any(q[0] < m < q[1] and q[2] < n < q[3] for q in vaos): continue
            p0, p1 = sorted((pos, pos + (E if pos > 0 else -E)))
            o.append(cx(f"{nome}{i}{j}", (cs[i], p0, zs[j]) if eixo == "x" else (p0, cs[i], zs[j]), (cs[i + 1], p1, zs[j + 1]) if eixo == "x" else (p1, cs[i + 1], zs[j + 1]), M_REBOCO, bev=0, uv=8))
    s = 1 if pos > 0 else -1
    def viga(a, b, z, w, fora=True):
        for lado_, e_ in ((pos + s * E, 0.22), (pos, -0.16)):
            p0, p1 = sorted((lado_ - s * 0.04, lado_ + s * e_)); o.append(cx(nome + "v", (a, p0, z) if eixo == "x" else (p0, a, z), (b, p1, w) if eixo == "x" else (p1, b, w), M_VIGA, bev=0.05, uv=3))
    for z in (Z0 - 0.02, Z0 + H - 0.55): viga(a0 - 0.3, a1 + 0.3, z, z + 0.55)
    for a in (a0, a1): viga(a - 0.35, a + 0.35, Z0, Z0 + H)
    for q in vaos:
        for a in q[:2]: viga(a - 0.22, a + 0.22, q[2] - (0.2 if q[2] > Z0 + 0.1 else 0), q[3] + 0.2)
        viga(q[0] - 0.4, q[1] + 0.4, q[3], q[3] + 0.45)
        if q[2] > Z0 + 0.1:
            viga(q[0] - 0.5, q[1] + 0.5, q[2] - 0.35, q[2]); m, n = (q[0] + q[1]) / 2, (q[2] + q[3]) / 2; p0, p1 = pos + s * E * 0.4, pos + s * E * 0.6; p0, p1 = min(p0, p1), max(p0, p1)
            for mn, mx in (((m - 0.09, p0, q[2]), (m + 0.09, p1, q[3])), ((q[0], p0, n - 0.09), (q[1], p1, n + 0.09))): o.append(cx(nome + "cx", mn if eixo == "x" else (mn[1], mn[0], mn[2]), mx if eixo == "x" else (mx[1], mx[0], mx[2]), M_VIGA, bev=0, uv=3))
            for a, b in ((q[0] - 1.75, q[0] - 0.3), (q[1] + 0.3, q[1] + 1.75)):          # venezianas abertas por fora
                p0, p1 = sorted((pos + s * (E + 0.22), pos + s * (E + 0.42))); o.append(cx(nome + "vz", (a, p0, q[2]) if eixo == "x" else (p0, a, q[2]), (b, p1, q[3]) if eixo == "x" else (p1, b, q[3]), M_TABUA_CLARA, bev=0.04, uv=2.5))
    return juntar(o, nome)


def cama(nome, x, y, m):
    o = [cx("b0", (x - 1.75, y - 3.3, Z0 + 0.55), (x + 1.75, y + 3.3, Z0 + 1.05), M_TABUA_CLARA, uv=3)]
    for sx in (-1, 1):
        for sy, h in ((-1, 2.3), (1, 3.7)): o.append(cx("b1", (x + sx * 1.7 - 0.2, y + sy * 3.3 - 0.2, Z0), (x + sx * 1.7 + 0.2, y + sy * 3.3 + 0.2, Z0 + h), M_VIGA, bev=0.06, uv=2))
    o += [cx("b2", (x - 1.6, y + 3.2, Z0 + 1.2), (x + 1.6, y + 3.4, Z0 + 3.3), M_TABUA_CLARA, uv=3), cx("b3", (x - 1.6, y - 3.4, Z0 + 1.0), (x + 1.6, y - 3.2, Z0 + 2.0), M_TABUA_CLARA, uv=3),
          cx("b4", (x - 1.55, y - 3.1, Z0 + 1.0), (x + 1.55, y + 3.1, Z0 + 1.72), M_LENCOL, bev=0.22), cx("b5", (x - 1.72, y - 3.12, Z0 + 0.95), (x + 1.72, y + 0.9, Z0 + 1.90), m, bev=0.24), cx("b6", (x - 1.70, y + 0.55, Z0 + 1.0), (x + 1.70, y + 1.15, Z0 + 1.96), M_LENCOL, bev=0.16), cx("b7", (x - 1.15, y + 1.75, Z0 + 1.62), (x + 1.15, y + 2.95, Z0 + 2.25), M_LENCOL, bev=0.28)]
    for k, (dx, dy) in enumerate(((-0.9, -2.0), (0.7, -0.9))): o.append(cx("b8", (x + dx - 0.45, y + dy - 0.45, Z0 + 1.885), (x + dx + 0.45, y + dy + 0.45, Z0 + 1.925), M_TAP[(k + 1) % 3], bev=0.01))
    return juntar(o, nome)


def chamas(nome, x, y, z, e, n, seed):
    R_ = random.Random(seed); o = []
    for k in range(n):
        a = R_.uniform(0, math.tau); r = R_.uniform(0, 0.55) * e; h = R_.uniform(0.7, 1.5) * e; c_ = cyl("ch", 0, 0, 0, h, 0.26 * e, 0.01, M_CHAMA, C, seg=7); c_.location = (x + r * math.cos(a), y + r * 0.6 * math.sin(a), z); c_.rotation_euler = (R_.uniform(-0.2, 0.2), R_.uniform(-0.25, 0.25), 0); o.append(c_)
    return o


def aplica(o):
    bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4); return o


def construir():
    juntar([cx("p0", (-HX - E, -HY - E, -0.6), (HX + E, HY + E, 0.30), M_CANTARIA, bev=0.1, uv=4), cx("p1", (-HX, -HY, 0.28), (HX, HY, Z0), M_PISO, bev=0, uv=6)], "cas_piso")
    parede("cas_parede_frente", "x", -HX, HX, -HY, [(-5.6, -1.0, Z0, 8.2), (3.0, 6.8, 4.2, 8.0)]); parede("cas_parede_tras", "x", -HX, HX, HY, [])
    parede("cas_parede_e", "y", -HY, HY, HX, [(-2.2, 2.2, 4.2, 8.2)]); parede("cas_parede_d", "y", -HY, HY, -HX, [(-5.6, -2.4, 4.4, 8.0)])
    # porta com tábuas, travessas e argola
    po = [cx("d0", (0.02, -0.16, 0), (4.5, 0.16, 7.6), M_TABUA, bev=0.05, uv=3.5)] + [cx("d1", (0.2, s * 0.16 - 0.07, z), (4.3, s * 0.16 + 0.07, z + 0.55), M_VIGA, bev=0.04, uv=3) for z in (1.0, 5.9) for s in (-1, 1)] + [cx("d2", (3.9, s * 0.30 - 0.12, 3.5), (4.15, s * 0.30 + 0.12, 4.1), M_FERRO, bev=0.05) for s in (-1, 1)]
    p_ = juntar(po, "cas_porta"); p_.location = (-5.55, -HY - 0.30, Z0 + 0.03); p_.rotation_euler = (0, 0, math.radians(0))
    # telhado de palha grossa + empenas + tesouras
    alt = 7.4; t_ = telhado_duas_aguas("t0", -HX - E, HX + E, -HY - E, HY + E, Z0 + H - 0.1, alt, 2.6, M_PALHA_TETO, C, esp=1.2); uv_caixa(t_, 5); bevel(t_, 0.5, 3, harden=False); tt = [t_, cx("t1", (-HX - E - 2.6, -1.0, Z0 + H + alt + 0.5), (HX + E + 2.6, 1.0, Z0 + H + alt + 1.7), M_PALHA_TETO, bev=0.45, uv=4)]
    for s in (-1, 1):
        xa, xb = sorted((s * HX, s * (HX + E))); g_ = poly_prism("t2", [(-HY - E, Z0 + H), (HY + E, Z0 + H), (0, Z0 + H + alt)], xa, xb, M_REBOCO, C, axis="X"); uv_caixa(g_, 8); tt.append(g_)
    for x in (-6, 0, 6): tt += [cx("t3", (x - 0.3, -HY, Z0 + H - 0.5), (x + 0.3, HY, Z0 + H + 0.2), M_VIGA, uv=3), cx("t4", (x - 0.22, -0.25, Z0 + H), (x + 0.22, 0.25, Z0 + H + alt), M_VIGA, uv=3)]
    tt.append(cx("t5", (7.0, 4.6, Z0 + H + 1.0), (9.8, 7.8, Z0 + H + alt + 4.0), M_CANTARIA, bev=0.08, uv=4)); juntar(tt, "cas_teto")
    cama("cas_cama_1", -7.4, 3.9, M_COB[0]); cama("cas_cama_2", -2.6, 3.9, M_COB[1])
    # lareira de pedra (canto direito do fundo)
    la = [cx("l0", (4.6, 5.6, Z0), (9.9, 7.95, Z0 + 0.5), M_CANTARIA, uv=4), cx("l1", (4.8, 6.0, Z0 + 0.4), (5.9, 7.95, Z0 + 4.2), M_CANTARIA, uv=4), cx("l2", (8.7, 6.0, Z0 + 0.4), (9.8, 7.95, Z0 + 4.2), M_CANTARIA, uv=4), cx("l3", (4.6, 5.7, Z0 + 4.1), (9.95, 7.95, Z0 + 4.9), M_VIGA, bev=0.1, uv=3), cx("l4", (5.6, 6.3, Z0 + 4.8), (9.2, 7.95, Z0 + H), M_CANTARIA, uv=4), cx("l5", (5.8, 7.5, Z0 + 0.4), (8.8, 7.95, Z0 + 4.2), M_FERRO, bev=0)]
    for k, (x, y, a) in enumerate(((6.6, 6.75, 0.3), (7.9, 6.75, -0.35), (7.25, 6.6, 1.5))): c_ = cyl("lg", 0, 0, -1.05, 1.05, 0.22, mat=M_TRONCO, c=C, seg=9); c_.rotation_euler = (math.radians(90), 0, a + 1.2); c_.location = (x, y, Z0 + 0.72 + 0.1 * k); uv_caixa(c_, 2); la.append(aplica(c_))
    la += [cyl("cl", 7.25, 6.9, Z0 + 2.3, Z0 + 3.1, 0.55, 0.7, M_FERRO, C, seg=20), cyl("cr", 7.25, 6.9, Z0 + 3.1, Z0 + 4.2, 0.035, mat=M_FERRO, c=C, seg=6)]
    juntar(la, "cas_lareira"); fg = [aplica(o) for o in chamas("f", 7.25, 6.75, Z0 + 0.8, 0.95, 11, 3)]; join(fg, "cas_fogo")
    # móveis: mesa, banquinhos, baú, prateleira, vassoura, tapete, vela, quadro do sol
    mo = [cx("m0", (2.6, -3.1, Z0 + 2.75), (7.4, 0.5, Z0 + 3.05), M_TABUA_CLARA, bev=0.08, uv=3.5)]
    for sx in (3.0, 7.0):
        for sy in (-2.7, 0.1): mo.append(cx("m1", (sx - 0.2, sy - 0.2, Z0), (sx + 0.2, sy + 0.2, Z0 + 2.8), M_VIGA, uv=2))
    for x, y in ((1.2, -1.3), (8.6, -1.3)):
        mo.append(cyl("m2", x, y, Z0 + 1.45, Z0 + 1.72, 0.85, 0.85, M_TABUA_CLARA, C, seg=20)); uv_caixa(mo[-1], 2.5)
        for k in range(3): a = math.tau * k / 3 + 0.5; mo.append(cyl("m3", x + 0.55 * math.cos(a), y + 0.55 * math.sin(a), Z0, Z0 + 1.5, 0.12, mat=M_VIGA, c=C, seg=8))
    mo += [cyl("m4", 4.2, -1.6, Z0 + 3.05, Z0 + 3.35, 0.35, 0.55, M_BARRO, C, seg=20), cyl("m5", 6.3, -0.7, Z0 + 3.05, Z0 + 3.12, 0.42, 0.42, M_BARRO, C, seg=18), cyl("m6", 6.3, -0.7, Z0 + 3.1, Z0 + 3.85, 0.13, mat=M_VELA, c=C, seg=12), cyl("m7", 6.3, -0.7, Z0 + 3.88, Z0 + 4.18, 0.07, 0.005, M_CHAMA, C, seg=8),
           cyl("m8", 5.2, -2.3, Z0 + 3.05, Z0 + 3.95, 0.32, 0.22, M_BARRO, C, seg=18)]
    for k in range(5): a = math.tau * k / 5; mo += [cyl("fl", 5.2 + 0.09 * math.cos(a), -2.3 + 0.09 * math.sin(a), Z0 + 3.8, Z0 + 4.55 + 0.12 * (k % 2), 0.02, mat=M_FOLHAS, c=C, seg=5), sphere("fl2", (5.2 + 0.2 * math.cos(a), -2.3 + 0.2 * math.sin(a), Z0 + 4.62 + 0.12 * (k % 2)), 0.14, M_FLOR, C, sub=2)]
    mo += [cx("ba", (-9.6, -6.9, Z0), (-6.6, -4.9, Z0 + 1.5), M_TABUA, bev=0.1, uv=3), cx("bb", (-9.7, -7.0, Z0 + 1.45), (-6.5, -4.8, Z0 + 2.0), M_TABUA, bev=0.22, uv=3)] + [cx("bc", (x, -7.05, Z0), (x + 0.25, -4.75, Z0 + 2.04), M_FERRO, bev=0.03) for x in (-9.2, -7.2)]
    mo += [cx("pr", (9.1, 3.0, z), (9.95, 5.4, z + 0.18), M_TABUA_CLARA, uv=3) for z in (Z0 + 5.2, Z0 + 6.8)]
    for k, (y, z) in enumerate(((3.4, 5.38), (4.2, 5.38), (4.9, 5.38), (3.7, 6.98), (4.7, 6.98))): mo.append(cyl("pt", 9.5, y, Z0 + z, Z0 + z + (0.55 if k % 2 else 0.85), 0.28, 0.2 + 0.06 * (k % 2), M_BARRO if k % 2 else M_TABUA, C, seg=16))
    vs = [cyl("v0", 0, 0, 1.3, 6.4, 0.10, mat=M_VIGA, c=C, seg=8), cyl("v1", 0, 0, 0, 1.5, 0.55, 0.16, M_PALHA_TETO, C, seg=14)]; v_ = juntar(vs, "vs"); v_.rotation_euler = (0, math.radians(8), 0); v_.location = (8.6, -7.0, Z0 + 0.06); mo.append(aplica(v_))
    juntar(mo, "cas_moveis")
    tp = []
    for k, r in enumerate((3.3, 2.75, 2.2, 1.6, 1.0, 0.45)): tp.append(cyl("tp", -2.0, -2.8, Z0, Z0 + 0.05 + 0.012 * k, r, r, M_TAP[k % 3], C, seg=44))
    join(tp, "cas_tapete")
    # riscos da contagem dos dias: grupos de 4 + traço cruzado, talhados no reboco do fundo
    R_ = random.Random(8); bm = bmesh.new()
    def tr(x0, z0, x1, z1, w=0.055):
        d_ = Vector((x1 - x0, 0, z1 - z0)).normalized(); n_ = Vector((-d_.z, 0, d_.x)) * w; y = HY - 0.02
        a, b = Vector((x0, y, z0)), Vector((x1, y, z1)); q = [a - n_ * 0.5, a + n_ * 0.5, (a + b) / 2 + n_, b + n_ * 0.4, b - n_ * 0.4, (a + b) / 2 - n_]
        bm.faces.new([bm.verts.new(p) for p in q])
    for li in range(5):
        for g_ in range(10 if li < 4 else 6):
            x = -9.0 + g_ * 1.32 + R_.uniform(-0.05, 0.05); z = Z0 + 8.9 - li * 0.98 + R_.uniform(-0.04, 0.04)
            for k in range(4): tr(x + k * 0.23 + R_.uniform(-0.03, 0.03), z + R_.uniform(-0.04, 0.04), x + k * 0.23 + R_.uniform(-0.05, 0.05), z + 0.72)
            tr(x - 0.14, z + 0.12, x + 0.86, z + 0.60)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f_ in bm.faces:
        if f_.normal.y > 0: f_.normal_flip()
    mesh_obj("cas_riscos", bm, M_RISCO, C)
    # fora: degrau, banco, lenha, horta de flores, cerca baixa
    fo = [cx("x0", (-6.6, -HY - 4.0, -0.6), (0.0, -HY - E, 0.24), M_CANTARIA, bev=0.12, uv=4)]
    fo += [cx("x1", (2.6, -HY - 2.6, 1.55), (7.4, -HY - 1.4, 1.8), M_TABUA_CLARA, uv=3)] + [cx("x2", (x, -HY - 2.5, -0.3), (x + 0.3, -HY - 1.5, 1.56), M_VIGA, uv=2) for x in (3.0, 6.7)]
    for j in range(4):
        for i in range(6 - j): c_ = cyl("ln", 0, 0, -1.4, 1.4, 0.42, mat=M_TRONCO, c=C, seg=10); c_.rotation_euler = (math.radians(90), 0, math.radians(90)); c_.location = (HX + 2.4, -5.6 + 0.88 * i + 0.44 * j, 0.42 + 0.74 * j); uv_caixa(c_, 2); fo.append(aplica(c_))
    for k in range(26):
        x = R_.uniform(8.2, 10.4) if k % 2 else R_.uniform(1.0, 2.2); y = -HY - R_.uniform(0.9, 2.6); h = R_.uniform(0.6, 1.2); fo += [cyl("hf", x, y, -0.1, h, 0.035, mat=M_FOLHAS, c=C, seg=5), sphere("hg", (x, y, h + 0.08), 0.17, M_FLOR if k % 3 else M_TAP[0], C, sub=2), sphere("hh", (x, y, 0.16), 0.34, M_FOLHAS, C, sub=2, scale=(1, 1, 0.6))]
    juntar(fo, "cas_fora")
    for n, loc, al, an in (("cam_cas_fora", (-9, -42, 9), (0, 0, 8.0), 50), ("cam_cas_interior", (2.5, -7.2, 7.6), (-4.0, 6.0, 3.0), 75), ("cam_cas_camas", (-5.0, -5.8, 6.2), (-5.0, 5.0, 2.6), 62)):
        cd = bpy.data.cameras.new(n); cd.angle = math.radians(an); o = bpy.data.objects.new(n, cd); CAMS.objects.link(o); o.location = loc; o.rotation_euler = (Vector(al) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()


construir()
fim("Cenarios", "Casinha do herói: exterior de taipa e palha e interior mobiliado (cama, segunda cama, lareira, mesa, riscos dos dias na parede).", ("casa", "casinha", "medieval", "interior"))
