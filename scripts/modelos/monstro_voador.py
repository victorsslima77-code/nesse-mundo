"""MONSTRO VOADOR v2 (gárgula alada gigante): escultura orgânica em campo de distância (OpenVDB), pele assada em textura, esqueleto com pele deformável.
Uso: blender -b --factory-startup --python scripts/rascunho/monstro_voador.py -- [--saida ...] [--rapido]
Origem entre os pés, z=0, frente para -Y; unidades da skill (avatar 5,3; monstro ~17 de altura em pé, envergadura ~38).
--rapido: malha mais grossa e sem assar texturas (só para conferir a forma)."""
import bpy, bmesh, os, sys, math, argparse, random, time
import numpy as np
from mathutils import Vector, noise
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
NOME = "monstro_voador"; NOME_COLECAO = "PERSONAGEM_MONSTRO_VOADOR"; CATALOGO = "Personagens"
DESCRICAO = "Gárgula alada gigante (~17 de altura, envergadura ~38): corpo musculoso cor de cobre manchado, crânio ósseo com cristas, asas membranosas ocre com dedos articulados, mandíbula e garras."
TAGS = ("personagem", "monstro", "voador", "asas", "antagonista", "criatura")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida"); ap.add_argument("--rapido", action="store_true")
ARGS = ap.parse_args(argv)
SAIDA = ARGS.saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
TEXDIR = os.path.join(ROOT, "biblioteca", "texturas", NOME)
bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)
T0 = time.time()
def log(*a): print("[mv %5.1fs]" % (time.time() - T0), *a, flush=True)

# ---------------------------------------------------------------- primitivas (campo de distância)
# prim = (tipo, dados, k, osso, op)   op: +1 soma suave, -1 subtrai suave
CORPO, CABECA = [], []
def cone(L, a, b, ra, rb, k, osso, op=1): L.append(("c", (np.array(a, float), np.array(b, float), ra, rb), k, osso, op))
def elip(L, c, r, k, osso, op=1, rot=(0, 0, 0)):
    L.append(("e", (np.array(c, float), np.array(r, float), np.array(Euler([math.radians(v) for v in rot]).to_matrix()).T), k, osso, op))

def sdf(tipo, d, X, Y, Z):
    if tipo == "c":
        a, b, r1, r2 = d
        ba = b - a; l2 = ba @ ba; rr = r1 - r2; a2 = l2 - rr * rr; il2 = 1 / l2
        px, py, pz = X - a[0], Y - a[1], Z - a[2]
        y = px * ba[0] + py * ba[1] + pz * ba[2]; z = y - l2
        x2 = (px * l2 - ba[0] * y) ** 2 + (py * l2 - ba[1] * y) ** 2 + (pz * l2 - ba[2] * y) ** 2
        y2 = y * y * l2; z2 = z * z * l2
        kk = np.sign(rr) * rr * rr * x2
        out = (np.sqrt(np.maximum(x2 * a2 * il2, 0)) + y * rr) * il2 - r1
        out = np.where(np.sign(y) * a2 * y2 < kk, np.sqrt(x2 + y2) * il2 - r1, out)
        return np.where(np.sign(z) * a2 * z2 > kk, np.sqrt(x2 + z2) * il2 - r2, out)
    c, r, R = d
    px, py, pz = X - c[0], Y - c[1], Z - c[2]
    q = [R[i, 0] * px + R[i, 1] * py + R[i, 2] * pz for i in range(3)]
    k0 = np.sqrt(sum((q[i] / r[i]) ** 2 for i in range(3)))
    k1 = np.sqrt(sum((q[i] / (r[i] ** 2)) ** 2 for i in range(3)))
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6)

def caixa(tipo, d):
    if tipo == "c":
        a, b, r1, r2 = d
        return np.minimum(a - r1, b - r2), np.maximum(a + r1, b + r2)
    m = max(d[1]); return d[0] - m, d[0] + m

def espelha(p):
    tipo, d, k, osso, op = p
    M = np.array([-1, 1, 1.0]); osso = osso[:-2] + "_d" if osso.endswith("_e") else osso
    if tipo == "c": return (tipo, (d[0] * M, d[1] * M, d[2], d[3]), k, osso, op)
    S = np.diag(M); return (tipo, (d[0] * M, d[1], d[2] @ S), k, osso, op)   # elipsoide é simétrico nos próprios eixos

def campo(L, mn, mx, h):
    """Metade x>=0 avaliada, depois espelhada."""
    nx = int(mx[0] / h) + 1; ys = np.arange(mn[1], mx[1], h, np.float32); zs = np.arange(mn[2], mx[2], h, np.float32)
    xs = np.arange(0, nx, dtype=np.float32) * h
    F = np.full((nx, len(ys), len(zs)), 5.0, np.float32)
    for p in L:
        for q in ((p, espelha(p)) if caixa(p[0], p[1])[0][0] < p[2] + 4 * h and abs(caixa(p[0], p[1])[0][0] + caixa(p[0], p[1])[1][0]) > 1e-6 else (p,)):
            tipo, d, k, _, op = q; lo, hi = caixa(tipo, d); m = k + 4 * h
            i0, i1 = np.searchsorted(xs, [lo[0] - m, hi[0] + m]); j0, j1 = np.searchsorted(ys, [lo[1] - m, hi[1] + m]); k0, k1 = np.searchsorted(zs, [lo[2] - m, hi[2] + m])
            if i0 >= i1 or j0 >= j1 or k0 >= k1: continue
            X, Y, Z = xs[i0:i1, None, None], ys[None, j0:j1, None], zs[None, None, k0:k1]
            v = sdf(tipo, d, X, Y, Z).astype(np.float32); S = F[i0:i1, j0:j1, k0:k1]
            if op > 0:
                t = np.maximum(k - np.abs(S - v), 0) / k; S[:] = np.minimum(S, v) - t * t * k * 0.25
            else:
                v = -v; t = np.maximum(k - np.abs(S - v), 0) / k; S[:] = np.maximum(S, v) + t * t * k * 0.25
    return np.concatenate([F[:0:-1], F], 0), (-(nx - 1) * h, ys[0], zs[0])

def malha(nome, L, mn, mx, h):
    import openvdb as vdb
    F, o = campo(L, mn, mx, h); bg = 3 * h
    F = np.clip(F, -bg, bg)
    gr = vdb.FloatGrid(bg); gr.copyFromArray(F.astype(np.float32))
    gr.transform = vdb.createLinearTransform(h)
    P, Q = gr.convertToQuads(0.0)
    P = P + np.array(o, np.float32)
    me = bpy.data.meshes.new(nome); me.from_pydata(P.tolist(), [], Q[:, ::-1].tolist()); me.update()
    ob = bpy.data.objects.new(nome, me); C.objects.link(ob)
    bm = bmesh.new(); bm.from_mesh(me)
    # só a maior ilha fica (remove bolhas internas)
    vis, melhor = set(), []
    for v in bm.verts:
        if v.index in vis: continue
        pilha, ilha = [v], []; vis.add(v.index)
        while pilha:
            u = pilha.pop(); ilha.append(u)
            for e in u.link_edges:
                w = e.other_vert(u)
                if w.index not in vis: vis.add(w.index); pilha.append(w)
        if len(ilha) > len(melhor): melhor = ilha
    keep = set(v.index for v in melhor); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.index not in keep], context="VERTS")
    bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.shade_smooth()
    log(nome, "verts", len(me.vertices)); return ob

