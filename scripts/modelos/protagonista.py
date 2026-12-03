"""PROTAGONISTA do canal: avatar de blocos durão, jaqueta laranja aberta com gola abaixada, cabelo espetado para cima.
Uso: blender -b --factory-startup --python scripts/rascunho/protagonista.py -- [--saida biblioteca/rascunho/protagonista/protagonista.blend]
Texturas desenhadas à mão (rosto e roupa): biblioteca/texturas/protagonista/ (geradas por protagonista_texturas.py, com Pillow);
ficam empacotadas dentro do .blend.
Construído na ORIGEM, apoiado em z=0, frente para -Y. Esquerda do personagem (_e) = +X."""
import bpy, bmesh, os, sys, math, argparse
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "rosto.py"), encoding="utf-8").read())      # rosto em camadas (kit de expressões)

NOME = "protagonista"
NOME_COLECAO = "PERSONAGEM_PROTAGONISTA"
CATALOGO = "Personagens"
DESCRICAO = ("Protagonista do canal: avatar de blocos (5,3 de altura), jaqueta laranja aberta com gola abaixada, "
             "camiseta preta, jeans grafite rasgado no joelho, luvas pretas sem dedos, botas pretas, cabelo preto espetado para cima, curativo na bochecha. "
             "Esqueleto com ossos nos pivôs; rosto em camadas do kit (presets protagonista_*), curativo fixo.")
TAGS = ("personagem", "protagonista", "avatar", "jaqueta laranja", "durao")
TEXDIR = os.path.join(ROOT, "biblioteca", "texturas", "protagonista")
EXPRESSOES = ("durao", "confiante", "bravo", "espanto", "medo", "choro", "gargalhada")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)   # EEVEE, AgX, céu HDRI e sol aprovados
C = coll(NOME_COLECAO)


def lin(c):
    """sRGB 0-255 -> linear 0-1"""
    return tuple(((v / 255) / 12.92) if v / 255 <= 0.04045 else (((v / 255) + 0.055) / 1.055) ** 2.4 for v in c)


# ---------- materiais (plástico liso e fosco; textura só nos traços desenhados à mão) ----------
def plastico(m, rough=0.55):
    b = principled(m)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = 0.08
    b.inputs["Specular IOR Level"].default_value = 0.42 if rough < 0.7 else 0.25
    return b


def mat_cor(name, rgb255, rough=0.55, coat=0.08):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = plastico(m, rough)
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Base Color"].default_value = (*lin(rgb255), 1)
    return m


def carrega(arq):
    img = bpy.data.images.load(os.path.join(TEXDIR, arq), check_existing=True)
    img.pack()
    return img


