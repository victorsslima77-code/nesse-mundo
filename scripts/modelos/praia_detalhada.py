"""CENÁRIO PRAIA DETALHADA: refação da `praia` com as mesmas coordenadas (areia em y < 0, mar em y > 0, calçadão em y -112..-96,
avenida em y -150..-112), agora com areia fotográfica pisada, morros de granito com mata, coqueiros com folíolos 3D,
quiosque, torre e objetos refeitos, e a cidade à beira-mar fechando o horizonte.
Texturas: scripts/modelos/praia_detalhada_texturas.py -> biblioteca/texturas/praia_d/.
Uso: blender -b --factory-startup --python scripts/modelos/praia_detalhada.py"""
import bpy, bmesh, os, sys, math, random
import numpy as np
from mathutils import Vector, Matrix, noise
D = os.path.dirname(os.path.abspath(__file__)); SCRIPTS = os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
for f in ("lib.py", "mat_textura.py", "arvores_lib.py"):
    exec(open(os.path.join(SCRIPTS, f), encoding="utf-8").read())
NOME, NOME_COLECAO, CATALOGO = "praia_detalhada", "CENARIO_PRAIA_DETALHADA", "Cenarios"
DESCRICAO = "Praia em enseada detalhada: areia pisada, coqueiros 3D, morros de granito com mata, quiosque, torre, objetos e cidade à beira-mar."
TAGS = ("praia", "mar", "areia", "coqueiro", "morro", "cidade")
SAIDA = os.path.join(ROOT, "biblioteca", NOME + ".blend")
TX = os.path.join(ROOT, "biblioteca", "texturas", "praia_d")
random.seed(11); R = random.Random(23)
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
V3 = Vector


# ---------------------------------------------------------------- materiais
def mat(nome, cor=None, nor=None, rough=.85, tint=None, forca=1.0, alfa=False, spec=.35):
    p = os.path.join(TX, cor); m = mat_tex(nome, p, rough=rough, tint=tint, spec=spec); b = principled(m); nt = m.node_tree
    if nor:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = _img(os.path.join(TX, nor), True); n = nt.nodes.new("ShaderNodeNormalMap")
        n.inputs["Strength"].default_value = forca; nt.links.new(t.outputs["Color"], n.inputs["Color"]); nt.links.new(n.outputs[0], b.inputs["Normal"])
    if alfa:
        t = next(n for n in nt.nodes if n.type == "TEX_IMAGE"); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
        try: m.surface_render_method = "BLENDED"
        except Exception: pass
        m.use_backface_culling = False
    return m