# ================================================================ ANATOMIA (lado +x; o resto é espelhado)
K = CORPO
elip(K, (0, .15, 12.2), (1.62, 1.12, 1.95), .5, "tronco"); elip(K, (0, .12, 10.1), (1.12, .78, 1.7), .5, "barriga")
elip(K, (0, .15, 8.95), (1.38, .95, .95), .5, "quadril"); elip(K, (0, -.30, 8.05), (.48, .46, .55), .35, "quadril")
cone(K, (0, .35, 13.4), (0, -.25, 15.3), .78, .62, .4, "pescoco")
cone(K, (.30, -.45, 13.75), (.62, -.15, 15.1), .16, .20, .14, "pescoco")                     # esternocleido
cone(K, (.30, .62, 14.6), (2.0, .38, 13.75), .42, .42, .35, "tronco")                         # trapézio
cone(K, (.20, -.72, 13.62), (2.15, -.30, 13.95), .13, .15, .12, "tronco")                     # clavícula
elip(K, (.92, -.84, 12.70), (1.02, .56, .74), .07, "tronco", rot=(8, 0, -14))                  # peitoral
elip(K, (1.45, -.55, 12.95), (.62, .40, .48), .16, "tronco", rot=(0, 25, -25))
cone(K, (1.78, .48, 12.6), (1.12, .30, 10.1), .78, .34, .22, "tronco")                        # dorsal
for i, (z, x) in enumerate([(11.75, 1.42), (11.25, 1.38), (10.78, 1.28)]):                     # serrátil
    cone(K, (x, -.25, z + .12), (x - .28, -.62, z - .12), .20, .13, .08, "tronco")
for z, x, r, b in [(11.25, .40, .36, "tronco"), (10.52, .39, .36, "barriga"), (9.80, .37, .35, "barriga"), (9.10, .30, .34, "quadril")]:
    elip(K, (x, -.78, z), (r, .24, .33), .05, b)                                              # abdômen
cone(K, (1.10, -.28, 10.9), (1.02, -.42, 9.15), .34, .27, .12, "barriga")                     # oblíquo
cone(K, (1.18, -.42, 9.35), (.42, -.62, 8.25), .15, .14, .12, "quadril")                      # prega em V
elip(K, (1.05, 1.02, 12.75), (.72, .36, .92), .16, "tronco", rot=(0, 18, 0))                  # escápula
cone(K, (.34, .98, 12.2), (.36, .74, 9.2), .33, .36, .12, "barriga")                          # eretor
elip(K, (.74, .72, 8.55), (.78, .72, .86), .16, "perna_e")                                    # glúteo
cone(K, (.95, .95, 12.9), (1.35, 1.65, 13.9), .62, .46, .35, "tronco")                        # raiz da asa
cone(K, (1.35, 1.65, 13.9), (1.9, 1.95, 14.9), .46, .34, .25, "asa_e")
# braços
cone(K, (2.30, .08, 13.45), (4.02, .30, 10.72), .46, .36, .25, "braco_e")
cone(K, (2.42, .08, 13.55), (3.22, .10, 12.2), .68, .36, .12, "braco_e"); cone(K, (2.45, -.30, 13.45), (3.1, -.15, 12.3), .40, .24, .07, "braco_e"); cone(K, (2.45, .48, 13.4), (3.15, .38, 12.3), .40, .24, .07, "braco_e")
cone(K, (3.00, -.16, 12.35), (3.72, -.05, 11.2), .40, .36, .09, "braco_e"); cone(K, (2.95, .42, 12.5), (3.72, .55, 11.3), .42, .32, .09, "braco_e")
elip(K, (4.02, .42, 10.65), (.34, .34, .36), .12, "antebraco_e")
cone(K, (4.02, .25, 10.7), (5.32, -.28, 8.15), .40, .25, .18, "antebraco_e")
cone(K, (3.98, -.04, 10.95), (4.62, -.18, 9.5), .33, .36, .10, "antebraco_e"); cone(K, (4.15, .42, 10.5), (4.80, .20, 9.2), .30, .27, .09, "antebraco_e"); cone(K, (4.35, .10, 10.4), (5.05, .0, 8.8), .28, .18, .08, "antebraco_e")
# mão aberta em garra (palma para o corpo)
cone(K, (5.32, -.28, 8.15), (5.62, -.52, 7.35), .26, .34, .15, "mao_e"); cone(K, (5.45, -.15, 7.75), (5.70, -.10, 7.15), .22, .25, .12, "mao_e"); cone(K, (5.42, -.62, 7.75), (5.60, -.92, 7.2), .22, .23, .12, "mao_e")
GARRAS = []   # (pontos, raio, osso, tipo)
for y0, y1, l in [(-.98, -1.28, .92), (-.66, -.80, 1.05), (-.32, -.32, 1.02), (.0, .14, .86)]:
    a = np.array((5.66, y0, 7.15)); b = a + np.array((.36, (y1 - y0), -.62)) * l; c = b + np.array((-.06, (y1 - y0) * .35, -.62)) * l
    cone(K, a, b, .19, .16, .06, "dedos_e"); cone(K, b, c, .165, .125, .04, "dedos_e"); elip(K, b, (.19, .19, .19), .05, "dedos_e")
    GARRAS.append(([c + (.02, 0, .08), c + np.array((-.10, -.02, -.34)), c + np.array((-.34, -.04, -.72))], .13, "dedos_e", "garra"))