def mat_img(name, arq, rough=0.55, alpha=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = plastico(m, rough)
    t = m.node_tree.nodes.new("ShaderNodeTexImage")
    t.name = t.label = "expressao" if alpha else "traços"
    t.image = carrega(arq)
    t.interpolation = "Linear"
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"])
    if alpha:
        m.node_tree.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
        try:
            m.surface_render_method = "BLENDED"
        except Exception:
            m.blend_method = "BLEND"
        m.use_backface_culling = True
    return m


PELE = (214, 160, 122)
M_PELE = mat_cor("prot_pele", PELE, 0.62)
M_CABELO = mat_cor("prot_cabelo", (34, 28, 27), 0.85, coat=0.0)
M_LUVA = mat_cor("prot_luva", (26, 25, 28), 0.6)
M_BOTA = mat_cor("prot_bota", (22, 21, 24), 0.5)
M_SOLA = mat_cor("prot_sola", (168, 160, 148), 0.7)
M_LARANJA = mat_cor("prot_jaqueta", (240, 112, 24), 0.55)
M_FORRO = mat_cor("prot_forro", (52, 50, 54), 0.6)
M_TRONCO = mat_img("prot_tronco", "tronco.png")
M_MANGA = mat_img("prot_manga", "manga.png")
M_PERNA = mat_img("prot_perna", "perna.png")
# rosto: material de camadas (serve qualquer preset de biblioteca/rosto/expressoes.json);
# 'marcas' = curativo fixo do personagem
M_ROSTO = material_rosto("prot_rosto", marcas=os.path.join(TEXDIR, "marcas.png"))
aplicar_expressao(M_ROSTO, "protagonista_durao")      # rosto padrão (kit de camadas)


# ---------- bloco com UV em atlas 3x2 (+X, -X, +Y / -Y, +Z, -Z) ----------
def bloco(name, mn, mx, mat, bev=0.1):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector([(mn[i] + mx[i]) / 2 + v.co[i] * (mx[i] - mn[i]) for i in range(3)])
    uv = bm.loops.layers.uv.new("UVMap")
    dx, dy, dz = (mx[0] - mn[0]), (mx[1] - mn[1]), (mx[2] - mn[2])
    for f in bm.faces:
        n = f.normal
        ax = max(range(3), key=lambda i: abs(n[i]))
        idx = {(0, 1): 0, (0, -1): 1, (1, 1): 2, (1, -1): 3, (2, 1): 4, (2, -1): 5}[(ax, 1 if n[ax] > 0 else -1)]
        r, c = divmod(idx, 3)
        for l in f.loops:
            x, y, z = l.vert.co
            fx, fy, fz = (x - mn[0]) / dx, (y - mn[1]) / dy, (z - mn[2]) / dz
            u, w = {0: (fy, fz), 1: (1 - fy, fz), 2: (1 - fx, fz), 3: (fx, fz), 4: (fx, fy), 5: (fx, 1 - fy)}[idx]
            u, w = 0.004 + u * 0.992, 0.004 + w * 0.992
            l[uv].uv = ((c + u) / 3, 1 - (r + 1) / 2 + w / 2)
    ob = mesh_obj(name, bm, mat, C)
    if bev:
        bevel(ob, bev, 3)
    return ob


# ---------- casca em arco (gola, nuca do cabelo) ----------
def casca(name, a0, a1, r_in0, r_out0, z0, r_in1, r_out1, z1, mats, n=40, mat_dentro=None):
    """a = ângulo em graus, 0 = frente (-Y), 90 = esquerda do personagem (+X)."""
    bm = bmesh.new()
    rings = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        s, c = math.sin(a), -math.cos(a)
        rings.append([bm.verts.new((r * s, r * c, z)) for r, z in
                      ((r_in0, z0), (r_out0, z0), (r_out1, z1), (r_in1, z1))])
    for i in range(n):
        A, B = rings[i], rings[i + 1]
        for k in range(4):
            f = bm.faces.new((A[k], B[k], B[(k + 1) % 4], A[(k + 1) % 4]))
            if k == 3 and mat_dentro is not None:
                f.material_index = 1
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(name, bm, [mats] + ([mat_dentro] if mat_dentro else []), C)
    bevel(ob, 0.025, 2)
    return ob


# ---------- medidas (unidades da skill) ----------
Z_QUADRIL, Z_OMBRO = 2.0, 4.0
CAB_Z0, CAB_R, CAB_H, CAB_ARR = 4.06, 0.74, 1.24, 0.2
CAB_MEIO = CAB_Z0 + CAB_H / 2


def construir():
    objs = {}
    # tronco 2x1x2 (jaqueta aberta + camiseta)
    objs["tronco"] = bloco("tronco", (-1, -0.5, Z_QUADRIL), (1, 0.5, Z_OMBRO), M_TRONCO, 0.12)
    # pernas 0,98 de largura: jeans + bota com sola
    for lado, s in (("e", 1), ("d", -1)):
        x0, x1 = sorted((s * 0.01, s * 0.99))
        objs[f"perna_{lado}"] = bloco(f"perna_{lado}", (x0, -0.49, 0.45), (x1, 0.49, Z_QUADRIL), M_PERNA, 0.1)
        bx0, bx1 = sorted((s * 0.0, s * 1.0))
        objs[f"sapato_{lado}"] = bloco(f"sapato_{lado}", (bx0, -0.66, 0.12), (bx1, 0.52, 0.56), M_BOTA, 0.12)
        objs[f"sola_{lado}"] = bloco(f"sola_{lado}", (bx0 - s * 0.0, -0.69, 0.0), (bx1, 0.55, 0.15), M_SOLA, 0.05)
        # braços 0,98: manga laranja + luva preta
        ax0, ax1 = sorted((s * 1.01, s * 1.99))
        objs[f"braco_{lado}"] = bloco(f"braco_{lado}", (ax0, -0.49, 2.42), (ax1, 0.49, Z_OMBRO), M_MANGA, 0.12)
        # mão com luva sem dedos: parte de cima preta, dedos de fora em cor de pele
        hx0, hx1 = sorted((s * 1.05, s * 1.95))
        luva = bloco(f"mao_{lado}", (hx0, -0.45, 2.16), (hx1, 0.45, 2.46), M_LUVA, 0.0)
        fx0, fx1 = sorted((s * 1.09, s * 1.91))
        dedos = bloco(f"dedos_{lado}", (fx0, -0.41, 1.96), (fx1, 0.41, 2.18), M_PELE, 0.0)
        objs[f"mao_{lado}"] = join([luva, dedos], f"mao_{lado}")
        bevel(objs[f"mao_{lado}"], 0.07, 3)
    # pescoço
    objs["pescoco"] = cyl("pescoco", 0, 0, Z_OMBRO - 0.04, CAB_Z0 + 0.06, 0.42, mat=M_PELE, c=C, seg=32)
    # cabeça cilíndrica arredondada (torno de um perfil)
    bm = bmesh.new()
    prof = [(0.0, 0.0), (CAB_R - CAB_ARR, 0.0)]
    for i in range(1, 9):
        a = math.radians(-90 + 90 * i / 8)
        prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_ARR + CAB_ARR * math.sin(a)))
    for i in range(0, 9):
        a = math.radians(90 * i / 8)
        prof.append((CAB_R - CAB_ARR + CAB_ARR * math.cos(a), CAB_H - CAB_ARR + CAB_ARR * math.sin(a)))
    prof.append((0.0, CAB_H))
    vs = [bm.verts.new((r, 0, z)) for r, z in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=64, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, CAB_Z0))
    objs["cabeca"] = mesh_obj("cabeca", bm, M_PELE, C, smooth=True)
    # faixa do rosto padrão (150° na frente, UV 1024x520), igual para qualquer avatar
    objs["rosto"] = faixa_rosto("rosto", C, CAB_MEIO, raio=CAB_R, altura=CAB_H - 2 * CAB_ARR + 0.12, mat=M_ROSTO)
    # gola abaixada: desenhada na própria jaqueta (textura do tronco)
    # ---- cabelo: calota + nuca + espetos para cima ----
    partes = []
    topo_z = CAB_Z0 + CAB_H - 0.22
    # calota: mesma forma do topo da cabeça (parede reta + borda arredondada), 0,02 maior, para nada da pele vazar
    bm = bmesh.new()
    folga = 0.02
    prof = [(CAB_R + folga, CAB_Z0 + CAB_H - 0.32)]
    for i in range(0, 9):
        a = math.radians(90 * i / 8)
        prof.append((CAB_R - CAB_ARR + (CAB_ARR + folga) * math.cos(a), CAB_Z0 + CAB_H - CAB_ARR + (CAB_ARR + folga) * math.sin(a)))
    prof.append((0.0, CAB_Z0 + CAB_H + folga))
    vs = [bm.verts.new((r, 0, z)) for r, z in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=48, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    partes.append(mesh_obj("cabelo_calota", bm, M_CABELO, C, smooth=True))
    partes.append(casca("cabelo_nuca", 82, 278, CAB_R - 0.03, CAB_R + 0.01, CAB_Z0 + 0.5, CAB_R - 0.03, CAB_R + 0.01, topo_z + 0.03,
                        M_CABELO, n=36))
    # espetos COLADOS NA CABEÇA: mechas achatadas que nascem na linha do cabelo, encostadas na superfície,
    # e sobem quase na vertical, passando pouco do topo (pontas baixas e rombudas)
    def espeto(i, base, dirv, rhat, L, r, achata):
        dirv = dirv.normalized()
        rh = (rhat - dirv * rhat.dot(dirv)).normalized()       # radial (espessura)
        t = dirv.cross(rh).normalized()                         # tangencial (largura)
        M = Matrix((t, rh, dirv)).transposed().to_4x4()
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=r, radius2=0.015, depth=L)
        for v in bm.verts:
            v.co = Vector((v.co.x, v.co.y * achata, v.co.z + L / 2))
        bmesh.ops.transform(bm, matrix=M, verts=bm.verts)
        bmesh.ops.translate(bm, verts=bm.verts, vec=base)
        partes.append(mesh_obj(f"cabelo_espeto{i}", bm, M_CABELO, C, smooth=True))

    # mechas pontudas COLADAS NA LATERAL DA CABEÇA: o anel externo sobe reto, com a face de fora na vertical
    # (continua a parede do cilindro da cabeça); pontas quase niveladas no topo (miolo só um pouco mais alto)
    RH = CAB_R + 0.05
    Z_PONTA = CAB_Z0 + CAB_H + 0.315              # pontas: 3/4 da versão anterior (~0,3 acima do topo da cabeça)
    def dir_mecha(rhat, incl):
        d = math.radians(incl)
        return rhat * math.cos(d) + Vector((0, 0, math.sin(d)))
    # camada 1: anel externo (15 mechas) SEM DEGRAU: a face de fora de cada mecha fica no raio da cabeça (+0,01)
    # e sobe na vertical, continuando a parede do cilindro da cabeça
    R_FORA = CAB_R + 0.025
    ESP = 0.30 * 0.42                                 # meia espessura da mecha (raio x achatamento)
    for k in range(15):
        phi = -180 + 24 * k + 12
        af = abs(((phi + 180) % 360) - 180)          # 0 = frente, 180 = nuca
        f = math.radians(phi)
        rhat = Vector((math.sin(f), -math.cos(f), 0))
        zb = 5.0 - 0.2 * (af / 180)
        base = rhat * (R_FORA - ESP) + Vector((0, 0, zb))
        ponta = rhat * (R_FORA - 0.02) + Vector((0, 0, Z_PONTA + (0.04, 0.0, -0.04)[k % 3]))
        v = ponta - base
        espeto(k, base, v, rhat, v.length, 0.30, 0.42)
    # camada 2: anel interno (8 mechas), pontas só um pouco acima do anel externo
    z2 = CAB_Z0 + CAB_H - 0.04
    for k in range(8):
        phi = -180 + 45 * k + 22.5
        f = math.radians(phi)
        rhat = Vector((math.sin(f), -math.cos(f), 0))
        L = (Z_PONTA + (0.045, 0.022)[k % 2] - z2) / math.sin(math.radians(86))
        espeto(20 + k, rhat * 0.45 + Vector((0, 0, z2)), dir_mecha(rhat, 86), rhat, L, 0.30, 0.55)
    # miolo: 3 mechas no centro, praticamente no mesmo nível
    for j, (x, y) in enumerate(((0.0, -0.12), (-0.18, 0.15), (0.18, 0.15))):
        rhat = Vector((x, y, 0)).normalized()
        z3 = CAB_Z0 + CAB_H - 0.02
        espeto(40 + j, Vector((x, y, z3)), Vector((0, 0, 1)), rhat, Z_PONTA + 0.06 - z3, 0.30, 0.7)
    objs["cabelo"] = join(partes, "cabelo")
    return objs


