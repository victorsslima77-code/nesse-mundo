"""ASAS DE ANJO do herói (episódio "Cheguei mil anos cedo demais"; servem em qualquer avatar R6). Feitas no espaço do avatar
(de pé na origem, frente −Y): prenda `asa_e` / `asa_d` ao osso `tronco`; origem de cada asa na raiz, nas costas (±0,42, 0,54, 3,50).
Cada asa tem TRÊS malhas com a MESMA ordem de vértices: `asa_<l>` (aberta), `asa_<l>_fechada` (dobrada nas costas) e
`asa_<l>_batida` (pontas para baixo e para a frente). No three.js, use as posições das duas últimas como morph targets da primeira
e esconda-as; misture aberta<->batida para bater as asas, ->fechada para recolher, e gire a malha na raiz para voar ou proteger.
Uso: blender -b --factory-startup --python scripts/modelos/asas_anjo.py"""
NOME, NOME_COLECAO = "asas_anjo", "PROP_ASAS_ANJO"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
from mathutils import Matrix
M_PENA = mat_tex("asa_pena", os.path.join(ROOT, "biblioteca", "texturas", "asas_anjo", "pena.png"), rough=0.6, spec=0.35)
_b = principled(M_PENA); _t = [n for n in M_PENA.node_tree.nodes if n.type == "TEX_IMAGE"][0]
M_PENA.node_tree.links.new(_t.outputs["Color"], _b.inputs["Emission Color"]); _b.inputs["Emission Strength"].default_value = 0.10
RAIZ = Vector((0.42, 0.54, 3.50))
# braço da asa (raiz, cotovelo, punho, ponta) e ângulos das penas (graus no plano xz; 0 = para fora, −90 = para baixo) em cada forma
FORMAS = {
    "aberta": dict(braco=[(0.42, 0.54, 3.50), (1.55, 0.86, 4.72), (3.25, 1.02, 5.50), (4.30, 1.00, 5.46)], ang=[(0.0, -112), (0.30, -96), (0.62, -78), (0.80, -50), (1.0, 14)], frente=0.02, flecha=0.22, comp=1.0),
    "fechada": dict(braco=[(0.42, 0.54, 3.50), (0.86, 0.78, 4.42), (1.22, 0.86, 4.96), (1.44, 0.84, 4.62)], ang=[(0.0, -98), (0.30, -95), (0.62, -91), (0.80, -88), (1.0, -84)], frente=0.0, flecha=0.10, comp=0.98),
    "batida": dict(braco=[(0.42, 0.54, 3.50), (1.75, 0.70, 4.02), (3.35, 0.36, 3.86), (4.25, -0.06, 3.42)], ang=[(0.0, -118), (0.30, -108), (0.62, -98), (0.80, -82), (1.0, -42)], frente=-0.30, flecha=0.42, comp=1.0),
}


def no_braco(P, s):
    P = [Vector(p) for p in P]; L = [(b - a).length for a, b in zip(P, P[1:])]; d = s * sum(L)
    for a, b, l in zip(P, P[1:], L):
        if d <= l or b is P[-1]: return a.lerp(b, min(1, d / l))
        d -= l


def interp(T, s):
    for (a, x), (b, y) in zip(T, T[1:]):
        if s <= b: return x + (y - x) * (s - a) / (b - a)
    return T[-1][1]


def pena(bm, uvl, base, d, comp, larg, nrm, flecha, lado):
    """pena: folha com raque em relevo, borda arredondada e ponta em bico suave, curvada na direção de nrm"""
    T = d.normalized(); N = (nrm - T * nrm.dot(T)).normalized(); B = T.cross(N).normalized(); n, V = 12, []
    for i in range(n + 1):
        t = i / n; w = larg * 0.5 * min(1, 0.30 + 2.3 * t) * max(0.0, 1 - max(0, (t - 0.66) / 0.34) ** 2.1) ** 0.7 + 0.004
        c = base + T * (comp * t) + N * (flecha * comp * 0.30 * t * t) + B * (lado * 0.10 * comp * t * t)
        V.append([bm.verts.new(c + B * (w * k) + N * h) for k, h in ((-1, 0), (-0.5, 0.030), (0, 0.055), (0.5, 0.030), (1, 0), (0.5, -0.030), (0, -0.055), (-0.5, -0.030))])
    us = (0.0, 0.25, 0.5, 0.75, 1.0, 0.75, 0.5, 0.25, 0.0)
    def face(vs, uvs):
        f = bm.faces.new(vs); f.smooth = True
        for l, q in zip(f.loops, uvs): l[uvl].uv = q
    for i in range(n):
        a, b = i / n * 0.98 + 0.01, (i + 1) / n * 0.98 + 0.01
        for k in range(8):
            j = (k + 1) % 8; face((V[i][k], V[i][j], V[i + 1][j], V[i + 1][k]), ((us[k], a), (us[k + 1] if k < 7 else 0.0, a), (us[k + 1] if k < 7 else 0.0, b), (us[k], b)))
    face(V[0][::-1], [(0.5, 0.01)] * 8); face(V[-1], [(0.5, 0.99)] * 8)


