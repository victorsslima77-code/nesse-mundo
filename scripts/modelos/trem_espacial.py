"""TREM ESPACIAL (episódio "o trem que anda em círculos"): design próprio, trem de passageiros retrô-futurista.
Locomotiva de bico aerodinâmico + 2 vagões de passageiros iguais (clone o vagao_1 no three.js para fazer o trem longo).
Pintura azul-marinho com faixa creme nas janelas, frisos dourados, teto cinza com ventiladores, truques de 2 eixos,
foles de borracha entre os carros. Janelas com DOIS estados: tampas de aço rebitadas (`*_tampas`, visíveis por padrão)
e vidro escuro por baixo (`*_vidros`): esconda as tampas para mostrar o vidro. Portas de correr nomeadas
`<carro>_porta_<d|e>_<1|2>` (deslize em Y no three.js). Origem: topo do trilho (z=0) no centro da bitola, frente -Y.
Bitola: rodas em x = ±4,5. Passo entre carros (centro a centro): vagão 59,2; locomotiva->vagao_1: 61,2."""
import os
NOME, NOME_COLECAO = "trem_espacial", "PROP_TREM_ESPACIAL"
_D = os.path.dirname(os.path.abspath(__file__))
_CAB = os.path.join(os.path.dirname(_D), "modelos", "_cab.py") if os.path.basename(_D) == "rascunho" else os.path.join(_D, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
import sys as _sys
_REF = "--ref" in _sys.argv
if _REF: _sys.argv.remove("--ref")
exec(open(_CAB, encoding="utf-8").read())

# ---------------- materiais ----------------
M_AZUL = mat_flat("trem_azul", (0.025, 0.055, 0.17), rough=0.32, coat=0.7)
M_CREME = mat_flat("trem_creme", (0.86, 0.78, 0.6), rough=0.38, coat=0.5)
M_OURO = mat_flat("trem_dourado", (0.9, 0.62, 0.2), rough=0.28, metal=1.0)
M_TETO = mat_flat("trem_teto", (0.34, 0.36, 0.39), rough=0.5, metal=0.3)
M_CHASSI = mat_flat("trem_chassi", (0.07, 0.07, 0.08), rough=0.6, metal=0.4)
M_RODA = mat_flat("trem_roda", (0.16, 0.06, 0.05), rough=0.45, metal=0.5)
M_ARO = mat_flat("trem_aro", (0.72, 0.72, 0.74), rough=0.25, metal=1.0)
M_VIDRO = mat_flat("trem_vidro", (0.015, 0.05, 0.08), rough=0.04, coat=1.0, spec=0.8)
M_TAMPA = mat_flat("trem_tampa", (0.2, 0.24, 0.29), rough=0.38, metal=0.75)
M_CROMO = mat_flat("trem_cromo", (0.82, 0.82, 0.84), rough=0.18, metal=1.0)
M_FAROL = mat_flat("trem_farol", (1, 0.96, 0.85), rough=0.1, emit=(1, 0.93, 0.75), emit_str=6.0)
M_LANT = mat_flat("trem_lanterna", (0.9, 0.08, 0.05), rough=0.2, emit=(1, 0.1, 0.05), emit_str=3.0)
M_FOLE = mat_flat("trem_fole", (0.05, 0.05, 0.055), rough=0.8)
M_PORTA = mat_flat("trem_porta", (0.74, 0.67, 0.5), rough=0.4, coat=0.4)
M_GRADE = mat_flat("trem_grade", (0.11, 0.12, 0.14), rough=0.55, metal=0.6)
MATS = [M_AZUL, M_OURO, M_CREME, M_TETO, M_VIDRO, M_CHASSI]

# ---------------- perfil da carroceria (meia-seção, x>=0) ----------------
Z0, ZTOP = 4.5, 19.0
PERFIL = [(0, Z0), (5.0, Z0), (5.6, 4.9), (5.9, 5.8), (6.0, 7.0), (6.0, 8.0), (6.0, 8.3), (6.0, 10.8), (6.0, 13.3),
          (6.0, 13.6), (6.0, 14.6), (5.95, 15.5)]
for k in range(1, 11):
    a = math.radians(9 * k)
    PERFIL.append((5.95 * math.cos(a), 15.5 + 3.5 * math.sin(a)))
PERFIL[-1] = (0.0, ZTOP)


def banda(zm):
    if zm < 8.0: return 0
    if zm < 8.3: return 1
    if zm < 13.3: return 2
    if zm < 13.6: return 1
    if zm < 15.5: return 0
    return 3


def anel(sx, sz, zb=Z0):
    meia = [(x * sx, zb + (z - zb) * sz) for x, z in PERFIL]
    esq = [(-x, z) for x, z in reversed(meia[1:-1])]
    return meia + esq          # laço fechado: base centro -> lado +x -> topo -> lado -x


def seg_banda(i):
    n = len(PERFIL)
    j = i if i < n - 1 else (2 * (n - 1) - 1 - i)
    zm = (PERFIL[j][1] + PERFIL[j + 1][1]) / 2 if j + 1 < n else PERFIL[j][1]
    return banda(zm), zm


def carroceria(name, estacoes, nariz=None, c=None):
    """estacoes: [(y, sx, sz)]. nariz=(y_ponta, z_ponta) fecha com leque; senão tampa as pontas."""
    bm = bmesh.new()
    aneis = []
    for y, sx, sz in estacoes:
        aneis.append([bm.verts.new((x, y, z)) for x, z in anel(sx, sz)])
    n = len(aneis[0])
    for k in range(len(aneis) - 1):
        a, b = aneis[k], aneis[k + 1]
        y_m = (estacoes[k][0] + estacoes[k + 1][0]) / 2
        for i in range(n):
            j = (i + 1) % n
            f = bm.faces.new((a[i], a[j], b[j], b[i]))
            bd, zm = seg_banda(i)
            if nariz and y_m < -27.0 and 8.3 <= zm < 15.5:
                bd = 4            # para-brisa contínuo no bico
            f.material_index = bd
            f.smooth = bool(zm > 15.0 or (nariz and y_m < -26))
    ini = bm.faces.new(aneis[0][::-1] if estacoes[0][0] < estacoes[-1][0] else aneis[0])
    ini.material_index = 0
    if nariz:
        yp, zp = nariz
        ponta = bm.verts.new((0, yp, zp))
        u = aneis[-1]
        for i in range(n):
            j = (i + 1) % n
            f = bm.faces.new((u[j], u[i], ponta)); f.smooth = True
            f.material_index = 3 if seg_banda(i)[1] > 15.5 else 0
    else:
        fim_ = bm.faces.new(aneis[-1]); fim_.material_index = 0
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, MATS, c or C)