def esqueleto(objs):
    arm = bpy.data.armatures.new("esqueleto_protagonista")
    rig = bpy.data.objects.new("rig_protagonista", arm)
    C.objects.link(rig)
    rig.show_in_front = True
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.edit_bones
    def osso(nome, cab, cauda, pai=None):
        b = eb.new(nome); b.head, b.tail = Vector(cab), Vector(cauda)
        if pai:
            b.parent = eb[pai]
        return b
    osso("raiz", (0, 0, 0), (0, 0.8, 0))
    osso("quadril", (0, 0, Z_QUADRIL), (0, 0, Z_QUADRIL + 0.5), "raiz")
    osso("tronco", (0, 0, Z_QUADRIL), (0, 0, Z_OMBRO), "quadril")
    osso("cabeca", (0, 0, Z_OMBRO), (0, 0, CAB_Z0 + CAB_H), "tronco")       # pivô no pescoço
    for lado, s in (("e", 1), ("d", -1)):
        osso(f"braco_{lado}", (s * 1.5, 0, Z_OMBRO - 0.22), (s * 1.5, 0, 2.0), "tronco")   # pivô no ombro
        osso(f"perna_{lado}", (s * 0.5, 0, Z_QUADRIL), (s * 0.5, 0, 0.0), "quadril")        # pivô no quadril
    bpy.ops.object.mode_set(mode="OBJECT")
    liga = {"tronco": "tronco", "pescoco": "cabeca", "cabeca": "cabeca", "rosto": "cabeca", "cabelo": "cabeca",
            }
    for lado in ("e", "d"):
        liga.update({f"braco_{lado}": f"braco_{lado}", f"mao_{lado}": f"braco_{lado}", f"perna_{lado}": f"perna_{lado}",
                     f"sapato_{lado}": f"perna_{lado}", f"sola_{lado}": f"perna_{lado}"})
    bpy.context.view_layer.update()
    for nome, osso_nome in liga.items():
        ob = objs[nome]
        mw = ob.matrix_world.copy()
        ob.parent = rig; ob.parent_type = "BONE"; ob.parent_bone = osso_nome
        bpy.context.view_layer.update()
        ob.matrix_world = mw
    return rig


objs = construir()
rig = esqueleto(objs)
rig["expressoes"] = "kit: biblioteca/rosto/expressoes.json (presets protagonista_* são as dele)"
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
