"""ÁRVORES DETALHADAS da biblioteca (arvore_a..d e arbusto). Rode com exec() depois do lib.py.
Continua o estilo "brócolis" (copa em tufos arredondados), agora com:
- tronco curvo e afinando, raízes aparentes, galhos que se bifurcam e chegam até cada tufo;
- tufos separados (a copa tem vãos e galhos à vista) cobertos por folhas 3D em raminhos;
- folhas com nervuras pintadas (atlas próprio) e tom por posição: escuro embaixo/dentro, claro em cima.
Tudo é malha + UV simples: funciona igual no Blender e no GLB (three.js)."""
import numpy as np
from mathutils import noise as _nz

ATLAS = os.path.join(ROOT, "biblioteca", "texturas", "arvores", "folhas_atlas.png")
TONS, CEL = 8, 128
# uma linha por planta: (cor escura, cor média, cor clara) em sRGB
PALETAS = [((0.09, 0.27, 0.07), (0.27, 0.54, 0.14), (0.55, 0.76, 0.24)),    # arvore_a
           ((0.12, 0.31, 0.06), (0.35, 0.60, 0.13), (0.66, 0.82, 0.25)),    # arvore_b
           ((0.06, 0.23, 0.08), (0.19, 0.46, 0.15), (0.43, 0.68, 0.23)),    # arvore_c
           ((0.12, 0.33, 0.09), (0.33, 0.63, 0.19), (0.62, 0.85, 0.33)),    # arvore_d
           ((0.08, 0.25, 0.09), (0.24, 0.48, 0.16), (0.48, 0.69, 0.26))]    # arbusto


def gerar_atlas():
    """Pinta a folha (nervura central, nervuras laterais, meia-folha sombreada) em cada tom."""
    if os.path.exists(ATLAS):
        return
    os.makedirs(os.path.dirname(ATLAS), exist_ok=True)
    H, W = CEL * len(PALETAS), CEL * TONS
    px = np.ones((H, W, 4), np.float32)
    v, u = np.mgrid[0:CEL, 0:CEL].astype(np.float32)
    s = ((u + 0.5) / CEL - 0.5) / 0.45          # -1..1 na largura
    t = (v + 0.5) / CEL                          # 0 base .. 1 ponta
    luz = 0.80 + 0.30 * t
    luz = luz * np.where(s > 0, 1.05, 0.93)
    ns = np.zeros_like(s)
    for k in range(6):                           # nervuras laterais em espinha
        d = np.abs(t - (0.10 + k * 0.145 + np.abs(s) * 0.20))
        ns = np.maximum(ns, np.clip(1 - d / 0.016, 0, 1) * np.clip(1.15 - np.abs(s), 0, 1))
    nc = np.clip(1 - np.abs(s) / 0.07, 0, 1)
    luz = luz * (1 + 0.22 * ns + 0.38 * nc)
    for r, (a, b, c) in enumerate(PALETAS):
        a, b, c = map(np.array, (a, b, c))
        for k in range(TONS):
            f = k / (TONS - 1)
            cor = a + (b - a) * (f / 0.5) if f < 0.5 else b + (c - b) * ((f - 0.5) / 0.5)
            px[r * CEL:(r + 1) * CEL, k * CEL:(k + 1) * CEL, :3] = np.clip(luz[..., None] * cor, 0, 1)
    im = bpy.data.images.new("_atlas", W, H, alpha=False)
    im.pixels.foreach_set(px.ravel())
    im.filepath_raw = ATLAS; im.file_format = "PNG"; im.save()
    bpy.data.images.remove(im)


def mat_folhas():
    m = bpy.data.materials.get("folhas_atlas")
    if m:
        return m
    gerar_atlas()
    m = bpy.data.materials.new("folhas_atlas"); m.use_nodes = True
    b = principled(m)
    t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = _img(ATLAS)
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.62
    b.inputs["Specular IOR Level"].default_value = 0.3
    return m


def _perp(d):
    a = Vector((0, 0, 1)) if abs(d.z) < 0.9 else Vector((1, 0, 0))
    x = d.cross(a).normalized()
    return x, d.cross(x).normalized()