def rrect(cy, cz, w, h, r, n=5):
    pts = []
    for (ox, oz, a0) in [(w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)]:
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cy + ox + r * math.cos(a), cz + oz + r * math.sin(a)))
    return pts


def placa_lado(name, cy, cz, w, h, r, x0, x1, mat, lado):
    """placa arredondada no costado (lado +1 = +x, -1 = -x)."""
    a, b = (x0, x1) if lado > 0 else (-x1, -x0)
    return poly_prism(name, rrect(cy, cz, w, h, r), a, b, mat, C, axis="X")


def cil_x(name, x0, x1, y, z, r, mat, seg=28, smooth=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=abs(x1 - x0))
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "Y"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=((x0 + x1) / 2, y, z))
    return mesh_obj(name, bm, mat, C, smooth=smooth)


def cil_y(name, y0, y1, x, z, r, mat, seg=20):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=abs(y1 - y0))
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "X"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=(x, (y0 + y1) / 2, z))
    return mesh_obj(name, bm, mat, C, smooth=True)


def juntar(objs, name):
    objs = [o for o in objs if o]
    return join(objs, name) if len(objs) > 1 else (objs[0].__setattr__("name", name) or objs[0])


def truque(p, y0):
    """truque de 2 eixos centrado em y0 (rodas em x = ±4,5, raio 1,6)."""
    out = []
    rodas, aros, cubos = [], [], []
    for dy in (-3.2, 3.2):
        for s in (-1, 1):
            rodas.append(cil_x(f"{p}_r", s * 4.2, s * 4.75, y0 + dy, 1.6, 1.6, M_RODA))
            aros.append(cil_x(f"{p}_fl", s * 4.05, s * 4.22, y0 + dy, 1.6, 1.82, M_ARO))
            cubos.append(cil_x(f"{p}_cubo", s * 4.75, s * 5.05, y0 + dy, 1.6, 0.55, M_ARO))
        out.append(cil_x(f"{p}_eixo", -4.1, 4.1, y0 + dy, 1.6, 0.28, M_CHASSI))
    out.append(juntar(rodas, f"{p}_rodas")); out.append(juntar(aros, f"{p}_frisos")); out.append(juntar(cubos, f"{p}_cubos"))
    lat = []
    for s in (-1, 1):
        lat.append(bloco(f"{p}_lat", (s * 5.05 - 0.28 if s > 0 else s * 5.05 - 0.28, y0 - 5.2, 1.1), (s * 5.05 + 0.28, y0 + 5.2, 2.5), M_CHASSI, 0.18))
        for dy in (-3.2, 3.2):
            lat.append(bloco(f"{p}_caixa", (s * 5.35 - 0.3, y0 + dy - 0.75, 1.0), (s * 5.35 + 0.3, y0 + dy + 0.75, 2.25), M_GRADE, 0.12))
        for dy in (-1.3, 1.3):
            lat.append(cyl(f"{p}_mola", s * 5.05, y0 + dy, 2.5, 3.5, 0.42, 0.42, M_ARO, C, seg=14))
    lat.append(bloco(f"{p}_travessa", (-5.0, y0 - 1.2, 2.3), (5.0, y0 + 1.2, 3.4), M_CHASSI, 0.15))
    out.append(juntar(lat, f"{p}_estrutura"))
    return out