A_PIS = mat("pd_areia", "areia_cor.jpg", "areia_pisada_nor.jpg", .95, spec=.2)
A_VEN = mat("pd_areia_duna", "areia_cor.jpg", "areia_vento_nor.jpg", .95, spec=.2)
A_MOL = mat("pd_areia_molhada", "molhada.png", None, .22, alfa=True, spec=.5)
ESPUMA = mat("pd_espuma", "espuma.png", None, .7, alfa=True)
FUNDO = mat("pd_fundo_mar", "fundo_cor.jpg", None, .9)
MATO = mat("pd_mato", "mato_cor.jpg", None, .95, spec=.15)
GRANITO = mat("pd_granito", "rocha_morro_cor.jpg", "rocha_nor.jpg", .85, (.80, .85, .90))
PEDRA = mat("pd_pedra", "pedra_cor.jpg", "rocha_nor.jpg", .85, (.66, .74, .84), 1.3)
TRONCO = mat("pd_coqueiro_tronco", "tronco_cor.jpg", "tronco_nor.jpg", .9)
FOLIOLO = mat("pd_coqueiro_folha", "foliolo_cor.png", None, .5); FOLIOLO.use_backface_culling = False
TABUA = mat("pd_tabua", "tabua_cor.jpg", "tabua_nor.jpg", .8)
PALHA = mat("pd_palha", "palha_cor.jpg", "palha_nor.jpg", .95)
ONDAS = mat("pd_calcadao_ondas", "ondas_cor.jpg", None, .7)
CALCADA = mat("pd_calcada", "calcada_cor.jpg", None, .85)
ASFALTO = mat("pd_asfalto", "asfalto_cor.jpg", None, .92)
LONA = [mat(f"pd_lona{i}", f"lona{i}.jpg", None, .9) for i in range(4)]
for m in LONA: m.use_backface_culling = False
REB = [mat(f"pd_reboco{i}", "reboco_cor.jpg", None, .88, t) for i, t in enumerate(((1, .97, .90), (.95, .78, .58), (.70, .83, .88), (.93, .66, .56), (.80, .86, .70), (.98, .90, .68)))]
F = lambda n, c, r=.55, **k: mat_flat("pd_" + n, c, rough=r, **k)
BRANCO, VERM, AMAR, AZUL, VERDE = F("branco", (.84, .83, .79)), F("vermelho", (.74, .07, .05)), F("amarelo", (.93, .62, .05)), F("azul", (.03, .24, .62)), F("verde", (.03, .42, .24))
LARANJA, ROSA, TURQ, PRETO, CINZA = F("laranja", (.90, .30, .03)), F("rosa", (.84, .20, .38)), F("turquesa", (.05, .52, .55)), F("preto", (.03, .03, .035)), F("cinza", (.42, .42, .43))
METAL, VIDRO, MAD, BAMBU = F("metal", (.62, .63, .65), .35, metal=.8), F("vidro", (.045, .075, .095), .12, spec=.8), F("madeira", (.36, .20, .09), .75), F("bambu", (.62, .46, .20), .6)
COCO, COCOV, CORDA, LUZ = F("coco", (.19, .10, .04), .8), F("coco_verde", (.20, .38, .06), .5), F("corda", (.55, .42, .25), .95), F("lampada", (1, .84, .5), .4, emit=(1, .72, .35), emit_str=2.0)
CONCHA, FLOR, AGUA = F("concha", (.88, .70, .60), .5), F("flor", (.52, .10, .48), .6), mat_flat("agua", (.03, .34, .42), rough=.05, alpha=.8)