a, b, c = np.array((5.42, -.86, 7.75)), np.array((5.22, -1.35, 7.25)), np.array((5.05, -1.55, 6.72))
cone(K, a, b, .22, .17, .08, "mao_e"); cone(K, b, c, .17, .12, .05, "mao_e"); GARRAS.append(([c + (0, 0, .08), c + (-.14, -.02, -.3), c + (-.38, .04, -.58)], .12, "mao_e", "garra"))
# pernas
cone(K, (.98, .10, 8.55), (1.45, -.10, 4.8), .82, .46, .3, "perna_e")
cone(K, (1.42, -.25, 8.0), (1.70, -.34, 5.6), .60, .40, .10, "perna_e"); cone(K, (1.0, -.46, 7.9), (1.42, -.52, 5.5), .50, .32, .08, "perna_e"); cone(K, (.82, -.18, 6.9), (1.12, -.36, 5.25), .46, .36, .08, "perna_e")
cone(K, (1.12, .58, 7.8), (1.22, .42, 5.3), .52, .30, .12, "perna_e"); cone(K, (1.55, .42, 7.6), (1.78, .30, 5.2), .46, .26, .10, "perna_e"); cone(K, (.52, .06, 8.0), (.98, .02, 6.2), .46, .38, .18, "perna_e")
elip(K, (1.46, -.40, 4.82), (.30, .24, .40), .22, "canela_e")
cone(K, (1.45, -.08, 4.7), (1.60, .36, 1.0), .44, .25, .2, "canela_e"); cone(K, (1.40, -.36, 4.3), (1.60, .08, 1.3), .20, .13, .08, "canela_e")
cone(K, (1.24, .34, 4.25), (1.46, .52, 2.6), .40, .24, .09, "canela_e"); cone(K, (1.76, .32, 4.15), (1.74, .50, 2.5), .38, .22, .09, "canela_e"); cone(K, (1.52, .62, 2.7), (1.60, .66, .7), .17, .13, .12, "canela_e")
cone(K, (1.60, .45, .50), (1.66, -.35, .62), .36, .34, .15, "pe_e"); cone(K, (1.66, -.2, .66), (1.72, -1.05, .34), .34, .32, .15, "pe_e")
for dx, l in [(-.42, .9), (-.02, 1.08), (.40, .92)]:
    a = np.array((1.72 + dx * .8, -1.0, .34)); b = a + np.array((dx * .35, -.62 * l, .04)); c = b + np.array((dx * .15, -.34 * l, -.12))
    cone(K, a, b, .25, .20, .07, "pe_e"); cone(K, b, c, .21, .16, .05, "pe_e")
    GARRAS.append(([c + (0, .06, .04), c + np.array((0, -.34, .06)), c + np.array((0, -.68, -.20))], .16, "pe_e", "garra"))
GARRAS.append(([(1.60, .72, .45), (1.60, 1.05, .42), (1.60, 1.30, .12)], .15, "pe_e", "garra"))

# ---------------- cabeça: crânio ósseo, arcada pesada, cristas
H = CABECA
elip(H, (0, -.18, 16.28), (.95, 1.22, .92), .3, "cabeca"); elip(H, (0, -.95, 15.75), (.80, .80, .72), .3, "cabeca")
cone(H, (0, .10, 15.6), (0, .25, 14.6), .62, .60, .3, "pescoco")
elip(H, (0, -1.32, 15.28), (.52, .50, .34), .16, "cabeca")                                     # maxilar
cone(H, (.36, -1.56, 15.40), (.98, -.78, 15.60), .19, .25, .10, "cabeca"); cone(H, (.94, -.72, 15.62), (1.0, -.05, 15.75), .20, .15, .12, "cabeca")  # zigomático
cone(H, (.12, -1.82, 15.93), (.52, -1.78, 16.16), .19, .24, .07, "cabeca"); cone(H, (.52, -1.78, 16.16), (1.04, -1.02, 16.52), .24, .20, .07, "cabeca"); cone(H, (1.04, -1.02, 16.52), (1.22, -.55, 16.78), .18, .05, .06, "cabeca")  # arcada em V
cone(H, (0, -1.74, 16.12), (0, -1.86, 15.62), .15, .12, .08, "cabeca")                        # dorso do nariz
elip(H, (.47, -1.66, 15.78), (.32, .60, .195), .05, "cabeca", -1, rot=(0, -20, 0))              # órbita
elip(H, (.13, -1.94, 15.50), (.10, .28, .17), .04, "cabeca", -1, rot=(0, 22, 0))              # narina
elip(H, (.98, -.95, 15.98), (.26, .46, .30), .12, "cabeca", -1)                                # têmpora
elip(H, (.72, -1.22, 15.12), (.30, .42, .30), .10, "cabeca", -1)                               # bochecha funda
# mandíbula
cone(H, (0, -1.52, 14.50), (.42, -1.30, 14.56), .25, .20, .10, "mandibula"); cone(H, (.42, -1.30, 14.56), (.82, -.45, 14.92), .20, .22, .10, "mandibula"); cone(H, (.82, -.45, 14.92), (.90, -.15, 15.45), .22, .18, .12, "mandibula")
cone(H, (0, -1.62, 14.42), (0, -1.72, 14.16), .16, .07, .08, "mandibula"); elip(H, (0, -.85, 14.62), (.55, .62, .16), .14, "mandibula")
elip(H, (0, -1.25, 14.93), (.50, .78, .15), .05, "cabeca", -1)                                 # boca
# cristas do crânio (5 faixas longitudinais)
def crista(ang, r0, fim):
    a = math.radians(ang); P = []; c, r = np.array((0, -.18, 16.28)), np.array((.97, 1.25, .94))
    for i in range(13):
        th = math.radians(-66 + i / 12 * 186); u = np.array((math.sin(a), math.cos(a) * math.sin(th), math.cos(a) * math.cos(th)))
        P.append(c + r * u * (1.0 + .05 * math.sin(math.pi * i / 12)))
    f = lambda t: r0 * (.45 + .75 * math.sin(math.pi * min(1, t * .8 + .12)))
    for i in range(12): cone(H, P[i], P[i + 1], f(i / 12), f((i + 1) / 12), .09, "cabeca")
    e = P[-2]; GARRAS.append(([e, e + np.array((math.sin(a) * .22, .42, .05)), e + np.array((math.sin(a) * .55, fim, .38))], r0 * 1.25, "cabeca", "osso"))
crista(0, .155, 1.15); crista(27, .135, 1.0); crista(52, .12, .85)
# orelhas longas
cone(H, (.92, -.05, 15.72), (1.45, .45, 16.15), .24, .20, .12, "cabeca"); cone(H, (1.45, .45, 16.15), (2.05, 1.10, 16.95), .20, .035, .08, "cabeca")
elip(H, (1.42, .22, 16.12), (.11, .52, .17), .06, "cabeca", -1, rot=(38, 0, -44))

# massa muscular por região
MASSA = {"braco_e": 1.30, "antebraco_e": 1.26, "mao_e": 1.16, "dedos_e": 1.18, "perna_e": 1.12, "canela_e": 1.20, "pe_e": 1.22, "pescoco": 1.22}
def engorda(p):
    f = MASSA.get(p[3], 1.0); t, d = p[0], p[1]
    d = (d[0], d[1], d[2] * f, d[3] * f) if t == "c" else (d[0], d[1] * f, d[2]); return (t, d) + p[2:]
CORPO[:] = [engorda(p) for p in CORPO]
# ================================================================ MALHAS DO CORPO
fr = 1.7 if ARGS.rapido else 1.0
corpo = malha("corpo", CORPO, (0, -2.6, -.25), (7.2, 2.9, 15.9), .058 * fr)
cabeca = malha("cabeca", CABECA, (0, -2.5, 13.9), (2.4, 2.0, 18.0), .030 * fr)

def vco(me): a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", a); return a.reshape(-1, 3)
def vno(me): a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("normal", a); return a.reshape(-1, 3)
def poe(me, P): me.vertices.foreach_set("co", P.astype(np.float32).ravel()); me.update()