def costado_comum(p, y0, y1, ys_jan, ys_porta, numero=None):
    """janelas (moldura, vidro, tampa rebitada), portas, frisos, estribos e corrimãos nos dois lados."""
    objs = []
    mold, vid, tam, reb, frisos = [], [], [], [], []
    for lado in (1, -1):
        for yc in ys_jan:
            mold.append(placa_lado(f"{p}_m", yc, 10.95, 3.9, 4.3, 0.75, 5.92, 6.12, M_CROMO, lado))
            vid.append(placa_lado(f"{p}_v", yc, 10.95, 3.3, 3.7, 0.55, 5.9, 6.15, M_VIDRO, lado))
            tam.append(placa_lado(f"{p}_t", yc, 10.95, 3.3, 3.7, 0.55, 5.9, 6.24, M_TAMPA, lado))
            xr = lado * 6.27
            for dz in (-1.45, 1.45):
                for dy in (-1.25, 0, 1.25):
                    reb.append(((xr - 0.06, yc + dy - 0.1, 10.95 + dz - 0.1), (xr + 0.06, yc + dy + 0.1, 10.95 + dz + 0.1)))
            for dz in (-0.5, 0.5):     # nervuras da tampa
                reb.append(((xr - 0.04, yc - 1.4, 10.95 + dz - 0.06), (xr + 0.04, yc + 1.4, 10.95 + dz + 0.06)))
        for k, yc in enumerate(ys_porta):
            nm = f"{p}_porta_{'d' if lado > 0 else 'e'}_{k + 1}"
            objs.append(placa_lado(nm + "_vao", yc, 9.9, 4.9, 9.9, 0.6, 5.9, 6.06, M_CHASSI, lado))
            porta = placa_lado(nm, yc, 9.9, 4.4, 9.4, 0.45, 5.9, 6.14, M_PORTA, lado)
            vj = placa_lado(nm + "_janela", yc, 11.6, 2.2, 3.4, 0.5, 5.9, 6.18, M_VIDRO, lado)
            pux = bloco(nm + "_puxador", (lado * 6.14 - 0.08 if lado > 0 else lado * 6.3, yc + 1.4, 8.6), (lado * 6.3 if lado > 0 else lado * 6.14 + 0.08, yc + 1.75, 10.0), M_CROMO, 0.05)
            porta = juntar([porta, vj, pux], nm)
            objs.append(porta)
            xs = (6.0, 7.6) if lado > 0 else (-7.6, -6.0)
            objs.append(bloco(nm + "_estribo", (xs[0], yc - 2.6, 3.4), (xs[1], yc + 2.6, 3.9), M_GRADE, 0.08))
            for dy in (-2.75, 2.75):
                objs.append(tube(nm + "_corrimao", [(lado * 6.05, yc + dy, 5.4), (lado * 6.45, yc + dy, 5.6), (lado * 6.45, yc + dy, 13.0), (lado * 6.05, yc + dy, 13.2)], 0.09, M_CROMO, C))
        if numero:
            objs.append(text_obj(f"{p}_numero_{'d' if lado > 0 else 'e'}", numero, 1.15, (lado * 6.1, (y0 + y1) / 2, 6.6),
                                 (math.pi / 2, 0, math.pi / 2 if lado > 0 else -math.pi / 2), M_OURO, C, font=serif_font(), extrude=0.04))
        for zf in (7.25, 14.25):
            frisos.append(bloco(f"{p}_friso", (lado * 6.0 - 0.06 if lado > 0 else lado * 6.08, y0 + 0.4, zf - 0.07), (lado * 6.08 if lado > 0 else lado * 6.0 + 0.06, y1 - 0.4, zf + 0.07), M_OURO, 0.03))
    objs += [juntar(mold, f"{p}_molduras"), juntar(vid, f"{p}_vidros"), juntar(tam, f"{p}_tampas"),
             boxes(f"{p}_rebites", reb, M_CROMO, C, bev=0.03), juntar(frisos, f"{p}_frisos_dourados")]
    return objs