# ---------------------------------------------------------------- acumulador de malha
class Malha:
    """Junta peças simples numa malha só, com UV por projeção de caixa (tam = unidades por repetição)."""
    def __init__(s, tam=6.0): s.v, s.f, s.uv, s.mi, s.m, s.tam, s.M = [], [], [], [], [], tam, Matrix()
    def _mi(s, mt):
        if mt not in s.m: s.m.append(mt)
        return s.m.index(mt)
    def face(s, ps, mt, uv=None, tam=None):
        ps = [Vector(p) for p in ps]
        if uv is None:
            n = Vector()
            for i in range(len(ps)): n += ps[i].cross(ps[(i + 1) % len(ps)])
            ax = max(range(3), key=lambda i: abs(n[i])); a, b = ((1, 2), (0, 2), (0, 1))[ax]; t = tam or s.tam; uv = [(p[a] / t, p[b] / t) for p in ps]
        i0 = len(s.v); s.v += [s.M @ p for p in ps]; s.f.append(list(range(i0, i0 + len(ps)))); s.uv += uv; s.mi.append(s._mi(mt))
    def bm(s, bm, mt, tam=None):
        bm.normal_update()
        for f in bm.faces: s.face([v.co.copy() for v in f.verts], mt, tam=tam)
        bm.free()
    def caixa(s, mn, mx, mt, bev=0.0, rot=None, tam=None):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); d = [mx[i] - mn[i] for i in range(3)]; c = V3([(mx[i] + mn[i]) / 2 for i in range(3)])
        for v in bm.verts: v.co = V3([v.co[i] * d[i] for i in range(3)])
        if bev: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(bev, min(d) * .45), segments=1, affect="EDGES")
        for v in bm.verts: v.co = (rot @ v.co if rot else v.co) + c
        s.bm(bm, mt, tam)
    def torno(s, perfil, mt, seg=16, c=(0, 0, 0), alt=None):
        """perfil [(r, z)...] girado em Z. alt = segundo material em gomos alternados."""
        c = V3(c)
        for i in range(len(perfil) - 1):
            (r0, z0), (r1, z1) = perfil[i], perfil[i + 1]
            for k in range(seg):
                a, b = math.tau * k / seg, math.tau * (k + 1) / seg; P = lambda r, z, t: c + V3((r * math.cos(t), r * math.sin(t), z))
                ps = [P(r0, z0, a), P(r0, z0, b), P(r1, z1, b), P(r1, z1, a)]; us = [(k / seg * 4, z0 / s.tam), ((k + 1) / seg * 4, z0 / s.tam), ((k + 1) / seg * 4, z1 / s.tam), (k / seg * 4, z1 / s.tam)]
                if r0 < 1e-5: ps, us = ps[1:], us[1:]
                elif r1 < 1e-5: ps, us = ps[:3], us[:3]
                s.face(ps, alt if alt and k * 8 // seg % 2 else mt, us)
    def tubo(s, pts, raio, mt, seg=8, v_tam=None):
        pts = [V3(p) for p in pts]; rr = raio if isinstance(raio, (list, tuple)) else [raio] * len(pts); an = []; x = None; L = 0; vs = []
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            if x is None: x = d.cross(V3((0, 0, 1)) if abs(d.z) < .9 else V3((1, 0, 0))).normalized()
            x = (x - d * x.dot(d)).normalized(); y = d.cross(x); an.append([p + (x * math.cos(math.tau * k / seg) + y * math.sin(math.tau * k / seg)) * rr[i] for k in range(seg)])
            L += (p - pts[i - 1]).length if i else 0; vs.append(L / (v_tam or s.tam))
        for i in range(len(pts) - 1):
            for k in range(seg):
                j = (k + 1) % seg; s.face([an[i][k], an[i][j], an[i + 1][j], an[i + 1][k]], mt, [(k / seg, vs[i]), ((k + 1) / seg, vs[i]), ((k + 1) / seg, vs[i + 1]), (k / seg, vs[i + 1])])
        s.face(an[0][::-1], mt); s.face(an[-1], mt)
    def bola(s, c, r, mt, sub=2, esc=(1, 1, 1)):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
        for v in bm.verts: v.co = V3((v.co.x * esc[0] + c[0], v.co.y * esc[1] + c[1], v.co.z * esc[2] + c[2]))
        s.bm(bm, mt)
    def malha(s, nome, ang=40, solda=True):
        me = bpy.data.meshes.new(nome); me.from_pydata(s.v, [], s.f); me.uv_layers.new(name="UVMap").data.foreach_set("uv", np.array(s.uv, np.float32).ravel())
        for m in s.m: me.materials.append(m)
        me.polygons.foreach_set("material_index", s.mi)
        if solda:
            b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts, dist=.0005); b.to_mesh(me); b.free()
        me.shade_smooth()
        if ang < 180: me.set_sharp_from_angle(angle=math.radians(ang))
        return me
    def obj(s, nome, loc=(0, 0, 0), rz=0.0, ang=40, rot=None, solda=True):
        ob = bpy.data.objects.new(nome, s.malha(nome, ang, solda)); ob.location = loc; ob.rotation_euler = rot or (0, 0, rz); C.objects.link(ob); return ob


def copia(nome, me, loc, rz=0.0, esc=1.0, rx=0.0):
    ob = bpy.data.objects.new(nome, me); ob.location = loc; ob.rotation_euler = (rx, 0, rz); ob.scale = (esc,) * 3 if not isinstance(esc, tuple) else esc; C.objects.link(ob); return ob