def pesos(ob, L, tau, extra=()):
    P = vco(ob.data); B = {}
    for p in L:
        if p[4] < 0: continue
        qs = (p, espelha(p)) if p[3].endswith("_e") or abs(caixa(p[0], p[1])[0][0] + caixa(p[0], p[1])[1][0]) > 1e-6 else (p,)
        for q in qs:
            d = sdf(q[0], q[1], P[:, 0], P[:, 1], P[:, 2]); B[q[3]] = np.minimum(B.get(q[3], 99), d)
    n = list(B); W = np.stack([np.exp(-np.maximum(B[b] + .02, 0) / tau) for b in n], 1) + 1e-9
    # suaviza os pesos pela malha (dobras limpas)
    E = np.empty(len(ob.data.edges) * 2, np.int32); ob.data.edges.foreach_get("vertices", E); E = E.reshape(-1, 2)
    grau = np.bincount(E.ravel(), minlength=len(P)).astype(np.float32)[:, None]; W /= W.sum(1, keepdims=True)
    for _ in range(10 if not ARGS.rapido else 5):
        S = np.stack([np.bincount(E[:, 0], W[E[:, 1], j], len(P)) + np.bincount(E[:, 1], W[E[:, 0], j], len(P)) for j in range(W.shape[1])], 1)
        W = .4 * W + .6 * S / np.maximum(grau, 1)
    corte = -np.sort(-W, 1)[:, min(3, W.shape[1] - 1)][:, None]; W = np.where(W >= corte, W, 0); W[W < .02] = 0; W /= W.sum(1, keepdims=True)
    for j, b in enumerate(n):
        vg = ob.vertex_groups.new(name=b); w = W[:, j]
        for lv in range(1, 21):
            idx = np.where(np.round(w * 20) == lv)[0]
            if len(idx): vg.add(idx.tolist(), lv / 20, "REPLACE")
pesos(corpo, CORPO, .16); pesos(cabeca, CABECA, .05); log("pesos")

# relevo vivo: tendões, rugas e calombos (quebra a simetria)
def relevo(ob, amp, seed):
    P, N = vco(ob.data), vno(ob.data); d = np.empty(len(P), np.float32)
    for i, p in enumerate(P):
        v = Vector(p) + Vector((seed, 0, 0))
        d[i] = noise.fractal(v * .9, 1.0, 2.0, 3) * .55 + (1 - abs(noise.noise(Vector((v.x * 2.6, v.y * 2.6, v.z * 1.1))))) ** 3 * .45 - .2
    poe(ob.data, P + N * d[:, None] * amp)
relevo(corpo, .065, 0); relevo(cabeca, .022, 7); log("relevo")

# ================================================================ peças duras (garras, dentes, chifres, espinhos)
def mat_s(n, c, r, **k): return mat_flat(n, c, rough=r, **k)
M_GARRA = mat_s("mv_garra", (.028, .020, .016), .32, coat=.3); M_OSSO = mat_s("mv_osso", (.40, .31, .19), .55); M_DENTE = mat_s("mv_dente", (.62, .50, .30), .35, coat=.3)
M_OLHO = mat_s("mv_olho", (1, .25, .01), .3, emit=(1, .17, .0), emit_str=1.7); M_ESC = mat_s("mv_boca", (.05, .010, .008), .5)
def tubo(nome, pts, raio, mat, seg=9, n=7, ponta=.04):
    P = [Vector(p) for p in pts]; bm = bmesh.new(); an = []; U = None
    cur = []
    for i in range(n + 1):
        t = i / n; a, b, c = P[0], P[len(P) // 2], P[-1]
        ctrl = b * 2 - (a + c) * .5; cur.append((a * (1 - t) ** 2 + ctrl * 2 * t * (1 - t) + c * t * t, raio * ((1 - t) ** .75 * (1 - ponta) + ponta)))
    for i, (p, r) in enumerate(cur):
        T = (cur[min(i + 1, n)][0] - cur[max(i - 1, 0)][0]).normalized(); U = T.orthogonal() if U is None else U - T * U.dot(T); U.normalize(); V = T.cross(U)
        an.append([bm.verts.new(p + (U * math.cos(math.tau * k / seg) + V * math.sin(math.tau * k / seg)) * r) for k in range(seg)])
    bm.faces.new(an[0][::-1]); bm.faces.new(an[-1])
    for A, B in zip(an, an[1:]):
        for k in range(seg): bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return mesh_obj(nome, bm, mat, C, smooth=True)
duras = []
def dura(pts, r, osso, mat, esp=True, **k):
    for s in ((1, -1) if esp else (1,)):
        o = tubo("dura", [(p[0] * s, p[1], p[2]) for p in pts], r, mat, **k)
        b = osso[:-2] + "_d" if s < 0 and osso.endswith("_e") else osso
        o.vertex_groups.new(name=b).add(range(len(o.data.vertices)), 1, "REPLACE"); duras.append(o)
for pts, r, osso, t in GARRAS: dura(pts, r, osso, M_GARRA if t == "garra" else M_OSSO, esp=abs(pts[0][0]) > .01)
dura([(4.05, .62, 10.7), (4.2, 1.0, 10.95), (4.3, 1.35, 11.4)], .17, "antebraco_e", M_OSSO)       # cotovelo
dura([(2.75, .25, 13.95), (3.0, .35, 14.35), (3.35, .6, 14.75)], .17, "braco_e", M_OSSO); dura([(2.35, .45, 14.0), (2.5, .65, 14.3), (2.7, .95, 14.6)], .12, "braco_e", M_OSSO)
for z, y, t, b in [(14.5, 1.0, .55, "tronco"), (13.8, 1.12, .75, "tronco"), (13.0, 1.22, .9, "tronco"), (12.2, 1.2, .85, "tronco"), (11.4, 1.08, .72, "barriga"), (10.6, .94, .6, "barriga"), (9.8, .92, .48, "quadril"), (9.1, .95, .36, "quadril")]:
    dura([(0, y - .25, z), (0, y + t * .5, z + .1), (0, y + t, z + .42)], .20, b, M_OSSO, esp=False)
for x, y, l, r in [(.07, -1.80, .20, .05), (.19, -1.77, .25, .058), (.32, -1.70, .46, .085), (.44, -1.58, .22, .055), (.52, -1.42, .20, .052), (.57, -1.24, .18, .05)]:
    dura([(x, y + .04, 15.10), (x, y, 15.02), (x * .97, y + .05, 15.06 - l)], r, "cabeca", M_DENTE, seg=7, n=4)
for x, y, l, r in [(.06, -1.70, .18, .048), (.17, -1.67, .22, .052), (.29, -1.58, .36, .07), (.40, -1.46, .20, .052), (.49, -1.30, .18, .05), (.56, -1.12, .16, .045)]:
    dura([(x * .94, y + .15, 14.64), (x * .94, y + .12, 14.74), (x * .94, y + .13, 14.70 + l)], r, "mandibula", M_DENTE, seg=7, n=4)
for s in (1, -1):
    o = sphere("olho", (s * .45, -1.36, 15.80), .160, M_OLHO, C, sub=3); o.vertex_groups.new(name="cabeca").add(range(len(o.data.vertices)), 1, "REPLACE"); o.name = "olho_" + ("e" if s > 0 else "d")
    f = sphere("fenda", (s * .437, -1.497, 15.80), .088, M_GARRA, C, sub=2, scale=(.26, .36, 1.35)); f.vertex_groups.new(name="cabeca").add(range(len(f.data.vertices)), 1, "REPLACE"); duras.append(f)
olhos = [bpy.data.objects["olho_e"], bpy.data.objects["olho_d"]]
bc = sphere("boca", (0, -1.0, 14.92), .48, M_ESC, C, sub=3, scale=(.9, 1.15, .42)); bc.vertex_groups.new(name="cabeca").add(range(len(bc.data.vertices)), 1, "REPLACE"); duras.append(bc)
duras = join(duras, "garras_dentes"); log("peças duras")

# ================================================================ ASAS
OMB, COT, PUL = Vector((1.45, 1.75, 14.1)), Vector((4.6, 2.5, 16.4)), Vector((7.4, 2.2, 21.2))
TIP = [Vector((19.0, 3.0, 24.6)), Vector((18.4, 3.7, 16.8)), Vector((14.0, 3.9, 10.8)), Vector((8.2, 3.3, 8.2))]
CURVA = [Vector((0, -.3, 2.3)), Vector((.9, .5, 1.5)), Vector((1.0, .6, .9)), Vector((.5, .5, .4))]
RAIZ = Vector((1.05, 1.0, 9.0))
def bez(a, b, off, t): m = (a + b) * .5 + off; c = m * 2 - (a + b) * .5; return a * (1 - t) ** 2 + c * 2 * t * (1 - t) + b * t * t
def dedo(i, t): return bez(PUL, TIP[i], CURVA[i], t)
def bra(u): return bez(OMB, COT, Vector((.3, .25, -.35)), u * 2) if u < .5 else bez(COT, PUL, Vector((.35, .1, -.3)), u * 2 - 1)
def osso_asa(pts, rr, bones, nome, seg=10):
    """tubo com nós nas juntas; bones: função i->[(osso,peso)]"""
    bm = bmesh.new(); an = []; U = None; n = len(pts)
    for i, p in enumerate(pts):
        T_ = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); U = T_.orthogonal() if U is None else U - T_ * U.dot(T_); U.normalize(); V = T_.cross(U)
        an.append([bm.verts.new(p + (U * math.cos(math.tau * k / seg) + V * math.sin(math.tau * k / seg)) * rr[i]) for k in range(seg)])
    bm.faces.new(an[0][::-1]); bm.faces.new(an[-1])
    for A, B in zip(an, an[1:]):
        for k in range(seg): bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = mesh_obj(nome, bm, None, C, smooth=True)
    for i in range(n):
        for b, w in bones(i):
            vg = o.vertex_groups.get(b) or o.vertex_groups.new(name=b); vg.add(list(range(i * seg, i * seg + seg)), w, "REPLACE")
    return o