def fole(p, y_face, sentido):
    """fole de borracha na ponta do carro (sentido +1 = cresce para +y)."""
    an = []
    for k in range(4):
        ya = y_face + sentido * (0.4 * k)
        r = (3.4, 5.6) if k % 2 == 0 else (3.2, 5.35)
        o = oval(f"{p}_fole", r[0], r[1], 0, 0.4, M_FOLE, r_in=(r[0] - 0.55, r[1] - 0.55), n=40, bev=0.06)
        o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, ya + (0.4 if sentido > 0 else 0), 11.0)
        an.append(o)
    return juntar(an, f"{p}_fole")


def chassi_inferior(p, y0, y1, ys_truque):
    objs = [bloco(f"{p}_longarina", (-4.6, y0 + 1.0, 3.35), (4.6, y1 - 1.0, 4.55), M_CHASSI, 0.12)]
    eq = []
    ymid = (y0 + y1) / 2
    eq.append(bloco(f"{p}_caixa_eq", (-3.4, ymid - 8, 2.2), (3.4, ymid - 1, 3.4), M_GRADE, 0.15))
    eq.append(bloco(f"{p}_caixa_eq2", (-2.8, ymid + 1.5, 2.4), (2.8, ymid + 7, 3.4), M_CHASSI, 0.15))
    for s in (-1, 1):
        eq.append(cil_y(f"{p}_tanque", ymid - 7, ymid + 7, s * 3.9, 2.7, 0.6, M_ARO))
    objs.append(juntar(eq, f"{p}_equipamentos"))
    for i, yt in enumerate(ys_truque):
        objs += truque(f"{p}_truque{i + 1}", yt)
    return objs


def teto_detalhes(p, y0, y1, n_vent=4):
    t = []
    L = (y1 - y0)
    for k in range(n_vent):
        yc = y0 + L * (k + 0.5) / n_vent
        t.append(bloco(f"{p}_vent", (-1.8, yc - 2.2, 18.6), (1.8, yc + 2.2, 19.6), M_TETO, 0.25))
        for d in range(4):
            t.append(bloco(f"{p}_vent_aleta", (-1.5, yc - 1.7 + d * 1.1, 19.55), (1.5, yc - 1.4 + d * 1.1, 19.7), M_GRADE, 0.03))
    for s in (-1, 1):   # calhas
        t.append(bloco(f"{p}_calha", (s * 5.6 - 0.12, y0 + 0.5, 16.75), (s * 5.6 + 0.12, y1 - 0.5, 16.95), M_CROMO, 0.04))
    return juntar(t, f"{p}_teto_detalhes")