# ---------------------------------------------------------------- terreno
nz = lambda x, y, z=0.0: noise.noise(V3((x, y, z)))
def fbm(x, y, s, o=4): return sum(nz(x * 2 ** k, y * 2 ** k, s + k * 7.1) * .5 ** k for k in range(o))
def suave(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def costa(x): return 7 * math.sin(x * .018 + .4) + 3 * math.sin(x * .061 + 1.3) + 1.2 * math.sin(x * .17)


def h_terreno(x, y):
    y = y - costa(x)
    if y <= 0:
        z = .6 - y * .028 + .5 * nz(x * .03, y * .03)
        z += .55 * math.exp(-((y + 13 + 1.5 * math.sin(x * .11)) / 4.5) ** 2)                 # berma: degrau que a maré deixa
        z += suave(-8, -18, y) * (.16 * nz(x * .22, y * .22, 4) + .10 * nz(x * .5, y * .5, 9))   # areia revolvida
        if y < -58:
            z += suave(-58, -88, y) * (2.2 + 1.7 * fbm(x * .045, y * .07, 3, 3))                  # dunas da restinga
        z -= max(0.0, 1.0 + y / 5) * .4
        if y < -88: z = min(z, 4.4 + .3 * nz(x * .2, y * .2, 5))
        if y < -93: z = min(z, 4.0)
    else:
        z = .2 - y * .32 if y < 40 else .2 - 40 * .32 - (y - 40) * .04
        z = max(z + .6 * nz(x * .05, y * .05, 1), -22)
    return z


def grade(xs, ys, fh, fmat, nome, tam):
    P = np.array([[(x, y, fh(x, y)) for x in xs] for y in ys]); nx, ny = len(xs), len(ys); me = bpy.data.meshes.new(nome)
    fs, mi, uv, ms = [], [], [], []
    for j in range(ny - 1):
        for i in range(nx - 1):
            q = [P[j, i], P[j, i + 1], P[j + 1, i + 1], P[j + 1, i]]; m = fmat(q)
            if m is None: continue
            if m not in ms: ms.append(m)
            fs.append([j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i]); mi.append(ms.index(m)); t = tam.get(m, 24)
            if m in (GRANITO, PEDRA):
                n = np.cross(q[2] - q[0], q[3] - q[1]); a = 0 if abs(n[1]) > abs(n[0]) else 1; uv += [(p[a] / t, p[2] / t) for p in q]
            else: uv += [(p[0] / t, p[1] / t) for p in q]
    me.from_pydata(P.reshape(-1, 3).tolist(), [], fs); me.uv_layers.new(name="UVMap").data.foreach_set("uv", np.array(uv, np.float32).ravel())
    for m in ms: me.materials.append(m)
    me.polygons.foreach_set("material_index", mi); b = bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b, geom=[v for v in b.verts if not v.link_faces], context="VERTS"); b.to_mesh(me); b.free(); me.shade_smooth()
    ob = bpy.data.objects.new(nome, me); C.objects.link(ob); return ob


def mat_terreno(q):
    cx, cy = (q[0][0] + q[2][0]) / 2, (q[0][1] + q[2][1]) / 2; y = cy - costa(cx)
    return FUNDO if y > 9 else (A_VEN if y < -64 + 5 * math.sin(cx * .05) else A_PIS)
xs = [x for x in range(-440, -200, 8)] + [x * 2.5 for x in range(-80, 81)] + [x for x in range(208, 449, 8)]
ys = [-130 + 2 * k for k in range(76)] + [22 + 7 * k for k in range(1, 52)]
grade(xs, ys, h_terreno, mat_terreno, "terreno_areia", {A_PIS: 21, A_VEN: 17, FUNDO: 30})


def faixa(nome, m, y0, y1, dz, tam, n=5, dobra=0):
    """tira que acompanha a linha d'água (areia molhada, espuma)"""
    me = Malha(); st = 4
    for x in range(-440, 440, st):
        for k in range(n):
            P = lambda X, t: V3((X, costa(X) + y0 + (y1 - y0) * t, h_terreno(X, costa(X) + y0 + (y1 - y0) * t) + dz)); a, b = k / n, (k + 1) / n
            me.face([P(x, b), P(x + st, b), P(x + st, a), P(x, a)], m, [(x / tam, b), ((x + st) / tam, b), ((x + st) / tam, a), (x / tam, a)])
    return me.obj(nome, ang=180)
faixa("areia_molhada", A_MOL, 6, -13, .035, 44, 10)
agua = plane("agua", (-900, -8, 0), (900, 900, 0), .6, AGUA, C)
e = Malha(); st = 4                                    # espuma da beira, rente à água
for x in range(-440, 440, st):
    for a, b in ((0, .5), (.5, 1)):
        P = lambda X, t: V3((X, costa(X) + 9 - 8.5 * t, max(.64, h_terreno(X, costa(X) + 9 - 8.5 * t) + .05)))
        e.face([P(x, b), P(x + st, b), P(x + st, a), P(x, a)], ESPUMA, [(x / 22, b), ((x + st) / 22, b), ((x + st) / 22, a), (x / 22, a)])
e.obj("espuma_beira", ang=180)