def asa(nome, forma, s):
    F = FORMAS[forma]; bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); esp = lambda p: Vector((s * p[0], p[1], p[2]))
    def fila(qtd, s0, s1, comp, larg, y, sobe, abre=0.0):
        for k in range(qtd):
            q = k / max(1, qtd - 1); u = s0 + (s1 - s0) * q; p = no_braco(F["braco"], u); a = math.radians(interp(F["ang"], u) + abre)
            d = Vector((math.cos(a), F["frente"] * (0.3 + 0.7 * u), math.sin(a))); p = p + Vector((0, y + 0.018 * (k % 2) - 0.02 * q, sobe))
            pena(bm, uvl, esp(p), esp(d), comp(q) * F["comp"], larg(q), Vector((0, 1 if y >= -0.02 else -1, 0)), F["flecha"] if y >= -0.02 else -F["flecha"], s * 0.5)
    onda = lambda a, b, c: (lambda q: a + (b - a) * q + c * math.sin(math.pi * q))
    fila(15, 0.05, 1.0, lambda q: 1.75 + 2.15 * max(0, min(1, q / 0.82)) ** 1.5 - 0.75 * max(0, (q - 0.82) / 0.18), onda(0.62, 0.56, 0.12), 0.0, 0.0)       # rêmiges (penas longas)
    for lado in (-1, 1):                                                                  # três fileiras de cobertura na frente e atrás
        y = 0.085 * lado
        fila(13, 0.04, 0.97, onda(1.15, 1.75, 0.35), onda(0.52, 0.46, 0.06), y if lado > 0 else y - 0.02, 0.03, 5)
        fila(12, 0.03, 0.95, onda(0.78, 1.05, 0.22), onda(0.44, 0.38, 0.05), 1.75 * y, 0.07, 9)
        fila(11, 0.02, 0.93, onda(0.46, 0.58, 0.12), onda(0.36, 0.30, 0.05), 2.35 * y, 0.11, 14)
    # borda de ataque: braço emplumado (tubo macio que afina)
    n, seg, R_ = 22, 10, []; pts = [no_braco(F["braco"], i / n) for i in range(n + 1)]
    for _ in range(2): pts = [pts[0]] + [(pts[i - 1] + pts[i] * 2 + pts[i + 1]) / 4 for i in range(1, n)] + [pts[-1]]
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, n)] - pts[max(i - 1, 0)]).normalized(); U = Vector((0, 1, 0)); U = (U - T * U.dot(T)).normalized(); W = T.cross(U); r = 0.25 * (1 - 0.62 * i / n) * (0.75 + 0.25 * min(1, i / 3))
        R_.append([bm.verts.new(esp(p + Vector((0, 0, 0.08)) + U * (math.cos(math.tau * k / seg) * r * 0.92) + W * (math.sin(math.tau * k / seg) * r))) for k in range(seg)])
    for A, Bq in zip(R_, R_[1:]):
        for k in range(seg):
            f = bm.faces.new((A[k], A[(k + 1) % seg], Bq[(k + 1) % seg], Bq[k])); f.smooth = True
            for l in f.loops: l[uvl].uv = (0.30, 0.50)
    for r_ in (R_[0][::-1], R_[-1]):
        f = bm.faces.new(r_); f.smooth = True
        for l in f.loops: l[uvl].uv = (0.30, 0.50)
    if s < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    rz = Vector((s * RAIZ.x, RAIZ.y, RAIZ.z)); bmesh.ops.translate(bm, verts=bm.verts, vec=-rz)
    ob = mesh_obj(nome, bm, M_PENA, C, loc=rz); return ob


for l, s in (("e", 1), ("d", -1)):
    n_ = [len(asa(f"asa_{l}" + ("" if f == "aberta" else "_" + f), f, s).data.vertices) for f in FORMAS]; print("[asas]", l, "vértices por forma:", n_); assert len(set(n_)) == 1
fim("Props/Personagem", "Asas de anjo brancas com penas em camadas e base dourada, no espaço do avatar R6; três formas com a mesma topologia (aberta, fechada, batida) para animar por morph.", ("asas", "anjo", "heroi", "acessorio"))
