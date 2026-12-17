# Cabeçalho comum de "O céu das ilhas" (casas que flutuam no céu). exec no início de cada script, depois de NOME/NOME_COLECAO.
# Traz _jogo.py (pedra, empty, camera), funções para copiar assets da escola.blend (casas, árvores, carros) e raycast.
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_jogo.py"), encoding="utf-8").read())
ESCOLA = os.path.join(ROOT, "biblioteca", "escola.blend")
TEXCEU = os.path.join(ROOT, "biblioteca", "texturas", "ceu_ilhas")
os.makedirs(TEXCEU, exist_ok=True)
_FONTE = hidden_coll("CEU_FONTES_ESCOLA")


def da_escola(nomes):
    """Copia (append) coleções-asset da escola.blend para uma coleção oculta e devolve {nome: coleção}."""
    falta = [n for n in nomes if n not in bpy.data.collections]
    if falta:
        with bpy.data.libraries.load(ESCOLA, link=False) as (src, dst):
            dst.collections = [n for n in src.collections if n in falta]
        for c in dst.collections:
            if c and c.name not in _FONTE.children:
                _FONTE.children.link(c)
    return {n: bpy.data.collections[n] for n in nomes}


def colocar(src, nome, loc, rz=0.0, s=1.0, c=None):
    """Copia os objetos da coleção 'src' (malhas compartilhadas) sob um empty 'nome' em loc/rz/s."""
    c = c or C
    e = empty(nome, loc, rz, c); e.scale = (s, s, s); e.empty_display_size = 3
    for o in src.all_objects:
        if o.type not in ("MESH", "CURVE", "FONT"):
            continue
        n = o.copy(); n.parent = None
        base = o.name.split(".")[0]
        n.name = f"{nome}__{base}"
        c.objects.link(n)
        n.parent = e; n.matrix_parent_inverse.identity(); n.matrix_basis = o.matrix_world.copy()
    return e


def atualizar():
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def raio(origem, direcao, dist=2000.0):
    dg = atualizar()
    ok, loc, nor, idx, ob, mw = bpy.context.scene.ray_cast(dg, Vector(origem), Vector(direcao).normalized(), distance=dist)
    return (loc, nor, ob) if ok else (None, None, None)


def borda_topo(cx, cy, ztop, ang, rmax, ilha_ob):
    """Distância do centro até a borda do tampo plano na direção 'ang' (procura de fora para dentro)."""
    r = rmax * 1.3
    while r > 1:
        p = (cx + r * math.cos(ang), cy + r * math.sin(ang), ztop + 5)
        loc, nor, ob = raio(p, (0, 0, -1), 8)
        if loc is not None and ob == ilha_ob and loc.z > ztop - 0.5:
            return r
        r -= 0.5
    return 1.0


def superficie_lado(cx, cy, z, ang, rmax, ilha_ob):
    """Ponto da lateral da rocha na altura z e direção ang (raio horizontal de fora para o centro)."""
    o = Vector((cx + rmax * 1.6 * math.cos(ang), cy + rmax * 1.6 * math.sin(ang), z))
    loc, nor, ob = raio(o, Vector((cx, cy, z)) - o, rmax * 1.6)
    return loc if (loc is not None and ob == ilha_ob) else None


def png(nome, arr):
    """Grava um array numpy HxWx3/4 (0..255) como PNG em biblioteca/texturas/ceu_ilhas/."""
    import numpy as np
    h, w = arr.shape[:2]
    ch = arr.shape[2]
    im = bpy.data.images.new(nome, w, h, alpha=(ch == 4))
    a = np.ones((h, w, 4), np.float32)
    a[..., :ch] = arr[::-1].astype(np.float32) / 255.0
    im.pixels.foreach_set(a.ravel())
    p = os.path.join(TEXCEU, nome + ".png")
    im.filepath_raw = p; im.file_format = "PNG"; im.save()
    bpy.data.images.remove(im)
    return p


# ---------- ilha no estilo da referência (tampo de grama com beiral arredondado + rocha escura facetada em cone) ----------
def tex_paleta(nome, base, escuro, claro, tam=1024):
    """Recolore uma textura fotográfica pela luminância numa paleta (escuro -> claro, sRGB 0..1). Mantém o detalhe da foto
    e dá a cor viva da referência. Grava biblioteca/texturas/ceu_ilhas/<nome>.png e devolve o caminho."""
    import numpy as np
    out = os.path.join(TEXCEU, nome + ".png")
    if os.path.exists(out): return out
    im = bpy.data.images.load(tex_path(base + "_diff.jpg"), check_existing=False)
    if im.size[0] > tam: im.scale(tam, tam)
    w, h = im.size
    px = np.array(im.pixels[:], np.float32).reshape(h, w, 4)[..., :3]
    L = px @ np.array([0.3, 0.59, 0.11], np.float32)
    lo, hi = np.percentile(L, 3), np.percentile(L, 97)
    L = np.clip((L - lo) / max(1e-4, hi - lo), 0, 1)[..., None]
    col = np.array(escuro, np.float32) * (1 - L) + np.array(claro, np.float32) * L
    bpy.data.images.remove(im)
    return png(nome, (col * 255).astype(np.uint8)[::-1])