def _tubo(bm, pts, raios, seg, raiz=None):
    """Tubo orgânico por uma linha de pontos. raiz=(n, força, altura, fase): engrossa a base em sapopemas."""
    aneis = []; x = None
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        if x is None:
            x, _ = _perp(d)
        if raiz and i < 2:
            d = Vector((0, 0, 1))
        x = (x - d * x.dot(d)).normalized(); y = d.cross(x)
        anel = []
        for k in range(seg):
            a = 2 * math.pi * k / seg
            r = raios[i] * (1 + 0.10 * _nz.noise(Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, p.z * 0.45)) + pts[0]))
            if raiz:
                n, f, alt, fase = raiz
                q = max(0.0, 1 - p.z / alt)
                lobo = max(0.0, math.cos(n * a + fase + 0.5 * math.sin(a + fase))) ** 2.2
                r *= 1 + f * (0.22 * q ** 1.5 + q ** 3.0 * lobo * (0.75 + 0.35 * math.sin(2.3 * a + fase)))
            anel.append(bm.verts.new(p + (x * math.cos(a) + y * math.sin(a)) * r))
        aneis.append(anel)
    for A, B in zip(aneis, aneis[1:]):
        for k in range(seg):
            j = (k + 1) % seg
            bm.faces.new((A[k], A[j], B[j], B[k]))
    bm.faces.new(aneis[-1])


def _curva(p0, p1, p2, n):
    return [(p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t * t) for t in [i / n for i in range(n + 1)]]


def _forma(tf, d):
    """Distância do centro do tufo à superfície na direção d (nuvem: base achatada, contorno irregular)."""
    c, r, sd = tf
    k = r * (1 + 0.30 * _nz.noise(d * 1.7 + Vector((sd, sd * 0.37, -sd))))
    return k * (1.0 if d.z > 0 else 1 - 0.38 * -d.z)


def _copa(nome, tufos, linha, dens, tam, c, rnd, sub=2):
    """Miolo escuro + raminhos de folhas na superfície de cada tufo."""
    cen = sum((t[0] for t in tufos), Vector()) / len(tufos)
    zmin = min(t[0].z - t[1] * 0.6 for t in tufos); zmax = max(t[0].z + t[1] for t in tufos)
    V, F, UV, NO, TM = [], [], [], [], []

    def uv(k, s, t):
        return ((k + 0.5 + s * 0.45) / TONS, (linha + 0.03 + t * 0.94) / len(PALETAS))
    # miolo: fecha a copa para não se ver o céu através das folhas
    for tf in tufos:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
        bm.verts.ensure_lookup_table(); b0 = len(V)
        for v in bm.verts:
            d = v.co.normalized(); V.append(tf[0] + d * _forma(tf, d) * 0.86); NO.append(d)
        for f in bm.faces:
            F.append([b0 + v.index for v in f.verts]); UV += [uv(0, 0.5, 0.35)] * 3
        bm.free()
    nm = 0
    for it, tf in enumerate(tufos):
        ct, r, sd = tf
        n = int(4 * math.pi * r * r * dens)
        for i in range(n):
            z = 1 - 2 * (i + 0.5) / n; a = i * 2.399963 + sd
            d = Vector((math.cos(a) * math.sqrt(1 - z * z), math.sin(a) * math.sqrt(1 - z * z), z))
            d = (d + Vector((rnd.gauss(0, .09), rnd.gauss(0, .09), rnd.gauss(0, .09)))).normalized()
            if d.z < -0.55 and rnd.random() < 0.45:
                continue
            p = ct + d * _forma(tf, d) * rnd.uniform(0.86, 1.03)
            viz = min(((p - o[0]).length / _forma(o, (p - o[0]).normalized()) for j, o in enumerate(tufos) if j != it), default=9)
            if viz < 0.88:
                continue
            dobra_ = 1 - min(1.0, (viz - 0.88) / 0.42)         # 1 = colado no tufo vizinho
            # tom: altura na copa + lado de cima do tufo + acaso
            alt = (p.z - zmin) / (zmax - zmin)
            base = 1.0 + 2.2 * alt + 3.4 * (d.z * 0.5 + 0.5) - 2.6 * dobra_ ** 1.3 + rnd.gauss(0, 0.45)
            nrad = (d * 0.65 + (p - cen).normalized() * 0.45).normalized()
            x, y = _perp(d); g0 = rnd.uniform(0, 6.28); nf = rnd.choice((3, 3, 4))
            nm += 1
            for q in range(nf):                              # raminho: folhas abertas em roseta
                g = g0 + q * 2 * math.pi / nf + rnd.uniform(-.35, .35)
                lado = x * math.cos(g) + y * math.sin(g)
                eixo = (lado + d * rnd.uniform(0.0, 0.42) + Vector((0, 0, -0.30))).normalized()
                larg = eixo.cross(d).normalized()
                nf_ = larg.cross(eixo).normalized()
                if nf_.dot(d) < 0:
                    nf_ = -nf_
                L = tam * rnd.uniform(0.75, 1.25); w = L * rnd.uniform(0.27, 0.34)
                k = int(max(1, min(TONS - 1, round(base + rnd.gauss(0, 0.45)))))
                b0 = len(V); dobra = nf_ * w * 0.38
                PF = ((.20, .78, .8), (.48, 1.0, 1.0), (.77, .60, .5))
                pt = lambda q_, sg: p + eixo * L * q_[0] + larg * (w * q_[1] * sg) + dobra * q_[2] - nf_ * (L * .16 * q_[0] ** 2)
                V.extend([p] + [pt(q_, 1) for q_ in PF] + [p + eixo * L - nf_ * L * .16] + [pt(q_, -1) for q_ in reversed(PF)])
                nn = (nrad * 0.80 + nf_ * 0.38).normalized()
                for sg in (0, 1, 1, 1, 0, -1, -1, -1):
                    NO.append((nn + larg * 0.18 * sg).normalized())
                ud = [uv(k, 0, 0)] + [uv(k, q_[1], q_[0]) for q_ in PF] + [uv(k, 0, 1)] + [uv(k, -q_[1], q_[0]) for q_ in reversed(PF)]
                i1, i2 = [0, 4, 3, 2, 1], [0, 7, 6, 5, 4]
                if (V[b0 + 4] - V[b0]).cross(V[b0 + 2] - V[b0]).dot(nf_) < 0:
                    i1.reverse(); i2.reverse()
                e1, u1 = [b0 + m_ for m_ in i1], [ud[m_] for m_ in i1]
                e2, u2 = [b0 + m_ for m_ in i2], [ud[m_] for m_ in i2]
                F += [e1, e2]; UV += u1 + u2
    me = bpy.data.meshes.new(nome)
    me.from_pydata(V, [], F)
    me.uv_layers.new(name="UVMap").data.foreach_set("uv", np.array(UV, np.float32).ravel())
    me.materials.append(mat_folhas()); me.shade_smooth()
    me.normals_split_custom_set_from_vertices(NO)
    ob = bpy.data.objects.new(nome, me); c.objects.link(ob)
    return ob