def no(t, c, s=.05): return math.exp(-((t - c) / s) ** 2)
ossos_asa = []
N = 40
pts = [bra(i / N) for i in range(N + 1)]
def bw(i):
    u = i / N; w = min(1, max(0, (u - .42) / .16)); w = w * w * (3 - 2 * w); return [(b, v) for b, v in (("asa_e", 1 - w), ("asa_ante_e", w)) if v > 0]
ossos_asa.append(osso_asa(pts, [.48 - .20 * (i / N) + .16 * no(i / N, .5, .05) + .12 * no(i / N, .22, .13) + .10 * no(i / N, .68, .10) + .14 * no(i / N, 1, .05) for i in range(N + 1)], bw, "asa_braco", 14))
for k in range(4):
    n = 34; r0 = [.27, .25, .24, .22][k]
    ossos_asa.append(osso_asa([dedo(k, i / n) for i in range(n + 1)], [r0 * (1 - .84 * (i / n) ** .9) + .075 * no(i / n, .36, .025) + .055 * no(i / n, .68, .025) for i in range(n + 1)], lambda i, k=k: [(f"asa_d{k+1}_e", 1)], f"asa_dedo{k}"))
# garra do pulso
gp = tubo("gp", [PUL + Vector((0, 0, .1)), PUL + Vector((.1, -.75, .95)), PUL + Vector((.6, -1.5, 1.2))], .26, M_GARRA); gp.vertex_groups.new(name="asa_ante_e").add(range(len(gp.data.vertices)), 1, "REPLACE")
gq = tubo("gq", [TIP[0] - Vector((.2, 0, .1)), TIP[0] + Vector((.35, 0, .05)), TIP[0] + Vector((.8, 0, -.35))], .075, M_GARRA); gq.vertex_groups.new(name="asa_d1_e").add(range(len(gq.data.vertices)), 1, "REPLACE")

def painel(nome, fa, fb, wa, wb, nu, nv, sag, barriga, borda0=0.0):
    """fa/fb(u): bordas; wa/wb(u): pesos; membrana com recorte em arco na borda livre (u=1)"""
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); G = []; W = []; B = []
    for i in range(nu + 1):
        u = i / nu; L_ = []
        for j in range(nv + 1):
            v = j / nv; a, b = fa(u), fb(u); s = math.sin(math.pi * v)
            uu = u * (1 - sag * s ** .75 * u ** 2.2); a, b = fa(uu), fb(uu); p = a.lerp(b, v)
            rag = noise.noise(Vector((v * 9, hash(nome) % 7, u * 2))) * .10 * u ** 8 * (1 if 0 < j < nv else 0)
            p = p + Vector((0, 1, 0)) * (barriga * s * math.sin(math.pi * min(1, uu * .85 + .08))) + (a + (b - a) * .5 - fa(0)) * rag * .18
            p.y += .05 * math.sin(v * 22 + uu * 5) * s * (1 - u * .4)
            L_.append(bm.verts.new(p)); B.append(min(1.0, (1 - abs(2 * v - 1)) * 1.0))
            d = {}
            for bn, w in wa(uu): d[bn] = d.get(bn, 0) + w * (1 - v)
            for bn, w in wb(uu): d[bn] = d.get(bn, 0) + w * v
            W.append(d)
        G.append(L_)
    for i in range(nu):
        for j in range(nv):
            f = bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
            for lp in f.loops: lp[uvl].uv = ((lp.vert.co.x + .5) / 20.5, (lp.vert.co.z - 6.5) / 20.5)
    o = mesh_obj(nome, bm, None, C, smooth=True)
    at = o.data.color_attributes.new("borda", "FLOAT_COLOR", "POINT")
    for i, b in enumerate(B): at.data[i].color = (b, b, b, 1)
    for i, d in enumerate(W):
        for bn, w in d.items():
            if w > 1e-3: (o.vertex_groups.get(bn) or o.vertex_groups.new(name=bn)).add([i], w, "REPLACE")
    return o