def mat_paleta(name, base, escuro, claro, rough=0.85, normal=1.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = mat_tex(name, tex_paleta(name + "_cor", base, escuro, claro), rough=rough, spec=0.35)
    pn = tex_path(base + "_nor.jpg")
    if os.path.exists(pn) and normal > 0:
        nt = m.node_tree; t = nt.nodes.new("ShaderNodeTexImage")
        img = bpy.data.images.load(pn, check_existing=True); img.colorspace_settings.name = "Non-Color"; img.pack(); t.image = img
        nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = normal
        nt.links.new(t.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs["Normal"], principled(m).inputs["Normal"])
    return m


M_ILHA_GRAMA = mat_paleta("ci_ilha_grama", "grass_ground", (0.27, 0.47, 0.07), (0.72, 0.87, 0.24), rough=0.9, normal=0.5)
M_ILHA_ROCHA = mat_paleta("ci_ilha_rocha", "rock_face_03", (0.12, 0.13, 0.17), (0.44, 0.46, 0.52), rough=0.8, normal=1.4)
M_ILHA_MOITA = mat_flat("ci_ilha_moita", (0.05, 0.2, 0.025), rough=0.85)
M_ILHA_MOITA2 = mat_flat("ci_ilha_moita_clara", (0.11, 0.3, 0.03), rough=0.85)


def ilha_ref(name, x, y, r, ztop, seed=0, ry=0.88, prof=1.35, n=30, moitas=True, c=None):
    """Ilha flutuante no estilo da referência. Tampo plano (z = ztop) com leve abaulado, beiral de grama arredondado que
    dobra para baixo, e embaixo um cone de rocha escura com faces grandes e anguladas (sombreamento chapado) e pontas
    penduradas. r = raio do tampo (em x; em y é r*ry); prof = profundidade do cone em múltiplos de r."""
    c = c or C
    R = random.Random(seed)
    bm = bmesh.new()
    ph = [R.uniform(0, 6.28) for _ in range(3)]
    def contorno(a):   # contorno orgânico suave do tampo
        return 1 + 0.06 * math.sin(2 * a + ph[0]) + 0.04 * math.sin(3 * a + ph[1]) + 0.025 * math.sin(5 * a + ph[2])
    def anel(fr, dz, jit=0.0, jz=0.0):
        vs = []
        for i in range(n):
            a = 2 * math.pi * i / n
            k = contorno(a) * fr * (1 + R.uniform(-jit, jit))
            vs.append(bm.verts.new((x + r * k * math.cos(a), y + r * ry * k * math.sin(a), ztop + dz * r + R.uniform(-jz, jz) * r)))
        return vs
    centro = bm.verts.new((x, y, ztop + 0.025 * r))
    topo = [anel(0.55, 0.018), anel(0.86, 0.006), anel(1.0, 0.0)]
    beiral = [anel(1.035, -0.025), anel(1.03, -0.065), anel(0.985, -0.095)]    # dobra arredondada da grama
    rocha = [anel(0.96, -0.13, 0.04, 0.015), anel(0.86, -0.3, 0.16, 0.08), anel(0.64, -0.6, 0.22, 0.12),
             anel(0.38, -0.92, 0.28, 0.1)]
    ponta = bm.verts.new((x + R.uniform(-0.08, 0.08) * r, y + R.uniform(-0.08, 0.08) * r, ztop - prof * r))
    F_GRAMA, F_ROCHA = [], []
    for i in range(n):
        j = (i + 1) % n
        F_GRAMA.append(bm.faces.new((centro, topo[0][i], topo[0][j])))
    aneis = topo + beiral + rocha
    for k in range(len(aneis) - 1):
        A, B = aneis[k], aneis[k + 1]
        for i in range(n):
            j = (i + 1) % n
            f = bm.faces.new((A[j], A[i], B[i], B[j]))
            (F_GRAMA if k < len(topo) + len(beiral) - 1 else F_ROCHA).append(f)
    for i in range(n):
        j = (i + 1) % n
        F_ROCHA.append(bm.faces.new((rocha[-1][j], rocha[-1][i], ponta)))
    for f in F_GRAMA: f.material_index = 0; f.smooth = True
    for f in F_ROCHA: f.material_index = 1; f.smooth = False
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(name, bm, [M_ILHA_GRAMA, M_ILHA_ROCHA], c, smooth=False)
    for p in ob.data.polygons:
        p.use_smooth = (p.material_index == 0)
    uv_caixa(ob, 7.0)
    # pontas de rocha penduradas (estalactites anguladas)
    bm2 = bmesh.new()
    for s in range(R.randint(5, 8)):
        a = R.uniform(0, 2 * math.pi); fr = R.uniform(0.45, 0.78)
        zb = ztop - r * (0.32 + (0.78 - fr) * 1.3)
        cx, cy = x + r * fr * 0.92 * math.cos(a), y + r * ry * fr * 0.92 * math.sin(a)
        L = r * R.uniform(0.22, 0.45); rr = r * R.uniform(0.07, 0.13)
        g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=5, radius1=0.0, radius2=rr, depth=L)
        for v in g["verts"]:
            v.co.z += zb - L / 2 + r * 0.04
            v.co.x += cx + R.uniform(-0.15, 0.15) * rr; v.co.y += cy + R.uniform(-0.15, 0.15) * rr
    if len(bm2.verts):
        sp = mesh_obj(name + "_pontas", bm2, M_ILHA_ROCHA, c, smooth=False); uv_caixa(sp, 7.0)
    else:
        bm2.free()
    if moitas:   # moitas penduradas no beiral e algumas na rocha
        for i in range(max(8, int(r * 0.9))):
            a = R.uniform(0, 2 * math.pi)
            k = contorno(a) * R.uniform(0.96, 1.02)
            px, py = x + r * k * math.cos(a), y + r * ry * k * math.sin(a)
            sphere(f"{name}_moita_{i}", (px, py, ztop - 0.04 * r), min(4.0, r * R.uniform(0.05, 0.1)), R.choice([M_ILHA_MOITA, M_ILHA_MOITA2]), c, sub=2, scale=(1, 1, 0.8))
        for i in range(R.randint(2, 4)):
            a = R.uniform(0, 2 * math.pi)
            px, py = x + r * 0.86 * math.cos(a), y + r * ry * 0.86 * math.sin(a)
            sphere(f"{name}_moita_rocha_{i}", (px, py, ztop - 0.3 * r), min(3.5, r * R.uniform(0.05, 0.08)), M_ILHA_MOITA, c, sub=2, scale=(1, 1, 0.85))
    return ob