# ---------------------------------------------------------------- morros
def pico(x, y, cx, cy, rx, ry, h, p, q, s):
    """monolito: topo arredondado e paredões (p alto = paredão; q = quanto afina)"""
    ux, uy = (x - cx) / rx, (y - cy) / ry; a = math.atan2(uy, ux); d = math.hypot(ux, uy) * (1 + .16 * nz(math.cos(a) * 1.6, math.sin(a) * 1.6, s) + .06 * nz(math.cos(a) * 5, math.sin(a) * 5, s + 3))
    return h * (1 - d ** p) ** q if d < 1 else -3.0
PICOS_E = [(-262, 62, 66, 74, 158, 2.7, .80, 1), (-196, 46, 48, 44, 42, 2.0, 1.1, 2), (-350, 20, 95, 110, 104, 2.0, 1.2, 3), (-420, -70, 90, 80, 78, 2.0, 1.3, 4)]
PICOS_D = [(286, 92, 84, 86, 122, 2.5, .85, 5), (222, 58, 44, 46, 36, 2.0, 1.1, 6), (372, 60, 78, 120, 176, 2.2, 1.0, 7), (425, -60, 95, 90, 84, 2.0, 1.3, 8)]
def f_morro(L):
    def f(x, y):
        hs = [pico(x, y, *p) for p in L]; h = max(hs); seg = sorted(hs)[-2]
        if h <= 0: return -3.0
        h += max(0, seg) * .12; k = suave(0, 25, h); return h + k * (5.5 * fbm(x * .035, y * .035, 2, 4) + 2.0 * abs(nz(x * .13, y * .13, 6)))
    return f
def mat_morro(q):
    if max(p[2] for p in q) <= -2.5: return None
    n = np.cross(q[2] - q[0], q[3] - q[1]); n = n / (np.linalg.norm(n) + 1e-9); z = sum(p[2] for p in q) / 4
    return GRANITO if abs(n[2]) < .50 + .16 * nz(q[0][0] * .04, q[0][1] * .04, 8) or z < 6 + 5 * nz(q[0][0] * .06, q[0][1] * .06, 9) else MATO
FE, FD = f_morro(PICOS_E), f_morro(PICOS_D); passo = lambda a, b, s: [a + s * k for k in range(int((b - a) / s) + 1)]
grade(passo(-520, -140, 4), passo(-160, 150, 4), FE, mat_morro, "morro_esquerdo", {GRANITO: 62, MATO: 34})
grade(passo(170, 530, 4), passo(-160, 190, 4), FD, mat_morro, "morro_direito", {GRANITO: 62, MATO: 34})
SERRA = [(-520, -560, 190, 130, 170, 1.8, 1.2, 11), (-300, -600, 170, 130, 210, 1.9, 1.1, 12), (-150, -520, 110, 90, 120, 2.0, 1.2, 13), (10, -640, 190, 140, 190, 1.8, 1.2, 14), (105, -610, 105, 95, 262, 1.75, 1.05, 15), (240, -560, 150, 110, 165, 1.9, 1.1, 16), (430, -600, 190, 140, 235, 1.9, 1.1, 17), (640, -420, 170, 190, 190, 1.8, 1.2, 18), (-690, -380, 170, 200, 180, 1.8, 1.2, 19)]
FS = f_morro(SERRA); grade(passo(-880, 830, 12), passo(-800, -200, 12), FS, mat_morro, "serra_fundo", {GRANITO: 110, MATO: 60})
ILHAS = [(-150, 720, 110, 60, 62, 2.0, 1.0, 21), (-60, 745, 60, 40, 30, 2.0, 1.1, 22), (260, 830, 150, 70, 88, 2.1, 1.0, 23)]
FI = f_morro(ILHAS); grade(passo(-290, 430, 8), passo(640, 920, 8), FI, mat_morro, "ilhas", {GRANITO: 50, MATO: 40})


# mata: 5 copas prontas (malhas compartilhadas) espalhadas onde o morro não é paredão
TMP = bpy.data.collections.new("tmp")
def copa_mata(nome, linha, sd, n, dens, tam, sub):
    r = random.Random(sd); t = [(V3((0, 0, 3.4)), 3.5, sd)] + [(V3((math.cos(a) * 2.9, math.sin(a) * 2.9, r.uniform(1.8, 3.2))), r.uniform(2.1, 2.9), sd + i) for i, a in enumerate([math.tau * k / n + r.uniform(-.3, .3) for k in range(n)])]
    ob = _copa(nome, t, linha, dens, tam, TMP, r, sub); me = ob.data; bpy.data.objects.remove(ob); return me