def _limpar(c):
    for ob in list(c.objects):
        bpy.data.objects.remove(ob, do_unlink=True)


def arvore(nome, seed, h, rad, linha, mat_tronco, c, n=12, vert=0.62, r_tufo=(0.34, 0.46), r_tronco=0.9,
           garfo=0.62, dens=1.25, tam=0.95, curva=0.7, longe=False):
    """h = altura do tronco até a copa; rad = raio da copa; vert = achatamento; garfo = fração de h onde abre."""
    _limpar(c); rnd = random.Random(seed)
    cz = h + rad * vert
    tufos = [(Vector((rnd.uniform(-.1, .1) * rad, rnd.uniform(-.1, .1) * rad, cz + rad * vert * .78)), rad * .36, seed * 3.1)]
    for i in range(n):                                        # tufos em espiral, abertos o bastante para haver vãos
        el = -0.42 + 1.42 * ((i * 0.618) % 1.0); a = i * 2.399963 + rnd.uniform(-.25, .25) + seed
        d = math.cos(el) * rad * rnd.uniform(0.66, 0.78)
        r = rnd.uniform(*r_tufo) * rad * (1.0 if el > 0 else 0.86)
        tufos.append((Vector((math.cos(a) * d, math.sin(a) * d, cz + math.sin(el) * rad * vert * 0.95)), r, seed * 3.1 + i * 1.7))
    centro = (Vector((0, 0, cz + rad * vert * 0.1)), rad * 0.56, seed * 5.3)     # fecha o meio da copa
    bm = bmesh.new()
    topo = Vector((rnd.uniform(-.5, .5) * curva, rnd.uniform(-.5, .5) * curva, h * 1.12))
    meio = Vector((rnd.choice((-1, 1)) * curva, rnd.uniform(-1, 1) * curva, h * 0.55))
    tr = _curva(Vector((0, 0, -0.15)), meio, topo, 14)
    for k in (0, 1):
        tr[k].x = tr[k].y = 0
    ponta = _curva(topo, topo + (topo - tr[12]) * 1.6, tufos[0][0], 6)[1:]      # o tronco segue inteiro até o alto da copa
    _tubo(bm, tr + ponta, [r_tronco * (1 - 0.42 * i / 14) for i in range(15)] + [r_tronco * 0.58 * (1 - 0.13 * j) for j in range(1, 7)],
          9 if longe else 24, (5, 1.5, h * 0.36, rnd.uniform(0, 6)))
    # galhos-mestres: um para cada grupo de tufos vizinhos; deles saem os secundários
    ngr = 5; ordem = sorted(range(1, len(tufos)), key=lambda i: math.atan2(tufos[i][0].y, tufos[i][0].x))
    grupos = [ordem[i * len(ordem) // ngr:(i + 1) * len(ordem) // ngr] for i in range(ngr)]
    for gi, gr in enumerate(g for g in grupos if g):
        i0 = int(14 * min(0.95, garfo + 0.07 * gi)); p0 = tr[i0]
        alvo = sum((tufos[i][0] for i in gr), Vector()) / len(gr)
        fim = p0.lerp(alvo, 0.62); ctl = Vector((fim.x * 0.72, fim.y * 0.72, p0.z + (fim.z - p0.z) * 0.32))
        rg = r_tronco * 0.46; gm = _curva(p0, ctl, fim, 8)
        _tubo(bm, gm, [rg * (1 - 0.45 * i / 8) for i in range(9)], 5 if longe else 10)
        for k, i in enumerate([] if longe else gr):
            q0 = gm[(8, 6, 5, 7)[k % 4]]; q2 = tufos[i][0] + Vector((0, 0, -.15 * tufos[i][1]))
            q1 = q0.lerp(q2, 0.5) + Vector((rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), -0.25 * tufos[i][1]))
            _tubo(bm, _curva(q0, q1, q2, 6), [rg * 0.55 * (1 - 0.6 * j / 6) for j in range(7)], 7)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh_obj(nome + "_tronco", bm, mat_tronco, c, smooth=True)
    if longe:                                                 # versão leve: poucas folhas, maiores
        dens, tam = dens * 0.17, tam * 2.1
    _copa(nome + "_copa", tufos + [centro], linha, dens, tam, c, rnd, 1 if longe else 2)
    return c


def arbusto(nome, seed, linha, mat_tronco, c):
    _limpar(c); rnd = random.Random(seed)
    tufos = [(Vector(p), r, seed + i * 1.9) for i, (p, r) in enumerate([
        ((0, 0.1, 1.55), 1.35), ((1.25, 0.35, 1.05), 1.1), ((-1.2, 0.15, 1.1), 1.15), ((0.35, -0.95, 0.95), 1.0),
        ((-0.6, -0.8, 0.85), 0.9), ((0.2, 1.1, 1.0), 1.0)])]
    bm = bmesh.new()
    for i, (p, r, _) in enumerate(tufos):
        b = Vector((p.x * .25, p.y * .25, -0.05))
        _tubo(bm, _curva(b, Vector((p.x * .4, p.y * .4, p.z * .6)), p, 4), [0.13 - 0.02 * j for j in range(5)], 6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh_obj(nome + "_galhos", bm, mat_tronco, c, smooth=True)
    _copa(nome + "_m", tufos, linha, 4.5, 0.52, c, rnd)
    return c


PLANTAS = {   # nome: (seed, h, rad, linha da paleta, ajustes)
    "arvore_a": (1, 8.6, 7.2, 0, dict(n=15, vert=0.70, r_tufo=(.29, .38))),                                                  # redonda
    "arvore_b": (2, 7.6, 5.8, 1, dict(n=15, vert=0.98, r_tufo=(.30, .40), r_tronco=0.75, curva=0.5)),                        # alta, em ovo
    "arvore_c": (3, 10.2, 8.6, 2, dict(n=19, vert=0.58, r_tufo=(.24, .33), r_tronco=1.15, garfo=0.48, curva=1.1)),           # grande, aberta
    "arvore_d": (4, 6.2, 5.2, 3, dict(n=12, vert=0.74, r_tufo=(.31, .41), r_tronco=0.62, garfo=0.5, curva=0.9, dens=1.7, tam=0.80))}   # pequena


def todas(pegar, mat_tronco):
    """pegar(nome) -> coleção. Mesmos nomes e porte das antigas: os cenários recebem as novas sem mudar posições.
    arvore_X_longe = mesma árvore em versão leve, para fundos e florestas."""
    L = [arvore(n, s, h, r, l, mat_tronco, pegar(n), **k) for n, (s, h, r, l, k) in PLANTAS.items()]
    L.append(arbusto("arbusto", 5, 4, mat_tronco, pegar("arbusto")))
    L += [arvore(n + "_longe", s, h, r, l, mat_tronco, pegar(n + "_longe"), longe=True, **k) for n, (s, h, r, l, k) in PLANTAS.items()]
    return L