# ---------- escada de corda e madeira (vertical) ----------
M_CORDA = mat_flat("ci_corda", (0.42, 0.3, 0.16), rough=0.95)
M_DEGRAU_MAD = mat_foto("ci_degrau_madeira", "wood_planks", rough=0.85, tint=(0.8, 0.62, 0.45), normal=1.0)


def escada_corda(nome, x, y, z_base, z_topo, rz=0.0, larg=3.6, passo=0.95, c=None, seed=0, balanco=0.6):
    """Escada vertical de duas cordas com degraus de madeira. Degraus ao longo do eixo local X (girado por rz), frente
    para -Y local. Cordas com leve ondulação (balanco) e nó em cada degrau. Devolve (cordas, degraus)."""
    c = c or C
    R = random.Random(seed)
    ca, sa = math.cos(rz), math.sin(rz)
    def P(lx, ly, z):
        return (x + lx * ca - ly * sa, y + lx * sa + ly * ca, z)
    H = z_topo - z_base
    def desvio(z):   # a escada ondula de leve no meio do vão
        t = (z - z_base) / max(1, H)
        return balanco * math.sin(math.pi * t) * math.sin(3 * math.pi * t + seed)
    cordas = []
    for s in (-1, 1):
        pts = [P(s * larg / 2, desvio(z_base + H * k / 40), z_base + H * k / 40) for k in range(41)]
        cordas.append(tube(f"{nome}_corda_{'e' if s < 0 else 'd'}", pts, 0.11, M_CORDA, c))
    bm = bmesh.new()
    z = z_base + 0.6
    while z < z_topo - 0.3:
        dy = desvio(z)
        g = bmesh.ops.create_cube(bm, size=1.0)
        lx0, lx1 = -larg / 2 - 0.25, larg / 2 + 0.25
        th = R.uniform(-0.04, 0.04)
        for v in g["verts"]:
            lx = lx1 if v.co.x > 0 else lx0
            ly = dy + (0.22 if v.co.y > 0 else -0.22)
            zz = z + (0.13 if v.co.z > 0 else -0.13) + th * lx
            v.co = Vector(P(lx, ly, zz))
        for s in (-1, 1):   # nós de corda
            n_ = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.2)
            for v in n_["verts"]:
                v.co = Vector(P(s * larg / 2, dy, z)) + v.co
        z += passo
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    deg = mesh_obj(f"{nome}_degraus", bm, [M_DEGRAU_MAD], c)
    uv_caixa(deg, 2.0)
    return cordas, deg