D_ = lambda k: (lambda u: [(f"asa_d{k+1}_e", 1)])
mem = [painel(f"mem{k}", lambda u, k=k: dedo(k, u), lambda u, k=k: dedo(k + 1, u), D_(k), D_(k + 1), 30, 22, [.30, .34, .34][k], [.55, .75, .7][k]) for k in range(3)]
def fa(u): return bra(u)
def fb(u): return RAIZ.lerp(dedo(3, 1), u) + Vector((0, .2, 0)) * math.sin(math.pi * u)
def wA(u): w = min(1, max(0, (u - .42) / .16)); w = w * w * (3 - 2 * w); return [("asa_e", 1 - w), ("asa_ante_e", w)]
def wB(u): return [("quadril", (1 - u) ** 2), ("asa_e", 2 * u * (1 - u)), ("asa_d4_e", u * u)]
def painel_interno():
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); nu, nv = 34, 26; G = []; W = []; B = []
    for i in range(nu + 1):
        u = i / nu; L_ = []
        for j in range(nv + 1):
            v = j / nv; top = bra(u); bot = fb(u) + Vector((0, 0, 1)) * (2.3 * math.sin(math.pi * u) ** .8)
            if i == nu: p = dedo(3, v)
            elif i == 0: p = Vector((1.1 + .15 * v, 1.55 - .55 * v, 14.0 - 5.0 * v))
            else:
                lad = dedo(3, v) - PUL.lerp(dedo(3, 1), v); p = top.lerp(bot, v) + lad * u ** 3 + Vector((0, .75, 0)) * math.sin(math.pi * u) * math.sin(math.pi * v)
                p.y += .05 * math.sin(u * 24 + v * 4) * math.sin(math.pi * u)
            L_.append(bm.verts.new(p)); B.append(min(1, (1 - abs(2 * u - 1)) * 1.3, v * 2.2))
            d = {}
            for bn, w in wA(u): d[bn] = d.get(bn, 0) + w * (1 - v)
            for bn, w in (wB(u) if i < nu else [("asa_d4_e", 1)]): d[bn] = d.get(bn, 0) + w * v
            if i == nu: d = {"asa_d4_e": 1}
            if i == 0: d = {"tronco": 1 - v, "quadril": v}
            W.append(d)
        G.append(L_)
    for i in range(nu):
        for j in range(nv):
            f = bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
            for lp in f.loops: lp[uvl].uv = ((lp.vert.co.x + .5) / 20.5, (lp.vert.co.z - 6.5) / 20.5)
    o = mesh_obj("mem_int", bm, None, C, smooth=True); at = o.data.color_attributes.new("borda", "FLOAT_COLOR", "POINT")
    for i, b in enumerate(B): at.data[i].color = (b, b, b, 1)
    for i, d in enumerate(W):
        for bn, w in d.items():
            if w > 1e-3: (o.vertex_groups.get(bn) or o.vertex_groups.new(name=bn)).add([i], w, "REPLACE")
    return o
mem_e = join(mem + [painel_interno()], "asa_membrana_e")

def copia_espelho(o, nome):
    m = o.data.copy(); n = bpy.data.objects.new(nome, m); C.objects.link(n)
    if len(n.vertex_groups) == 0:
        for vg in o.vertex_groups: n.vertex_groups.new(name=vg.name)
    for vg in n.vertex_groups:
        if vg.name.endswith("_e"): vg.name = vg.name[:-2] + "_d"
    P = vco(m); P[:, 0] *= -1; poe(m, P); m.flip_normals(); return n
mem_d = copia_espelho(mem_e, "asa_membrana_d")
braco_asa = join(ossos_asa, "ossos_asa"); braco_asa2 = copia_espelho(braco_asa, "ossos_asa2")
gr_ = [gp, gq]; gr2 = [copia_espelho(o, o.name + "2") for o in gr_]
duras = join([duras] + gr_ + gr2, "garras_dentes"); log("asas")

# ================================================================ regiões (atributo) e materiais de pele
def regiao(ob, f):
    at = ob.data.color_attributes.new("reg", "FLOAT_COLOR", "POINT"); P = vco(ob.data); R = np.ones((len(P), 4), np.float32); R[:, :3] = f(P); at.data.foreach_set("color", R.ravel())
ss = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)
def reg_corpo(P):
    ax, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    esc = np.maximum.reduce([ss(ax, 3.9, 5.6) * (z < 12), ss(3.2 - z, 0, 2.8), ss(y, .35, 1.4) * .75, ss(ax, 2.2, 3.4) * ss(z, 12.6, 14) * .4])
    claro = ss(-y, .25, .95) * ss(z, 8.4, 9.6) * (1 - ss(ax, 1.5, 2.3))
    return np.stack([np.zeros(len(P)), esc, claro], 1)   # reg.r = escuro das órbitas
regiao(corpo, reg_corpo)
regiao(cabeca, lambda P: np.stack([np.clip(1.5 - np.sqrt(((np.abs(P[:, 0]) - .47) / .36) ** 2 + ((P[:, 1] + 1.38) / .42) ** 2 + ((P[:, 2] - 15.78) / .24) ** 2), 0, 1),
    np.maximum(ss(np.abs(P[:, 0]), 1.2, 2.0) * .6, ss(P[:, 1], .35, 1.4) * .75), ss(-P[:, 1], .6, 1.4) * .5], 1))
for o in (braco_asa, braco_asa2): regiao(o, lambda P: np.stack([np.zeros(len(P)), ss(np.abs(P[:, 0]), 1, 12) * .55 + .2, np.zeros(len(P))], 1))

def no_(nt, t, **k):
    n = nt.nodes.new(t)
    for a, v in k.items(): setattr(n, a, v)
    return n
def rampa(nt, s, ps):
    r = no_(nt, "ShaderNodeValToRGB"); e = r.color_ramp.elements
    while len(e) < len(ps): e.new(.5)
    for x, (p, c) in zip(e, ps): x.position = p; x.color = (*c, 1) if len(c) == 3 else (c[0],) * 3 + (1,)
    nt.links.new(s, r.inputs[0]); return r.outputs[0]
def mistura(nt, f, a, b, modo="MIX", fac=None):
    m = no_(nt, "ShaderNodeMix", data_type="RGBA", blend_type=modo)
    if f is not None: nt.links.new(f, m.inputs["Factor"])
    else: m.inputs["Factor"].default_value = fac
    for nome, v in (("A", a), ("B", b)):
        s = _sock(m, nome, "RGBA")
        if isinstance(v, tuple): s.default_value = (*v, 1)
        else: nt.links.new(v, s)
    return _sock(m, "Result", "RGBA", True)
def conta(nt, op, a, b):
    m = no_(nt, "ShaderNodeMath", operation=op)
    for i, v in enumerate((a, b)):
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: nt.links.new(v, m.inputs[i])
    return m.outputs[0]
def ruido(nt, vec, esc, det=4, rug=.55, dist=0):
    n = no_(nt, "ShaderNodeTexNoise"); n.inputs["Scale"].default_value = esc; n.inputs["Detail"].default_value = det; n.inputs["Roughness"].default_value = rug; n.inputs["Distortion"].default_value = dist; nt.links.new(vec, n.inputs["Vector"]); return n.outputs[0]