PERTO = [copa_mata(f"mata_copa{k}", l, 3 + k * 5, 4, .16, 2.3, 2) for k, l in enumerate((0, 2, 4, 1, 2))]
LONGE = [copa_mata(f"mata_longe{k}", l, 40 + k * 5, 3, .035, 4.0, 1) for k, l in enumerate((0, 2, 4))]
def semeia(f, x0, x1, y0, y1, n, dist, malhas, e0, e1, nome, zmin, lim=1.15):
    pts = []; cel = {}
    for _ in range(n * 24):
        if len(pts) >= n: break
        x, y = R.uniform(x0, x1), R.uniform(y0, y1); z = f(x, y)
        if z < zmin: continue
        if math.hypot(f(x + 3, y) - z, f(x, y + 3) - z) / 3 > lim: continue
        k = (int(x // dist), int(y // dist))
        if any(math.hypot(x - q[0], y - q[1]) < dist for a in (-1, 0, 1) for b in (-1, 0, 1) for q in cel.get((k[0] + a, k[1] + b), ())): continue
        cel.setdefault(k, []).append((x, y)); pts.append((x, y, z))
    for i, (x, y, z) in enumerate(pts):
        s = R.uniform(e0, e1); copia(f"{nome}{i}", R.choice(malhas), (x, y, z - 1.2 * s), R.uniform(0, 6.28), (s, s, s * R.uniform(.85, 1.25)))
    print("[modelo]", nome, len(pts))
semeia(FE, -500, -145, -150, 140, 430, 7.0, PERTO, .9, 1.65, "mata_e", 7, 1.75)
semeia(FD, 178, 520, -150, 180, 430, 7.0, PERTO, .9, 1.65, "mata_d", 7, 1.75)
semeia(FS, -860, 820, -790, -300, 900, 19, LONGE, 3.0, 4.8, "mata_serra", 6, 2.0)
semeia(FI, -280, 420, 650, 900, 170, 10, LONGE, 1.5, 2.5, "mata_ilha", 5, 2.0)


# ---------------------------------------------------------------- pedras
def malha_pedra(sd, sub):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); r = random.Random(sd)
    cortes = [(V3((r.gauss(0, 1), r.gauss(0, 1), r.gauss(.2, .8))).normalized(), r.uniform(.55, .84)) for _ in range(14)]
    for v in bm.verts:
        p = v.co.copy()
        for n, d in cortes:                                # facetas de rocha quebrada
            k = p.dot(n)
            if k > d: p -= n * (k - d) * .97
        p *= 1 + .07 * noise.noise(p * 2.2 + V3((sd, 0, 0))) + .04 * noise.noise(p * 6 + V3((0, sd, 0))); p.z *= .78; v.co = p
    m = Malha(1.6); m.bm(bm, PEDRA); return m.malha(f"pedra_base{sd}", 38)
PEDRAS = [malha_pedra(k, 4) for k in range(5)]
def pedra(nome, x, y, r, z=None, f=h_terreno): return copia(nome, R.choice(PEDRAS), (x, y, (f(x, y) if z is None else z) + r * .12), R.uniform(0, 6.28), (r * R.uniform(.85, 1.2), r * R.uniform(.85, 1.2), r * R.uniform(.75, 1.1)))
i = 0
for cx, cy, n, sx, sy in ((-158, 14, 15, 15, 26), (190, 22, 15, 15, 28), (-150, -22, 7, 12, 12), (186, -30, 7, 12, 14)):   # costões
    for k in range(n):
        x, y, rr = cx + R.gauss(0, sx), cy + R.gauss(0, sy), R.uniform(2.2, 9.5) * (1 if k < n * .6 else .4)
        if any(math.hypot(x - bx, y - by) < rr * 1.25 + m_ for bx, by, m_ in ((-146, -24, 11), (-122, -22, 11), (150, -18, 16), (140, -50, 2), (-125, -50, 2), (-120, -55, 2), (130, -40, 7), (-110, -30, 8))): continue   # longe de barcos, torre, coqueiros e toalhas
        pedra(f"pedra_ponta{i}", x, y, rr); i += 1
for k, (x, y, r) in enumerate(((-12, 30, 3.5), (8, 44, 5), (-28, 52, 4), (22, 26, 2.5), (35, 60, 6), (-40, 35, 3), (0, 70, 7))): pedra(f"pedra_fundo{k}", x, y, r)
for k, (x, y, r) in enumerate(((-100, -6, 2.6), (-104, -3, 1.5), (-96.5, -4, 1.0), (112, -44, 2.2), (115, -46, 1.2))): pedra(f"pedra_areia{k}", x, y, r)


# ---------------------------------------------------------------- coqueiros
def coqueiro_malhas(sd, alt, incl):
    r = random.Random(sd); m = Malha(); n = 22
    def eixo(t): return V3((incl * alt * (1.35 * t - .35 * t * t) * t, .35 * math.sin(t * 3.1 + sd), alt * t))
    pts = [eixo(k / n) - V3((0, 0, .9 if k == 0 else 0)) for k in range(n + 1)]
    raios = [(.50 - .17 * k / n + .55 * math.exp(-k / n * 13)) * (1.05 if k % 2 else .96) for k in range(n + 1)]
    m.tubo(pts, raios, TRONCO, 14, 5.2); tr = m.malha(f"coq{sd}_tronco", 180)
    topo = pts[-1]; fo = Malha(); cc = Malha(2)
    def fronde(a, elev, L, tom, seca=False):
        d = V3((math.cos(a), math.sin(a), 0)); lado = V3((-d.y, d.x, 0)); K = 11; p = topo + d * .25 + V3((0, 0, .1)); e = elev; P = [p.copy()]; E = [e]
        for k in range(K):
            p = p + (d * math.cos(e) + V3((0, 0, math.sin(e)))) * (L / K); e -= (.085 + .012 * k) * (1.5 if seca else 1) * r.uniform(.85, 1.15); e = max(e, -1.5); P.append(p.copy()); E.append(e)
        fo.tubo(P, [.17 * (1 - .9 * k / K) + .012 for k in range(K + 1)], FOLIOLO, 4)
        fo.uv[-(K * 16 + 8):] = [((5.5 if not seca else 7.5) / 8, .5)] * (K * 16 + 8)
        N = 25
        for q in range(N):
            t = .13 + .86 * q / (N - 1); x = t * K; k = min(K - 1, int(x)); b = P[k].lerp(P[k + 1], x - k); e_ = E[k]; fr = d * math.cos(e_) + V3((0, 0, math.sin(e_))); cima = lado.cross(fr); cima = cima if cima.z > 0 else -cima
            l = L * .30 * math.sin(math.pi * min(1, .16 + .80 * t)) ** .7 * r.uniform(.9, 1.08); w = .20 if not seca else .12
            for sg in (-1, 1):
                if seca and r.random() < .35: continue
                ab = .62 + .55 * t; u = (lado * sg * math.cos(ab * .72) + fr * math.sin(ab * .72) + cima * .22).normalized(); u = (u + V3((r.gauss(0, .05), r.gauss(0, .05), r.gauss(0, .05)))).normalized()
                cai = V3((0, 0, -1)) * l * (.30 + .12 * r.random() + (.35 if seca else 0)); wd = fr * w
                p0, p1, p2, p3 = b, b + u * l * .36 + cai * .10, b + u * l * .72 + cai * .45, b + u * l * .97 + cai
                tt = tom + r.choice((-1, 0, 0, 1)); tt = max(0, min(5, tt)) if not seca else r.choice((6, 7, 7)); uv = lambda s_, v: ((tt + .5 + .42 * s_) / 8, v)
                fo.face([p0 - wd * .5, p0 + wd * .5, p1 + wd, p1 - wd], FOLIOLO, [uv(-1, 0), uv(1, 0), uv(1, .36), uv(-1, .36)])
                fo.face([p1 - wd, p1 + wd, p2 + wd * .75, p2 - wd * .75], FOLIOLO, [uv(-1, .36), uv(1, .36), uv(1, .72), uv(-1, .72)])
                fo.face([p2 - wd * .75, p2 + wd * .75, p3], FOLIOLO, [uv(-1, .72), uv(1, .72), uv(0, 1)])
    a0 = r.uniform(0, 6)
    for k in range(19):
        c = k / 18; fronde(a0 + k * 2.39996, 1.32 - 1.45 * c + r.uniform(-.06, .06), (9.0 + 3.6 * math.sin(math.pi * (.15 + .7 * c))) * r.uniform(.93, 1.07), int(4.2 - 2.6 * c + .5))
    for k in range(4): fronde(a0 + 1 + k * 1.7, -.75 - .2 * r.random(), 7.5, 7, True)
    for k in range(9):
        a = k * .7 + r.uniform(-.2, .2); z = -.45 - .55 * (k % 3) * .6; cc.bola(topo + V3((math.cos(a) * .72, math.sin(a) * .72, z)), .46, COCOV if k % 3 else COCO, 2, (.92, .92, 1.15))
    for k in range(10): a = k * .628; cc.tubo([topo + V3((math.cos(a) * .25, math.sin(a) * .25, -.9)), topo + V3((math.cos(a) * .5, math.sin(a) * .5, .2)), topo + V3((math.cos(a) * .42, math.sin(a) * .42, .9))], [.12, .2, .06], MAD, 5)
    me = fo.malha(f"coq{sd}_folhas", 180, solda=False); ns = []                     # normais puxadas para cima: luz macia na copa
    for v in me.vertices: ns.append((v.normal * (1 if v.normal.z > 0 else -1) * .55 + (v.co - topo).normalized() * .30 + V3((0, 0, .45))).normalized())
    me.normals_split_custom_set_from_vertices(ns); return tr, me, cc.malha(f"coq{sd}_cocos", 60)
COQ = [coqueiro_malhas(s, a, i) for s, a, i in ((1, 25, .10), (2, 28, .22), (3, 21, .34), (4, 24, .05), (5, 30, .15))]
def coqueiro(nome, x, y, esc=1.0, rz=None, v=None):
    rz = R.uniform(0, 6.28) if rz is None else rz; T = COQ[v if v is not None else R.randrange(5)]; z = h_terreno(x, y) if y > -95 else 4.9
    for me, s in zip(T, ("tronco", "folhas", "cocos")): copia(f"{nome}_{s}", me, (x, y, z), rz, esc)
for k, x in enumerate(range(-200, 201, 22)): coqueiro(f"coqueiro_c{k}", x + R.uniform(-3, 3), -90 + R.uniform(-2, 2), R.uniform(.9, 1.12))
for k, (x, y, v, rz) in enumerate(((-60, -40, 2, 1.7), (-42, -30, 2, 1.1), (70, -45, 1, 1.9), (95, -32, 2, 1.3), (140, -50, 4, 2.2), (-120, -55, 1, 1.0), (30, -60, 4, 1.5), (76, -49, 3, .4), (-125, -50, 2, 2.4))): coqueiro(f"coqueiro_a{k}", x, y, R.uniform(.85, 1.05), rz, v)

exec(open(os.path.join(D, "praia_detalhada_objetos.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- câmeras (16:9) e saída
CAM = coll("CAM_PRAIA_DETALHADA")
for n, p, t, lente in (("cam_areia", (-70, -14, 7.5), (20, 30, 10), 28), ("cam_aereo", (-70, -118, 62), (30, 30, 0), 24), ("cam_mar", (40, 96, 26), (-5, -110, 18), 26), ("cam_calcadao", (-64, -105, 11), (40, -60, 9), 26), ("cam_heroi", (14, -42, 4.5), (2, 60, 30), 22)):
    cd = bpy.data.cameras.new(n); cd.lens = lente; cd.clip_end = 5000; o = bpy.data.objects.new(n, cd); o.location = p; o.rotation_euler = (V3(t) - V3(p)).to_track_quat("-Z", "Y").to_euler(); CAM.objects.link(o)
sc = bpy.context.scene; sc.camera = bpy.data.objects["cam_areia"]; sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
tri = 0
for ob in C.all_objects:
    if ob.type == "MESH": tri += sum(len(p.vertices) - 2 for p in ob.data.polygons)
mark_asset(C, CATALOGO, DESCRICAO, TAGS); save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos", len(C.all_objects), "triangulos", tri)