def pontas(p, y0, y1, lanternas=True):
    o = []
    for y, sg in ((y0, -1), (y1, 1)):
        o.append(bloco(f"{p}_engate", (-0.7, y - (1.9 if sg < 0 else 0), 3.0), (0.7, y + (1.9 if sg > 0 else 0), 4.2), M_CHASSI, 0.15))
        o.append(bloco(f"{p}_para_choque", (-5.0, y - (0.35 if sg < 0 else 0), 3.3), (5.0, y + (0.35 if sg > 0 else 0), 4.4), M_GRADE, 0.12))
        if lanternas:
            for s in (-1, 1):
                o.append(cil_y(f"{p}_lanterna", y - 0.05 if sg > 0 else y - 0.25, y + 0.25 if sg > 0 else y + 0.05, s * 4.6, 6.0, 0.35, M_LANT))
    return o


def parentar(vazio, objs):
    bpy.context.view_layer.update()
    inv = vazio.matrix_world.inverted()
    for ob in objs:
        if ob is None: continue
        ob.parent = vazio
        ob.matrix_parent_inverse = inv


def vazio(name, loc):
    e = bpy.data.objects.new(name, None); e.location = loc; e.empty_display_size = 3; C.objects.link(e); return e


# ---------------- VAGÃO ----------------
def vagao(p, yc, numero):
    y0, y1 = yc - 28, yc + 28
    est = [(y0, 1, 1), (y1, 1, 1)]
    corpo = carroceria(f"{p}_carroceria", est)
    ys_j = [yc + d for d in (-15.5, -10.3, -5.15, 0, 5.15, 10.3, 15.5)]
    objs = [corpo] + costado_comum(p, y0, y1, ys_j, (yc - 23.0, yc + 23.0), numero)
    objs += chassi_inferior(p, y0, y1, (yc - 19.5, yc + 19.5))
    objs.append(teto_detalhes(p, y0, y1, 4))
    objs.append(fole(p, y1, 1)); objs.append(fole(p + "_f", y0, -1))
    objs += pontas(p, y0 - 1.6, y1 + 1.6, lanternas=False)
    for y in (y0, y1):   # paredes das pontas com porta de intercomunicação
        sg = 1 if y == y1 else -1
        objs.append(bloco(f"{p}_porta_inter", (-1.9, y - (0.15 if sg < 0 else 0), 4.8), (1.9, y + (0.15 if sg > 0 else 0), 14.8), M_PORTA, 0.2))
    e = vazio(p, (0, yc, 0)); parentar(e, objs)
    return e