def voro(nt, vec, esc, feat="F1"):
    n = no_(nt, "ShaderNodeTexVoronoi", feature=feat); n.inputs["Scale"].default_value = esc; nt.links.new(vec, n.inputs["Vector"]); return n.outputs["Distance"]
def mat_pele():
    m = bpy.data.materials.new("mv_pele_proc"); m.use_nodes = True; nt = m.node_tree; b = principled(m); L = nt.links
    vec = no_(nt, "ShaderNodeTexCoord").outputs["Object"]; at = no_(nt, "ShaderNodeAttribute", attribute_name="reg"); sp = no_(nt, "ShaderNodeSeparateColor"); L.new(at.outputs["Color"], sp.inputs[0])
    n1 = ruido(nt, vec, .75, 6, .62, .6); n2 = ruido(nt, vec, 2.6, 5, .65, .4); n3 = ruido(nt, vec, 8, 4, .6)
    wp = no_(nt, "ShaderNodeVectorMath", operation="ADD"); wn = no_(nt, "ShaderNodeTexNoise"); wn.inputs["Scale"].default_value = 3.2; L.new(vec, wn.inputs["Vector"]); ws = no_(nt, "ShaderNodeVectorMath", operation="SCALE"); ws.inputs["Scale"].default_value = .35; L.new(wn.outputs["Color"], ws.inputs[0]); L.new(vec, wp.inputs[0]); L.new(ws.outputs[0], wp.inputs[1])
    ve = voro(nt, wp.outputs[0], 5.5, "DISTANCE_TO_EDGE"); vs = voro(nt, wp.outputs[0], 14.0, "DISTANCE_TO_EDGE")
    mp = no_(nt, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (2.2, 2.2, 7.5); L.new(wp.outputs[0], mp.inputs["Vector"]); rg = ruido(nt, mp.outputs[0], 1.0, 3, .5, 1.2)
    cor = rampa(nt, n1, [(.30, (.145, .052, .026)), (.48, (.330, .140, .060)), (.62, (.480, .245, .105)), (.80, (.600, .390, .190))])
    cor = mistura(nt, rampa(nt, n2, [(.40, (.85,)), (.56, (0,))]), cor, (.105, .040, .024))          # manchas escuras
    cor = mistura(nt, conta(nt, "MULTIPLY", sp.outputs[2], .55), cor, (.600, .360, .170))             # peito mais claro
    cor = mistura(nt, conta(nt, "MULTIPLY", sp.outputs[1], .72), cor, (.070, .032, .022))             # extremidades e costas escuras
    cor = mistura(nt, conta(nt, "MULTIPLY", sp.outputs[0], .9), cor, (.026, .012, .009))            # órbitas
    cor = mistura(nt, rampa(nt, ve, [(0, (.20,)), (.05, (0,))]), cor, (.060, .024, .016))             # sulcos entre placas
    if bpy.app.version >= (4, 0):
        geo = no_(nt, "ShaderNodeNewGeometry"); cav = rampa(nt, geo.outputs["Pointiness"], [(.44, (.22,)), (.50, (1,)), (.57, (1.45,))]); cor = mistura(nt, None, cor, cav, "MULTIPLY", 1.0)
    L.new(cor, b.inputs["Base Color"])
    L.new(rampa(nt, n2, [(.3, (.42,)), (.7, (.66,))]), b.inputs["Roughness"])
    h = conta(nt, "ADD", conta(nt, "MULTIPLY", rampa(nt, ve, [(0, (0,)), (.10, (1,))]), .13), conta(nt, "MULTIPLY", rampa(nt, vs, [(0, (0,)), (.16, (1,))]), .12)); h = conta(nt, "ADD", h, conta(nt, "MULTIPLY", n3, .42)); h = conta(nt, "ADD", h, conta(nt, "MULTIPLY", n2, .5)); h = conta(nt, "ADD", h, conta(nt, "MULTIPLY", rg, .55))
    bp = no_(nt, "ShaderNodeBump"); bp.inputs["Strength"].default_value = .75; bp.inputs["Distance"].default_value = .055; L.new(h, bp.inputs["Height"]); L.new(bp.outputs[0], b.inputs["Normal"]); return m, cor
def mat_asa():
    m = bpy.data.materials.new("mv_asa_proc"); m.use_nodes = True; nt = m.node_tree; b = principled(m); L = nt.links
    vec = no_(nt, "ShaderNodeTexCoord").outputs["Object"]; at = no_(nt, "ShaderNodeAttribute", attribute_name="borda")
    warp = no_(nt, "ShaderNodeVectorMath", operation="ADD"); nz = no_(nt, "ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = .55; nz.inputs["Detail"].default_value = 4; L.new(vec, nz.inputs["Vector"])
    sc_ = no_(nt, "ShaderNodeVectorMath", operation="SCALE"); sc_.inputs["Scale"].default_value = 1.6; L.new(nz.outputs["Color"], sc_.inputs[0]); L.new(vec, warp.inputs[0]); L.new(sc_.outputs[0], warp.inputs[1]); wv = warp.outputs[0]
    v1 = voro(nt, wv, .42, "DISTANCE_TO_EDGE"); v2 = voro(nt, wv, 1.25, "DISTANCE_TO_EDGE"); n1 = ruido(nt, vec, .45, 6, .6, .8); n2 = ruido(nt, vec, 3.2, 5, .65)
    cor = rampa(nt, n1, [(.28, (.250, .100, .030)), (.48, (.470, .250, .075)), (.66, (.640, .400, .140)), (.85, (.740, .520, .230))])
    cor = mistura(nt, rampa(nt, n2, [(.36, (.55,)), (.52, (0,))]), cor, (.200, .080, .030))
    cor = mistura(nt, rampa(nt, at.outputs["Fac"], [(0, (.92,)), (.16, (.45,)), (.42, (0,))]), cor, (.085, .034, .018))
    cor = mistura(nt, rampa(nt, v1, [(0, (.62,)), (.030, (0,))]), cor, (.170, .040, .018)); cor = mistura(nt, rampa(nt, v2, [(0, (.26,)), (.035, (0,))]), cor, (.190, .060, .025))
    L.new(cor, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .58
    h = conta(nt, "ADD", conta(nt, "MULTIPLY", rampa(nt, v1, [(0, (1,)), (.05, (0,))]), .6), conta(nt, "MULTIPLY", rampa(nt, v2, [(0, (1,)), (.05, (0,))]), .22)); h = conta(nt, "ADD", h, conta(nt, "MULTIPLY", n2, .7))
    bp = no_(nt, "ShaderNodeBump"); bp.inputs["Strength"].default_value = .7; bp.inputs["Distance"].default_value = .07; L.new(h, bp.inputs["Height"]); L.new(bp.outputs[0], b.inputs["Normal"]); return m, cor
MP, CP = mat_pele(); MA, CA = mat_asa()
corpo = join([corpo, braco_asa, braco_asa2], "corpo")
for o, m in ((corpo, MP), (cabeca, MP), (mem_e, MA), (mem_d, MA)): o.data.materials.clear(); o.data.materials.append(m)

# ================================================================ assar texturas (Cycles CPU)
def uv_auto(o):
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
    if not o.data.uv_layers: o.data.uv_layers.new(name="UVMap")
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(72), island_margin=.0015); bpy.ops.object.mode_set(mode="OBJECT")
def reduz(o, r):
    md = o.modifiers.new("dec", "DECIMATE"); md.ratio = r; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="dec"); o.data.shade_smooth()
def assar(o, nome, res, proc, cor, rough, ao=True):
    sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 1; sc.render.bake.margin = 6; sc.render.bake.use_clear = True
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
    nt = proc.node_tree; ti = nt.nodes.new("ShaderNodeTexImage"); nt.nodes.active = ti; saida = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); bs = principled(proc)
    R = {}
    def faz(t, tipo, n, nc, **k):
        im = bpy.data.images.new(f"{nome}_{t}", res, res, float_buffer=False); im.colorspace_settings.name = "Non-Color" if nc else "sRGB"; ti.image = im; sc.cycles.samples = n; bpy.ops.object.bake(type=tipo, **k); R[t] = im; log("assado", nome, t)
    em = nt.nodes.new("ShaderNodeEmission"); nt.links.new(cor, em.inputs[0]); nt.links.new(em.outputs[0], saida.inputs[0]); faz("cor", "EMIT", 4, False)
    nt.links.new(bs.outputs[0], saida.inputs[0]); faz("nor", "NORMAL", 4, True)
    px = np.empty(res * res * 4, np.float32); R["cor"].pixels.foreach_get(px); px = px.reshape(-1, 4)
    if ao:
        faz("ao", "AO", 8, True); a = np.empty(res * res * 4, np.float32); R["ao"].pixels.foreach_get(a); px[:, :3] *= (.42 + .58 * np.clip(a.reshape(-1, 4)[:, :1] * 1.15, 0, 1)); px[:, 3] = 1
    R["cor"].pixels.foreach_set(px.ravel()); os.makedirs(TEXDIR, exist_ok=True)
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = principled(m); n2 = m.node_tree
    for t in ("cor", "nor"):
        R[t].filepath_raw = os.path.join(TEXDIR, f"{nome}_{t}.jpg"); R[t].file_format = "JPEG"; R[t].save()
        im = bpy.data.images.load(R[t].filepath_raw, check_existing=False); im.colorspace_settings.name = "Non-Color" if t == "nor" else "sRGB"
        x = n2.nodes.new("ShaderNodeTexImage"); x.image = im
        if t == "cor": n2.links.new(x.outputs[0], b.inputs["Base Color"])
        else: nm = n2.nodes.new("ShaderNodeNormalMap"); n2.links.new(x.outputs[0], nm.inputs["Color"]); n2.links.new(nm.outputs[0], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = .45
    nt.nodes.remove(ti); sc.render.engine = "BLENDER_EEVEE"; return m
if not ARGS.rapido:
    reduz(corpo, .62); reduz(cabeca, .6); log("reduzido", len(corpo.data.polygons), len(cabeca.data.polygons))
    uv_auto(corpo); uv_auto(cabeca); log("uv")
    # chão e braços não devem sombrear o AO das asas: assa cada peça com as outras visíveis
    m1 = assar(corpo, "mv_pele", 2048, MP, CP, .56); m2 = assar(cabeca, "mv_cranio", 2048, MP, CP, .52); m3 = assar(mem_e, "mv_asa_membrana", 2048, MA, CA, .58, ao=False); m3.use_backface_culling = False
    for o, m in ((corpo, m1), (cabeca, m2), (mem_e, m3), (mem_d, m3)): o.data.materials.clear(); o.data.materials.append(m)

# ================================================================ esqueleto
arm = bpy.data.armatures.new("esqueleto_monstro_voador"); rig = bpy.data.objects.new("rig_monstro_voador", arm); C.objects.link(rig)
bpy.ops.object.select_all(action="DESELECT"); bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); eb = arm.edit_bones
def osso(n, a, b, pai=None):
    x = eb.new(n); x.head, x.tail = Vector(a), Vector(b)
    if pai: x.parent = eb[pai]
osso("raiz", (0, 0, 0), (0, 1.5, 0)); osso("quadril", (0, .1, 8.9), (0, .1, 9.9), "raiz"); osso("barriga", (0, .1, 9.9), (0, .1, 11.3), "quadril"); osso("tronco", (0, .1, 11.3), (0, .25, 13.5), "barriga")
osso("pescoco", (0, .25, 13.5), (0, -.05, 15.1), "tronco"); osso("cabeca", (0, -.05, 15.1), (0, -.2, 17.2), "pescoco"); osso("mandibula", (0, -.2, 15.25), (0, -1.6, 14.5), "cabeca")
for l, s in (("e", 1), ("d", -1)):
    V_ = lambda x, y, z: (s * x, y, z)
    osso(f"braco_{l}", V_(2.35, .08, 13.5), V_(4.02, .3, 10.7), "tronco"); osso(f"antebraco_{l}", V_(4.02, .3, 10.7), V_(5.32, -.28, 8.15), f"braco_{l}"); osso(f"mao_{l}", V_(5.32, -.28, 8.15), V_(5.66, -.5, 7.15), f"antebraco_{l}"); osso(f"dedos_{l}", V_(5.66, -.5, 7.15), V_(5.95, -.6, 5.9), f"mao_{l}")
    osso(f"perna_{l}", V_(.98, .1, 8.6), V_(1.45, -.1, 4.8), "quadril"); osso(f"canela_{l}", V_(1.45, -.1, 4.8), V_(1.6, .36, .95), f"perna_{l}"); osso(f"pe_{l}", V_(1.6, .36, .95), V_(1.72, -1.2, .3), f"canela_{l}")
    osso(f"asa_{l}", (s * OMB.x, OMB.y, OMB.z), (s * COT.x, COT.y, COT.z), "tronco"); osso(f"asa_ante_{l}", (s * COT.x, COT.y, COT.z), (s * PUL.x, PUL.y, PUL.z), f"asa_{l}")
    for k in range(4): osso(f"asa_d{k+1}_{l}", (s * PUL.x, PUL.y, PUL.z), (s * TIP[k].x, TIP[k].y, TIP[k].z), f"asa_ante_{l}")
bpy.ops.object.mode_set(mode="OBJECT")
for o in [corpo, cabeca, duras, mem_e, mem_d] + olhos:
    o.parent = rig; md = o.modifiers.new("esqueleto", "ARMATURE"); md.object = rig
log("triângulos", sum(len(p.vertices) - 2 for o in C.objects if o.type == "MESH" for p in o.data.polygons))
mark_asset(C, CATALOGO, DESCRICAO, TAGS); save_library(SAIDA); log("[modelo] salvo", SAIDA)