# ---------------- LOCOMOTIVA ----------------
def locomotiva(p, yc):
    y0, y1 = yc - 26, yc + 30          # corpo reto; o bico vai de y0 até y0-14
    est = [(y1, 1, 1), (y0, 1, 1)]
    for k in range(1, 13):
        u = k / 12
        sx = 1 - 0.62 * u ** 1.7
        sz = 1 - 0.7 * u ** 1.25
        est.append((y0 - 13.0 * u, sx, sz))
    corpo = carroceria(f"{p}_carroceria", est, nariz=(y0 - 14.4, 5.9))
    objs = [corpo]
    # janelas laterais da cabine + porta da cabine
    cab = []
    for lado in (1, -1):
        cab.append(placa_lado(f"{p}_cab_m", y0 + 3.0, 11.2, 3.6, 3.8, 0.7, 5.92, 6.12, M_CROMO, lado))
        cab.append(placa_lado(f"{p}_cab_v", y0 + 3.0, 11.2, 3.0, 3.2, 0.5, 5.9, 6.16, M_VIDRO, lado))
        nm = f"{p}_porta_{'d' if lado > 0 else 'e'}_1"
        objs.append(placa_lado(nm + "_vao", y0 + 8.0, 9.9, 4.4, 9.9, 0.6, 5.9, 6.06, M_CHASSI, lado))
        objs.append(juntar([placa_lado(nm, y0 + 8.0, 9.9, 3.9, 9.4, 0.45, 5.9, 6.14, M_PORTA, lado),
                            placa_lado(nm + "_j", y0 + 8.0, 11.7, 2.0, 2.8, 0.5, 5.9, 6.18, M_VIDRO, lado)], nm))
        xs = (6.0, 7.4) if lado > 0 else (-7.4, -6.0)
        objs.append(bloco(nm + "_estribo", (xs[0], y0 + 5.6, 3.4), (xs[1], y0 + 10.4, 3.9), M_GRADE, 0.08))
        # grades do motor (venezianas) no corpo
        ven = []
        for g in range(3):
            gy = y0 + 19 + g * 11
            ven.append(placa_lado(f"{p}_grade", gy, 11.0, 8.0, 4.4, 0.5, 5.9, 6.1, M_GRADE, lado))
            for k in range(7):
                zz = 9.2 + k * 0.6
                ven.append(bloco(f"{p}_aleta", (lado * 6.06 - 0.07 if lado > 0 else lado * 6.22, gy - 3.6, zz - 0.1), (lado * 6.22 if lado > 0 else lado * 6.06 + 0.07, gy + 3.6, zz + 0.1), M_CROMO, 0.03))
        objs.append(juntar(ven, f"{p}_venezianas_{'d' if lado > 0 else 'e'}"))
        # emblema circular dourado + letreiro
        em = oval(f"{p}_emblema", 1.7, 1.7, 0, 0.12, M_OURO, r_in=(1.3, 1.3), n=48, bev=0.03)
        em.rotation_euler = (0, math.pi / 2, 0); em.location = (lado * 6.02 if lado > 0 else lado * 6.14, y0 + 13.0, 11.0)
        disco = oval(f"{p}_emblema_d", 1.3, 1.3, 0, 0.08, M_AZUL, n=48, bev=0.02)
        disco.rotation_euler = (0, math.pi / 2, 0); disco.location = (lado * 6.0 if lado > 0 else lado * 6.08, y0 + 13.0, 11.0)
        circ = oval(f"{p}_emblema_c", 0.75, 0.75, 0, 0.1, M_OURO, r_in=(0.45, 0.45), n=36, bev=0.02)
        circ.rotation_euler = (0, math.pi / 2, 0); circ.location = (lado * 6.04 if lado > 0 else lado * 6.14, y0 + 13.0, 11.0)
        objs.append(juntar([em, disco, circ], f"{p}_emblema_{'d' if lado > 0 else 'e'}"))
        rot = (math.pi / 2, 0, math.pi / 2 if lado > 0 else -math.pi / 2)
        txt = text_obj(f"{p}_letreiro_{'d' if lado > 0 else 'e'}", "EXPRESSO CÍRCULO", 1.25, (lado * 6.1, y0 + 33.0, 6.55), rot, M_OURO, C, font=serif_font(), extrude=0.04)
        objs.append(txt)
        for zf in (7.25, 14.25):
            cab.append(bloco(f"{p}_friso", (lado * 6.0 - 0.06 if lado > 0 else lado * 6.08, y0 + 0.2, zf - 0.07), (lado * 6.08 if lado > 0 else lado * 6.0 + 0.06, y1 - 0.4, zf + 0.07), M_OURO, 0.03))
    objs.append(juntar(cab, f"{p}_cabine_detalhes"))
    # bico: faróis, farol alto, limpa-trilhos, para-choque
    ff = []
    for s in (-1, 1):
        f = cil_y(f"{p}_farol", y0 - 13.6, y0 - 12.6, s * 2.0, 6.3, 0.45, M_FAROL); ff.append(f)
        a = oval(f"{p}_farol_aro", 0.75, 0.75, 0, 0.3, M_CROMO, r_in=(0.55, 0.55), n=32, bev=0.03)
        a.rotation_euler = (math.pi / 2, 0, 0); a.location = (s * 2.0, y0 - 13.3, 6.3); ff.append(a)
    ff.append(sphere(f"{p}_farol_alto", (0, y0 - 3.0, 17.3), 0.6, M_FAROL, C, sub=2, scale=(1, 0.6, 1)))
    objs.append(juntar(ff, f"{p}_farois"))
    # friso dourado no eixo do bico (segue a superfície do topo)
    pts = [(0, y0 + 2, ZTOP + 0.05)]
    for k in range(1, 13):
        u = k / 12; sz = 1 - 0.7 * u ** 1.25
        pts.append((0, y0 - 13.0 * u, Z0 + (ZTOP - Z0) * sz + 0.05))
    pts.append((0, y0 - 14.25, 6.3))
    objs.append(tube(f"{p}_friso_bico", pts, 0.16, M_OURO, C))
    lt = poly_prism(f"{p}_limpa_trilhos", [(y0 - 13.2, 0.7), (y0 - 9.0, 0.7), (y0 - 9.0, 3.4), (y0 - 11.2, 3.4)], -3.6, 3.6, M_CHASSI, C, axis="X")
    bevel(lt, 0.15, 2)
    barras = [bloco(f"{p}_lt_barra", (-3.7, y0 - 13.3 + k * 0.72, 0.8 + k * 0.6), (3.7, y0 - 12.9 + k * 0.72, 1.0 + k * 0.6), M_CROMO, 0.05) for k in range(4)]
    objs += [lt, juntar(barras, f"{p}_lt_barras")]
    objs.append(bloco(f"{p}_saia_bico", (-4.8, y0 - 9.0, 2.6), (4.8, y0 - 4.6, 4.6), M_CHASSI, 0.15))
    # crista dorsal + buzinas + antena
    cr = poly_prism(f"{p}_crista", [(y0 + 1, 18.7), (y0 + 4, 19.9), (y1 - 6, 19.9), (y1 - 2, 18.8)], -0.6, 0.6, M_AZUL, C, axis="X"); bevel(cr, 0.2, 3)
    cf = bloco(f"{p}_crista_friso", (-0.66, y0 + 4, 19.5), (0.66, y1 - 6, 19.75), M_OURO, 0.05)
    buz = [cil_y(f"{p}_buzina", y0 + 3, y0 + 5.2, s * 1.6, 19.0, 0.32, M_CROMO) for s in (-1, 1)]
    objs += [cr, cf, juntar(buz, f"{p}_buzinas")]
    # traseira
    objs.append(fole(p, y1, 1))
    objs.append(bloco(f"{p}_porta_inter", (-1.9, y1, 4.8), (1.9, y1 + 0.15, 14.8), M_PORTA, 0.2))
    objs += chassi_inferior(p, y0 - 2, y1, (y0 + 2.5, y1 - 6.5))
    objs += pontas(p, y1 + 1.6, y1 + 1.6, lanternas=False)[2:]
    e = vazio(p, (0, yc, 0)); parentar(e, objs)
    return e


loco = locomotiva("locomotiva", 0.0)
v1 = vagao("vagao_1", 61.2, "VAGÃO 1")
v2 = vagao("vagao_2", 61.2 + 59.2, "VAGÃO 2")

if _REF:   # bloco de escala (avatar 5,3) só para conferir; fora da coleção do asset
    R = coll("REF_ESCALA")
    box("ref_avatar", (7.8, 8.0, 0), (9.8, 9.0, 5.3), mat_flat("ref", (1, 0.3, 0.1)), R)
    box("ref_avatar2", (7.8, 38.0, 3.9), (9.8, 39.0, 9.2), mat_flat("ref", (1, 0.3, 0.1)), R)

fim("Props/Veiculos", "Trem de passageiros retrô-futurista (design próprio): locomotiva de bico aerodinâmico 'EXPRESSO CÍRCULO' + 2 vagões; azul-marinho, faixa creme, frisos dourados; janelas com tampas de aço (*_tampas) sobre vidro (*_vidros); portas de correr nomeadas. Locomotiva ~12 x 72 x 20; vagão 12 x 59 x 19,7.", ("trem", "espaco", "veiculo", "trem_espacial"))
